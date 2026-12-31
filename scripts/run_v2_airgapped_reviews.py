#!/usr/bin/env python3
"""
Phase 2 Runner: Stateless, air-gapped BARS v2 reviews via headless `agy` CLI.

Runs on Gemini 4 Neon (High) (`gemini-4-neon-high`) and Gemini Helium (High) (`gemini-helium-high`):
  - repeatability:   30-paper anchor x 2 models = 60 reviews
  - calibration_v2:  pre-locked Cohort A2/B2 (N=50) x 2 models = 100 reviews
  - ws4:             75 cleanly re-scrubbed URL-affected inputs on gemini-4-neon-high = 75 reviews

Enforces:
  - empty cwd (/tmp/bars_airgap_cwd) with --sandbox --disable-slash-commands
  - strict validation of score bounds, sum equality, core score equality, tier name,
    3 required sections, and 0 GitHub/email leaks
  - atomic per-review writes + JSONL telemetry checkpointing (resumable)
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/Users/sergei/Development/gemini-reviews")
TEMPLATE_PATH = REPO_ROOT / "REVIEW_TEMPLATE.md"
AGY_BIN = "/Users/sergei/.local/bin/agy"
AIRGAP_CWD = Path("/tmp/bars_airgap_cwd")

MODELS = {
    "neon": ("gemini-4-neon-high", "Gemini 4 Neon (High)", "neon_high"),
    "helium": ("gemini-helium-high", "Gemini Helium (High)", "helium_high"),
    "opus": ("claude-opus-5-5-high", "Claude Opus 5.5 (High)", "opus_5_5_high"),
}

TIERS = [
    (9.0, 10.0, "Exemplary"),
    (7.0, 8.9, "Strong / Sound"),
    (5.0, 6.9, "Mixed / Salvageable"),
    (3.0, 4.9, "Flawed / Overstated"),
    (1.0, 2.9, "Fundamentally Invalid"),
]

SCORE_LINE_RE = re.compile(
    r"\*\*Overall Score:\*\*\s*\**([0-9]+(?:\.[0-9]+)?)\s*/\s*10\.0\**\s*\(([^)]+)\)"
    r"\s*\|\s*\*\*Scientific Core Score:\*\*\s*\**([0-9]+(?:\.[0-9]+)?)\s*/\s*8\.0\**",
    re.I,
)
BREAKDOWN_RE = re.compile(
    r"Score Breakdown[^:\n]*:\**\s*"
    r"Rigor:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*3\.5\s*\|\s*"
    r"Claims:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.5\s*\|\s*"
    r"Biology:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.0\s*\|\s*"
    r"Reproducibility:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.0",
    re.I,
)
URL_LEAK_RE = re.compile(r"(?:https?://)?(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/[A-Za-z0-9_.-]+", re.I)
EMAIL_LEAK_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}")

_lock = threading.Lock()


def expected_tier(overall: float) -> str:
    for lo, hi, name in TIERS:
        if lo - 0.05 <= overall <= hi + 0.05:
            return name
    return "UNKNOWN"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_prompt(template_text: str, anon_id: str, manuscript_text: str) -> str:
    return (
        "You are an independent, strictly blinded scientific peer reviewer operating in an isolated, "
        "tool-free session.\n\n"
        "STRICT EXECUTION RULES:\n"
        "- Do NOT call any tools, do NOT browse the web, do NOT access any files or directories.\n"
        "- Evaluate ONLY the de-identified manuscript text provided below at t_0.\n"
        "- Do NOT reveal, guess, or speculate about author names, institutions, journal names, DOIs, or post-publication status.\n"
        "- Keep `**Manuscript Title:**`, `**Authors:**`, and `**Journal / Preprint:**` strictly as `[REDACTED FOR BLINDED REVIEW]`.\n"
        "- Do NOT include any github.com/gitlab.com/bitbucket.org URLs or email addresses in your output.\n"
        "- Follow the Part 2 prose/style rules (no banned LLM phrases, no `$...$` around ordinary numbers/percentages/units).\n"
        "- Ensure arithmetic is EXACT: `Rigor + Claims + Biology = Scientific Core Score (/ 8.0)` and "
        "`Rigor + Claims + Biology + Reproducibility = Overall Score (/ 10.0)`.\n"
        "- Match the exact Part 3 Tier Name for your Overall Score: "
        "9.0-10.0 Exemplary | 7.0-8.9 Strong / Sound | 5.0-6.9 Mixed / Salvageable | "
        "3.0-4.9 Flawed / Overstated | 1.0-2.9 Fundamentally Invalid.\n"
        f"- Output ONLY the completed Markdown review following Part 4, with `[MANUSCRIPT_ID]` replaced by `{anon_id}`. "
        "No preamble, no code fences around the whole review.\n\n"
        "=== REVIEW TEMPLATE ===\n"
        f"{template_text}\n"
        "=== END REVIEW TEMPLATE ===\n\n"
        f"=== DE-IDENTIFIED MANUSCRIPT ({anon_id}) ===\n"
        f"{manuscript_text}\n"
        "=== END DE-IDENTIFIED MANUSCRIPT ===\n"
    )


def extract_markdown_body(raw_response: str) -> str:
    txt = raw_response.strip()
    if txt.startswith("```markdown"):
        txt = txt[len("```markdown"):].strip()
        if txt.endswith("```"):
            txt = txt[:-3].strip()
    elif txt.startswith("```") and "\n# Review of " in txt:
        txt = txt.split("\n", 1)[1].strip()
        if txt.endswith("```"):
            txt = txt[:-3].strip()
    idx = txt.find("# Review of ")
    if idx > 0:
        txt = txt[idx:].strip()
    return txt + "\n"


def validate_review(md_text: str) -> tuple[bool, list[str], dict[str, Any]]:
    errs: list[str] = []
    scores: dict[str, Any] = {}

    m_top = SCORE_LINE_RE.search(md_text)
    if not m_top:
        errs.append("missing/unparseable Overall Score + Scientific Core Score line")
        return False, errs, scores
    overall = float(m_top.group(1))
    tier = m_top.group(2).strip()
    core = float(m_top.group(3))

    m_bd = BREAKDOWN_RE.search(md_text)
    if not m_bd:
        errs.append("missing/unparseable Score Breakdown line")
        return False, errs, scores
    rigor, claims, biology, repro = (float(m_bd.group(i)) for i in range(1, 5))

    if not (1.0 <= overall <= 10.0):
        errs.append(f"overall out of bounds: {overall}")
    if not (0.0 <= rigor <= 3.5):
        errs.append(f"rigor out of bounds: {rigor}")
    if not (0.0 <= claims <= 2.5):
        errs.append(f"claims out of bounds: {claims}")
    if not (0.0 <= biology <= 2.0):
        errs.append(f"biology out of bounds: {biology}")
    if not (0.0 <= repro <= 2.0):
        errs.append(f"reproducibility out of bounds: {repro}")

    sum_all = round(rigor + claims + biology + repro, 2)
    sum_core = round(rigor + claims + biology, 2)
    if abs(sum_all - overall) > 0.05:
        errs.append(f"sum mismatch: {rigor}+{claims}+{biology}+{repro}={sum_all} != {overall}")
    if abs(sum_core - core) > 0.05:
        errs.append(f"core mismatch: {rigor}+{claims}+{biology}={sum_core} != {core}")

    exp_tier = expected_tier(overall)
    if tier.lower() != exp_tier.lower():
        errs.append(f"tier mismatch: got '{tier}', expected '{exp_tier}' for {overall}")

    for sec in ("### 1. SUMMARY", "### 2. SPECIFIC CONCLUSIONS", "### 3. CONSTRUCTIVE"):
        if sec not in md_text:
            errs.append(f"missing section header: {sec}")

    if URL_LEAK_RE.search(md_text):
        errs.append(f"URL leak detected: {URL_LEAK_RE.findall(md_text)[:2]}")
    if EMAIL_LEAK_RE.search(md_text):
        errs.append(f"email leak detected: {EMAIL_LEAK_RE.findall(md_text)[:2]}")

    scores = {
        "overall": overall,
        "core": core,
        "tier": tier,
        "rigor": rigor,
        "claims": claims,
        "biology": biology,
        "reproducibility": repro,
    }
    return len(errs) == 0, errs, scores


def build_jobs(task: str, model_keys: list[str]) -> list[dict[str, Any]]:
    jobs: list[dict[str, Any]] = []

    if task in ("repeatability", "all"):
        manifest = json.loads((REPO_ROOT / "repeatability/manifest.json").read_text(encoding="utf-8"))
        ws4_dir = REPO_ROOT / "archive/ws4_rescrubbed_inputs_75"
        for mk in model_keys:
            model_id, model_label, model_slug = MODELS[mk]
            out_dir = REPO_ROOT / f"repeatability/v2_{model_slug}_reviews"
            for row in manifest["selected_30"]:
                aid = row["anon_id"]
                cand_ws4 = ws4_dir / f"{aid}.md"
                inp = cand_ws4 if cand_ws4.exists() else REPO_ROOT / "calibration/papers_anon" / f"{aid}.md"
                jobs.append({
                    "task": "repeatability",
                    "model_key": mk,
                    "model_id": model_id,
                    "model_label": model_label,
                    "anon_id": aid,
                    "input_path": inp,
                    "output_path": out_dir / f"{aid}.md",
                    "telemetry_path": REPO_ROOT / f"repeatability/v2_{model_slug}_telemetry.jsonl",
                    "extra": {"cohort_id": row.get("cohort_id"), "cohort": row.get("cohort"), "pmcid": row.get("pmcid")},
                })

    if task in ("calibration_v2", "all"):
        cal_dir = REPO_ROOT / "calibration_v2"
        cohorts = json.loads((cal_dir / "cohorts_v2_50.json").read_text(encoding="utf-8"))
        entries = cohorts.get("shuffled_50") or cohorts.get("papers") or []
        for mk in model_keys:
            model_id, model_label, model_slug = MODELS[mk]
            out_dir = cal_dir / f"reviews_{model_slug}"
            for row in entries:
                aid = row["anon_id"]
                inp = cal_dir / "papers_anon" / f"{aid}.md"
                jobs.append({
                    "task": "calibration_v2",
                    "model_key": mk,
                    "model_id": model_id,
                    "model_label": model_label,
                    "anon_id": aid,
                    "input_path": inp,
                    "output_path": out_dir / f"{aid}.md",
                    "telemetry_path": cal_dir / f"telemetry_{model_slug}.jsonl",
                    "extra": {"anon_id": aid},
                })

    if task in ("ws4", "all"):
        ws4_dir = REPO_ROOT / "archive/ws4_rescrubbed_inputs_75"
        manifest = json.loads((ws4_dir / "manifest_sha256.json").read_text(encoding="utf-8"))
        out_dir = REPO_ROOT / "archive/ws4_neon_from_scratch_75"
        model_id, model_label, _ = MODELS["neon"]
        for row in manifest["files"]:
            aid = row["anon_id"]
            inp = REPO_ROOT / row["rescrubbed_input_path"]
            jobs.append({
                "task": "ws4",
                "model_key": "neon",
                "model_id": model_id,
                "model_label": model_label,
                "anon_id": aid,
                "input_path": inp,
                "output_path": out_dir / f"{aid}.md",
                "telemetry_path": out_dir / "telemetry_neon_high.jsonl",
                "extra": {"original_review_path": row.get("original_review_path")},
            })

    return jobs


def run_single(job: dict[str, Any], template_text: str, timeout_s: int, max_retries: int) -> dict[str, Any]:
    out_path: Path = job["output_path"]
    inp_path: Path = job["input_path"]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    AIRGAP_CWD.mkdir(parents=True, exist_ok=True)

    ms_text = inp_path.read_text(encoding="utf-8")
    input_sha = sha256_file(inp_path)
    base_prompt = build_prompt(template_text, job["anon_id"], ms_text)

    last_errs: list[str] = []
    last_payload: dict[str, Any] = {}
    last_md = ""
    attempts = 0
    t_start = time.time()

    for attempt in range(1, max_retries + 2):
        attempts = attempt
        prompt = base_prompt
        if last_errs:
            prompt += (
                "\n[RETRY NOTICE — fix these formatting/arithmetic errors from the previous draft: "
                + "; ".join(last_errs)
                + "]\n"
            )
        cmd = [
            AGY_BIN,
            "-p",
            prompt,
            "--model",
            job["model_id"],
            "--output-format",
            "json",
            "--disable-slash-commands",
            "--sandbox",
        ]
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(AIRGAP_CWD),
                capture_output=True,
                text=True,
                timeout=timeout_s,
            )
        except subprocess.TimeoutExpired:
            last_errs = [f"timeout after {timeout_s}s"]
            continue
        except Exception as e:
            last_errs = [f"subprocess error: {e}"]
            continue

        if proc.returncode != 0:
            msg = (proc.stderr or proc.stdout)[:240]
            last_errs = [f"exit={proc.returncode}: {msg}"]
            if "content safety filters" in msg.lower() or "quota" in msg.lower() or "credit" in msg.lower():
                break
            time.sleep(2 * attempt)
            continue

        try:
            payload = json.loads(proc.stdout)
        except Exception as e:
            last_errs = [f"JSON parse error: {e}; raw={proc.stdout[:200]}"]
            continue

        last_payload = payload
        if payload.get("status") != "SUCCESS":
            last_errs = [f"agy status={payload.get('status')}"]
            time.sleep(2 * attempt)
            continue

        md = extract_markdown_body(payload.get("response") or "")
        last_md = md
        ok, errs, scores = validate_review(md)
        if ok:
            tmp = out_path.with_suffix(".md.tmp")
            tmp.write_text(md, encoding="utf-8")
            os.replace(tmp, out_path)
            rec = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "task": job["task"],
                "anon_id": job["anon_id"],
                "model_id": job["model_id"],
                "model_label": job["model_label"],
                "input_path": str(inp_path.relative_to(REPO_ROOT)),
                "input_sha256": input_sha,
                "output_path": str(out_path.relative_to(REPO_ROOT)),
                "status": "OK",
                "attempts": attempts,
                "num_turns": payload.get("num_turns"),
                "conversation_id": payload.get("conversation_id"),
                "duration_seconds": payload.get("duration_seconds"),
                "wall_seconds": round(time.time() - t_start, 2),
                "usage": payload.get("usage"),
                "scores": scores,
                "validation_errors": [],
                **job.get("extra", {}),
            }
            with _lock:
                with open(job["telemetry_path"], "a", encoding="utf-8") as tf:
                    tf.write(json.dumps(rec, ensure_ascii=False) + "\n")
            return rec
        last_errs = errs

    # Failed all retries: save diagnostic file alongside telemetry (NOT as final .md)
    diag = out_path.with_suffix(".failed.md")
    if last_md:
        diag.write_text(last_md, encoding="utf-8")
    rec = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "task": job["task"],
        "anon_id": job["anon_id"],
        "model_id": job["model_id"],
        "model_label": job["model_label"],
        "input_path": str(inp_path.relative_to(REPO_ROOT)),
        "input_sha256": input_sha,
        "output_path": str(out_path.relative_to(REPO_ROOT)),
        "status": "FAILED",
        "attempts": attempts,
        "num_turns": last_payload.get("num_turns"),
        "conversation_id": last_payload.get("conversation_id"),
        "duration_seconds": last_payload.get("duration_seconds"),
        "wall_seconds": round(time.time() - t_start, 2),
        "usage": last_payload.get("usage"),
        "scores": None,
        "validation_errors": last_errs,
        **job.get("extra", {}),
    }
    with _lock:
        with open(job["telemetry_path"], "a", encoding="utf-8") as tf:
            tf.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=["repeatability", "calibration_v2", "ws4", "all"], required=True)
    parser.add_argument("--models", default="neon,helium", help="comma-separated subset of neon,helium (for repeatability/calibration_v2)")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--limit", type=int, default=0, help="run at most N pending jobs (for smoke tests)")
    parser.add_argument("--no-resume", action="store_true", help="re-run even if valid output exists")
    args = parser.parse_args()

    model_keys = [m.strip() for m in args.models.split(",") if m.strip()]
    for mk in model_keys:
        if mk not in MODELS:
            sys.exit(f"Unknown model key: {mk} (valid: {list(MODELS)})")

    template_text = TEMPLATE_PATH.read_text(encoding="utf-8")
    all_jobs = build_jobs(args.task, model_keys)

    pending: list[dict[str, Any]] = []
    skipped = 0
    for j in all_jobs:
        op: Path = j["output_path"]
        if not args.no_resume and op.exists():
            ok, _, _ = validate_review(op.read_text(encoding="utf-8"))
            if ok:
                skipped += 1
                continue
        pending.append(j)

    if args.limit > 0:
        pending = pending[: args.limit]

    print(f"Task={args.task} | Total={len(all_jobs)} | Skipped valid={skipped} | Running={len(pending)} | Workers={args.workers}", flush=True)
    if not pending:
        return

    ok_count = 0
    fail_count = 0
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_single, j, template_text, args.timeout, args.retries) for j in pending]
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            rec = fut.result()
            if rec["status"] == "OK":
                ok_count += 1
                sc = rec["scores"]
                toks = (rec.get("usage") or {}).get("total_tokens", 0)
                print(
                    f"[{idx:3d}/{len(pending)}] OK   {rec['task']:14s} | {rec['model_id']:18s} | {rec['anon_id']:14s} | "
                    f"{sc['overall']:.1f} ({sc['core']:.1f}) | turns={rec['num_turns']} | {rec['wall_seconds']:.1f}s | {toks} tok",
                    flush=True,
                )
            else:
                fail_count += 1
                print(
                    f"[{idx:3d}/{len(pending)}] FAIL {rec['task']:14s} | {rec['model_id']:18s} | {rec['anon_id']:14s} | "
                    f"errs={rec['validation_errors']}",
                    flush=True,
                )

    elapsed = time.time() - t0
    print(f"\nDone in {elapsed:.1f}s | OK={ok_count} | FAIL={fail_count}", flush=True)
    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()

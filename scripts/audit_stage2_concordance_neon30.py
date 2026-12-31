#!/usr/bin/env python3
"""
Bucket B: Independent cross-generation Stage 2 concordance re-adjudication (n = 30 dossiers)
using Gemini 4 Neon (High) (`gemini-4-neon-high`), 100% blind to Argon's Stage 2 labels.

Deterministic stratified sample (seed=20261231):
  - 15 Selective Flagship / Society dossiers
  - 15 Open-Review Megajournal (PLOS ONE) dossiers

Outputs:
  - open_review_exp/stage2_neon_recheck_30.json
  - open_review_exp/stage2_neon_recheck_30_telemetry.jsonl
"""
from __future__ import annotations

import concurrent.futures
import json
import random
import re
import subprocess
import sys
import threading
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/Users/sergei/Development/gemini-reviews")
OPEN_DIR = REPO_ROOT / "open_review_exp"
OUT_JSON = OPEN_DIR / "stage2_neon_recheck_30.json"
TEL_JSONL = OPEN_DIR / "stage2_neon_recheck_30_telemetry.jsonl"
AGY_BIN = "/Users/sergei/.local/bin/agy"
AIRGAP_CWD = Path("/tmp/bars_airgap_cwd")
_lock = threading.Lock()


def scrub_human_report(text: str, row: dict[str, Any]) -> str:
    """Scrub PMCID, PMID, DOI, title, and journal name from verbatim human referee dossier."""
    out = text
    for key in ("pmcid", "doi"):
        val = row.get(key)
        if val:
            out = re.sub(re.escape(val), "[REDACTED_ID]", out, flags=re.I)
    pmid = str(row.get("pmid") or "")
    if len(pmid) >= 6:
        out = out.replace(pmid, "[REDACTED_ID]")
    title = (row.get("title") or "").strip().rstrip(".")
    if len(title) > 20:
        out = re.sub(re.escape(title), "[REDACTED_TITLE]", out, flags=re.I)
    journal = (row.get("journal") or "").strip()
    if len(journal) > 3:
        out = re.sub(r"\b" + re.escape(journal) + r"\b", "[REDACTED_VENUE]", out, flags=re.I)
    # Also redact PLOS ONE / eLife / PLOS Biology explicit names
    out = re.sub(r"\b(?:PLOS\s+(?:ONE|Biology|Genetics|Pathogens|Computational\s+Biology)|eLife)\b", "[REDACTED_VENUE]", out, flags=re.I)
    out = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "[EMAIL_REDACTED]", out)
    return out


def extract_json_object(raw: str) -> dict[str, Any]:
    s = raw.strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    start = s.find("{")
    end = s.rfind("}")
    if start < 0 or end <= start:
        raise ValueError(f"No JSON object found in response: {s[:200]}")
    return json.loads(s[start : end + 1])


def cohen_kappa(y1: list[int], y2: list[int]) -> float:
    n = len(y1)
    if n == 0:
        return float("nan")
    po = sum(1 for a, b in zip(y1, y2) if a == b) / n
    p1 = sum(y1) / n
    p2 = sum(y2) / n
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    return round((po - pe) / (1 - pe), 4) if pe < 1.0 else 1.0


def adjudicate_one(row: dict[str, Any], timeout_s: int = 360) -> dict[str, Any]:
    aid = row["anon_id"]
    human_path = REPO_ROOT / row["human_review_path"]
    ai_path = REPO_ROOT / row["review_path"]
    ms_path = OPEN_DIR / "scrubbed_manuscripts" / f"{aid}.md"

    human_txt = scrub_human_report(human_path.read_text(encoding="utf-8", errors="ignore"), row)
    ai_txt = ai_path.read_text(encoding="utf-8", errors="ignore")
    ms_txt = ms_path.read_text(encoding="utf-8", errors="ignore") if ms_path.exists() else ""
    # Bound extreme manuscripts to 75k chars to keep context focused & fast
    if len(ms_txt) > 75000:
        ms_txt = ms_txt[:75000] + "\n[...TRUNCATED...]\n"
    if len(human_txt) > 30000:
        human_txt = human_txt[:30000] + "\n[...TRUNCATED...]\n"

    conc = row["concordance"]
    h_items = conc.get("human_substantive_critiques") or []
    a_items = conc.get("ai_only_critical_catches") or []

    h_block = "\n".join(f"H{i}: {it['issue']}" for i, it in enumerate(h_items, 1))
    a_block = "\n".join(f"A{i}: {txt}" for i, txt in enumerate(a_items, 1))

    prompt = (
        "You are an independent, strictly blinded scientific peer-review adjudicator operating in a tool-free session.\n"
        "Do NOT call any tools, do NOT search the web, and do NOT guess journal or author identities.\n\n"
        "You are given:\n"
        "1. The scrubbed final published manuscript.\n"
        "2. The verbatim human referee dossier (from peer review before publication).\n"
        "3. A blinded AI Stage 1 review written strictly from the final published manuscript.\n"
        "4. A numbered list of substantive human critique descriptions (H1..Hk) — with NO prior resolution or recall labels.\n"
        "5. A numbered list of candidate AI-only catches (A1..Am).\n\n"
        "TASK:\n"
        "For EVERY human critique H_i (exact index 1..k), judge TWO things independently:\n"
        "- `resolution_in_published_paper`: exactly one of:\n"
        '  * "unresolved" (defect/flaw still persists unaddressed in the final published manuscript)\n'
        '  * "caveated_structural_limitation" (authors acknowledged it via Discussion caveat/text softening, but the underlying dataset/design limitation still remains in the published study)\n'
        '  * "erased_reporting_omission" (authors supplied the missing detail, number, accession, or corrected typo so the defect no longer exists in the published text)\n'
        "- `stage1_ai_recall`: did the blinded AI Stage 1 review identify the same or substantially overlapping defect? Exactly one of:\n"
        '  * "Direct Match" | "Partial Match" | "Missed"\n\n'
        "Also list in `missed_substantive_human_critiques` any major technical human critique present in the dossier that was omitted from H1..Hk (empty list if none).\n\n"
        "For EVERY candidate AI-only catch A_j (exact index 1..m), check the verbatim human referee dossier and assign:\n"
        '- `verdict`: "confirmed_ai_only" (NOT raised by any human referee) | "raised_by_human_referee" | "ambiguous"\n\n'
        "Return ONLY a single valid JSON object (no prose before or after, no markdown fences):\n"
        '{\n'
        '  "human_critiques": [{"index": 1, "resolution_in_published_paper": "...", "stage1_ai_recall": "..."}],\n'
        '  "missed_substantive_human_critiques": [],\n'
        '  "ai_only_catches_audit": [{"index": 1, "verdict": "..."}]\n'
        '}\n\n'
        f"=== HUMAN CRITIQUE LIST (n={len(h_items)}) ===\n{h_block or '(none)'}\n\n"
        f"=== CANDIDATE AI-ONLY CATCHES (n={len(a_items)}) ===\n{a_block or '(none)'}\n\n"
        f"=== BLINDED AI STAGE 1 REVIEW ({aid}) ===\n{ai_txt}\n\n"
        f"=== VERBATIM HUMAN REFEREE DOSSIER ({aid}) ===\n{human_txt}\n\n"
        f"=== SCRUBBED FINAL PUBLISHED MANUSCRIPT ({aid}) ===\n{ms_txt}\n"
    )

    AIRGAP_CWD.mkdir(parents=True, exist_ok=True)
    last_err = ""
    t0 = time.time()
    for attempt in range(1, 4):
        try:
            proc = subprocess.run(
                [AGY_BIN, "-p", prompt, "--model", "gemini-4-neon-high", "--output-format", "json", "--disable-slash-commands", "--sandbox"],
                cwd=str(AIRGAP_CWD),
                capture_output=True,
                text=True,
                timeout=timeout_s,
            )
            if proc.returncode != 0:
                last_err = f"exit={proc.returncode}: {(proc.stderr or proc.stdout)[:200]}"
                time.sleep(2 * attempt)
                continue
            payload = json.loads(proc.stdout)
            if payload.get("status") != "SUCCESS":
                last_err = f"status={payload.get('status')}"
                time.sleep(2 * attempt)
                continue
            obj = extract_json_object(payload.get("response") or "")
            hc = obj.get("human_critiques") or []
            ac = obj.get("ai_only_catches_audit") or []
            if len(hc) != len(h_items) or len(ac) != len(a_items):
                last_err = f"count mismatch: got {len(hc)}/{len(h_items)} human, {len(ac)}/{len(a_items)} ai"
                continue
            rec = {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "anon_id": aid,
                "venue_tier": row["venue_tier"],
                "status": "OK",
                "attempts": attempt,
                "num_turns": payload.get("num_turns"),
                "duration_seconds": payload.get("duration_seconds"),
                "wall_seconds": round(time.time() - t0, 2),
                "usage": payload.get("usage"),
                "argon_human_critiques": h_items,
                "neon_human_critiques": hc,
                "missed_substantive_human_critiques": obj.get("missed_substantive_human_critiques") or [],
                "argon_ai_only_count": len(a_items),
                "neon_ai_only_audit": ac,
            }
            with _lock:
                with open(TEL_JSONL, "a", encoding="utf-8") as tf:
                    tf.write(json.dumps(rec, ensure_ascii=False) + "\n")
            return rec
        except Exception as e:
            last_err = str(e)
            time.sleep(2 * attempt)

    rec = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "anon_id": aid,
        "venue_tier": row["venue_tier"],
        "status": "FAILED",
        "error": last_err,
    }
    with _lock:
        with open(TEL_JSONL, "a", encoding="utf-8") as tf:
            tf.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def main() -> None:
    rows = json.loads((OPEN_DIR / "open_review_results_100.json").read_text(encoding="utf-8"))
    sel = [r for r in rows if "Selective" in (r.get("venue_tier") or "")]
    mega = [r for r in rows if "Megajournal" in (r.get("venue_tier") or "")]
    rng = random.Random(20261231)
    sample = rng.sample(sel, 15) + rng.sample(mega, 15)
    sample.sort(key=lambda r: r["anon_id"])

    # Resume support
    done: dict[str, dict[str, Any]] = {}
    if TEL_JSONL.exists():
        for line in TEL_JSONL.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("status") == "OK":
                done[r["anon_id"]] = r
    pending = [r for r in sample if r["anon_id"] not in done]
    print(f"Stage 2 Neon recheck: sample=30 | cached={len(done)} | pending={len(pending)}", flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(adjudicate_one, r) for r in pending]
        for idx, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            rec = fut.result()
            print(f"[{idx:2d}/{len(pending)}] {rec['status']:6s} {rec['anon_id']} ({rec['venue_tier'][:9]}) "
                  f"{'ok' if rec['status']=='OK' else rec.get('error','')}", flush=True)
            if rec["status"] == "OK":
                done[rec["anon_id"]] = rec

    if len(done) < 30:
        sys.exit(f"Only {len(done)}/30 dossiers completed!")

    # Aggregate metrics across all 30 dossiers
    res_argon_bin, res_neon_bin = [], []
    rec_argon_bin, rec_neon_bin = [], []
    res_x_rec = Counter()
    ai_only_verdicts = Counter()
    missed_extra = []

    argon_unres_total = argon_unres_neon_hit = 0
    neon_unres_total = neon_unres_neon_hit = 0
    all_total = neon_all_hit = argon_all_hit = 0

    for aid in sorted(done):
        d = done[aid]
        for ah, nh in zip(d["argon_human_critiques"], d["neon_human_critiques"]):
            a_unres = (ah.get("resolved_in_published_text") is False)
            n_res = (nh.get("resolution_in_published_paper") or "").strip().lower()
            n_unres = (n_res == "unresolved")
            a_hit = ("Match" in str(ah.get("ai_recall") or ""))
            n_hit = ("Match" in str(nh.get("stage1_ai_recall") or ""))

            res_argon_bin.append(1 if a_unres else 0)
            res_neon_bin.append(1 if n_unres else 0)
            rec_argon_bin.append(1 if a_hit else 0)
            rec_neon_bin.append(1 if n_hit else 0)
            res_x_rec[(n_res, nh.get("stage1_ai_recall"))] += 1

            all_total += 1
            if a_hit:
                argon_all_hit += 1
            if n_hit:
                neon_all_hit += 1
            if a_unres:
                argon_unres_total += 1
                if n_hit:
                    argon_unres_neon_hit += 1
            if n_unres:
                neon_unres_total += 1
                if n_hit:
                    neon_unres_neon_hit += 1

        for av in d["neon_ai_only_audit"]:
            ai_only_verdicts[(av.get("verdict") or "unknown").strip().lower()] += 1
        if d["missed_substantive_human_critiques"]:
            missed_extra.append({"anon_id": aid, "items": d["missed_substantive_human_critiques"]})

    res_agree = sum(1 for a, b in zip(res_argon_bin, res_neon_bin) if a == b)
    rec_agree = sum(1 for a, b in zip(rec_argon_bin, rec_neon_bin) if a == b)
    ai_tot = sum(ai_only_verdicts.values())
    confirmed = ai_only_verdicts.get("confirmed_ai_only", 0)

    out = {
        "protocol": "Independent cross-generation Stage 2 concordance re-adjudication (blind to Argon labels)",
        "model": "gemini-4-neon-high",
        "seed": 20261231,
        "n_dossiers": 30,
        "n_selective": 15,
        "n_megajournal": 15,
        "total_human_critiques_evaluated": all_total,
        "argon_vs_neon_resolution_unresolved_vs_addressed": {
            "agreement": f"{res_agree}/{all_total} ({100*res_agree/all_total:.1f}%)",
            "cohen_kappa": cohen_kappa(res_argon_bin, res_neon_bin),
        },
        "argon_vs_neon_stage1_recall_match_vs_missed": {
            "agreement": f"{rec_agree}/{all_total} ({100*rec_agree/all_total:.1f}%)",
            "cohen_kappa": cohen_kappa(rec_argon_bin, rec_neon_bin),
        },
        "recall_on_neon_unresolved": f"{neon_unres_neon_hit}/{neon_unres_total} ({100*neon_unres_neon_hit/neon_unres_total:.1f}%)" if neon_unres_total else "0/0",
        "recall_on_argon_unresolved_graded_by_neon": f"{argon_unres_neon_hit}/{argon_unres_total} ({100*argon_unres_neon_hit/argon_unres_total:.1f}%)" if argon_unres_total else "0/0",
        "all_critiques_recall_argon": f"{argon_all_hit}/{all_total} ({100*argon_all_hit/all_total:.1f}%)",
        "all_critiques_recall_neon": f"{neon_all_hit}/{all_total} ({100*neon_all_hit/all_total:.1f}%)",
        "neon_resolution_by_recall": {f"{k[0]} | {k[1]}": v for k, v in sorted(res_x_rec.items())},
        "ai_only_catches_audit": {
            "total": ai_tot,
            "counts": dict(ai_only_verdicts),
            "confirmed_ai_only_pct": round(100 * confirmed / ai_tot, 1) if ai_tot else 0.0,
        },
        "additional_human_critiques_flagged_by_neon_dossiers": len(missed_extra),
        "additional_human_critiques_total_items": sum(len(x["items"]) for x in missed_extra),
        "additional_human_critiques_detail": missed_extra,
        "sample_ids": sorted(done.keys()),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("\n=== STAGE 2 NEON RECHECK SUMMARY (n=30) ===")
    print(json.dumps({k: v for k, v in out.items() if k != "additional_human_critiques_detail"}, indent=2))


if __name__ == "__main__":
    main()

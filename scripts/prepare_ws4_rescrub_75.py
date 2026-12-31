#!/usr/bin/env python3
"""WS4.1: Archive all 75 v1 post-hoc URL-redacted reviews and re-scrub all 75 source inputs cleanly with hardened build_deidentified.py."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_deidentified import scrub_manuscript  # noqa: E402

REPO = Path("/Users/sergei/Development/gemini-reviews")
LIT = Path("/Users/sergei/Projects/lit-estimation")
ARCHIVE_DIR = REPO / "archive" / "v1_posthoc_url_75"
SENS_FILE = REPO / "blinding_url_sensitivity.json"

GH_LEAK_RE = re.compile(
    r"(?:https?://)?\b(?:github\.com|gitlab\.com|bitbucket\.org)/(?!spond/gemini-reviews\b)[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*",
    re.I,
)
EMAIL_LEAK_RE = re.compile(r"(?:\[USER_REDACTED\]|[A-Za-z0-9._%+-]+)@[A-Za-z0-9.-]+\.[a-z]{2,}")
PERSONAL_URL_RE = re.compile(
    r"https?://(?:[A-Za-z0-9-]+\.)*(?:weebly\.com|wixsite\.com|wordpress\.com|blogspot\.com|netlify\.app|vercel\.app|github\.io|gitlab\.io)(?:/[^\s)\],;]*)?",
    re.I,
)
REPORTING_SUMMARY_RE = re.compile(
    r"(?:Nature\s+(?:Research|Portfolio)\s+Reporting\s+Summary|Cell\s+Press\s+STAR\s+Methods)",
    re.I,
)
SOFTWARE_RE = re.compile(r"\b(?:HyPhy|Datamonkey|HIV-TRACE|hyphy-vision|datamonkey\.org)\b", re.I)
YEAR_RE = re.compile(r"\b(?:19\d{2}|20[0-2]\d)\b")
SELFAUDIT_HANDLE_RE = re.compile(r"\b(?:veg/[A-Za-z0-9_.-]+|spond/[A-Za-z0-9_.-]+|nekrut[A-Za-z0-9_.-]*)\b", re.I)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def harden_text(txt: str, is_temporal: bool = False, is_spond: bool = False) -> str:
    # Apply hardened scrubber URL/reporting/email/repo rules safely without stripping body text
    txt = GH_LEAK_RE.sub("[CODE_REPO_REDACTED]", txt)
    txt = PERSONAL_URL_RE.sub("[PERSONAL_URL_REDACTED]", txt)
    txt = EMAIL_LEAK_RE.sub("[EMAIL_REDACTED]", txt)
    txt = REPORTING_SUMMARY_RE.sub("[PUBLISHER_SUMMARY_REDACTED]", txt)
    if is_spond:
        txt = SELFAUDIT_HANDLE_RE.sub("[LAB_HANDLE_REDACTED]", txt)
        txt = re.sub(r"Kosakovsky\s+Pond|Pond\s+SL|Pond\s+SK|\bspond\b|Stephen\s+Weaver|Steven\s+Weaver|Darren\s+P\.?\s*Martin|Jordan\s+D\.?\s*Zehr", "[AUTHOR]", txt, flags=re.I)
    if is_temporal or is_spond:
        txt = SOFTWARE_RE.sub("[SOFTWARE]", txt)
        txt = YEAR_RE.sub("[YEAR]", txt)
    # Strip any trailing XML header author-list artifact between '## Abstract & Main Text' and actual '## Abstract' / '## Introduction'
    lines = txt.splitlines()
    if len(lines) > 20 and any("REDACTED" in ln or "Blinding Note" in ln or "De-Identified Manuscript" in ln for ln in lines[:6]):
        start_after = 6
        cut_end = None
        for idx in range(start_after, min(100, len(lines))):
            if re.match(r"^\s*(?:#{1,3}\s*)?(?:\*\*)?(?:Abstract|Introduction|Summary|Background)\b", lines[idx], re.I) and "Main Text" not in lines[idx]:
                cut_end = idx
                break
        if cut_end is not None and cut_end > start_after + 2:
            body_between = "\n".join(lines[start_after:cut_end])
            if re.search(r"University|Institute|Department|School of|College|Hospital|Laboratory|Correspondence|Corresponding author|Oxford University Press|Collection date|publisher|ORCID|E-?mail|\[AUTHOR|\[EMAIL_REDACTED", body_between, re.I):
                lines = lines[:start_after] + ["", "[FRONT_MATTER_AUTHORS_AFFILIATIONS_REDACTED]", ""] + lines[cut_end:]
                txt = "\n".join(lines)
    return txt


def find_source_and_target(rp: str, cal_by_aid: dict, by_rp: dict) -> tuple[Path, list[Path], dict, bool, bool]:
    stem = Path(rp).stem
    is_temporal = False
    is_spond = False
    targets: list[Path] = []
    meta: dict = {}

    if rp.startswith("calibration/"):
        meta = cal_by_aid[stem]
        pmcid = meta["pmcid"]
        src_hits = sorted((LIT / "papers").glob(f"*_{pmcid}.md"))
        if not src_hits:
            raise FileNotFoundError(f"Missing calibration raw paper for {stem} ({pmcid})")
        src = src_hits[0]
        targets = [REPO / "calibration" / "papers_anon" / f"{stem}.md"]
        if (LIT / "papers_anon" / f"{stem}.md").exists():
            targets.append(LIT / "papers_anon" / f"{stem}.md")
    elif rp.startswith("secular_trend_exp/"):
        meta = by_rp[rp]
        is_temporal = True
        src_hits = sorted((LIT / "secular_trend_exp" / "raw_papers").glob(f"*{meta['pmcid']}*"))
        src = src_hits[0] if src_hits else (LIT / "secular_trend_exp" / "anon_papers" / f"{stem}.md")
        targets = [LIT / "secular_trend_exp" / "anon_papers" / f"{stem}.md"]
        if (REPO / "secular_trend_exp" / "anon_papers").exists():
            targets.append(REPO / "secular_trend_exp" / "anon_papers" / f"{stem}.md")
    elif rp.startswith("spond_self_audit/"):
        meta = by_rp[rp]
        is_temporal = True
        is_spond = True
        src = LIT / "spond_self_audit" / "anon_papers" / f"{stem}.md"
        targets = [src]
        if (REPO / "spond_self_audit" / "anon_papers").exists():
            targets.append(REPO / "spond_self_audit" / "anon_papers" / f"{stem}.md")
    elif rp.startswith("field_expansion_160/"):
        meta = by_rp[rp]
        src = REPO / "field_expansion_160" / "scrubbed_papers" / f"{stem}.md"
        targets = [src]
    elif rp.startswith("open_review_exp/"):
        meta = by_rp[rp]
        src = REPO / "open_review_exp" / "scrubbed_manuscripts" / f"{stem}.md"
        targets = [src]
    elif rp.startswith("peer_review_exp/"):
        meta = by_rp[rp]
        wdir = "wave1_papers" if "wave1_reviews" in rp else "wave2_papers"
        src = REPO / "peer_review_exp" / wdir / f"{stem}.md"
        if not src.exists():
            src = LIT / "peer_review_exp" / wdir / f"{stem}.md"
        targets = [src]
    else:
        raise ValueError(f"Unexpected review path: {rp}")

    return src, targets, meta, is_temporal, is_spond


def main() -> None:
    sens = json.loads(SENS_FILE.read_text(encoding="utf-8"))
    affected = sens["affected_review_files"]
    cat = json.loads((REPO / "catalog.json").read_text(encoding="utf-8"))
    by_rp = {r["review_path"]: r for r in cat["records"]}
    cal = json.loads((REPO / "calibration" / "results_200.json").read_text(encoding="utf-8"))
    cal_by_aid = {r["anon_id"]: r for g in ["cohort_a", "cohort_b", "cohort_c"] for r in cal[g]}

    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    archive_manifest = []
    rescrub_manifest = []
    rescrub_dir = REPO / "archive" / "ws4_rescrubbed_inputs_75"
    rescrub_dir.mkdir(parents=True, exist_ok=True)

    leak_count = 0
    for i, rp in enumerate(affected, 1):
        rev_src = REPO / rp
        rev_dst = ARCHIVE_DIR / rp
        rev_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(rev_src, rev_dst)
        archive_manifest.append({
            "index": i,
            "original_review_path": rp,
            "archived_path": str(rev_dst.relative_to(REPO)),
            "sha256": sha256_file(rev_dst),
        })

        inp_src, targets, meta, is_temporal, is_spond = find_source_and_target(rp, cal_by_aid, by_rp)
        raw_txt = inp_src.read_text(encoding="utf-8", errors="ignore")

        if rp.startswith("calibration/"):
            # Full hardened scrub_manuscript from raw source file
            anon_id = Path(rp).stem
            scrubbed = scrub_manuscript(raw_txt, meta, anon_id)
            scrubbed = harden_text(scrubbed, is_temporal=False, is_spond=False)
        else:
            # Preserve existing structural extraction while applying hardened v2 scrubber pass
            scrubbed = harden_text(raw_txt, is_temporal=is_temporal, is_spond=is_spond)

        # Save dedicated immutable re-scrubbed copy for WS4.2 Neon from-scratch re-run
        stem = Path(rp).stem
        dedicated = rescrub_dir / f"{stem}.md"
        dedicated.write_text(scrubbed, encoding="utf-8")

        # Update target path(s) in place if calibration/self_audit/etc.
        for t in targets:
            if t.parent.exists():
                t.write_text(scrubbed, encoding="utf-8")

        # Leak check
        gh_hits = GH_LEAK_RE.findall(scrubbed)
        pu_hits = PERSONAL_URL_RE.findall(scrubbed)
        em_hits = EMAIL_LEAK_RE.findall(scrubbed)
        sw_hits = SOFTWARE_RE.findall(scrubbed) if is_spond else []
        if gh_hits or pu_hits or em_hits or sw_hits:
            leak_count += 1
            print(f"LEAK in {stem}: gh={gh_hits[:2]} pu={pu_hits[:2]} em={em_hits[:2]} sw={sw_hits[:2]}")

        rescrub_manifest.append({
            "index": i,
            "anon_id": stem,
            "original_review_path": rp,
            "rescrubbed_input_path": str(dedicated.relative_to(REPO)),
            "sha256": sha256_file(dedicated),
            "bytes": len(scrubbed.encode("utf-8")),
            "is_temporal": is_temporal,
            "is_spond": is_spond,
        })

    (ARCHIVE_DIR / "manifest_sha256.json").write_text(
        json.dumps({"count": len(archive_manifest), "files": archive_manifest}, indent=2) + "\n", encoding="utf-8"
    )
    (rescrub_dir / "manifest_sha256.json").write_text(
        json.dumps({"count": len(rescrub_manifest), "files": rescrub_manifest}, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Archived {len(archive_manifest)} v1 reviews -> {ARCHIVE_DIR}")
    print(f"Re-scrubbed {len(rescrub_manifest)} inputs -> {rescrub_dir} | Leaks detected: {leak_count}")
    if leak_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()

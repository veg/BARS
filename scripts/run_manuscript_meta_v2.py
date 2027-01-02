#!/usr/bin/env python3
"""
WS8: De-identify compiled v2 manuscript (main.tex + supplement.tex), verify 0 leaks,
and run a fresh stateless blinded BARS self-audit (MANUSCRIPT_META_V2) on Gemini 4 Neon (High).
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PAPER_DIR = Path("/Users/sergei/Projects/lit-estimation/paper")
REPO_ROOT = Path("/Users/sergei/Development/gemini-reviews")
OUT_DIR = REPO_ROOT / "reviews/2026/blinded-ai-peer-review-meta-audit-v2"
TEMPLATE_PATH = REPO_ROOT / "REVIEW_TEMPLATE.md"
AGY_BIN = "/Users/sergei/.local/bin/agy"
AIRGAP_CWD = Path("/tmp/bars_airgap_cwd")

BANNED_LEAKS = [
    r"kosakovsky\s+pond",
    r"\bspond\b",
    r"\bnekrutenko\b",
    r"\bsteven\s+weaver\b",
    r"\bjordan\s+d\.?\s+zehr\b",
    r"\bdarren\s+p\.?\s+martin\b",
    r"\bstephanie\s+j\.?\s+k\.?\s+pond\b",
    r"temple\s+university",
    r"pennsylvania\s+state",
    r"penn\s+state",
    r"cornell\s+university",
    r"cape\s+town",
    r"translational\s+genomics",
    r"\btgen\b",
    r"veg/bars",
    r"veg\.github\.io/bars",
    r"spond/gemini-reviews",
    r"u24ai183870",
    r"\bs\.l\.k\.p\.",
    r"\ba\.n\.",
    r"\bBARS\b",
]


def deidentify_tex(tex: str, label: str) -> str:
    # Drop preamble up to \begin{document}
    if r"\begin{document}" in tex:
        tex = tex.split(r"\begin{document}", 1)[1]
    if r"\end{document}" in tex:
        tex = tex.split(r"\end{document}", 1)[0]
    # Drop \maketitle, bibliography, Acknowledgements, Author contributions, Competing interests
    tex = re.sub(r"\\maketitle", "", tex)
    tex = re.sub(r"\\begin\{thebibliography\}.*?\\end\{thebibliography\}", "", tex, flags=re.S)
    for sec in ("Acknowledgements", "Author contributions", "Competing interests and funding"):
        tex = re.sub(rf"\\subsection\*\{{{re.escape(sec)}\}}.*?(?=\\subsection|\\section|\Z)", "", tex, flags=re.S)
    # Remove self-identifying links, author initials, system name, grant ID
    replacements = [
        (r"https?://veg\.github\.io/BARS/?", "[REDACTED_URL]"),
        (r"https?://github\.com/veg/BARS/?", "[REDACTED_REPO]"),
        (r"https?://github\.com/spond/gemini-reviews/?", "[REDACTED_REPO]"),
        (r"https?://usegalaxy\.org/?", "[REDACTED_SERVER]"),
        (r"veg/BARS", "[REDACTED_REPO]"),
        (r"spond/gemini-reviews", "[REDACTED_REPO]"),
        (r"Blinded AI Review System", "[REDACTED_SYSTEM_NAME]"),
        (r"Kosakovsky\s+Pond\s+et\s+al\.?", "[AUTHORS et al.]"),
        (r"Kosakovsky\s+Pond", "[AUTHOR_1]"),
        (r"Nekrutenko", "[AUTHOR_2]"),
        (r"S\.L\.K\.P\.\\?\s*", "Author A "),
        (r"A\.N\.\\?\s*", "Author B "),
        (r"U24AI183870", "[GRANT_REDACTED]"),
        (r"spond@temple\.edu", "[EMAIL_REDACTED]"),
        (r"\bspond\b", "[HANDLE_REDACTED]"),
        (r"\\textbf\{([^}]*)\}", r"\1"),
    ]
    # Replace uppercase acronym BARS case-sensitively so lowercase English "bars" stays intact
    tex = re.sub(r"\\texttt\{BARS\}|\bBARS\b", "SYSTEM_X", tex)
    for pat, rep in replacements:
        tex = re.sub(pat, rep, tex, flags=re.I)
    # Strip remaining author/institution mentions defensively
    for pat in (r"Temple\s+University", r"Pennsylvania\s+State\s+University", r"Penn\s+State", r"Cornell\s+University",
                r"University\s+of\s+Cape\s+Town", r"Translational\s+Genomics\s+Research\s+Institute",
                r"Steven\s+Weaver", r"Jordan\s+D\.?\s+Zehr", r"Darren\s+P\.?\s+Martin", r"Stephanie\s+J\.?\s+K\.?\s+Pond"):
        tex = re.sub(pat, "[INST_OR_AUTHOR_REDACTED]", tex, flags=re.I)
    # Remove any comment lines
    lines = [ln for ln in tex.splitlines() if not ln.lstrip().startswith("%")]
    return f"\n\n# === {label} ===\n\n" + "\n".join(lines).strip()


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    main_tex = (PAPER_DIR / "main.tex").read_text(encoding="utf-8")
    supp_tex = (PAPER_DIR / "supplement.tex").read_text(encoding="utf-8")

    header = (
        "# De-Identified Manuscript `MANUSCRIPT_META_V2`\n"
        "**Title:** [REDACTED FOR BLINDED REVIEW]\n"
        "**Authors:** [REDACTED FOR BLINDED REVIEW]\n"
        "**Venue / Year:** [REDACTED FOR BLINDED REVIEW]\n"
    )
    scrubbed = header + deidentify_tex(main_tex, "MAIN MANUSCRIPT") + deidentify_tex(supp_tex, "SUPPLEMENTARY INFORMATION") + "\n"

    # Zero-leak gate
    leaks = []
    for pat in BANNED_LEAKS:
        flags = 0 if pat == r"\bBARS\b" else re.I
        hits = re.findall(pat, scrubbed, flags=flags)
        if hits:
            leaks.append((pat, len(hits), hits[:3]))
    if leaks:
        print("LEAK GATE FAILED:", leaks)
        sys.exit(1)

    anon_path = OUT_DIR / "manuscript_anon.md"
    anon_path.write_text(scrubbed, encoding="utf-8")
    print(f"Wrote zero-leak de-identified manuscript ({len(scrubbed):,} chars) -> {anon_path}", flush=True)

    template_text = TEMPLATE_PATH.read_text(encoding="utf-8")
    prompt = (
        "You are an independent, strictly blinded scientific peer reviewer operating in an isolated, tool-free session.\n\n"
        "STRICT RULES:\n"
        "- Do NOT call any tools, do NOT browse the web, do NOT access any files.\n"
        "- Evaluate ONLY the de-identified manuscript + supplement text below.\n"
        "- Keep Title, Authors, and Journal as `[REDACTED FOR BLINDED REVIEW]`.\n"
        "- Focus sharply on internal arithmetic/table consistency, calibration methodology, statistical validity, causal claims, limitations, and overstatement.\n"
        "- Ensure exact arithmetic: Rigor + Claims + Biology = Core (/ 8.0) and + Reproducibility = Overall (/ 10.0), matching the Part 3 Tier Name.\n"
        "- Do NOT include any github.com/gitlab.com/bitbucket.org URLs or emails.\n"
        "- Output ONLY the completed Markdown review following Part 4, with `[MANUSCRIPT_ID]` replaced by `MANUSCRIPT_META_V2`.\n\n"
        "=== REVIEW TEMPLATE ===\n"
        f"{template_text}\n"
        "=== END REVIEW TEMPLATE ===\n\n"
        "=== DE-IDENTIFIED MANUSCRIPT (MANUSCRIPT_META_V2) ===\n"
        f"{scrubbed}\n"
        "=== END DE-IDENTIFIED MANUSCRIPT ===\n"
    )

    AIRGAP_CWD.mkdir(parents=True, exist_ok=True)
    print("Running stateless Gemini 4 Neon (High) review on MANUSCRIPT_META_V2...", flush=True)
    proc = subprocess.run(
        [AGY_BIN, "-p", prompt, "--model", "gemini-4-neon-high", "--output-format", "json", "--disable-slash-commands", "--sandbox"],
        cwd=str(AIRGAP_CWD),
        capture_output=True,
        text=True,
        timeout=360,
    )
    if proc.returncode != 0:
        sys.exit(f"agy failed: {proc.stderr or proc.stdout}")
    payload = json.loads(proc.stdout)
    if payload.get("status") != "SUCCESS":
        sys.exit(f"agy status={payload.get('status')}")
    body = (payload.get("response") or "").strip()
    if body.startswith("```markdown"):
        body = body[len("```markdown"):].strip().removesuffix("```").strip()
    idx = body.find("# Review of ")
    if idx > 0:
        body = body[idx:].strip()

    rev_path = OUT_DIR / "review.md"
    rev_path.write_text(body + "\n", encoding="utf-8")

    # Parse scores for metadata.json
    m_top = re.search(r"\*\*Overall Score:\*\*\s*\**([0-9.]+)\s*/\s*10\.0\**\s*\(([^)]+)\)", body, re.I)
    m_bd = re.search(r"Rigor:\s*([0-9.]+)\s*/\s*3\.5\s*\|\s*Claims:\s*([0-9.]+)\s*/\s*2\.5\s*\|\s*Biology:\s*([0-9.]+)\s*/\s*2\.0\s*\|\s*Reproducibility:\s*([0-9.]+)\s*/\s*2\.0", body, re.I)
    scores = {}
    tier = ""
    if m_top and m_bd:
        tier = m_top.group(2).strip()
        scores = {
            "rigor": float(m_bd.group(1)),
            "claims": float(m_bd.group(2)),
            "biology": float(m_bd.group(3)),
            "reproducibility": float(m_bd.group(4)),
            "overall": float(m_top.group(1)),
        }
    meta = {
        "id": "MANUSCRIPT_META_V2",
        "pmid": "",
        "doi": "",
        "url": "https://github.com/veg/BARS",
        "title": "Auditing biomedical literature with blinded AI peer review (v2 Blinded Self-Audit)",
        "authors": "Kosakovsky Pond SL, Pond SJK, Weaver S, Zehr JD, Martin DP, Nekrutenko A.",
        "authors_short": "Kosakovsky Pond SL et al. (Nekrutenko A.)",
        "venue": "bioRxiv v2 Working Manuscript Draft (2026)",
        "year": 2026,
        "cohort": "Self-Audit",
        "cohort_id": "META_V2",
        "anon_id": "MANUSCRIPT_META_V2",
        "domain": "Metascience & Biomedical Peer Review",
        "reviewed_at": datetime.now(timezone.utc).isoformat(),
        "scores": scores,
        "tier": tier,
        "model": "gemini-4-neon-high",
        "rubric_version": "REVIEW_TEMPLATE v1.1",
        "telemetry": {
            "conversation_id": payload.get("conversation_id"),
            "duration_seconds": payload.get("duration_seconds"),
            "num_turns": payload.get("num_turns"),
            "usage": payload.get("usage"),
        },
    }
    (OUT_DIR / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved MANUSCRIPT_META_V2 review ({scores}, {tier}, turns={payload.get('num_turns')}, {payload.get('duration_seconds'):.1f}s)")


if __name__ == "__main__":
    main()

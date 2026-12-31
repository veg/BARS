#!/usr/bin/env python3
"""WS2: Fast batched discovery of 2024-2026 OA primary articles retracted for internal technical/statistical/methodological defects."""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OUT = Path("/tmp/a2_candidates.json")
cat = json.loads(Path("/Users/sergei/Development/gemini-reviews/catalog.json").read_text(encoding="utf-8"))
USED = {r.get("pmcid") for r in cat["records"] if r.get("pmcid")}

GOOD_FLAW = re.compile(
    r"statistical\s+error|methodolog\w*\s+(?:error|flaw|issue|defect|limitation)|calculation\s+error|computational\s+error|"
    r"data[- ]?leak|coding\s+error|software\s+(?:error|bug)|algorithm\s+error|code\s+(?:error|bug)|"
    r"incorrect\s+(?:data|dataset|analysis|code|calculation|method|model|result|table|statistic|sample|assign|classif|formula|equation)|"
    r"flawed\s+(?:analysis|method|model|data|statistical|design)|invalid\s+(?:analysis|method|model|data|statistical|conclusion|result|assump)|"
    r"error(?:s)?\s+in\s+(?:the\s+)?(?:analysis|data|code|calculation|method|model|result|table|statistic|processing|classification|pipeline|study\s+design|computational|normalization|scaling|script|workflow|experimental|statistical)|"
    r"not\s+reproduc|unable\s+to\s+reproduc|failed\s+to\s+reproduc|could\s+not\s+reproduc|cannot\s+reproduc|"
    r"mislabel|contaminat|confound|sample\s+swap|wrong\s+(?:dataset|cohort|sample|strain|species|model|reference|group|label|cell\s+line)|"
    r"major\s+error|fundamental\s+error|critical\s+error|serious\s+error|unreliable\s+(?:data|analysis|result|finding|conclusion)|"
    r"inaccurate\s+(?:data|analysis|result|calculation|finding)|bias\s+in\s+the\s+analysis|batch\s+effect|"
    r"unvalidated|false\s+positive|missing\s+control|incorrectly\s+classified|incorrectly\s+labeled|"
    r"erroneous\s+(?:data|analysis|result|calculation|statistic)|raw\s+data.*discrepanc|discrepanc.*(?:data|result|analysis|table|statistic)|"
    r"wrongly\s+(?:included|excluded|analyzed|classified)|miscalculat|misinterpret|corrupted\s+data|coding\s+mistake|bugs?\s+in",
    re.I,
)
BAD_REASON = re.compile(
    r"compromised\s+peer[- ]review|manipulat\w*\s+peer[- ]review|paper\s+mill|"
    r"plagiari|image\s+duplicat|western\s+blot|duplicat\w*\s+(?:image|band|panel|figure|blot|histolog|gel|micrograph)|"
    r"manipulat\w*\s+(?:image|figure|blot|panel)|fake\s+peer|duplicate\s+publication|redundant\s+publication|"
    r"systematic\s+manipulation\s+of\s+the\s+publication|third[- ]party\s+paper|purchased\s+authorship|"
    r"tortured\s+phrases|flow\s+cytometry.*duplicat|panels?\s+.*duplicated|images?\s+.*reused|"
    r"without\s+(?:proper\s+)?(?:ethical\s+approval|informed\s+consent|permission|authorization)",
    re.I,
)
BARS_AUTHORS = ["kosakovsky pond", "nekrutenko", "martin dp", "weaver s", "zehr j"]


def fetch_json(url: str, timeout: int = 25) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "BARS-v2-audit/1.0"})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", errors="ignore"))


def fetch_text(url: str, timeout: int = 35) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "BARS-v2-audit/1.0"})
    return urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", errors="ignore")


def batch_fetch_notice_bodies(pmcids: list[str], chunk_size: int = 40) -> dict[str, str]:
    out: dict[str, str] = {}
    for i in range(0, len(pmcids), chunk_size):
        chunk = [p.replace("PMC", "") for p in pmcids[i : i + chunk_size]]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(chunk)}&retmode=xml"
        try:
            raw = fetch_text(url, timeout=40)
            root = ET.fromstring(raw)
            for art in root.findall(".//article"):
                pmcid = None
                for aid in art.findall(".//article-meta/article-id"):
                    ptype = (aid.attrib.get("pub-id-type") or "").lower()
                    if ptype in ("pmcid", "pmc") and aid.text:
                        val = aid.text.strip()
                        pmcid = val if val.startswith("PMC") else f"PMC{val}"
                        break
                if not pmcid:
                    continue
                body = art.find("body")
                if body is not None:
                    txt = re.sub(r"\s+", " ", " ".join(body.itertext())).strip()
                else:
                    abst = art.find(".//abstract")
                    txt = re.sub(r"\s+", " ", " ".join(abst.itertext())).strip() if abst is not None else ""
                if txt:
                    out[pmcid] = txt
        except Exception as e:
            print(f"  efetch chunk {i}-{i+len(chunk)} error: {e}", flush=True)
        print(f"  Fetched bodies: {min(i+chunk_size, len(pmcids))}/{len(pmcids)} (got {len(out)})", flush=True)
        time.sleep(0.4)
    return out


def batch_fetch_targets(pmids: list[str], chunk_size: int = 35) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for i in range(0, len(pmids), chunk_size):
        chunk = pmids[i : i + chunk_size]
        q = "SRC:MED AND (" + " OR ".join(f"EXT_ID:{p}" for p in chunk) + ")"
        url = (
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
            + urllib.parse.quote(q)
            + "&format=json&pageSize=100&resultType=core"
        )
        try:
            d = fetch_json(url, timeout=25)
            for r in d.get("resultList", {}).get("result", []):
                if r.get("pmid"):
                    out[str(r["pmid"])] = r
        except Exception as e:
            print(f"  target chunk {i}-{i+len(chunk)} error: {e}", flush=True)
        time.sleep(0.15)
    return out


def main() -> None:
    queries = [
        'IN_EPMC:Y AND OPEN_ACCESS:Y AND PUB_YEAR:[2025 TO 2026] AND (TITLE:"Retraction:" OR TITLE:"Retraction Note:" OR TITLE:"Retraction" OR PUB_TYPE:"Retraction of Publication")',
        'IN_EPMC:Y AND OPEN_ACCESS:Y AND PUB_YEAR:[2025 TO 2026] AND (TITLE:"Expression of Concern" OR PUB_TYPE:"Expression of Concern")',
    ]
    notices: list[dict] = []
    seen: set[str] = set()
    for q in queries:
        cursor = "*"
        d = {}
        for _ in range(30):
            url = (
                "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
                + urllib.parse.quote(q)
                + "&format=json&pageSize=250&resultType=core&cursorMark="
                + urllib.parse.quote(cursor)
            )
            d = fetch_json(url, timeout=25)
            batch = d.get("resultList", {}).get("result", [])
            if not batch:
                break
            for n in batch:
                p = n.get("pmcid")
                if p and p not in seen:
                    seen.add(p)
                    notices.append(n)
            nc = d.get("nextCursorMark")
            if not nc or nc == cursor:
                break
            cursor = nc
        print(f"Collected {len(notices)} unique notices (hitCount={d.get('hitCount')})", flush=True)

    # Filter locally to notices targeting 2024-2026 papers
    recent: list[tuple[dict, str, str]] = []
    for n in notices:
        pmcid = n.get("pmcid")
        if not pmcid:
            continue
        cc_list = (n.get("commentCorrectionList") or {}).get("commentCorrection") or []
        for cc in cc_list:
            ctype = (cc.get("type") or "").lower()
            ref = cc.get("reference") or ""
            if ("retraction of" in ctype or "expression of concern" in ctype) and re.search(r"\b(?:2024|2025|2026)\b", ref):
                tid = str(cc.get("id") or "").strip()
                if tid:
                    recent.append((n, tid, ctype))
                    break
    print(f"Notices targeting 2024-2026 papers: {len(recent)} / {len(notices)}", flush=True)

    # Fetch notice full-text bodies in batches via NCBI efetch
    bodies = batch_fetch_notice_bodies([n["pmcid"] for n, _, _ in recent], chunk_size=40)

    # Filter by technical/methodological defect keywords
    passed: list[tuple[dict, str, str, str]] = []
    for n, tid, ctype in recent:
        pmcid = n["pmcid"]
        snip = bodies.get(pmcid) or re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", n.get("abstractText") or "")).strip()
        if len(snip) < 60:
            continue
        if GOOD_FLAW.search(snip) and not BAD_REASON.search(snip):
            passed.append((n, tid, ctype, snip))
    print(f"Notices passing GOOD_FLAW & !BAD_REASON: {len(passed)}", flush=True)

    # Batch-fetch target article metadata
    uniq_pmids = sorted({tid for _, tid, _, _ in passed})
    targets = batch_fetch_targets(uniq_pmids, chunk_size=35)
    print(f"Resolved target metadata: {len(targets)} / {len(uniq_pmids)}", flush=True)

    hits: list[dict] = []
    for n, tid, ctype, snip in passed:
        tr = targets.get(tid)
        if not tr:
            continue
        tpmcid = tr.get("pmcid")
        tyr = str(tr.get("pubYear") or "")
        if not tpmcid or tpmcid in USED or tr.get("isOpenAccess") != "Y" or tyr not in ("2024", "2025", "2026"):
            continue
        if any(b in (tr.get("authorString") or "").lower() for b in BARS_AUTHORS):
            continue
        title = re.sub(r"^(?:RETRACTED:\s*|\[RETRACTED\]\s*|WITHDRAWN:\s*)", "", (tr.get("title") or "").strip(), flags=re.I)
        ji = (tr.get("journalInfo") or {}).get("journal") or {}
        jname = ji.get("medlineAbbreviation") or ji.get("title") or tr.get("journalTitle") or ""
        hits.append({
            "pmcid": tpmcid,
            "pmid": tr.get("pmid"),
            "doi": tr.get("doi"),
            "year": int(tyr),
            "citedByCount": int(tr.get("citedByCount") or 0),
            "journal": jname,
            "title": title,
            "authors": tr.get("authorString"),
            "notice_type": "expression_of_concern" if "expression" in ctype else "retraction",
            "notice_pmcid": n["pmcid"],
            "notice_doi": n.get("doi"),
            "notice_year": int(str(n.get("pubYear") or 0)),
            "notice_text": snip[:1600],
        })

    uniq = {h["pmcid"]: h for h in hits}
    final = sorted(uniq.values(), key=lambda x: (x["citedByCount"], -x["year"]))
    OUT.write_text(json.dumps(final, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nSaved {len(final)} unique technical retraction/EoC candidates -> {OUT}", flush=True)
    for idx, h in enumerate(final[:40], 1):
        print(f"[{idx:2d}] {h['pmcid']} ({h['year']}, c={h['citedByCount']}, {h['notice_type']}) | {h['journal']} | {h['title'][:70]}", flush=True)


if __name__ == "__main__":
    main()

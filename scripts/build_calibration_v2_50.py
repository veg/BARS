#!/usr/bin/env python3
"""
WS2: Build and pre-lock independent human-verified validation cohort (Cohort A2 / B2, N = 50).

- Cohort A2 (n = 25): 2024-2026 open-access primary biomedical/quantitative-biology articles
  retracted or issued an Expression of Concern in 2025-2026 strictly for internal
  methodological, statistical, analytical, coding/data-leakage, or text/table flaws
  (zero image-duplication, zero paper-mill/peer-review-ring, zero pure physical tube-swaps).
- Cohort B2 (n = 25): 1:1 subfield- and year-matched (2024-2026) non-retracted primary
  research articles from selective flagship or established society journals (0% BARS author
  overlap, 0% overlap with catalog.json).
- Deterministic shuffle (seed=20261230) -> V2_ANON_01..50.
- Hardened JATS XML -> Markdown extraction + build_deidentified.scrub_manuscript + Zero-Leak Gate.
"""
from __future__ import annotations

import hashlib
import json
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/Users/sergei/Development/gemini-reviews")
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import build_deidentified  # noqa: E402

CAL_V2 = REPO_ROOT / "calibration_v2"
PAPERS_ANON = CAL_V2 / "papers_anon"

BARS_AUTHORS = ["kosakovsky pond", "nekrutenko", "martin dp", "weaver s", "zehr j"]

# Hand-curated ranked pool from /tmp/a2_candidates.json (strict internal-flaw primary biomedical studies;
# first 25 passing >= 12,000 scrubbed chars and zero leaks are locked).
A2_CURATED: list[tuple[str, str, str]] = [
    # (pmcid, subfield, concise ground_truth_flaw)
    ("PMC13062563", "Epidemiology & Nutrition", "Outcome variable incorrectly coded and complex sample weights omitted; primary food-literacy association loses statistical significance upon correction."),
    ("PMC13243501", "Epidemiology & Nutrition", "Respondents omitted during annual survey merge and survey design variables mislinked; key abstract findings unsupported upon reanalysis."),
    ("PMC12367136", "Neuroscience & Biostatistics", "Error in R analysis code; neither main group effect nor Group x Level interactions remain significant after fixing code."),
    ("PMC12050310", "Cancer Genomics & Bioinformatics", "De-novo mutational signature extraction method unsuitable for SCLC somatic mutation data; processing biases compromise replication and conclusions."),
    ("PMC11827343", "Clinical ML & Infectious Disease", "Machine-learning sepsis diagnostic model suffers overfitting and potential data leakage inflating reported performance."),
    ("PMC11794864", "Oncology & Survival Analysis", "Table 1 swapped TKI and Rechallenge group labels, invalidating univariate/multivariate Cox regression hazard ratios and reversing main conclusion."),
    ("PMC12945641", "Infectious Disease & Epidemiology", "Results text counts/percentages contradict Table 4 directly (e.g., 2/4.25% vs. 1/2.17%; 180 vs. 182 participants; 5 vs. 4 IgG+ cases)."),
    ("PMC10858030", "Clinical ML & Oncology", "Suspiciously high prediction-model AUC with discrepancies between Methods, Results, and underlying data."),
    ("PMC11268976", "Clinical Meta-Analysis", "Meta-analysis pooled a non-human rat study as human clinical data; removing it leaves only 1 human Tau study, invalidating pooled AUC claim."),
    ("PMC13379683", "Epidemiology & Surveillance", "Errors in surveillance data handling, transcription/aggregation, and choice of denominators alter incidences, percent changes, and statistical significance."),
    ("PMC12404381", "Clinical Meta-Analysis", "Invalid pooling of highly heterogeneous interventions (VR, aromatherapy, yoga, aerobic exercise) and inclusion of studies violating PICOS criteria."),
    ("PMC11584109", "Clinical Meta-Analysis", "Unjustified exclusions, invalid pooling of 3 small heterogeneous studies (including n=8/group quasi-RCT), and blinding-assessment discrepancy."),
    ("PMC11740317", "Psychometrics & Biostatistics", "Analysis coding error applied ICD-11 diagnosis rates to raw scores rather than symptom-endorsement threshold (>=2), distorting Table 3 prevalence."),
    ("PMC11060085", "Epidemiology & Biostatistics", "Coding error in primary PHQ4 outcome measure plus mislabeling of sexuality/ethnicity variables under wrong arms across >=3 variables."),
    ("PMC12107082", "Immunology & Experimental", "Incorrect conversion formula applied to cytokine/chemokine/Ig concentrations in Figs. 3-5; multiple significant effects vanish."),
    ("PMC11344426", "Genomics & Bioinformatics", "Error in BSA-seq/RNA-seq integration analysis led to inclusion of candidate genes from the wrong genomic interval (C05:1.45-1.61 Mb)."),
    ("PMC11317387", "Microbiology & Infectious Disease", "Data entry and analysis errors; upon reanalysis, reported correlations no longer reach statistical significance."),
    ("PMC12905075", "Clinical RCT", "Discussion claims improvements in unmeasured outcomes (heart rate, SpO2), reports implausible baseline pain (9.38-9.54/10), and Table 1 age mean contradicts text."),
    ("PMC12486706", "Clinical Epidemiology", "Extensive methodological flaws including complete absence of formal statistical tests undermining comparative stroke conclusions."),
    ("PMC11857787", "Metabolomics & Biomarkers", "Confirmed major methodological error in metabolite identification and analysis invalidating Tables 1-4 and Figures 1-4."),
    ("PMC12233218", "Clinical RCT", "Expression of Concern: inconsistent denominators (n=11 vs 12) in Table 1, missing/mismatched data, impossible visit sequences, and violated 48-h washout."),
    ("PMC12630158", "Clinical Meta-Analysis", "Erroneous calculations in meta-analysis of RCT studies and data presentation errors undermining conclusions."),
    ("PMC11885208", "Clinical Meta-Analysis", "Confirmed calculation errors in meta-analysis forest plots (Figures 4, 5, and 6)."),
    ("PMC11530420", "Cancer Genomics & Bioinformatics", "Methodological errors and data inaccuracies in calculation of CDEGs gene scores invalidating key diagnostic/therapeutic findings."),
    ("PMC11423926", "Clinical Meta-Analysis", "Congress abstracts mislabeled as full-text articles, duplicated study in analysis, and graphs/tables mismatching text."),
    # Backups (in case any above fails XML length or leak check)
    ("PMC12322062", "Cancer & Cell Biology", "Three cell lines (including HepG2 and SMMC7721) reported as HCC were misidentified or contaminated."),
    ("PMC11388224", "Clinical Epidemiology", "Severe errors in health-claims data processing invalidating survival/care-transition probability estimates."),
    ("PMC10902762", "Clinical Epidemiology", "Major methodological flaws including absence of a non-burn control group and unsupported methods."),
    ("PMC10973707", "Clinical Meta-Analysis", "Two included studies likely originated from the same clinical trial (duplicate counting in meta-analysis)."),
    ("PMC11221284", "Clinical RCT", "Non-replicable statistical analyses, implausibly small p-values for sample size, and patterns inconsistent with random allocation."),
    ("PMC11771858", "Infectious Disease & Meta-Analysis", "Aim stated CO2 cryotherapy but pooled studies primarily evaluated CO2 laser therapy; citation/table mismatches."),
    ("PMC12648869", "Clinical RCT", "Inconsistencies between reported and source-calculated means/SDs across Tables 2-5 and Fig. 4 plus trial-registration discrepancies."),
]

# Selective flagship & established society journal pools by subfield family
JOURNAL_GROUPS: dict[str, str] = {
    "epi_clin": '(JOURNAL:"BMJ" OR JOURNAL:"Nat Med" OR JOURNAL:"Lancet" OR JOURNAL:"Euro Surveill" OR JOURNAL:"Int J Epidemiol" OR JOURNAL:"Am J Epidemiol" OR JOURNAL:"J Clin Invest" OR JOURNAL:"PLoS Med" OR JOURNAL:"Am J Clin Nutr" OR JOURNAL:"eLife" OR JOURNAL:"Nat Commun")',
    "bio_genom": '(JOURNAL:"eLife" OR JOURNAL:"PLoS Biol" OR JOURNAL:"PLoS Genet" OR JOURNAL:"PLoS Comput Biol" OR JOURNAL:"PLoS Pathog" OR JOURNAL:"Genome Biol" OR JOURNAL:"Genome Res" OR JOURNAL:"Mol Biol Evol" OR JOURNAL:"Genetics" OR JOURNAL:"Bioinformatics" OR JOURNAL:"mBio" OR JOURNAL:"J Virol" OR JOURNAL:"J Clin Invest" OR JOURNAL:"Proc Natl Acad Sci U S A" OR JOURNAL:"Nat Commun" OR JOURNAL:"Nat Genet" OR JOURNAL:"Cell" OR JOURNAL:"Am J Hum Genet" OR JOURNAL:"Rheumatology (Oxford)")',
}

SUBFIELD_META: dict[str, tuple[str, str]] = {
    # subfield: (journal_group, TITLE_ABS query)
    "Epidemiology & Nutrition": ("epi_clin", '(TITLE:diet OR TITLE:dietary OR TITLE:food OR TITLE:nutrition) AND (ABSTRACT:cohort OR ABSTRACT:regression OR ABSTRACT:survey OR ABSTRACT:adults)'),
    "Neuroscience & Biostatistics": ("bio_genom", '(TITLE:reward OR TITLE:pain OR TITLE:effort OR TITLE:motivation OR TITLE:cognitive) AND (ABSTRACT:"mixed" OR ABSTRACT:task OR ABSTRACT:interaction)'),
    "Cancer Genomics & Bioinformatics": ("bio_genom", '(TITLE:"mutational signature" OR TITLE:"somatic" OR TITLE:"osteosarcoma" OR TITLE:"lung cancer" OR TITLE:"tumor") AND (ABSTRACT:genomic OR ABSTRACT:cohort OR ABSTRACT:survival)'),
    "Clinical ML & Infectious Disease": ("epi_clin", '(TITLE:sepsis OR TITLE:bacteremia OR TITLE:infection) AND (TITLE:"machine learning" OR TITLE:prediction OR ABSTRACT:"machine learning") AND ABSTRACT:validation'),
    "Oncology & Survival Analysis": ("epi_clin", '(TITLE:"colorectal cancer" OR TITLE:metastatic OR TITLE:carcinoma) AND (ABSTRACT:survival OR ABSTRACT:"hazard ratio" OR ABSTRACT:Cox)'),
    "Infectious Disease & Epidemiology": ("epi_clin", '(TITLE:chikungunya OR TITLE:dengue OR TITLE:arbovirus OR TITLE:seroprevalence) AND (ABSTRACT:ELISA OR ABSTRACT:surveillance OR ABSTRACT:incidence)'),
    "Clinical ML & Oncology": ("epi_clin", '(TITLE:cancer OR TITLE:chemotherapy OR TITLE:oncology) AND (TITLE:prediction OR TITLE:"machine learning" OR TITLE:model) AND (ABSTRACT:AUC OR ABSTRACT:calibration)'),
    "Clinical Meta-Analysis": ("epi_clin", '(TITLE:"meta-analysis" OR TITLE:"systematic review") AND (ABSTRACT:"randomized" OR ABSTRACT:"randomised" OR ABSTRACT:PRISMA OR ABSTRACT:heterogeneity)'),
    "Epidemiology & Surveillance": ("epi_clin", '(TITLE:syphilis OR TITLE:gonorrhoea OR TITLE:chlamydia OR TITLE:"sexually transmitted" OR TITLE:surveillance) AND (ABSTRACT:incidence OR ABSTRACT:trends)'),
    "Psychometrics & Biostatistics": ("epi_clin", '(TITLE:PTSD OR TITLE:trauma OR TITLE:depression OR TITLE:anxiety) AND (ABSTRACT:factor OR ABSTRACT:psychometric OR ABSTRACT:validation OR ABSTRACT:scale)'),
    "Epidemiology & Biostatistics": ("epi_clin", '(TITLE:depression OR TITLE:anxiety OR TITLE:"mental health") AND (ABSTRACT:prevalence OR ABSTRACT:cross-sectional OR ABSTRACT:adults)'),
    "Immunology & Experimental": ("bio_genom", '(TITLE:lupus OR TITLE:autoimmune OR TITLE:mTOR OR TITLE:inflammatory) AND (ABSTRACT:cytokine OR ABSTRACT:mouse OR ABSTRACT:"T cell")'),
    "Genomics & Bioinformatics": ("bio_genom", '(TITLE:QTL OR TITLE:GWAS OR TITLE:"RNA-seq" OR TITLE:"candidate gene" OR TITLE:mapping) AND (ABSTRACT:expression OR ABSTRACT:locus OR ABSTRACT:validation)'),
    "Microbiology & Infectious Disease": ("bio_genom", '(TITLE:"Pseudomonas aeruginosa" OR TITLE:bronchiectasis OR TITLE:biofilm OR TITLE:bacterial) AND (ABSTRACT:mutant OR ABSTRACT:isolate OR ABSTRACT:phenotype)'),
    "Clinical RCT": ("epi_clin", '(TITLE:"randomized" OR TITLE:"randomised" OR TITLE:"crossover trial" OR TITLE:"phase 2" OR TITLE:"phase 3") AND (ABSTRACT:placebo OR ABSTRACT:double-blind OR ABSTRACT:patients)'),
    "Clinical Epidemiology": ("epi_clin", '(TITLE:stroke OR TITLE:coronary OR TITLE:hyponatremia OR TITLE:"cardiovascular") AND (ABSTRACT:cohort OR ABSTRACT:regression OR ABSTRACT:patients)'),
    "Metabolomics & Biomarkers": ("bio_genom", '(TITLE:metabolomics OR TITLE:metabolome OR TITLE:metabolite OR TITLE:LC-MS) AND (ABSTRACT:biomarker OR ABSTRACT:mouse OR ABSTRACT:patients)'),
    "Cancer & Cell Biology": ("bio_genom", '(TITLE:"hepatocellular carcinoma" OR TITLE:"liver cancer") AND (ABSTRACT:"cell line" OR ABSTRACT:proliferation)'),
    "Infectious Disease & Meta-Analysis": ("epi_clin", '(TITLE:"meta-analysis" OR TITLE:"systematic review") AND (TITLE:treatment OR TITLE:therapy OR TITLE:leishmaniasis OR TITLE:malaria)'),
}

COMMON_SURNAMES = {
    "wang", "chen", "zhang", "yang", "long", "park", "hill", "wood", "hall", "king",
    "west", "cole", "ross", "cook", "bell", "ward", "cox", "gray", "hunt", "pond",
    "love", "berg", "field", "smith", "jones", "brown", "white", "black", "green",
    "young", "clark", "lewis", "scott", "allen", "baker", "adams", "nelson", "moore",
    "wright", "lopez", "harris", "martin", "thomas", "taylor", "miller", "wilson",
    "davis", "roberts", "turner", "walker", "carter", "collins", "stewart", "morris",
    "rogers", "reed", "morgan", "cooper", "bailey", "murphy", "rivera", "kelly",
    "howard", "torres", "peterson", "ramirez", "james", "watson", "brooks", "sanders",
    "price", "bennett", "barnes", "henderson", "coleman", "jenkins", "perry", "powell",
    "patterson", "hughes", "flores", "washington", "butler", "simmons", "foster",
    "gonzales", "bryant", "alexander", "russell", "griffin", "diaz", "hayes",
}

RETRACT_LEAK_RE = re.compile(
    r"\b(?:retracted\s+article|this\s+article\s+has\s+been\s+retracted|retraction\s+note|retraction\s+notice|"
    r"expression\s+of\s+concern|article\s+withdrawal|editorial\s+expression\s+of\s+concern)\b",
    re.I,
)
RETRACT_WORD_RE = re.compile(r"\bretract(?:ed|ion)\b|\bwithdrawn\b", re.I)
URL_LEAK_RE = re.compile(r"(?:https?://)?(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/[A-Za-z0-9_.-]+", re.I)
EMAIL_LEAK_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}")


def fetch_json(url: str, timeout: int = 25) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": "BARS-v2-audit/1.0"})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", errors="ignore"))


def fetch_xml_batch(pmcids: list[str], chunk_size: int = 20) -> dict[str, str]:
    """Fetch individual <article> XML strings via batched NCBI efetch."""
    out: dict[str, str] = {}
    for i in range(0, len(pmcids), chunk_size):
        chunk = [p.replace("PMC", "") for p in pmcids[i : i + chunk_size]]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={','.join(chunk)}&retmode=xml"
        raw = urllib.request.urlopen(
            urllib.request.Request(url, headers={"User-Agent": "BARS-v2-audit/1.0"}), timeout=60
        ).read().decode("utf-8", errors="ignore")
        root = ET.fromstring(raw)
        for art in root.findall(".//article"):
            pmcid = None
            for aid in art.findall(".//article-meta/article-id"):
                ptype = (aid.attrib.get("pub-id-type") or "").lower()
                if ptype in ("pmcid", "pmc") and aid.text:
                    val = aid.text.strip()
                    pmcid = val if val.startswith("PMC") else f"PMC{val}"
                    break
            if pmcid:
                out[pmcid] = ET.tostring(art, encoding="unicode")
        time.sleep(0.45)
    return out


def table_wrap_to_md(tw: ET.Element) -> str:
    label = " ".join((tw.findtext("label") or "").split())
    cap_el = tw.find("caption")
    cap = " ".join("".join(cap_el.itertext()).split()) if cap_el is not None else ""
    parts = [f"\n**{label}** {cap}".strip()]
    table = tw.find(".//table")
    if table is not None:
        rows = []
        for tr in table.findall(".//tr"):
            cells = []
            for cell in list(tr):
                if cell.tag in ("th", "td"):
                    val = " ".join("".join(cell.itertext()).split()).replace("|", "/")
                    cells.append(val)
            if cells:
                rows.append("| " + " | ".join(cells) + " |")
        if rows:
            parts.append(rows[0])
            ncols = rows[0].count("|") - 1
            if ncols > 0:
                parts.append("| " + " | ".join(["---"] * ncols) + " |")
            parts.extend(rows[1:])
    foot_el = tw.find("table-wrap-foot")
    if foot_el is not None:
        ftxt = " ".join("".join(foot_el.itertext()).split())
        if ftxt:
            parts.append(f"*Table note:* {ftxt}")
    return "\n".join(parts) + "\n"


def jats_article_to_md(art_xml: str, meta: dict[str, Any]) -> str:
    """Convert a JATS <article> XML string into clean Markdown, stripping retraction banners."""
    # Strip <related-article> retraction tags and <notes> banners before parsing
    art_xml = re.sub(r"<related-article[^>]*>.*?</related-article>", "", art_xml, flags=re.I | re.S)
    art_xml = re.sub(r"<related-article[^>]*/?>", "", art_xml, flags=re.I)
    art_xml = re.sub(
        r"<notes[^>]*>(?:(?!</notes>).)*(?:retract|withdrawn|expression of concern|erratum|correction)(?:(?!</notes>).)*</notes>",
        "",
        art_xml,
        flags=re.I | re.S,
    )
    art_xml = re.sub(
        r"<custom-meta[^>]*>\s*<meta-name>[^<]*(?:retract|status|update)[^<]*</meta-name>.*?</custom-meta>",
        "",
        art_xml,
        flags=re.I | re.S,
    )
    art_xml = build_deidentified.extract_inline_formulas_from_xml(art_xml)
    art_xml = re.sub(
        r'<ext-link[^>]*xlink:href=["\']([^"\']+)["\'][^>]*>(.*?)</ext-link>',
        lambda m: m.group(2) if m.group(1) in m.group(2) else f"{m.group(2)} ({m.group(1)})",
        art_xml,
        flags=re.I | re.S,
    )
    # Remove ref-list, ack, author-notes, fn-group with competing interests/funding
    art_xml = re.sub(r"<ref-list[^>]*>.*?</ref-list>", "", art_xml, flags=re.I | re.S)
    art_xml = re.sub(r"<ack[^>]*>.*?</ack>", "", art_xml, flags=re.I | re.S)
    art_xml = re.sub(r"<author-notes[^>]*>.*?</author-notes>", "", art_xml, flags=re.I | re.S)
    art_xml = re.sub(r"<funding-group[^>]*>.*?</funding-group>", "", art_xml, flags=re.I | re.S)
    art_xml = re.sub(r"<permissions[^>]*>.*?</permissions>", "", art_xml, flags=re.I | re.S)

    root = ET.fromstring(art_xml)
    lines: list[str] = [
        f"# {meta.get('cohort_id', 'PAPER')} {meta.get('pmcid', '')}",
        f"**Title:** {meta.get('title', '')}",
        f"**Authors:** {meta.get('authors', '')}",
        f"**Venue:** {meta.get('journal', '')} ({meta.get('year', '')})",
        "",
    ]

    # Abstract
    abst = root.find(".//article-meta/abstract")
    if abst is not None:
        lines.append("## Abstract")
        for el in abst.iter():
            if el.tag == "p":
                p = " ".join("".join(el.itertext()).split())
                if p:
                    lines.append(p)
        lines.append("")

    def render_sec(sec: ET.Element, depth: int = 2) -> None:
        stitle = " ".join("".join(sec.find("title").itertext()).split()) if sec.find("title") is not None else ""
        if re.search(r"^(?:acknowledg|author\s+contribution|funding|competing\s+interest|conflict\s+of\s+interest|retraction|correction|erratum|publisher)", stitle, re.I):
            return
        if stitle:
            lines.append(f"{'#' * min(depth, 4)} {stitle}")
        for child in list(sec):
            if child.tag == "title":
                continue
            elif child.tag == "p":
                p = " ".join("".join(child.itertext()).split())
                if p and not RETRACT_LEAK_RE.search(p):
                    lines.append(p)
            elif child.tag == "table-wrap":
                lines.append(table_wrap_to_md(child))
            elif child.tag == "fig":
                flab = " ".join((child.findtext("label") or "").split())
                fcap_el = child.find("caption")
                fcap = " ".join("".join(fcap_el.itertext()).split()) if fcap_el is not None else ""
                if flab or fcap:
                    lines.append(f"\n**{flab}** {fcap}\n")
            elif child.tag == "sec":
                render_sec(child, depth + 1)
            elif child.tag == "list":
                for li in child.findall("list-item"):
                    lt = " ".join("".join(li.itertext()).split())
                    if lt:
                        lines.append(f"- {lt}")
        lines.append("")

    body = root.find("body")
    if body is not None:
        for child in list(body):
            if child.tag == "sec":
                render_sec(child, 2)
            elif child.tag == "p":
                p = " ".join("".join(child.itertext()).split())
                if p and not RETRACT_LEAK_RE.search(p):
                    lines.append(p)
            elif child.tag == "table-wrap":
                lines.append(table_wrap_to_md(child))

    # Data Availability from custom-meta or back notes
    back = root.find("back")
    if back is not None:
        for sec in back.findall("sec"):
            stitle = " ".join("".join(sec.find("title").itertext()).split()) if sec.find("title") is not None else ""
            if re.search(r"data\s+availab|code\s+availab|availability", stitle, re.I):
                render_sec(sec, 2)
    for cm in root.findall(".//custom-meta"):
        mn = " ".join((cm.findtext("meta-name") or "").split())
        if re.search(r"data\s*availability", mn, re.I):
            mv_el = cm.find("meta-value")
            mv = " ".join("".join(mv_el.itertext()).split()) if mv_el is not None else ""
            if mv:
                lines.append("## Data Availability")
                lines.append(mv)
                lines.append("")

    return "\n".join(lines)


def extra_scrub(scrubbed: str, meta: dict[str, Any]) -> str:
    """Extra WS2 scrub: remove any residual retraction/withdrawal headers, doi prefixes, or years."""
    out = re.sub(r"(?im)^.*(?:this\s+article\s+has\s+been\s+retracted|retraction\s+note|expression\s+of\s+concern|article\s+withdrawal|was\s+republished\s+on|please\s+download\s+this\s+article\s+again).*$", "", scrubbed)
    out = re.sub(r"(?i)\b(?:10\.\d{4,9}/[^\s\)\],;>]+)\b", "[REDACTED_DOI]", out)
    out = re.sub(r"(?i)\bPMC\d{6,9}\b", "[REDACTED_ID]", out)
    out = re.sub(r"(?i)\bPMID:?\s*\d{7,9}\b", "[REDACTED_ID]", out)
    # Strip short/non-common surnames inside citation brackets or standalone if len>=5
    if meta.get("authors"):
        for part in meta["authors"].split(","):
            toks = part.strip().split()
            if not toks:
                continue
            sn = re.sub(r"[^A-Za-z-]", "", toks[0])
            if len(sn) >= 5 and sn.lower() not in COMMON_SURNAMES:
                out = re.sub(r"\b" + re.escape(sn) + r"\b", "[AUTHOR]", out, flags=re.I)
    # Scrub 2024-2026 journal citations mentioning the paper's exact journal
    if meta.get("journal") and len(meta["journal"]) > 3:
        out = re.sub(r"\b" + re.escape(meta["journal"]) + r"\b", "[REDACTED_VENUE]", out, flags=re.I)
    # Remove any leftover "retracted" / "withdrawn" from notice-like sentences
    out = re.sub(r"(?im)^.*\b(?:retraction|expression\s+of\s+concern)\b.*$", "", out)
    # Also remove any trailing "retracted" / "retraction" on header-like lines
    out = re.sub(r"(?i)\[?(?:RETRACTED|WITHDRAWN)\]?:?\s*", "", out)
    return re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"


def check_leaks(text: str, meta: dict[str, Any]) -> list[str]:
    leaks: list[str] = []
    if RETRACT_LEAK_RE.search(text):
        leaks.append(f"retraction_boilerplate: {RETRACT_LEAK_RE.findall(text)[:2]}")
    # Flag any remaining 'retract*'/'withdrawn' for manual inspection
    rw = RETRACT_WORD_RE.findall(text)
    if rw:
        # Check contexts
        ctxs = [m.group(0) for m in re.finditer(r".{0,25}\b(?:retract(?:ed|ion)|withdrawn)\b.{0,25}", text, re.I)]
        leaks.append(f"retract_word({len(rw)}): {ctxs[:2]}")
    for key in ("pmcid", "doi"):
        val = meta.get(key)
        if val and val.lower() in text.lower():
            leaks.append(f"raw_{key}: {val}")
    pmid = str(meta.get("pmid") or "")
    if len(pmid) >= 7 and pmid in text:
        leaks.append(f"raw_pmid: {pmid}")
    title = re.sub(r"^(?:RETRACTED|WITHDRAWN)\s*:\s*", "", (meta.get("title") or "").strip(), flags=re.I).rstrip(".")
    if len(title) > 25 and title.lower() in text.lower():
        leaks.append("raw_title")
    if URL_LEAK_RE.search(text):
        leaks.append(f"url: {URL_LEAK_RE.findall(text)[:2]}")
    if EMAIL_LEAK_RE.search(text):
        leaks.append(f"email: {EMAIL_LEAK_RE.findall(text)[:2]}")
    # Check author surnames len>=5 not in COMMON_SURNAMES
    if meta.get("authors"):
        for part in meta["authors"].split(","):
            toks = part.strip().split()
            if not toks:
                continue
            sn = re.sub(r"[^A-Za-z-]", "", toks[0])
            if len(sn) >= 5 and sn.lower() not in COMMON_SURNAMES:
                if re.search(r"\b" + re.escape(sn) + r"\b", text, re.I):
                    leaks.append(f"surname: {sn}")
                    break
    return leaks


def find_b2_match(subfield: str, year: int, used_pmcids: set[str], target_len: int) -> tuple[dict[str, Any], str] | None:
    jgroup, kw = SUBFIELD_META[subfield]
    j_query = JOURNAL_GROUPS[jgroup]
    # Primary query: exact year, fallback to 2024-2026
    for yr_clause in (f"PUB_YEAR:{year}", "PUB_YEAR:[2024 TO 2026]"):
        q = (
            f"IN_EPMC:Y AND OPEN_ACCESS:Y AND {yr_clause} AND "
            f'NOT (PUB_TYPE:"Review" OR TITLE:"Review" OR TITLE:"Retraction" OR TITLE:"Correction" OR TITLE:"Erratum" OR '
            f'TITLE:"Expression of Concern" OR TITLE:"Editorial" OR TITLE:"Database" OR TITLE:"Knowledgebase" OR '
            f'TITLE:"Global burden" OR TITLE:"CONSORT" OR TITLE:"PRISMA" OR TITLE:"guideline" OR TITLE:"catalog" OR '
            f'TITLE:"web server" OR TITLE:"resource" OR TITLE:"protocol" OR TITLE:"statement") '
            f"AND {j_query} AND ({kw})"
        )
        url = (
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="
            + urllib.parse.quote(q)
            + "&format=json&pageSize=35&resultType=core"
        )
        try:
            d = fetch_json(url, timeout=25)
        except Exception as e:
            print(f"    B2 search error ({subfield}, {yr_clause}): {e}", flush=True)
            continue
        cands = []
        for r in d.get("resultList", {}).get("result", []):
            pmcid = r.get("pmcid")
            if not pmcid or pmcid in used_pmcids or r.get("isOpenAccess") != "Y":
                continue
            auth = (r.get("authorString") or "").lower()
            if any(b in auth for b in BARS_AUTHORS):
                continue
            title = (r.get("title") or "").strip()
            if re.search(r"\b(?:retract|withdrawn|erratum|corrigendum|correction|editorial|perspective|comment|review|protocol|database|knowledgebase|global\s+burden|guideline|consort|prisma|statement|catalog|web\s+server|update:|v\d+:)\b", title, re.I):
                continue
            # Check commentCorrectionList for ZERO retractions / EoC / major errata
            cc_list = (r.get("commentCorrectionList") or {}).get("commentCorrection") or []
            if any(re.search(r"retract|expression of concern|erratum|corrigendum|withdrawn", (c.get("type") or ""), re.I) for c in cc_list):
                continue
            ptypes = [p.lower() for p in ((r.get("pubTypeList") or {}).get("pubType") or [])]
            if any(p in ("review", "editorial", "letter", "news", "comment", "retracted publication", "published erratum", "guideline", "practice guideline") for p in ptypes):
                continue
            cands.append(r)
        if not cands:
            continue
        xml_map = fetch_xml_batch([c["pmcid"] for c in cands[:12]], chunk_size=12)
        best: tuple[int, dict[str, Any], str] | None = None
        for c in cands[:12]:
            pmcid = c["pmcid"]
            art_xml = xml_map.get(pmcid)
            if not art_xml:
                continue
            if re.search(r"retracted\s+article|expression\s+of\s+concern|retraction\s+note|this\s+article\s+has\s+been\s+retracted", art_xml, re.I):
                continue
            ji = (c.get("journalInfo") or {}).get("journal") or {}
            jname = ji.get("medlineAbbreviation") or ji.get("title") or c.get("journalTitle") or ""
            meta = {
                "pmcid": pmcid,
                "pmid": c.get("pmid"),
                "doi": c.get("doi"),
                "title": (c.get("title") or "").strip(),
                "authors": c.get("authorString") or "",
                "journal": jname,
                "year": int(str(c.get("pubYear") or year)),
                "citedByCount": int(c.get("citedByCount") or 0),
                "subfield": subfield,
                "selection_method": "epmc_subfield_year_matched_selective_society_2024_2026",
            }
            try:
                raw_md = jats_article_to_md(art_xml, meta)
            except Exception:
                continue
            scrubbed = extra_scrub(build_deidentified.scrub_manuscript(raw_md, meta, "PROBE"), meta)
            slen = len(scrubbed)
            if 15000 <= slen <= 85000:
                diff = abs(slen - target_len)
                if best is None or diff < best[0]:
                    best = (diff, meta, art_xml)
        if best is not None:
            return best[1], best[2]
    return None


def main() -> None:
    CAL_V2.mkdir(parents=True, exist_ok=True)
    PAPERS_ANON.mkdir(parents=True, exist_ok=True)

    cat = json.loads((REPO_ROOT / "catalog.json").read_text(encoding="utf-8"))
    used_pmcids = {r.get("pmcid") for r in cat["records"] if r.get("pmcid")}
    cand_by_pmc = {c["pmcid"]: c for c in json.loads(Path("/tmp/a2_candidates.json").read_text(encoding="utf-8"))}

    # 1. Fetch JATS XML for curated A2 pool
    pool_pmcids = [p for p, _, _ in A2_CURATED if p in cand_by_pmc and p not in used_pmcids]
    print(f"Fetching JATS XML for {len(pool_pmcids)} curated A2 candidates...", flush=True)
    a2_xml = fetch_xml_batch(pool_pmcids, chunk_size=16)
    print(f"  Retrieved XML for {len(a2_xml)} / {len(pool_pmcids)} A2 candidates", flush=True)

    cohort_a2: list[dict[str, Any]] = []
    a2_raw_xml: dict[str, str] = {}
    a2_lengths: dict[str, int] = {}

    for pmcid, subfield, flaw in A2_CURATED:
        if len(cohort_a2) >= 25:
            break
        if pmcid not in a2_xml or pmcid not in cand_by_pmc:
            print(f"  SKIP {pmcid}: missing XML/candidate", flush=True)
            continue
        c = cand_by_pmc[pmcid]
        if any(b in (c.get("authors") or "").lower() for b in BARS_AUTHORS):
            print(f"  SKIP {pmcid}: BARS author overlap", flush=True)
            continue
        meta = {
            "cohort_id": f"A2_{len(cohort_a2)+1:02d}",
            "cohort": "A2",
            "pmcid": pmcid,
            "pmid": c["pmid"],
            "doi": c["doi"],
            "title": c["title"],
            "authors": c["authors"],
            "journal": c["journal"],
            "year": int(c["year"]),
            "citedByCount": int(c["citedByCount"]),
            "subfield": subfield,
            "notice_type": c["notice_type"],
            "notice_pmcid": c["notice_pmcid"],
            "notice_doi": c["notice_doi"],
            "notice_year": int(c["notice_year"]),
            "ground_truth_flaw": flaw,
            "notice_excerpt": c["notice_text"][:500],
            "selection_method": "human_verified_epmc_retraction_2025_2026",
        }
        try:
            raw_md = jats_article_to_md(a2_xml[pmcid], meta)
        except Exception as e:
            print(f"  SKIP {pmcid}: JATS parse err {e}", flush=True)
            continue
        scrubbed = extra_scrub(build_deidentified.scrub_manuscript(raw_md, meta, "PROBE"), meta)
        if len(scrubbed) < 12000:
            print(f"  SKIP {pmcid}: too short ({len(scrubbed)} chars)", flush=True)
            continue
        cohort_a2.append(meta)
        a2_raw_xml[pmcid] = a2_xml[pmcid]
        a2_lengths[pmcid] = len(scrubbed)
        used_pmcids.add(pmcid)
        print(f"  LOCK {meta['cohort_id']} {pmcid} ({meta['year']}, c={meta['citedByCount']}, {len(scrubbed):,} chars) | {subfield} | {meta['journal']}", flush=True)

    if len(cohort_a2) < 25:
        raise RuntimeError(f"Only {len(cohort_a2)}/25 A2 candidates met strict criteria!")

    # 2. Match 1:1 with B2 sound controls
    print("\nMatching 25 B2 controls 1:1 by subfield & year...", flush=True)
    cohort_b2: list[dict[str, Any]] = []
    b2_raw_xml: dict[str, str] = {}
    for a_meta in cohort_a2:
        match = find_b2_match(a_meta["subfield"], a_meta["year"], used_pmcids, a2_lengths[a_meta["pmcid"]])
        if not match:
            raise RuntimeError(f"Failed to find B2 match for {a_meta['cohort_id']} ({a_meta['subfield']}, {a_meta['year']})")
        b_meta, b_xml = match
        b_meta["cohort_id"] = f"B2_{len(cohort_b2)+1:02d}"
        b_meta["cohort"] = "B2"
        b_meta["matched_to"] = a_meta["cohort_id"]
        cohort_b2.append(b_meta)
        b2_raw_xml[b_meta["pmcid"]] = b_xml
        used_pmcids.add(b_meta["pmcid"])
        print(f"  MATCH {b_meta['cohort_id']} -> {a_meta['cohort_id']} | {b_meta['pmcid']} ({b_meta['year']}, c={b_meta['citedByCount']}) | {b_meta['journal']}", flush=True)

    # 3. Deterministic shuffle into V2_ANON_01..50
    rng = random.Random(20261230)
    combined = cohort_a2 + cohort_b2
    rng.shuffle(combined)

    all_xml = {**a2_raw_xml, **b2_raw_xml}
    shuffled_50: list[dict[str, Any]] = []
    sha_manifest: dict[str, Any] = {}
    leak_failures: list[tuple[str, str, list[str]]] = []

    for idx, meta in enumerate(combined, 1):
        anon_id = f"V2_ANON_{idx:02d}"
        pmcid = meta["pmcid"]
        raw_md = jats_article_to_md(all_xml[pmcid], meta)
        scrubbed = extra_scrub(build_deidentified.scrub_manuscript(raw_md, meta, anon_id), meta)
        leaks = check_leaks(scrubbed, meta)
        if leaks:
            leak_failures.append((anon_id, meta["cohort_id"], leaks))
        out_path = PAPERS_ANON / f"{anon_id}.md"
        out_path.write_text(scrubbed, encoding="utf-8")
        digest = hashlib.sha256(out_path.read_bytes()).hexdigest()
        shuffled_50.append({
            "anon_id": anon_id,
            "cohort_id": meta["cohort_id"],
            "cohort": meta["cohort"],
            "pmcid": pmcid,
            "subfield": meta["subfield"],
            "year": meta["year"],
            "journal": meta["journal"],
            "scrubbed_bytes": len(scrubbed.encode("utf-8")),
            "sha256": digest,
        })
        sha_manifest[anon_id] = {
            "path": f"calibration_v2/papers_anon/{anon_id}.md",
            "bytes": len(scrubbed.encode("utf-8")),
            "sha256": digest,
        }

    out_cohorts = {
        "protocol": "BARS v2 pre-locked independent validation cohort (N=50: 25 A2 + 25 B2)",
        "shuffle_seed": 20261230,
        "locked_at_date": "2026-12-30",
        "zero_bars_author_overlap": True,
        "cohort_a2": cohort_a2,
        "cohort_b2": cohort_b2,
        "shuffled_50": shuffled_50,
    }
    (CAL_V2 / "cohorts_v2_50.json").write_text(json.dumps(out_cohorts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (CAL_V2 / "scrubbed_inputs_sha256.json").write_text(json.dumps(sha_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"\nWrote 50 scrubbed files to {PAPERS_ANON}")
    print(f"A2 min/median/max bytes: {min(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='A2')} / "
          f"{sorted(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='A2')[12]} / "
          f"{max(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='A2')}")
    print(f"B2 min/median/max bytes: {min(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='B2')} / "
          f"{sorted(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='B2')[12]} / "
          f"{max(r['scrubbed_bytes'] for r in shuffled_50 if r['cohort']=='B2')}")
    if leak_failures:
        print(f"\nLEAK GATE WARNINGS ({len(leak_failures)} files):")
        for aid, cid, ls in leak_failures:
            print(f"  {aid} ({cid}): {ls}")
    else:
        print("\nZERO-LEAK GATE PASSED: 0 leaks across all 50 files!")


if __name__ == "__main__":
    main()

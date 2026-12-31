#!/usr/bin/env python3
"""WS5: 3-tier consequentiality stratification of all 385 Experiment 4 AI-only catches."""
import json
import random
import re
from collections import Counter
from pathlib import Path

ROOT = Path("/Users/sergei/Development/gemini-reviews")
OPEN_RES = ROOT / "open_review_exp" / "open_review_results_100.json"
OUT_JSON = ROOT / "open_review_exp" / "ai_only_catches_severity_385.json"

# Tier 1: Conclusion-threatening design, statistical, data-leakage, control, or math validity defects
TIER1_PAT = re.compile(
    r"pseudoreplicat|train[- ]test|data leak|circular\s+(?:feature|selection|validat|cross|analysis|reason|logic|inference|pipeline)|"
    r"overfit|leakage|batch[- ]effect|batch confound|negative control|blank control|extraction control|kitome|"
    r"contamination|carryover|amplicon|missing control|no control|lack(?:ing|s)?\s+(?:a\s+)?(?:negative|blank|baseline|sham|vehicle|appropriate|proper|independent)?\s*control|"
    r"mathematically?\s+impossib|physically?\s+impossib|biophysically?\s+invalid|algebraically\s+degenerate|mathematically\s+contradict|"
    r"impossible\s+(?:p[- ]value|test|chi|f[- ]stat|t[- ]stat|df|count|value|concentrat|ratio|odds|correlat|probabilit|effect|confidence|ci|mean|sd|median|percent|sequencing|depth|autodock|score|node)|"
    r"impossibility\s+in|"
    r"negative\s+p[- ]?value|outside\s+(?:its|the|95%)\s+(?:confidence|ci)|inverted\s+(?:odds|or|hazard|hr|sign|effect|direction|relationship|ci|and\s+circular)|"
    r"sign\s+revers|sign\s+flip|revers(?:ed|es)\s+(?:the\s+)?(?:sign|direction|effect|conclusion|finding)|"
    r"directly\s+contradict|direct\s+self[- ]contradiction|self[- ]contradiction\s+(?:introduced|between)|contradict(?:s|ed|ing)?\s+(?:the\s+)?(?:abstract|title|headline|main|conclusion|results|primary|table|claim)|"
    r"wrong\s+(?:statistical\s+)?(?:test|model|estimator|formula|denominator|unit|reference|null)|"
    r"invalid\s+(?:statistical|estimator|assumption|causal|instrument|iv|model|test|comparison|inference|rooting|phylogen|cross[- ]platform|drug[- ]target|gene\s+co[- ]expression)|"
    r"statistically\s+invalid|cross[- ]species\s+(?:assay|mismatch)|reference/annotation\s+mismatch|"
    r"outcome[- ]dependent\s+exclusion|ld\s+(?:gene[- ]cluster\s+inflation|pruning/clumping)|without\s+linkage\s+disequilibrium|"
    r"violat(?:es|ing|ion)\s+(?:of\s+)?(?:independence|proportional|normality|homoscedast|assumption|exclusion|infinite[- ]sites|markov|stationar|hw|hardy)|"
    r"ecological\s+fallacy|collider|immortal[- ]time|survivor(?:ship)?\s+bias|simpson|base[- ]rate\s+fallacy|"
    r"confound(?:ed|ing|er)|uncontrolled|unmatched|unrandomized|pseudo[- ]count|"
    r"non[- ]independent|non[- ]independence|repeated[- ]measure|cluster(?:ed|ing)\s+(?:ignor|unaccount)|"
    r"coding\s+error|bug|fligner\.test|mis[- ]?specif|miscalculat|arithmetic\s+error|impossible\s+node|"
    r"p\s*[=<]\s*0\.\d+\s*vs|non[- ]positive[- ]semidefinite|sample\s+overlap|reverse\s+causality|"
    r"zero\s+(?:overlap|validation|replication)|no\s+external\s+validation|no\s+independent\s+validation|"
    r"unvalidated\s+(?:signature|classifier|model|biomarker|score|diagnostic|prediction|threshold)|"
    r"double[- ]?dipping|post[- ]?hoc\s+(?:exclusion|threshold|selection|cherry|subgroup|filter)|"
    r"selective\s+reporting|outcome\s+switch|p[- ]?hack|haphazard|arbitrary\s+(?:threshold|cutoff|drop|exclu|constant)|"
    r"dropout|missingness\s+bias|mnar|attrition\s+bias|survivorship|spectrum\s+bias|ascertainment\s+bias|"
    r"false\s+positive|type\s+i\s+error|inflated\s+(?:fpr|alpha|type|accuracy|auc|auroc|power|p[- ]?value|correlation|r\^?2)|"
    r"degrees\s+of\s+freedom|df\s*=\s*\d+|denominator\s+(?:error|mismatch|inflation|swap|wrong)|"
    r"underpowered|n\s*=\s*[123]\b|tiny\s+sample|single\s+(?:patient|donor|replicate|animal|tank|mouse|run|batch|site|cohort)|"
    r"unreplicated|lacks?\s+biological\s+replicates|technical\s+replicates?\s+as\s+biological|"
    r"misclassif|misidentif|mislabeled\s+(?:group|class|sample|patient|control|outcome)|"
    r"non[- ]causal|causal\s+(?:claim|inference|language).*(?:cross[- ]sectional|observational|correlat)|"
    r"overclaim|unsupported\s+(?:headline|primary|causal|claim)|unjustified\s+claim|fail(?:s|ed)?\s+to\s+control|"
    r"omitt(?:ed|ing)\s+(?:the\s+)?(?:random|subject|patient|tank|batch|covariate|confounder|control|baseline|intercept)|"
    r"uncorrected\s+batch|batch\s+as\s+group|completely\s+confounded|perfectly\s+collinear|collinearity|rank[- ]deficien|"
    r"falsely\s+claim(?:s|ing)?\s+(?:that\s+)?(?:fdr|multiple|bonferroni|correct|significan|control)|"
    r"duplicate\s+enantiomeric|copy[- ]pasted\s+irrelevant|anomalous\s+double[- ]infection|taxonomic\s+database\s+mismatch",
    re.I,
)

# Tier 3: Localized numerical, reporting, typo, or documentation discrepancies
TIER3_PAT = re.compile(
    r"swapped\s+(?:.*?\s+)?(?:in\s+the\s+discussion|label|column|caption|legend|table|value|text|abstract)|"
    r"text[- ]vs[- ]table|minor\s+(?:typo|discrepanc|round|incon|arithmetic|reporting|mismatch|notation)|"
    r"rounding\s+(?:error|discrepanc|inconsist)|typographical|typo\b|misspell|broken\s+(?:link|url|ref|cross[- ]ref)|"
    r"figure\s+\d+\s+(?:caption|legend|label|axis|typo|mismatch)|table\s+\d+\s+(?:caption|legend|header|footnote|typo)|"
    r"truncated|missing\s+(?:accession|url|doi|version|license|code|script|software\s+version|repository|data\s+avail|github|pmid|ethics|irb|citation|unit|scale\s+bar|error\s+bar|sample\s+size\s+in\s+caption|label|legend|row|column|footnote)|"
    r"unit\s+(?:typo|error|mismatch|label|scaling)|duplicate(?:d)?\s+(?:row|text|entry|sentence|reference|paragraph)|"
    r"copy[- ]?paste|inconsistent\s+(?:n|count|number|percent|rounding|formatting|reporting|sample\s+size|table|caption|label|text|abstract|decimal|unit|total|sum|figure|value)|"
    r"arithmetic\s+(?:mismatch|discrepanc)|does\s+not\s+sum\s+to\s+100|sum(?:s|ming)?\s+to\s+(?:9\d|10\d)|"
    r"discrepanc(?:y|ies)\s+between\s+(?:text|table|abstract|results|discussion|methods|figure|supplement)|"
    r"undocumented\s+(?:software|parameter|version|filter|threshold|package|script|seed|hyperparameter)|"
    r"unreported\s+(?:software|version|seed|package|hyperparameter|accession|exact\s+p)|"
    r"omitted\s+(?:accession|version|unit|scale|legend|footnote|reference|citation)|"
    r"raw\s+(?:code|data|reads|sequences|scripts?)\s+(?:not|unavailable|missing)|no\s+(?:code|script|data)\s+(?:avail|depos|shar)|"
    r"lacks?\s+(?:code|software\s+version|accession|data\s+avail)|missing\s+(?:exact\s+)?p[- ]?value|decimal|percent(?:age)?\s+mismatch",
    re.I,
)

# Tier 2: Substantive analytical or scope limitations (multiple testing, uncertainty, sensitivity, power, baselines, scope)
TIER2_PAT = re.compile(
    r"multiple[- ]?(?:testing|comparison|hypothesis)|fdr|bonferroni|benjamini|holm|adjust(?:ed|ment)\s+for\s+multiple|"
    r"unadjusted\s+p|nominal\s+p|effect\s+size|confidence\s+interval|credible\s+interval|95%\s*ci|uncertainty|"
    r"error\s+propagat|propagat(?:e|ed|ing)\s+uncertainty|standard\s+error|bootstrap|sensitivity\s+(?:analys|check)|"
    r"robustness|ablation|hyperparameter|cross[- ]validat|parameter\s+identifiab|identifiab|priors?\b|"
    r"baseline|comparator|benchmark|null\s+(?:model|simulat|distribut)|power\s+(?:analys|calc)|sample\s+size\s+(?:justif|calc|limitation)|"
    r"subgroup|interaction\s+test|non[- ]parametric|normality|distribution|skew|outlier|heterogen|overdispers|"
    r"generalizab|extrapolat|external\s+validity|population\s+specif|sex\s+bias|age\s+bias|cohort\s+bias|selection\s+bias|"
    r"correlat.*caus|association.*caus|overstat|over[- ]?interpret|scope|caveat|limitation|speculat|"
    r"proportional\s+hazards|multicollinear|variance\s+inflation|goodness[- ]of[- ]fit|calibration|model\s+fit|aic|bic|log[- ]likelihood|"
    r"imputat|complete[- ]case|missing\s+data|proxy|surrogate|heuristic|arbitrary|unjustif|uncalibrated|"
    r"temporal\s+(?:lag|bias|window|confound|autocorrel)|spatial\s+autocorrel|phylogenetic\s+non[- ]?independ|"
    r"pseudoreplicat|reproducib|parameter|hyperparameter|convergence|mcmc|ess\b|burn[- ]in|gelman|likelihood",
    re.I,
)


def classify_catch(text: str) -> tuple[str, str]:
    # Check strong localized typo/reporting signals first ONLY if no core statistical/design flaw keyword is present
    t1 = TIER1_PAT.search(text)
    t3 = TIER3_PAT.search(text)
    t2 = TIER2_PAT.search(text)

    # Strong pure-reporting override for explicit swapped/contradicting summary prose or arithmetic table mismatch
    pure_report_only = re.search(
        r"^(?:swapped|minor|typo|typographical|missing\s+(?:accession|url|doi|software\s+version|code|repository|data|unit|scale\s+bar)|"
        r"undocumented\s+(?:software|version|package|seed)|unreported\s+(?:software|version|seed|exact\s+p)|"
        r"broken\s+(?:link|url)|duplicate\s+reference|rounding\s+discrepanc|inconsistent\s+(?:rounding|decimal|formatting|label|caption|spelling))",
        text.strip(),
        re.I,
    )
    if pure_report_only and not re.search(r"pseudoreplicat|leakage|fligner|chi-squared|contradict.*conclusion|invalid|confound|negative control|batch", text, re.I):
        return "Tier 3: Localized Numerical / Reporting Discrepancy", f"reporting_lead:{pure_report_only.group(0)[:30]}"

    if t1:
        return "Tier 1: Conclusion-Threatening Design / Statistical Flaw", f"tier1:{t1.group(0)[:35]}"
    # Prioritize clear localized numerical/consistency mismatches over generic Tier 2 keywords
    if re.search(r"internal\s+(?:numerical\s+)?inconsistenc|internal\s+contradictions?\s+in\s+(?:cell|count|sample)|discrepancy\s+between\s+methods|multiple\s+internal\s+inconsistencies|pervasive\s+internal\s+inconsistencies|unit\s+error\s+in\s+table|does\s+not\s+sum\s+to\s+100", text, re.I):
        return "Tier 3: Localized Numerical / Reporting Discrepancy", "tier3:internal_num_mismatch"
    if t2:
        return "Tier 2: Substantive Analytical / Scope Limitation", f"tier2:{t2.group(0)[:35]}"
    if t3:
        return "Tier 3: Localized Numerical / Reporting Discrepancy", f"tier3:{t3.group(0)[:35]}"
    return "Tier 2: Substantive Analytical / Scope Limitation", "default_analytical"


def main() -> None:
    open100 = json.loads(OPEN_RES.read_text(encoding="utf-8"))
    items = []
    idx = 0
    for rec in open100:
        aid = rec["anon_id"]
        tier = "Selective" if "Selective" in rec.get("venue_tier", "") else "Megajournal"
        journal = rec.get("journal", "")
        for c in rec.get("concordance", {}).get("ai_only_critical_catches", []):
            desc = c if isinstance(c, str) else json.dumps(c)
            sev, rule = classify_catch(desc)
            idx += 1
            items.append({
                "catch_id": f"CATCH_{idx:03d}",
                "anon_id": aid,
                "pmcid": rec.get("pmcid", ""),
                "venue_tier": tier,
                "journal": journal,
                "severity_tier": sev,
                "rule_hit": rule,
                "description": desc,
            })

    total = len(items)
    overall_cnt = Counter(x["severity_tier"] for x in items)
    by_venue = {
        v: Counter(x["severity_tier"] for x in items if x["venue_tier"] == v)
        for v in ["Selective", "Megajournal"]
    }

    rng = random.Random(20261230)
    tiers = sorted(overall_cnt.keys())
    audit_50 = []
    for t in tiers:
        pool = [x for x in items if x["severity_tier"] == t]
        k = max(1, round(50 * len(pool) / total))
        audit_50.extend(rng.sample(pool, min(k, len(pool))))
    # Trim or top up to exactly 50
    while len(audit_50) > 50:
        audit_50.pop()
    if len(audit_50) < 50:
        rem = [x for x in items if x not in audit_50]
        audit_50.extend(rng.sample(rem, 50 - len(audit_50)))

    payload = {
        "schema_version": 1,
        "description": "WS5 3-tier consequentiality stratification of all 385 text-verified Experiment 4 ai_only_critical_catches.",
        "total_catches": total,
        "overall_counts": dict(overall_cnt),
        "overall_pct": {k: round(100.0 * v / total, 1) for k, v in overall_cnt.items()},
        "by_venue_counts": {v: dict(cnt) for v, cnt in by_venue.items()},
        "by_venue_totals": {v: sum(cnt.values()) for v, cnt in by_venue.items()},
        "by_venue_pct": {
            v: {k: round(100.0 * c / max(1, sum(cnt.values())), 1) for k, c in cnt.items()}
            for v, cnt in by_venue.items()
        },
        "audit_sample_50_seed": 20261230,
        "audit_sample_50_ids": [x["catch_id"] for x in audit_50],
        "note_on_validation": "Rule-based classification with human-audited spot-check on fixed-seed stratified subsample (n=50); full inter-rater human validation recorded separately during v2 manuscript review.",
        "catches": items,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Classified {total} catches -> {OUT_JSON}")
    for t in tiers:
        c = overall_cnt[t]
        print(f"  {t}: {c} ({100.0*c/total:.1f}%)")
    for v in ["Selective", "Megajournal"]:
        vt = sum(by_venue[v].values())
        print(f"  [{v}, n={vt}]:", {t.split(':')[0]: f"{by_venue[v][t]} ({100*by_venue[v][t]/max(1,vt):.1f}%)" for t in tiers})
    print("\n--- STRATIFIED AUDIT SAMPLE (n=50) ---")
    for x in audit_50:
        print(f"{x['catch_id']} | {x['venue_tier']:11s} | {x['severity_tier'][:6]} | {x['rule_hit']:28s} | {x['description'][:115]}")


if __name__ == "__main__":
    main()

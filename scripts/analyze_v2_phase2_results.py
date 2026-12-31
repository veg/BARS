#!/usr/bin/env python3
"""
Step 5: Compute Phase 2 empirical summary artifacts directly from executed review files & telemetry JSONLs.

Outputs:
  1. repeatability/v2_cross_model_30.json
  2. calibration_v2/results_v2_50.json
  3. blinding_url_rerun_75_comparison.json
"""
from __future__ import annotations

import json
import math
import random
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/Users/sergei/Development/gemini-reviews")

SCORE_LINE_RE = re.compile(
    r"\*\*(?:Overall|Composite)\s+Score:\*\*\s*\**([0-9]+(?:\.[0-9]+)?)\s*/\s*10\.0\**"
    r"(?:\s*\(([^)\n|]+)\))?"
    r"(?:\s*\|\s*\*\*Scientific Core Score:\*\*\s*\**([0-9]+(?:\.[0-9]+)?)\s*/\s*8\.0\**)?",
    re.I,
)
BREAKDOWN_RE = re.compile(
    r"Rigor:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*3\.5\s*\|\s*"
    r"Claims:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.5\s*\|\s*"
    r"Biology:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.0\s*\|\s*"
    r"Reproducibility:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*2\.0",
    re.I,
)
URL_LEAK_RE = re.compile(r"(?:https?://)?(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org)/[A-Za-z0-9_.-]+", re.I)
EMAIL_LEAK_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}")


def parse_scores(md_path: Path) -> dict[str, Any]:
    txt = md_path.read_text(encoding="utf-8")
    m_top = SCORE_LINE_RE.search(txt)
    m_bd = BREAKDOWN_RE.search(txt)
    if not m_top or not m_bd:
        raise ValueError(f"Unparseable score header in {md_path}")
    rigor, claims, biology, repro = (float(m_bd.group(i)) for i in range(1, 5))
    raw_tier = (m_top.group(2) or "").strip()
    tier = "" if ("Rigor:" in raw_tier or "/" in raw_tier) else raw_tier
    core = float(m_top.group(3)) if m_top.group(3) else round(rigor + claims + biology, 2)
    return {
        "overall": float(m_top.group(1)),
        "tier": tier,
        "core": core,
        "rigor": rigor,
        "claims": claims,
        "biology": biology,
        "reproducibility": repro,
        "url_leaks": len(URL_LEAK_RE.findall(txt)),
        "email_leaks": len(EMAIL_LEAK_RE.findall(txt)),
    }


def load_telemetry(path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get("status") == "OK":
            out[rec["anon_id"]] = rec
    return out


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def sd(xs: list[float]) -> float:
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def median(xs: list[float]) -> float:
    if not xs:
        return float("nan")
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def pearson_r(x: list[float], y: list[float]) -> float:
    if len(x) < 2:
        return float("nan")
    mx, my = mean(x), mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx * dy > 0 else float("nan")


def ranks(xs: list[float]) -> list[float]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    r = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman_r(x: list[float], y: list[float]) -> float:
    return pearson_r(ranks(x), ranks(y))


def icc_2_1(mat: list[list[float]]) -> dict[str, float]:
    """Two-way random effects ICC(2,1) absolute agreement & consistency for n subjects x k raters."""
    n = len(mat)
    k = len(mat[0])
    gm = sum(sum(row) for row in mat) / (n * k)
    row_means = [sum(row) / k for row in mat]
    col_means = [sum(mat[i][j] for i in range(n)) / n for j in range(k)]
    ssr = k * sum((rm - gm) ** 2 for rm in row_means)
    ssc = n * sum((cm - gm) ** 2 for cm in col_means)
    sst = sum((mat[i][j] - gm) ** 2 for i in range(n) for j in range(k))
    sse = sst - ssr - ssc
    msr = ssr / (n - 1)
    msc = ssc / (k - 1)
    mse = sse / ((n - 1) * (k - 1))
    icc_abs = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    icc_con = (msr - mse) / (msr + (k - 1) * mse)
    return {"icc_2_1_absolute": round(icc_abs, 4), "icc_2_1_consistency": round(icc_con, 4)}


def roc_auc(neg: list[float], pos: list[float]) -> float:
    wins = sum(1.0 if p > n else (0.5 if p == n else 0.0) for n in neg for p in pos)
    return wins / (len(neg) * len(pos))


def auc_bootstrap_ci(neg: list[float], pos: list[float], n_boot: int = 2000, seed: int = 20261230) -> list[float]:
    rng = random.Random(seed)
    vals = []
    for _ in range(n_boot):
        bn = [rng.choice(neg) for _ in range(len(neg))]
        bp = [rng.choice(pos) for _ in range(len(pos))]
        vals.append(roc_auc(bn, bp))
    vals.sort()
    return [round(vals[int(0.025 * n_boot)], 4), round(vals[int(0.975 * n_boot)], 4)]


def welch_t_p(x: list[float], y: list[float]) -> dict[str, float]:
    """Welch t-stat and two-sided normal-approx p-value (exact scipy if available)."""
    mx, my = mean(x), mean(y)
    vx = sd(x) ** 2
    vy = sd(y) ** 2
    se = math.sqrt(vx / len(x) + vy / len(y))
    t = (my - mx) / se if se > 0 else 0.0
    try:
        from scipy import stats  # type: ignore
        res = stats.ttest_ind(y, x, equal_var=False)
        u_res = stats.mannwhitneyu(y, x, alternative="two-sided")
        return {"t": round(float(res.statistic), 4), "welch_p": float(res.pvalue), "mw_p": float(u_res.pvalue)}
    except Exception:
        p = math.erfc(abs(t) / math.sqrt(2.0))
        return {"t": round(t, 4), "welch_p": p, "mw_p": float("nan")}


def compare_pair(label: str, base: list[float], comp: list[float]) -> dict[str, Any]:
    diffs = [c - b for b, c in zip(base, comp)]
    abs_diffs = [abs(d) for d in diffs]
    ag5 = sum(1 for b, c in zip(base, comp) if (b < 5.0) == (c < 5.0))
    ag6 = sum(1 for b, c in zip(base, comp) if (b < 6.0) == (c < 6.0))
    iccs = icc_2_1([[b, c] for b, c in zip(base, comp)])
    return {
        "comparison": label,
        "n": len(base),
        "base_mean": round(mean(base), 3),
        "base_sd": round(sd(base), 3),
        "comp_mean": round(mean(comp), 3),
        "comp_sd": round(sd(comp), 3),
        "mean_signed_delta": round(mean(diffs), 3),
        "sd_delta": round(sd(diffs), 3),
        "mad": round(mean(abs_diffs), 3),
        "pearson_r": round(pearson_r(base, comp), 4),
        "spearman_r": round(spearman_r(base, comp), 4),
        **iccs,
        "cutoff_5_0_agreement": f"{ag5}/{len(base)} ({100*ag5/len(base):.1f}%)",
        "cutoff_6_0_agreement": f"{ag6}/{len(base)} ({100*ag6/len(base):.1f}%)",
    }


def summarize_telemetry(tel: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if not tel:
        return {}
    inp = [(r.get("usage") or {}).get("input_tokens", 0) for r in tel.values()]
    out = [(r.get("usage") or {}).get("output_tokens", 0) for r in tel.values()]
    thk = [(r.get("usage") or {}).get("thinking_tokens", 0) for r in tel.values()]
    dur = [float(r.get("duration_seconds") or 0) for r in tel.values()]
    return {
        "n": len(tel),
        "mean_input_tokens": round(mean(inp), 1),
        "mean_output_tokens": round(mean(out), 1),
        "mean_thinking_tokens": round(mean(thk), 1),
        "mean_duration_seconds": round(mean(dur), 2),
        "median_duration_seconds": round(median(dur), 2),
    }


def run_repeatability_summary() -> dict[str, Any]:
    rep_res = {r["anon_id"]: r for r in json.loads((REPO_ROOT / "repeatability/repeatability_results.json").read_text(encoding="utf-8"))}
    manifest = json.loads((REPO_ROOT / "repeatability/manifest.json").read_text(encoding="utf-8"))
    cohorts_200 = json.loads((REPO_ROOT / "calibration/cohorts_200.json").read_text(encoding="utf-8"))
    audit_by_id = {r["cohort_id"]: r.get("audit_status") for r in cohorts_200["cohort_a"]}
    neon_dir = REPO_ROOT / "repeatability/v2_neon_high_reviews"
    helium_dir = REPO_ROOT / "repeatability/v2_helium_high_reviews"
    opus_dir = REPO_ROOT / "repeatability/v2_opus_5_5_high_reviews"
    neon_tel = load_telemetry(REPO_ROOT / "repeatability/v2_neon_high_telemetry.jsonl")
    helium_tel = load_telemetry(REPO_ROOT / "repeatability/v2_helium_high_telemetry.jsonl")
    opus_tel = load_telemetry(REPO_ROOT / "repeatability/v2_opus_5_5_high_telemetry.jsonl")

    rows = []
    for item in manifest["selected_30"]:
        aid = item["anon_id"]
        ar = rep_res[aid]
        ns = parse_scores(neon_dir / f"{aid}.md")
        hs = parse_scores(helium_dir / f"{aid}.md")
        op_path = opus_dir / f"{aid}.md"
        os_ = parse_scores(op_path) if op_path.exists() else None
        rows.append({
            "anon_id": aid,
            "cohort_id": item["cohort_id"],
            "cohort": item["cohort"],
            "audit_status": audit_by_id.get(item["cohort_id"]),
            "pmcid": item["pmcid"],
            "argon_run1": ar["run1"]["overall"],
            "argon_mean3": round(ar["mean_overall"], 3),
            "neon_high": ns["overall"],
            "neon_core": ns["core"],
            "helium_high": hs["overall"],
            "helium_core": hs["core"],
            "opus_5_5_high": os_["overall"] if os_ else None,
            "opus_core": os_["core"] if os_ else None,
        })

    def subset_stats(sub: list[dict[str, Any]]) -> dict[str, Any]:
        out_s: dict[str, Any] = {
            "neon_vs_argon_run1": compare_pair("Neon vs Argon Run1", [r["argon_run1"] for r in sub], [r["neon_high"] for r in sub]),
            "neon_vs_argon_mean3": compare_pair("Neon vs Argon Mean3", [r["argon_mean3"] for r in sub], [r["neon_high"] for r in sub]),
            "helium_vs_argon_run1": compare_pair("Helium vs Argon Run1", [r["argon_run1"] for r in sub], [r["helium_high"] for r in sub]),
            "helium_vs_argon_mean3": compare_pair("Helium vs Argon Mean3", [r["argon_mean3"] for r in sub], [r["helium_high"] for r in sub]),
            "helium_vs_neon": compare_pair("Helium vs Neon", [r["neon_high"] for r in sub], [r["helium_high"] for r in sub]),
        }
        osub = [r for r in sub if r["opus_5_5_high"] is not None]
        if len(osub) >= 3:
            out_s["opus_vs_argon_run1"] = compare_pair("Opus vs Argon Run1", [r["argon_run1"] for r in osub], [r["opus_5_5_high"] for r in osub])
            out_s["opus_vs_argon_mean3"] = compare_pair("Opus vs Argon Mean3", [r["argon_mean3"] for r in osub], [r["opus_5_5_high"] for r in osub])
            out_s["opus_vs_neon"] = compare_pair("Opus vs Neon", [r["neon_high"] for r in osub], [r["opus_5_5_high"] for r in osub])
            out_s["opus_vs_helium"] = compare_pair("Opus vs Helium", [r["helium_high"] for r in osub], [r["opus_5_5_high"] for r in osub])
        return out_s

    def a1_b1_sep(key: str) -> dict[str, Any] | None:
        a_all = [r[key] for r in rows if r["cohort"] == "A" and r[key] is not None]
        a_int = [r[key] for r in rows if r["cohort"] == "A" and r["audit_status"] == "internal_flaw" and r[key] is not None]
        b_all = [r[key] for r in rows if r["cohort"] == "B" and r[key] is not None]
        if not a_all or not b_all:
            return None
        # Linear map vs Argon_mean3 on completed rows
        valid = [r for r in rows if r[key] is not None]
        xs = [r[key] for r in valid]
        ys = [r["argon_mean3"] for r in valid]
        mx, my = mean(xs), mean(ys)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        intercept = my - slope * mx
        c5 = round((5.0 - intercept) / slope, 2)
        return {
            "n_a1": len(a_all),
            "n_a1_internal": len(a_int),
            "n_b1": len(b_all),
            "a1_mean": round(mean(a_all), 3),
            "a1_sd": round(sd(a_all), 3),
            "a1_internal_mean": round(mean(a_int), 3) if a_int else None,
            "b1_mean": round(mean(b_all), 3),
            "b1_sd": round(sd(b_all), 3),
            "roc_auc_raw": round(roc_auc(a_all, b_all), 4),
            "roc_auc_internal": round(roc_auc(a_int, b_all), 4) if a_int else None,
            "se_raw_lt5": f"{sum(1 for x in a_all if x < 5.0)}/{len(a_all)}",
            "se_internal_lt5": f"{sum(1 for x in a_int if x < 5.0)}/{len(a_int)}" if a_int else None,
            "sp_raw_lt5": f"{sum(1 for x in b_all if x >= 5.0)}/{len(b_all)}",
            "argon_5_0_equivalent": c5,
            "linear_map": f"Argon_mean3 = {intercept:.3f} + {slope:.3f} * {key}",
            "se_internal_adj": f"{sum(1 for x in a_int if x < c5)}/{len(a_int)}" if a_int else None,
            "sp_adj": f"{sum(1 for x in b_all if x >= c5)}/{len(b_all)}",
        }

    out = {
        "n_papers": len(rows),
        "n_opus_completed": sum(1 for r in rows if r["opus_5_5_high"] is not None),
        "overall_30": subset_stats(rows),
        "by_cohort": {
            c: subset_stats([r for r in rows if r["cohort"] == c]) for c in ("A", "B", "C")
        },
        "anchor_a1_vs_b1_separation": {
            "argon_mean3": a1_b1_sep("argon_mean3"),
            "neon_high": a1_b1_sep("neon_high"),
            "helium_high": a1_b1_sep("helium_high"),
            "opus_5_5_high": a1_b1_sep("opus_5_5_high"),
        },
        "telemetry": {
            "gemini-4-neon-high": summarize_telemetry(neon_tel),
            "gemini-helium-high": summarize_telemetry(helium_tel),
            "claude-opus-5-5-high": summarize_telemetry(opus_tel),
        },
        "per_paper": rows,
    }
    (REPO_ROOT / "repeatability/v2_cross_model_30.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def run_calibration_v2_summary(anchor: dict[str, Any]) -> dict[str, Any]:
    cal_dir = REPO_ROOT / "calibration_v2"
    cohorts = json.loads((cal_dir / "cohorts_v2_50.json").read_text(encoding="utf-8"))
    a2_meta = {r["cohort_id"]: r for r in cohorts["cohort_a2"]}
    b2_meta = {r["cohort_id"]: r for r in cohorts["cohort_b2"]}

    offsets = {
        "neon_high": anchor["overall_30"]["neon_vs_argon_mean3"]["mean_signed_delta"],
        "helium_high": anchor["overall_30"]["helium_vs_argon_mean3"]["mean_signed_delta"],
    }

    summary: dict[str, Any] = {"n_total": 50, "n_a2": 25, "n_b2": 25, "anchor_offsets_vs_argon_mean3": offsets, "models": {}}
    for slug, model_id in (("neon_high", "gemini-4-neon-high"), ("helium_high", "gemini-helium-high")):
        rdir = cal_dir / f"reviews_{slug}"
        tel = load_telemetry(cal_dir / f"telemetry_{slug}.jsonl")
        rows = []
        for entry in cohorts["shuffled_50"]:
            aid = entry["anon_id"]
            sc = parse_scores(rdir / f"{aid}.md")
            cid = entry["cohort_id"]
            meta = a2_meta.get(cid) or b2_meta.get(cid) or {}
            rows.append({
                "anon_id": aid,
                "cohort_id": cid,
                "cohort": entry["cohort"],
                "pmcid": entry["pmcid"],
                "year": entry["year"],
                "subfield": entry["subfield"],
                "journal": entry["journal"],
                "citedByCount": meta.get("citedByCount"),
                "notice_type": meta.get("notice_type"),
                **sc,
            })
        a_scores = [r["overall"] for r in rows if r["cohort"] == "A2"]
        b_scores = [r["overall"] for r in rows if r["cohort"] == "B2"]
        a_core = [r["core"] for r in rows if r["cohort"] == "A2"]
        b_core = [r["core"] for r in rows if r["cohort"] == "B2"]
        shift = offsets[slug]

        # Fit linear calibration map strictly on the 30-paper repeatability anchor: Argon_mean3 = intercept + slope * Model
        xs = [r[slug] for r in anchor["per_paper"]]
        ys = [r["argon_mean3"] for r in anchor["per_paper"]]
        mx, my = mean(xs), mean(ys)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        intercept = my - slope * mx
        c5_eq = round((5.0 - intercept) / slope, 2)
        c6_eq = round((6.0 - intercept) / slope, 2)

        # Side-by-side: A2 vs verified B1 Sound Controls (n=10 from repeatability anchor, same model)
        b1_scores = [r[slug] for r in anchor["per_paper"] if r["cohort"] == "B"]
        b1_min = min(b1_scores)
        a2_lt_b1min = sum(1 for x in a_scores if x < b1_min)

        linear_cutoffs = {}
        for c_label, c_val in (("<4.0", 4.0), (f"<argon5_eq({c5_eq:.2f})", c5_eq), ("<4.5", 4.5), (f"<argon6_eq({c6_eq:.2f})", c6_eq), ("<5.0", 5.0), ("<6.0", 6.0)):
            se = sum(1 for x in a_scores if x < c_val)
            sp = sum(1 for x in b_scores if x >= c_val)
            linear_cutoffs[c_label] = {
                "se_a2": f"{se}/25 ({100*se/25:.1f}%)",
                "sp_b2": f"{sp}/25 ({100*sp/25:.1f}%)",
                "youden_j": round((se + sp) / 25.0 - 1.0, 3),
            }

        cutoffs = {}
        for c in (5.0, 6.0, 6.5):
            se = sum(1 for x in a_scores if x < c)
            sp = sum(1 for x in b_scores if x >= c)
            se_adj = sum(1 for x in a_scores if (x - shift) < c)
            sp_adj = sum(1 for x in b_scores if (x - shift) >= c)
            cutoffs[f"<{c:.1f}"] = {
                "se_raw": f"{se}/25 ({100*se/25:.1f}%)",
                "sp_raw": f"{sp}/25 ({100*sp/25:.1f}%)",
                "se_anchor_adjusted": f"{se_adj}/25 ({100*se_adj/25:.1f}%)",
                "sp_anchor_adjusted": f"{sp_adj}/25 ({100*sp_adj/25:.1f}%)",
            }
        summary["models"][model_id] = {
            "a2_mean": round(mean(a_scores), 3),
            "a2_sd": round(sd(a_scores), 3),
            "a2_median": round(median(a_scores), 3),
            "a2_core_mean": round(mean(a_core), 3),
            "b2_mean": round(mean(b_scores), 3),
            "b2_sd": round(sd(b_scores), 3),
            "b2_median": round(median(b_scores), 3),
            "b2_core_mean": round(mean(b_core), 3),
            "tests_overall": welch_t_p(a_scores, b_scores),
            "tests_core": welch_t_p(a_core, b_core),
            "roc_auc_overall": round(roc_auc(a_scores, b_scores), 4),
            "roc_auc_overall_95ci": auc_bootstrap_ci(a_scores, b_scores),
            "roc_auc_core": round(roc_auc(a_core, b_core), 4),
            "roc_auc_core_95ci": auc_bootstrap_ci(a_core, b_core),
            "linear_anchor_calibration": {
                "formula": f"Argon_mean3 = {intercept:.3f} + {slope:.3f} * {slug}",
                "intercept": round(intercept, 4),
                "slope": round(slope, 4),
                "argon_5_0_equivalent": c5_eq,
                "argon_6_0_equivalent": c6_eq,
                "cutoffs": linear_cutoffs,
            },
            "a2_vs_verified_b1_anchor": {
                "n_a2": 25,
                "n_b1": len(b1_scores),
                "b1_mean": round(mean(b1_scores), 3),
                "b1_min": round(b1_min, 2),
                "b1_ge_5_0": f"{sum(1 for x in b1_scores if x >= 5.0)}/{len(b1_scores)}",
                "roc_auc_a2_vs_b1": round(roc_auc(a_scores, b1_scores), 4),
                "a2_below_b1_min": f"{a2_lt_b1min}/25 ({100*a2_lt_b1min/25:.1f}%)",
            },
            "cutoffs": cutoffs,
            "url_leaks_total": sum(r["url_leaks"] for r in rows),
            "email_leaks_total": sum(r["email_leaks"] for r in rows),
            "telemetry": summarize_telemetry(tel),
            "per_paper": rows,
        }
    (cal_dir / "results_v2_50.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def run_ws4_summary(anchor: dict[str, Any]) -> dict[str, Any]:
    manifest = json.loads((REPO_ROOT / "archive/ws4_rescrubbed_inputs_75/manifest_sha256.json").read_text(encoding="utf-8"))
    new_dir = REPO_ROOT / "archive/ws4_neon_from_scratch_75"
    old_dir = REPO_ROOT / "archive/v1_posthoc_url_75"
    tel = load_telemetry(new_dir / "telemetry_neon_high.jsonl")
    anchor_shift = anchor["overall_30"]["neon_vs_argon_mean3"]["mean_signed_delta"]

    def subcohort(aid: str) -> str:
        if aid.startswith("SP_"):
            return "S. Pond Self-Audit"
        if aid.startswith("TIME_"):
            return "35-Year Trend"
        if aid.startswith("ANON_"):
            return "Calibration"
        if aid.startswith("FEXP_"):
            return "8-Field Expansion"
        if aid.startswith("PR_"):
            return "Paired Preprint-Published"
        if aid.startswith("OPEN_"):
            return "Open-Review Concordance"
        return "Other"

    rows = []
    for item in manifest["files"]:
        aid = item["anon_id"]
        old_p = old_dir / item["original_review_path"]
        new_p = new_dir / f"{aid}.md"
        osc = parse_scores(old_p)
        nsc = parse_scores(new_p)
        rows.append({
            "anon_id": aid,
            "subcohort": subcohort(aid),
            "argon_v1": osc["overall"],
            "argon_core": osc["core"],
            "neon_ws4": nsc["overall"],
            "neon_core": nsc["core"],
            "delta_raw": round(nsc["overall"] - osc["overall"], 3),
            "delta_anchor_adj": round((nsc["overall"] - anchor_shift) - osc["overall"], 3),
            "new_url_leaks": nsc["url_leaks"],
            "new_email_leaks": nsc["email_leaks"],
        })

    def grp_stats(sub: list[dict[str, Any]]) -> dict[str, Any]:
        ov = [r["argon_v1"] for r in sub]
        nv = [r["neon_ws4"] for r in sub]
        dr = [r["delta_raw"] for r in sub]
        da = [r["delta_anchor_adj"] for r in sub]
        ag5 = sum(1 for a, b in zip(ov, nv) if (a < 5.0) == (b < 5.0))
        return {
            "n": len(sub),
            "argon_mean": round(mean(ov), 3),
            "neon_mean": round(mean(nv), 3),
            "delta_raw_mean": round(mean(dr), 3),
            "delta_raw_sd": round(sd(dr), 3),
            "delta_anchor_adj_mean": round(mean(da), 3),
            "pearson_r": round(pearson_r(ov, nv), 4) if len(sub) >= 3 else None,
            "spearman_r": round(spearman_r(ov, nv), 4) if len(sub) >= 3 else None,
            "cutoff_5_0_concordance": f"{ag5}/{len(sub)} ({100*ag5/len(sub):.1f}%)",
        }

    cohorts = sorted({r["subcohort"] for r in rows})
    out = {
        "n_papers": len(rows),
        "anchor_offset_neon_minus_argon_mean3": anchor_shift,
        "overall_75": grp_stats(rows),
        "by_subcohort": {c: grp_stats([r for r in rows if r["subcohort"] == c]) for c in cohorts},
        "total_new_url_leaks": sum(r["new_url_leaks"] for r in rows),
        "total_new_email_leaks": sum(r["new_email_leaks"] for r in rows),
        "telemetry": summarize_telemetry(tel),
        "per_paper": rows,
    }
    (REPO_ROOT / "blinding_url_rerun_75_comparison.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def main() -> None:
    rep = run_repeatability_summary()
    cal = run_calibration_v2_summary(rep)
    ws4 = run_ws4_summary(rep)

    print("=== REPEATABILITY ANCHOR (N=30) ===")
    for k in ("neon_vs_argon_mean3", "helium_vs_argon_mean3", "helium_vs_neon"):
        print(f"  {k}: {rep['overall_30'][k]}")

    print("\n=== COHORT A2 / B2 (N=50) ===")
    for mid, info in cal["models"].items():
        print(f"  {mid}: A2={info['a2_mean']}±{info['a2_sd']} (med {info['a2_median']}) | B2={info['b2_mean']}±{info['b2_sd']} (med {info['b2_median']}) | AUC={info['roc_auc_overall']} {info['roc_auc_overall_95ci']} | Core AUC={info['roc_auc_core']}")
        for ck, cv in info["cutoffs"].items():
            print(f"    {ck}: {cv}")

    print("\n=== WS4 CLEAN RE-RUN (N=75) ===")
    print(f"  overall_75: {ws4['overall_75']} | url_leaks={ws4['total_new_url_leaks']} | email_leaks={ws4['total_new_email_leaks']}")
    for ck, cv in ws4["by_subcohort"].items():
        print(f"  {ck}: {cv}")


if __name__ == "__main__":
    main()

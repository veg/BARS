# Review of V2_ANON_13

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **1.7 / 10.0** (Fundamentally Invalid) | **Scientific Core Score:** **1.4 / 8.0**  
* **Score Breakdown:** Rigor: 0.5/3.5 | Claims: 0.5/2.5 | Biology: 0.4/2.0 | Reproducibility: 0.3/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This manuscript presents a systematic review and meta-analysis evaluating the efficacy and safety of iptacopan, an oral complement factor B inhibitor, in paroxysmal nocturnal hemoglobinuria (PNH). Searching Medline, Embase, PubMed, and Cochrane Central, the authors include six studies totaling 197 patients (three prospective cohorts, two randomized controlled trials [RCTs], and one non-randomized trial) and pool pre-post mean differences (MD) in hemoglobin (Hb; MD = 12.98 g/L, 95% CI: 11.82–14.13, p < 0.0001) and lactate dehydrogenase (LDH; MD = −83.55 IU/L, 95% CI: −83.77 to −83.34, p < 0.0001) using fixed-effects models in Review Manager 5.4, alongside seven subgroup analyses and descriptive adverse-event summaries. No search dates, database query strings, protocol registration, extracted per-study outcome tables, or analysis files are provided.

Although synthesizing early clinical evidence for iptacopan in PNH is a reasonable clinical objective, the quantitative conclusions cannot be relied upon due to pervasive data-extraction, statistical, internal-consistency, and biological failures. Table 1 mixes hemoglobin units by a factor of 10 (g/L vs. g/dL), the pooled LDH confidence interval width of 0.43 IU/L across n = 73 patients is mathematically implausible given baseline SDs of 263–823 IU/L, fixed-effects models are applied across highly heterogeneous designs and single-arm pre-post endpoints without reporting a single I² statistic, likely overlapping cohorts are pooled without trial-ID deduplication, sample-size denominators contradict across tables, three conflicting risk-of-bias instruments are cited for the same three trials, and basic errors appear in PNH epidemiology and complement biology. Addressing these defects requires rebuilding the extraction, deduplication, and statistical synthesis from primary study reports rather than revising the current draft.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Pooled hemoglobin increase (MD = 12.98 g/L; 95% CI: 11.82–14.13) and comparative advantage over standard-of-care C5 inhibitors: Methodologically Flawed.**  
  Table 1 (`Baseline Hemoglobin(g/L)`) mixes g/L and g/dL values by a factor of 10: Risitano et al. (2021) [12] (`97.6±10.5`), Ando et al. (2023) [14] (`90.3`), and Jang et al. (2022) [17] (`87.18±11.66`) are in g/L, whereas Peffault de Latour et al. (2022) [16] (`8.9±0.7`) and both Peffault de Latour et al. (2023) [13] and Risitano et al. (2023) [15] (`10`) are in g/dL (10 g/L = 1.0 g/dL is incompatible with survival). Pooling single-arm pre-post changes across RCTs, a non-randomized trial, and prospective cohorts (monotherapy and add-on regimens, 13–104 weeks) under a fixed-effects model violates model assumptions despite the Discussion admitting "significant heterogeneity," while zero I², Q, or τ² values and no imputation methods for missing SDs (`[13–15]`) or pre-post correlations are reported. Claiming greater Hb gains than eculizumab relies on unadjusted historical comparisons (Hillmen et al. 10 g/L; TRIUMPH median 5.5 g/L) while ignoring the randomized comparator arms of `[15]` and `[16]`.

* **Pooled LDH reduction (MD = −83.55 IU/L; 95% CI: −83.77 to −83.34) and equivalence to an 87% reduction with eculizumab: Methodologically Flawed.**  
  Figure 3 pools four studies (`[12–14, 17]`, total n = 73) whose baseline LDH means range from 420 to 2097.8 IU/L with baseline SDs of 263 IU/L (`[12]`) and 822.8 IU/L (`[17]`), and unreported SDs in `[13]` and `[14]`. A pooled 95% CI width of 0.43 IU/L (SE ≈ 0.11 IU/L) across 73 patients implies a change-score SD near 1 IU/L, which is mathematically implausible and indicates a severe variance-entry, SE/SD, or unit-mixing error (such as pooling percentage reductions with IU/L changes). Moreover, the Discussion equates an absolute decrease of 83.55 IU/L—only 4% to 20% of the reported 420–2097.8 IU/L baselines—to an 87% decrease with eculizumab, conflating absolute IU/L with relative percentage reduction.

* **Subgroup effects by region, age, study design, treatment duration, baseline Hb (> 10 vs. < 10 g/dL), baseline LDH, and baseline transfusions: Methodologically Flawed.**  
  Seven subgroup analyses are conducted across six studies (four for LDH) without reporting a single subgroup effect size, confidence interval, heterogeneity statistic, or test for subgroup interaction in the text, and without multiplicity control. In Table 1, no study has a mean baseline Hb strictly exceeding 10 g/dL (converted values are 9.76, 10, 9.03, 10, 8.9, and 8.72 g/dL), indicating that the reported `> 10 g/dL` vs. `< 10 g/dL` Hb subgroup difference is an artifact of unstandardized units or misclassified inclusion thresholds. The `< 40 years` subgroup contains a single non-RCT (`[17]`, n = 13, baseline LDH 2097.8 IU/L), confounding age with baseline hemolysis severity, monotherapy status, and study design; meanwhile, multi-regional `[15]` ("Italy, France, Germany, UK, Japan etc") cannot cleanly map to a binary Europe vs. Asia stratification.

* **Safety profile ("excellent" safety, "minimal" major AEs, common AEs of headache, nasopharyngitis, and diarrhea) and proof of clinical efficacy: Overstated.**  
  The Conclusions state that the meta-analysis "prove[s] that iptacopan is effective and safe," yet overall AE incidence is missing (`N/A`) for `[13]` (n = 40) and `[15]` (n = 62)—representing 52% (102/197) of the pooled cohort—and serious AEs reach 20% (`[12]`). Specific AEs highlighted in the Abstract (headache, nasopharyngitis, diarrhea), PNH red blood cell clone expansion cited in the Discussion, and prespecified transfusion and quality-of-life outcomes never appear in the Results or tables. Table 4 percentages also contradict Table 1 sample sizes: `[14]` reports `6 (66.7%)` despite n = 10 (`6/10 = 60.0%`, `6/9 = 66.7%`), and `[15]` reports `2 (5.7%)` despite n = 62 (`2/62 = 3.2%`, `2/35 = 5.7%`).

* **Epidemiological burden and complement mechanism of action: Biologically / Factually Incorrect.**  
  The Introduction states that PNH "affects approximately 1-1.5 million people worldwide," misstating an annual incidence of roughly 1–1.5 per million by orders of magnitude. The Discussion states that iptacopan inhibits "both the alternative and traditional complement pathways"; factor B is specific to the alternative pathway (forming C3bBb and driving the amplification loop) and does not directly inhibit the classical pathway.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Deduplicate Overlapping Cohorts and Standardize Extracted Units and Denominators
* **WHY:** Despite excluding "duplicate publications reporting the same patient population," Table 1 includes two n = 62 RCTs from overlapping investigator groups and countries (`[15]`, `[16]`), alongside cohorts from the same countries (`[12–14]`) where 52%–57% of patients have `N/A` demographics, transfusion baselines, or AE rates—strongly suggesting unflagged conference abstracts or duplicate/extension cohorts. Furthermore, mixed g/L and g/dL values in Table 1 and mismatched denominators in Table 4 invalidate pooled estimates.
* **WHAT:** Verify clinical trial registry identifiers (e.g., NCT/EudraCT numbers) for every record, exclude superseded conference abstracts and overlapping patient cohorts, harmonize all Hb values to a single unit (g/L or g/dL), and reconcile every numerator and denominator between baseline and safety tables.
* **HOW:** Build a complete study-level extraction table listing trial ID, publication type (full article vs. abstract), treatment regimen (monotherapy vs. add-on to anti-C5), prior complement-inhibitor exposure, exact follow-up duration, arm-specific sample sizes, and verified baseline, end-of-treatment, and change-from-baseline means and SDs for Hb, LDH, transfusions, QOL, and specific AEs.

#### 2. Rebuild the Meta-Analysis with Appropriate Contrasts, Random-Effects Models, and Verified Variances
* **WHY:** Fixed-effects pooling of single-arm pre-post changes ignores known clinical and statistical heterogeneity, discards randomized comparator arms in RCTs, and leaves the implausible `±0.22 IU/L` LDH confidence interval unexplained.
* **WHAT:** Separate comparative RCT analyses (iptacopan vs. standard of care / anti-C5) from single-arm cohort syntheses, use random-effects models, verify LDH units and change-score SDs, and report complete heterogeneity and sensitivity metrics.
* **HOW:** Re-extract arm-level change scores and SEs/SDs from full primary reports (if paired SDs are unavailable, document imputed pre-post correlations across `r = 0.3, 0.5, 0.7` in sensitivity analyses). Analyze LDH using ratio of means or log-transformed values if right-skewed rather than raw IU/L when combining baselines spanning 269–2098 IU/L. Fit random-effects models (REML with Hartung-Knapp adjustment, or DerSimonian-Laird if using RevMan), report `I²`, `τ²`, and Cochran's `Q` for every forest plot, and report quantitative leave-one-out results for both Hb and LDH.

#### 3. Eliminate Underpowered Subgroups and Apply Consistent Risk-of-Bias Instruments
* **WHY:** Running seven subgroups on six studies with zero interaction tests and single-study strata (`[17]` alone for age < 40) invites false positives; funnel plots are uninformative at k < 10 and omitted from Results; and three conflicting quality tools are cited for the same three controlled studies (Cochrane tool in Methods, adapted NOS in Results text and Table 3 headers, modified Jadad in Table 3 caption, scoring non-RCT `[17]` higher than RCT `[16]` on an RCT scale).
* **WHAT:** Restrict subgrouping to 1–2 prespecified, clinically justified stratifications (e.g., monotherapy/treatment-naive vs. add-on/C5-inhibitor-experienced), remove the unsupported funnel plot claim unless k ≥ 10, and apply a single validated risk-of-bias instrument per study design.
* **HOW:** Assess RCTs strictly with Cochrane RoB 2, non-randomized/single-arm trials with ROBINS-I or MINORS, and observational cohorts with NOS; align Methods, Results prose, table captions, and column headers. For any retained subgroup analysis, report subgroup-specific pooled estimates, 95% CIs, `I²`, and formal chi-square interaction p-values.

#### 4. Correct Biological/Epidemiological Errors and Align Claims with Extracted Evidence
* **WHY:** Incorrect global PNH prevalence, incorrect complement pathway biology, unit-vs.-percentage historical comparisons, and discussion of unextracted outcomes (specific AEs, clone sizes, transfusions, QOL) overstate and misrepresent the evidence.
* **WHAT:** Correct factual errors in the Introduction and Discussion, temper causal conclusions, and restrict every efficacy and safety claim to data explicitly extracted and tabulated in Results.
* **HOW:** Revise PNH epidemiology in the Introduction to report incidence/prevalence per million accurately. Revise the Discussion to state that factor B inhibition blocks the alternative complement pathway C3 convertase and amplification loop without directly inhibiting the classical pathway (and change "membrane assault complex" in the Introduction to "membrane attack complex"). Replace "prove[s] that iptacopan is effective and safe" with bounded language reflecting small sample sizes, short follow-up, and missing AE data, and remove or tabulate specific AE rates, transfusion avoidance, QOL, and clone-size outcomes.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Arithmetic errors in study selection, inverted confidence intervals, missing PRISMA metadata, and missing source data prevent independent verification.
* **WHAT & HOW:**
  * **PRISMA flow counts (Results — Search Results):** Reconcile `571 − 483 = 88` unique records with the next sentence claiming `136 articles screened` (`88 − 69 − 2 = 17` matches `88`, not `136`), and verify Figure 1 matches the text.
  * **Search transparency (Methods — Data Sources):** Add the exact search cut-off date, full Boolean search strings for each database, and protocol registration number (e.g., PROSPERO) or explicitly disclose non-registration.
  * **Inverted confidence interval (Results — Mean Change in LDH Levels):** Correct `95% CI: -83.34, -83.77` to list the lower bound first (`-83.77, -83.34`) after recomputing the verified LDH estimate.
  * **Missing funnel plot (Methods vs. Results):** Either remove the funnel plot from Statistical Analysis (recommended at k = 6) or present it explicitly in Results.
  * **Reproducibility artifacts:** Deposit the full extracted dataset (CSV/spreadsheet) and RevMan or R analysis scripts as supplementary files so every pooled estimate and forest plot can be reproduced directly.

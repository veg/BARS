# Review of ANON_135

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **5.1 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **4.0 / 8.0**  
* **Score Breakdown:** Rigor: 1.7/3.5 | Claims: 1.2/2.5 | Biology: 1.1/2.0 | Reproducibility: 1.1/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors use UK Biobank to ask whether baseline systemic inflammation predicts incident abdominal aortic aneurysm (AAA). They also test whether the association changes with genetic risk or the main AAA risk factors. After excluding participants with prior aortic disease (584), missing blood tests (46,719) and a broad set of inflammation-related conditions (183,996), the cohort is 271,068 people. Over a median 13.89 years there were 629 ICD-10-coded AAA events. Nine markers were tested: CRP, lymphocyte, monocyte, neutrophil and platelet counts, plus four ratios (NLR, PLR, LMR, SII). Each was log10-transformed and Z-scored, then entered into Cox models with three nested adjustment sets, the last adding a 31-SNP polygenic risk score (PRS). Supporting analyses include restricted cubic splines, interaction terms, joint CRP × risk-factor categories, a "detection-rate" analysis in men aged ≥ 65 who currently smoke, and three sensitivity analyses. In the fully adjusted model, the HR per SD is 1.46 (1.35–1.59) for CRP, 1.17 for lymphocytes, 1.27 for monocytes and 1.27 for neutrophils. Platelets (0.90) and PLR (0.82) are inversely associated. Individual data are available through the UK Biobank controlled-access process (application 88192 is given). No analysis code is provided.

The CRP–AAA association is large, holds across adjustment sets, and agrees with earlier smaller cohorts, so it is probably a real association. Several problems prevent it from supporting the paper's main framing, which is that CRP "complements" existing risk factors for AAA screening:

- **Reverse causation.** There is no lag or landmark analysis to separate inflammation that comes before an aneurysm from inflammation caused by aneurysms that already existed, undiagnosed, at baseline.
- **Residual confounding.** The models omit smoking intensity, BMI, diabetes, atherosclerotic disease and statin use.
- **Detection bias.** Outcomes come from ICD codes, so diagnosis depends on imaging and screening.
- **No predictive metrics.** No discrimination, calibration or reclassification measures are reported, yet the clinical-utility claims depend on them.
- **Numerical errors.** Several Table 1 p-values cannot be reproduced from the table's own means and SDs, and the Results text contradicts the table in places.

Most of this can be fixed by re-analysing the existing data and reframing the claims; no new data are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Higher baseline CRP is associated with higher risk of incident AAA (HR 1.46 per SD, Model 3): Moderately Supported.**  
  The effect size changes little from Model 1 (1.62) to Model 3 (1.46). It survives exclusion of extreme values and the Fine–Gray competing-risk model (Supplemental Tables S10–S11), and the splines show a monotonic increase (Fig. 2). Three things limit how far this can be taken:
  - AAA is usually asymptomatic, and an existing aneurysm is itself an inflammatory lesion. Without excluding events in the first 2–5 years, some of the association may reflect undiagnosed aneurysms present at baseline.
  - Smoking is coded only as never/previous/current. CRP and leukocyte counts both rise with smoking intensity, so the absence of pack-years leaves room for residual confounding. The strongest associations appear in current male smokers, which fits that explanation.
  - BMI, diabetes (associated with higher CRP but lower AAA risk), coronary or peripheral artery disease, and statin or antiplatelet use are not adjusted for.

  The proportional-hazards assumption is not reported as tested.

* **Leukocyte subsets are positively associated, and platelets, PLR and LMR inversely associated, with AAA risk: Fragile.**  
  The ratio markers are linear combinations of log-transformed counts (log PLR = log P − log L, and so on), so they add little beyond their components. Their HRs follow from the component HRs: protective platelets and a risk-raising lymphocyte count give a "protective" PLR. Describing them as four additional novel indicators overstates how independent they are.
  - The paper runs 9 markers × 3 models plus 45 marker-by-modifier interaction tests with no multiplicity correction. LMR (p = 0.046) would not survive correction.
  - The sensitivity analysis says "all systemic inflammatory markers were associated with incident AAA" in the Fine–Gray model. In the main Cox model, NLR (p = 0.127) and SII (p = 0.919) are null, so either the statement is wrong or the two models disagree substantially. Either needs explaining.
  - A positive association for lymphocytes alongside a protective PLR is biologically unusual and is not discussed.

* **Sex and smoking modify the CRP–AAA association; CRP works regardless of PRS: Fragile.**  
  The null interaction with PRS (p = 0.85) is well estimated, and CRP HRs of 1.44–1.49 across PRS tertiles support it. The sex interaction rests on 81 female cases. "Strongest in current male smokers" implies a three-way effect that was never tested. The interactions are estimated on the multiplicative scale only, while for screening decisions additive interaction (RERI, attributable proportion) is the relevant measure. The Fig. 3 caption says former and current smokers were combined to compute the interaction p-value, so the smoking interaction is really ever versus never smoking, which does not match the current-smoker framing in the text.

* **CRP complements PRS and other risk factors and improves screening yield: Overstated.**  
  - **Joint-category HRs mostly reflect the risk factor.** The "20.9-fold" figure compares males in the top CRP quartile with females in the bottom quartile; the "16-fold" figure compares current smokers in the top quartile with never smokers in the bottom. Most of each contrast comes from sex or smoking. The Fig. 4 caption also says the models were adjusted for sex and smoking, which is not possible when those variables define the comparison groups.
  - **Numbers disagree between sections.** The Discussion reports a "nearly 10-fold" risk in smokers, which does not match the 16-fold in the Results.
  - **The Fig. 4 caption contradicts itself.** It says CRP was divided into quartiles but also that HRs are per SD of log CRP.
  - **The subgroup analysis does not measure detection rate.** In men aged ≥ 65 who currently smoke, cumulative incidence rises from 4.78% to 7.15% (top CRP quartile) and 10.05% (top CRP and top PRS). These figures have no confidence intervals or case counts, although the top CRP × top PRS cell probably holds only a few dozen events. Cumulative incidence of coded diagnoses over 14 years is not the same as prevalence detectable at a screening visit. Calling it a "1.5-fold increase in detection rate" also ignores the cases missed by screening only the top quartile, so sensitivity is unreported.
  - **No predictive metrics.** There is no change in C-index, net reclassification, integrated discrimination improvement, calibration, or decision-curve analysis. HRs alone cannot show complementary predictive value. Elsewhere the paper cites an AUC of 0.601 for CRP, which points to weak discrimination.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Address Reverse Causation and Outcome Ascertainment
* **WHY:** AAA develops silently over years, and the aneurysm wall is itself a source of systemic inflammation. An ICD-coded diagnosis depends on someone ordering imaging. People with high CRP or leukocytosis may be imaged more often, and men who turned 65 during follow-up were invited to the national screening programme. Both create differential detection.
* **WHAT:** Add landmark analyses and examine how diagnosis was ascertained.
* **HOW:**
  - Re-fit Model 3 excluding events in the first 2 and the first 5 years, and report whether the HRs shrink.
  - Add OPCS-4 aortic repair codes, and split outcomes into ruptured (I71.3) and non-ruptured (I71.4).
  - Use attained age as the time scale, or stratify by birth cohort, to account for screening eligibility at 65.
  - Report the source of each diagnosis (inpatient, death registry, primary care).
  - Use country-specific HES censoring dates instead of a single 31 Dec 2022 "last follow-up visit".

#### 2. Close the Main Confounding Gaps and Check Model Assumptions
* **WHY:** Smoking intensity, adiposity, diabetes, atherosclerotic disease and lipid-lowering or antiplatelet drugs are all linked to CRP or leukocyte counts and to AAA. "Hypercholesterolemia" is defined only by measured total cholesterol ≥ 5.18 mmol/L, with no account of statin use. That definition gives an apparently protective lipid profile in cases (5.38 vs 5.72 mmol/L) and probably reflects treatment.
* **WHAT:** Add the missing covariates, fix the hypercholesterolemia definition, test proportional hazards, and replace the imputation method.
* **HOW:**
  - Add pack-years, BMI or waist circumference, diabetes, prevalent CAD/PAD/stroke, statin and aspirin use, and eGFR as a Model 4.
  - Redefine hypercholesterolemia to include lipid-lowering medication.
  - Report Schoenfeld residual tests.
  - Replace "linear interpolation" imputation, which suits ordered or longitudinal data rather than cross-sectional covariates, with multiple imputation by chained equations.
  - State how the 1,140 participants with missing smoking status were handled in the main models.

#### 3. Evaluate the Effect of Exclusions and Control Multiplicity
* **WHY:** Excluding 183,996 participants (about 37% of the cohort) for inflammation-related conditions probably removes many high-risk people, for example those with COPD, and may explain the low event rate (0.23% over 14 years). The analysis also runs dozens of tests without correction.
* **WHAT:** Present the excluded participants and rerun the main models in the larger cohort; apply multiplicity correction and report the spline nonlinearity test.
* **HOW:**
  - Add the excluded-participant baseline column promised in the Statistical analysis section.
  - Repeat Model 3 without the chronic-condition exclusion, adjusting for those conditions instead.
  - Add a sensitivity analysis excluding CRP > 10 mg/L to remove likely acute inflammation.
  - Apply Benjamini–Hochberg correction across the marker × model and interaction tests.
  - Report the p-value for nonlinearity for each spline.

#### 4. Back the Screening Claims with Predictive Metrics, or Reframe Them
* **WHY:** The section heading "CRP complements PRS and other risk factors in identifying individuals at higher AAA risk" and the Discussion claim of a "more cost-effective screening program without missing out many positive cases" are not supported by HRs or by incidence in selected subgroups.
* **WHAT:** Report discrimination, reclassification and calibration, together with screening yield and sensitivity; otherwise limit the language to association.
* **HOW:**
  - Compare Harrell's C (with bootstrap CIs) for a base model (age, sex, smoking, hypertension) with base + CRP, base + PRS, and base + CRP + PRS.
  - Report category-based NRI at clinically meaningful thresholds and a calibration plot.
  - For the analysis in men aged ≥ 65 who currently smoke, report case counts, 95% CIs, and the fraction of all cases captured by each strategy.
  - For PRS, state whether the source GWAS (refs 22–23) included UK Biobank, since overlap would inflate the PRS HR of 1.32.
  - Rename the joint-category contrasts as risk-factor contrasts, and lead with the within-stratum CRP HRs from Supplemental Tables S4–S8.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Several numbers contradict each other or the paper's own statistics.
* **WHAT & HOW:**
  - **Table 1 p-values cannot be reproduced from the reported means and SDs.** With n = 629 cases, these tests give:
    - SBP 138.59 vs 147.22 mmHg: t ≈ 10, so p ≪ 0.001, not 0.014.
    - PLR 140.62 vs 125.64: t ≈ 7, not p = 0.559.
    - LMR 4.65 vs 4.02: t ≈ 6, not p = 0.096.
    - SII 578 vs 602: p ≈ 0.05–0.16, not 0.002.

    Recompute these values, or state which transformation or test was actually used. The Results statement that "PLR and LMR did not differ" also needs revisiting.
  - **Education:** The Results say cases were more likely to have a college or university degree, but Table 1 shows 8.6% vs 12.4%. Also check the coding, because 12.4% degree prevalence is low for this cohort.
  - **Hypertension:** Prevalence is 21.05% in non-cases even though mean SBP is 138.6 ± 19.5 mmHg and the stated definition includes SBP ≥ 140. Roughly half the cohort should meet the definition, so check that it was applied as described.
  - **Sample size:** The Table 1 header gives N = 270,440 for non-cases, but the rows and the Table 2 footnote give 270,439.
  - **Leftover footnote:** Remove the cholesterol conversion footnote ("multiply by 0.0259"), since values are already in mmol/L.
  - **Spline reference lines:** Methods place knots at the 10th, 50th and 90th percentiles with the median as reference, while the Fig. 2 caption refers to lines at the 25th and 75th percentiles. Make these consistent and confirm the reference.
  - **Cohort size in the Discussion:** It says "a population-based prospective cohort of over 500,000 individuals"; the analysed cohort is 271,068.
  - **Fig. 4 caption:** Resolve the quartile vs per-SD contradiction and the impossible sex and smoking adjustment.
  - **Citation [33]:** It is attached to the authors' own findings in the Discussion. Clarify or remove it.
  - **Spelling:** "adoptive immunity" should be "adaptive immunity"; "C-reaction protein" should be "C-reactive protein"; "Confidential interval" should be "Confidence interval"; "Harell's" should be "Harrell's".
  - **Code:** Provide the analysis code and the PRS weights, effect alleles and source GWAS for each of the 31 SNPs.

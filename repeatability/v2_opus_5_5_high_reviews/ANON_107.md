# Review of ANON_107

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **4.6 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **3.8 / 8.0**  
* **Score Breakdown:** Rigor: 1.6/3.5 | Claims: 1.0/2.5 | Biology: 1.2/2.0 | Reproducibility: 0.8/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The study asks whether circulating metabolites lie on the path from polygenic risk for type 2 diabetes (T2DM) to incident T2DM. It uses a Japanese community cohort. Genome-wide and pathway-specific PRSs were built with PRSice-2/PRSet from external multi-ancestry GWAS summary statistics, and hyperparameters and eight pathway PRSs (selected by Lasso) were tuned in 9,801 assessment-center ("type 2") participants. Validation used 12,461 health-checkup ("type 1") participants with baseline NMR measurements of 43 metabolites and a repeat visit. Over a median 4.3 years there were 354 incident cases, defined by non-fasting glucose ≥ 200 mg/dL, HbA1c ≥ 6.5%, or self-reported treatment. Modified Poisson regression gave RR 2.09 (1.68–2.60) per SD of genome-wide PRS and RR 1.32 (1.03–1.70) for a nitrogen compound transport pathway PRS. Fourteen metabolites were positively associated with incident T2DM and glycine inversely (RR 0.51). Per-metabolite mediation analysis gave proportions mediated of about 1–7%, the largest for glucose (7.0%, 3.0–15.0). Individual-level data and code are available only on request to the corresponding author. No accession number or formal controlled-access procedure is given.

The cohort is large and well characterized. Genotypes, absolute NMR quantification and prospective follow-up together are a useful resource for a non-European population. The PRS–T2DM association and the BCAA/glycine–T2DM associations are reasonably supported and match prior work. The headline contribution, metabolite mediation of genetic risk, is weak on both specification and reporting:

- The strongest "mediator" is baseline glucose, the same analyte that defines the outcome.
- BMI, a downstream consequence of T2DM genetic risk, is adjusted for in every model, including the mediation models.
- The PRS–metabolite model is described as logistic regression with a continuous PRS as the outcome.
- Over half of otherwise eligible participants were dropped for not attending follow-up, with no weighting.
- The mediator lists differ between the Abstract, Results, Highlights and Table 2.
- Several table entries are internally impossible, for example a point estimate outside its own CI.

Most of this can be fixed by computational re-analysis and careful reporting, without new data. The mediation claims would probably shrink substantially as a result.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Genome-wide PRS is associated with incident T2DM (RR 2.09 per SD): Moderately Supported.**  
  PRS training and selection used a separate sub-cohort, and the discovery GWAS is stated not to overlap. The direction and magnitude are plausible. Three things limit the estimate:
  - The models adjust for BMI, a known mediator of a substantial share of T2DM polygenic risk, so the estimate is not a total effect.
  - The outcome is a single non-fasting visit after varying follow-up (recruitment 2013–2016, follow-up 2017–2021), and no person-time offset is described.
  - 15,262 non-attendees at follow-up were excluded. Additional File 3 shows included participants differ (older, leaner, fewer smokers), and no inverse-probability weighting was applied.

  The claim that the association holds "regardless of lifestyle factors" (Discussion, Conclusions, Highlights) was not tested. No PRS × lifestyle interaction or stratified analysis is reported, and covariate adjustment for a germline exposure that lifestyle cannot cause is not evidence of independence.

* **Nitrogen compound transport pathway PRS is associated with incident T2DM: Fragile.**  
  The Abstract reports P < 0.001, but RR 1.32 (1.03–1.70) implies a z of about 2.2 and P ≈ 0.03. This PRS came from a 9,270-pathway screen with uncorrected competitive P < 0.05 followed by Lasso. In validation it was one of eight (or seven; the text says "the other six") tested PRSs. Under the stated Benjamini–Hochberg FDR of 0.05 across those tests, a P near 0.03 would not survive. The mechanistic interpretation (BCAA transport, glutamate handling in β-cells) is speculative. The authors' own Table 3 shows no metabolite, including the BCAAs and glutamic acid, with a non-null indirect effect for this PRS.

* **Fourteen metabolites positively and glycine inversely associated with incident T2DM: Moderately Supported for BCAAs and their keto-acids; Overstated for glucose and glycine magnitudes.**  
  The BCAA, 2-ketoisocaproic acid and 2-hydroxybutyric acid associations match the literature. Glucose (RR 3.67 per SD) is partly tautological, because the outcome threshold is defined on glucose and HbA1c and baseline HbA1c is not adjusted for. The glycine estimate (RR 0.51, 0.32–0.81, per SD) is much larger than usually reported and needs checking against outliers and fasting status. All samples were non-fasting and held at 4 °C for up to 8 h. Glucose, lactate, pyruvate and ketone bodies are sensitive to time since meal and to ex vivo glycolysis, yet fasting time, processing delay and NMR batch are not covariates. It is also not stated which of the 14 associations survive the stated FDR correction.

* **Seven metabolites mediate the PRS–T2DM association: Methodologically Flawed.**
  - **Glucose as mediator.** Treating glucose as a mediator of a glucose/HbA1c-defined outcome mostly restates that people with higher genetic risk start closer to the diagnostic threshold.
  - **BMI adjustment.** BMI is in the mediation covariate set. It is plausibly affected by the PRS and confounds the mediator–outcome relation, which violates the cross-world assumption needed to identify natural direct and indirect effects.
  - **Unspecified method.** The software, outcome and mediator models, any exposure–mediator interaction, and the CI method (bootstrap or delta) are not given.
  - **No multiplicity control.** 43 correlated single-mediator models were fitted with no FDR control.
  - **Inconsistent mediator lists.**
    - The Abstract includes 2-hydroxybutyric acid and omits 3-methyl-2-oxobutyric acid; the Results do the reverse.
    - The Highlights name alanine and valine, but Table 2 gives alanine PM 0.0 (−1.0–2.0) and valine NIE 1.01 (0.99–1.01).
    - In Table 2, 2-hydroxybutyric acid has NIE 1.01 (0.99–1.02), crossing the null, but is called a mediator in the Abstract.
  - **Glycine direction.** Glycine shows a positive indirect effect, NIE 1.01 (1.00–1.03). Because glycine is protective, that requires the PRS to lower glycine, yet glycine is absent from the reported PRS-associated metabolites and no PRS–glycine estimate is shown.
  - **Discussion count.** The statement that "we identified 14 metabolites that were associated with the T2DM incidence and genetic risk" conflates two different sets. Their overlap is at most about 9.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Re-specify the mediation analysis
* **WHY:** Glucose is part of the outcome definition. BMI is a post-exposure covariate. The modelling choices behind the natural effects are not reported.
* **WHAT:** Drop BMI from the exposure–mediator and total-effect models, or treat it as a competing intermediate. Remove glucose as a mediator, or report it separately as a positive control. Add baseline HbA1c, or exclude participants near the threshold, as a sensitivity analysis. Correct all mediation results for multiple testing.
* **HOW:** Use a counterfactual mediation framework (e.g., CMAverse or regmedint) with a log-link Poisson outcome model, a linear mediator model, an exposure × mediator interaction term, and 1,000+ bootstrap replicates. State all of this in the Methods. Apply BH across the 43 indirect effects. Because the BCAAs and keto-acids are strongly correlated, add a joint multiple-mediator model or a BCAA principal-component mediator.

#### 2. Fix the PRS–metabolite model and outcome time structure
* **WHY:** "Logistic regression … [with] standardized PRS … as the outcome variable" (Statistical analysis) yielding "odds ratios of circulating metabolites" (Fig. 2) is not a coherent specification for a continuous PRS. The incident-outcome models also ignore variable follow-up length.
* **WHAT:** Model each metabolite (standardized) as a linear function of a restricted-cubic-spline PRS, adjusted only for age, sex, the PCs and pre-analytic factors, since a germline PRS has no lifestyle confounders. For incidence, add a log(follow-up time) offset or use interval-censored survival models.
* **HOW:** Re-run Fig. 2 as β (95% CI) per SD of PRS with a nonlinearity test. Re-estimate the Fig. 1 and PRS RRs with the offset and report both versions.

#### 3. Address attrition and pre-analytic confounding
* **WHY:** Restricting to follow-up attendees (15,262 excluded) introduces healthy-participant selection; it does not prevent it, contrary to the Limitations. Non-fasting status and handling delays affect several of the key metabolites.
* **WHAT:** Apply inverse-probability-of-attendance weights. Adjust for time since last meal, sample processing delay and NMR batch.
* **HOW:** Fit an attendance model on the baseline covariates and metabolites in Additional File 3, use stabilized weights in all outcome models, and report weighted and unweighted estimates side by side. Add a sensitivity table restricted to samples processed within a short window.

#### 4. Align scope and claims with the evidence
* **WHY:** "Independent of lifestyle factors," "first study," "may represent useful biomarkers for preventing T2DM tailored to an individual's genetic risk," and the pathway mechanism narrative go beyond what was tested.
* **WHAT:** Replace "independent of lifestyle" with "after adjustment for lifestyle covariates," or add formal PRS × lifestyle interaction tests. Describe the pathway PRS as nominal and hypothesis-generating. Describe mediation as small (about 1–3% for non-glucose metabolites) and conditional on the identification assumptions.
* **HOW:** Revise the Abstract Results/Conclusions, Highlights, and the Discussion paragraphs on mechanism and prevention. Report which metabolite–T2DM and PRS–metabolite associations survive FDR.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** Many internal inconsistencies make it hard to trust the reported numbers.
* **WHAT & HOW:**
  - **Abstract:** The nitrogen compound transport PRS "P < 0.001" conflicts with its 95% CI 1.03–1.70 (P ≈ 0.03).
  - **Results, PRS–metabolites:** "14 metabolites" is followed by 19 named metabolites. Glutamic acid is listed as overlapping but is not among the PRS-associated metabolites.
  - **Results, PRS section:** Eight PRSs were selected, one was significant, yet "the other six" were null. Clarify whether the genome-wide PRS is among the eight.
  - **Results, Table 3 text:** "no metabolites showed a statistically significant natural direct effect" should read *indirect*; nearly all NDEs in Table 3 exclude 1.
  - **Table 2:**
    - Succinic acid PM −1.0 lies outside its own CI (−0.4–1.0).
    - Lysine NIE 1.01 (1.00–1.02) has a negative PM −1.0 (−5.0–1.0), a sign conflict.
    - Arginine NIE excludes 1 but its PM CI spans −2.0–4.0.
    - Glycerol CI "(− 1.0–.0)" is malformed.
  - **Table 3:** Succinic acid PM CI (−0.4–5.0) and acetic acid (−1.0, CI −0.9–3.0) are inconsistent. Also fix the malformed entries Lactic acid "(− 6.03.0)" and Serine "(− 2.0–60)".
  - **Methods, metabolite classes:** 8 + 19 + 6 + 6 + 3 = 42, not 43.
  - **Table 1:**
    - Percentages use non-missing denominators (e.g., regular physical activity 5742/12,461 = 46.1%, not 55.8%), although missForest imputation is described.
    - Drinking categories sum to 12,154.
    - State which data (imputed or observed) are summarized.
    - Explain the column labels "Low PRS" and "PRS 1-SD increase" (apparently a > +1 SD split).
    - The obesity footnote (BMI > 25) conflicts with the Methods (≥ 25).
  - **Figure 1 and 2 captions:** "Total energy intake" appears twice.
  - **Methods, PRS:**
    - "regio-aware" should be "region-aware"; "Genome Ontology" should be "Gene Ontology".
    - The ontology-level restriction is attributed to Mouse Genome Database pathways; check that this is correct.
    - The "> 60,000 SNPs" in Limitations is not reported in the Methods; give the selected P-value threshold and SNP count.
  - **Physical activity frequency categories:** "3–4" is followed by "6–8" times per week, so 5 is missing.
  - **Metabolite names:** "3-methyl-2-oxiovaleric" and "3-Hyudroxybutyric" are misspelled.
  - **Discussion, citations:** The mechanism references shift between paragraphs ([38]/[39] versus [37]/[38]). The mechanisms offered for glycine are not glycine-specific.
  - **Data availability:** Provide the formal TMM controlled-access application route, and deposit the analysis code (PRSice/PRSet commands, R models, mediation scripts) in a public archive.

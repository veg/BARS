# Review of ANON_91

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **3.9 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **2.8 / 8.0**  
* **Score Breakdown:** Rigor: 1.2/3.5 | Claims: 0.8/2.5 | Biology: 0.8/2.0 | Reproducibility: 1.1/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript runs a two-sample Mendelian randomization (MR) analysis to test whether genetic liability to COVID-19 has a causal effect on Graves disease (GD). It uses three exposures from OpenGWAS summary statistics:

* susceptibility: 38,984 cases and 1,644,784 controls
* hospitalization: 9,986 cases and 1,877,672 controls
* very severe disease: 5,101 cases and 1,383,241 controls

The outcome is a GD GWAS with 2,176 cases and 210,277 controls (OpenGWAS ID `bbj-a-123`). Instruments were selected at `P < 5 × 10⁻⁶`, clumped at `r² < 0.001` against a European 1000 Genomes reference, and analysed with IVW, weighted median, MR-Egger, simple mode and MR-PRESSO. This gave 19, 21 and 27 SNPs. All IVW estimates are null:

* susceptibility: OR 0.989, `p = 0.93`
* hospitalization: OR 0.974 (0.852–1.113), `p = 0.70`
* severity: OR 0.979 (0.890–1.077), `p = 0.66`

Cochran Q, the MR-Egger intercept and the MR-PRESSO global test are all non-significant (Table 3). The summary statistics are public. However, the exposure GWAS IDs are not given, the SNP-level instrument table is cited through a broken reference ("presented in 3/7/2025 [16]"), and no analysis code is provided. The pipeline uses standard versioned tools (TwoSampleMR, MR-PRESSO, R 4.3.0).

The analysis is a routine application of standard MR tooling, and most of the tabulated estimates are internally consistent: the reported ORs, CIs and p-values agree on the log scale for 10 of the 12 rows of Table 2. Several problems still undermine the headline conclusion.

* **What the design can test.** The question is whether a recent acute infection triggers or worsens GD. The outcome GWAS records prevalent, hospital-ascertained GD cases, and the manuscript never states when they were diagnosed. For a biobank resource of this kind, recruitment very likely predates 2020. In that case none of the outcome individuals could have been exposed to SARS-CoV-2 before their diagnosis. Under the exclusion restriction the true causal effect is then zero by construction, and any non-null estimate would reflect pleiotropy. The design therefore cannot test the "surge" hypothesis it is used to dismiss.
* **Ancestry mismatch.** The `bbj-` outcome is an East Asian biobank. The exposures were clumped against a European reference, and the Limitations section incorrectly describes the whole analysis as European.
* **Numerical and directional errors.** The susceptibility IVW interval is numerically inconsistent and is repeated in the Abstract. The direction of inference is reversed in Table 2 and in the Results text.
* **Instrument strength and power.** F statistics are described but never reported, and the F formula is wrong. No power calculation is given.
* **Overreach.** A failure to reject the null is presented as evidence of "the absence of a causal link" that "alleviat[es] concerns about a surge."

Most of these issues can be fixed by computational re-analysis and reframing. Fully answering the stated question would need an outcome dataset ascertained after the pandemic began, or an observational design.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Genetic liability to COVID-19 susceptibility has no causal effect on GD (Abstract, Table 2): Methodologically Flawed.**  
  The reported IVW interval (0.405–2.851) cannot belong to OR 0.989 with `p = 0.93`.
  * The log-scale midpoint of 0.405–2.851 is +0.072, not ln(0.989) = −0.011.
  * Its implied SE of about 0.50 would give `p ≈ 0.98`.
  * The MR-Egger interval in the same row (0.786–1.245) has a log-midpoint of exactly −0.011 and an implied SE of 0.117, which gives `p ≈ 0.93`.

  So the IVW and MR-Egger intervals appear to have been swapped. As printed, MR-Egger looks more precise than IVW, which is implausible with 19 SNPs. The error is carried into the Abstract, and the Limitations section then uses it: "the wide CIs for COVID-19 susceptibility suggest that the study may be underpowered." Beyond the arithmetic, the temporal problem described above (pre-pandemic outcome ascertainment) means a null result here is expected whether or not infection affects GD.

* **COVID-19 hospitalization and severity do not increase GD risk: Fragile.**  
  These estimates are arithmetically consistent: the hospitalization IVW interval implies SE ≈ 0.068 and `p ≈ 0.70`. For hospitalization, the CI rules out ORs above about 1.11 per unit increase in the log-odds of genetic liability. But that unit is not "having been hospitalized." Without rescaling (for example per doubling of genetic liability) or any discussion of what a binary-liability estimand means, the bounds cannot be read as limits on the effect of infection itself.

  Three further concerns:
  * **Weak instruments.** These are unquantified. The threshold of `5 × 10⁻⁶`, wrongly called "genome-wide significance" in Instrument Construction, yields more SNPs for severity (27, from 5,101 cases) than for susceptibility (19). That pattern suggests weak or false-positive instruments. In two-sample MR, weak-instrument bias pulls estimates toward the null.
  * **Population mismatch.** The exposure GWAS are clumped against European LD, while the `bbj-` outcome is East Asian. This breaks the two-sample assumption that both samples come from the same population.
  * **Mis-described controls.** In Table 1, the 1.88 million hospitalization controls are described as people who "did not require hospitalization due to COVID-19." A control set of that size must be population controls. This exposure therefore mixes susceptibility with progression.

* **Pleiotropy and heterogeneity tests confirm robustness (Results, Table 3): Overstated.**
  * An MR-Egger intercept with `p > 0.05` from 19–27 SNPs has little power. Methods nevertheless treats it as indicating "an absence of pleiotropy."
  * The text reports the MR-PRESSO global-test p-value (`p = 0.33`) as if it were a causal estimate ("failed to yield statistically significant causal estimates"). Outlier-corrected MR-PRESSO estimates are never shown.
  * Funnel-plot symmetry with about 20 points is weak evidence.
  * The known host-response loci for hospitalization and severity include immune genes (e.g., the interferon/TYK2 and OAS pathways) and possibly the MHC. These are plausible pleiotropic routes to thyroid autoimmunity, but no locus-exclusion sensitivity analysis was done.
  * The text states that leave-one-out analysis "supported the observed causal association" (Figure 4A), although no association was observed.

* **The case definition is robust to self-report (Limitations): Unsupported.**  
  The Limitations section says "sensitivity analyses on subsets of laboratory-confirmed and electronic health record–derived cases support the robustness of our findings." No such analysis appears in Methods, Results, the tables or the figures.

* **The results argue against COVID-19 causing "onset or exacerbation" of GD and "alleviat[e] concerns about a surge" (Abstract, Conclusions): Overstated.**  
  Exacerbation, recurrence and severity of existing GD were not modelled, since the outcome is case-control status. A non-significant result in a design with possibly undefined exposure timing, unreported instrument strength and no power analysis cannot be presented as reassurance at the population level. The Discussion also cites observational studies as "further corroborating" and lending "robust support" to the MR null. Some of the cited findings run the other way (e.g., [29] and [31] report associations), and they address a different estimand.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Define the Estimand and Resolve Exposure Timing and Direction
* **WHY:** If the GD cases were diagnosed before 2020, genetic liability to COVID-19 cannot act through infection, so the exclusion restriction forces the causal effect to zero. Separately, Table 2 ("association between Graves disease and COVID-19", with COVID-19 traits as column headers under "Outcome") and the Results text ("GD did not significantly increase the risk") describe the reverse direction from the one stated in Methods. The Outcome Data section also says that "genetic instruments used for GD" were derived from the outcome GWAS.
* **WHAT:** State the outcome's ascertainment period. Reframe the analysis as a test of shared genetic liability or pleiotropy rather than of an infection-triggered effect, unless a GD outcome dataset ascertained after 2020 can be used. Make the exposure → outcome direction consistent throughout.
* **HOW:** Report the recruitment and diagnosis years for the outcome GWAS. If they precede 2020, revise the Objective and Conclusions accordingly. Relabel Table 2 as "COVID-19 phenotypes (exposure) → GD (outcome)" and correct the Results sentences. If a reverse-direction (GD → COVID-19) analysis was actually run, report it as a separate, clearly labelled bidirectional analysis.

#### 2. Report Instrument Strength, Fix the F Formula, and Quantify Power
* **WHY:** Weak instruments bias two-sample MR toward the null, and a null result is the paper's only finding. F statistics are promised but never reported. The formula as printed, `F = (R²/K)/[(1−R²)(N−K−1)]`, multiplies where it should divide.
* **WHAT:** Give per-SNP and mean F statistics, the total R² for each exposure, and the minimum detectable OR at 80% power. Repeat the analysis at `P < 5 × 10⁻⁸`.
* **HOW:**
  * Use `F = [R²(N−K−1)] / [K(1−R²)]` or per-SNP `β²/SE²`, and drop instruments with F < 10.
  * Use an analytic MR power calculator with the GD case fraction (2,176 / 212,453 ≈ 1.0%) to state which ORs the design could have detected.
  * Rescale the log-ORs per doubling of the odds of genetic liability (multiply by ln 2 ≈ 0.693) so readers can judge clinical relevance.
  * Present the CI upper bounds as the main quantitative result.

#### 3. Address Ancestry Mismatch and Pleiotropic Loci
* **WHY:** The `bbj-a-123` outcome is East Asian, while clumping used European LD. The exposure GWAS ancestry mix is not stated. Differences in allele frequency and LD across ancestries can mis-specify instruments. Immune-gene instruments may affect GD directly.
* **WHAT:** Run ancestry-matched analyses and sensitivity analyses that exclude pleiotropic loci.
* **HOW:**
  * Either repeat the analysis with a European GD outcome GWAS against European-ancestry exposure summary statistics, or use East Asian–specific exposure statistics with an EAS LD reference.
  * Exclude the extended MHC (chr6, roughly 25–34 Mb) and known immune host-response loci, and re-estimate.
  * Report outlier-corrected MR-PRESSO estimates, I²GX for MR-Egger, and Steiger directionality filtering.
  * List the exposure GWAS IDs and assess possible sample overlap.

#### 4. Align Scope and Claims with Empirical Support
* **WHY:** "Underscore the absence of a causal link," "onset or exacerbation," and "alleviating concerns about a surge" all go beyond a non-significant result whose power is unknown. The subset sensitivity analysis described in the Limitations section is not shown.
* **WHAT:** Temper the conclusions to "no evidence of an effect; effects larger than X cannot be excluded/are excluded." Remove "exacerbation." Either report the case-definition subset analysis or delete the claim.
* **HOW:**
  * Rewrite the Abstract Conclusions and Principal Findings sections around CI bounds.
  * Stop describing observational studies as "corroborating" the MR null.
  * Remove tangential material on vaccine immunogenicity [28], other autoimmune diseases [23], and physical activity and mental health [32]. These read as insertions unrelated to the analysis.
  * Correct the Limitations sentence that calls the analysis European.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Numerical, reference and labelling errors reduce confidence in the reported results.
* **WHAT & HOW:**
  * **Table 2 / Abstract:** Correct the susceptibility IVW interval (0.405–2.851 appears to be swapped with the MR-Egger interval 0.786–1.245). Re-check the MR-Egger `p = 0.89` against whichever interval is correct.
  * **Data Sources for Exposures:** Replace "presented in 3/7/2025 [16]" with a working supplementary table reference that lists the SNPs, β, SE, effect alleles and F statistics.
  * **Instrument Construction:**
    * Correct the F formula.
    * Do not call `5 × 10⁻⁶` "genome-wide significance."
    * State the clumping window in kb.
    * Write the clumping criterion as removing SNPs with `r² ≥ 0.001` relative to the index SNP.
    * Use consistent `r²` notation.
  * **Table 1:** Repair the malformed header row ("Cases | Controls" placed under the column titles) and correct the control definitions to population controls.
  * **Results:**
    * Delete "supported the observed causal association" (Figure 4A).
    * Do not present the MR-PRESSO global-test `p = 0.33` as a causal estimate.
    * Remove the duplicated mention of MR-PRESSO `p = 0.33` in the hospitalization paragraph.
  * **Statistical Analyses:** Remove the repeated ethics statement at the end of the section.
  * **Citations:**
    * [21] is described as a review of GD pathogenesis (Smith and Hegedüs) and later as a COVID-19 thyroid case report (Smith et al). Check which is correct.
    * [10] is described as a review of post-COVID thyroid sequelae in the Introduction and as an AITD–severity meta-analysis in the Discussion. Reconcile the two.
    * Replace "conducted within the past 5 years" for [24] with the study details.
  * **Abbreviations:** Correct "Mendelian randomizaion."
  * **Reproducibility:** Give the TwoSampleMR and MR-PRESSO package versions and the analysis script so the harmonized instrument set can be regenerated.

# Review of ANON_103

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.0 / 10.0** (Strong / Sound) | **Scientific Core Score:** **5.4 / 8.0**  
* **Score Breakdown:** Rigor: 2.4/3.5 | Claims: 1.5/2.5 | Biology: 1.5/2.0 | Reproducibility: 1.6/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks whether genome-wide polygenic scores (GPS) can find population subgroups whose disease risk matches that of rare monogenic mutation carriers. The authors built 31 candidate scores for each of five diseases: CAD, atrial fibrillation, type 2 diabetes, inflammatory bowel disease and breast cancer. These came from 24 pruning-and-thresholding scores and 7 LDPred scores, derived from published European-ancestry GWAS summary statistics and a 1000 Genomes LD panel of 503 Europeans. They chose the best score by covariate-adjusted AUC in a UK Biobank Phase 1 validation set (N = 120,280) and then evaluated it in a separate Phase 2 testing set (N = 288,978). Testing AUCs were 0.81, 0.77, 0.73, 0.63 and 0.69, matching validation almost exactly (Table 1). The authors compared progressively more extreme GPS tails with the rest of the population using logistic regression. By this method, 8.0%, 6.1%, 3.5%, 3.2% and 1.5% of individuals had odds ratios ≥ 3.0 (Table 2). For CAD, the 8.0% is 20 times the 0.4% familial hypercholesterolemia (FH) carrier frequency taken from earlier literature. The score weights are released on a public research portal. The individual-level data are available through controlled-access UK Biobank application (application number given). No analysis code is released, but the pipeline chains published tools: LDPred, PLINK 1.90b/PLINK2, Hail, pROC and R 3.4.3.

The main technical contribution holds up. Model selection and evaluation are properly separated across two large, non-overlapping releases, the tail odds ratios are internally consistent between Tables 2 and 3, and a sensitivity analysis excluding related individuals is reported (Supplementary Table 10). The main limitations sit between the statistics and the clinical framing:
- **Covariates inflate the headline AUCs.** Every reported AUC comes from a model that includes age, sex, array and four PCs. The discrimination from the GPS alone is never isolated in the main text.
- **The design measures odds of prevalent disease, not risk.** The data are cross-sectional and mix prevalent and possibly incident disease, so "x-fold increased risk" overstates what is measured. There is no prospective, absolute-risk or age-of-onset analysis.
- **Extreme-tail estimates lack uncertainty.** The "carrier" thresholds were found in the testing data and come without confidence intervals. The smallest tails (for example, 0.05% for type 2 diabetes) are very imprecise.
- **The monogenic comparison is asymmetric.** It sets an internally estimated tail odds ratio against a literature-derived "up to 3-fold" FH estimate.
- **Clinical utility is asserted, not tested.** The claim that the score adds to what clinicians already have rests on descriptive prevalence comparisons (Supplementary Table 8), not on any incremental-discrimination or reclassification analysis.

All of these can be fixed by computational re-analysis of the existing UK Biobank data (incident follow-up, GPS-only and incremental AUC, bootstrapped tail thresholds, corrected phenotype definitions) plus tempered claims. No new data are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **The selected GPS discriminates disease and replicates from validation to testing (AUC 0.63–0.81): Moderately Supported.**  
  Replication between the two releases is clean: the scores were chosen in Phase 1 and evaluated unchanged in Phase 2 (Table 1). However, every AUC comes from a logistic model that also includes age, sex, array and four PCs (Table 1 footnote; Methods). For CAD in a cohort aged 40–69, age and sex alone give substantial discrimination, so an AUC of 0.81 cannot be credited to the GPS. The covariate-only and GPS-only AUCs, and the difference between them, are not reported. Incremental Nagelkerke R² is relegated to Supplementary Table 9. Phase 1 and Phase 2 are not a random split: Phase 1 contains a disproportionate share of UK BiLEVE-array participants. The array indicator partly handles this, but the difference in validation and testing composition is not discussed.

* **8.0%, 6.1%, 3.5%, 3.2% and 1.5% of the population have ≥ 3-fold increased risk: Moderately Supported (≥ 3-fold) / Fragile (≥ 4- and ≥ 5-fold).**  
  The ≥ 3-fold proportions agree with Table 3. For example, the top 5% for CAD has OR 3.34 and the top 8% sits near 3.0. The numerators and denominators in Table 2 reproduce the stated percentages exactly. Three problems limit how far these numbers can be taken:
  - **Odds, not risk.** The quantity estimated is the odds ratio of prevalent disease in a tail versus everyone else, not a relative risk of incident disease. At 1–4% prevalence the two are close, but the wording should match the estimand.
  - **Thresholds chosen in the testing set.** The tail cut-offs were found by searching the testing data for where the point estimate crosses 3, 4 or 5. They were not fixed in the validation set and then applied, so they were never validated themselves.
  - **No uncertainty, and tiny tails.** Table 2 gives no intervals. Some cells rest on very few individuals: 144 for type 2 diabetes at ≥ 5-fold and 158 for breast cancer at ≥ 5-fold, which at the observed prevalences means only a few dozen cases or fewer. Also, the odds ratio applies to the tail as a group. Individuals just above the threshold have lower risk than the group average, so the "carrier" analogy overstates the risk of a typical tail member.

* **For CAD, the GPS identifies 20 times as many people as FH mutations "at comparable or greater risk": Overstated.**  
  The arithmetic (8.0 / 0.4 = 20) is correct, but the two sides of the comparison are not measured the same way:
  - **Different sources and wording.** The FH figure ("up to 3-fold") comes from an external study with its own design, reference group and phenotype. The GPS figure is an internal odds ratio of prevalent disease against the rest of the population.
  - **Same cohort not used.** FH or other monogenic carriers were not identified in the same cohort with the same model, which is what a symmetric comparison would need.
  - **Risk is more than a relative ratio.** "Comparable risk" also involves absolute risk, age at onset and lifetime LDL exposure, where FH differs from a high polygenic score. None of these is assessed.

* **High-GPS individuals cannot be identified from conventional risk factors, which supports clinical use: Overstated.**  
  The evidence is a set of univariate prevalence contrasts (Supplementary Table 8): hypercholesterolemia 20% vs 13%, hypertension 32% vs 28%, family history 44% vs 35%. These show only that GPS is weakly correlated with these factors. They do not show that GPS improves risk prediction beyond an established clinical risk equation, and no ΔAUC, net reclassification or decision-curve analysis is given. The statement that GPS keeps its predictive value from birth is not tested in a cohort aged 40–69 at recruitment, and GPS-by-age interaction is not examined. The closing call to "contemplate the inclusion of polygenic risk prediction in clinical care" goes beyond what was evaluated.

* **The observed risk gradient matches the gradient predicted from the GPS (Supplementary Figs. 2–3): Fragile.**  
  The predicted probabilities come from a GPS-only logistic model fitted to the same data. A roughly exponential rise in the upper tail is expected by construction when a logistic link is applied to a normally distributed score. "Consistent" is not quantified with a calibration slope or intercept, an observed-to-expected ratio per decile, or a goodness-of-fit test.

* **Relative risk strata should generalize despite healthy-volunteer selection: Fragile (asserted, not tested).**  
  The Discussion gives this as an expectation, with no analysis behind it. The restriction to white British participants is acknowledged appropriately, and the equity limitation is clearly stated.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Separate the GPS's own discrimination from covariates and test whether it adds to clinical prediction
* **WHY:** The covariate-adjusted AUCs in Table 1 mix GPS signal with age and sex. Without an incremental comparison against standard clinical predictors, the clinical-utility claim is untested.
* **WHAT:** For each disease, report the AUC for covariates only, for the GPS alone, and for both together, with ΔAUC. For CAD, also test GPS added to a recognized clinical risk score built from UK Biobank baseline variables.
* **HOW:** In the testing set, fit nested logistic models (and Cox models; see item 2). Compare AUCs with DeLong tests in pROC and report the difference with a 95% CI. Add a categorical net reclassification index and a decision-curve analysis at clinically used risk thresholds. Report all of these in an expanded Table 1 and a new supplementary table.

#### 2. Use incident disease, and make phenotype definitions consistent
* **WHY:** Combining prevalent cases ascertained at ages 40–69 with any post-enrollment events leaves the estimand undefined. It is open to survival bias, since people who died of early disease were never enrolled. It also cannot give the absolute or age-specific risk that clinicians would use. The Methods say "prevalent disease", but hospital-record ascertainment may include events after enrollment, while breast cancer is explicitly limited to diagnoses before enrollment. Some code sets are also inconsistent:
  - **IBD:** ICD-9 555.X is Crohn's disease, while ICD-10 K51.X is ulcerative colitis. ICD-10 K50.X (Crohn's) and ICD-9 556.X (ulcerative colitis) are left out.
  - **Type 2 diabetes:** ICD-9 codes are omitted, and nothing excludes type 1 diabetes in self-reported cases.
* **WHAT:** Analyse prevalent and incident disease separately. Estimate hazard ratios for incident events and cumulative incidence by GPS stratum. Correct the code lists.
* **HOW:** Exclude prevalent cases at baseline. Fit Cox models from the enrollment date with the same covariates, and plot age-as-timescale cumulative incidence for top-tail versus remaining participants. Re-run Tables 1–3 with the corrected IBD and type 2 diabetes definitions, and show a self-report-excluded sensitivity analysis.

#### 3. Put uncertainty on the tail thresholds and fix them before testing
* **WHY:** The ≥ 3-, ≥ 4- and ≥ 5-fold proportions in Table 2 are point estimates from thresholds found in the testing data. The smallest tails rest on very few cases.
* **WHAT:** Set the percentile cut-offs in the validation set and apply them unchanged to the testing set. Report CIs for both the odds ratios and the population proportions in Table 2. Quantify calibration.
* **HOW:** In Phase 1, find the smallest tail whose odds ratio's lower confidence bound is ≥ 3 (and likewise for 4 and 5), then apply those percentiles to Phase 2. Bootstrap the testing set (for example, 1,000 resamples) to get intervals on the proportion above each threshold. Mark cells with fewer than 50 cases as unstable. For Supplementary Figs. 2–3, add calibration slope and intercept, and observed-to-expected ratios with CIs, using out-of-sample predictions fitted in validation and applied in testing.

#### 4. Bring the monogenic comparison and the clinical framing in line with what was shown
* **WHY:** The "20-fold" headline compares a literature FH estimate with an internally estimated tail odds ratio. "x-fold increased risk" is used throughout for odds ratios of prevalent disease. The final sentence of the Abstract proposes clinical use without any incremental or prospective evaluation.
* **WHAT:** Either compare monogenic and polygenic risk directly within the cohort, or restate the comparison as indicative. Replace "risk" with "odds of prevalent disease" wherever the logistic design applies.
* **HOW:**
  - **Direct comparison:** Identify FH-causing variants present on the arrays or well imputed (or, as a stated proxy, severe hypercholesterolemia such as LDL ≥ 190 mg/dL before treatment). Estimate their odds ratio with the same covariates and reference definition used for the GPS tails.
  - **Abstract:** Change "greater than three-fold increased risk" to "odds ratio ≥ 3 for prevalent disease relative to the remainder of the cohort".
  - **Clinical sentence:** Rephrase as a call for prospective evaluation of incremental value.
  - **Age claim:** Qualify the "from birth" statement, since GPS performance at ages below 40 was not assessed.
  - **Generalizability:** Present the healthy-volunteer argument as a hypothesis, not an expectation.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** A few internal inconsistencies make it harder to tell which dataset produced which result.
* **WHAT & HOW:**
  - **Statistical analysis section, sample size:** "288,278 participants" should be 288,978.
  - **Statistical analysis section, selection wording:** "the GPS with the best discriminative capacity in the testing dataset was calculated in the testing dataset" should say the score was selected in the *validation* dataset. As written, it implies selection on the test data.
  - **Table 1, CAD validation prevalence:** 3,963/120,280 is 3.3%, not 3.4%.
  - **Table 1, type 2 diabetes validation prevalence:** 2,785/120,280 is 2.3%, not 2.4%.
  - **Table 1 breast cancer row:** "r/ 2 < 0.2" should read r² < 0.2.
  - **Table 2 formatting:** Slashes are missing in "10,099 288,978", "9,209 288,978" and "2,020 288,978".
  - **Table 2, "Any of the five diseases" row:** State how the female-only breast cancer stratum enters the 288,978 denominator.
  - **Table 3 title:** It reads "Prevalence and clinical impact of a high GPS", but the table reports only adjusted odds ratios. Retitle it, or add tail prevalences.
  - **Figure cohort mismatch:** Figure 2b–c and Figure 3 captions say "validation cohort", while the Methods describe percentile binning in the testing dataset and Figure 2a uses the testing set. Redraw all percentile plots in the testing set, or state why the validation set (used for model selection) was used.
  - **Unreported tool details:** Give the LDPred version, LD radius and sample-size inputs, the Hail version, and the share of score variants passing INFO > 0.3 in each set. Discuss whether INFO > 0.3 is permissive enough to add noise.
  - **Discovery GWAS overlap:** Document the stated lack of overlap with UK Biobank for each discovery GWAS, especially the large breast cancer consortium.
  - **Grammar:** "conventional risk factors such as hypercholesterolemia was present" should be "were present".
  - **Breast cancer mortality statement:** Qualify "the leading cause of malignancy-related death in women" by geography. In several high-income populations, lung cancer has higher mortality.
  - **Supplementary Materials heading:** It is empty in the supplied text. Confirm that Supplementary Tables 1–10 and Figures 1–3 are included.

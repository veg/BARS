# Review of ANON_171

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **4.3 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **3.3 / 8.0**  
* **Score Breakdown:** Rigor: 1.4/3.5 | Claims: 1.0/2.5 | Biology: 0.9/2.0 | Reproducibility: 1.0/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors ran a cross-sectional, three-hospital survey of the gut microbiota in pulmonary and critical care medicine (PCCM) inpatients. They sequenced the 16S rRNA V3–V4 region from stool collected on admission day 1 in 374 inpatients (Hospital 1 n = 91, Hospital 2 n = 133, Hospital 3 n = 150) and 105 healthy controls recruited through an earlier COPD cohort. Reads were processed on a commercial cloud platform: FLASH merging, QIIME 1.9.1 97% OTU clustering, RDP classifier against GreenGenes 13.8. The main analyses were alpha diversity (ACE, Shannon, Chao1, Simpson), beta diversity with ANOSIM/PERMANOVA, PAM-based enterotyping, Wilcoxon tests at family level, db-RDA against eight clinical variables, and a random-forest classifier. Reported findings are lower alpha diversity in inpatients, a significant but weak difference in community structure (ANOSIM R = 0.0371, P = 0.001), an Enterococcaceae-dominated enterotype seen only in inpatients, 15 differentially abundant families, age and medical costs as the strongest db-RDA covariates (R² = 0.0735 and 0.0518), and a genus-level classifier with AUC = 0.75 (95% CI 0.69–0.80). Raw reads are deposited in GSA (CRA012416). Clinical metadata are available only on request, and no analysis code is provided.

The dataset is reasonably large and multicentre, and the direction of the main signal fits prior reports on hospitalized patients: lower diversity, Enterococcus enrichment, and loss of Lachnospiraceae, Ruminococcaceae and Prevotellaceae. However, the design cannot attribute these differences to respiratory disease or to a gut-lung axis. There is no hospitalized non-respiratory comparator. The controls differ from patients in BMI and smoking (53.5% vs 28.6% ever-smokers), and it is not stated whether they were sampled and sequenced in the same batch. Several key analyses are underspecified or internally inconsistent: the random-forest validation scheme is absent from Methods, the text reports three enterotypes while the Abstract says four, and the stated taxonomy database does not match the taxon names used. Effect sizes for community separation are very small, yet the text calls them "marked", "distinct" and "substantial". Much of this can be fixed by computational re-analysis of the existing data (covariate-adjusted compositional models, properly cross-validated classification with leave-one-hospital-out testing, documented rarefaction) plus a substantial reframing of the gut-lung axis conclusions. The missing non-respiratory inpatient control can only be acknowledged as a limitation unless new samples are collected.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Inpatients have lower gut microbial alpha diversity than healthy controls: Moderately Supported.**  
  The direction is consistent across ACE, Shannon and Chao1 (Fig. 1A–H) and across disease subgroups (Fig. 6A). However, sequencing depth per sample, the rarefaction depth, and the number of samples lost to QC are not reported, and richness estimators (ACE, Chao1) depend strongly on depth. The Results say Simpson was *higher* in inpatients, which only means lower diversity if Simpson is reported as dominance (D) rather than 1 − D. The Discussion then lists Simpson among the "lower alpha diversity indices", which contradicts the Results. Statistical Analysis says results were "adjusted for age and smoking history", but ANOVA and Kruskal–Wallis tests as described cannot carry covariates, and BMI (P < 0.01 in Table 1) is not mentioned.

* **"Marked" overall microbiota structure differences between inpatients and controls: Overstated.**  
  ANOSIM R = 0.0371 means near-complete overlap of between- and within-group rank distances. The test is significant only because n = 479. The NMDS result (Fig. 3A) repeats the same ANOSIM R and P, because ANOSIM depends on the distance matrix, not on the ordination, so it is not independent confirmation. The value R² = 0.035 (Fig. 3B) is labelled ANOSIM but is a PERMANOVA-type statistic, and a separate PERMANOVA gives P = 0.021. None of these support "distinctly separated" (Results) or "substantial differences" (disease subgroup section). Hospital site and control status are also confounded, since all controls form one group with no site of their own.

* **An Enterococcaceae enterotype is exclusive to PCCM inpatients: Fragile.**  
  The Abstract and Discussion report four enterotypes, while the Results and the Fig. 3C legend name three (Lachnospiraceae, Enterobacteriaceae, Enterococcaceae). The chosen K, the CH index values, and the clustering level are not shown. The Methods also contradict themselves on visualization ("BCA when K ≥ 3, or PCoA when K is 2 or greater"). Several reported proportions do not match the stated denominators: 12.8% of 91 (Hospital 1) and 15.4% of 133 (Hospital 2) are not whole counts. The same holds for 13.0% of 81 (airway) and 17.4% of 24 ("others"), where 17.4% equals 4/23. This suggests post-QC sample sizes that are never reported. Biologically, an Enterococcus-dominated cluster in hospitalized adults is a well-known non-specific marker of hospitalization, prior drug exposure, and acid suppression. Without a non-respiratory inpatient comparator, "disease-specific associations" (Discussion) cannot be inferred.

* **Fifteen bacterial families differ between groups (higher Enterococcaceae, Lactobacillaceae, Erysipelatoclostridiaceae, Clostridiaceae, Tannerellaceae in inpatients): Fragile.**  
  Univariate Wilcoxon tests on relative abundances ignore compositionality. Neither the number of tests in the Bonferroni family nor the adjusted P values are given. Adjustment for smoking, BMI, and site is claimed but not demonstrated. The family names Erysipelatoclostridiaceae, Tannerellaceae and Verrucomicrobiota belong to SILVA 138 / GTDB-era nomenclature and do not exist in GreenGenes 13.8, the database named in Methods. Either the database statement is wrong or the taxonomy was reassigned in an unreported step. Fig. 7 applies ANOVA to heavily skewed, zero-inflated proportions.

* **A genus-level random forest distinguishes inpatients from controls (AUC = 0.75): Methodologically Flawed as reported.**  
  The Methods do not describe the random forest at all: no software, number of trees, cross-validation design, handling of the 374:105 class imbalance, or how the 95% CI was obtained. The 15 genera were chosen "following feature selection based on variable importance". If that selection was made on the full dataset before the ROC was computed, the AUC is optimistically biased by information leakage. No hospital-held-out validation is reported, so the classifier may partly be detecting site or batch. Calling Blautia, Subdoligranulum, Enterococcus and Klebsiella the "four most abundant" retained genera describes abundance, not discriminatory importance. An AUC of 0.75 for healthy community members versus hospitalized patients is a modest result and does not support "non-invasive indicators".

* **Age, medical costs and length of stay are associated with community composition, supporting microbiota-based prognostication: Overstated.**  
  The db-RDA R² values are 0.0265–0.0735. They come from univariate fits with no multiple-testing correction and no adjustment for diagnosis group or hospital. Both covariates plausibly drive costs and length of stay (NSCLC makes up 34.2% of the cohort, and costs depend on the institution). The Discussion's claim of "potential for prognostication or treatment stratification in critical care settings" is not tested. No outcome model, time-to-event analysis, or adjustment for disease severity is presented.

* **The findings demonstrate the significance of the gut-lung axis in respiratory disease pathogenesis (Abstract, Conclusions): Overstated.**  
  A cross-sectional contrast between hospitalized patients and community controls cannot separate respiratory disease from hospitalization, illness severity, diet, medications, or smoking. The Limitations section acknowledges that causality cannot be established, yet the Conclusions still refer to "involvement of gut microbiota in the pathogenesis of respiratory diseases".

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Address Control-Group Confounding and Cohort Definition
* **WHY:** Controls come from a separate COPD-cohort recruitment frame and differ in BMI and smoking. Their sampling date, storage time, DNA extraction batch and sequencing run are unreported. The exclusion criteria (no antibiotics or systemic corticosteroids within 4 weeks, no comorbidities affecting the microbiota) sit poorly with a cohort that is 27.8% lung infection and 9.9% respiratory failure. The Discussion then invokes comorbidities and glucocorticoid use as explanations, which contradicts these exclusions.
* **WHAT:** Document control inclusion criteria, the timing of control sampling, and sequencing batch structure. Report how many inpatients were screened and excluded under each criterion. Record or at least discuss proton-pump inhibitor, metformin, prior-hospitalization, and chemotherapy or immunotherapy exposure (for NSCLC).
* **HOW:** Add a STROBE-style flow diagram. Add a supplementary table of sequencing run and extraction batch by group, and include batch as a covariate or PERMANOVA stratum. Add smoking status, smoking index, BMI and sex to Table 1 analyses, and fit them as covariates (see item 3). Explain how lung-infection and respiratory-failure patients met the 4-week antibiotic exclusion, or revise the exclusion text to describe what was actually applied.

#### 2. Specify and Re-Validate the Random-Forest Classifier
* **WHY:** Without a stated validation design, AUC = 0.75 cannot be interpreted. Feature selection outside the resampling loop inflates performance, and a single pooled control group allows site or batch effects to drive classification.
* **WHAT:** Use a fully nested cross-validation with feature selection inside each fold, and add leave-one-hospital-out evaluation. Report AUC with CI, balanced accuracy, and precision-recall.
* **HOW:** Use the existing genus table, for example randomForest or ranger in R with repeated 5-fold nested CV. Handle class imbalance by stratified sampling or class weights. For the hospital-held-out test, train on two hospitals plus a random subset of controls and test on the third hospital plus the held-out controls. Report a permutation-based null AUC distribution (labels shuffled 1000 times), and rank retained genera by mean decrease in accuracy or Gini, not by abundance.

#### 3. Replace Univariate Relative-Abundance Tests with Covariate-Adjusted Compositional Models
* **WHAT:** Re-run differential abundance with compositionally aware methods. Report effect sizes and adjusted q-values, and state which covariates were actually included.
* **WHY:** Wilcoxon tests and ANOVA on proportions cannot adjust for smoking, BMI, age or hospital, and they ignore compositional dependence. The claimed adjustment is therefore unverifiable.
* **HOW:** Apply MaAsLin2, ANCOM-BC2 or ALDEx2 at family and genus level, using the model `taxon ~ group + age + sex + BMI + smoking + hospital/batch`, and report BH-FDR q-values. Run PERMANOVA (adonis2, by = "margin") with the same covariates and report the group R² alongside the ANOSIM R. Do the same for db-RDA, adding diagnosis group and hospital before testing costs and length of stay. Report rarefaction depth, or use depth-robust diversity estimators, and add per-sample read counts to a supplementary table.

#### 4. Align Claims with the Effect Sizes and Design
* **WHY:** ANOSIM R ≈ 0.04, AUC = 0.75, and db-RDA R² ≤ 0.074 are weak associations from a cross-sectional design with no hospitalized non-respiratory comparator. Statements about "marked" separation, "disease-specific" enterotypes, "prognostication", and "pathogenesis" go beyond what was tested.
* **WHAT:** Present the work as a descriptive survey of microbiota differences associated with PCCM hospitalization.
* **HOW:** In the Abstract and Results, replace "marked overall microbiota structure differences" with a statement giving the ANOSIM R and PERMANOVA R². In the Discussion, remove "disease-specific associations" and "prognostication or treatment stratification". Rewrite the Conclusions to say that dysbiosis was *observed in* PCCM inpatients, without implying involvement in pathogenesis. Add a limitations paragraph on the lack of a hospitalized non-respiratory control, possible reverse causation (acute illness and reduced intake altering the microbiota), and unmeasured medication exposures.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Numerical and methodological inconsistencies weaken confidence in the pipeline and the reported results.
* **WHAT & HOW:**
  * Abstract and Discussion say "four enterotypes"; Results and Fig. 3C say three. Make them agree and show the CH index across K.
  * Table 1, male sex: 252/374 = 67.4%, not 69.6%. Correct the count or percentage and recompute P. The age comparison (63.2 ± 12.4 vs 65.3 ± 13.2) gives p ≈ 0.13–0.15 by two-sample t-test, not 0.192. Please check it.
  * Table 1 footnote applies "chi-square test" to continuous data. Specify which test was used for each row, and state whether the smoking index is averaged over smokers only or all subjects.
  * Enterotype proportions (12.8% of 91, 15.4% of 133, 13.0% of 81, 17.4% of 24) do not match whole counts. Report post-QC n per group and the raw counts.
  * The Methods state GreenGenes 13.8, but the taxon names (Erysipelatoclostridiaceae, Tannerellaceae, Verrucomicrobiota) are SILVA 138 nomenclature. State the actual reference database and version.
  * The 16S library description mentions "in vitro transcription and labeling, as well as hybridization", which is microarray wording that does not apply to amplicon sequencing. Remove it.
  * "Four major groups" (Methods) and "four distinct disease groups" (Results) each list five categories.
  * The enterotyping method is attributed to Costea et al. as ref. [18], which is the Majorbio platform citation, and later as [19]. Fix the citation.
  * The Background names three author groups (Thibeault, Pérez-Cobas, Dang) but cites only two references [12, 13].
  * Fig. 3B reports R² as "ANOSIM". Label it as PERMANOVA or report the correct statistic.
  * Weighted UniFrac is listed in Methods but never reported. Either report it or remove it.
  * Fig. 1 and Fig. 4 legends cite ANOVA for two-group comparisons. Specify the test actually used per panel.
  * Describe the random forest fully in Methods (software, parameters, CV scheme, CI method).
  * Deposit the OTU/genus tables, sample metadata (de-identified clinical covariates, hospital, batch) and analysis scripts in a public archive alongside CRA012416, so the downstream analyses can be reproduced without the proprietary cloud platform.

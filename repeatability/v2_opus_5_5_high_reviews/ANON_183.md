# Review of ANON_183

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **5.2 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **3.7 / 8.0**  
* **Score Breakdown:** Rigor: 1.5/3.5 | Claims: 1.0/2.5 | Biology: 1.2/2.0 | Reproducibility: 1.5/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors look for a transcriptomic marker of overall survival (OS) in patients with advanced bladder cancer (BC) treated with immune checkpoint inhibitors (ICI). They took 1,517 non-epithelial cells (out of 36,300) from a 7-patient scRNA-seq dataset (GSE135337) and used Scissor (Cox family, α = 0.1) to link them to an 89-patient ICI-treated bulk cohort (GSE176307). This gave 115 Scissor⁻ cells associated with better survival (about 63% macrophages and 27% plasma cells) and 173 Scissor⁺ cells. Comparing Scissor⁻ cells with "other cells without Scissor⁺ cells" gave 15 upregulated genes. Ten of these (SSR4, RGS1, HLA-DRB5, APOE, C1QA/B/C, APOC1, JCHAIN, DERL3) were averaged as within-cohort z-scores to form the BC-GS score. Patients were split at the median. High BC-GS was linked to longer OS in GSE176307 (HR = 0.49), IMvigor210 (n = 195, HR = 0.70, 95% CI 0.49–0.99) and UC-GENOME (n = 101, HR = 0.36). The authors then cross-classified BC-GS with median-split TMB, compared Mariathasan pathway scores between groups, and ran CIBERSORT deconvolution. All cohorts are public, and the custom code is said to be in a public repository.

The paper applies a reasonable integrative workflow to public ICI cohorts, and the direction of effect is the same in two external cohorts. The main conclusions, however, go beyond the evidence in four ways:
- **The derivation cohort is presented as validation.** GSE176307 supplied the survival phenotype used by Scissor, yet its HR is reported as one of "three independent datasets."
- **Gene selection may have used the validation data.** The 10 genes were chosen as "stably overexpressed … across the datasets," with no stated rule.
- **Prognostic and predictive claims are conflated.** Every cohort is ICI-treated and there is no non-ICI comparator, so the signature cannot be called predictive of ICI benefit.
- **Added value over TMB is asserted, not tested.** There is no multivariable model, no concordance or likelihood-ratio comparison against TMB alone, and no comparison with existing signatures or PD-L1.

The gene list is also largely a set of macrophage (C1Q, APOE, APOC1) and plasma cell (JCHAIN, DERL3, SSR4) markers. So the mechanistic analyses (pathway scores, CIBERSORT) are partly tautological. Most of these problems can be fixed by computational re-analysis of the existing cohorts and by reframing. No new data are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **BC-GS stratifies OS in ICI-treated BC across three independent cohorts: Fragile.**  
  The GSE176307 result (HR = 0.49, p = 0.008) is an in-sample estimate, because the same cohort's OS defined the Scissor⁻ cells. It is not validation. Of the two external cohorts, IMvigor210 is borderline (upper CI 0.99, p = 0.043). That cohort was also cut from 348 to 195 patients "based on the origin of the bladder tissue," a rule that is not well defined and has no sensitivity analysis. UC-GENOME is restricted to 101 of 180 patients, and the OS time origin (ICI start vs. diagnosis or enrolment) is not stated. That matters for left truncation and immortal-time bias. The phrase "10 stably overexpressed genes … across the datasets were carefully selected" suggests the validation cohorts may have shaped gene selection. If so, they are not independent. The direction is consistent, but all estimates come from within-cohort median splits with no locked threshold.

* **BC-GS is a predictive biomarker of ICI treatment outcome: Overstated.**  
  All three cohorts received ICI, and only OS is analysed. Without a non-ICI cohort (e.g., chemotherapy-treated or TCGA-BLCA) and a biomarker × treatment interaction test, BC-GS can only be called prognostic within ICI-treated patients. Immune-infiltration and C1Q/macrophage signatures are often prognostic regardless of treatment. IMvigor210 includes RECIST response, but objective response is not analysed, although it would test the "treatment response" claim more directly. The Discussion's statement that the findings "can significantly improve the prediction of the therapeutic response" is not supported.

* **BC-GS and TMB are independent and complementary, and combining them improves prediction: Fragile.**  
  The text says the two "could be used independently," but there is no multivariable Cox model with both markers. The correlation between BC-GS and TMB is not reported, and neither is the number of patients with TMB data in each cohort. The improvement claim rests on four-group log-rank tests, with no C-index, time-dependent AUC, likelihood-ratio test or net reclassification against TMB alone. TMB was measured by whole-exome sequencing in IMvigor210 but by different targeted panels in the other cohorts, and each was split at its own median. The UC-GENOME p-value is 0.0025 both for the four-group test (Fig. 4b) and for HH vs. LH (Fig. 4c), which should be checked. The abstract says LL patients had "an increased risk of death," but no HR for LL is reported.

* **BC-GS genes are mainly involved in CD8⁺ T cell activation, antigen presentation and checkpoint pathways: Methodologically Flawed (as stated in the Abstract and Introduction).**  
  The authors' own Reactome and GeneMANIA analysis of the 10 genes points to plasma lipoprotein and complement cascade pathways (Fig. 2b, c). The CD8⁺ T effector, antigen presentation and checkpoint findings are differences in Mariathasan pathway scores between BC-GS groups (Fig. 3a, b). They do not describe the genes in the signature. Because BC-GS is itself an immune-cell abundance score, its correlation with other immune expression scores is expected. The four-group "linear trend" (HH > HL > LH > LL) is an order chosen after the fact, tested with ANOVA plus Tukey, which is not a trend test. Fig. 3b cites Welch tests, while Methods lists t-tests or Wilcoxon tests.

* **Scissor⁻ cells correspond to lipid-associated TAMs (LAM-APOC1), and macrophages drive better survival: Fragile / speculative.**  
  APOE, APOC1 and C1Q genes are general macrophage markers. Their enrichment over monocytes and fibroblasts does not identify a LAM-APOC1 subset without formal subset scoring. CIBERSORT M1 enrichment in high BC-GS groups is partly circular, because the score contains macrophage marker genes. The CIBERSORT comparisons are made between BC-GS groups, not against survival, yet the Discussion says macrophage proportion "was associated with improved survival." The text also cites "Fig. 1a, b, f," but Fig. 1 has only panels a–e.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Separate derivation from validation and make gene selection explicit
* **WHY:** GSE176307 supplied the outcome used by Scissor, so its HR is optimistic. If "stably overexpressed across the datasets" involved IMvigor210 or UC-GENOME, then information leaked from the validation cohorts into selection.
* **WHAT:** Label GSE176307 as the discovery cohort. State a pre-specified, reproducible rule for going from 15 upregulated DEGs to 10 genes that uses only discovery data.
* **HOW:** Report the selection criterion (e.g., minimum expression or detection rate in GSE176307 bulk). Show results for all 15 upregulated DEGs and for the 10-gene subset. Remove "three independent datasets" from Results and Discussion. Check Scissor stability with its built-in reliability significance test and with a sweep of α values (e.g., 0.05–0.5). Report how many Scissor⁻ and Scissor⁺ cells come from each of the 7 patients, so that a single patient cannot be driving the signal.

#### 2. Test added value formally and adjust for confounders
* **WHY:** Separate log-rank tests on median splits cannot show independence from TMB or added value over TMB. Clinical covariates known to affect OS on ICI (ECOG, liver or visceral metastases, prior platinum, baseline haemoglobin, PD-L1 immune-cell status) are not modelled.
* **WHAT:** Fit multivariable Cox models with BC-GS treated as a continuous variable, plus TMB and the clinical covariates available in each cohort. Quantify the gain from adding BC-GS to TMB.
* **HOW:** In each cohort, report HR per SD of BC-GS, its Spearman correlation with TMB, and the TMB sample size. Run a likelihood-ratio test (TMB vs. TMB + BC-GS), Harrell's C and time-dependent AUC at 12 and 24 months with bootstrap CIs. IMvigor210 already contains PD-L1 IC/TC scores, TCGA subtype, immune phenotype and ECOG, so the limitation about PD-L1 comparison can be addressed now. Benchmark against published signatures in the same models: the Mariathasan CD8 Teff and F-TBRS scores, the IFN-γ score, and a plasma cell/B cell or TLS signature.

#### 3. Distinguish prognostic from predictive and analyse response
* **WHY:** Without an untreated or non-ICI comparator, a survival association in ICI-treated patients cannot be attributed to ICI benefit.
* **WHAT:** Add a non-ICI BC cohort and test the interaction, or reframe the paper as prognostic.
* **HOW:** Apply the locked BC-GS (same genes, same scoring) to TCGA-BLCA and/or a chemotherapy-treated metastatic cohort. Report the BC-GS × treatment interaction where a combined model is possible. In IMvigor210, test whether BC-GS is associated with RECIST response (CR/PR vs. SD/PD) using logistic regression and AUC.

#### 4. Address cohort selection, time origin and score construction
* **WHY:** Unexplained cohort reductions (348 → 195; 180 → 101; 103 → 89), an unclear OS time origin in UC-GENOME, voom applied to TPM, and medians specific to each cohort all limit how well the results transfer.
* **WHAT:** Justify each filter and show that results are robust to it.
* **HOW:**
  - Repeat the IMvigor210 analysis in all 348 patients, adjusting for tissue origin.
  - State the OS start point for each cohort. Use left-truncation-adjusted Cox models if OS starts before ICI.
  - Either rerun voom on counts (available for IMvigor210) or use log2(TPM + 1). Show that the results do not depend on this choice.
  - Report results with a fixed threshold taken from the discovery cohort, as well as with median splits.
  - Harmonise TMB, e.g., by using cohort-specific percentile ranks, and report it with the platform noted.

#### 5. Technical, mathematical and editorial cleanup
* **WHY:** Methodological contradictions and broken cross-references make the analysis hard to reproduce.
* **WHAT & HOW:**
  - **DEG analysis:** Methods says both "FindMarkers … DESeq test" and "pseudobulk methods were used instead of single-cell differential expression." With 7 patients and 115 Scissor⁻ cells, state which method was used, how pseudobulk samples were formed per patient, and how many patients contributed to each group.
  - **Bulk processing:** "STAR/Salmon pipeline and quantifying expression using RSEM" names two quantifiers, and "GrCH38 (v22)" is ambiguous. Clarify both, and fix the citation, which points to the Scissor reference [8] rather than the cohort source.
  - **Comparator group:** Define "other cells without Scissor⁺ cells." Acknowledge that DEGs against a mixed background mainly reflect cell-type composition (macrophage and plasma cell markers).
  - **Clustering:** Resolution is said to be "heuristically optimized" by silhouette score yet fixed at 1.0. Report the silhouette values.
  - **Figure cross-references:** Replace the Discussion's "Fig. 1a, b, f" (Fig. 1 has panels a–e). Make the Fig. 2c label ("GENMANIA") match GeneMANIA.
  - **Abstract:** Replace the vague "(p < 0.05, p < 0.001, respectively)" with the exact HRs and CIs. Correct the statement that BC-GS genes are "predominantly involved in CD8⁺ T cell activation…"; the Reactome result is complement and lipoprotein pathways.
  - **Multiple testing:** Apply FDR correction across the 22 CIBERSORT cell types and 11 pathways. Replace the ANOVA-based "linear trend" with a proper trend test (e.g., Jonckheere–Terpstra) or drop the claim.
  - **Numerical check:** Verify that the UC-GENOME p = 0.0025 is genuinely the same in Fig. 4b and Fig. 4c.
  - **Supplement:** Add a baseline clinical characteristics table by BC-GS group for each cohort. Fill in or remove the empty Ethical approval and Consent subsections (public data).

# Review of ANON_187

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **3.4 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **2.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.0/3.5 | Claims: 0.8/2.5 | Biology: 0.8/2.0 | Reproducibility: 0.8/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors build a prognostic signature for glioma from lncRNAs whose expression correlates with necroptosis-related genes. The training data are TCGA LGG+GBM RNA-seq (663 samples) merged with GTEx brain normals. Validation uses CGGA (1018 samples drawn from two sub-cohorts, 693 + 325). The 67 literature-curated necroptosis genes are filtered to 20 by DESeq2 differential expression (tumor vs. GTEx, |log2FC| > 2). lncRNAs correlated with these 20 genes (|r| > 0.5, P < 0.001) are kept, then filtered by univariate Cox (P < 0.001) in each cohort separately, and the two lists are intersected to give 43 lncRNAs. LASSO-Cox (λ1SE) then selects 13 lncRNAs. Patients are split into high- and low-risk groups at an optimal cut-off chosen with survminer. The two groups are then compared on GSEA, immune deconvolution (CIBERSORT and other algorithms), ESTIMATE, cancer-immunity-cycle ssGSEA, TIDE, and pRRophetic-imputed IC50s. Consensus clustering on the 13 lncRNAs gives two clusters, and qRT-PCR on 5 lncRNAs is run in 5 non-tumor and roughly 10–11 glioma specimens. The nomogram's time-dependent AUCs are 0.88/0.92/0.86 in TCGA and 0.77/0.83/0.84 in CGGA at 1/3/5 years. All transcriptomic data are public, but no analysis code is provided.

The study uses large public cohorts and includes an external cohort, which is good practice in principle. However, the main validation claim is undermined by information leakage: the univariate Cox screen was run in CGGA, and only lncRNAs prognostic in both cohorts were kept. The "validation" cohort therefore helped choose the features. Other problems compound this. The tumor-vs-normal differential expression step has a fully confounded batch structure (all tumors from TCGA, all normals from GTEx), and `removeBatchEffect` output is passed to DESeq2. The cut-off is data-optimized. No baseline is reported: there is no comparison with a clinical-only model (IDH, 1p/19q, grade, age) and none with random lncRNA signatures. Several downstream inferences are circular, contradict each other, or rely on tools not validated in glioma. These include clustering on the signature's own lncRNAs and then reporting agreement with the risk score. TIDE-based immunotherapy predictions say low-risk patients respond better, while the clustering section says the high-risk-like Cluster 1 is "more susceptible to immunotherapy". IC50s are imputed from cell lines for drugs that are not standard glioma therapy. Most of these problems can be fixed by computational re-analysis of the existing public data with a properly held-out validation cohort and clinical baselines, plus substantial tempering of the therapeutic claims. No new data generation is needed for that part.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **The 13-NRL signature is externally validated in CGGA: Methodologically Flawed.**  
  Section 2.2 states that univariate Cox regression was "applied … in two cohorts" and that the lncRNAs "screened from the TCGA and CGGA cohorts" were intersected to obtain the 43 candidates. The CGGA survival outcomes were therefore used for feature selection, so separation in CGGA (Figure 2(e), Figure 4(e)) is not an independent test. The TCGA-derived numeric cut-off is also applied directly to CGGA. The CGGA data come from a different platform and pipeline and pool two sub-cohorts (693 + 325), with no stated normalization or batch handling, so the risk-score scales are not obviously comparable. The text reports no hazard ratios, confidence intervals, log-rank P values, or group sizes for Figure 2(d,e).

* **NRLS is an independent prognostic factor with high predictive accuracy: Fragile.**  
  The multivariate Cox results (Figure 4(a,b)) are described only qualitatively. There are no HRs or CIs in the text. The variables listed in Section 2.4 (age, gender, grade, IDH, 1p/19q) do not match those named in Section 3.3 (risk score, grade, age, histology). The nomogram AUCs combine the risk score with strong established covariates, and no model containing only IDH, 1p/19q, grade and age is shown. The incremental value of the signature (ΔC-index, NRI, likelihood-ratio test) is therefore unknown. In a mixed LGG+GBM cohort, a transcriptomic score may largely act as a proxy for IDH status and grade. The subgroup KM curves in Figure 3 partly address this but report no effect sizes. The "optimal" survminer cut-off (maximally selected rank statistic) inflates the training-cohort separation.

* **The signature captures necroptosis biology and defines an immunosuppressive, immunotherapy-resistant high-risk phenotype: Overstated.**  
  The "necroptosis" label rests on Pearson |r| > 0.5 with 20 genes that were themselves chosen for large tumor-vs-normal fold changes. Many of the 67 curated genes are general inflammatory or immune mediators, so the correlated lncRNAs may simply track immune/stromal content or grade. Higher immune and stromal scores in the high-risk group (Figure 5(g–i)) are what one expects from enrichment of GBM/IDH-wildtype tumors, and none of the immune analyses adjust for grade or IDH. No comparison with random lncRNA sets of the same size is given. TIDE was developed and calibrated in melanoma and NSCLC ICB cohorts and has not been validated in glioma. The claim that "the low-risk group is more susceptible to immunotherapy" (Section 3.6) is directly contradicted by Section 3.8, which says Cluster 1 (higher risk score, worse survival) "was more susceptible to immunotherapy". There are also technical errors. "r² = -0.41" is impossible as written (r² cannot be negative). Section 2.6 says "7 algorithms" but lists six. The positive correlation reported between M2 macrophages and CD8+ T cells needs scrutiny before it is interpreted.

* **NRLS can guide chemotherapy selection: Overstated.**  
  The IC50s are imputed with pRRophetic ridge models trained on GDSC cell lines, not measured in patients. The six agents shown (A-443654, gefitinib, temsirolimus, trametinib, bortezomib, pazopanib) are not standard glioma chemotherapy, and temozolomide is absent. The paper does not say how these six were chosen from the GDSC panel, and no multiple-testing correction is described. The Discussion lists five drugs and drops pazopanib. These results cannot support the abstract's statement that NRLS "could be used as a guide for chemotherapeutic treatment".

* **Consensus clusters agree with the risk score and qRT-PCR validates the signature: Methodologically Flawed (clustering) / Fragile (qRT-PCR).**  
  The clusters were derived from the same 13 lncRNAs that define the risk score, so agreement between them (Figure 8(d), Fig S5) and visual separation in PCA/t-SNE of the same features are expected by construction. They are not independent support. The qRT-PCR cohort is very small, and its composition is internally inconsistent: "three WHO grade 2, three WHO grade 2, and four GBM" adds up to 10 tumors, while Figure 9 says 11. No statistical test is described. Differential expression between tumor and epilepsy-surgery cortex does not validate prognostic performance. SNAI3-AS1 and LINC00641 are reported as downregulated with malignancy, which conflicts with Section 3.2's statement that all 13 lncRNAs were "with poor prognosis".

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Remove validation-cohort leakage from feature selection
* **WHY:** Running the univariate Cox screen in CGGA and intersecting it with TCGA uses validation outcomes to choose features, which inflates apparent external performance.
* **WHAT:** Restrict all feature selection (correlation filter, univariate Cox, LASSO, cut-off choice) to TCGA. Then score CGGA once with frozen coefficients.
* **HOW:** Re-run Section 2.2–2.3 using TCGA only, with LASSO inside nested cross-validation. Apply the frozen model to CGGA after within-cohort standardization of each lncRNA (z-scores on matched units such as log2 TPM/FPKM), and handle the 693 and 325 sub-cohorts separately or with explicit batch correction. Report HRs with 95% CIs, Harrell's C with CIs, and group sizes for both cohorts. Use the median or a pre-specified training quantile as the cut-off, or analyze the risk score as a continuous variable.

#### 2. Fix the tumor-vs-normal differential expression design
* **WHY:** Tumor status is perfectly confounded with data source (TCGA vs. GTEx). `removeBatchEffect` cannot separate batch from biology in that design, and its continuous output violates DESeq2's raw-count assumption.
* **WHAT:** Use a harmonized resource or a design that does not confound batch with condition.
* **HOW:** Use uniformly reprocessed TCGA/GTEx counts (for example from a single recompute pipeline) and pass raw counts to DESeq2 without `removeBatchEffect`. Alternatively, skip the DE filter and start from all 67 necroptosis genes. Report how the 20-gene set and the final 13 lncRNAs change under each choice.

#### 3. Add clinical and random-signature baselines, and adjust immune analyses for grade/IDH
* **WHY:** Without baselines, neither the prognostic gain nor the "necroptosis" specificity can be distinguished from established markers or generic glioma expression structure.
* **WHAT:** Show incremental value over clinical covariates, compare against null signatures, and stratify the immune analyses.
* **HOW:** (i) Fit Cox models with clinical covariates only and with clinical covariates plus risk score, and report the likelihood-ratio test, ΔC-index, and time-dependent AUC differences with bootstrap CIs in CGGA. (ii) Generate 1,000 random 13-lncRNA signatures through the same LASSO pipeline and report where the NRLS C-index falls in that distribution. (iii) Repeat the ESTIMATE, CIBERSORT, checkpoint and TIDE comparisons within IDH-mutant and IDH-wildtype strata, or with partial correlations adjusted for grade and IDH.

#### 4. Align therapeutic and immunotherapy claims with the evidence
* **WHY:** TIDE and pRRophetic outputs are indirect, unvalidated predictions in glioma, and the two immunotherapy conclusions contradict each other.
* **WHAT:** Reframe these sections as exploratory hypothesis generation and resolve the contradiction between the cluster and risk-group conclusions.
* **HOW:** Delete "NRLS could be used as a guide for chemotherapeutic treatment" from the Abstract and "Cluster 1 was more susceptible to immunotherapy" from Section 3.8, or reconcile the latter explicitly with Section 3.6. Report results for all GDSC drugs screened with FDR correction, and include temozolomide. If possible, test the signature in a public glioma ICB-treated cohort with response or survival data rather than relying on TIDE alone. Acknowledge that the cluster–risk agreement is circular by construction. The limitation that results are "derived entirely from public databases" also conflicts with the qRT-PCR data and should be revised.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** Numerical and definitional errors reduce confidence in the analysis.
* **WHAT & HOW:**
  * Introduction: lncRNAs are transcripts *longer than* 200 nucleotides, not "up to 200". "Isocratic dehydrogenase" should be "isocitrate dehydrogenase".
  * Section 2.2: the identical count of 14,086 lncRNAs for TCGA and CGGA needs explanation given the platform differences. Give post-filter sample sizes and event counts for each cohort.
  * Section 2.6: "7 algorithms" lists six. Correct "ESTIMATES" / "EstestimateScore".
  * Section 3.4: "adjusted P value > 0.01" should presumably read "< 0.01". GSEA should use the full ranked gene list, not only DEGs pre-filtered at |log2FC| ≥ 2 (Section 2.5).
  * Section 3.5: replace "r² = 0.59 / 0.60 / -0.41" with Spearman ρ and P values. Correct "neglective" to "negatively".
  * Section 3.6: the text cites Figures 6(b) and 6(c) for three checkpoints, while the caption assigns them to (b–d). Correct "IL6-JAK-TAT3" to IL6-JAK-STAT3.
  * Section 2.9 and Figure 9: fix "three WHO grade 2, three WHO grade 2" and the tumor count (10 vs. 11), and state the statistical test used. Correct "FAM18A-AS1" to FAM181A-AS1 in the Figure 9 caption.
  * Figure 3: "Old (age ≥45) in TCGA" for panel (h) should read CGGA, and "1p9ql" should be "1p/19q".
  * Equation (1): the summation index and upper limit are both n. Define the number of lncRNAs (k = 13) and the expression units used for x.
  * References: reference 43 is cited both for LOXL1-AS1 in glioma and for necroptosis suppressing CD4+/CD8+ T cells, so check for a miscitation. Remove the stray "(p1)"/"(p2)" markers and the broken sentence ending "lncRNA." before "NEAT1".
  * Discussion: the statement that "all the patients in Cluster 2 were in the low-risk group" needs a contingency table.
  * Code: deposit the full analysis scripts with package versions. The acknowledgments say the code was adapted from shared sources, but none is released.

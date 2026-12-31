# Review of ANON_98

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.8 / 10.0** (Strong / Sound) | **Scientific Core Score:** **6.0 / 8.0**  
* **Score Breakdown:** Rigor: 2.7/3.5 | Claims: 1.7/2.5 | Biology: 1.6/2.0 | Reproducibility: 1.8/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks why differential expression (DE) methods for single-cell RNA-seq give different results. The authors benchmark 14 methods: 7 cell-level tests run through Seurat `FindMarkers`, 6 pseudobulk tests built on edgeR, DESeq2 and limma, and one linear mixed model. The benchmark uses 18 "ground-truth" datasets from four publications, each pairing single-cell and bulk RNA-seq of the same purified cell populations under the same perturbations. Agreement is measured with the area under the concordance curve (AUCC, k = 500), transcriptome-wide signed rank correlation, GO-term AUCC (k = 100) and, for one study, proteomics. Pseudobulk methods take the top six AUCC positions. Cell-level methods favour highly expressed genes. The authors support this with ERCC spike-ins and with the mean expression quantile of top-ranked genes across a 46-dataset compendium. Removing aggregation or shuffling replicate labels into "pseudo-replicates" brings the bias back and lowers performance. The authors explain this as underestimated between-replicate variance: in the poly-I:C dataset, 98.2% of genes show lower variance after shuffling. Splatter simulations, random splits of control samples in 14 datasets, and a spatial transcriptomics dataset all show cell-level methods calling hundreds to thousands of DE genes when no condition effect exists. A new snRNA-seq dataset of the lumbar spinal cord after spinal cord injury (19,237 nuclei) is followed by an RNAscope screen. It validates 5 of 6 genes found only by edgeR-LRT and 3 of 13 found only by the Wilcoxon test. Raw data are in GEO, the 18 benchmark datasets are on Zenodo, and an R package plus analysis code are provided.

The main conclusion is well supported by several independent lines of evidence: ignoring replicate structure makes cell-level tests anti-conservative. Its practical message is sound, and the empirical benchmark is a real improvement over simulation-only comparisons. The weaknesses are in how the evidence is framed and quantified, not in its direction:
- **Circular benchmark.** The bulk "ground truth" is computed with the same six edgeR/DESeq2/limma engines that make up the pseudobulk arm, which may inflate pseudobulk concordance.
- **Uncorrected pairwise tests.** The pairwise ΔAUCC t-tests in Fig. 1d have no multiplicity correction and treat 18 datasets from four studies as independent.
- **No power analysis.** The "abolished" false discoveries under pseudobulk are never set against power when a real condition effect exists.
- **Thin in vivo screen.** It is small and limited by probe availability, yet it carries strong Discussion claims ("most DE genes identified by the most commonly used statistical method are false discoveries").
- **Overstated Discussion.** Words such as "definitive", "universal phenomenon" and "many published findings may be false" go beyond what was tested.

All of these can be fixed with computational re-analysis of existing data and changes to the text. No new experiments are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Pseudobulk methods agree better with matched bulk RNA-seq than cell-level methods: Moderately Supported.**  
  The ranking holds across AUCC, rank correlation, GO-term AUCC and proteomics (Fig. 1c–e, Supplementary Fig. 1). The following caveats remain:
  - **Shared engines.** Bulk DE was computed with exactly the six pseudobulk engines and then averaged (Methods, "Differential expression analysis methods"). Pseudobulk and bulk results therefore share normalization, dispersion shrinkage and mean–variance modelling, and that alone may raise their concordance. The two pulmonary fibrosis datasets, which use author-supplied bulk DE, are a natural partial control, but they are not analysed separately.
  - **Clustered datasets.** The 18 datasets are not independent: 8 come from one multi-species study, and 4 T-cell and 4 lung datasets come from single studies.
  - **Uncorrected tests.** The Fig. 1d asterisks come from unadjusted two-tailed t-tests across 91 method pairs.
  - **Different estimands.** Bulk replicate-level DE answers a population-level question. Cell-level tests answer a different one, so part of the gap reflects estimand mismatch rather than error alone. The authors take this position implicitly but should say it explicitly.

* **Cell-level methods are biased toward highly expressed genes because they underestimate between-replicate variance: Moderately Supported.**  
  The aggregation-removal and pseudo-replicate experiments (Fig. 3a–d) are clean ablations. Two qualifications apply:
  - **Expected by construction.** The variance drop after shuffling (Fig. 3e–f, 46/46 datasets) follows from the design: random reassignment of cells removes the between-replicate component. It confirms the mechanism rather than discovering it.
  - **Scale-dependent Δ-variance.** Δ-variance is measured on the count scale, where highly expressed genes have larger absolute variance regardless of replicate structure. The partial correlation analysis (Methods, "Dissecting pseudobulk DE methods") points to variance rather than mean as the driver, but a scale-free quantity would separate the two more cleanly. Examples are an intraclass correlation or the between-replicate share of overdispersion.
  - **Spike-in normalization confound.** The ERCC result (Fig. 2d–e) could partly reflect library-size normalization. If total endogenous mRNA changes between the 2 h and 6 h stimulations, spike-ins will look DE in a way that tracks their abundance. TMM-style pseudobulk normalization would handle this differently. This alternative is not addressed.
  - **Top-200 metric needs care.** The finding that top-ranked genes are more highly expressed (Fig. 2f) has no ground truth, so it cannot by itself separate bias from the higher true power for abundant genes.

* **Cell-level methods produce hundreds of false discoveries when no condition effect exists: Well Supported for cell-level methods; Fragile for the claim that pseudobulk "abolishes" them.**  
  The simulations (Fig. 4a–c), random control splits in 14 datasets (Fig. 4e) and spatial data (Fig. 4f) agree, and the dependence on replicate number and cell number (Supplementary text) fits the proposed mechanism. However:
  - **No power simulation.** The default simulation is 3 vs 3 replicates. Zero DE genes from pseudobulk is the expected result for a calibrated test, but it says nothing about power. No simulation adds a true condition effect on top of replicate heterogeneity to give FDR/TPR or ROC curves for both arms.
  - **Calibration not reported.** For the real control splits, the number of random splits per dataset and the null p-value distributions are not reported. A uniform p-value histogram under pseudobulk would show calibration directly.
  - **Covariate imbalance.** Random splits of human donors can unbalance sex or batch and produce real, non-spurious differences.

* **Human datasets show more between-replicate variability than mouse datasets: Fragile.**  
  The comparison (Fig. 4g) does not name its statistical test. The dataset count differs between Results ("41 human and mouse scRNA-seq datasets") and Methods ("38 … n = 18 human datasets and 20 mouse datasets"). Mean Δ-variance depends on cells per replicate, sequencing depth, platform and tissue, all of which may differ systematically between human and mouse studies. None is adjusted for.

* **In the injured spinal cord, most Wilcoxon-specific DE genes are false and pseudobulk-specific genes validate: Fragile / Overstated.**  
  - **Marginal test.** The 5/6 vs 3/13 contrast was tested with χ², which is not appropriate with expected cell counts this small. Fisher's exact test on the same 2 × 2 table gives about p = 0.041 two-sided and about p = 0.024 one-sided: significant, but marginal.
  - **Weak validation criterion.** Each gene was "validated" with a one-tailed t-test on n = 4 mice per condition (10 Pecam1⁺ cells each), with no correction across 19 genes. Failing this test does not show a gene is a false positive.
  - **Selected sample.** Probes were limited to those in the vendor catalogue, and the 4 shared genes were not tested. The Discussion's claim that "most DE genes identified by the most commonly used statistical method are false discoveries" therefore rests on 13 of 48 Wilcoxon genes chosen by probe availability.
  - **Hypoxia not measured.** The chronic-hypoxia interpretation (Slc7a11, Igfbp6, atrophic vessels in n = 3 mice, Fig. 5i) is plausible but untested.

* **Mixed models give no advantage over pseudobulk and are too costly: Moderately Supported.**  
  The GLMMs were tested only on downsampled data (25–1,000 cells). "Very specific parameter combinations" is not defined. The single linear mixed model in the main benchmark was fit through a Seurat wrapper, which may not reflect best-practice count-based mixed models. The runtime argument (13.5 h vs minutes) is reasonable.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Break the shared-engine circularity in the ground-truth benchmark
* **WHY:** Bulk DE uses the same six edgeR/DESeq2/limma engines as the pseudobulk arm. Shared modelling choices can raise pseudobulk concordance whether or not it is more accurate.
* **WHAT:** Show that the ranking holds when the bulk reference is built with methods outside the pseudobulk family.
* **HOW:**
  - Recompute bulk DE with engines that share no machinery with the pseudobulk arm, for example a nonparametric bulk test such as a permutation-based Wilcoxon on replicate-level CPM or SAMseq, or a Bayesian count model.
  - Report AUCC for each bulk method rather than averaged across methods.
  - Show the two pulmonary fibrosis datasets (author-supplied bulk DE) as a separate stratum in Fig. 1c.

#### 2. Calibrate error rates and report power alongside false discoveries
* **WHY:** Showing that pseudobulk gives zero false positives at 3 vs 3 replicates does not show it is preferable without matching power estimates. The Fig. 1d comparisons are also unadjusted and treat clustered datasets as independent.
* **WHAT:** Add simulations with true condition effects, null p-value calibration, and a hierarchical test of method differences.
* **HOW:**
  - Extend the Splatter design with a condition-level DE factor added to replicate-level heterogeneity, across 3–10 replicates per arm and 100–2,000 cells.
  - Report empirical FDR, TPR and ROC/PR curves for each method.
  - For the real control splits, run at least 50 random splits per dataset and show p-value histograms and type I error rate at α = 0.05.
  - Replace the per-pair t-tests in Fig. 1d with a mixed model of AUCC (method as fixed effect; dataset nested in source study as random effects) and adjust pairwise contrasts for multiplicity.

#### 3. Address confounders in the mechanism and human–mouse analyses
* **WHY:** Count-scale Δ-variance depends on expression level. Spike-in DE may reflect normalization. The human–mouse comparison is confounded by study design.
* **WHAT:** Use scale-free measures of replicate heterogeneity, check normalization effects on spike-ins, and adjust Fig. 4g for covariates.
* **HOW:**
  - Estimate each gene's between-replicate variance fraction, for example as the ICC from a negative binomial GLMM on a subsample or with method-of-moments estimators, and repeat the partial correlations.
  - Repeat the ERCC analysis with spike-in-specific size factors and with TMM normalization for the cell-level tests.
  - For Fig. 4g, regress mean Δ-variance on species plus log cells per replicate, number of replicates, median UMIs per cell and platform, report the test used, and settle the 38 vs 41 dataset count.

#### 4. Align the Discussion and spinal cord claims with the evidence
* **WHY:** "Definitive comparison", "universal phenomenon", "many published findings may be false" and "most DE genes identified by the most commonly used statistical method are false discoveries" go beyond 18 datasets from four studies and a 19-probe screen with a marginal test.
* **WHAT:** Narrow the wording of these claims and report the screen with appropriate statistics.
* **HOW:**
  - Replace χ² with Fisher's exact test (about p = 0.04 two-sided).
  - Describe the screen as 13 of 48 Wilcoxon genes, selected by probe availability.
  - State that RNAscope non-validation at n = 4 per arm is evidence of non-replication, not proof of a false positive.
  - Report effect sizes and multiplicity-adjusted p-values for all 19 genes.
  - Present the hypoxia interpretation as a hypothesis.
  - Change "definitive" to "systematic" and "universal" to "consistent across the datasets examined".
  - State explicitly that cell-level and replicate-level tests target different estimands.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Inconsistencies between text, Methods and figure legends weaken confidence in the details.
* **WHAT & HOW:**
  - **Fig. 3g legend:** "expression of the gene c" should name the gene (Txnrd3).
  - **RNAscope Methods:** "7 genes identified by edgeR-LRT" lists only six genes (Slc7a11, Gjb2, Pi16, Rbp4, Col1a1, Igfbp6). This should match the main-text count of six.
  - **Supplementary cross-references:** The false-discovery Results cite "Supplementary Fig. 4a–d" for the simulations, but Supplementary Fig. 4 is already the pseudobulk-dissection figure. These should presumably point to Supplementary Fig. 5.
  - **Dataset counts:** Settle "41" (Results) vs "38" (Methods) human/mouse datasets.
  - **Literature review:** The inclusion criteria are numbered "(i) … and (i)". The second should be "(ii)".
  - **Nuclei isolation:** "filtered through a µm cell strainer" is missing the pore size.
  - **snRNA-seq design:** State the number of mice per condition, the sex balance, and whether the Vglut2:Cre mixed-background or C57BL/6 animals were used, since sex and background are possible confounders in the injured vs uninjured DE.
  - **Discussion:** "an additional 46 single-cell RNA-seq studies" overlaps the ground-truth sources (the Angelidis, Cano-Gamez, Hagai and Reyfman datasets), so "additional" should be removed.
  - **Fig. 1f legend:** Say whether "four h" refers to the poly-I:C phagocyte dataset as in the main text, and spell out units consistently ("4 h").
  - **AUCC parameter k:** Show the claimed insensitivity to k with a supplementary panel covering a range of values, for example k = 100–2,000.

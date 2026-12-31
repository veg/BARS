# Review of SP_ANON_090

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.8 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **5.4 / 8.0**  
* **Score Breakdown:** Rigor: 2.1/3.5 | Claims: 1.8/2.5 | Biology: 1.5/2.0 | Reproducibility: 1.4/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This short methodological study proves that discretizing any non-negative continuous rate distribution into K equiprobable categories imposes an analytical upper bound on the variance—(K - 1)μ²—and therefore caps the coefficient of variation (CV) of the discretized distribution at √(K - 1), with analogous bounds on higher moments. To assess practical relevance, the authors estimate synonymous (dS) and nonsynonymous (dN) rate CVs across 721 metazoan mitochondrial gene alignments (13 genes spanning 56 orders, subsampled to 5–25 taxa) and 1,000 nuclear gene alignments from Selectome using K = 3, 4, 5, 7, and 10 rate categories under both an independent bivariate discrete gamma model and a general discrete distribution (GDD) implemented via the `dNdSRateAnalysis` batch file in [SOFTWARE]. They show that discrete gamma CV estimates frequently hit the upper bound at K = 3—13.7% of mtDNA alignments and 4.1% of nuclear alignments, predominantly for dN—falling to 1 mtDNA and 0 nuclear alignments at K = 10, while GDD estimates avoid the ceiling and span a much broader range at ~25% extra runtime for a 4 × 4 model (compared with an 8- to 10-fold runtime increase when moving from 3 × 3 to 10 × 10 discrete gamma). Sequence alignments, phylogenetic trees, and the analysis batch file are archived in public repositories.

The mathematical observation is exact, concise, and useful for practitioners who extract moments directly from discretized rate classes. However, the empirical and statistical argument that discrete gamma estimates are broadly compressed across the range and that GDD (with K = 4 or 5) provides more accurate CV estimates is not established by the analyses presented. Without ground-truth simulations, model-selection metrics (AIC/BIC/LRT), or confidence intervals, real-data scatterplots cannot distinguish negative bias in discrete gamma from positive bias or severe variance inflation in GDD caused by poorly identified low-weight, high-rate boundary classes. In addition, the study omits direct comparisons against standard low-parameter remedies that already lift the equiprobable bound—specifically plug-in estimation from the gamma shape parameter (CV = 1/√α̂), discrete gamma plus an invariable-sites class (Γ + I), and non-equiprobable Gaussian quadrature. All of these gaps can be resolved through targeted computational re-analysis, simulation benchmarking, and tighter framing using the existing data and codebase.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Equiprobable discretization imposes a strict mathematical upper bound on the variance, higher moments, and CV of the discretized rate distribution: Well Supported.**  
  For any non-negative discrete random variable with mean μ and K equiprobable states 0 ≤ X₁ ≤ … ≤ X_K, ∑ X_i² ≤ (∑ X_i)² = K²μ² immediately yields Var(X) ≤ (K - 1)μ² and CV(X) ≤ √(K - 1), attained when K - 1 categories collapse to zero and one category carries rate Kμ. The bound is exact, model-free across equiprobable discretizations, and properly extended to higher moments.

* **Empirical alignments frequently reach or closely approach the discrete gamma CV ceiling at small K, particularly for nonsynonymous rates: Well Supported.**  
  Across 721 mtDNA and 1,000 nuclear gene alignments, hitting the K = 3 ceiling occurs in 13.7% and 4.1% of datasets, respectively, and almost vanishes by K = 10 (1 mtDNA and 0 nuclear alignments). The predominance of boundary hits in dN rather than dS is biologically plausible given strong purifying selection and zero-inflation of nonsynonymous rates. Support would be stronger if the authors reported hit percentages for the community-standard K = 4 and K = 5 settings and defined the numerical tolerance used to classify an estimate as "reaching" the bound.

* **Discrete gamma visibly compresses and negatively biases CV estimates even when the ceiling is not reached, making K = 4–5 GDD more accurate for parameter estimation: Fragile / Overstated.**  
  On real alignments with unknown true rate distributions, observing a wider spread of CV estimates under GDD than under discrete gamma (even at K = 10) does not prove negative bias in discrete gamma. In a GDD with free weights p_i and rates r_i (normalized to ∑ p_i r_i = 1), an unconstrained maximum likelihood fit can assign a tiny weight p_K → 0 to a large rate r_K (e.g., driven by a few hypervariable sites or alignment artifacts), causing CV to scale like 1/√p_K and blow up with high estimation variance. Because no simulations with known ground truth, no AIC/BIC/LRT model comparisons, and no confidence intervals are presented, the authors cannot separate genuine recovery of high rate heterogeneity from GDD overfitting across the 4K - 4 free distribution parameters of a K × K bivariate codon model.

* **Increasing K or adopting K = 4–5 GDD is the preferred practical remedy when rate-distribution parameters are of interest, whereas K = 4–5 discrete gamma suffices for nuisance-parameter applications: Moderately Supported.**  
  The distinction between nuisance-parameter fit and explicit parameter estimation is sound, and the empirical runtime scaling (~25% overhead for 4 × 4 GDD vs. 4 × 4 discrete gamma; 8- to 10-fold increase from 3 × 3 to 10 × 10) provides helpful practical context. However, the paper asserts without citation or verification that computing CV directly from the discretized X_i is "the more common approach" for discrete gamma, dismisses plug-in estimation (1/√α̂) without benchmarking its bias or RMSE on the same data, and omits two standard low-parameter alternatives that break equiprobability without adding 2K - 2 parameters per rate: discrete gamma with an invariable-sites class (Γ + I, which removes the variance ceiling as p_inv approaches 1) and non-equiprobable Gauss-Laguerre quadrature.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Add a Ground-Truth Simulation Study to Measure Bias, Variance, and RMSE
* **WHY:** Comparing discrete gamma and GDD solely on empirical alignments with unknown true CVs confounds negative bias in discrete gamma with positive bias and high variance in overparameterized GDD models.
* **WHAT:** Perform a controlled simulation benchmark across regimes where the true CV is below, near, and well above √(K - 1) (e.g., true CV = 0.5, 1.5, 2.5, 4.0) under continuous gamma, gamma + invariable sites, lognormal, and bimodal rate distributions.
* **HOW:** Simulate codon alignments matching representative alignment lengths and tree lengths from the mtDNA and Selectome datasets, fit discrete gamma (recording both discretized-moment CV and plug-in 1/√α̂), Γ + I, and GDD for K = 3, 4, 5, 7, 10, and report bias, standard error, RMSE, and 95% CI coverage for each estimator.

#### 2. Audit GDD Overfitting with Information Criteria and Uncertainty Intervals on the Empirical Datasets
* **WHY:** Visual inspection of wider GDD scatterplots in Fig 1 cannot distinguish statistically supported high-CV estimates from finite-sample boundary artifacts where a single rate class carries vanishing weight (p_k → 0) and extreme rate.
* **WHAT:** Quantify statistical support for GDD over discrete gamma and characterize the sampling uncertainty and boundary behavior of extreme GDD CV estimates across the 1,721 empirical alignments.
* **HOW:** Using the existing log-likelihoods and parameter counts from the completed fits, compute ΔAICc and ΔBIC (and LRT p-values where nested or parametric bootstrap where non-nested) comparing discrete gamma and GDD at each K. Inspect the minimum category weight min(p_i) for alignments with large GDD CVs, and compute profile-likelihood or bootstrap confidence intervals for a stratified subset of alignments where discrete gamma and GDD diverge sharply.

#### 3. Benchmark Low-Parameter Alternatives (Plug-in 1/√α̂ and Γ + I) and Analyze Biological Covariates
* **WHY:** Most phylogenetic pipelines summarize gamma rate variation via α̂ or incorporate an invariant-sites parameter (+I), which directly accommodates purifying selection (dN = 0) and eliminates the equiprobable √(K - 1) ceiling with only one additional parameter. Moreover, the >3-fold gap in bound-hitting frequency between mtDNA (13.7%) and nuclear genes (4.1%) is currently unexplained.
* **WHAT:** Compare discretized-moment discrete gamma against plug-in 1/√α̂ and Γ + I on the existing empirical datasets, and evaluate what alignment/evolutionary features predict hitting the bound.
* **HOW:** Extract α̂ from the existing discrete gamma fits to compute plug-in 1/√α̂, and fit Γ + I (and, if available, Gauss-Laguerre quadrature) on the same alignments. Regress bound-hitting status and GDD-minus-gamma CV differences against proportion of invariant amino acid sites, total tree length, alignment length, and taxon count to distinguish biological zero-inflation from finite-sample effects.

#### 4. Report Complete Quantitative Summaries Across K and Align Claims with Evidence
* **WHY:** Reporting exact bound-hitting frequencies only for K = 3 and K = 10 omits the actual community defaults (K = 4 and K = 5) emphasized in the Introduction, and describing discrete gamma estimates as "visibly compressed" relative to GDD implies verified bias rather than uncalibrated dispersion differences.
* **WHAT:** Provide a quantitative summary table across all K = 3, 4, 5, 7, 10 and temper claims that rely on treating GDD as an unbiased reference.
* **HOW:** Add a table reporting, for each K and genome type (mtDNA, nuclear) and rate type (dS, dN): (a) the exact tolerance defining a boundary hit and the percentage of alignments hitting or within 1% of √(K - 1), (b) median and interquartile range of CV under discrete gamma and GDD, and (c) Spearman rank correlation between methods. Revise the Discussion to qualify the assertion that discretized-moment estimation is the standard gamma estimator and frame the empirical GDD comparison as illustrating potential compression pending simulation and AICc/BIC validation.

#### 5. Technical, Methodological, and Editorial Cleanup
* **WHY:** Incomplete methodological descriptions, unstated model and figure specifications, and an unexplained scaling discrepancy reduce reproducibility and clarity.
* **WHAT & HOW:** Address each of the following items in Methods, Results, and Fig 1:
  * **Dataset provenance and completeness:** Explain why 7 alignments are missing from the 13 × 56 = 728 mtDNA gene-by-order matrix (721 analyzed), specify the exact algorithm used to select the "phylogenetically representative" 25-taxon mtDNA subsets, and state how the 1,000 Selectome nuclear alignments were sampled (random draw or filtered by size/clade).
  * **Alignment and codon model specification:** Clarify whether MUSCLE alignments of mtDNA genes were performed on translated amino acid sequences and back-translated to preserve reading frames before codon modeling. Specify the exact codon substitution model used in `dNdSRateAnalysis` (e.g., nucleotide bias structure and equilibrium frequencies), whether discrete gamma categories use bin means or bin medians, and software version numbers for [SOFTWARE], MUSCLE, and FASconCAT.
  * **Runtime scaling clarity:** In Methods and Results, state explicitly that the empirical analysis uses a K × K independent bivariate rate grid for dS and dN; this reconciles the linear scaling with K noted in the Introduction (univariate nucleotide models) with the 8- to 10-fold compute increase observed between 3 × 3 and 10 × 10 (quadratic K² scaling).
  * **Figure 1 and mathematical typesetting:** State the exact nonlinear axis transformation used in Fig 1 (e.g., log₁₀ or square-root scale) and provide numeric tick labels so readers can judge the magnitude of GDD CVs. Verify in final typesetting that the two multi-line display derivations in Results and the radical signs in CV(X) = √Var(X) / E(X) and √(K - 1) render completely (they appear omitted in the review text).

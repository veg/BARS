# Review of SP_ANON_043

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.1 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **4.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.9/3.5 | Claims: 1.3/2.5 | Biology: 1.4/2.0 | Reproducibility: 1.5/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This software note introduces LEISR, a maximum-likelihood (ML) relative site-rate estimator modeled on Rate4Site and implemented in the host platform `[SOFTWARE]` (version ≥ 2.3.8, `LEISR.bf`). The method estimates alignment-wide branch lengths on a fixed input topology, then infers a site-specific uniform tree-scaling parameter (`r_s`) with approximate 95% profile-likelihood confidence intervals and JSON output (`.leisr.json`). To validate parity with Rate4Site, the authors compare normalized site rates between LEISR and Rate4Site ML (with and without four-category discrete gamma rate variation during branch-length optimization) across 10 simulated 100-site WAG alignments on three random trees (25, 50, and 100 taxa; 20-category gamma rate heterogeneity with shape 0.4 via `pyvolve`) and one empirical mammalian HRH1 alignment (23 sequences, 478 ungapped sites, tree length 3.30, WAG without rate variation, yielding Pearson `R² = 0.93`). The tool is openly integrated into a versioned platform, and simulation and figure-reproduction scripts are provided in an external code repository.

Re-implementing Rate4Site ML in a modern, actively maintained platform with broader substitution models, JSON output, and profile-likelihood intervals is a practical contribution for phylogenetic workflows where Rate4Site fails to converge or underflows. However, the validation falls short of supporting most of the manuscript's headline extensions and contains three methodological weaknesses: (1) site-rate estimates are never evaluated against the known true simulated rates or Rate4Site's widely used Empirical Bayes mode, leaving both point-estimate accuracy and 95% confidence interval coverage unverified; (2) the authors recommend disabling rate variation during branch-length estimation without testing that advice against ground truth, even though homogeneous branch-length estimation under strong rate heterogeneity is theoretically biased; and (3) four of the five core extensions advertised in the Abstract and Introduction (10,000-sequence scalability, MPI throughput, recombination-partitioned inference, and all-site/gapped-site estimation, alongside non-JC69 nucleotide models) are not benchmarked anywhere in the Results. All of these gaps can be resolved through targeted computational benchmarks, ground-truth accuracy analyses on the existing simulation framework, and tighter text revisions.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **LEISR reproduces Rate4Site ML site-rate estimates on small-to-moderate protein alignments (23–100 taxa): Moderately Supported.**  
  Pearson correlations between LEISR and Rate4Site under matched WAG settings are high in simulations (Fig. 1, y-axis starting at `R² = 0.85`; Fig. 2 for one 100-taxon replicate) and on the 23-sequence HRH1 alignment (Fig. 3, `R² = 0.93`). However, reporting only Pearson `R²` obscures systematic scaling, intercept shifts, and sensitivity to high-rate outliers, and the manuscript omits exact numerical `R²` values across simulation regimes. More fundamentally, two deterministic ML solvers maximizing the same likelihood on identical data should agree to numerical tolerance (`R² ≈ 1.000`) regardless of taxon count; explaining lower agreement at 25 taxa by citing increased statistical precision at larger sample sizes (Scheffler, Murrell & `[AUTHOR]`) conflates estimation variance against truth with divergence between two implementations (which instead points to unexamined differences in equilibrium frequency treatment, optimization bounds on saturated sites, or convergence).

* **Users should disable rate variation during Step-1 branch-length optimization to avoid "conflating" branch lengths and site rates: Methodologically Flawed / Unsupported.**  
  The Approach advises opting for no rate variation during branch-length optimization, arguing that layering parametric gamma/GDD with non-parametric site-rate scaling is redundant. In phylogenetics, estimating branch lengths under a homogeneous model when true site rates vary strongly (such as the simulated gamma shape `0.4`) systematically compresses long branches relative to short branches due to unaccounted multiple substitutions. Because Step 2 scales the fixed tree uniformly by `r_s` without per-site gamma averaging, Step-1 gamma modeling reduces branch-length distortion rather than conflating site rates. Because the authors never compare `LEISR` versus `LEISR+G` against true simulated rates, this recommendation lacks empirical support.

* **LEISR scales to datasets of arbitrary size (up to 10,000 sequences) and provides rapid, high-throughput MPI analysis: Overstated / Unsupported.**  
  The Abstract and Introduction emphasize testing up to 10,000 sequences and MPI-enabled high-throughput speed, yet the Results present zero runtime measurements, memory footprints, MPI scaling curves, or convergence checks, and test no alignment larger than 100 taxa and 100 sites. A single qualitative sentence states that run times were "comparable" to Rate4Site on completed runs, without reporting hardware, core counts, or wall-clock times.

* **LEISR provides validated nucleotide support, recombination-aware partitioned analysis, and reliable all-site (including gapped-site) inference: Fragile / Unsupported.**  
  Table 1 lists three nucleotide models (GTR, HKY85, JC69) and eight protein models, but nucleotide validation is reduced to one unquantified sentence mentioning JC69. Recombination partitioning (e.g., via GARD) is highlighted in the Abstract, Introduction, and closing conclusion without any simulated or empirical test. Similarly, although all-site inference without reference-sequence gap dropping is framed as a primary advantage over Rate4Site, the 29 gapped sites in HRH1 were deleted prior to analysis (507 to 478 sites), leaving LEISR's behavior on sparsely populated gapped columns and invariant/saturated boundary sites unexamined.

* **LEISR's approximate 95% profile-likelihood confidence intervals and raw/normalized rate scales are reliable for downstream use: Fragile.**  
  No equations define the likelihood, parameter bounds, or profile-likelihood interval construction, and the empirical coverage of the 95% CIs is never tested in simulation. Treating Step-1 branch lengths and topology as fixed ignores first-stage estimation error, and boundary behavior at invariant sites (`r_s = 0`) or saturated sites (hitting an unspecified upper cap) can distort both profile-likelihood intervals and the mean-rate normalization used throughout the Results.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Evaluate Estimation Accuracy Against True Simulated Rates and Reassess the No-Gamma Recommendation
* **WHY:** Comparing LEISR only against Rate4Site cannot determine whether disabling rate variation during branch-length optimization (`LEISR` vs. `LEISR+G`) improves or degrades accuracy, nor how fixed-effects ML performs relative to Rate4Site's default Empirical Bayes (EB) mode on smaller trees.
* **WHAT:** Quantify recovery of the known `pyvolve` ground-truth site rates (`r_true`) across `LEISR`, `LEISR+G`, `R4S`, `R4S+G`, and Rate4Site EB, and revise the Approach guidance to match the empirical findings.
* **HOW:** Using the existing 25-, 50-, and 100-taxon simulated alignments (plus an additional regime with more heterogeneous branch lengths or higher divergence where branch-length compression is pronounced), report Pearson `r`, Spearman `ρ`, slope/intercept, and RMSE/MAE against `r_true` under both mean and median normalization. Include a summary table of exact values alongside Fig. 1.

#### 2. Diagnose Inter-Tool Discrepancies and Validate 95% Confidence Interval Coverage
* **WHY:** An empirical `R² = 0.93` on HRH1 and lower `R²` at 25 taxa between two ML implementations of the same model cannot be explained by sampling variance alone; readers need to know whether the discrepancy stems from equilibrium frequencies, optimization bounds on saturated sites, or convergence. Additionally, the newly provided 95% profile-likelihood CIs are currently uncalibrated.
* **WHAT:** Explicitly specify the likelihood function, equilibrium frequency handling (model vs. empirical `+F`), and lower/upper bounds on `r_s`; identify the exact source of the `7%` variance gap on HRH1; and measure empirical 95% CI coverage in simulations.
* **HOW:** Inspect the most discordant sites in HRH1 (Fig. 3) and the 25-taxon replicates (e.g., invariant, fast/saturated, or differing equilibrium-frequency sites) and verify whether matching frequencies and upper rate caps brings `R²` near `1.00`. Across all simulated replicates, compute the proportion of sites whose `r_true` falls within LEISR's 95% profile-likelihood CI (stratified by rate quartile and taxon count) and note explicitly that Step-1 branch-length uncertainty is not propagated.

#### 3. Benchmark Scalability, Runtime, MPI Parallelism, and Unverified Extensions
* **WHY:** Large-scale capacity (up to 10,000 sequences), MPI throughput, recombination partitioning, nucleotide models, and gapped-site handling are promoted as the core reasons to adopt LEISR over Rate4Site, yet none have quantitative support in the Results.
* **WHAT:** Add concise benchmark tables/figures covering runtime, memory, MPI speedup, nucleotide models (GTR, HKY85, JC69), partitioned recombination simulations, and gapped-site behavior.
* **HOW:** (a) Report wall-clock runtime, peak RAM, and convergence across 25, 100, 1,000, and 10,000 simulated sequences (e.g., 100–500 sites) on single-core vs. multi-node/multi-rank MPI runs (e.g., 1, 4, 16, 32 processes), noting exact hardware specs. (b) Report exact accuracy metrics for simulated nucleotide alignments under GTR, HKY85, and JC69. (c) Simulate a two-partition alignment with distinct topologies to show improved rate accuracy under partitioned vs. unpartitioned LEISR. (d) Re-run LEISR on the full 507-site HRH1 alignment (retaining the 29 gapped sites) and summarize rate estimates and CI widths at gapped versus ungapped sites.

#### 4. Align Claims with Evidence and Clarify Normalization Behavior
* **WHY:** Several assertions in the Abstract, Approach, and Results exceed the presented evidence or are internally inconsistent (e.g., recommending median normalization for overdispersed/zero-inflated distributions while using only mean normalization in Results, and asserting that raw LEISR rates are already relative to the partition mean rate without noting that mean `r_s` need not equal 1 under Step-1 model misspecification).
* **WHAT:** Scope any claims that remain unbenchmarked strictly to implementation capabilities rather than validated performance, and clarify when raw, mean-normalized, or median-normalized rates should be used.
* **HOW:** Add a short comparison of mean versus median normalization on HRH1 and the gamma-0.4 simulations (quantifying sensitivity to saturated outliers), remove the incorrect sample-size explanation for LEISR-vs-Rate4Site disagreement in Results paragraph 3, and state clearly in the Abstract and Results which extensions were formally benchmarked.

#### 5. Technical, Reproducibility, and Editorial Cleanup
* **WHY:** Incomplete version/parameter reporting hinders exact replication, and spelling and grammatical errors—including misspelling the tool's own acronym twice—detract from clarity.
* **WHAT & HOW:**
  * Correct "Likehood" to "Likelihood" in both the Abstract and Introduction paragraph 2.
  * Document the exact Rate4Site version and CLI arguments, `pyvolve` version, random seeds, how the three random trees were simulated (topology and branch-length distributions), and the source/inference method of the HRH1 tree.
  * Reconcile the reported mean branch length (`~0.27`) in Results paragraph 1 against the stated tree lengths (`13.85`, `27.32`, and `52.83` for 25, 50, and 100 taxa, which correspond to mean branch lengths of `0.295`, `0.282`, and `0.268` on unrooted trees or `0.289`, `0.279`, and `0.267` on rooted trees).
  * Clarify in Table 1 that protein `JC69` refers to the 20-state equal-rates (Poisson) model.
  * Fix grammatical and typographical errors: Results paragraph 2 ("While the default number ... is 16, but Rate4Site failed" -> remove "but"); Results paragraph 3 ("consisted relatively short" -> "consisted of relatively short"); Results paragraph 4 ("in the the multiple sequence alignment" -> remove duplicate "the"); Results paragraph 5 ("This strong of agreement" -> "This strong agreement"; "related to the simulated data" -> "relative to the simulated data").

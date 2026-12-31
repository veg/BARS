# Review of ANON_79

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **8.2 / 10.0** (Strong / Sound) | **Scientific Core Score:** **6.6 / 8.0**  
* **Score Breakdown:** Rigor: 2.9/3.5 | Claims: 2.0/2.5 | Biology: 1.7/2.0 | Reproducibility: 1.6/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks whether inflation of GWAS test statistics comes from polygenic signal or from confounding (cryptic relatedness, population stratification), and whether the two can be told apart using summary statistics alone. Under an infinitesimal model in which per-normalized-genotype effects are independent of LD, the expected χ² at variant j is linear in its LD Score `ℓ_j` (Eq. 1). The slope scales with `N h²/M`, and the intercept `1 + N a` captures confounding. LD Scores are estimated from 378 1000 Genomes EUR individuals in 1 cM windows using a bias-adjusted `r²` estimator. The regression uses about 1.1 million HapMap 3 SNPs with MAF ≥ 1%, with weights for LD redundancy and heteroskedasticity and block-jackknife standard errors over roughly 2000 adjacent SNPs. The simulations cover polygenicity (1000 Swedes), continental and national stratification (PGC control cohorts), stratification combined with polygenicity (WTCCC2, about 22,000 individuals), cryptic relatedness (Framingham), case-control ascertainment (synthetic genotypes) and MAF-dependent architectures. The method is then applied to 24 sets of summary statistics (Table 1). In every case the intercept is below `λ_GC`, by 0.11 on average (I recomputed 0.108 from Table 1). The bias fraction, `(intercept − 1)/(mean χ² − 1)`, ranges from about 11% (schizophrenia: 1.070 vs. mean χ² 1.613) to about 45% (ulcerative colitis). The authors state that a Python command-line tool, an LD Score database and R scripts are available. The URLs section and the supplement are not in the text provided.

The contribution is a simple, well-motivated estimator, and the simulation design is good. The best feature is the stratification-plus-polygenicity setup in which null SNPs on the second halves of chromosomes give an internal ground truth (Supplementary Table 5). The main limitations are:
- **Untested assumption about stratification and LD.** The model needs `F_ST` to be uncorrelated with LD Score. This was checked only in European cohorts, and the small positive slope under pure stratification (Supplementary Tables 3c, 4c) shows the assumption is not exactly met.
- **Intercepts above 1 are interpreted asymmetrically.** Intercepts near 1 are read as validation. High intercepts in large, presumably well-calibrated GWAS (Height 1.149 ± 0.021) are put down to unspecified model misspecification.
- **The power claim is not quantified.** The intercept is called a "more powerful" correction factor than genomic control, but the gain in power is never measured and the intercept's own uncertainty is not carried into corrected statistics.
- **GC-correction history confounds Table 1.** For studies that applied individual-study GC correction, the intercepts are pushed downward, so the bias fractions for those studies are lower bounds.
- **Technical errors.** The effect-size variance exponent is wrong, the disattenuation operation is stated the wrong way round, and several supplementary cross-references conflict.

All of these can be fixed with computational re-analysis, extra simulations using the existing data, and textual corrections. No new data are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **The LD Score regression intercept separates confounding from polygenicity: Well Supported (within the simulated regimes).**  
  - Under pure polygenicity the intercept stays near 1 for all numbers of causal variants and all heritabilities tested (Supplementary Figures 3–5).
  - Under pure stratification it is close to `λ_GC`. In Fig. 1a,b the QQ plots look the same (`λ_GC = 1.32` in both), but the intercepts are 1.30 vs. 1.006.
  - In the WTCCC2 and Framingham simulations, which mix confounding with polygenicity, the intercept tracks the mean χ² of null SNPs.
  - Limits on generality: stratification was simulated only within Europe, the environmental component was aligned only with PC1, and the ascertainment simulation used a synthetic LD structure (`r²` ∈ {0, 1}, all MAF = 50%). None of these tests the case where stratification follows axes of differentiation enriched in high-LD regions.

* **Linked selection causes negligible correlation between `F_ST` and LD Score: Moderately Supported.**  
  - The reported correlations "generally 10⁻⁵ to 10⁻⁴" (Supplementary Tables 3b, 4b) are ambiguous. It is not clear whether they are Pearson correlations, squared correlations or covariances, and no sampling distribution is given to judge them against.
  - The positive slope under pure stratification (Supplementary Tables 3c, 4c) is attributed to linked selection, which means the assumption is violated to some degree. The resulting downward bias in the intercept is measured only for European cohorts. Populations with deeper or selection-driven differentiation, such as those with strong differentiation at LCT or HLA, are not tested.
  - Because the excluded long-range-LD and large-effect loci overlap with regions of strong differentiation, the exclusion step may itself hide part of the effect.

* **In real GWAS, polygenicity accounts for the majority of inflation and dividing by `λ_GC` is overly conservative: Moderately Supported for the abstract's wording; Overstated in the Discussion.**  
  - Table 1 supports a bias fraction below 50% in all 24 studies. However, 15 studies carry one or two rounds of GC correction, and the authors acknowledge that this pushes the intercept downward (RA: 0.980 ± 0.007, about 2.9 SE below 1). For those studies the bias fraction is a lower bound.
  - "Substantially less than `λ_GC`" does not hold for several rows: ADHD differs by 0.025, Age-Onset (Smoking) by 0.032, ulcerative colitis by 0.049.
  - "The slope was significantly greater than 0 for all studies" cannot be checked from the main text, because Table 1 gives no slopes or slope standard errors.
  - The Discussion generalizes to "GWAS results" as a whole, which goes beyond 24 European-ancestry studies.

* **The intercept gives a more powerful and accurate correction factor than genomic control: Fragile.**  
  - Accuracy relative to `λ_GC` is shown in simulation. Power is not: there is no analysis of extra loci recovered, or of calibration of corrected p-values at a given type-I error rate.
  - The intercept is estimated with error (SE 0.006–0.021), depends on reference-panel matching, and the authors bound the intra-European mismatch bias at ±10 × slope. None of this uncertainty is carried into corrected test statistics.
  - High intercepts in studies the authors consider "likely well-calibrated" are explained by unspecified misspecification. This treats departures in one direction as model failure and departures in the other as evidence, which weakens the calibration argument.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Correct and Reconcile the Model Specification
* **WHY:** The introduction says effect-size variance is proportional to `p(1−p)^(−1/2)`, and the simulation section draws effects from `N(0, h²/(2p(1−p))^(−1/2)/M)`. For per-normalized-genotype effects to have constant variance, as Eq. 1 and the heteroskedasticity weights require, per-allele variance must scale as `[2p(1−p)]⁻¹`. The `−1/2` exponent describes a different architecture. Eq. 1 is also printed as `E[χ²/ℓ_j]` rather than `E[χ² | ℓ_j]`.
* **WHAT:** State one effect-size model consistently in the Introduction, the simulations and the Supplementary Note, and confirm which model was actually simulated.
* **HOW:** Correct the exponent in both places and fix the conditioning bar in Eq. 1. Check the simulation scripts against the corrected formula, and if they differ, re-run Supplementary Figures 3–5.

#### 2. Propagate Intercept Uncertainty and Quantify the Power Claim
* **WHAT:** Report the power and calibration gain from correcting by the intercept, and carry the intercept's estimation and reference-mismatch uncertainty into the corrected statistics.
* **HOW:**
  - In the WTCCC2 stratification-plus-polygenicity simulations, compare χ²/intercept with χ²/`λ_GC`. Report the type-I error rate on second-half-chromosome null SNPs and the true-positive rate on first-half causal SNPs at a genome-wide threshold.
  - Give a conservative version of the correction factor, such as intercept + 1.96 SE, or a version adjusted by the ±10 × slope mismatch bound, and report how sensitive the results are.
  - Add slope estimates and their SEs to Table 1.

#### 3. Stress-Test the `F_ST`–LD Score Independence Assumption
* **WHY:** The positive slopes under pure stratification show that linked selection biases the intercept downward. The size of this bias has only been measured for relatively shallow intra-European structure.
* **WHAT:** Add simulations with deeper structure and report the full distribution of `F_ST`–LD Score correlations with their null spread.
* **HOW:**
  - Repeat the cohort-membership phenotype design using 1000 Genomes super-populations, for example EUR vs. EAS or EUR vs. AFR, and using PCs beyond PC1 for the environmental component in WTCCC2.
  - Report the intercept-minus-mean-null-χ² gap with and without the long-range-LD and large-effect exclusions.
  - Make clear in Supplementary Tables 3b and 4b which statistic is reported (r, r² or covariance), and give confidence intervals.

#### 4. Interpret the Intercept Symmetrically and Address the GC History
* **WHY:** Intercepts below 1 (RA) are explained by GC correction, and high intercepts (Height, Waist-Hip Ratio 1.040, IBD 1.095) by misspecification in "likely well-calibrated" studies. Neither explanation is tested. Individual-study GC correction biases the bias fractions in meta-analyses downward.
* **WHAT:** Present bias fractions with their uncertainty, mark GC-corrected studies as lower bounds, and remove claims of substantial differences where they do not hold.
* **HOW:**
  - Add a column for `(intercept − 1)/(mean χ² − 1)` with a jackknife SE.
  - Use the Supplementary Note derivation to estimate how much individual-study GC correction lowers the expected intercept for each GC=1 and GC=2 study.
  - Restrict "substantially less than `λ_GC`" to the rows where it applies.
  - Replace "polygenicity accounts for the majority of test statistic inflation in GWAS results" with wording restricted to the large European-ancestry GWAS analyzed.
  - Either name and simulate the proposed misspecification (correlated effects among coupled alleles) or describe high intercepts as unexplained.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** These errors make the methods harder to reproduce and the cross-references harder to follow.
* **WHAT & HOW:**
  - **Attenuation Bias:** The slope should be *divided* by the reliability ratio, the squared weighted correlation between estimated and true LD Score. Equivalently, multiply by its reciprocal; multiplying by a number below 1 attenuates further. Also state whether the Table 1 intercepts were disattenuated. Correcting the slope for attenuation implies a matching downward correction to the intercept.
  - **Online Methods, LD Score estimation:** "it is possible to have `r²_adj < 1`" should read `< 0`. The GCTA flag `--maf 0.00001` does not exclude singletons, which in 378 individuals have MAF ≈ 0.13%. State how singletons were removed.
  - **Intra-European percentages:** FIN (117) vs. EUR (110) is +6.4%, not 7%, and TSI (102) is −7.3%, not 8%. The 7 and 8 are absolute differences in LD Score units.
  - **Supplementary cross-references conflict:**
    - Supplementary Table 8 is cited both for subpopulation LD Scores and for intergenic `λ_GC`.
    - Supplementary Table 7 is cited both for frequency-dependent simulations and for window-size correlations.
    - Pure-stratification cohort details are pointed to "supplementary table 1", which the Results use for heritability; the PGC cohorts are listed in Supplementary Table 2.
  - **Figure 2:** The caption begins "D Score" and calls the schizophrenia study a meta-analysis, while Table 1 lists it as a mega-analysis.
  - **Table 1:** The fourth row's phenotype label is missing in the provided copy. The mean χ² of 1.613 matches the schizophrenia study in the text, so restore the label.
  - **Typos:**
    - "generalized lease squares" should be "generalized least squares".
    - "the intercept will be exceed" should be "the intercept will exceed".
    - "that that there is no" has a repeated "that".
    - "The low intercept of 1.07 and indicates" is ungrammatical.
    - "a 1cM window be achieved" is missing "can".
  - **Notation:** `ℓ_j(S)` and `l_j(S)` are used interchangeably; standardize. In the definition `ℓ_j ≔ Σ_k r²_jk`, give the summation range (the 1 cM window, including j).
  - **Data availability:** Give the URLs and versions for the LDSC software, the LD Score database and the R scripts. Add a summary-statistics availability table, since the provided Supplementary Materials section is empty.

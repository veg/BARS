# Review of ANON_48

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.5 / 10.0** (Strong / Sound) | **Scientific Core Score:** **5.9 / 8.0**  
* **Score Breakdown:** Rigor: 2.6/3.5 | Claims: 1.8/2.5 | Biology: 1.5/2.0 | Reproducibility: 1.6/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript introduces BUSTED, a gene-wide likelihood ratio test for episodic diversifying selection. It is built on a branch-site random effects (BS-REL) codon model with three ω classes (ω₁ ≤ ω₂ ≤ 1 ≤ ω₃). The model uses GTR nucleotide rates and CF3x4 codon frequencies, and the foreground and background branch sets get separate ω distributions. The null fixes ω₃ = 1 on foreground branches, and the LRT is referred to χ²₂ as a conservative bound on an intractable χ²₀/χ²₁/χ²₂ mixture. The authors also define a site-level "evidence ratio" (ERₛ = 2 log lₛ) that is computed without reoptimization. They evaluate the method in four ways:
- **Lu and Guindon (2014) simulations:** a subset of these data (300 codons, 500 replicates per scenario; Table 1), compared with Nielsen–Yang branch-site (NYbs) and covarion (fitmodel) results.
- **Simulations under BUSTED's own alternative model:** parameters fit to sperm lysin, with ω₃ varied (Fig. 2).
- **HIV-1 RT drug-resistance data:** an a priori foreground of post-therapy terminal branches (Table 2).
- **Selectome v06 screen:** 10,779 Euteleostomes alignments, with 2,681 (24.87%) positive at P ≤ 0.05 (Fig. 3).

The software is open source within HyPhy, and a web server and tutorial are provided.

The model is clearly specified, and the test is designed sensibly: it allows unrestricted ω variation across background branches, which avoids the known confounding of foreground tests by unmodeled background selection. Monte Carlo calibration of fitmodel against BUSTED in Fig. 2C is good practice. I recomputed the HIV precision counts (13/15, 13/17, 3/6, 13/16) from Table 2, and they are internally consistent. The main limitations are:
1. **Calibration.** The test is visibly over-conservative: Type I error of 0.006–0.016 in Table 1, and the nominal α is not stated there. This costs power, and the authors do not quantify that cost.
2. **Asymmetric comparisons.** The only calibrated power comparison uses data generated under BUSTED's own model. Table 1 mixes BUSTED results on a subset of replicates with NYbs and LGc rates copied from the earlier paper.
3. **Uncalibrated site-level evidence ratios.** They are thresholded at a χ²₁ cutoff with no null check.
4. **Discussion overreach.** Several statements go beyond the data, including "should be adopted henceforth", the saturation claim, and the claim that MEME-based gene-wide inference loses power, which is asserted but not shown.

All of these can be fixed computationally with existing simulations and code, plus reframing. No new data are needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **BUSTED controls false positives: Well Supported (with a power caveat).**  
  Table 1 null rows give BUSTED rejection rates of 0.016, 0.006, 0.008 and 0.012, against LGc rates of 0.026–0.150. With 500 replicates, all BUSTED rates are clearly below 0.05 (Monte Carlo SE ≈ 0.01 at 0.05). Fig. 2B shows the same conservatism under the strict null. Two caveats apply.
  - The lysin-fit generating model has ω₂ = 1. Null data with ω₃ = 1 therefore contain two ω = 1 classes, which is exactly the non-identifiable case where χ²₂ is closest to correct. So Fig. 2B shows the χ²₂ approximation in its most favorable regime.
  - The much lower rates on the Lu–Guindon null sets (as low as 0.006) imply that real power is lost, and the authors leave this unquantified.

* **BUSTED with a correctly specified foreground outperforms the Nielsen–Yang branch-site test: Moderately Supported.**  
  BUSTED FG beats NYbs in 3 of 4 comparable rows: 0.259 vs 0.102 (Tree 1 α XV), 0.850 vs 0.785 (16 B XU), and 0.930 vs 0.754 (32 B XU). It loses heavily in Tree 2 δγ XV (0.058 vs 0.368; 10 taxa, p_b = 0.12). The text's explanation, "small alignment and one or two branches", is not tested. Tree 1 α XV also has about one foreground branch (p_b = 0.03), yet BUSTED wins there. NYbs Type I error is reported only for Tree 1 α XX (0.020), so the power comparison is not calibrated in the other scenarios. The NYbs rates also come from the earlier paper and probably cover a different replicate set from the "subset" BUSTED was run on.

* **Without a foreground, BUSTED is more powerful than the covarion model: Fragile.**  
  The Table 1 evidence is mixed. BUSTED is ahead at p_s = 0.20 (0.290 vs 0.122; 0.540 vs 0.020) and behind at p_s = 0.40 (0.372 vs 0.498 at 16 taxa, where LGc's null rate of 0.028 is near nominal; 0.660 vs 0.986; 0.656 vs 1.000). The one calibrated comparison (Fig. 2C) uses data simulated under BUSTED's own alternative model with branch-independent ω switching. That design favors BUSTED, and it is the same regime in which the authors report that fitmodel is anticonservative. Separately, all-branch BUSTED power does not increase from 32 to 64 taxa (0.660 to 0.656), while BUSTED FG reaches 0.996. The authors should explain this plateau: is it optimization or local optima, the χ²₂ conservatism, or dilution of ω₃ across many branches? In two rows (Tree 1 α XV, 0.008), all-branch BUSTED power is at or below its own null rejection rate.

* **Site-level evidence ratios recover HIV-1 RT drug-resistance sites as well as purpose-built directional methods: Overstated.**  
  Precision is reported (BUSTED 13/15), but recall against the reference set is not. Several canonical NRTI resistance positions (for example the thymidine-analogue mutation sites 67, 70 and 210) are not detected by BUSTED or by any compared method. Site 41 is detected only by MEDS. The comparison rests on one dataset and about 15 calls per method, with no uncertainty. The ER threshold borrows a χ²₁ P < 0.01 cutoff even though the authors themselves say ERs "cannot [be expected] to obey asymptotic sampling properties". Without a null calibration, the nominal error rate of this site screen is unknown. "Remarkable" and "achieves similar power" (Table 2 note) are not justified by a precision-only comparison.

* **A gene-wide screen of Selectome finds 24.87% of alignments under episodic selection, and saturation does not reduce power: Fragile.**  
  The arithmetic is correct (2,681/10,779). However, no multiple-testing correction or FDR is reported. Alignment error, multinucleotide substitutions and synonymous rate variation are not controlled, and the Discussion itself lists the last two as unmodeled features that could bias inference. A flat detection rate across tree lengths (Fig. 3C) cannot show there is "no loss of power due to saturation": saturation and alignment error can also produce false positives, which would mask any power loss. The positive correlation between estimated ω₃ and detection (Fig. 3D) is expected by construction and is not an independent check. The ≈40 "empirical infinity" reflects weak identifiability of ω₃ when p₃ is small.

* **Gene-wide inference from aggregated MEME site tests necessarily loses power, and stochastic-branch models "should be adopted henceforth": Overstated.**  
  The MEME argument is reasonable, but the manuscript gives no analysis of it, even though the simulations needed to demonstrate it are already in hand. The general recommendation goes further than a single letter with two simulation families and one directional empirical case can support.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Calibrate the gene-wide LRT rather than defaulting to χ²₂
* **WHY:** Empirical Type I error of 0.006–0.016 (Table 1) is far below nominal. Treating χ²₂ as a universal bound gives up power, and how much depends on whether the fitted null has one or two ω = 1 classes.
* **WHAT:** Report the null LRT distribution, quantify power lost relative to a calibrated cutoff, and offer a less conservative reference.
* **HOW:** Use the existing XX and strict-null replicates:
  - Plot LRT QQ curves against χ²₂, χ²₁ and a 50:25:25 χ²₀:χ²₁:χ²₂ mixture.
  - State the nominal α in the Table 1 caption.
  - Re-report Table 1 power at empirically calibrated cutoffs for every method.
  - Offer parametric bootstrap as an option for small alignments.

#### 2. Make the method comparisons symmetric
* **WHY:** Fig. 2C uses data generated under BUSTED's own model. Table 1 combines BUSTED results on a replicate subset with NYbs and LGc rates copied from another paper, and those other methods are not calibrated.
* **WHAT:** Compare all methods on identical replicates at matched empirical Type I error, with generating models that are not BUSTED's.
* **HOW:**
  - State how many replicates per scenario were reanalyzed, and add binomial confidence intervals.
  - Where feasible, rerun fitmodel and NYbs on the same subset.
  - Add a Fig. 2-style calibrated comparison on covarion-generated data with autocorrelated switching, as well as on BUSTED-generated data.
  - Investigate the 32 to 64 taxa power plateau, for example with multiple optimization starts and the distribution of fitted p₃ and ω₃.

#### 3. Calibrate and fully evaluate the site-level evidence ratio
* **WHY:** ERₛ is an uncalibrated, non-reoptimized statistic thresholded at a χ²₁ cutoff, and the HIV evaluation reports only precision.
* **WHAT:** Report the null distribution of the maximum and per-site ERₛ, plus recall against the reference set.
* **HOW:**
  - Compute ERₛ on the strict-null and lysin-null replicates and report the empirical per-site false positive rate at ER > 6.63.
  - For HIV RT, list the hivdb resistance positions covered by the alignment and report sensitivity and precision with confidence intervals for each method.
  - Include MEME with the same foreground, since the authors recommend it for site-level questions.

#### 4. Qualify the Selectome screen and the Discussion claims
* **WHY:** The 24.87% detection rate is interpreted without multiple-testing correction or control for known artifacts. The saturation and "adopted henceforth" statements go beyond the evidence.
* **WHAT:** Present the screen as an uncorrected rate of nominal rejections that may include artifacts, and soften the general recommendations.
* **HOW:**
  - Report the number of alignments significant after Benjamini–Hochberg correction.
  - Show detection versus alignment quality or masking where Selectome provides it.
  - Replace "no evidence of loss of power due to saturation" with a statement that detection rate does not decline with tree length.
  - Either add a direct simulation showing the power cost of aggregating MEME site tests into a gene-wide call (the Lu–Guindon replicates suffice), or present that point as an argument rather than a finding.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** Small gaps make the results harder to interpret and reproduce.
* **WHAT & HOW:**
  - **Table 1:** state the nominal α; explain why all-branch BUSTED power (0.008) falls below its null rate (0.016) in Tree 1 α XV; give the number of foreground branches for each scenario, so the "one or two branches" explanation can be checked.
  - **Table 2:** add the missing footnote "a" for site 41 (only b–d are defined); clarify that sites 200 and 245 are BUSTED and FEEDS calls with no resistance annotation.
  - **Fig. 2:** give the number of replicates per ω₃ value and the grid of ω₃ values.
  - **Model description:** "parameters … shared across all branches and sites, respectively" is ambiguous and should be rephrased. Also state clearly that branch-site ω class assignments are independent across branches (the Discussion implies this).
  - **Methods:** give the HyPhy version and archive the scripts for the simulation reanalysis and the Selectome screen, including the exact alignment list.
  - **Text:** fix "BUSTED outperform fitmodel" → "outperforms" and "along with the those of" → "along with those of".

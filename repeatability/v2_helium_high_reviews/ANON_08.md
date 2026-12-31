# Review of ANON_08

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.8 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **5.8 / 8.0**  
* **Score Breakdown:** Rigor: 2.5/3.5 | Claims: 1.7/2.5 | Biology: 1.6/2.0 | Reproducibility: 1.0/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This manuscript introduces MEME (Mixed Effects Model of Evolution), a site-level codon substitution test designed to detect both episodic and pervasive diversifying positive selection. Treating the synonymous rate (`α`) as a site-specific fixed effect and each branch's non-synonymous rate (`β`) as an independent random draw from two discrete classes (`β- ≤ α` with probability `1 - q+`, unrestricted `β+` with probability `q+`) allows the likelihood over all branch-category assignments to collapse via Felsenstein's pruning algorithm into a per-branch mixture transition matrix (Equations 1–2). The authors evaluate MEME against a single branch-constant baseline (FEL) using neutral null simulations across empirical TreeBase phylogenies, constant-`ω` simulations (Table S3), episodic two-category simulations across three empirical trees (Japanese encephalitis virus `env`, vertebrate rhodopsin, and camelid VHH; 81 tree-parameter cells in Table 1), an exploratory empirical Bayes (EB) branch-detection simulation (Figures S2–S3), and 16 empirical protein-coding alignments totaling 4,745 codons (Table 2). Across those 16 alignments at nominal `p ≤ 0.05`, MEME identifies 237 sites (`5.0%` of codons: 130 `M+F0`, 51 `M+F+`, and 56 `M+F-`) compared to 63 for FEL (`1.3%`: 51 `M+F+` and 12 `M-F+`). Note that the extracted manuscript text omits inline math expressions, displayed equations, and attached supplementary files (`Text S1`, Tables S1–S21, Figures S1–S3), and contains no software/code repository link, version, or dataset accession list beyond the generic `http://www.treebase.org` homepage.

The core modeling contribution is mathematically clean, and the authors handle two subtle inference issues responsibly: they adopt a worst-case neutral null (`β+ = α`) rather than an unidentifiable purifying-selection null, and they quantify the poor specificity of branch-level EB calls in neutral backgrounds ("selection inference uncertainty principle"). However, the manuscript's broader comparative and empirical conclusions outrun its evidence in three ways: (1) despite framing MEME as an advance over branch-site and covarion models, it benchmarks quantitatively only against FEL and uses strictly in-model episodic simulations; (2) headline empirical claims rely on uncorrected `p ≤ 0.05` counts across 16 predominantly classic/viral selection genes, and `36/56` (`64.3%`) of all `M+F-` qualitative reversals come from one high-divergence alignment (`Diatom SIT`, mean divergence `0.54` substitutions/site) without main-text robustness diagnostics; and (3) reproducible software/data documentation and supplementary cross-referencing contain multiple concrete gaps. All of these issues can be addressed through targeted computational re-analysis, added baseline comparisons, FDR-level reporting, and editorial cleanup without generating new sequence data.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **MEME provides a tractable site-level test for episodic diversifying selection that substantially outperforms FEL under branch-variable `ω`: Moderately Supported.**  
  Collapsing branch-level mixtures under cross-branch independence into Equation 2 is a sound computational advance, and Table 1 confirms large power gains over FEL when `q+` is small (`0.10–0.25`) and `ω+` is strong (`12–36`). Support is moderated because Table 1 simulates exclusively from MEME's own independent-branch two-category generative model—never testing phylogenetically autocorrelated regimes, within-branch covarion switching, single-branch bursts, or synonymous-rate heterotachy—and uses extreme `ω+` values (`12`, `36`). At moderate selection (`ω+ = 4`, `q+ = 0.1`), MEME power drops to `0.04–0.06` on JEV `env` and `0.07–0.21` on vertebrate rhodopsin (and drops from `0.53` at `ω- = 0` to `0.10` at `ω- = 0.4` on camelid VHH).

* **MEME is a qualitative advance over branch-site and covarion models and should replace existing site models: Overstated / Methodologically Flawed.**  
  The Introduction contrasts MEME with branch-site models and codon covarion models, and the Discussion recommends MEME "as a replacement for existing site models." Yet no simulation or empirical table compares MEME directly against a branch-site model (e.g., Yang & dos Reis or BS-REL) or a codon covarion model; comparisons are restricted to FEL (plus brief retrospective citations to published M8/M3 numbers in the sampling section). Even against FEL, MEME misses `12/63` (`19.0%`) of FEL-detected sites at `p ≤ 0.05`, and on `HIV-1 vif` FEL finds more sites than MEME (`9` vs `7`).

* **MEME maintains controlled Type I error under the worst-case neutral null: Moderately Supported.**  
  Testing against `β+ = α` is a sensible conservative choice, and the Results report controlled false-positive rates across seven large TreeBase phylogenies and a broader TreeBase survey. However, three caveats remain: (a) Tables S1–S2 run only `10` replicates per tree, which provides wide Monte Carlo variance for verifying tail error rates at `α = 0.05` or `0.01`; (b) the mixture weights for the boundary null distribution are fitted empirically rather than derived analytically, with unquantified sensitivity across tree shapes and sample sizes; and (c) the Results explicitly note that MEME becomes "nominal to slightly anti-conservative" at high pairwise divergence (such as `0.54` in `Diatom SIT`). In addition, the rightmost column of Table 2 (`MEME > FEL at p = 0.05`) relies on a standard `2`-df LRT despite boundary constraints (`β- ≤ α`, `p+ ∈ [0, 1]`) and non-identifiability under the null.

* **Episodic selection is widespread, generally dominant, and reverses prior purifying-selection calls (`M+F-`): Overstated.**  
  Across 16 alignments, Table 2 reports `237` MEME+ sites vs `63` FEL+ sites (`3.76×`) at nominal site-wise `p ≤ 0.05`, not at FDR-controlled thresholds (though the Discussion notes an upper bound of `~14%` false discoveries among Camelid VHH's `30` sites). Moreover, the 16-gene collection is a convenience sample heavily weighted toward viral antigens, immune receptors, and classic positive-selection benchmarks, while conserved controls yield very few calls (`Salmonella recA`: `1/353`, `0.28%`; `West Nile virus NS3`: `2/619`, `0.32%`; `Primate COXI`: `4/510`, `0.78%`; `Echinoderm H3`: `1/111`, `0.90%`). Most strikingly, `Diatom SIT` (`Mean Div. = 0.54`, the highest divergence in Table 2) accounts for `36/56` (`64.3%`) of all `M+F-` sites (`20` across the other 15 genes combined, with `7` genes having `0`) and `82/300` (`27.3%`) sites where MEME fits better than FEL. Recombination partitioning is reported for JEV `env`, but systematic recombination screening is not reported for the remaining 15 alignments (including HIV-1, IAV HA, `Diatom SIT`, or potential gene conversion among camelid VHH germline alleles). Finally, comparing mean MLE `q+` between `M+F0-` (`0.10`) and `M+F+` (`0.59`) is partially confounded by power/conditioning (sites with smaller `q+` are harder for FEL to detect, creating selection bias in `M+F0-`).

* **Vertebrate rhodopsin case study and taxon-sampling robustness: Well Supported.**  
  Recovering three experimentally validated `λmax`-tuning sites (`96`, `183`, `195`) missed by FEL, while transparently noting that nine validated sites were still missed (three detectable by directional models), is a realistic and informative demonstration. The subset-to-full-alignment check showing greater detection consistency than constant-`ω` REL fits directly supports the claim that allowing branch-level `ω` variation mitigates taxon-addition masking.

* **Individual branch-site pairs cannot be reliably pinpointed at single sites via EB: Well Supported.**  
  Restricting EB inference to MEME-significant sites (`p ≤ 0.05`, `EBF ≥ 20`) demonstrates weak branch-level specificity—especially on neutral backgrounds—and justifies framing branch assignments strictly as exploratory visualization rather than hypothesis tests.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Add Direct Competing Baselines and Misspecified Simulation Scenarios
* **WHY:** Benchmarking solely against FEL under MEME's own independent-branch generative model cannot substantiate claims of superiority over branch-site or covarion models, nor quantify robustness when branch regimes are correlated or misspecified.
* **WHAT:** Extend Table 1 and a subset of Table 2 to compare MEME directly against at least one branch-site model (e.g., Yang & dos Reis or BS-REL) and, if feasible, a codon covarion model, and add misspecified simulation regimes covering (i) phylogenetically autocorrelated `ω` shifts, (ii) single-branch episodic bursts, (iii) within-branch switching (covarion), (iv) synonymous-rate (`α`) heterotachy across branches, and (v) moderate `ω+` (`2–4`) at `q+ = 0.05–0.20`.
* **HOW:** Re-run existing simulation trees (JEV `env`, vertebrate rhodopsin, camelid VHH) with at least `100` replicates per condition under both matched and misspecified generators; evaluate all methods at both nominal `α = 0.05` and empirically calibrated `5%` FPR (matching Table S3).

#### 2. Audit High-Divergence Reversals, Recombination, and Multiple Testing
* **WHY:** `Diatom SIT` drives `64.3%` (`36/56`) of all `M+F-` qualitative reversals while sitting at the highest divergence (`0.54` substitutions/site) in an anti-conservative regime, and uncorrected `p ≤ 0.05` counts inflate headline discovery ratios.
* **WHAT:** Perform targeted diagnostic checks on `Diatom SIT` and report systematic recombination screening across all 16 alignments; add FDR-controlled site counts (`q ≤ 0.05` and `q ≤ 0.10`) alongside `p ≤ 0.05` in Table 2.
* **HOW:** Run parametric bootstrap / alignment-filtering / saturation checks (e.g., third-codon-position saturation, gapped/uncertain column masking, and recombination breakpoint partitioning) on `Diatom SIT` and the remaining 15 genes (plus gene-conversion/recombination checks on camelid VHH). Append columns for FDR `q ≤ 0.10` detections for both MEME and FEL in Table 2, and summarize `Diatom SIT`-excluded `M+F-` totals in the Discussion.

#### 3. Propagate Stage-1 Uncertainty and Fix Boundary-Test Diagnostics
* **WHY:** Fixing alignment-wide branch lengths and GTR parameters from Stage 1 treats nuisance estimates as exact, `10` replicates per TreeBase tree is too small to verify tail Type I error accurately, and using a naive `2`-df LRT for `MEME > FEL` ignores boundary constraints.
* **WHAT:** Increase null simulation replicate counts, test sensitivity of the empirical LRT mixture weights to topology/size, and replace or calibrate the `2`-df LRT comparison in Table 2's rightmost column.
* **HOW:** Run `≥ 100` (ideally `500–1000`) neutral replicates per TreeBase tree to report empirical FPR with tight binomial CIs at `α = 0.05` and `0.01`, perform a parametric bootstrap check of the `MEME` vs `FEL` LRT on representative genes (e.g., `Diatom SIT`, `HIV-1 rt`, `rhodopsin`), and check Stage-1 sensitivity on one or two alignments by re-estimating branch lengths under a multi-rate codon model or propagating bootstrap replicates.

#### 4. Align Scope, Claims, and `q+` Interpretation with the Evidence
* **WHY:** Generalizing from 16 classic/viral selection genes to claim that natural selection is "generally episodic" and that MEME should "replace" existing site models overstates the tested scope, while mean MLE `q+` differences between `M+F0-` and `M+F+` reflect conditioning bias as well as underlying regime differences.
* **WHAT:** Reframe the Abstract, Introduction, and Discussion to bound conclusions to the 16-gene benchmark and to present MEME as a complementary site-level test alongside branch-site/directional methods (noting cases such as `HIV-1 vif` where FEL detects more sites and single-substitution sweeps where `ω`-based tests lack power).
* **HOW:** Add a concise caveat next to the Table 2 mean `q+` summary noting that conditioning on `M+F0-` selects for smaller `q+` and inflated `ω+` MLEs (consistent with the rhodopsin site 273 CI of `2.94–6726`). Present `HIV-1 vif` and the four conserved genes explicitly in the Discussion balance sheet.

#### 5. Reproducibility, Archival Access, and Technical / Editorial Cleanup
* **WHY:** Without explicit software, version, and dataset availability statements—and with four mismatched supplementary table references, raw BibTeX keys, and typos—readers cannot reliably reproduce or verify results.
* **WHAT & HOW:**
  * Add a dedicated **Code and Data Availability** section specifying the exact software package, version, command-line/batch scripts, simulation seeds, sequence alignment files/accessions, and specific TreeBase study/tree IDs (replacing the generic `http://www.treebase.org` homepage).
  * Correct supplementary table cross-references:
    * *Camelid VHH* cites `Table S3` (constant-`ω` simulation results) twice; update to `Table S5`.
    * *Japanese encephalitis virus `env`* cites `Table S12` (`HIV-1 vif`); update to `Table S14` (and verify the sentence count referencing sites called negatively selected by FEL vs Table 2's `M+F- = 1`).
    * *Vertebrate rhodopsin* cites `Table S17` (`Salmonella recA`); update to `Table S18`.
    * *Effect of sequence sampling* cites `Table 23`; update to the actual supplementary label (`Table S21`, matching the 21 tables listed in Supporting Information).
  * Fix text and formatting errors: raw BibTeX keys `Yokoyama2008fk` and `Chen2011fk` in the last two supplementary table captions; `"Mamallian -globin"` in Table 2; `"most worst-case null of of"` in Methods; `"colored according the the value of"` in the Figure S2 caption; mojibake `"black –Ê no information"` in the Figure 2 caption; and remove the duplicated "Supplementary Materials" block repeating the Supporting Information captions verbatim.
  * Ensure all inline math symbols, displayed equations, and numeric blanks are cleanly typeset in the final publication format (note: omissions observed here appear to reflect extraction/conversion loss of XML math rather than manuscript omissions, but should be verified in final proofs).

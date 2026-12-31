# Review of ANON_07

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.2 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **5.1 / 8.0**  
* **Score Breakdown:** Rigor: 2.1/3.5 | Claims: 1.6/2.5 | Biology: 1.4/2.0 | Reproducibility: 1.1/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks how the rate of nonadaptive molecular convergence changes with the evolutionary distance between lineages. The authors used the concatenated 13 mitochondrial proteins from 641 tetrapods (629 after removing gappy taxa, 3,596 aligned sites). They inferred substitutions with PLEX under mtMam+Γ5 on a fixed tree built from CO1 alone, and summarized each non-sister, non-ancestral branch pair by the ratio of convergent to divergent double substitutions (`C/D`). Their observations are as follows. `C/D` is about 0.4 for the closest branch pairs and falls below 0.2 for the most distant (Fig. 1). When the ancestral residues are identical, `C/D` falls from about 0.45 to 0.2. When they differ, it stays roughly constant at 0.08 (Fig. 2). Conserved sites start higher than variable sites (about 0.6 vs. slightly above 0.2; Fig. 3). Simulating the Stokes–Fisher (SF) thermodynamic model on the mitochondrial tree reproduces the empirical curve, while WAG gives low, flat ratios (Fig. 4). Exact calculations under JC, WAG(+Γ), a Goldman–Yang codon model (+Γ), CAT-60 and SF show that only the time-varying SF model gives a falling same-ancestor `C/D`, which rises under CAT (Figs. 5–6). Sequence data come from GenBank, but the main text gives no accession list. PLEX is a published tool. The SF simulator is cited to earlier work, and no code for the `C/D` pipeline or the simulations is offered.

The empirical pattern is interesting and useful for convergence-based tests of adaptation. The authors also deserve credit for running at least two simulated datasets through the same inference pipeline, and for the CAT contrast, which is a clever way to separate spatial from temporal heterogeneity. However, the headline conclusions depend on three things the analysis does not control:
- **Shallow-tree error.** The CO1-only tree for 629 taxa will contain errors among close relatives, and every such error turns one substitution into an apparent pair of convergent ones at short patristic distance.
- **Asymmetric baselines.** WAG without rate variation is the only conventional model pushed through the empirical pipeline. CAT is evaluated only analytically.
- **Over-interpretation of `C/D`.** The figure of 13.4 effective residues ignores a second root of the same equation, and the data cannot distinguish epistasis from other forms of temporal heterogeneity.

Most of these problems can be fixed by computational re-analysis with existing data: a better-supported tree, symmetric null simulations, stratified pipeline output and proper resampling. Some claims also need reframing. No new data are required.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Mitochondrial `C/D` is high for closely related branch pairs and falls with distance: Moderately Supported.**  
  The trend holds when the data are split by ancestral state, by conservation class (Figs. 2–3, Supp. Figs. S5–S6) and under PRANK realignment (S7). Credible regions integrate over ancestral-state uncertainty (S2, Table S1). Several things weaken it:
  - Uncertainty is propagated only conditional on one fixed CO1 tree and the mtMam model. Topological uncertainty, which matters most at shallow depth, is not propagated.
  - The authors themselves report that the height of the early curve changes under PRANK (S7). That early height is the quantity behind "much more common than expected in closely related organisms."
  - Mean-of-ratios averaging with figure-specific `D` thresholds (20, 0, 7, 10) can shift the running average, and the threshold may interact with distance.

* **The fall in same-ancestor `C/D` shows that site constraints change over time: Fragile.**  
  The argument rests on contrasting the empirical decline (Fig. 2A) with the rise under CAT (Fig. 6A). But the CAT curve is an exact calculation, while the empirical curve comes from PLEX reconstruction under a site-homogeneous model. Nobody has shown that the pipeline returns a rising same-ancestor curve when the data are generated under CAT. The slope interval cited as evidence (−0.109 to −0.094) is attributed to Fig. 2B, which the text describes as "approximately constant at 0.08", so the reference is wrong or the result is misdescribed. The linear fit also treats branch pairs as independent even though they share branches extensively, so the interval is too narrow.

* **The drop-off is "well predicted" by epistatic SF models and "poorly predicted by conventional evolutionary models": Overstated.**  
  - The Discussion states that CAT "generates initially high `C/D` ratios that decline over evolutionary distance in a similar manner as the SF model", so a conventional site-heterogeneous model reproduces the aggregate decline in Fig. 1. Only the same-ancestor stratification discriminates, and that contrast is fragile (previous point).
  - WAG without Γ, run on the tree, is the weakest available null. An mtMam+Γ or C60 null run through the same pipeline is missing.
  - The SF model uses Miyazawa–Jernigan contact energies on a 300-residue soluble phosphatase (1QHW), whereas most mitochondrial proteins are transmembrane.
  - The SF fit is described as "remarkably good" with no quantitative goodness-of-fit.
  - Non-epistatic time-varying processes (covarion/heterotachy, profile switching, lineage-specific shifts in mutational spectrum or composition shared by close relatives) were not tested. They would also produce high early, falling same-ancestor convergence.

  The data support temporal heterogeneity in general, not epistasis specifically.

* **After divergence, many residues are acceptable (13.4 effective residues), and site identity carries no further information: Fragile.**  
  Under JC with different ancestors, `C/D = (m − 2)/(m² − 3m + 3)`. This function is non-monotone: it peaks at about 0.34 near m ≈ 3.2. Solving for 0.08 gives two roots, m ≈ 13.4 and m ≈ 2.09. A site toggling between two or three acceptable residues gives low different-ancestor `C/D` because reciprocal swaps (a→b, b→a) count as divergence. The low ratio therefore cannot by itself show a large accessible alphabet. Averaging over sites with different m makes the mapping even less identifiable. The resampling control (S4) is called "essentially the same", but no test statistic, interval or power analysis is given. The abstract's "indistinguishable from ... randomized sites" is a failure to reject the null, not evidence of equivalence.

* **Convergence falls quickly at fast-evolving sites and slowly at slow-evolving sites, by analogy with burial under SF: Overstated.**  
  The authors concede they "cannot know for sure" whether the Fig. 3 difference reflects stronger inherent convergence or faster equilibration at variable sites. Yet the abstract states it as a finding. Conservation classes are defined from the same inferred substitution counts used to compute `C/D`, and the two panels use different `D` thresholds (7 vs. 10). The middle class (61–74 substitutions) is not shown. The burial link (Fig. 6B) is a simulation result on a soluble protein. Mitochondrial sites were never mapped onto structures.

* **Excess early convergence cannot be assumed to be adaptive: Moderately Supported (as a caution).**  
  The SF simulations show that high early convergence can arise without adaptation. However, the empirical counts are not screened for adaptive convergence, and the Introduction cites documented adaptive mitochondrial convergence in snakes and agamids. Calling the observed convergence "nonadaptive" is an assumption, not a result.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Control for Shallow Topological and Reconstruction Artifacts
* **WHY:** A 629-taxon tree inferred from CO1 alone will misplace many close relatives. Each misplacement turns a single shared substitution into two "convergent" substitutions on non-sister branches at small patristic distance, which inflates exactly the early `C/D` that drives the headline claim. Simulating on the same assumed tree cannot detect this, because the simulated data agree with that tree by construction. The text also calls the tree both a "Bayesian consensus" and a "maximum likelihood" tree.
* **WHAT:** Show that the early `C/D` excess persists under a better-supported topology and with tree uncertainty integrated.
* **HOW:** (i) Re-infer the tree from all 13 genes with partitioned, composition-aware models, or at least a constrained tree. (ii) Recompute Figs. 1–2 restricted to branch pairs whose connecting clades have posterior support of at least 0.95. (iii) Repeat PLEX over a sample of posterior trees and report the spread of the early `C/D`. (iv) Report how the early curve height depends on the alignment method on the full taxon set, not only "a selection of the sequences" (S7).

#### 2. Use Symmetric Null Models Through the Identical Pipeline
* **WHAT:** Simulate the conventional models on the mitochondrial tree and analyze them exactly as the real data, including the same-ancestor and different-ancestor split.
* **WHY:** At present SF goes through the full pipeline, WAG goes through it without rate variation, and CAT is only computed analytically. The decisive contrast (rising vs. falling same-ancestor `C/D`) has not been checked for pipeline bias, because PLEX reconstructs under a site-homogeneous mtMam+Γ model.
* **HOW:** (i) Simulate mtMam+Γ5, C60 (or CAT with empirically fitted profiles) and SF on the mitochondrial tree with matched tree length and site number. (ii) Infer substitutions with the same PLEX settings. (iii) Plot overall, same-ancestor and different-ancestor `C/D` for each model next to the data. (iv) Add at least one non-epistatic time-heterogeneous model (covarion/profile-switching, or lineage-specific compositional shifts) to test whether the same-ancestor decline is specific to epistasis. (v) Give a quantitative fit, for example squared deviation of binned means with a simulation-based interval.

#### 3. Fix the Statistical Treatment of `C/D`
* **WHY:**
  - Branch pairs are not independent.
  - Mean-of-ratios estimators are biased when `D` is small.
  - `D` thresholds change from figure to figure, and Fig. 2 uses `D ≥ 0`, which leaves `C/D` undefined.
  - The resampling result (S4) and the "indistinguishable" claim have no formal test.
* **WHAT:** Use ratio-of-sums within distance bins, fix one threshold policy, and use a dependence-aware resampling scheme.
* **HOW:** (i) Report `ΣC/ΣD` per distance bin, with intervals from a site-block bootstrap combined with posterior ancestral samples. (ii) Fit the slope in a mixed model with crossed random effects for each branch in the pair, or use a phylogenetically non-overlapping subset of pairs. (iii) Show a sensitivity panel over `D` thresholds of 0, 7, 10 and 20. (iv) For S4, report the observed-minus-resampled difference with an interval and the detectable effect size.

#### 4. Align Scope and Claims with the Evidence
* **WHY:** The abstract attributes the decline to epistasis, calls the convergence "nonadaptive", presents the fast/slow-site difference as established, and implies a large post-divergence alphabet. Each goes beyond what the analyses show.
* **WHAT:** Temper the claims about mechanism and effective alphabet, and test the burial analogy directly.
* **HOW:**
  - Rephrase the abstract as: "consistent with temporally fluctuating constraints, for example epistasis as in SF, and poorly explained by site- and time-homogeneous models; site-heterogeneous models (CAT) reproduce the aggregate decline but not the same-ancestor trend."
  - Report both roots of the different-ancestor equation (m ≈ 2.1 and 13.4) and discuss reciprocal swaps.
  - Recast the Fig. 3 result as ambiguous between higher constraint and faster equilibration.
  - Map mitochondrial sites onto available structures (cytochrome c oxidase, cytochrome b, ATP synthase) and stratify `C/D` by buried, lipid-facing and solvent-exposed classes.
  - Screen for or discuss known adaptive mitochondrial convergence, for example by removing lineages with documented adaptive convergence and recomputing.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Several cross-reference and notation errors land on the central arguments.
* **WHAT & HOW:**
  - The slope interval (−0.109, −0.094) is attributed to Fig. 2B. Given the text, it should probably be Fig. 2A. Correct this and explain what the slope measures.
  - "Supp. fig. S3A" is cited for same-ancestor `C/D` at conserved sites, but S3 is the slope figure. This should probably be S5A.
  - Fig. 2 legend: change "`D ≥ 0`" to the actual threshold. Fig. 4 legend: remove the duplicated "`D ≥ 20` for A and `D ≥ 20` for B".
  - Fix the tree description: say whether a Bayesian consensus or an ML tree was used, and report the MrModeltest models per partition. MrBayes 3.0b4 is a beta release.
  - Distance units: explain how CO1 nucleotide-tree branch lengths were turned into "amino acid replacements per site" for the concatenated proteome.
  - "Partitioned roughly evenly into three conservation classes": report the size of each class and show or explain why the middle class is left out.
  - Eq. (4): the text uses `N_Eff`, then `N_e`. State that the 2N scaling of the fixation probability is absorbed into time units. Note that the diploid formula is a simplification for a haploid, uniparental genome. Renumber the equation, since Eqs. 1–3 do not appear in the main text.
  - Fig. 5 legend omits CAT, which the text says is included. Replace "Zihengian/Ziheng model" with the standard name for the Goldman–Yang codon model.
  - "Nonoverlapping" credible regions (S2): say which regions are compared.
  - Abstract says "over 600 vertebrate"; Methods say 641 tetrapods with 629 retained. Make these consistent.
  - "Fig. 4B insert" should be "inset". The sentence "Bloom et al. performed measurements" cites papers by other first authors; check the attribution.
  - Data and code: deposit the GenBank accession list, the concatenated alignment, the tree, the PLEX control files, the SF simulator and the `C/D` calculation scripts.

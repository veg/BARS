# Review of ANON_129

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **5.2 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **3.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.4/3.5 | Claims: 1.1/2.5 | Biology: 1.1/2.0 | Reproducibility: 1.6/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors ask why some codons vary widely in usage across proteobacteria while others stay within a narrow range, and whether tRNA anticodon-loop modification genes relate to that variability. They use 1,484 complete RefSeq proteobacterial genomes (2018 snapshot, one per species). For each genome they compute codon usage as raw frequencies, averaged over all genes and over a 13-gene highly expressed set. They summarize variability per codon with the SD and the 90th–10th percentile spread. To find candidate genes, they run Roary/Scoary on 25 high-GC (> 67%) versus 25 low-GC (< 32%) genomes. The top hits (tsaB, tilS, gluQ) and several pathway partners (tsaC/C2, tsaD, tsaE, tgt, tusE, mnmA) are then screened across all genomes with RPSBlast against CDD motifs. Codon-usage and GC% distributions are compared between genomes with and without each gene (Wilcoxon–Mann–Whitney, Kruskal–Wallis/Dunn, threshold p < 0.00005). The main reported patterns are:

* Codon pairs split into "variable" and "low-variability" members (AAT/AAC, CGC/CGA, GGC/GGA).
* Absence of tsaB/tsaE is associated with shifts in ANN codon usage.
* gluQ and tgt presence goes with higher GAC and lower GAT usage.
* tusE presence goes with higher AAA usage and separates a bimodal AAA distribution.
* Genomes lacking tsaB and gluQ have lower GC% and smaller genomes.
* Low-variability codons show linear slopes near zero against GC%.

Accessions, codon tables, tRNA counts and Perl scripts are deposited in an institutional data repository with a DOI.

The dataset is useful and openly released, and the descriptive census of codon-usage spread is a reasonable resource. However, the two headline interpretations rest on analyses that lack the necessary null and confounder controls:

* **No compositional null for "low variability".** The variable/low-variability pairs the authors highlight match what a composition-only model predicts. Codons made entirely of A/T or entirely of G/C (AAT, CGC, GGC) respond steeply to genomic GC. Mixed-composition codons (AAC, CGA, AGG, GGA) respond weakly and non-monotonically, peaking at intermediate GC. Variability is also measured as a raw SD of frequencies, which scales with mean usage, so rarely used codons have small SDs by construction.
* **Gene–codon associations are not separated from shared causes.** The links between modification genes and codon usage are not separated from GC%, genome reduction (endosymbiont lifestyle) or phylogenetic non-independence. Every reported codon shift points the same way as a GC3 shift.

Both problems can be fixed by computational re-analysis of the existing data: a compositional null model, GC/GC3-conditioned and phylogenetically aware tests, and a scale-aware variability measure. The causal framing would also need to be toned down. No new data are required.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Some codons (e.g., CGA, AGG, AAC, GGA) are restricted to a narrow range of usage frequencies, a "previously unreported" property that cannot be explained by GC% or amino acid properties: Methodologically Flawed.**  
  Variability is measured as the SD or percentile spread of raw codon frequencies (Figure 2, Supplementary Figure 4). These scale with mean usage, so low-usage codons will show low variability. Neither a coefficient of variation nor a log-scale spread is reported. Under a simple model where codon frequency is proportional to the product of nucleotide frequencies at genomic GC = g:
  * AAT ∝ ((1−g)/2)³ changes about 15-fold between g = 0.25 and g = 0.70.
  * CGA ∝ (g/2)²(1−g)/2 changes about 3-fold and peaks near g ≈ 0.67.
  * AAC ∝ ((1−g)/2)²(g/2) peaks near g ≈ 0.33 and is nearly flat across the observed range.

  Each "variable" versus "low-variability" pair in Figure 1 and Section 2.5 is therefore what composition alone predicts. The Figure 5 linear slopes against GC% also cannot show independence from GC for codons whose expected response is hump-shaped. The statement in Section 2.6 that some codons are unaffected by GC% "even when presenting 2 or 3 G/C" needs the 3-G/C cases listed explicitly: a near-zero linear slope is the null expectation for 2-G/C codons.

* **The presence of tRNA modification genes (tsaB/tsaE, gluQ/tgt, tusE) is correlated with altered codon usage: Fragile.**  
  The associations are real in the raw data (Figure 3, Supplementary Figures 7–14), but they are confounded:
  * **GC%.** Figure 4 and Supplementary Figure 18 show that genomes lacking tsaB and gluQ have lower GC% and smaller genomes (mostly below about 2 Mbp; Supplementary Figure 17). The GAC-up/GAT-down shift with gluQ presence and the AAA-up/AAG-down shift with tusE presence are exactly the patterns expected from GC3 differences between groups.
  * **The ANN direction looks inconsistent.** Section 2.3 states that ANA/ANT codons are less frequent in genomes lacking tsaB/tsaE. Yet those genomes are reported to be lower in GC, which would predict more A/T-ending codons. This needs clarification or correction.
  * **Unmodeled covariates.** No test conditions on GC%, GC3, genome size or lifestyle.
  * **No phylogenetic control.** All 1,484 genomes are treated as independent draws in the Wilcoxon tests, although gene loss is clustered within reduced-genome lineages.
  * **AAA bimodality.** Separating the bimodal AAA distribution by tusE presence (Supplementary Figure 14) is not informative unless GC% alone fails to separate it equally well.

* **tRNA modifications play a key role in shaping codon usage and GC content ("strongly affected by the existence of enzymes", Section 2.5; Abstract): Overstated.**  
  * **Candidate-gene screen.** The screen used 50 genomes chosen at the GC extremes, which also had to "present extreme codon usage values for variable codons". That choice makes the GC/codon contrast partly circular, and the selection is not fully random as described in Methods 4.4.
  * **Gene clustering.** Roary at 40% identity across class-level distances is acknowledged to be unreliable (Section 2.3).
  * **Scoary statistic.** The reported p below 1e-10 is not identified as Scoary's naive Fisher p-value, its pairwise-comparison p-value, or a corrected value.
  * **Causality.** The Discussion itself lists reverse causation (GC pressure allowing gene loss) and a common cause (genome reduction) as equally viable. The Abstract and Section 2.5 nonetheless use causal language.

* **Presence/absence calls for tsaB and gluQ are reliable: Fragile.**  
  TsaB (YeaZ) is a paralog of the universal, essential TsaD, and GluQRS (YadB) is a paralog of GluRS. CDD motif hits can therefore pick up the essential paralogs. Presence calls are also motif-dependent: the authors use the motif "that allowed the highest number of matches" (Figure 3, Supplementary Table 5), which may be the one that cross-detects paralogs best. The tblastn checks for false negatives (Section 2.4, Methods 4.4) are helpful but cover only tilS and tsaB. False positives from paralog cross-detection are not checked.

* **Codon usage does not track tRNA gene copy number across proteobacteria: Moderately Supported.**  
  Supplementary Figure 24 supports this for the whole collection. The authors reasonably note that such correlations are expected mainly in fast-growing taxa. The analysis would be stronger if restricted to highly expressed genes in fast growers (e.g., by rRNA operon count or a growth-rate proxy) to show whether the known relationship appears in this dataset.

* **tRNA concentrations near saturation limit the benefit of more tRNA genes (Discussion): Fragile.**  
  The argument compares total tRNA (about 30 µM) with a single K_M (about 4.6 µM). It does not separate ternary-complex concentration from total tRNA or account for competition among cognate and near-cognate species. It should be presented as speculation.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Benchmark "low variability" against a compositional null model
* **WHY:** The low-variability set overlaps with mixed-composition and low-mean codons, which a composition-only model predicts to have small and non-monotonic responses to GC. Raw SD conflates mean usage with variability.
* **WHAT:** For each codon, report observed variability relative to the variability expected from position-specific nucleotide composition and amino acid usage.
* **HOW:** For each genome, compute expected codon frequencies from position-specific base composition (GC1/GC2/GC3, or the four nucleotide frequencies at each position), optionally conditioned on observed amino acid usage. Then:
  * Compare observed with expected SD, CV or log-ratio spread per codon (an observed/expected ratio replotted on the Figure 2 layout).
  * Replace the Figure 5 linear slopes with fits that allow non-monotonic responses (e.g., GC3 or GC3²), or with residuals from the null.
  * Report a scale-aware variability metric (CV, or the SD of log frequencies) next to the raw SD.

  Codons that remain constrained after this would support the paper's central claim.

#### 2. Condition gene–codon associations on GC, genome size and phylogeny
* **WHY:** Gene absence goes with low GC and small genomes. Without conditioning, the Figure 3/4 contrasts cannot distinguish an effect of the modification genes from a GC or genome-reduction effect.
* **WHAT:** Test whether gene presence predicts codon usage beyond what GC3 and genome size explain, accounting for shared ancestry.
* **HOW:**
  * Fit phylogenetic generalized least squares (or phylogenetic logistic regression with gene presence as the response) on the existing CVTree topology, with codon frequency ~ gene presence + GC3 + log(genome size).
  * Alternatively, use matched pairs of closely related genomes that differ in gene presence and compare within-pair codon shifts with within-pair GC3 shifts.
  * Report effect sizes with confidence intervals, not only threshold p-values.
  * Repeat the AAA bimodality split using GC% alone and with both GC% and tusE.

#### 3. Validate presence/absence calls against paralogs and alternative annotations
* **WHY:** TsaB/TsaD and GluQRS/GluRS are paralogous pairs, and choosing the motif with the most matches can inflate false positives.
* **WHAT:** Show that hits are orthologs of the target gene, not cross-hits to the essential paralog.
* **HOW:**
  * For each hit, run a reciprocal best-hit or phylogenetic placement check against curated TsaB/TsaD and GluQRS/GluRS reference sets.
  * Confirm that each "present" genome contains a separate, distinct TsaD and GluRS locus.
  * Cross-check calls against an orthology resource or HMM family assignment.
  * Report concordance across motifs, and re-run Figures 3–4 using consensus calls.

#### 4. Align the Abstract, Section 2.5 and the Discussion with correlational evidence
* **WHY:** The phrases "play a key role," "strongly affected by the existence of enzymes," and "evolution of GC content ... primarily driven by changes in the usage of a specific subset of codons" go beyond cross-sectional, unconditioned associations. The Discussion itself concedes reverse causation and common-cause alternatives.
* **WHAT:** Present the tRNA-modification link as a hypothesis-generating association that is confounded with genome reduction and GC%.
* **HOW:**
  * Replace causal verbs with "is associated with."
  * State in the Abstract that gene absence is concentrated in small, low-GC genomes.
  * Remove "previously unreported" unless it is supported against a compositional null and the prior literature on codon usage versus GC3.
  * Describe the 50-genome Scoary screen as exploratory. State that genomes were selected on extreme codon usage as well as GC, report the random seed and selection procedure, and specify which Scoary p-value is reported.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** Several internal inconsistencies make the results harder to follow.
* **WHAT & HOW:**
  * **Figure 1 caption.** "Asp codons AAT and AAC" should read Asn.
  * **Figure 5 caption.** It cites Supplementary Figure 17 for codon usage vs. GC% plots, but Section 2.6 cites Supplementary Figure 23, and Supplementary Figure 17 is described as genome size. Reconcile these.
  * **CGC labeling.** The Discussion lists "Asn AAC or Arg CGC" as low-variability codons, while Results (Sections 2.1, 2.5) classify CGC as variable and CGA as low-variability. Correct it.
  * **ANN direction.** Clarify the direction of the ANA/ANT shifts in tsaB/tsaE-absent genomes (Section 2.3) relative to their lower GC% (Figure 4).
  * **Methods 4.4.** "please compare Supplementary Figures 7 – 25" should point to the specific before/after figure pairs. "Did not greatly affect" should be backed by reported effect-size changes.
  * **Methods 4.2.** "RNA polymerase subunits alpha and beta (RpoB and RpoA)" has the subunit order reversed.
  * **Highly expressed gene set.**
    * Report the codon count per genome for the 13-gene set.
    * Recompute the highly-expressed versus genome-wide SD comparison (Supplementary Figure 5; e.g., the about 3.9-fold change for TGG and about 3.3-fold for AAG) after correcting for sampling variance, for example by bootstrapping genes.
    * Specify how the 71 genomes with missing highly expressed genes affect these estimates.
  * **Multiple testing.** State how p < 0.00005 was chosen, given the number of tests (codons × genes × motifs × gene sets), and whether it acts as a family-wise correction.
  * **Gene-level averaging.** Codon usage is averaged per gene and then per genome, which gives short genes equal weight. Report the pooled-codon alternative or justify the choice.
  * **CVTree.** Give the version and parameters.
  * **Typos.** "specie" should be "species"; "analyzes" (noun) should be "analyses"; "did not altered" should be "did not alter"; "phylogentic" should be "phylogenetic."

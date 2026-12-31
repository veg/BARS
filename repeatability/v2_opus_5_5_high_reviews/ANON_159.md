# Review of ANON_159

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.4 / 10.0** (Strong / Sound) | **Scientific Core Score:** **5.6 / 8.0**  
* **Score Breakdown:** Rigor: 2.4/3.5 | Claims: 1.7/2.5 | Biology: 1.5/2.0 | Reproducibility: 1.8/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The authors sequenced 48 biological replicates each of wild-type and Δsnf2 *S. cerevisiae* using a balanced block design: 7 lanes, 96 barcodes, ERCC spike-ins and 51-cycle single-end reads. Replicate-level QC, described in a companion paper, left 42 WT and 44 Δsnf2 "clean" replicates. They use these data to ask how many replicates are needed and which of 11 differential gene expression (DGE) tools perform best. Each tool's calls on the full clean dataset serve as its own "gold standard". Repeated subsamples of n_r = 2–40 replicates per condition (100 iterations; 30 for cuffdiff) are scored against that gold standard as TPR/FPR at four reference log₂FC thresholds (T ∈ {0, 0.3, 1, 2}). Tool convergence is examined by pvclust clustering of binary SDE vectors from the 11 tools and five classical tests. A WT-versus-WT split gives a true null for false-positive calibration (n_r = 3–20). Headline results: TPR of about 20–40% at n_r = 3, T = 0 for nine tools; TPR of at least about 85% for T = 2 at n_r = 3; more than 20 replicates needed for at least 85% TPR across all fold changes; high null false-positive fractions for DEGSeq (median of about 50%), NOISeq and SAMSeq. The raw reads are deposited in ENA (PRJEB5348) and the code is stated to be public.

The dataset is a lasting resource. The WT-vs-WT null test is the strongest part of the paper, because it measures false positives directly, without needing a ground truth. The main weakness is the tool-specific gold standard. Every subsample is drawn from the same replicates that define the reference, so concordance is inflated, especially at large n_r. "Truth" is defined as statistical significance at n ≈ 43, where 60–75% of all genes are called SDE (more than 80% for three tools). TPR is therefore power to detect arbitrarily small effects. FPR is estimated on a small negative set that contains truly changed genes. Cross-tool TPR comparisons are also not apples-to-apples, because the gold-standard denominators differ. In addition, the abstract conflates FPR with FDR. Its "nine tools / two tools" partition contradicts the null test, where SAMSeq also fails. Several numerical and labeling inconsistencies run between text, figures and methods. The ERCC spike-ins, which carry known mix 1/mix 2 ratios, go unused even though the Discussion says known fold changes are unavailable. All of this can be fixed by computational re-analysis of the existing data and by reframing the claims. No new sequencing is needed.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **With three replicates, most tools recover only 20–40% of SDE genes, rising to about 85% for genes changing more than fourfold: Moderately Supported.**  
  The trend with n_r and T is clear and consistent across tools (Fig. 2; Supplemental Figs. S2–S12). However, the absolute TPR values are defined against a reference in which 60–75% of the 7126 genes are SDE. Many of those genes change by tiny amounts that only reach significance at n ≈ 43, so the T = 0 TPR measures detectability of near-null effects rather than biologically meaningful DE. The subsample-versus-reference overlap (3 of 42 replicates at n_r = 3, but 40 of 42 at n_r = 40) biases TPR upward at high n_r. This inflates the slope of the "replicates needed" curves and the figure of more than 20 replicates.

* **Nine tools control their "FDR" at ≲5%, while the remaining two fail: Overstated / internally inconsistent.**  
  Equation 2 defines FPR = FP/(FP + TN), not FDR = FP/(FP + TP), so the abstract reports a different quantity from the one measured. The null test (Fig. 4) itself identifies three tools that perform poorly (DEGSeq, NOISeq and SAMSeq), with about 40% of SAMSeq iterations calling more than 5% of genes as FPs. About 10% of cuffdiff and PoissonSeq iterations also exceed 5%. This does not match a 9/2 split. In the Fig. 4 null test, the metric is the fraction of all genes called SDE. That is a per-gene false-positive proportion, not a realized FDR, and it should be named consistently.

* **edgeR (exact) and DESeq2 are best below 12 replicates and DESeq is best above 12: Fragile.**  
  The ranking for n < 12 rests on TPR against each tool's own gold standard. A tool whose gold standard is smaller or "easier" can score a higher TPR without being more sensitive in absolute terms. The figure caption concedes this, then asserts the results are "comparable across tools". The DESeq recommendation for n > 12 rests on "marginally better FPR", with no formal test of the difference. That marginal edge matches DESeq's known conservatism, which Fig. 2 also shows as lower TPR at low n_r. Fig. 4 shows baySeq and EBSeq doing as well as or better than DESeq in the null test, which the recommendation table does not reflect.

* **Clustering shows that the leading tools and classical tests converge on the true DE signal: Fragile.**  
  Agreement among methods applied to the same 86 samples shows shared sensitivity to the same data. It does not show correctness, and it does nothing to address normalization bias, which all count-based methods share. The cluster labels are inconsistent. The text discusses clusters 3 and 4, then contrasts cluster 2 with "Cluster 1". The Fig. 3 caption calls the convergent group "Cluster 1". The statement that the separation is "significant at the ∼3% level" misreads pvclust AU values: AU ≈ 3% means low support, not significance. It is not stated whether the classical tests were run on raw or normalized counts. Correlation distance on binary vectors dominated by 60–75% ones also has limited resolving power.

* **Fold-change thresholds of 0.1 ≤ T ≤ 0.5 are "optimal" for filtering: Overstated.**  
  The "transition" between two linear regimes of TPR vs. T (Fig. 1C) is described qualitatively and is not linked to any error-rate criterion. Filtering by observed fold change after testing does not control error rates. The DESeq2 lfcThreshold test, which the authors themselves mention (3470 to 1277 SDE genes at n_r = 10), is the statistically coherent alternative. Fig. 2 uses T ∈ {0, 0.5, 2}, which does not match the T ∈ {0, 0.3, 1, 2} grid in Methods.

* **The dataset represents a best-case scenario: Well Supported.**  
  Low within-condition variability (Pearson R > 0.97 for all pairs), a simple transcriptome and correlation-based removal of outlier replicates all point to an upper bound on performance, as the Discussion states. Two caveats should be stated more clearly: removing replicates by correlation lowers dispersion by design, and the normalization assumption is probably violated (see below).

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Remove Train/Test Overlap and Self-Reference from the Gold Standard
* **WHY:** Subsamples share replicates with the full-data reference, increasingly so as n_r grows. This inflates TPR and deflates FPR, so the n_r needed for a given TPR is biased. Tool-specific references with different sizes also make cross-tool TPR comparisons uninterpretable.
* **WHAT:** Use a held-out design. Split the replicates into disjoint test and reference halves (about 21 per condition each). Define the reference on one half and evaluate subsamples (n_r ≤ about 20) from the other. Also report results against a common, tool-independent reference, for example a consensus of the convergent cluster or the classical-test consensus.
* **HOW:** Repeat the split over random partitions and report the mean and SD across partitions. Present TPR/FPR curves for the self-reference, the held-out self-reference and the common reference side by side for Figs. 1 and 2.

#### 2. Use the ERCC Spike-Ins as Ground Truth and Address Normalization
* **WHY:** The Discussion states that true fold changes are unknown. Yet ERCC mix 1 and mix 2, assigned to Δsnf2 and WT respectively, contain subgroups with designed ratios of 4:1, 1:1, 0.67:1 and 1:2. These provide labeled true positives and true negatives. Separately, 60–75% of genes are called SDE for a global chromatin remodeler mutant. That violates the "most genes unchanged" assumption the Methods acknowledge underlies every default normalization.
* **WHAT:** Report TPR/FPR for each tool on the ERCC transcripts as a function of n_r. Quantify how sensitive the gold-standard SDE set is to normalization: compare default normalization, spike-in normalization and a no-change-set normalization.
* **HOW:** Count the ERCC features with htseq-count against the ERCC reference. Rerun the subsampling pipeline on the ERCC count matrix. Report the overlap (Jaccard) of SDE sets under alternative size factors for the n ≈ 43 runs.

#### 3. Correct the FPR/FDR Terminology and Realign the Tool Partition
* **WHY:** The abstract's "control their false discovery rate" claim and its 9/2 split are not what Eq. 2 or Fig. 4 show.
* **WHAT:** Report realized FDR, FP/(FP + TP), alongside FPR in Fig. 2. Rename the Fig. 4 metric "false-positive fraction of all genes". Revise the abstract and Table 2 to list SAMSeq (and, conditionally, cuffdiff and PoissonSeq) among the tools with inadequate null calibration.
* **HOW:** All counts already sit in the sqlite database. Compute FDR per iteration and summarize as for TPR. For the null test, also report the proportion of iterations with at least one SDE call (a FWER-type summary) and the p-value histograms, to check for uniformity.

#### 4. Temper Recommendations and Formalize Threshold Guidance
* **WHY:** The "six replicates", "12 replicates", "DESeq above 12" and "0.1 ≤ T ≤ 0.5" recommendations are not derived from a stated decision criterion. Several rest on marginal, untested differences.
* **WHAT:** State the criterion explicitly, for example the smallest n_r giving TPR ≥ 85% at FDR ≤ 5% against a held-out reference. Give intervals for the n_r required. Replace post hoc fold-change filtering advice with recommendations based on null hypotheses that include a fold-change threshold (DESeq2 lfcThreshold, edgeR glmTreat).
* **HOW:** Bootstrap the n_r at which the TPR curve crosses the target and report percentile intervals per tool. Run the lfcThreshold analysis across n_r and T, not just the single n_r = 10 example.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Inconsistencies between the text, the figures and the Methods undermine confidence in the benchmark.
* **WHAT & HOW:**
  * Results ("mean log₂FC and median adjusted P-value across iterations was considered representative") conflict with Methods (TP/FP computed per iteration and then averaged). State which was used for each figure.
  * The T grid differs between Methods/Fig. 1 ({0, 0.3, 1, 2}) and Fig. 2 ({0, 0.5, 2}).
  * The Discussion states "for all the tools the FPR is approximately constant regardless of fold-change threshold", but the Fig. 2 caption says cuffdiff FPR increases with T. Reconcile.
  * Fig. 3 cluster numbering differs between the text (clusters 2/3/4 vs. "Cluster 1") and the caption. Correct the interpretation of the AU value of about 3%.
  * The "bootstrap" is actually subsampling without replacement. At n_r = 40 of 42, iterations are nearly identical, so the reported SDs understate uncertainty. The gold standard's own sampling variability is never propagated. Rename the procedure and add a note.
  * Eq. 6 combines an unpooled delta-method variance with n₁ + n₂ − 2 degrees of freedom. Justify this choice or use Welch–Satterthwaite df.
  * Permutation and bootstrap tests: report B and use (#{…} + 1)/(B + 1) to avoid p = 0 before the BH correction.
  * State whether the classical tests used raw or normalized counts.
  * OD600 0.7–0.8 in 15 mL corresponds to roughly 10⁸ cells, not "approximately 10⁶". Check this.
  * Citations: bowtie2 is cited to a 2009 review rather than its primary paper, and TopHat2 is cited to the original TopHat paper. Correct both.
  * Format the ReCount correlations as R̄ ± SD (e.g., 0.86 ± 0.09) rather than "0.86 − 0.09 + 0.09".
  * The "21 individual clones of two laboratory strains of mouse" phrasing is inaccurate for inbred individuals, and three references are attached to "two studies". Revise.
  * State that --max-multihits 1 discards multimapping reads and estimate how many genes this affects.
  * Mix 1 was assigned only to Δsnf2 and mix 2 only to WT, so spike-in mix is fully confounded with condition. Note this in the design section.

# Review of ANON_109

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.6 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **5.1 / 8.0**  
* **Score Breakdown:** Rigor: 2.2/3.5 | Claims: 1.5/2.5 | Biology: 1.4/2.0 | Reproducibility: 1.5/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks whether more protein-coding genes have experienced positive selection on the human lineage than on the chimpanzee lineage since the two split. The authors built human–chimp–macaque ortholog trios from public genome annotations (reciprocal best BLASTP hits, CLUSTALW alignment). They removed alignments shorter than 100 codons and alignments with more than 10% lineage-specific changes. They then filtered chimp codons at three base-quality cutoffs (Q0, Q10, Q20), leaving 13,888 genes at Q20. On each terminal lineage they ran the "improved" branch-site likelihood-ratio test (test 2) in PAML. At nominal P < 0.05 they found 154 human and 233 chimp PSGs. After Bonferroni correction the counts are 2 and 21, and at 5% FDR they are 2 and 59. Meanwhile, the genome-wide ω from parsimony counts is higher in humans (0.259 vs 0.245). The authors attribute both patterns to a smaller long-term human Nₑ. Secondary analyses cover PANTHER functional categories (randomization test), tissue expression, OMIM disease association, location on rearranged chromosomes, and recombination rate. Input data are public (genome assemblies, quality files, expression atlas, OMIM) and the test uses published, versioned software. PSG lists and simulations are said to be in the SI, but no analysis pipeline is released.

The study design is careful for its question. The authors use a closer outgroup, filter chimp bases by quality, calibrate the cutoff with the synonymous ratio r, simulate the test's false-positive rate in a matched setting, apply multiple-testing correction, and re-test the chimp PSGs on an independent 6× assembly. That makes it a useful first genome-wide comparison of the two lineages. However, the headline asymmetry is sensitive to chimp sequence quality in ways the manuscript does not resolve:
- Moving from Q20 to Q10 raises chimp synonymous changes by about 3.5% (r from 0.985 to 1.020) but nearly doubles chimp PSGs (233 to 424). Human PSGs barely change (154 to 165).
- At 5% FDR the ratio is 59 vs 2. That is more extreme than any plausible Nₑ effect and fits better with a lineage-specific artifact concentrated in a few genes.
- Two alternatives that predict the same direction are not tested. GC-biased gene conversion is expected to be stronger in the larger-Nₑ chimp lineage, and annotation and alignment errors from projected chimp gene models would also add chimp-specific changes.
- The Nₑ explanation is an interpretation of two data points (two lineages), not a test.
- The disease-gene association rests on marginal P values (0.049, 0.044) with no control for gene length or substitution count.

Most of these problems can be fixed by re-analysing the existing data: per-gene artifact diagnostics, W→S/S→W partitioning, a symmetric 6× re-analysis, covariate-matched permutations, and estimating the fraction of true positives rather than counting nominal hits. Combined with reframing the "refute" and "demonstrates" language, this needs no new data.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **The chimp lineage has more detectable PSGs than the human lineage (233 vs 154 at nominal P < 0.05; 212 vs 154 with the 6× assembly): Moderately Supported.**  
  The direction holds across Q20, Q10, the 6× re-test and both multiple-testing corrections. The paired comparison is robust as arithmetic: McNemar on the 226 chimp-only vs 147 human-only genes gives χ² ≈ 16.7. Total synonymous counts are nearly equal (29,644 vs 30,083), which argues against a gross power asymmetry. The size of the excess is not stable, though: +51% at Q20, +157% at Q10, +38% with 6×, and 29.5× at FDR 5%. That instability is the signature of an artifact acting on a small subset of chimp genes. The 6× check is one-sided: only chimp PSGs were re-tested, and 21 of 233 (9%) were lost. The nominal counts are also not counts of true PSGs. 154 of 13,888 is about 1.1%, well below the 5% nominal level, which shows the test is very conservative for most genes. Each lineage's count therefore mixes true positives with an unknown, possibly lineage-dependent, number of false positives.

* **Weaker selection efficacy from a smaller human Nₑ explains both fewer human PSGs and a higher human ω: Overstated.**  
  The higher human ω for non-PSGs (0.252 vs 0.238) is consistent with relaxed constraint. But the Discussion says the study "demonstrates the impact of population size on positive selection at the genomic scale", and that does not follow from comparing two lineages. Several confounders are not addressed:
  - The human Nₑ reduction cited covers only the last 1–2 Myr of a 6–7 Myr branch.
  - Generation-time differences are not discussed.
  - GC-biased gene conversion scales with Nₑ, would be stronger in chimps, and can cause spurious branch-site positives.

  The supporting macaque-branch argument (0.294 ± 0.007 for human PSGs vs 0.278 ± 0.005 for chimp PSGs, "P < 0.05") gives z ≈ 0.016/0.0086 ≈ 1.86 under a normal approximation. That is one-sided P ≈ 0.03 and two-sided P ≈ 0.06, and the sidedness is not stated. The result also has an opposite reading: higher background ω could mean human PSGs are enriched for relaxed-constraint genes that pass the test more easily. The recombination result (chimp P = 0.041, human P = 0.32) is offered as support for selection efficacy, but it is equally what gBGC-driven false positives would produce.

* **The results "refute" the view that more Darwinian selection underlies human origins, and PSG functions do not match the assumed adaptations: Overstated.**  
  The test only finds completed, episodic amino-acid sweeps in about 14,000 strict one-to-one orthologs. It excludes duplicated gene families, regulatory change, incomplete sweeps, polygenic adaptation, and the 161 alignments removed for having more than 10% lineage-specific changes, which is where fast-evolving genes would sit. Counting genes also does not measure phenotypic impact. The functional differences are significant by randomization (P = 0.84% and 0.26%, Fig. 1). The step from "the top PANTHER categories are not neurogenesis" to "how little is known about which traits are adaptive" is interpretation, and the Implications section concedes it assumes equal power across biological processes.

* **Human PSGs are enriched for Mendelian disease genes (15/154 vs 832/13,734, P = 0.049): Fragile.**  
  The P values (0.049, and 0.044 for human vs chimp PSGs) are marginal and not corrected across the hypothesis tests in this section, and the sidedness of the Fisher tests is not stated. OMIM disease genes tend to be longer, more highly expressed and better annotated. Gene length and substitution count also drive branch-site power, so length confounding could produce the association by itself. The chimp non-result (P = 0.23) is read as confirming a prediction, which treats non-rejection as evidence. Table 2 also has an internal inconsistency: the disease-gene totals differ between the human (15 + 832 = 847) and chimp (11 + 838 = 849) partitions of the same 13,888 genes.

* **No support for the chromosomal speciation or brain-gene acceleration hypotheses: Moderately Supported as a null finding, with limited power.**  
  The rearranged-chromosome test gives P = 0.10 and 0.055 in the direction opposite to the prediction, so a strong positive effect is unlikely. However, the hypothesis concerns genes inside or near the rearranged (inverted) segments where recombination is suppressed, not whole chromosomes, and classifying entire chromosomes dilutes any signal. For the brain test (14/127 vs 13/195 PSGs, P = 0.19), no power calculation is given to show what effect size could have been detected.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Stress-Test Chimp PSG Calls Against Sequence, Annotation, and Alignment Artifacts
* **WHY:** The chimp PSG count nearly doubles between Q20 and Q10 while synonymous counts change by only about 3.5%. A few low-quality or misaligned regions are therefore enough to produce PSG calls, and Q20 still allows per-base error rates up to 1%. Chimp and macaque gene models are automated predictions, while the human ones are curated, so exon-boundary mispredictions are another source of clustered, lineage-specific changes that falls unevenly on the two lineages. The FDR-level ratio of 59 vs 2 is where an artifact would show most clearly.
* **WHAT:** Per-gene artifact diagnostics for the 21 Bonferroni and 59 FDR chimp PSGs, a symmetric 6× re-analysis, and a breakdown of the 161 genes removed by the >10% filter by lineage.
* **HOW:**
  - Report the chimp base-quality distribution at the codons carrying chimp nonsynonymous changes in PSGs vs non-PSGs.
  - Test whether those changes cluster (for example within 10–20 codons or near exon boundaries).
  - Re-run the full 13,888-gene test, not just the 233 chimp PSGs, on the 6× assembly for both lineages, and report gains as well as losses.
  - Report PSG counts across a range of cutoffs (Q15, Q20, Q25, Q30) to show whether the human/chimp ratio settles.
  - Where independent chimp sequence exists for any FDR-significant gene, check the lineage-specific nonsynonymous sites against it.

#### 2. Test GC-Biased Gene Conversion and Relaxed Constraint as Competing Explanations
* **WHY:** gBGC can produce clusters of W→S nonsynonymous changes that the branch-site test reads as positive selection. Its strength scales with Nₑ, so it predicts more chimp PSGs and a recombination association in chimps, the same outcome as the Nₑ-efficacy explanation. Relaxed constraint likewise changes which genes cross the significance threshold.
* **WHAT:** Partition lineage-specific substitutions in PSGs by W→S, S→W and GC-neutral classes, and see whether the chimp excess survives without the W→S class.
* **HOW:**
  - Compute the W→S fraction of nonsynonymous and synonymous changes for human PSGs, chimp PSGs and non-PSGs.
  - Re-run the branch-site test after masking W→S changes, or test whether PSG status is predicted by local GC content and recombination rate in a logistic regression with lineage as a factor.
  - Report the macaque-branch ω comparison with an explicit test and stated sidedness. Discuss the relaxed-constraint reading alongside the weaker-selection reading.

#### 3. Estimate True-Positive Fractions Rather Than Comparing Nominal Counts
* **WHY:** 154 hits out of 13,888 tests is far below the nominal 5%, so the test is very conservative for most genes and the nominal lists mix true and false positives in unknown, possibly different, proportions. "51% more PSGs" therefore does not equal "51% more positively selected genes." The SI simulations show the false-positive rate can exceed nominal under extreme conditions, but they are not tied to the sparse-data regime that dominates here: on average about 2 synonymous and 1.3 nonsynonymous changes per gene per lineage.
* **WHAT:** Lineage-specific estimates of the number of true alternatives, plus false-positive rates calibrated for each gene.
* **HOW:**
  - Report the full p-value distribution for each lineage, including the point mass from LRT = 0.
  - Estimate π₁ from the continuous part, with the point mass handled explicitly.
  - For the FDR-significant genes, run a parametric bootstrap under the fitted null model for each gene (for example 1,000 replicates) to get empirical P values.
  - Stratify the main comparison by the number of lineage-specific substitutions so power is matched between lineages.

#### 4. Control Confounders in the Secondary Association Tests and Reframe Claims
* **WHY:** Disease-gene status, tissue specificity and recombination rate all correlate with gene length, GC content and expression, which also set branch-site power. Unmatched random draws (for example 152 genes drawn from 13,714 for recombination) do not account for this. Several conclusions also go beyond the tests: "refute", "demonstrates the impact of population size", and "more adaptive genetic changes during chimp evolution".
* **WHAT:** Covariate-matched permutation tests, explicit multiple-testing control across the hypothesis tests, and narrower claims.
* **HOW:**
  - Redo the OMIM, tissue and recombination tests with null sets matched on alignment length and number of substitutions (for example sampling within length and substitution deciles), and state test sidedness.
  - For chromosomal speciation, classify genes by position inside vs outside the inverted segments rather than by whole chromosome.
  - Replace "refute" with wording limited to "completed amino-acid sweeps detectable by the branch-site test in one-to-one orthologs".
  - Present the Nₑ account as one hypothesis consistent with the data, alongside gBGC and lineage-specific artifacts.
  - Treat the non-significant chimp disease result and the chromosomal result as uninformative unless a power calculation shows otherwise.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Small numerical inconsistencies and missing definitions make it harder to check the headline counts.
* **WHAT & HOW:**
  - Q10 gene count: 13,924 in the Results vs 13,925 in the Methods. Reconcile.
  - Table 2: disease-gene totals are 847 (human partition) vs 849 (chimp partition) for the same gene set. Correct them, or explain if the partitions use different gene subsets.
  - Methods, PANTHER statistic: the equation defining χ² is missing from the provided text. Restate it, including how genes belonging to several groups are counted.
  - Nei–Gojobori sites: N + S = 17,998,449, compared with the stated alignment length of 17,995,887 nt. Explain the small difference (for example stop-codon handling).
  - Say how the SEs on mean ω (± 0.002) and on r (± 0.008) were obtained (bootstrap over genes or codons?). State the test behind "P < 10⁻⁴" for the ω comparisons and the sidedness of every Fisher and binomial test.
  - Tissue paragraph: the CNS counts "human (8) … chimp (14)" are formatted like citation numbers, and "On the contrary" misdescribes a non-significant result (8/127 vs 14/195). Reword.
  - The list of rearranged chromosomes is likewise formatted like citations. Fix the formatting.
  - Table 1: drop the meaningless P column entry for "No. of genes analyzed". Add a 6× row (212 vs 154, P = 0.002) for completeness.
  - Shared PSGs (7 observed vs 2.6 expected): genes prone to false positives would also be flagged on both lineages. Report whether the seven share features such as high background ω, short length or high GC, before reading them as common selective targets.
  - Release the ortholog-assembly, quality-filtering and parsimony-counting scripts, with the per-gene LRT statistics for both lineages.

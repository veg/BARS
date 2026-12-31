# Review of ANON_77

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **3.2 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **2.1 / 8.0**  
* **Score Breakdown:** Rigor: 0.8/3.5 | Claims: 0.6/2.5 | Biology: 0.7/2.0 | Reproducibility: 1.1/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript re-analyzes a public microarray dataset (GEO GSE20291, Affymetrix HG-U133A, putamen tissue from 15 Parkinson's disease patients and 15 controls). The authors want to find striatal gene-expression changes that might be compensatory responses to dopamine loss. After RMA preprocessing to 12,688 genes, they used unadjusted two-sample Student's t-tests at p < 0.05 to call 715 differentially expressed genes (268 up, 447 down). They then ran DAVID GO/KEGG enrichment (225 GO terms; six KEGG pathways at adjusted p < 0.1). From the neuron-related GO terms they picked 40 genes and placed them in an HPRD protein-interaction network (7,670 genes, 31,041 edges). They ranked hub genes by degree and ran CFinder clique percolation at k = 3, which gave 5 modules. The raw data are public. No code, DEG list, fold changes, per-term gene lists, or software/database versions are provided.

The dataset is a reasonable choice and the workflow is standard. However, the primary analysis does not give a credible DEG set. Testing 12,688 genes at an unadjusted α = 0.05 is expected to produce about 634 false positives under the global null. The 715 genes reported are only about 80 more than that, so the implied false discovery proportion is roughly 85–90%. Every later step (enrichment, choosing 40 neuron genes, hub ranking, the module) inherits this problem. The hub ranking adds a second one: it uses global HPRD degree, which reflects how much each protein has been studied, not anything specific to PD. The mechanistic conclusion about growth of intrinsic striatal TH interneurons is never tested and cannot be resolved from bulk tissue. The abstract's conclusion also contradicts the Discussion's own reasoning about CaMKII. Most of this can be fixed by computational re-analysis with existing data: a moderated, FDR-controlled DE test, covariate adjustment, an array-specific enrichment background, network nulls that account for degree bias, and replication in independent putamen datasets. The mechanistic conclusions should then be cut back sharply.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **715 genes (268 up, 447 down) are differentially expressed in PD putamen: Methodologically Flawed.**  
  Methods ("Identification of DEGs") apply Student's t-test at p < 0.05 with no multiple-testing correction across 12,688 genes. The expected number of null rejections (12,688 × 0.05 ≈ 634) is close to the 715 observed. No fold-change threshold, q-values, or moderated variance estimates are reported, even though n = 15 per group is small. The equal-variance assumption is not checked. The rationale given ("Because the DEGs have more relationship with the development of disease, Student's t-test was used") does not justify the method. The ages, sex, PMI, and pH are said to be matched, but the analysis adjusts for none of them. RNA integrity, medication (chronic levodopa exposure), and disease stage are not discussed. The skew toward down-regulation (447 vs 268) could reflect cell-composition shifts in diseased tissue rather than transcriptional regulation. The text also gives 30 samples in one place and 35 in another.

* **DEGs are enriched for neuron development/morphogenesis GO terms and for Gap junction, Calcium signaling, and related KEGG pathways: Fragile.**  
  The very small GO p-values in Table 1 (e.g., GO:0032990, p = 9.58E-09) suggest the DEG list contains some non-random signal. Even so, the enrichment is run on a list that is mostly false positives. The background set is not stated (whole genome vs the 12,688 genes on the array), and a genome background inflates enrichment for brain-expressed genes in brain tissue. In Table 2, only two of the six KEGG pathways have adjusted p < 0.05. The Phosphatidylinositol row is internally inconsistent: its raw p = 0.002342 is the largest of the six, yet it is ranked third with adjusted p = 0.0595, smaller than LTP (raw p = 0.001217, adjusted 0.0617). Back-calculating BH with about 154 tested pathways suggests the raw value was mis-transcribed. The Methods describe BH correction applied on top of an "adjusted" EASE p-value, which is ambiguous. Per-term gene lists are not given, so readers cannot tell whether Calcium signaling, LTP, Alzheimer's disease, and GnRH signaling are driven by the same few shared genes (PKC, PLC, calmodulin, IP3R). The "father-and-son relationship" between neuron and morphogenesis terms is built into the GO hierarchy. It is not a finding, and it does not support the inference that "neurons dysfunction may affect their morphogenesis."

* **PRKCA, CDC42, and BCL2 are hub/module genes that "may play critical roles" in striatal neuron growth: Overstated.**  
  The degrees reported (PRKCA 166, RXRA 81, CDC42 70, BCL2 69, …) are global HPRD degrees. They largely reflect literature attention and are not conditioned on PD. The 40 input genes were selected post hoc by keeping neuron-related GO terms, including extra terms admitted at a looser p < 0.1. That makes the network analysis partly circular. There is no degree-preserving randomization or comparison to random 40-gene sets, so hub status has not been shown to be unusual. Only one of five CFinder modules is shown, and only at k = 3, with no sensitivity analysis over k. That module contains just 3 DEGs; the other nodes are non-DE interactors. The claim that these genes share "the same apoptosis or cell cycle function" is not tested. The Methods also contradict each other: HPRD is described as experimentally derived, but the edges are described as including "computational prediction methods."

* **Changes in OPHN1, PAX6, connexin 43, CaMKII, PRKCA, CDC42, and BCL2 promote intrinsic striatal TH interneuron growth and inhibit apoptosis, reducing functional excitatory synapses: Methodologically Flawed.**  
  No cell-type deconvolution, TH-interneuron markers, or functional data are analyzed. Bulk putamen arrays cannot resolve this rare interneuron population. Connexin 43 appears in the Conclusion but is never shown in the Results to be a DEG. For no gene are fold changes or p-values reported. The Discussion argues that CaMKII down-regulation reduces functional excitatory synapses and that CaMKII was up-regulated "as expected." The abstract conclusion, however, says the changes "reduce the functional excitatory synapses," which reverses that logic. The Bcl-2/IP3R sentence has the apoptosis and survival roles inverted. The statement that "lower Cdc42 may promote phagocytosis of degenerating dopaminergic neurons" does not follow from striatal expression data. Concordance with prior BCL2 reports is described as "confirmed in our study," but it rests on a single uncorrected t-test.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Re-derive the DEG Set with FDR Control and Covariate Adjustment
* **WHY:** At unadjusted p < 0.05 over 12,688 genes, the 715-gene list is statistically hard to tell apart from the null expectation of about 634 false positives. All later analyses depend on this list.
* **WHAT:** Use a moderated linear model with BH (or q-value) control. Report FDR-significant genes, log₂ fold changes, and a volcano plot. Add a sensitivity analysis on available covariates.
* **HOW:** Fit `limma` (`lmFit`/`eBayes`) on the RMA matrix with design `~ disease + age + sex + PMI + pH`, plus RIN if available from the deposited metadata. Report genes at FDR ≤ 0.05 and ≤ 0.10. Estimate π₀ (e.g., Storey's method) to show how much true signal exists. Fix the 30 vs 35 sample discrepancy and supply the full ranked table as a supplement.

#### 2. Calibrate Enrichment and Network Results Against Appropriate Nulls
* **WHY:** A genome-wide enrichment background inflates neuron-term enrichment in brain tissue. Global HPRD degree reflects study bias, not PD relevance. Hub and module claims therefore have no null reference.
* **WHAT:** Use the array-specific background, rank-based enrichment, and degree-aware network nulls.
* **HOW:** Rerun DAVID (or `clusterProfiler`) with the 12,688 array genes as the universe. Add a threshold-free GSEA on the moderated t-statistics and report the leading-edge genes for each pathway. For the PPI, compare each hub's within-DEG-subnetwork degree with 1,000 degree-preserving rewired networks, or with random gene sets matched on HPRD degree. Report CFinder modules for k = 3–6 and show all modules, not just the largest.

#### 3. Address Confounding by Medication, Cell Composition, and Selection
* **WHY:** End-stage PD putamen differs from controls in dopaminergic terminal loss, glial activation, and chronic levodopa exposure. Any of these can produce DE and pathway signals without a "compensatory response." Choosing 40 neuron genes after viewing the GO results is post hoc.
* **WHAT:** Estimate cell-type proportions, examine treatment effects where possible, and pre-specify which gene sets go into the network.
* **HOW:** Apply a reference-based deconvolution (e.g., with published human brain single-cell or marker panels) and include the estimated neuron, astrocyte, and microglia fractions as covariates. Discuss levodopa/dyskinesia status from the original cohort description. Run the PPI on the full FDR-controlled DEG set, or on a pre-registered gene set, instead of the GO-filtered subset.

#### 4. Replicate and Align Claims with Evidence
* **WHY:** The title-level and abstract conclusions about TH interneuron growth and synapse reduction come from a single cohort, are untested, and contradict the Discussion's CaMKII logic.
* **WHAT:** Validate the key genes in independent putamen/striatum datasets. Reframe the conclusions as hypotheses.
* **HOW:** Test PRKCA, CDC42, BCL2, PAX6, OPHN1, and CAMK2 isoforms in other public PD striatal/putamen expression datasets, either with a meta-analysis (e.g., random-effects on standardized effect sizes) or by reporting direction concordance. Revise the abstract conclusion to something like: "Putamen expression changes in PD are enriched for neuronal morphogenesis and calcium-signaling genes; whether these reflect compensatory responses, cell loss, or treatment effects requires cell-resolved validation." Remove "confirmed" for BCL2, and drop connexin 43 unless it is shown to be DE.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Inconsistencies between text and tables, and between sections, reduce confidence in the analysis.
* **WHAT & HOW:**
  * Methods, Source of data: "quartile data normalization" should be "quantile normalization." Reconcile "30 samples" with "35 samples." Clarify "deleting the Entrez Genes with the same probe." Clarify the ethics attribution: the samples come from a previously published GEO cohort, so the approving committee should be the original study's.
  * Methods, Functional enrichment: state DAVID version, background universe, and whether the 0.1 cutoff applies to EASE or BH-adjusted p. Remove the wording about "further" BH adjustment if only one correction was applied.
  * Table 2: correct the Phosphatidylinositol raw p-value (0.002342 does not fit its rank or its adjusted value) and order rows consistently.
  * Results, GO section: state whether the "p-value < 0.1" used to add four more neuron terms is raw or adjusted.
  * Methods, PPI: give the HPRD release. Reconcile "experimentally derived" with "computational prediction methods." Give Cytoscape and CFinder versions.
  * Results, hub genes: label degrees as global HPRD degree vs subnetwork degree. Give DE direction and fold change for each hub.
  * Discussion: fix the misplaced citation in "In our analysis, Cdc42 is downregulated [42-44]." Correct the inverted Bcl-2/IP3R apoptosis/survival sentence. Fix typos ("interneuronsas," "inhibitIP3," "Total715").
  * Abstract: fix "PD is affecting 5 million people" and make the conclusion consistent with the Discussion's CaMKII argument.

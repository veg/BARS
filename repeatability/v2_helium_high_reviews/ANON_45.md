# Review of ANON_45

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **3.3 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **2.3 / 8.0**  
* **Score Breakdown:** Rigor: 1.0/3.5 | Claims: 0.6/2.5 | Biology: 0.7/2.0 | Reproducibility: 1.0/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

`ANON_45` applies median-joining phylogenetic networks and a Steiner tree algorithm (`Network 5011CS`) to 160 human SARS-CoV-2 genomes downloaded from GISAID as of 4 March 2020 (selected from 244 available human sequences, alongside 9 discarded Chinese pangolin genomes and 1 bat outgroup genome, BatCoVRaTG13, reported at 96.2% similarity to human SARS-CoV-2). Sequences were aligned to the 29,903-nt Wuhan 1 reference genome and truncated to positions 56 to 29,797 (29,742 nt inclusive), yielding 100 distinct human haplotypes (101 including the bat outgroup). Using parameter settings `epsilon = 0` and an exploratory run at `epsilon = 10`, the authors report 288 most-parsimonious trees of length 229 mutations, define three central clusters (A, B, and C) rooted at A via BatCoVRaTG13, and attribute reticulations mainly to recurrent mutations at `np11083`. The raw sequences are referenced under GISAID's free-registration controlled-access repository, which merits full data-availability credit, while the closed-source shareware program and network files are pointed to on the Fluxus Technology website. Note that the supplied manuscript text consists only of the Abstract/Significance, Materials and Methods, Data Availability, an empty Supplementary Material heading, and the Fig. 1 caption; no Results section, Discussion, figure image, Dataset S1 tables, or reference list are included in the packet, so claims referring to unprovided tables or case histories cannot be independently inspected.

The dataset snapshot itself is authentic and internal taxon counts are consistent (`254 = 244 + 9 + 1`; `161 = 160 + 1`; `101 = 100 + 1`), making an exploratory haplotype network potentially usable as a descriptive visualization of early viral diversity. However, as an evolutionary, epidemiological, and causal analysis, the manuscript has major methodological defects: it relies on unweighted parsimony without a substitution or clock model, provides zero uncertainty quantification across 288 equally most-parsimonious trees, omits sequence quality-control and alignment details, leaves a glaring numerical discrepancy between the bat outgroup's 96.2% similarity (~1,130 expected substitutions over 29,742 nt) and the reported 229-mutation tree length, and stretches an opportunistically sampled 160-genome snapshot into unsupported claims about host selection, immunological or environmental resistance, and contact tracing. Addressing these issues requires substantial computational re-analysis (probabilistic phylogenetics, explicit QC, rooting sensitivity, and sampling-bias controls) and major reframing of the headline claims rather than new data collection.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Median-joining networks are "the method of choice" for SARS-CoV-2 evolutionary reconstruction and ancestral inference: Overstated.**  
  The justification rests on citation volume ("around 10,000 phylogenetic studies") in human population genetics and ecology rather than comparative validation on rapidly evolving RNA viruses. No benchmark against standard maximum-likelihood or Bayesian time-scaled phylogenetic methods is described in Materials and Methods, and median-joining parsimony ignores differential substitution rates, branch lengths, and tip sampling dates (which are plotted only post hoc in Network Publisher).

* **Genomes are "under evolutionary selection in their human hosts" with parallel evolution: Fragile / Unsupported.**  
  No selection test (for example, codon-based `dN/dS` or branch/site models), reading-frame analysis, or formal test distinguishing recurrent mutation from sequencing error, co-infection, or recombination is described in Materials and Methods. Attributing the reticulations at `np11083` to recurrent biological mutation rather than technical error or homopolymer/low-complexity artifacts is similarly untested.

* **Node A is the ancestral human root among three central variants (A, B, and C) defined by amino acid changes: Methodologically Flawed.**  
  Rooting a shallow outbreak phylogeny with a single divergent outgroup (BatCoVRaTG13 at 96.2% similarity, or ~3.8% divergence across 29,742 nt, implying roughly 1,130 nucleotide substitutions) exposes the root placement to long-branch attraction, multiple hits, and substitution-model misspecification. No alternative outgroups, midpoint/tip-dated rooting, bootstrap support, or topology tests across the 288 most-parsimonious trees are reported. Furthermore, the manuscript states a tree length of 229 mutations for all 161 taxa while Fig. 1 states each notch represents a mutated nucleotide position, leaving an unexplained deficit of ~900 mutations on the outgroup branch (unless singletons or the outgroup were excluded without documentation). Finally, the specific amino acid changes distinguishing A, B, and C are absent from the supplied text.

* **Ancestral type B failed to spread outside East Asia without mutating, "pointing to founder effects or immunological or environmental resistance against this type outside Asia": Overstated.**  
  With only 160 human genomes globally as of 4 March 2020 (and 84 of 244 available human sequences, or 34.4%, discarded under unspecified completeness criteria), early regional haplotype frequencies are heavily shaped by travel-based testing, clinical ascertainment, and uneven sequencing capacity. Invoking immunological or environmental resistance without statistical testing, demographic denominators, geographic subsampling, host-genetic/climate data, or a neutral founder/drift null model is biologically unsubstantiated. Treating absence in a sparse 160-genome sample as absence of unmutated transmission conflates low sampling coverage with biological barrier.

* **The network "faithfully traces routes of infections" and can identify undocumented COVID-19 sources for quarantine: Overstated / Methodologically Flawed.**  
  Sample collection dates are excluded from network inference and overlaid only as visual labels afterward, so the network cannot infer transmission directionality, timing, or unsampled intermediates. With 160 genomes comprising 100 distinct sequences worldwide, identical haplotypes can reflect shared ancestry or undetected transmission chains rather than direct linkage. No quantitative validation metrics (accuracy, false-positive linkage rate, or comparison to epidemiological ground truth) appear in the supplied text.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Replace or Benchmark Unweighted Parsimony with Model-Based, Tip-Dated Phylogenetics
* **WHY:** Unweighted median-joining parsimony ignores SARS-CoV-2 substitution biases, site-rate heterogeneity, branch lengths, and sampling dates, and leaves 288 equally most-parsimonious trees unresolved with no statistical measure of clade or root support.
* **WHAT:** Run a baseline likelihood or Bayesian phylogenetic analysis (and test rooting explicitly) on the identical 160-genome alignment, restricting the median-joining network to a descriptive visualization cross-checked against probabilistic trees.
* **HOW:** Fit a substitution model (for example, GTR+G or HKY+G selected via BIC) in a versioned ML/Bayesian pipeline (e.g., IQ-TREE or BEAST) with ultrafast bootstrap or posterior clade support. Compare root placement using (a) BatCoVRaTG13 outgroup rooting, (b) molecular-clock tip-dating without an outgroup, and (c) alternative closely related outgroups.

#### 2. Audit and Document QC, Alignment, Gap Coding, and Outgroup Tree-Length Calculations
* **WHY:** In an exact-character network built on closely related viral genomes, even single sequencing errors or ambiguous IUPAC bases create spurious haplotypes and reticulations. Meanwhile, excluding 84/244 human genomes (34.4%) without explicit criteria prevents audit of selection bias, and reporting 229 mutations for 161 taxa conflicts with 3.8% bat-human divergence (~1,130 expected differences over 29,742 nt).
* **WHAT:** Publish exact inclusion/exclusion rules, alignment software/versions, ambiguous-base handling, homoplasy/error masking sensitivity runs, and an explicit reconciliation of the 229-mutation length.
* **HOW:** Report per-genome length, `% N` and non-ACGT counts, and alignment tool/parameters. Re-run both the network and ML tree after (a) masking `np11083` to test whether cluster topology and reticulations depend on that single locus, (b) excluding genomes with ambiguous/low-coverage sites, and (c) stating explicitly whether the 229-mutation figure counts only parsimony-informative sites, excludes the outgroup branch, or excludes autapomorphies. Test for recombination between BatCoVRaTG13 and SARS-CoV-2 (and quantify pangolin similarity instead of stating only "poorly conserved") before using a single genome-wide outgroup.

#### 3. Quantify Uncertainty and Control for Geographic Sampling Bias
* **WHY:** Early global sequencing is severely skewed toward specific jurisdictions, outbreak investigations, and travel histories, so raw counts of types A, B, and C cannot distinguish biological constraint from ascertainment bias or stochastic founder effects.
* **WHAT:** Provide geographic and temporal sampling distributions, formal statistical tests of haplotype-by-region association with uncertainty intervals, and downsampling/rarefaction sensitivity analyses.
* **HOW:** Tabulate sequence counts and collection-date ranges by country/region across both the 244 available and 160 retained genomes. Run permutation tests or multinomial/Fisher exact tests with multiple-testing correction on balanced geographic subsamples, and compare observed regional confinement of cluster B against a neutral travel-importation and founder-effect null model. Evaluate whether any alternative root (B, C, or intermediate nodes) is statistically rejected by topology tests (e.g., SH or AU test) rather than relying on a single Steiner network drawing.

#### 4. Align Claims with Empirical Evidence Across Abstract and Text
* **WHY:** Headline assertions about "immunological or environmental resistance," "evolutionary selection," "method of choice," and "faithfully tracing routes of infections" go far beyond what a descriptive parsimony network of 160 sequences can establish.
* **WHAT:** Remove causal biological resistance claims, remove "method of choice" wording, qualify contact-tracing utility as hypothesis-generating only when backed by dense local sampling and epidemiological records, and drop claims of selection unless supported by formal codon-level tests.
* **HOW:** Revise the Abstract/Significance to state plainly that the analysis visualizes three haplotype clusters in an early, opportunistically sampled 160-genome GISAID snapshot, that geographic segregation of cluster B is consistent with early founder effects and uneven sampling, and that establishing differential fitness, host resistance, or transmission directionality requires larger representative cohorts, epidemiological metadata, and experimental validation.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Internal citation mismatches, inconsistent software names, undocumented workflows, and formatting defects undermine verifiability even where GISAID access is appropriately credited.
* **WHAT & HOW:**
  * **Internal citation mismatch:** Reconcile the median-joining network citation number, which appears as `(3)` in Materials and Methods and `(2)` in the Fig. 1 caption.
  * **Outgroup mutation-count reconciliation:** Correct or clarify the Fig. 1 caption claim that "each notch on the links represents a mutated nucleotide position" alongside "161 taxa ... length 229 mutations" given the stated 96.2% bat similarity over 29,742 nt (~1,130 expected differences).
  * **Reproducible workflow & identifier freeze:** Complement GISAID repository credit with an explicit manifest of immutable GISAID isolate IDs (EPI_ISL accessions), exact preprocessing/alignment/filtering scripts, and all `Network` weighting/post-processing settings rather than relying solely on closed-source shareware files.
  * **Naming and typography fixes:** Insert the missing delimiter in `SignificanceThis`; standardize `SARS-Cov-2` (Abstract) to `SARS-CoV-2`; standardize `Network 5011CS` vs `Network5011` vs `Network5011CS` and `median joining` vs `median-joining`; reconcile calling the 160 truncated sequences (positions 56–29,797; 161 flanking nt removed) "complete" genomes.
  * **Completeness note:** Ensure full Results, Discussion, Dataset S1 tables, Fig. 1 image, and reference list accompany any revision packet so secondary claims (amino acid substitutions, geographic proportions, and documented case tracing) can be audited directly.

# Review of SP_ANON_089

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.0 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **4.5 / 8.0**  
* **Score Breakdown:** Rigor: 1.8/3.5 | Claims: 1.3/2.5 | Biology: 1.4/2.0 | Reproducibility: 1.5/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

SP_ANON_089 announces version 2.5 of `[SOFTWARE]`, an open-source C++14 software package and domain-specific scripting language (`HBL`) for fitting discrete-state continuous-time Markov evolutionary models and performing maximum likelihood and Bayesian hypothesis testing on multiple sequence alignments with fixed phylogenies. The manuscript describes a broad software re-engineering effort: fine- and coarse-grain CPU parallelization (SIMD, OpenMP, and MPI), non-interactive command-line execution with keyword arguments and working-directory-relative path handling, package-manager distribution via Bioconda and Homebrew, refactored HBL libraries with namespaces and functional primitives (`map`, `filter`), standardized Markdown and JSON output schemas linked to a JavaScript interactive visualization library, and a continuous integration pipeline reporting over 90% HBL unit test coverage, static code analysis, memory-leak profiling, and cross-package likelihood verification against MrBayes, IQ-TREE, and RAxML. Source repositories, a visualization module, a likelihood-testing repository, and a public web server are referenced, but the manuscript contains no empirical or simulated benchmark datasets, no timing or scaling data, no numerical validation tables, and no worked analysis example.

The underlying evolutionary modeling framework is biologically sound, and the described software engineering practices—automated likelihood cross-validation, standardized JSON outputs, and Bioconda/Homebrew packaging—address real usability and reproducibility barriers in computational phylogenetics. However, as a standalone scientific paper, the manuscript presents an unverified feature announcement rather than an empirically validated release. Headline claims of "substantial performance and stability enhancements," scalability to "thousands of sequences," lack of GPU benefit relative to tuned multicore CPUs, "new classes of evolutionary models and statistical tests," and broad backward compatibility are stated entirely in qualitative prose without a single benchmark, baseline comparison against prior versions, numerical likelihood-concordance summary, or mathematical specification of newly introduced methods. Resolving these gaps does not require new biological data collection; it requires adding reproducible runtime, memory, and parallel scaling benchmarks against the preceding stable release, reporting summary statistics from the existing cross-package likelihood test suite, explicitly enumerating new models and breaking changes, and providing a concise end-to-end worked example.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Substantial performance and stability enhancements for large-scale molecular data sets: Fragile.**  
  The Abstract and "Optimized for Larger Data Sets" claim extensive optimization via SIMD, OpenMP, MPI, and machine-learning/NLP algorithmic reductions enabling selection scans on alignments with thousands of sequences. The manuscript reports zero runtime measurements, speedup factors relative to earlier versions, memory usage profiles, parallel scaling curves, or stability metrics; the sole numerical speedup mentioned (`100×`) is a hypothetical illustration of quadratic scaling rather than an empirical benchmark.

* **Multicore CPU optimization matches or outperforms GPU acceleration for the package's workloads: Overstated.**  
  "Optimized for Larger Data Sets" asserts that most popular analyses "do not significantly benefit from GPU acceleration compared with tuned multicore CPU optimizations (in our hands at least)." No hardware specifications, dataset sizes, state-space breakdowns (4-state nucleotide vs. 20-state amino acid vs. 61-state codon models, which differ markedly in arithmetic intensity), or empirical timing comparisons against GPU libraries such as BEAGLE v3 are presented to back this claim.

* **Version 2.5 introduces new classes of evolutionary models and statistical tests: Overstated.**  
  The Abstract makes this headline claim, and "Analyses and Models Supported" lists random-effects parameters, adaptive discretization, HMM spatially auto-correlated rates, regularized/penalized scoring functions, parameter-based convergence criteria, stochastic context-free grammars, Bayesian Graphical Models, and genetic algorithms. However, the manuscript gives no mathematical formulations, does not distinguish which models or tests are newly introduced in version 2.5 versus retained from earlier releases (several cited methods date to earlier publications), and does not address how penalized scoring functions or non-likelihood convergence rules affect likelihood-ratio test calibration.

* **Modernized software engineering, pipeline integration, and automated quality control: Moderately Supported.**  
  "Part of the Software Ecosystem," "Redesigned to Follow Modern Best Practices in Scientific Software," and "Software Engineering" document concrete, well-motivated improvements: non-interactive keyword-argument CLI execution, Bioconda and Homebrew packaging, HBL namespaces, standardized Markdown/JSON reporting, web and Electron interfaces (referenced via Fig. 1), >90% HBL unit test coverage, static analysis, memory-leak checks, and cross-package likelihood comparisons. Support is moderate rather than strong because no numerical concordance results or tolerance thresholds from the cross-package likelihood suite, no software license, and no worked CLI-to-JSON/Markdown example are shown in the manuscript.

* **Maximal backward compatibility with previous releases: Fragile.**  
  Both the Abstract and Discussion claim version 2.5 is "mostly backward compatible," yet the text simultaneously notes deprecated features, stricter runtime error checking, redesigned namespace conventions, and a behavioral shift to resolving file paths relative to the current working directory instead of the HBL script directory. Without a concrete list of breaking changes or a regression test pass-rate across legacy scripts, users cannot assess migration risk.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Add Quantitative Performance, Memory, and Parallel Scaling Benchmarks
* **WHY:** Asserting "substantial performance and stability enhancements" and scalability to thousands of sequences without empirical measurements violates basic baseline-validation standards for computational software manuscripts.
* **WHAT:** Add a benchmark table and parallel-scaling figure comparing version 2.5 against the preceding major stable release across representative nucleotide, protein, and codon alignments spanning small (e.g., 50 sequences) to large (1,000+ sequences) regimes, reporting wall-clock runtime, peak memory footprint, and OpenMP/MPI scaling efficiency.
* **HOW:** Execute 3–4 core prepackaged analyses (e.g., site-level selection, branch-site selection, rate estimation, and recombination screening) on publicly available benchmark alignments across 1, 4, 8, and 16 CPU threads (plus multi-node MPI where applicable) on documented hardware. Run at least 3 replicates per configuration to report medians and dispersion, and deposit the exact commands, alignments, and timing scripts in a companion repository.

#### 2. Report Numerical Concordance from the Cross-Package Likelihood Verification Suite
* **WHY:** Automated likelihood verification against MrBayes, IQ-TREE, and RAxML is a strong engineering feature in "Software Engineering," but citing the repository without reporting what models were tested, what numerical tolerance defines agreement, or what discrepancies were observed leaves the validation unverified for readers.
* **WHAT:** Include a compact summary table reporting the substitution models covered (nucleotide, codon, protein, discrete rate heterogeneity), test dataset sizes, exact comparator software versions, tolerance threshold (e.g., maximum `|Δln L|`), and pass/fail summary.
* **HOW:** Generate the summary table directly from the continuous integration likelihood-testing suite run on a tagged version 2.5 release commit, noting any model parameterization differences (such as equilibrium frequency estimation or branch-length bounds) required to align likelihood definitions across packages.

#### 3. Substantiate or Temper the CPU-vs-GPU Claim and Clarify Complexity Bottlenecks
* **WHY:** Dismissing GPU acceleration "in our hands at least" without benchmark evidence risks misleading readers working on high-state-space codon models (61 states) where matrix exponentiation and partial likelihood calculations have different compute-to-memory ratios than 4-state DNA models. In addition, stating "a quadratic dependence of the number of likelihood calculations on the size of the data set" is ambiguous without specifying which algorithm and input dimension (taxa vs. sites) drives quadratic growth.
* **WHAT:** Either present a direct timing comparison between tuned multicore CPU execution in version 2.5 and a GPU-accelerated phylogenetic library (such as BEAGLE v3) across nucleotide, protein, and codon models, or reframe the statement as an engineering prioritization choice rather than a general performance finding. Explicitly identify which analyses scale quadratically and in what variable.
* **HOW:** Revise the "Optimized for Larger Data Sets" section to state the computational complexity of specific bottleneck analyses (distinguishing linear-in-taxa likelihood evaluation from site- or branch-scanning outer loops) and either append a short CPU-vs-GPU timing table or replace the unverified comparative claim with a neutral statement on current GPU support scope.

#### 4. Explicitly Delineate New Version 2.5 Capabilities, Deprecations, and Modeling Caveats
* **WHY:** The manuscript blends version 2.5 additions with pre-existing legacy capabilities, omits formal specifications of newly claimed model classes, leaves breaking backward-compatibility changes unspecified, and does not clarify how non-likelihood stopping rules, penalized likelihoods, or fixed-phylogeny conditioning affect inference validity.
* **WHAT:** Add (1) a structured table distinguishing models, tests, and language features newly introduced in version 2.5 from pre-existing capabilities, (2) a migration table listing deprecated features and behavioral changes (including relative path resolution and namespace rules) alongside a legacy-script regression pass-rate, (3) a brief note on fixed-tree sensitivity and statistical validity under custom convergence criteria or penalized scoring, and (4) one compact worked command-line example showing input arguments and excerpts of the resulting Markdown/JSON output.
* **HOW:** Distill the version 2.5 changelog into a two-column "New vs. Changed/Deprecated" summary table, run an automated compatibility sweep over existing stock/legacy HBL scripts to report the exact proportion running unmodified, note whether multi-tree workflows are supported for phylogenetic uncertainty propagation, and add a 10–15 line reproducible CLI example box.

#### 5. Technical, Reproducibility, and Editorial Cleanup
* **WHY:** Omitting the open-source license, release commit/archive identifier, and provenance of usage statistics weakens archival reproducibility, and several typographical and capitalization inconsistencies detract from presentation quality.
* **WHAT & HOW:**
  * Specify the exact open-source license, the tagged version 2.5 release identifier, and a permanent archival snapshot (e.g., Zenodo DOI) in the code availability paragraph.
  * Provide the measurement window and source for the "over 4,500 peer-reviewed citations" and "∼1,000 jobs processed each week" figures in the Introduction.
  * Correct the following typographical and formatting errors:
    * Introduction: insert the missing period after the visualization repository placeholder before "In addition".
    * "Optimized for Larger Data Sets": revise "refinements open-source libraries supporting gpGPUs" to "refinements in open-source libraries supporting GPGPUs" (or use "GPUs" consistently).
    * "Redesigned to Follow Modern Best Practices in Scientific Software": standardize "key word arguments" to "keyword arguments" and "MarkDown" to "Markdown" (matching "Part of the Software Ecosystem").
    * "Software Engineering": correct third-party package capitalization from "IQ-Tree, RaXML" to "IQ-TREE, RAxML".
    * "Analyses and Models Supported": correct "heterogenous" to "heterogeneous" and insert the missing period at the end of the paragraph ending with "genetic algorithms".
    * Discussion: correct "previously developed analyzes" to "previously developed analyses".

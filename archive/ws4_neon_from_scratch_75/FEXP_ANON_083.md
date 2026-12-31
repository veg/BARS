# Review of FEXP_ANON_083

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **4.5 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **3.5 / 8.0**  
* **Score Breakdown:** Rigor: 1.4/3.5 | Claims: 1.0/2.5 | Biology: 1.1/2.0 | Reproducibility: 1.0/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript introduces DGCSG, a deep graph clustering framework for single-cell RNA sequencing (scRNA-seq) data that combines a Pearson-correlation and Network Enhancement (NE) cell–cell graph, a dual-channel interactive autoencoder (AE) and graph attention autoencoder (GATE) fused layer by layer, a spectrally relaxed K-way normalized-cut loss (`L_SG`), and separate Student-t KL self-supervision losses on the AE and GATE channels. The authors benchmark DGCSG across 14 public scRNA-seq datasets (ranging from tens to a few thousand cells) against 16 deep clustering and graph-clustering baselines using 10 repeated runs per method, reporting top ARI on 13 datasets and top NMI on 12 datasets, along with sequencing-depth subsampling on `heart10k` and `neuron10k`, a simulated dropout test, a 5-variant ablation, runtime comparisons, one-sided paired t-tests, synthetic trajectory inference (`binary_tree_8`, 8,429 cells, 531 genes), and Wilcoxon marker-gene checks on the Muraro pancreas dataset. A public code repository is cited in the Abstract and Data Availability section, although almost all quantitative results, dataset dimensions, and architectural details are deferred to supplementary files unavailable in the main text.

While the empirical benchmarking across 14 scRNA-seq datasets and 16 deep baselines represents a substantial computational effort, the manuscript's central methodological, statistical, and biological claims are undermined by multiple severe issues. Several core equations contain mathematical or dimensional errors that cannot be executed as written (including an unnormalized target distribution in Eq. 17, a malformed attention denominator in Eq. 8, inconsistent matrix orientations across Eqs. 10 and 14, and an unreconciled mismatch between hidden layer widths and cluster count `K` in Eqs. 11–13). Experimentally, hyperparameters (`α`, `β`) are selected directly on the 14 evaluation benchmarks, standard scRNA-seq baselines (Seurat/Scanpy Leiden or Louvain, SC3, and spectral clustering on the NE graph) and key ablations (`w/o NE`, coupled vs. decoupled KL) are omitted, `K` appears to be provided asymmetrically as an oracle to DGCSG while baselines that estimate `K` are penalized, and the significance testing procedure uses invalid paired t-tests with post-hoc hypothesis switching and no multiplicity correction across 208 tests. Resolving these deficiencies does not require new experimental sequencing, but it does require correcting the mathematical formulation, running properly controlled baselines and ablations with non-leaking hyperparameter selection and valid nonparametric tests, and substantially toning down unsupported mechanistic and biological claims.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Claim 1 — Differentiable spectral clustering (`L_SG`) incorporates graph cluster structure into GATE and allocates higher attention scores to intra-cluster cell nodes: Methodologically Flawed.**  
  The mathematical formulation of `L_SG` contains a structural contradiction: in Eq. (6), `E` is an `N × K` soft partition matrix with exactly `K` columns, yet Eqs. (11)–(13) parameterize `E` as `S = att · W_gat^(l) U^(l-1)` at every encoder layer `l = 1, ..., L`. Unless every hidden layer of both AE and GATE (coupled via `U^(r) = Z^(r) + H^(r)`) is constrained to width `K`—which is unstated and would collapse intermediate layers to 3 dimensions on a 3-class dataset like Biase—`S^T S = I` operates on a `d_l`-dimensional space rather than a `K`-way cut. In addition, Eq. (6) retains the discrete constraint `E = D^(1/2) F (F^T D F)^(-1/2)` even after spectral relaxation, and no empirical analysis of learned attention weights (intra-cluster vs. inter-cluster `att_{i,j}`) is provided to verify that attention scores—rather than the linear weights `W_gat^(l)`—absorb `L_SG`.

* **Claim 2 — Decoupled self-supervised optimization (`L_KLz`, `L_KLh`) and layer-by-layer AE–GATE fusion bridge the "heterogeneous gap" and outperform shared-target dual-channel baselines: Fragile.**  
  The manuscript never specifies how cluster centers for `Q_h` are initialized or aligned with `Q_z`, nor which representation or soft-assignment matrix generates the final predicted labels. Eq. (17) omits the square on `q_{ij}` in the numerator (`q_{ij} / sum_i q_{ij}` divided by `sum_k q_{ik}^2 / sum_i q_{ik}`), yielding an unnormalized `P_z` whose rows do not sum to 1 and rendering `KL(P_z || Q_z)` invalid as written. Crucially, the ablation study (Section 3.3) only evaluates `w/o KL` (removing self-supervision completely) and never tests coupled (shared `P`) versus decoupled (`P_z`, `P_h`) KL loss. Likewise, the ablation omits a `w/o NE` control, leaving unclear how much performance stems from Network Enhancement graph denoising rather than the DGCSG architecture—particularly given that removing GATE actually improved ARI on Habib and 10X_PBMC and removing `L_res` improved ARI on Sun.3.

* **Claim 3 — DGCSG significantly outperforms state-of-the-art single-cell clustering methods with superior runtime and robustness: Overstated.**  
  Four methodological issues undermine the headline benchmarking claim. First, `α = 3e-5` and `β = 10` were selected by grid search directly on the 14 benchmark datasets using ground-truth metrics (Section 3.4), introducing test-set leakage against baselines run at fixed settings. Second, the evaluation omits standard scRNA-seq community baselines (PCA + kNN + Leiden/Louvain, SC3) and a direct spectral-clustering baseline on the NE-denoised graph, and appears to give DGCSG the ground-truth `K` while criticizing methods such as scGNN and scLEGA for predicting the wrong number of clusters on Muraro (Section 3.1). Third, the significance tests (Section 3.5) apply a paired t-test to independent random restarts (`n = 10`), switch the direction of the one-sided null hypothesis *after* inspecting which mean is higher (doubling the nominal Type I error rate), and perform ~208 tests across 13 datasets × 16 baselines with zero multiple-testing correction. Fourth, runtime "superiority" excludes the largest dataset (Habib) from the average (Section 3.4), provides no memory/time scaling above ~10,000 cells despite dense `O(N^2)` Pearson/NE construction and `N × N` inner-product decoding (Eq. 14), and evaluates simulated dropout only up to `47.96%` (Section 3.2), well below the `85–95%` zero rate typical of real droplet scRNA-seq data.

* **Claim 4 — DGCSG representations improve cell trajectory inference and identify potential novel marker genes: Overstated.**  
  Trajectory inference (Section 4.1) is evaluated solely on a single synthetic benchmark (`binary_tree_8`), with none of the four defined metrics (HIM, F1 branches, F1 milestones, Pearson r) reported quantitatively in the main text. Conceptually, enforcing discrete `K`-way normalized cuts and Student-t cluster sharpening compresses cells into separated clusters and risks distorting continuous differentiation trajectories; demonstrating generality requires real developmental datasets and reported scores. In Section 4.2, identifying DEGs via Wilcoxon rank-sum tests on clusters derived from the same expression matrix constitutes post-selection inference ("double dipping"), no baseline comparison of marker recovery is given, and claiming that DEGs absent from CellMarker "can potentially serve as novel marker genes" is unsubstantiated without naming those genes, filtering technical/ribosomal/ambient artifacts, or performing external validation.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Reconcile the Mathematical Formulation and Specify the Exact Inference Procedure
* **WHY:** Multiple equations in Section 2 are mathematically invalid or mutually contradictory (Eqs. 6, 8, 10, 11–13, 14, and 17), and the final label-readout rule is unspecified, preventing faithful verification or reimplementation from the manuscript.
* **WHAT:** Audit every equation against the actual implementation, resolve the layer-width (`d_l`) versus cluster-count (`K`) mismatch in `L_SG`, fix the attention softmax, matrix transposes, and target distribution `P`, and explicitly document how `Q_z`, `Q_h`, and final cluster labels are produced.
* **HOW:**
  1. Remove the discrete constraint `E = D^(1/2) F (F^T D F)^(-1/2)` from the relaxed objective in Eq. (6).
  2. Replace `h_j` with `h_k` inside the denominator sum over `k ∈ N_i` in Eq. (8).
  3. Adopt a single consistent matrix orientation across Eqs. (9)–(14): for `N × d` node feature matrices, write `H^(l) = σ(att · U^(l-1) W_gat^(l))` in Eq. (10) and `A_hat = sigmoid(H^(L) H^(L)^T)` in Eq. (14).
  4. Clarify whether `L_SG` is applied only to a `K`-dimensional projection head or to intermediate `d_l`-dimensional layers (in which case it should be described as a `d_l`-dimensional spectral embedding regularizer, not a `K`-way normalized cut).
  5. Correct Eq. (17) to `p_{ij}^z = (q_{ij}^2 / f_j) / sum_k (q_{ik}^2 / f_k)` where `f_j = sum_{m=1}^N q_{mj}`, avoiding index overloading on `i`, and explicitly state how `Q_h` cluster centers and final hard cluster assignments are computed.
  6. Directly verify the attention claim by plotting the distribution of learned attention weights `att_{i,j}` for intra-cluster versus inter-cluster edges with and without `L_SG`.

#### 2. Replace Invalid Hypothesis Tests and Eliminate Hyperparameter Leakage
* **WHY:** Selecting `α` and `β` on the 14 test datasets inflates DGCSG's apparent advantage, while applying post-hoc switched one-sided paired t-tests without multiplicity correction across 208 comparisons produces uncalibrated p-values.
* **WHAT:** Evaluate hyperparameters using a non-leaking protocol and replace the per-dataset paired t-tests with proper two-sided nonparametric inference and multiple-testing correction.
* **HOW:**
  1. Tune `α` and `β` on a small held-out subset of datasets (or via nested leave-one-dataset-out selection) rather than on all 14 evaluation benchmarks, and report the relative numerical magnitudes of `L_res`, `L_KLz`, `α L_SG`, and `β L_KLh` during training to explain why `α = 3e-5` versus `β = 10` is required.
  2. For overall ranking across the 14 datasets, compute a Friedman test on per-dataset mean ARI and NMI followed by post-hoc Nemenyi or two-sided Wilcoxon signed-rank tests with Holm–Bonferroni or Benjamini–Hochberg FDR correction.
  3. If reporting within-dataset comparisons across the 10 random seeds, use two-sided Mann–Whitney U tests (since independent model runs are unpaired and ARI is bounded/non-normal) with FDR correction across all 14 × 16 comparisons, and include exact medians, interquartile ranges, and effect sizes in a main-text summary table.

#### 3. Add Essential Baselines, Symmetric `K` Controls, and Missing Ablations
* **WHY:** Without standard scRNA-seq baselines, a Network Enhancement ablation, a coupled-vs.-decoupled KL comparison, and symmetric handling of `K`, the gains cannot be attributed to DGCSG's novel components.
* **WHAT:** Add community baselines, test whether NE preprocessing drives performance, directly ablate coupled versus decoupled KL loss, and match `K` selection across methods.
* **HOW:**
  1. Add Seurat/Scanpy (PCA + kNN + Leiden/Louvain), SC3, and plain Spectral Clustering applied directly to the NE-denoised Pearson graph `A` used by DGCSG.
  2. Add two ablation variants in Section 3.3: `w/o NE` (raw Pearson kNN graph without Network Enhancement) and `Coupled KL` (sharing a single target distribution `P` across AE and GATE as in SDCN/MBN).
  3. Standardize `K` handling: either evaluate all methods under the same known `K` or evaluate DGCSG with an unsupervised `K`-estimation procedure (e.g., eigengap or silhouette/modularity selection) alongside scGNN and scLEGA, and report how accuracy degrades when `K` is unknown.
  4. Extend the simulated dropout stress test to realistic scRNA-seq sparsity (`70–95%` zeros) and benchmark peak GPU/CPU memory and runtime up to 50,000–100,000 cells (including Habib for all methods that fit in memory) to quantify the practical `O(N^2)` ceiling.

#### 4. Align Biological Claims and Main-Text Reporting with Empirical Evidence
* **WHY:** Key quantitative numbers are missing from the main text, trajectory conclusions rest on one synthetic dataset with unreported scores, and marker-gene claims suffer from post-selection inference and unverified speculation.
* **WHAT:** Bring core numerical summaries into the main text, validate trajectory inference on real differentiation datasets (or narrow the claim), and rigorously frame the marker analysis.
* **HOW:**
  1. Add a concise main-text table summarizing dataset dimensions (`N`, `M`, `K`), mean/SD ARI and NMI across the 14 datasets for DGCSG and top baselines, quantitative ablation deltas, and exact HIM, F1-branch, F1-milestone, and Pearson r values for `binary_tree_8`.
  2. Evaluate trajectory inference on at least two real developmental scRNA-seq datasets with known lineage structure (e.g., Paul myeloid differentiation or Nestorowa hematopoiesis) alongside `binary_tree_8`, or remove the general claim that DGCSG improves trajectory inference.
  3. In Section 4.2, acknowledge that Wilcoxon testing on clusters derived from the same expression data is descriptive rather than confirmatory, compare marker-gene F1/enrichment against top baselines on Muraro, and remove the speculative "novel marker genes" claim unless specific unmatched genes are listed, screened for technical/ribosomal/ambient artifacts, and supported by independent datasets.

#### 5. Technical and Editorial Cleanup
* **WHY:** Repeated terminology errors, missing experimental specifications, and grammatical slips degrade clarity and technical credibility.
* **WHAT & HOW:**
  1. Replace both occurrences of "typological" with "topological" in Section 1 (paragraphs 3 and 4).
  2. Fix formatting and typographical errors: "subject t o" in Eqs. (2), (3), and (6); "interfere clustering performance" (Section 1); "higher confidence that Q_z and Q_h" -> "than" (Section 2.3); "we get the follow observations" -> "following" (Section 3.1); "Visualize the cell representations..." -> complete sentence (Section 3.1); "other four baselines" -> "four other baselines" (Section 3.1); "single-cell scRNA-seq data" -> "scRNA-seq data" (Section 3.4); "validates" -> "validate" (Section 1).
  3. State core implementation details briefly in Section 2 (HVG count, layer count `L` and hidden widths, optimizer, epochs, hardware, and whether "17% and 22% improvements" in Section 3.1 denote absolute ARI points or relative percentage gains) and list public GEO/ArrayExpress accession numbers for all 14 + 2 real datasets in Data Availability.

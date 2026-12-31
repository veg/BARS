# Review of SP_ANON_020

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.0 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **4.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.8/3.5 | Claims: 1.5/2.5 | Biology: 1.3/2.0 | Reproducibility: 1.4/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This software note introduces `phylotree.js`, an MIT-licensed JavaScript library built as a `d3.js 3.x` layout for interactive browser-based visualization and programmatic manipulation of phylogenetic trees. Positioned as composable middleware rather than a standalone viewer, the library exposes functional abstractions (`selection_callback` for propagating branch-selection updates to external components and `traverse_and_compute` for pre- and post-order tree computations) alongside standard visualization features (cladogram and radial layouts, ladderization, spline-based clade collapsing, customizable node menus, and parsers for Newick with `[SOFTWARE]` and BEAST extensions, PhyloXML, and NeXML). The manuscript illustrates utility through three applied integrations: a web frontend for designating RELAX test and reference branch sets serialized back to extended Newick for downstream HPC execution (Fig. 1), a linked phylogenetic and 3D protein-structure viewer built with PV showing SLAC-inferred ancestral substitutions on Influenza A virus hemagglutinin (Fig. 2), and an interactive tanglegram comparing single- and multi-tissue primate SIV phylogenies with crossing minimization (Fig. 3). Source code is openly licensed under MIT, hosted publicly, accompanied by a live demo, and archived at release `0.1.8` in Additional file 1 (`3513 kb` ZIP).

The core architectural goal—decoupling phylogenetic rendering and branch selection from application-specific logic so trees can act as interactive UI middleware—addresses a genuine engineering need in web-based evolutionary software, and the open-source release with an archived code snapshot is a clear strength. However, the manuscript provides no quantitative evidence to substantiate its technical claims: there are zero rendering or interaction benchmarks (despite claiming support for large trees), no systematic feature or API comparison against existing JavaScript tree libraries (`Phylo.io`, `PhyD3`, and references [2]–[5]), no parser/serializer round-trip validation tests, no code listings or formal API specification, and incomplete dataset provenance for the biological demonstrations. Resolving these deficiencies does not require new biological data; it requires adding structured baseline comparisons, quantitative scalability benchmarks, serialization verification tests, explicit provenance for the example datasets, and targeted editorial cleanup.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **`phylotree.js` functions as extensible branch-selection middleware capable of interfacing with external web components: Moderately Supported.**  
  The three qualitative integrations (Fig. 1–3) show that branch selections can be serialized for downstream RELAX execution, linked to the PV 3D protein viewer with two selection classes, and used to highlight tanglegram links. However, the manuscript names only two API methods (`selection_callback` and `traverse_and_compute`), omits an architectural schema and code snippets despite claiming integration takes "as little as five lines of code" (Implementation) or "a few dozen lines of code" (Fig. 2), and provides no automated test suite verifying callback behavior or multi-format tree round-tripping.

* **Existing JavaScript tree packages are limited to fixed-purpose standalone widgets and lack middleware capability: Overstated.**  
  Background and Implementation assert that prior JavaScript libraries ([2]–[5], specifically `Phylo.io` [4] and `PhyD3` [3]) cannot readily interface with external components and implement only a "wide but ultimately fixed variety of visualizations." No structured feature matrix, API audit, or baseline evaluation is provided to verify which event hooks, data formats, layout options, or programmatic callbacks those competing libraries lack.

* **`phylotree.js` scales effectively to large phylogenetic trees: Fragile.**  
  Results and discussion states that Example 2 (Influenza A hemagglutinin) "demonstrates the ability of `phylotree.js` to display large trees" via scrolling and a picture-in-picture overview. Yet the manuscript never reports the number of tips or nodes in the HA tree (or any other example), nor does it measure initial parse/layout latency, SVG DOM overhead, selection-update responsiveness, or memory usage as tree size scales across orders of magnitude (e.g., 100 to 10,000 leaves).

* **Algorithmic abstractions in `phylotree.js` enable crossing minimization in interactive tanglegrams to avoid spurious biological conclusions: Fragile.**  
  Results and discussion reports implementing "a version of the dynamic programming algorithm described in [17]" via `phylotree.js` abstractions, whereas the Fig. 3 caption describes it as "a divide-and-conquer strategy." Neither the algorithm's exact formulation, runtime complexity, handling of multifurcations, nor the quantitative reduction in edge crossings on the SIV example is reported. Moreover, visual crossing counts do not account for phylogenetic node support, so minimizing crossings alone cannot separate genuine cross-tissue discordance from topological uncertainty.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Add Quantitative Scalability and Interaction Benchmarks
* **WHY:** Because `phylotree.js` is built on `d3.js 3.x` (typically rendering SVG DOM nodes), browser rendering and selection responsiveness can degrade steeply on large phylogenies. Claiming support for "large trees" without measurements leaves users unable to assess practical operating limits.
* **WHAT:** Report the exact tip/node counts of all example trees and add a quantitative benchmark table or plot measuring parse time, layout time, initial render time, branch-selection callback latency, and heap memory across synthetic or empirical trees spanning 50 to 10,000+ leaves.
* **HOW:** Script headless browser benchmarks (e.g., across current versions of Chrome, Firefox, and Safari) loading Newick trees of increasing size (100, 500, 1,000, 5,000, and 10,000 tips) into `phylotree.js` release `0.1.8`, recording median and 95th-percentile timings over repeated runs, and reporting the practical upper limit where interaction degrades (e.g., > 100 ms per selection update or < 30 FPS).

#### 2. Provide a Symmetric Feature and API Comparison Against Existing Libraries
* **WHY:** The primary justification for `phylotree.js` rests on its architectural advantages over existing JavaScript tree packages ([2]–[5], including `Phylo.io` and `PhyD3`), but these claims are currently asserted qualitatively without evidence.
* **WHAT:** Add a comparative table evaluating `phylotree.js` alongside the cited JavaScript phylogenetic libraries across identical technical criteria.
* **HOW:** Audit each cited library's documented version and compare: supported input/output formats (Newick, extended Newick, PhyloXML, NeXML), layout types, rendering backend (SVG vs. Canvas/WebGL), programmatic selection hooks/callbacks, tree traversal APIs, serialization of user annotations, license, and dependency footprint.

#### 3. Validate Tree Parsing, Annotation Serialization, and Downstream Integrity
* **WHY:** In middleware workflows such as Example 1 (annotating test and reference branches for RELAX hypothesis testing on an HPC cluster), subtle parsing or serialization errors—such as dropped branch lengths, mangled taxon labels, misassigned internal-node tags, or altered multifurcations—can silently invalidate downstream statistical inference.
* **WHAT:** Document the internal tree data model, summarize the core public API (including minimal reproducible code listings backing the "five lines" and "few dozen lines" claims), and report an automated unit-test suite covering parser/serializer round-trip fidelity and browser compatibility.
* **HOW:** Add a test suite covering edge-case Newick, `[SOFTWARE]`/BEAST extended Newick, PhyloXML, and NeXML inputs (polytomies, zero-length branches, quoted labels, bootstrap values, nested clade selections), verifying topological isomorphism and exact branch-length/annotation preservation before and after round-trip serialization, and summarize pass rates and tested browsers in Implementation.

#### 4. Resolve the Tanglegram Algorithm Discrepancy and Document Example Provenance
* **WHY:** Calling the crossing-minimization method "dynamic programming" in the main text and "divide-and-conquer" in the Fig. 3 caption creates methodological ambiguity, and omitting citations, accessions, PDB IDs, and tree sizes prevents readers from reproducing the demonstrations or judging their biological context.
* **WHAT:** Reconcile the algorithmic description for Fig. 3, report quantitative before-and-after crossing counts and runtime, note the role of branch support in interpreting tanglegram discordance, and provide complete data provenance for all three examples.
* **HOW:** Specify the exact crossing-minimization procedure implemented via `traverse_and_compute` (including whether one or both trees are permuted and its asymptotic complexity), report initial vs. minimized crossing counts for the SIV tanglegram, add the citation/accession and leaf counts for the primate SIV dataset, and specify the alignment/tree size and PDB structure identifier used in the Influenza A hemagglutinin PV example.

#### 5. Technical and Editorial Cleanup
* **WHY:** Count mismatches between sections and grammatical errors weaken clarity in a short software note.
* **WHAT & HOW:**
  * **Abstract vs. Results and discussion:** Reconcile the example count—the Abstract lists four applications (standalone viewer/annotator, comparative sequence analysis web app, structural viewer, interactive tanglegram), whereas Results and discussion states "We give three examples" (with the viewer/annotator only linked as live demo [6] in Background). Either integrate the viewer/annotator explicitly into Results or align the Abstract to three demonstrated integrations plus the standalone demo.
  * **Implementation, paragraph 4:** Change "allow to users to select" to "allow users to select."
  * **Results and discussion, paragraph 3:** Change "permitting to contrast substitution patterns" to "permitting users to contrast substitution patterns" (or "allowing comparison of substitution patterns").
  * **Conclusions:** Change "selecting portions phylogenetic trees" to "selecting portions of phylogenetic trees."
  * **Results and discussion, Fig. 1–3 captions:** Remove duplicated caption text if present in the submission layout, and include explicit links or filenames within `Additional file 1` pointing to the exact source files for Examples 1–3.

# Review of SP_ANON_049

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.1 / 10.0** (Strong / Sound) | **Scientific Core Score:** **5.7 / 8.0**  
* **Score Breakdown:** Rigor: 2.2/3.5 | Claims: 1.7/2.5 | Biology: 1.8/2.0 | Reproducibility: 1.4/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This manuscript announces [SOFTWARE] 2.0, a full JavaScript (Node.js) re-engineering of a long-standing web server for comparative coding-sequence selection analysis, alongside [SOFTWARE] Vision, a standalone React and d3.js web application for interactive visualization of analysis outputs. The platform decouples a web application tier from a high-performance computing (HPC) job provisioner using WebSockets and Redis publish-subscribe messaging, serializes complete analysis outputs as monolithic JSON files, exposes programmatic URL routes, and provides web access to eight established statistical methods for selection and recombination inference (SLAC, FEL, FUBAR, MEME, aBSREL, RELAX, BUSTED, and GARD). Source code for both [SOFTWARE] 2.0 and [SOFTWARE] Vision is openly released in public repositories, and both web applications are freely accessible online.

The work delivers a practical, well-motivated software modernization for the evolutionary genomics community, and its biological framing and summaries of the eight underlying statistical methods are sound. Its primary limitation is a lack of empirical technical validation and architectural precision: claims regarding scalability to thousands of jobs, rapid queue wait times, network fault tolerance via Redis publish-subscribe, browser responsiveness on large alignments, reduced learning curves, and 1–2 day developer integration time are asserted without benchmarks, stress tests, usability evidence, or full specification of provenance metadata and retention policies. These gaps can be resolved straightforwardly through targeted benchmarking, architectural and JSON-schema documentation, and modest reframing of unsupported engineering claims without altering the core platform.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Evolutionary scope and biological applicability of the eight implemented methods (SLAC, FEL, FUBAR, MEME, aBSREL, RELAX, BUSTED, and GARD): Well Supported.**  
  The Methods Available section accurately distinguishes pervasive versus episodic selection, site-level versus branch-level and gene-wide testing, and recombination detection via GARD, paired with appropriate empirical examples from viral, microbial, invertebrate, and vertebrate evolution. One minor gap is that the introductory paragraph states that analyses account for recombination via partitioning and allow synonymous rate variation across sites "whenever possible," without specifying per method which tests actually accept GARD-partitioned NEXUS input (aBSREL and RELAX are omitted from the GARD compatibility list) or model site-to-site synonymous rate variation.

* **Decoupled web/HPC architecture and standalone [SOFTWARE] Vision client-side visualization: Moderately Supported.**  
  Separating the MVC web tier from the HPC Job Provisioner (Fig. 1) and packaging [SOFTWARE] Vision to parse JSON outputs from either remote or local executions (Fig. 2) are sound design choices backed by public repositories and live deployments. However, the Software Engineering section omits key architectural details—including the database engine backing job persistence, input validation rules when users lack a phylogeny, HTTPS transport security (all URLs are listed as plain `http://`), and deployment requirements for self-hosting. Additionally, stating that "the exact same code can run both on the server side and the client side" and that "write-once, run everywhere" is realized in JavaScript overstates code uniformity, because the core likelihood calculations still execute natively on the HPC cluster rather than in JavaScript.

* **Scalability to thousands of jobs, low wait times, and network robustness via WebSockets and Redis publish-subscribe: Fragile.**  
  The Software Engineering section states that the system "can easily scale to thousands of jobs," cites typical wait times of "only a few minutes," and describes WebSockets plus Redis publish-subscribe as "robust to network communication issues." No load-testing metrics, historical queue telemetry, server-side alignment size or runtime limits, or client-side rendering benchmarks (e.g., DOM/SVG performance in d3.js for alignments with > 1,000 sequences advertised for SLAC and FUBAR) are provided. Technically, standard Redis publish-subscribe is fire-and-forget and drops messages if a subscriber disconnects; without an explicit durable queue, acknowledgement layer, or state-reconciliation mechanism, the claimed resilience to network interruptions is unsupported.

* **Computational reproducibility via monolithic JSON, elimination of learning-curve barriers, and 1–2 day method integration: Overstated.**  
  Storing test P-values, parameter estimates, site reports, and annotated trees in a single JSON file with CSV/image exports is a helpful foundation for reproducible workflows. However, the manuscript does not specify a formal JSON schema, does not confirm whether the JSON embeds exact backend engine versions, analysis flags, input checksums, and random seeds (necessary to reproduce stochastic methods such as FUBAR and GARD), and does not state how long "persistent unique analysis identifiers" remain accessible on the server. Similarly, Concluding Remarks claims that the redesign has "eliminated learning-curve barriers" and reduced new-method integration to "only one or two days" without user-testing metrics, comparison against v1.0, or a documented plugin interface.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Add Empirical Runtime, Scaling, and Client-Side Rendering Benchmarks
* **WHY:** Asserting scalability to thousands of jobs, browser compatibility across mobile and desktop devices, and support for > 1,000-sequence alignments (SLAC, FUBAR) without measurements leaves users unable to gauge practical server limits or browser bottlenecks.
* **WHAT:** Report concrete operational limits, backend runtime scaling, and client-side rendering performance for [SOFTWARE] 2.0 and [SOFTWARE] Vision.
* **HOW:** Run a compact benchmark suite of representative coding alignments (e.g., 20, 100, 500, and 1,000 sequences across typical gene lengths) through the eight methods on the production cluster; tabulate wall-clock runtime, memory footprint, output JSON file size, and browser load/render time in [SOFTWARE] Vision (desktop and mobile). Explicitly state any hard server limits on sequence count, alignment length, or maximum job wall-time.

#### 2. Document Fault Recovery, Persistence, Security, and Full-Stack Architecture
* **WHY:** Standard Redis publish-subscribe loses in-flight events during disconnects, and omitting the database engine, retention window, and transport encryption creates operational and data-privacy ambiguity for users uploading unpublished sequences.
* **WHAT:** Specify the exact failure-recovery workflow between the HPC Job Provisioner and web application, identify the database backend, state job-result retention and privacy policies, and clarify transport security.
* **HOW:** Add a brief subsection or expanded Fig. 1 caption detailing: (a) how missed Redis pub/sub events or Torque node failures are detected and reconciled (e.g., persistent database polling fallback or Redis list/stream queue), (b) the database technology used for persistent job storage, (c) the retention lifetime and access-control model for `method/job-id` URLs, and (d) whether HTTPS is supported on both web endpoints.

#### 3. Formalize Reproducibility Provenance and JSON Schema Specification
* **WHY:** A monolithic JSON file only guarantees computational reproducibility if it captures the complete execution environment, stochastic state, and a stable, versioned schema; likewise, the paper itself should anchor readers to specific code releases.
* **WHAT:** Document the exact provenance fields recorded in JSON outputs, publish a formal JSON Schema, and cite versioned releases and archival snapshots of the codebase.
* **HOW:** Verify and list in the text (or a supplementary schema table) that every JSON file records backend engine version, method script version, all user-selected and default parameters, input alignment/tree metadata, and random seeds for FUBAR and GARD. Reference a formal JSON Schema file in the repository, pin specific release tags (and archival DOIs) for [SOFTWARE] 2.0 and [SOFTWARE] Vision, and confirm output concordance between web-server and local CLI runs on a standard test alignment.

#### 4. Provide a Per-Method Capability Matrix and Temper Unsupported Engineering Claims
* **WHY:** Blanket statements about recombination partitioning, synonymous rate variation, "eliminated learning-curve barriers," and "1–2 day" development effort either gloss over method-specific constraints or exceed the evidence presented.
* **WHAT:** Add a concise summary table of the eight methods, clarify which statistical options and multiple-testing corrections are enforced under the streamlined UI, and align qualitative claims with demonstrated features.
* **HOW:** Insert a single table mapping SLAC, FEL, FUBAR, MEME, aBSREL, RELAX, BUSTED, and GARD to: (a) primary evolutionary hypothesis, (b) GARD partitioned NEXUS compatibility, (c) site-to-site synonymous rate variation support, (d) recommended sequence count range, and (e) default significance or multiple-testing thresholds. Revise Concluding Remarks and Software Engineering to frame usability improvements, developer onboarding speed, and JavaScript code sharing as design goals illustrated by the architecture rather than empirically proven outcomes (or briefly walk through the module template/files required to add a new method).

#### 5. Technical and Editorial Cleanup
* **WHY:** Minor grammatical slips, inconsistent method-paragraph openings, and plain-HTTP URLs reduce polish in a short resource manuscript.
* **WHAT & HOW:**
  * Software Engineering, paragraph 1: change "can be carried quickly and efficiently" to "can be carried out quickly and efficiently."
  * Software Engineering, paragraph 2: change "tens to hundreds jobs" to "tens to hundreds of jobs."
  * User Experience, paragraph 1: change "directly watch analysis in a browser window" to "directly watch the analysis in a browser window."
  * Methods Available, paragraph 1: change "acted on sequence alignment" to "acted on a sequence alignment" (or "sequence alignments").
  * Methods Available, RELAX paragraph: introduce the method name and full title in the opening sentence ("RELAX is a specialized method...") to match the formatting of the other seven method summaries; similarly introduce the acronym "GARD" in the opening sentence of the GARD paragraph.
  * Concluding Remarks, paragraph 1: change "we hope that the [SOFTWARE] 2.0 makes a convincing case" to "we hope that [SOFTWARE] 2.0 makes a convincing case."
  * Abstract, Introduction, and User Experience: update `http://` links to `https://` if TLS is enabled on the deployed servers.

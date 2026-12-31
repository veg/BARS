# Review of ANON_150

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **7.6 / 10.0** (Strong / Sound) | **Scientific Core Score:** **6.0 / 8.0**  
* **Score Breakdown:** Rigor: 2.4/3.5 | Claims: 2.0/2.5 | Biology: 1.6/2.0 | Reproducibility: 1.6/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks whether bacterial DNA in DNA extraction kits and laboratory reagents changes the results of 16S rRNA gene amplicon and shotgun metagenomic surveys, and at what input biomass this becomes a problem. The authors take a pure *Salmonella bongori* culture (about 10⁹ CFU/ml) and make five ten-fold dilutions, giving an extraction input of roughly 10⁸ down to 10³ cells. The experiments are:

* **16S amplicons at three sites:** each site extracted the series with a different lot of the FastDNA SPIN Kit for Soil (FP). V1–V2 amplicons were made with 20 and 40 PCR cycles and sequenced on MiSeq.
* **qPCR:** 16S copy number was measured across the series using one FP lot.
* **Shotgun metagenomics with four kits:** the same series was extracted at one site with FP, MB, QIA and PSP and sequenced on MiSeq. Reads were classified with LAST/MEGAN.
* **Field case study:** 182 nasopharyngeal swabs from 20 infants, extracted with four FP lots in chronological order and sequenced by 454.

The main findings are:

* Non-*Salmonella* reads dominate by the fifth dilution (about 10³ cells) in 16S data and by the fourth dilution (about 10⁴ cells) in metagenomes.
* The qPCR signal levels off at about 500 16S copies/µl of eluate.
* Contaminant profiles differ by site/lot and by kit.
* In the infant cohort, kit lot rather than age explains the main PCoA split.

Raw reads for the dilution experiments are in ENA (ERP006737, ERP006808), with per-sample accessions listed in Table S1a/b. Analyses use published, versioned tools (mothur SOP, Perseus, Trimmomatic, LAST, MEGAN), and the main settings are reported.

The central qualitative result is well supported and has direct practical value. Reagent-derived DNA takes over sequence data from low-biomass samples, and its makeup depends on the kit. The four-kit metagenomic experiment is the strongest piece of evidence: one laboratory, one aliquot series, and four different contaminant profiles. That design argues against a shared lab-environment or diluent source. The Box 1 recommendations follow sensibly from the data.

The weaknesses are in the design and the inference:

* **No replication:** each dilution was extracted once per site or kit, so variation between lots of the same kit is never measured.
* **Confounding in the 16S experiment:** site and kit lot are fully confounded.
* **Untested contaminant sources:** the LB diluent and cross-sample barcode bleed on the multiplexed run were not tested.
* **qPCR extrapolation:** the plateau estimate lies below the lowest point of the standard curve.
* **Circular step in the case study:** removing OTUs selected *because* they associate with kit lot guarantees that kit structure disappears. That step cannot separately show that the original age signal was artefactual. The decisive evidence (re-extraction with a new lot) is cited as "manuscript in preparation".

Most of these points can be handled by reframing, re-analysis of the existing reads (for example, a mixing model of contaminant fraction against input, and cross-checking FP metagenomic and FP amplicon profiles from the same lot), and adding the swab data accession. Measuring lot-to-lot variance would need a small set of replicate extractions.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Contaminant DNA dominates sequence data once input falls below about 10³–10⁴ cells, for both amplicon and shotgun approaches: Well Supported.**  
  Figure 1a (16S, three sites, 40 cycles), Figure S1 (20 cycles) and Figure 3a (metagenomes, four kits) all show the *S. bongori* fraction falling as dilution increases. This holds across three labs and four kits. Because the input is a pure culture, any other taxon must be exogenous. The exact threshold rests on single extractions and on CFU estimated from OD₆₀₀ (1.62 taken as about 10⁹ CFU/ml). It also depends on 16S copy number per genome, which is never used to convert copies to cell-equivalents. The 10³–10⁴ figure is therefore an order-of-magnitude guide, which Box 1 appropriately presents it as.

* **Contamination comes mainly from DNA extraction kits and differs between kits and between batches: Moderately Supported (kits) / Fragile (batches).**  
  *Between kits:* the metagenomic comparison holds laboratory, operator, aliquot series and time constant. Distinct FP (Burkholderiaceae), PSP (Bradyrhizobiaceae, Chitinophagaceae) and QIA (diverse) profiles therefore point to kit-specific reagents. The water control shares few taxa with the samples, which supports this.  
  *Between batches:* the 16S experiment uses lots #38098, #15447 and #30252, one per site. The authors acknowledge that lab environment and lot are inseparable here ("may be due to differences between reagent/kit batches or contaminants introduced from the wider laboratory environment"). The abstract's statement that contamination "varies greatly ... between ... kit batches" has no within-site, multi-lot test behind it.  
  *Attribution to extraction:* 63 taxa were flagged as extraction-derived because they were absent from PCR blanks (Figure S2). That inference depends on how deeply the blanks were sequenced, which is not reported next to the claim. It also does not rule out two other sources: the fresh LB diluent (tryptone and yeast extract can carry bacterial DNA, and would scale with dilution just like kit contamination), and index or barcode cross-talk from other libraries on the same MiSeq run. The four-kit result makes LB unlikely as the dominant source, but the point should be stated explicitly.

* **Background DNA of about 500 16S copies/µl of eluate (qPCR): Moderately Supported.**  
  The plateau in Figure 2 is clear and the no-template control is negative. However:  
  * The standard curve runs from 10⁸ to 10³ copies/µl, so 500 copies/µl lies below the lowest calibrator and is extrapolated.  
  * Only one FP lot (#15447) was tested, and there is no extraction blank (kit reagents with no sample) to measure the plateau directly.  
  * The text and legend disagree: the Results say copy number is stable "at the third dilution", while the Figure 2 legend says "plateauing after four dilutions".  
  * The legend's "less than 0" for the no-template control is not interpretable as a copy number.

* **In the infant nasopharyngeal cohort, the apparent early-life founder microbiota is a kit-lot artefact: Moderately Supported, with a circular component.**  
  Figure 4b shows that lot explains the ordination at least as well as age, and the authors document chronological, non-random extraction. That makes confounding plausible and is a useful cautionary example. Figure 4c, however, is circular. OTUs were selected by metastats as associated with each lot and then removed, so the loss of clustering follows by construction. Because lot and age are confounded, the same step would also remove genuinely age-associated taxa (for example, *Acidaminococcus* is listed among OTUs driving the "right" cluster and is not an obvious reagent taxon). The independent confirmation, a re-extraction with a different lot in which the flagged OTUs disappeared, is cited only as a manuscript in preparation. Further limits:  
  * Rarefaction to 200 reads per sample gives low resolution.  
  * No multiple-testing procedure is stated for the "P < 0.01" threshold.  
  * No accession is given for the 454 data.

* **Table 1 as a reference list of likely contaminant genera: Moderately Supported as a qualitative resource, with risk of misuse.**  
  The list collects four years of negative controls across three laboratories. Footnotes cross-reference it to independent reports. But it gives no frequencies, read thresholds, kit or lot denominators, or number of controls. It also includes genera that are true human commensals or pathogens (*Streptococcus*, *Corynebacterium*, *Propionibacterium*, *Escherichia*, *Kingella*, *Enterobacter*). Used as a blacklist, it could remove real signal. The Discussion partly acknowledges this.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Separate kit-lot effects from site effects, and state the replication limits
* **WHY:** In the 16S experiment each site used one FP lot and extracted each dilution once. Batch-to-batch variation cannot be estimated, and lot cannot be told apart from lab environment.
* **WHAT:** Either reword the batch claims or add a small replicated test: two or three FP lots at one site, plus technical replicate extractions of the two most dilute samples and a reagent-only extraction blank for each lot.
* **HOW:** Using existing data, compare the FP lot #38098 metagenome (UB) with the 16S profile from UB, which used the same lot per Methods. Agreement at family level (for example, Burkholderiaceae, Bradyrhizobiaceae) across two independent assays would support a reagent origin. If new extractions are possible, report Bray–Curtis dissimilarity within lots versus between lots.

#### 2. Quantify contaminant load with a simple mixing model and fix the qPCR extrapolation
* **WHY:** The tipping point is described by eye. The qPCR background is extrapolated below the standard curve and does not use 16S copy number to convert to cell-equivalents.
* **WHAT:** Fit the observed non-*Salmonella* read fraction f_k at dilution k to f = C / (C + S₀·10⁻ᵏ) for each kit or site. Report the estimated contaminant load C (in *S. bongori* genome-equivalents) with bootstrap intervals over reads. Compare C with the qPCR plateau.
* **HOW:** Use the read counts already in Table S1a/b. For qPCR, extend the standard curve down to 10¹–10² copies/µl, or label the 500 copies/µl figure as extrapolated. Report Ct values for the no-template control (or "undetermined") instead of "less than 0". Convert to cell-equivalents using the *S. bongori* rRNA operon count.

#### 3. Rule out non-kit sources of the "contaminant" reads
* **WHY:** Fresh LB diluent and barcode cross-talk on the multiplexed MiSeq run could both produce taxa that rise in relative abundance as *S. bongori* is diluted. The ">0.1%, absent from PCR blanks" rule does not exclude either source.
* **WHAT:** Show that LB and cross-talk contribute little.
* **HOW:**  
  * Report the read depth of each PCR blank and the water control, so that "absent" can be interpreted.  
  * Estimate cross-talk by counting *S. bongori* reads in the blanks and water control, and reads from other run libraries (if any were not part of this study) in the dilution samples.  
  * If material remains, extract and sequence uninoculated LB with one kit. If not, note in the Discussion that the four-kit divergence from an identical aliquot series argues against a diluent source.

#### 4. Reframe the nasopharyngeal case study and the circular removal step
* **WHY:** Figure 4c removes OTUs chosen for their association with lot, so the loss of clustering is guaranteed. Because lot and age are confounded, the analysis cannot show whether real age-related taxa were removed along with contaminants.
* **WHAT:** Present Figure 4b as evidence of confounding, not Figure 4c as proof of artefact. Report the independent re-extraction data here, or remove the claim that contaminant absence was "confirmed".
* **HOW:**  
  * Tabulate how samples are distributed across lot × age bins to show how far the two overlap.  
  * Where they overlap, run PERMANOVA with lot and age as terms (in either order).  
  * State the multiple-testing correction used for metastats.  
  * Flag OTUs such as *Acidaminococcus* that are not typical reagent taxa.  
  * Give ENA/SRA accessions for the 182 swab libraries.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Small inconsistencies make it harder to trust the quantitative statements.
* **WHAT & HOW:**  
  * Results (qPCR) say the plateau starts "at the third dilution"; the Figure 2 legend says "after four dilutions". Reconcile them.  
  * Methods (DNA extraction) say "five-fold serial dilutions"; elsewhere the series is "five ten-fold dilutions". Correct the wording.  
  * qPCR cycling gives initial denaturation as "90°C for 3 minutes". Confirm, since 95°C is standard for this chemistry.  
  * The reverse primer is written "5-TACNVGGGTATCTAATCC"; the prime symbol is missing.  
  * ICL extracted from 500 µl and eluted in 100 µl, while UB and WTSI used 200 µl into 50 µl. Give the resulting input per site; ICL input was about 2.5× higher, which affects comparisons between sites.  
  * Table 1: add, for each genus, the number of negative controls it appeared in, the kits and lots involved, and the minimum abundance threshold. Mark taxa that are also common human commensals.  
  * Metagenomics: state the read depth of the water control. Explain how library pooling was normalised, since MB yielded fewer than 20 reads beyond dilution 3, and avoid reading read count as an approximate measure of contaminant load without that information.  
  * Discussion: the link between nitrogen fixation and nitrogen-blanketed water tanks is speculative. Label it as such.  
  * Replace "manuscript in preparation" with data that can be checked, or remove the confirmatory claim.

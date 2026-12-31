#!/usr/bin/env python3
"""WS6.1: Build canonical metadata/journal_venue_lookup.json for all journals in catalog.json."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
OUT = ROOT / "metadata" / "journal_venue_lookup.json"

STAGE_SUFFIX_RE = re.compile(r"\s*\((?:Preprint \(v1\)|Published \(vFinal\)|Preprint|Published)\)\s*$", re.I)

MDPI_EXACT = {
    "animals (basel)", "biology (basel)", "biomedicines", "biomolecules", "cancers (basel)",
    "cells", "curr issues mol biol", "diagnostics (basel)", "genes (basel)",
    "int j environ res public health", "int j mol sci", "j clin med", "j pers med",
    "life (basel)", "microorganisms", "molecules", "nutrients", "pathogens",
    "pharmaceuticals (basel)", "pharmaceutics", "plants (basel)", "vaccines (basel)",
    "viruses", "antibiotics (basel)", "antioxidants (basel)", "foods", "sensors (basel)",
    "ijms", "cancers", "genes", "biomol biomed",
}
# Note: Biomol Biomed is Bosnian Journal of Basic Medical Sciences (not MDPI)
MDPI_EXACT.discard("biomol biomed")

OTHER_MEGA_EXACT = {
    "heliyon", "medicine (baltimore)", "bmj open", "ieee access",
    "comput math methods med", "biomed res int", "dis markers",
    "j immunol res", "clin dev immunol", "health sci rep", "j multiddiscip healthc",
    "j multidiscip healthc",
}

CANONICAL_NAMES = {
    "plos one": "PLOS ONE",
    "plos biol": "PLOS Biology",
    "plos biology": "PLOS Biology",
    "plos comput biol": "PLOS Computational Biology",
    "plos computational biology": "PLOS Computational Biology",
    "plos genet": "PLOS Genetics",
    "plos genetics": "PLOS Genetics",
    "plos med": "PLOS Medicine",
    "plos medicine": "PLOS Medicine",
    "plos negl trop dis": "PLOS Neglected Tropical Diseases",
    "plos neglected tropical diseases": "PLOS Neglected Tropical Diseases",
    "plos pathog": "PLOS Pathogens",
    "plos pathogens": "PLOS Pathogens",
    "sci rep": "Scientific Reports",
    "scientific reports": "Scientific Reports",
    "nat commun": "Nature Communications",
    "nature communications": "Nature Communications",
    "nat genet": "Nature Genetics",
    "nat immunol": "Nature Immunology",
    "nature medicine": "Nature Medicine",
    "elife": "eLife",
    "front bioinform": "Frontiers in Bioinformatics",
    "frontiers in bioinformatics": "Frontiers in Bioinformatics",
    "front immunol": "Frontiers in Immunology",
    "frontiers in immunology": "Frontiers in Immunology",
    "front microbiol": "Frontiers in Microbiology",
    "frontiers in microbiology": "Frontiers in Microbiology",
    "front neurosci": "Frontiers in Neuroscience",
    "frontiers in neuroscience": "Frontiers in Neuroscience",
    "bmc bioinformatics": "BMC Bioinformatics",
    "bmc biol": "BMC Biology",
    "bmc biology": "BMC Biology",
    "bmc genomics": "BMC Genomics",
    "bmc microbiol": "BMC Microbiology",
    "bmc microbiology": "BMC Microbiology",
    "bmj glob health": "BMJ Global Health",
    "bmj global health": "BMJ Global Health",
    "br j cancer": "British Journal of Cancer",
    "british journal of cancer": "British Journal of Cancer",
    "environ health perspect": "Environmental Health Perspectives",
    "environmental health perspectives": "Environmental Health Perspectives",
    "virus evol": "Virus Evolution",
    "virus evolution": "Virus Evolution",
    "infect genet evol": "Infection, Genetics and Evolution",
    "infection, genetics and evolution : journal of molecular epidemiology and evolutionary genetics in infectious diseases": "Infection, Genetics and Evolution",
    "genet sel evol": "Genetics Selection Evolution",
    "genetics, selection, evolution : gse": "Genetics Selection Evolution",
    "molecular biology and evolution": "Molecular Biology and Evolution",
    "mol biol evol": "Molecular Biology and Evolution",
    "genome biology and evolution": "Genome Biology and Evolution",
    "genome biology": "Genome Biology",
    "genome res": "Genome Research",
    "genome research": "Genome Research",
    "proc natl acad sci u s a": "PNAS",
}


def strip_stage(j: str) -> str:
    return STAGE_SUFFIX_RE.sub("", (j or "")).strip()


def classify(base: str) -> dict:
    key = base.lower().strip()
    canon = CANONICAL_NAMES.get(key, base)
    bmc_series = key.startswith("bmc ")

    if key == "plos one":
        return {"canonical_journal": canon, "publisher_group": "PLOS ONE", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if key in ("sci rep", "scientific reports"):
        return {"canonical_journal": canon, "publisher_group": "Scientific Reports", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if key.startswith("front ") or key.startswith("frontiers "):
        return {"canonical_journal": canon, "publisher_group": "Frontiers", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if key in MDPI_EXACT or "(basel)" in key:
        return {"canonical_journal": canon, "publisher_group": "MDPI", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if key == "peerj":
        return {"canonical_journal": canon, "publisher_group": "PeerJ", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if key in OTHER_MEGA_EXACT:
        return {"canonical_journal": canon, "publisher_group": "Other Commercial Megajournal", "strict_megajournal": True, "bmc_series": False, "venue_tier": "Megajournal"}
    if bmc_series:
        return {"canonical_journal": canon, "publisher_group": "BMC", "strict_megajournal": False, "bmc_series": True, "venue_tier": "Selective / Established"}
    return {"canonical_journal": canon, "publisher_group": "Selective / Society / Academic", "strict_megajournal": False, "bmc_series": False, "venue_tier": "Selective / Established"}


def main() -> None:
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    bases = sorted(set(strip_stage(r.get("journal", "")) for r in cat["records"] if r.get("journal")))
    lookup = {}
    counts = {}
    for b in bases:
        info = classify(b)
        lookup[b.lower()] = info
        g = info["publisher_group"]
        counts[g] = counts.get(g, 0) + 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": 1,
        "description": "Canonical journal-name normalization, publisher grouping, and strict megajournal classification (addressing Avasthi 2026, doi:10.5281/zenodo.24026815). Nature Communications and specialist BMC series journals are classified as strict_megajournal=false (with bmc_series=true flagged separately).",
        "entries": lookup,
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} with {len(lookup)} normalized journal keys. Group counts:", counts)


if __name__ == "__main__":
    main()

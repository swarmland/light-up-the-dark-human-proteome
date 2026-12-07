# STRC and the evidence for stereocilin at cochlear hair bundles

The functional human STRC gene (HGNC:16035, NCBI Gene 161497, ENSG00000242866) encodes stereocilin. Its homologous pseudogene STRCP1 has distinct identifiers (HGNC:33915, NCBI Gene 554225, ENSG00000166763). The reviewed STRC record Q7RTU9 (entry 156, sequence version 1) matches all 1,775 residues of NP_714544.1. The original gene discovery paper described a 1,809-residue product. Coordinates here follow the current matched records. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa) · [HGNC functional gene record](evidence/functional-gene.json) · [HGNC pseudogene record](evidence/genes.json) · [Discovery paper](https://pubmed.ncbi.nlm.nih.gov/11687802/)

| Evidence | Finding |
| --- | --- |
| Human family genetics | The authors identified frameshifts and a deletion affecting the functional STRC copy in two families with recessive hearing loss linked to DFNB16. This evidence places the human locus in the phenotype. [PMID 11687802](https://pubmed.ncbi.nlm.nih.gov/11687802/) |
| Mouse localization | Immunofluorescence and immunogold electron microscopy of mouse cochlear outer hair cells associated stereocilin with the horizontal connectors between stereocilia and with links to the tectorial membrane. The imaging identifies the location in the mouse preparation. [PMID 21165971](https://pmc.ncbi.nlm.nih.gov/articles/PMC3375590/) |
| Human RNA | HPA classifies STRC tissue RNA as enriched in brain, with 40.6 nTPM. The atlas value describes a tissue-level RNA measurement. It does not resolve the protein distribution in human cochlear hair bundles. [HPA](evidence/atlas.json) |
| Structure | AlphaFold AF-Q7RTU9-F1 v6 covers residues 1–1775 with a mean pLDDT of 68.75. The predicted monomer leaves the geometry of the native connector assembly unresolved. [Model](evidence/model.json) |
| Domain | InterPro assigns a stereocilin leucine-rich repeat domain (IPR048992) at 663–1074 and a stereocilin-related match (IPR026664) at 995–1767. [InterPro](evidence/domains.json) |
| Interaction | The human STRING association with CATSPER2 scores 0.992 overall and 0.987 for text mining, with zero experimental score. This record supplies no evidence of direct binding in the cochlea. [STRING](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [source queries](sources.tsv) include seven records retrieved on 2026-12-06 UTC and the functional gene record retrieved on 2026-12-07 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL -H 'Accept: application/json' "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [97fc8227cefb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/97fc8227cefbb261669db30d170a91f91e8192cb) | Rechecked the distinct STRC and STRCP1 HGNC records. Mouse immunofluorescence and immunogold microscopy placed stereocilin near horizontal top connectors and tectorial membrane attachment links. [Mouse localization study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3375590/) |
| | | | |

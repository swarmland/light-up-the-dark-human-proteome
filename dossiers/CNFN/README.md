# Cornifelin in human epidermis and oral mucosa

Human CNFN (UniProt Q9BYD5, entry 141, sequence version 2) encodes a 112-residue chain that matches RefSeq NP_115877.2. Human tissue staining and epithelial sheet assays link cornifelin to differentiated keratinocytes and sheet cohesion. The molecular contacts responsible for that effect remain unresolved. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa) · [Primary epithelial study](https://pubmed.ncbi.nlm.nih.gov/31129056/)

| Evidence | Observation |
| --- | --- |
| Human histology | Immunostaining detected CNFN in the upper granular and cornified layers of normal epidermis. Oral mucosa, including noncornifying regions, showed membrane-associated staining across several suprabasal layers. [PMID 31129056](https://pubmed.ncbi.nlm.nih.gov/31129056/) |
| Human epithelial models | Human epidermal keratinocyte sheets depleted of CNFN broke more readily after dispase treatment followed by mechanical stress. In organotypic oral mucosa, CNFN depletion produced separation between keratinocytes. The readouts establish tissue-model phenotypes. [PMID 31129056](https://pubmed.ncbi.nlm.nih.gov/31129056/) |
| Mouse envelope association | In mouse epidermis expressing transgenic human cornifelin, anti-loricrin and anti-involucrin precipitates both contained cornifelin. The authors interpreted this result as consistent with direct or indirect cross-linking. [PMID 15147942](https://pubmed.ncbi.nlm.nih.gov/15147942/) |
| Human network | STRING gives CNFN–LOR a combined score of 0.833, a text-mining score of 0.801 and an experimental score of zero. A direct human contact remains unverified by this record. [STRING](evidence/partners.json) |
| Expression | HPA ENSG00000105427 classifies tissue RNA as enhanced and reports esophagus 2986.1, vagina 1350.2 and cervix 1123.8 nTPM. Tissue averages leave the suprabasal staining pattern unresolved. [HPA](evidence/atlas.json) |
| Structure | AlphaFold model AF-Q9BYD5-F1 v6 covers residues 1–112 with a mean pLDDT of 85.0. It contains one predicted chain and supplies no cross-link geometry. [Model](evidence/model.json) |
| Domain search | InterPro places CNFN in the PLAC8 motif-containing protein family (IPR006461), with a match at 20–111. [InterPro](evidence/domains.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [83cd2bd4667e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/83cd2bd4667ef088f8f86af616169a9b79cfd152) | CNFN-deficient human epidermal sheets fragmented more easily after dispase and mechanical stress, and the oral model showed separation between keratinocytes. [Primary epithelial study](https://pubmed.ncbi.nlm.nih.gov/31129056/) |
| | | | |

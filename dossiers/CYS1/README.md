# Human cystin-1 and recessive cystic kidney disease

Three human families connect biallelic CYS1 variants with a renal phenotype resembling autosomal recessive polycystic kidney disease. Mouse kidney and cell studies address how cystin contributes to the phenotype. [First patient and mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8440558/) · [Two additional families and trafficking study](https://pubmed.ncbi.nlm.nih.gov/41720266/)

| Evidence | Finding and scope |
| --- | --- |
| First human family | The initial report identified homozygous c.318+5G>A at the exon 1 donor site in a child with bilateral cortical and medullary kidney cysts and mild congenital hepatic fibrosis. A minigene assay in human collecting-duct cells lacked the normal splice product for the variant construct. [Figs. 5–6 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8440558/) |
| Subsequent human families | One proband had a homozygous deletion of approximately 24 kb encompassing the regulatory region and exon 1. Two affected siblings in a separate family carried homozygous c.4G>A (p.Gly2Ser). This study added three individuals to the previously reported splice-variant case. [Family study](https://pubmed.ncbi.nlm.nih.gov/41720266/) |
| Mouse kidney | In cpk mice, expression of tagged cystin in collecting-duct cells rescued the renal phenotype and reduced kidney Myc expression. This observation comes from the mouse model. It does not assign a Myc level to the human pedigrees. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/34521872/) |
| Cellular trafficking | Confocal imaging of mouse collecting-duct-derived cells expressing human cystin-1 showed that Gly2Ser was predominantly nuclear and excluded from cilia. The reference protein localized to cilia. In three-dimensional cultures, cystin-null cells and null cells expressing human Gly2Ser showed increased cyst formation relative to their respective controls. The Ser17 phosphorylation and localization assays support a link between charge and membrane association. [Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13056400/) |
| Candidate phosphatase | PPM1A co-purified with tagged mouse cystin Gly2Ala in affinity purification followed by mass spectrometry. Follow-up co-immunoprecipitation did not detect an association. Pharmacologic inhibition increased the endogenous cystin phospho-Ser17 signal in collecting-duct cells. Direct binding and dephosphorylation remain unresolved. [Fig. 9 and Figs. S7–S8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13056400/) |
| Structure and sequence | UniProt Q717R9 sequence version 1 matches NP_001032237.1 across 158 residues, including Gly2, Ser8 and Ser17. AlphaFold AF-Q717R9-F1 v6 covers 1–158 with mean pLDDT 64.88. The single-chain prediction supplies no measurement of membrane attachment or trafficking. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro assigns cystin-1 family IPR058884 across 1–158. HPA ENSG00000205795 reports kidney-enriched bulk RNA at 117.2 nTPM. The atlas measurement gives no readout of subcellular localization. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | The human CYS1–PKHD1 STRING association scores 0.860 combined, 0.856 in text mining and zero for experiments. This network edge and the PPM1A affinity measurement concern different partners. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven requests](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here to check the saved files. To repeat the comparisons against fresh records, use these commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b9a1015498f7](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b9a1015498f726a748268b33cfe2d850d47e3626) | The c.318+5G>A human splice-donor variant lacked the normal splice product in the collecting-duct cell minigene assay. [Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC8440558/) |
| | | | |

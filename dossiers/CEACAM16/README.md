# CEACAM16 and the tectorial membrane

Human CEACAM16 (Q2WEN9, entry 149, sequence version 2) matches all 425 residues of NP_001034302.2. Evidence linking this protein to hearing comes from a human pedigree, cellular association assays and mouse cochlear measurements. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Finding |
| --- | --- |
| Human family | Family 1070 showed autosomal dominant, postlingual hearing loss associated with CEACAM16 p.Thr140Pro (UniProt VAR_067769). Audiometry documented a bilateral sensorineural phenotype. [Human pedigree study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3054008/) |
| Cellular association | In HEK293T cell lysates, anti-V5 immunoprecipitation of V5-tagged CEACAM16 recovered myc-tagged α-tectorin. Recovery from the same cellular complex leaves the native cochlear contact geometry unresolved. [Primary coprecipitation experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC3054008/) |
| Mouse anatomy and physiology | Homozygous Ceacam16-βgal mice lacking CEACAM16 had no a well-defined striated sheet in the tectorial membrane. Spontaneous otoacoustic emissions occurred in 70% of homozygous mutants and fewer than 3% of wild-type controls. This is a mouse physiological measurement. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/25080593/) |
| Structure | AlphaFold AF-Q2WEN9-F1 v6 spans 1–425 with mean pLDDT 90.25. This model predicts a single precursor chain and provides no measurement of its arrangement within the tectorial membrane. [Model](evidence/model.json) |
| Domain | InterPro reports immunoglobulin V-set matches (IPR013106) at 32–126 and 323–421, flanking two internal immunoglobulin subtype 2 matches (IPR003598) at 144–208 and 243–300. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000213892 classifies tissue RNA as enhanced and lists pancreas at 1.9 nTPM. This tissue summary does not measure expression in individual cochlear cells. [Human Protein Atlas](evidence/atlas.json) |
| Network | The human STRING CEACAM16–TECTA edge scores 0.715 overall, 0.704 for text mining and 0.046 for experiments. The primary cellular experiment above supplies the assay context. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [b22d1d0e786d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b22d1d0e786d95c16039c9493fb3010bb10fd08e) | The family study reports cosegregation of human p.Thr140Pro with hearing loss. The separate tagged-protein experiment in HEK293T lysates recovered α-tectorin with CEACAM16. [Pedigree and Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3054008/) |
| | | | |

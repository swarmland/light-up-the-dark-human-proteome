# CLPB clinical alleles and human mitochondrial disaggregase activity

Human CLPB variants cause a recessive syndrome that can include cataracts, neutropenia and 3-methylglutaconic aciduria. Independent structural and biochemical work characterized the human mitochondrial disaggregase. [Clinical study](https://doi.org/10.1016/j.ajhg.2014.12.020) · [Structure and activity study](https://doi.org/10.1016/j.celrep.2022.111408)

| Evidence | Finding and scope |
| --- | --- |
| Human allele | The early clinical series identified c.1249C>T (p.Arg417Ter) among affected children. NM_030813.6 verifies CGA to TGA at codon 417. NP_110440.1 matches all 707 canonical residues of human Q9H078 sequence version 1. [Clinical study](https://doi.org/10.1016/j.ajhg.2014.12.020) · [Transcript](evidence/NM_030813.6.gb) · [UniProt](evidence/identity.json) |
| Human construct | Human 7TTR is a 2.96 Å cryo-EM structure. Entity positions 4–584 map to Q9H078 residues 127–707 in chains A–F. This covers the processed CLPB region, with a three-residue N-terminal extension. Arg417 maps to entity position 294. [RCSB](evidence/structure.json) · [Chain mapping](evidence/chain.json) |
| Purified-protein activity | Recombinant processed human CLPB restored activity to aggregated firefly luciferase in the disaggregation assay, typically recovering about 45% of native luciferase activity under the reported conditions. The structure study also measured ATPase activity separately. These assays establish biochemical activity in vitro. The clinical series establishes the association with disease. [2022 activity and structure study](https://doi.org/10.1016/j.celrep.2022.111408) · [Independent structural study](https://doi.org/10.1371/journal.pbio.3001987) |
| Human prediction, family, RNA and association | AF-Q9H078-F1 v6 covers 1–707 with mean pLDDT 71.75. InterPro maps the AAA+ ATPase domain IPR003593 to 373–527 and Clp C-terminal entry IPR019489 to 571–660. HPA ENSG00000162129 reports testis-enriched bulk RNA at 120.0 nTPM. Human STRING 9606.ENSP00000294053 lists CLPP with combined score 0.971 and experimental-channel score 0.707. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 10 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [8c9e26b0ca](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/8c9e26b0caea9e80dc02a754c3adfd9b972a11b9) | Replayed ten sources. Verified Arg417Ter on the human precursor and Arg417 mapping to 7TTR position 294, plus exact 707-residue match and the published disaggregation assay. |

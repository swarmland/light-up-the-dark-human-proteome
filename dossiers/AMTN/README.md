# Amelotin and enamel maturation

Human AMTN precursor Q6UX39 (entry 146, sequence version 1) matches all 209 residues of RefSeq NP_997722.1. The human family study measured mineral density in exfoliated teeth. The mouse incisor study traced the onset of maturation along a continuously growing tooth. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Finding |
| --- | --- |
| Human enamel | In a Costa Rican family with dominant hypomineralized enamel, a heterozygous deletion of AMTN exons 3–6 predicted a 92-residue in-frame deletion. Calibrated micro-CT of exfoliated primary teeth from one affected family member showed lower enamel mineral density than in control teeth. The predicted shortening and the measured tooth phenotype are distinct observations. [Human family and tooth study](https://pubmed.ncbi.nlm.nih.gov/27412008/) |
| Mouse enamel | Micro-CT of Amtn-null mandibular incisors placed the onset of enamel maturation mesial to the first molar, compared with distal to the first molar in wild-type controls. This shift is consistent with delayed maturation. The study detected no significant change in enamel thickness or volume. [Mouse maturation study](https://pubmed.ncbi.nlm.nih.gov/26620968/) |
| Structure | AlphaFold AF-Q6UX39-F1 v6 covers residues 1–209 with mean pLDDT 48.41. This low average confidence limits interpretation of the predicted geometry. The model provides no direct mineral-binding measurement. [AlphaFold records](evidence/model.json) |
| Domain search | InterPro assigns the amelotin family IPR031501 across residues 1–209. This family match supplies no boundary for a smaller functional domain. [InterPro](evidence/domains.json) |
| Human expression | HPA ENSG00000187689 classifies tissue RNA as enhanced and reports lymphoid tissue 26.5, salivary gland 6.2 and stomach 1 at 6.9 nTPM. These bulk measurements do not resolve expression during tooth development. [Human Protein Atlas](evidence/atlas.json) |
| Interaction | Human STRING assigns AMTN–ENAM a combined score of 0.987 and a text-mining score of 0.987. The experimental channel scores zero, leaving direct contact unverified by this record. [STRING channels](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [6acbefe7aad0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6acbefe7aad0360b595d68880e0594f28f18040e) | The human exon 3–6 deletion predicts a loss of 92 of 209 residues. Calibrated micro-CT measured reduced enamel mineral density in primary teeth from the affected family member. [Human study](https://doi.org/10.1093/hmg/ddw203) |
| | | | |

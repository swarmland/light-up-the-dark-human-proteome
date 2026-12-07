# CCDC66 in human and canine ocular studies

A family with cone-rod dystrophy and a family with high myopia provide different evidence for human CCDC66. The first study excluded a candidate CCDC66 variant by segregation. The second reported an association with high myopia. [Primary study records](evidence/studies.xml)

| Observation | Finding |
| --- | --- |
| Human cone-rod dystrophy | Targeted sequencing and exome sequencing of the index patient found a homozygous CCDC66 frameshift and homozygous NMNAT1 p.Asn167Ser. In the family with two affected siblings, linkage and segregation supported NMNAT1 and excluded the CCDC66 variant. The conclusion applies to this pedigree. [PMID 28369829](https://pubmed.ncbi.nlm.nih.gov/28369829/) |
| Human high myopia | CCDC66 p.Gln58Ter cosegregated with high myopia in one family. The authors also found six rare variants among 200 sporadic cases. The sporadic results leave the significance of individual variants open. The same study measured reduced proliferation and slower microtubule polymerization in CCDC66-deficient HEK293 cells. This cell model supports a hypothesis about retinal growth. [PMID 37852749](https://pubmed.ncbi.nlm.nih.gov/37852749/) |
| Canine retinal atrophy | A homozygous one-base insertion in exon 6 segregated with progressive retinal atrophy in Schapendoes dogs. Obligate carriers were heterozygous, and the affected Schapendoes retina lacked detectable CCDC66 protein in the study. [PMID 19777273](https://pubmed.ncbi.nlm.nih.gov/19777273/) |
| Human localization | Immunohistochemistry detected protein mainly in the inner segments of human, mouse and dog photoreceptors. The human observation establishes tissue localization. [PMID 19777273](https://pubmed.ncbi.nlm.nih.gov/19777273/) |
| Sequence and predicted structure | Human UniProt A2RUB6 sequence version 4 matches NP_001135419.1 over 948 residues, including glutamine at position 58. AlphaFold AF-A2RUB6-F1 v6 covers 1–948 with mean pLDDT 56.81. The mean alone cannot establish local structural accuracy. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain | The CCDC66 domain IPR040467 covers residues 412–563. The broader family entry IPR039183 spans 35–947. [InterPro](evidence/domains.json) |
| Expression | HPA classifies RNA for ENSG00000180376 as having low tissue specificity. Bulk RNA does not resolve photoreceptor compartments. [HPA](evidence/atlas.json) |
| Interaction | STRING reports an association with CCDC14 for ENSP00000378167, with combined score 0.902 and experimental channel 0.801. These scores alone cannot establish direct binding. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` from this directory to check the saved records. To repeat on fresh responses, run the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [4983748400cf](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4983748400cf3283581fe6278825b1ebd7499ed9) | The cone-rod dystrophy study excluded the CCDC66 variant by linkage and segregation in its pedigree. A separate study reported segregation of p.Gln58Ter with high myopia in one family. [Cone-rod dystrophy](https://pubmed.ncbi.nlm.nih.gov/28369829/) · [High myopia](https://pubmed.ncbi.nlm.nih.gov/37852749/) |
| | | | |

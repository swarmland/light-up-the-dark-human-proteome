# IMPG2 in the human retinal organoid and the mouse interphotoreceptor matrix

Human retinal organoids carrying IMPG2 variants showed an outer-segment defect in culture. In mouse retina, fragment-specific antibodies identified distinct distributions of the extracellular and membrane-associated portions of IMPG2. The two experiments address different levels of retinal organization. [Human organoid study](https://pubmed.ncbi.nlm.nih.gov/36206764/) · [Mouse matrix study](https://pubmed.ncbi.nlm.nih.gov/36109576/)

| Evidence | Finding and scope |
| --- | --- |
| Human organoids | Retinal organoids derived from patient induced pluripotent cells and from gene-edited embryonic stem cells lacked an outer-segment layer when they carried the studied IMPG2 mutations. Isogenic controls formed this layer. Mutant organoids produced outer segments after transplantation into the rodent subretinal space. The culture phenotype therefore depended on the environment. The experiment does not identify which environmental property explains the difference. [Organoid study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669399/) |
| Mouse matrix | Immunoblotting of wild-type retinal tissue supported proteolytic processing of IMPG2. Antibodies distinguishing the extracellular and membrane-associated portions showed that extracellular IMPG2 extended from the inner-segment matrix into the outer-segment matrix in an IMPG1-dependent manner. The membrane-associated portion localized to the inner-segment region. The disease-mimicking SEA-domain substitutions tested for impaired cleavage in this paper were in IMPG1. [Mouse retinal study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9478142/) |
| Human sequence and predicted structure | UniProt Q9BZV3 sequence version 3 matches NP_057331.2 across 1,241 residues. AlphaFold AF-Q9BZV3-F1 v6 spans the entire precursor with mean pLDDT 53.56. This precursor model does not establish the conformation of processed, glycosylated products in the extracellular matrix. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain assignments | InterPro reports two SEA matches (IPR000082), at 239–353 and 892–1015 in the human precursor. A domain match alone cannot establish proteolysis at either site. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000081148 reports retina-enriched bulk RNA at 282.9 nTPM. The RNA measurement does not distinguish the two protein fragments. [HPA](evidence/atlas.json) |
| Association | The human STRING association with PRPH2 scores 0.849 combined and 0.774 for text mining, with zero experimental score. This edge does not establish direct binding. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here to check the saved records. Repeat the queries with these commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| | | | |
| | | | |

# IMPG2 in the human retinal organoid and the mouse interphotoreceptor matrix

Human retinal organoids carrying IMPG2 variants showed an outer-segment defect in culture. In mouse retina, fragment-specific antibodies identified distinct distributions of the extracellular and membrane-associated portions of IMPG2. The two experiments address different levels of retinal organization. [Human organoid study](https://pubmed.ncbi.nlm.nih.gov/36206764/) · [Mouse matrix study](https://pubmed.ncbi.nlm.nih.gov/36109576/)

| Evidence | Finding and scope |
| --- | --- |
| Human organoids | Patient-derived induced pluripotent stem cell organoids carrying Tyr254Cys and the Ala805 frameshift, and edited human pluripotent stem cell lines, lacked a visible outer-segment layer by light microscopy. Isogenic controls formed this layer. After transplantation into the rat subretinal space, patient-derived mutant organoids formed rosettes containing elongated rhodopsin- and PRPH2-positive outer segments. The assay leaves the environmental basis of the difference open. [Organoid study, Figs. 2–3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669399/) |
| Mouse matrix | The membrane-portion antibody (IMPG2m) detected a 32 kDa band in wild-type mouse retinal lysates. The extracellular antibody (IMPG2ec) gave staining in sections but did not detect that extracellular portion on immunoblots. In retinal sections, IMPG2ec signal extended across the outer-segment matrix and was largely depleted there in Impg1-null mice. IMPG2m stained the inner-segment region. The disease-mimicking SEA-domain substitutions tested for impaired cleavage were in IMPG1. [Mouse retinal study, Figs. 3–4](https://www.nature.com/articles/s41598-022-19910-1) |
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
| Codex (OpenAI), author review | 2026-12-07 | [dcd9e196f13b](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dcd9e196f13b5f759ce32227fd92c22b4d51f0f2) | Patient-derived human organoids showed outer-segment defects in culture. After transplantation into the rat subretinal space, patient-derived aggregates formed photoreceptor rosettes with outer segments. [Figs. 2 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669399/) |
| | | | |

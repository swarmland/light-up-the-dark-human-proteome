# Human CFAP418 and the photoreceptor outer segment

Human CFAP418, published as C8orf37, is associated with recessive retinal dystrophy. Mouse photoreceptors lacking the protein develop disorganized outer-segment discs. The location of this defect and the distribution of the protein were measured in separate experiments. [Human families](https://pubmed.ncbi.nlm.nih.gov/22177090/) · [Mouse study](https://pubmed.ncbi.nlm.nih.gov/29440555/)

| Evidence | Observation and scope |
| --- | --- |
| Human genetics | Homozygosity mapping followed by sequencing identified p.Leu166Ter in one family. Further sequencing in affected families identified c.156-2A>G, p.Arg177Trp and p.Gln182Arg. Four individuals had cone-rod dystrophy and two had retinitis pigmentosa with early macular involvement. The canonical sequence has Leu166, Arg177 and Gln182. [Family study](https://pubmed.ncbi.nlm.nih.gov/22177090/) · [Canonical sequence](evidence/identity.json) |
| Antibody localization | The earlier study reported staining at the base of primary cilia in human retinal pigment epithelial cells and at the connecting-cilium base in mouse photoreceptors. A later group observed similar antibody staining in control and knockout mouse photoreceptors, raising a specificity concern for the mouse tissue result. The knockout comparison did not test the original human cell preparation. [Original study](https://pubmed.ncbi.nlm.nih.gov/22177090/) · [Later study, Fig. 9 and accompanying text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5884456/) |
| Tagged and endogenous protein | GFP- and FLAG-tagged protein expressed in knockout mouse photoreceptors at P21 was distributed through the cells with exclusion from the outer segments. Across seven 20 µm tangential sections of rat retina, the endogenous CFAP418 immunoblot profile resembled the photoreceptor marker PDC more closely than the outer-segment marker PRPH2. Portions of the inner and outer segments overlap in two sections, limiting the assay’s spatial resolution. The mouse imaging and rat biochemical measurements leave native human photoreceptor localization open. [Fig. 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC5884456/) |
| Mouse phenotype | Electron microscopy revealed abnormal disc organization during development. Immunoblots showed lower abundance of several outer-segment membrane proteins. These observations support a role in maintaining their abundance but leave the biochemical steps linking protein loss to disc morphology unresolved. [Figs. 5–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC5884456/) |
| Lipid binding | Purified His-tagged and GST-tagged CFAP418 bound phosphatidic acid and cardiolipin on membrane strips. This establishes binding under the assay conditions. The experiment provides no binding affinity or subcellular map of endogenous human protein. [Fig. 8A](https://insight.jci.org/articles/view/162621) |

## Reference records

UniProt Q96NL8 sequence version 1 matches all 207 residues of NP_808880.1. AlphaFold AF-Q96NL8-F1 v6 covers 1–207 with mean pLDDT 74.88. InterPro family IPR029239 also spans 1–207. Neither the family assignment nor the predicted chain identifies a lipid-binding site. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json)

HPA ENSG00000156172 reports low bulk tissue RNA specificity. STRING lists a human FAM161A association at 0.744 combined, with experimental and text-mining scores of 0.374 and 0.591. The aggregate edge supplies no photoreceptor-specific binding measurement. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json)

## Reproduction and review

Run `python3 verify.py evidence` from this directory. The [seven source requests](sources.tsv) were retrieved on 2026-12-06 UTC. To repeat the checks with fresh responses, use the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [cef647c62e54](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cef647c62e54d19c7eca8217abd6125072e6a49d) | Control and knockout mouse photoreceptors showed similar staining with the antibody used in the earlier study. Fig. 9 reports the separate tagged-protein imaging in mice and endogenous immunoblotting in rat retinal sections. [Mouse and rat study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5884456/) |
| | | | |

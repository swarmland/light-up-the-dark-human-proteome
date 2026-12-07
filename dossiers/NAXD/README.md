# NAXD deficiency and nicotinamide cofactor repair

NAXD uses ATP to convert S-NAD(P)HX into NAD(P)H. The separate enzyme NAXE interconverts the R and S epimers. Studies of NAXD deficiency measured hydrated NADH derivatives in patient fibroblasts and traced a downstream effect on serine synthesis in human cell models. [Original clinical and functional study](https://pubmed.ncbi.nlm.nih.gov/30576410/) · [Human cell study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11715087/)

| Evidence | Finding and scope |
| --- | --- |
| Human clinical and canonical references | The original six-person series reports clinical variants on NM_001242882.1 and NP_001229811.1, the 329-residue mitochondrial form. Current NM_001242882.2 links to the same versioned protein. UniProt Q8IW45 sequence version 1 matches the 347-residue NP_001229810.1 (NM_001242881.2), called spNAXD in the study. The 298-residue cytosolic construct starts at the shared downstream methionine (Met32 on the clinical chain and Met50 on the UniProt chain). Clinical Gly63 and Arg308 correspond to Gly81 and Arg326 on the canonical chain and Gly32 and Arg277 in the cytosolic construct. [Clinical study, Supplementary Table 1 and Fig. 3](https://orbilu.uni.lu/bitstream/10993/37920/1/VanBergen%20et%20al%20-%202018%20-%20NAXD%20deficiency_authors%20post-print.pdf#page=39) · [UniProt](evidence/identity.json) · [Canonical RefSeq](evidence/canonical.fa) · [Clinical RefSeq](evidence/clinical.fa) |
| Patient fibroblasts and rescue | LC–MS detected marked accumulation of S-NADHX, R-NADHX and cyclic NADHX in fibroblasts from cases 1, 2 and 4. Case 3 had near-threshold levels. Introducing wild-type cytosolic or mitochondrial NAXD prevented detectable accumulation in fibroblasts from cases 1 and 2. The GFP control had no rescue effect. [Original study, Fig. 2](https://pubmed.ncbi.nlm.nih.gov/30576410/) |
| Recombinant and cellular activity | Recombinant human cytosolic NAXD carrying the clinical Gly63Ser or Arg308Cys substitution had reduced maximum activity and greater loss of activity after heating than wild type. A later study found reduced de novo serine synthesis in galactose-grown NAXD-knockout HAP1 cells using isotope tracing. Purified human PHGDH was inhibited by NADHX in vitro, with the strongest inhibition from S-NADHX at the tested substrate concentration. Knockout iPSC-derived brain organoids accumulated NADHX and had less 3-phosphoserine than controls. These measurements describe the assayed preparations. [Original study, Fig. 3 and Supplementary Table 3](https://pubmed.ncbi.nlm.nih.gov/30576410/) · [Human cell study, Figs. 4 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC11715087/) |
| Prediction, family and expression | Predicted AlphaFold AF-Q8IW45-F1 v6 covers the 347-residue canonical chain, with mean pLDDT 89.31. InterPro maps the dehydratase family IPR000631 to 53–346 and the ribokinase-like superfamily IPR029056 to 50–345. HPA ENSG00000213995 reports low bulk RNA tissue specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | Human STRING gives NAXE a combined score of 0.926, a text-mining score of 0.785 and an experimental-channel score of zero in this record. The documented relationship is the complementary action of the two enzymes in cofactor repair. [STRING](evidence/partners.json) · [Human cell study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11715087/) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or follow these commands to check freshly retrieved records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [71fbf83bdd](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/71fbf83bddc3dac8743641474b650c94d04e8762) | Replayed eight source requests and verified the canonical, clinical and shared cytosolic sequence coordinates. Checked patient LC–MS and rescue, the recombinant variants, and the HAP1 and organoid endpoints against both primary studies. |
| | | | |

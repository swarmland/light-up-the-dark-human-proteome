# NACC1 Arg298Trp and neuronal assay findings

A recurrent de novo NACC1 variant was reported in seven unrelated individuals with severe neurodevelopmental findings. Isogenic human cell models and cultured mouse neurons provide complementary measurements of how the orthologous change affects neuronal phenotypes. [Original clinical study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886/) · [Human cell study](https://pubmed.ncbi.nlm.nih.gov/40910719/) · [Mouse neuron study](https://pubmed.ncbi.nlm.nih.gov/37533751/)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and reference | Schoch and colleagues found c.892C>T (p.Arg298Trp) de novo in seven probands, six constitutional and one mosaic. Cataracts were reported in five of seven. The archived NM_052876.3 coding triplet is CGG, which becomes TGG after the substitution. NP_443108.1 is the 527-residue reference shared by that transcript, current NM_052876.4 and reviewed UniProt Q96RE7 v1. [Cohort and phenotype table](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886/) · [Archived transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Isogenic human cell model | Control, heterozygous and homozygous human embryonic stem cell lines were differentiated toward cortical neurons. The mutant neurons had a more ventral expression signature by RNA-seq and RT-qPCR. A separate functional assay found altered adhesion of neural stem cells to collagen I and IV. [Human model study](https://doi.org/10.1093/hmg/ddaf141) |
| Mouse electrophysiology | Human Arg298 and mouse Arg284 occupy the same position in the conserved segment DEQYRQICNMYTMYS. Autaptic Nacc1 heterozygous mouse hippocampal neurons expressing Arg284Trp had reduced evoked excitatory postsynaptic current amplitude and reduced glutamate-evoked currents compared with wild-type Nacc1 expression. [Mouse study, Fig. 1 and Supp. Fig. S1A](https://www.frontiersin.org/journals/molecular-neuroscience/articles/10.3389/fnmol.2023.1115880/full) · [Mouse RefSeq](evidence/mouse.fa) |
| Human DNA-bound structure | Human 8YZS is a 2.31 Å X-ray structure of the BEN domain with a DNA oligonucleotide containing CATG. The four deposited protein chains map to human residues 341–477 after the two leading construct residues. Human Arg298 is upstream of this mapped segment. A separate biochemical study used binding measurements to establish sequence preference of the human BEN domain. [Crystal study](https://doi.org/10.1093/nar/gkae762) · [Binding study](https://pubmed.ncbi.nlm.nih.gov/33327466/) · [Entry](evidence/structure.json) · [Protein](evidence/chain.json) · [DNA](evidence/dna.json) |
| Human prediction, domains and expression | Predicted AF-Q96RE7-F1 v6 spans residues 1–527 with mean pLDDT 63.06. InterPro reports BTB/POZ IPR000210 at 20–124 and BEN IPR018379 at 374–471. HPA ENSG00000160877 reports low specificity across bulk tissue RNA. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | Human STRING reports NANOG with combined, experimental-channel and text-mining scores of 0.957, 0.948 and 0.210. The reported human cortical and mouse hippocampal assays above measured separate outcomes. [STRING](evidence/partners.json) |

## Reproduction and review

The [twelve source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [fad80f8477](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fad80f84777888a538aedf43ffb2cec3b70f94dc) | Replayed twelve public source requests. Confirmed NP_443108.1, the archived CGG-to-TGG allele, the conserved mouse Arg284 region, the 8YZS BEN construct and DNA. Checked the original probands and the human expression and mouse electrophysiology endpoints. |

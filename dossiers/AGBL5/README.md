# AGBL5 retinal disease and CCP5 branch deglutamylation

Human biallelic AGBL5 variants are associated with recessive retinitis pigmentosa. CCP5 cleaves branch glutamates from tubulin tail substrates, and Ccp5 loss in mice alters photoreceptor cilium architecture. The human pedigrees, enzyme assays and mouse imaging each address a different part of that evidence. [Human genetics](https://pubmed.ncbi.nlm.nih.gov/27842159/) · [Enzyme and structure study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13769276/) · [Mouse retinal study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11649768/)

| Evidence | Finding and scope |
| --- | --- |
| Human pedigree and reference | The early reports linked AGBL5 variants to recessive retinitis pigmentosa in separate families. In the later cohort, homozygous NM_021831.6:c.170G>A (p.Trp57Ter) segregated with disease in two unrelated families, F4 and F5. UniProt Q8NDL9 sequence version 1 matches all 886 residues of the linked human RefSeq NP_068603.4, including Trp57. [Initial families](https://pubmed.ncbi.nlm.nih.gov/26720455/) · [Independent families](https://pubmed.ncbi.nlm.nih.gov/27842159/) · [Trp57Ter study, Fig. 1d–e and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12185745/) · [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) |
| Measured substrate activity | Mass spectrometry using purified full-length recombinant human CCP5 measured removal of a single glutamate branch from tested alpha- and beta-tubulin tail peptides. The tested alpha-linked diglutamate chain showed no detectable turnover in that assay. The human 2–605 core and the loop-replacement construct retained the reported monoglutamate preference. [Enzyme study, Fig. 1 and Extended Data Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13769276/) |
| Experimental structure and human prediction | The 2.30 Å X-ray entry 8V3N contains human CCP5 bound to the Glu-P-Glu transition-state analog. The 524-residue deposited chain A has an extra N-terminal Asn followed by human residues 2–338 and 425–605 joined by SGSGG, with catalytic Glu516 replaced by Ala. Predicted AlphaFold AF-Q8NDL9-F1 v6 spans the full 886-residue human sequence with mean pLDDT 69.81. [Crystal study methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13769276/) · [RCSB entry](evidence/structure.json) · [Deposited chain](evidence/chain.json) · [AlphaFold](evidence/model.json) |
| Mouse photoreceptors | Ultrastructure expansion microscopy in Ccp5-null mice showed increased, distally extended GT335 glutamylation signal and longer POC5-defined connecting cilia. The study also observed loss of the bulge region and distal axoneme abnormalities. These are knockout mouse phenotypes. The human retina specimens served to map markers in human photoreceptors. [Retinal study, Figs. 3–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11649768/) |
| Domain and expression | InterPro maps the M14 carboxypeptidase match IPR000834 to 157–570, the CCP5 catalytic domain IPR034286 to 183–574 and the cytosolic carboxypeptidase N-terminal match IPR040626 to 10–140. HPA ENSG00000084693 reports group-enriched bulk RNA in parathyroid gland and testis, at 46.9 and 180.4 nTPM respectively. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING assigns TUBA1B a combined score of 0.906, an experimental-channel score of 0.900 and a text-mining score of 0.086. The peptide substrate measurements are reported in the enzyme study. [STRING](evidence/partners.json) · [Enzyme study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13769276/) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or follow these commands to check freshly retrieved records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [bc4dfe159e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/bc4dfe159e2c3e4f26d38187ffc3dde7f0389d57) | Replayed nine source requests, verified the full 886-residue human reference and reconstructed all 524 deposited 8V3N chain residues. Checked the two Trp57Ter families, the human peptide assay and the mouse imaging phenotypes against the primary studies. |
| | | | |

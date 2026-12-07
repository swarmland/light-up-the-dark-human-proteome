# SLC25A46 optic atrophy alleles and mitochondrial imaging

Biallelic human SLC25A46 variants were reported in optic atrophy with peripheral neuropathy and in Leigh syndrome. Patient fibroblasts and isogenic re-expression experiments measured effects on mitochondrial network connectivity, cristae and lipid abundance. [Optic atrophy cohort](https://pubmed.ncbi.nlm.nih.gov/26168012/) · [Leigh syndrome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5009808/) · [Comparative fibroblast models](https://pmc.ncbi.nlm.nih.gov/articles/PMC10052876/)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and reference | Abrams and colleagues reported homozygous c.1018C>T (p.Arg340Cys) in the Sardinian family with optic atrophy and neuropathy. On NM_138773.4 the substitution changes CGC to TGC. NP_620128.1 and reviewed UniProt Q96AG3 sequence version 1 are identical across 418 residues. [Original cohort, Fig. 1](https://doi.org/10.1038/ng.3354) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/372242/) · [Transcript](evidence/transcript.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Patient-cell morphology | Abrams et al. observed a more interconnected mitochondrial network in fibroblasts from the Arg340Cys homozygote compared with an unaffected heterozygous sibling and a separate control. Janer et al. reported hyperfusion, shortened cristae and impaired respiration in fibroblasts from a separate Leigh syndrome case with homozygous Thr142Ile. [Abrams et al., Fig. 4](https://doi.org/10.1038/ng.3354) · [Janer et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5009808/) |
| Network connectivity and cristae rescue | An immortalized human fibroblast knockout line showed a fragmented mitochondrial network and reduced connectivity by matrix photoactivation. Re-expression of Thr142Ile, Arg257Gln or Glu335Asp gave an interconnected, hyperfused network. Transmission electron microscopy documented cristae abnormalities in the knockout and all three variant lines. Wild-type re-expression rescued the ultrastructural phenotype. [Schuettpelz et al., Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10052876/) |
| Lipid abundance and association | The same comparative fibroblast study measured mitochondrial lipids by mass spectrometry and found reduced cardiolipin in the knockout, with recovery after wild-type re-expression. Co-immunoprecipitation detected associations with proteins including MFN2 and OPA1. These experiments quantify abundance and co-recovery in the reported preparations. STRING reports MFN2 with combined score 0.766 and experimental-channel score 0.526. [Fibroblast study, Figs. 4 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC10052876/) · [STRING](evidence/partners.json) |
| Human structural coverage | Predicted AF-Q96AG3-F1 v6 spans residues 1–418 and has mean pLDDT 73.94. The 2.90 Å experiment 8TMU records residues 98–107 as a short peptide bound to HLA-B and supplies structural coverage for that peptide in the HLA context. [AlphaFold](evidence/model.json) · [RCSB entry](evidence/structure.json) · [Peptide entity](evidence/peptide.json) |
| Family and tissue RNA | InterPro places the mitochondrial carrier superfamily IPR023395 at 77–413 and SLC25A46 IPR039158 at 1–417. HPA ENSG00000164209 reports low tissue specificity in bulk RNA. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |

## Reproduction and review

The [ten source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [64ab933fc0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/64ab933fc0bcc07945af816bea362080fa78f59c) | Replayed ten public requests. Verified the 418-residue human reference, clinical CGC-to-TGC substitution and the 8TMU ten-residue peptide. Checked the original fibroblast family, separate Leigh syndrome case, and variant-specific connectivity, cristae and lipid readouts. |

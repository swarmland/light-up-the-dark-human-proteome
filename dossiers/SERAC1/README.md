# SERAC1 MEGDEL alleles and patient phosphatidylglycerol profiles

Human SERAC1 deficiency causes a recessive disorder associated with deafness, dystonia and 3-methylglutaconic aciduria. The discovery study measured altered phosphatidylglycerol species in patient fibroblasts and partial correction after re-expression of wild-type SERAC1. [Discovery study](https://doi.org/10.1038/ng.2325) · [Independent clinical study](https://pubmed.ncbi.nlm.nih.gov/23401890/)

| Evidence | Finding and scope |
| --- | --- |
| Original human allele | The discovery cohort included a proband homozygous for c.1403+1G>C from unaffected heterozygous parents. Patient fibroblast RT-PCR showed exon 13 skipping. On NM_032861.4, exon 13 spans transcript bases 1433–1527, ending at coding base 1403. The exon matches NG_032889.1:g.55460–55554, followed by the GT splice donor beginning at g.55555. The transcript encodes NP_116250.3, identical to the reviewed 654-residue Q96JX3 v1. [Wortmann et al. and supplement](https://doi.org/10.1038/ng.2325) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/430610/) · [Transcript](evidence/transcript.gb) · [Genomic interval](evidence/splice-reference.fa) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Lipid profiles and complementation | Patient fibroblasts had elevated phosphatidylglycerol 34:1 and reduced phosphatidylglycerol 36:1, with altered cardiolipin species. Wild-type human SERAC1 complementation partially normalized the mean PG 34:1 to PG 36:1 ratio. These are abundance and rescue measurements in cells. Identification of a specific direct catalytic reaction would require a separate activity measurement. [Wortmann et al., including the complementation in Fig. 5](https://doi.org/10.1038/ng.2325) |
| Distinct mitochondrial evidence | In a separate severe neonatal case with a homozygous truncating variant, Fellman and colleagues observed fragmented mitochondrial networks and altered cristae in patient-derived fibroblasts. These imaging results report organelle morphology in that case. [Fellman et al.](https://pubmed.ncbi.nlm.nih.gov/34751152/) |
| Human prediction and domains | Predicted AF-Q96JX3-F1 v6 spans residues 1–654 with mean pLDDT 78.31. InterPro maps the alpha/beta hydrolase fold IPR029058 to 392–647 and the SERAC1 family IPR052374 to 338–652. These computational annotations describe predicted structure and family. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| RNA and association database | HPA ENSG00000122335 reports low tissue specificity across bulk RNA samples. The human STRING query reports AGK with a combined score of 0.604, text-mining score of 0.584 and experimental-channel score of zero. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [db3fe7c367](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/db3fe7c367b55e1583dcd84d2aba3183652ae107) | Replayed nine source requests. Verified all 654 residues and aligned the full 95-base exon to the genomic splice donor. Checked original segregation and RT-PCR, partial correction of the patient lipid ratio, and the distinct neonatal imaging study. |

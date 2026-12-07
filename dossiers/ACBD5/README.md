# ACBD5 retinal disease and peroxisomal fatty-acid metabolism

Human ACBD5 deficiency is associated with retinal dystrophy and leukodystrophy. Patient-cell experiments measured reduced peroxisomal very-long-chain fatty-acid (VLCFA) β-oxidation. Separate biochemical assays examined acyl-CoA binding. [Ferdinandusse et al.](https://doi.org/10.1136/jmedgenet-2016-104132) · [Yagita et al.](https://doi.org/10.1074/jbc.M116.760090)

| Evidence | Finding and scope |
| --- | --- |
| Human truncating allele and isoform | Bartlett et al. reported homozygous c.1467G>A (p.Trp489Ter) in an adult with retinal dystrophy and leukodystrophy. On NM_145698.5, coding base 1467 changes TGG to TGA in the 525-residue NP_663736.2 isoform. Trp489 maps to position 498 on the 534-residue UniProt canonical Q5T8D3 sequence, which matches NP_001339500.1 from NM_001352571.1. The two proteins share their final 362 residues. [Bartlett et al.](https://pubmed.ncbi.nlm.nih.gov/33427402/) · [ClinGen allele curation](https://search.clinicalgenome.org/kb/gene-validity/CGGV%3Aassertion_8ac052f6-de8d-4c14-adf2-bbecb624defd-2024-06-21T160000.000Z) · [525-residue transcript](evidence/NM_145698.5.gb) · [534-residue transcript](evidence/NM_001352571.1.gb) · [UniProt](evidence/identity.json) |
| Patient-cell VLCFA measurements | In a distinct patient with a biallelic rearrangement affecting exons 7 and 8, Ferdinandusse et al. measured reduced C26:0 β-oxidation in cultured skin fibroblasts. Wild-type ACBD5 complementation restored the measured VLCFA metabolism phenotype. These results concern peroxisomal substrate metabolism in cells. [Ferdinandusse et al.](https://doi.org/10.1136/jmedgenet-2016-104132) |
| Independent binding evidence | Yagita et al. measured C16:0-CoA binding to soluble ACBD5 and greater apparent affinity for C26:0-CoA in competition. The acyl-CoA-binding domain was required for the measured association. These experiments test binding. How ACBD5 supplies substrate to the peroxisome remains a mechanism inferred from the binding and cellular readouts. [Yagita et al., Fig. 8](https://doi.org/10.1074/jbc.M116.760090) |
| Human experimental and predicted structure | X-ray structure 3FLV at 1.70 Å contains two copies of the human acyl-CoA-binding domain fragment in chains A and B. SIFTS aligns entity positions 24–119 with canonical residues 41–136. Predicted AF-Q5T8D3-F1 v6 covers 1–534 with mean pLDDT 56.69. [RCSB entry](evidence/structure.json) · [Chain mapping](evidence/chain.json) · [AlphaFold](evidence/model.json) |
| Human family, RNA and associations | InterPro maps the acyl-CoA-binding entry IPR000582 to 41–130 and ACBD5 family IPR016347 to 34–534. HPA ENSG00000107897 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000365049 lists VAPA with combined association score 0.989 and experimental-channel score 0.973. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Saved GenBank and FASTA responses have trailing whitespace trimmed. Run `python3 verify.py evidence` from this directory against saved records, or run the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [c8ca798b72](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c8ca798b727ae298f7aa61d96eea40149dfd4795) | Replayed eleven sources. Checked both isoform sequences and the Trp489Ter to canonical Trp498 mapping, the human 3FLV domain fragment, and separate VLCFA patient-cell and acyl-CoA binding reports. |

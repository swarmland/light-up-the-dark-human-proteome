# DNAJC30 optic neuropathy and complex I subunit turnover

Human biallelic DNAJC30 variants cause a recessive form of Leber hereditary optic neuropathy. Patient-cell experiments measured complex I–dependent respiration and subunit turnover. [Stenton et al.](https://doi.org/10.1172/JCI138267)

| Evidence | Finding and scope |
| --- | --- |
| Human allele | Stenton et al. identified recurrent homozygous c.152A>G (p.Tyr51Cys) in affected families. NM_032317.3 verifies TAT to TGT at codon 51 and encodes NP_115693.2, identical across 226 residues to UniProt Q96LL9 sequence version 3. An independent cohort confirmed the founder association. [Discovery study](https://doi.org/10.1172/JCI138267) · [Follow-up cohort](https://doi.org/10.1136/jmedgenet-2021-108235) · [Transcript](evidence/NM_032317.3.gb) · [UniProt](evidence/identity.json) |
| Patient-cell measurements | Stenton et al. observed reduced complex I–dependent respiration with rescue after expression of wild-type DNAJC30. Pulse-labeling of complex I subunits found mean 12-hour turnover of 16.8% for the high-turnover group in recessive LHON fibroblasts versus 33.6% in controls. These cell assays support the authors' inference that DNAJC30 contributes to subunit exchange in complex I repair. [Discovery study](https://doi.org/10.1172/JCI138267) |
| Human J-domain structure | Solution NMR entry 2YUA chain A maps construct positions 8–93 to human Q96LL9 residues 39–124. Tyr51 maps to entity position 20. The deposited 99-residue construct contains the J-domain segment and flanking construct residues. [RCSB structure](evidence/structure.json) · [SIFTS and chain](evidence/chain.json) |
| Human prediction and family | AF-Q96LL9-F1 v6 spans 1–226 with mean pLDDT 71.44. InterPro maps the DnaJ domain IPR001623 to 48–114 and J-domain superfamily IPR036869 to 46–122. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association | HPA ENSG00000176410 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000378605 reports NDUFA7 with combined score 0.991 and experimental-channel score 0.988. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 10 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b7981919b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b7981919b082a4e545069be621221c22ce8445b7) | Replayed ten public records. Verified Tyr51Cys, all 226 reference residues, the Tyr51 entity position in human 2YUA and the patient fibroblast respiration and subunit turnover results. |

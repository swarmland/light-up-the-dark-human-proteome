# TTC26 / IFT56 biliary ciliopathy and patient ciliary readouts

Shaheen et al. identified biallelic TTC26 variants in a multisystem ciliopathy with severe neonatal cholestasis. The human gene is also called IFT56. Patient cilium measurements and developmental mouse expression provide distinct observations. [Primary study](https://doi.org/10.1002/hep.30982) · [NCBI gene](https://www.ncbi.nlm.nih.gov/gene/79989)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and isoforms | The discovery cohort included homozygous c.788A>G (p.Asn263Ser) in four affected individuals sharing a haplotype. NM_024926.4 confirms AAT to AGT. On the shorter NM_001144923.3 isoform the same codon is at Asn232, c.695A>G. The canonical NP_079202.2 sequence matches all 554 residues of reviewed A0AVF1 sequence version 1. [Shaheen et al.](https://doi.org/10.1002/hep.30982) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/RCV001727843.1/) · [Canonical transcript](evidence/NM_024926.4.gb) · [Alternate transcript](evidence/NM_001144923.3.gb) |
| Patient cilia and mouse expression | The original study reported variable cilium lengths, atypical IFT-B staining and dysregulated Sonic Hedgehog signaling in TTC26-mutant patient cells. Embryonic mouse liver showed strong Ttc26 expression in the developing biliary system. That localization helps specify the tissue setting, while the patient-cell assays report cilium properties and signaling. [Shaheen et al.](https://doi.org/10.1002/hep.30982) |
| Human prediction and family | AF-A0AVF1-F1 v6 spans 1–554 with mean pLDDT 91.56. InterPro maps the TTC26 family IPR030511 to 1–553 and TPR entry IPR064053 to 61–553. [UniProt](evidence/identity.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and associations | HPA ENSG00000105948 reports low bulk RNA tissue specificity. Human STRING 9606.ENSP00000419279 lists IFT81 with combined score 0.999 and experimental-channel score 0.969. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 9 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [5453c7b1ec](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5453c7b1ecfc2f784509f1d564a3f8bea1de4861) | Replayed nine public sources. Verified the 554-residue reference and the Asn263 and Asn232 isoform mappings. Reviewed the human cholestasis and patient-cell cilia findings separately from mouse liver expression. |

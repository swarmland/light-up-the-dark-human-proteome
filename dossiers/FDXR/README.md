# FDXR optic atrophy and patient-cell respiratory measurements

Recessive FDXR variants were identified in families with optic atrophy and other sensory or neurological findings. Patient fibroblasts provide direct evidence for altered reductase abundance and mitochondrial respiratory function. [Peng et al.](https://doi.org/10.1093/hmg/ddx377) · [Independent sensory neuropathy cohort](https://doi.org/10.1016/j.ajhg.2017.09.007)

| Evidence | Finding and scope |
| --- | --- |
| Human pedigree and primary allele | Peng et al. reported homozygous c.1174C>T (p.Arg392Trp) in family 1. Archived NM_004110.5 and current NM_004110.6 both encode the 497-residue NP_004101.3 isoform with CGG at codon 392, changing to TGG. The current 491-residue NM_024417.5 transcript instead places that codon at c.1156–1158, or Arg386. [Family 1 and variant](https://doi.org/10.1093/hmg/ddx377) · [Archived clinical transcript](evidence/NM_004110.5.gb) · [Current 497-residue transcript](evidence/NM_004110.6.gb) · [Current 491-residue transcript](evidence/NM_024417.5.gb) |
| Human sequence versions | Reviewed P22570 sequence version 3 is identical to the archived 491-residue NP_077728.2 encoded by NM_024417.3. Current 491-residue NP_077728.3 differs at position 123, Gln in the current RefSeq and Arg in UniProt and the archived record. The 497-residue product also contains ALLLCQ after residue 203 relative to the 491-residue form. [UniProt](evidence/identity.json) · [Archived protein](evidence/canonical.fa) · [Archived transcript](evidence/NM_024417.3.gb) |
| Patient fibroblast assays | Peng et al. measured reduced FDXR protein in fibroblasts from family 1 individual II-2 carrying homozygous Arg392Trp. ATP-linked, maximal and reserve-capacity oxygen consumption were lower than control and improved with wild-type FDXR complementation. These are respiratory measurements in the patient's cultured cells. [Peng et al., Fig. 2](https://doi.org/10.1093/hmg/ddx377) |
| Human prediction and animal crystal | The clinical paper modeled human FDXR using bovine structures including 1CJC. The 1.70 Å experimental 1CJC entry is bovine, with chain A mapped to UniProt P08165 residues 33–492. Predicted human AF-P22570-F1 v6 spans 1–491 with mean pLDDT 92.12. [Clinical paper](https://doi.org/10.1093/hmg/ddx377) · [Bovine entry](evidence/bovine.json) · [Bovine chain](evidence/bovine-chain.json) · [Human AlphaFold model](evidence/model.json) |
| Human family, tissue RNA and associations | InterPro IPR021163 maps the adrenodoxin-type reductase family to residues 34–489. HPA ENSG00000161513 reports adrenal gland-enriched bulk RNA at 339.7 nTPM. Human STRING 9606.ENSP00000416515 reports FDX1 combined score 0.999 and experimental-channel score 0.908. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [thirteen requests](sources.tsv) were retrieved on 2026-12-07 UTC. Archived FASTA and GenBank files have trailing whitespace trimmed. Run `python3 verify.py evidence` to check saved evidence or use these commands for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [59179b61df](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/59179b61df213ac86ad7b36abd4da7ecb1cafac8) | Replayed thirteen sources and verified the archived 491-residue match, current RefSeq Arg123/Gln123 discrepancy, Arg392 versus Arg386 isoform coordinates, bovine structural template and original patient fibroblast respiratory readouts. |

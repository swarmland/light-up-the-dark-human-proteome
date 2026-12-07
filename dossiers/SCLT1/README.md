# SCLT1 splice-site variant and centriole distal appendages

An early human ciliopathy report identified a homozygous SCLT1 splice-site variant in an individual with severe oral-facial-digital features. Independent cell and mouse studies mapped SCLT1 to the centriole distal appendages and measured its contribution to ciliogenesis. [Adly et al.](https://doi.org/10.1002/humu.22477) · [Tanos et al.](https://doi.org/10.1101/gad.207043.112)

| Evidence | Finding and scope |
| --- | --- |
| Human donor and observed splice change | Adly et al. reported homozygous c.290+2T>C in an individual with microcephaly, midline cleft and severe eye findings, along with exon 5 skipping on transcript analysis. NM_144643.4 exon 5 spans transcript bases 671–726 and coding bases 235–290. Its 56 bases match NG_034202.2:g.59443–59498. The next two bases, GT, place the reported change at g.59500, giving GC. Skipping the exon predicts p.Lys79ValfsTer4. NP_653244.2 matches all 688 residues of reviewed Q96NL6 sequence version 2. [Human study](https://doi.org/10.1002/humu.22477) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/139612/) · [Transcript](evidence/NM_144643.4.gb) · [Genomic fragment](evidence/splice-reference.fa) |
| Independent localization and model perturbation | Centrosome proteomics and super-resolution microscopy identified SCLT1 at centriole distal appendages. A mouse study separately measured reduced hindlimb ciliogenesis and defective distal appendage assembly after loss of Sclt1. [Tanos et al.](https://doi.org/10.1101/gad.207043.112) · [Mouse limb study](https://doi.org/10.3389/fcell.2022.1058895) |
| Human model and family | AF-Q96NL6-F1 v6 spans 1–688 with mean pLDDT 82.12. InterPro assigns SCLT1 family IPR038911 to 1–688. [UniProt](evidence/identity.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association | HPA ENSG00000151466 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000281142 lists CEP83 with combined score 0.991 and experimental-channel score zero. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [24629cc719](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/24629cc719816da1737b0e9e2a84ff3894162709) | Replayed nine records. Verified all 688 residues, the exact 56-base exon 5 sequence and donor alignment, and the predicted fourth altered codon stop. Checked human RNA evidence and independent distal appendage assays. |

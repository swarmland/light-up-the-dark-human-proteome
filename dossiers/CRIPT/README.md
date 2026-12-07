# CRIPT growth phenotypes and binding to PSD-95 PDZ3

Human biallelic CRIPT variants were reported in individuals with growth restriction and developmental findings. An experimental structure shows a short CRIPT-derived tail peptide bound to rat PSD-95. The original cell and brain studies separately measured association and localization. [Early growth restriction study](https://pubmed.ncbi.nlm.nih.gov/24389050/) · [Compound-heterozygous proband](https://pubmed.ncbi.nlm.nih.gov/27250922/) · [Binding and localization study](https://pubmed.ncbi.nlm.nih.gov/9581762/)

| Evidence | Finding and scope |
| --- | --- |
| Directly genotyped human case | Leduc and colleagues reported a proband with postnatal growth delay and developmental delay who inherited c.8G>A (p.Cys3Tyr) from her mother and a 1,331-base deletion spanning exon 1 from her father. On current NM_014171.6, the Cys3 codon is TGC, which becomes TAC. The current and archived NM_014171.4 transcripts translate to the 101-residue protein matching NP_054890.1 and reviewed UniProt Q9P021 v1. [Clinical case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5725961/) · [Current transcript](evidence/transcript.gb) · [Archived transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Inferred family genotype | In the earlier study, a deceased proband from family PD_F5 had no banked DNA. Both parents carried NM_014171.4:c.141delT. The archived sequence verifies a T at coding base 141, in the Phe47 codon. The proposed homozygous genotype for that proband rests on the parental results and family evidence. [Shaheen et al.](https://doi.org/10.1101/gr.160572.113) |
| PDZ3-bound peptide | The 1BE9 X-ray structure reports 1.82 Å resolution. Chain A is rat PSD-95 PDZ3 and chain B is a five-residue CRIPT-derived peptide matching human residues 97–101. The structure shows how the terminal residues engage the PDZ pocket in that construct. [Doyle et al.](https://pubmed.ncbi.nlm.nih.gov/8674113/) · [Entry](evidence/structure.json) · [Rat PDZ construct](evidence/pdz.json) · [Peptide](evidence/peptide.json) |
| Localization and association assays | Niethammer and colleagues reported CRIPT and PSD-95 colocalization at brain postsynaptic densities and co-immunoprecipitation with PSD-95 and tubulin. Their binding experiments assigned recognition to CRIPT's C terminus and PSD-95 PDZ3. These measurements report association in the assayed preparations and localization in brain material. [Niethammer et al.](https://pubmed.ncbi.nlm.nih.gov/9581762/) |
| Human model, family and tissue | AF-Q9P021-F1 v6 predicts residues 1–101 with mean pLDDT 78.75. InterPro maps the CRIPT family IPR019367 to 1–100. HPA ENSG00000119878 reports low tissue specificity in bulk RNA. Human STRING reports DLG4 (PSD-95) with a combined score of 0.996 and experimental-channel score of 0.982. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [5cea3c4196](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5cea3c4196e656a2c7763793bada287ea49401c2) | Replayed twelve public requests after a transient NCBI limit. Verified the 101-residue canonical sequence and both clinical coordinates and mapped the exact short 1BE9 ligand. Checked the directly genotyped compound-heterozygous case, the earlier inferred case, and the separate crystal and localization studies. |

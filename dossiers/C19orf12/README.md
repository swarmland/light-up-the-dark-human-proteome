# C19orf12 frameshift numbering and MPAN evidence

Hartig et al. identified an 11-base C19orf12 deletion in people with mitochondrial membrane protein-associated neurodegeneration (MPAN). The original report used a 152-residue form. Current MANE Select numbering uses a 141-residue form. Both references identify the same deletion and altered reading frame. [Hartig et al.](https://doi.org/10.1016/j.ajhg.2011.09.007)

| Evidence | Finding and scope |
| --- | --- |
| Human reference and original allele | The discovery report described c.204_214del (p.Gly69ArgfsTer10). Archived NM_001031726.3 encodes NP_001026896.2, whose final 141 residues match Q9NSK7 sequence version 4 and NP_113636.2 exactly. The corresponding change on current NM_031448.6 is c.171_181del (p.Gly58ArgfsTer10). Both references lose the same 11 bases. The preceding Val codon stays synonymous and the first changed amino acid is Gly to Arg, followed by a stop at the tenth position of the altered reading frame. [Primary study, Fig. 2](https://doi.org/10.1016/j.ajhg.2011.09.007) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/31155/) · [Archived transcript](evidence/NM_001031726.3.gb) · [Current transcript](evidence/NM_031448.6.gb) · [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) |
| Protein presence and localization | Hartig et al. reported absent C19orf12 immunoblot signal in fibroblasts from patients carrying the deletion, with blood transcript measurements preserved. A C19orf12-GFP fusion overlapped a mitochondrial marker in fibroblast images. These assays measure protein detection and localization. [Hartig et al., Fig. 6 and Fig. S2](https://doi.org/10.1016/j.ajhg.2011.09.007) |
| Human clinical findings | The original cohort showed T2 hypointensity in the globus pallidus and substantia nigra in all 24 C19orf12 cases. A separate clinical cohort described prominent Lewy body pathology in patients with MPAN. The molecular link between C19orf12 and those tissue findings remains unresolved in these studies. [Hartig et al., Fig. 4](https://doi.org/10.1016/j.ajhg.2011.09.007) · [Hogarth et al.](https://pubmed.ncbi.nlm.nih.gov/23269600/) |
| Human model and family | The AF-Q9NSK7-F1 v6 canonical prediction matches 1–141 with mean pLDDT 60.06. InterPro assigns the C19orf12 family IPR033369 at 1–141. These records provide predicted and classification evidence. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and associations | HPA ENSG00000131943 reports low bulk RNA tissue specificity. Human STRING 9606.ENSP00000376103 lists PLA2G6 with combined score 0.842 and text-mining score 0.833. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. The saved FASTA and GenBank records have trailing whitespace trimmed. Run `python3 verify.py evidence` here to verify saved responses, or replay with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [d5164ef62c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d5164ef62c9569e142c52e13f8e3dc58f7447841) | Replayed nine sources and matched all 141 residues. Both versioned transcripts verified the same 11-base deletion and tenth-codon stop. Reviewed the original patient MRI, immunoblot and separate fusion localization evidence. |

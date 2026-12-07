# MSMO1 deficiency and measured C4-methylsterols

MSMO1, historically SC4MOL, participates in cholesterol biosynthesis. The original human deficiency report linked two inherited missense alleles to accumulation of specific plasma sterols. An independent patient report reproduced the sterol-class findings. [He et al.](https://doi.org/10.1172/JCI42650) · [Frisso et al.](https://doi.org/10.1016/j.ymgme.2017.06.013)

| Evidence | Finding and scope |
| --- | --- |
| Original human family | He et al. identified a paternal c.519T>A (p.His173Gln) allele and a maternal c.731A>G (p.Tyr244Cys) allele in a patient with psoriasiform dermatitis, microcephaly and congenital cataracts. On the archived NM_006745.3 reference available in 2011 and the current MANE Select NM_006745.5, the changes are CAT to CAA and TAT to TGT. Both transcripts encode NP_006736.1, which matches reviewed human UniProt Q15800 sequence version 1 at all 293 residues. [He et al., Fig. 2E](https://doi.org/10.1172/JCI42650) · [ClinVar His173Gln](https://www.ncbi.nlm.nih.gov/clinvar/RCV000208581.2/) · [ClinVar Tyr244Cys](https://www.ncbi.nlm.nih.gov/clinvar/variation/222975/) · [Archived transcript](evidence/NM_006745.3.gb) · [Current transcript](evidence/NM_006745.5.gb) · [UniProt](evidence/identity.json) · [RefSeq protein](evidence/canonical.fa) |
| Patient sterol profiles | GC-MS in the original patient showed about 20-fold elevated plasma 4α-monomethylsterols and 500-fold elevated 4,4′-dimethylsterols. Patient skin fibroblasts also accumulated methylsterols. The measurements support a block in C4 demethylation. The study did not measure the isolated enzyme’s reaction rate. [He et al., Fig. 2 and Tables 1–2](https://doi.org/10.1172/JCI42650) |
| Independent clinical evidence | Frisso et al. reported a patient carrying c.731A>G (p.Tyr244Cys) and c.605G>A (p.Gly202Glu) with elevated blood C4-monomethyl and C4-dimethyl sterols. [Independent case](https://pubmed.ncbi.nlm.nih.gov/28673550/) |
| Predicted structure and family | Predicted AF-Q15800-F1 v6 covers residues 1–293 with mean pLDDT 93.81. InterPro assigns fatty acid hydroxylase IPR006694 at 145–274 and sterol desaturase-related IPR050307 at 40–284. These annotations place the clinical residues in the predicted family region. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association data | HPA ENSG00000052802 classifies MSMO1 as liver-enhanced in tissue RNA at 537.9 nTPM. Human STRING 9606.ENSP00000261507 lists CYP51A1 with a combined association score of 0.998 and an experimental-channel score of 0.665. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. The saved FASTA and GenBank records have trailing whitespace trimmed. Verify saved responses with `python3 verify.py evidence` or run the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [bdbbf5e172](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/bdbbf5e172717d30e383cf2772f58a55cc49efdc) | Replayed nine public sources and matched all 293 residues. Both transcripts support the two original allele names. Checked paternal and maternal segregation, patient plasma GC-MS fold changes and the separate later patient report. |

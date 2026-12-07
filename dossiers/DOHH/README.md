# DOHH variants and eIF5A hypusination in patient fibroblasts

Biallelic variants in human DOHH cause a neurodevelopmental disorder. Measurements in patient fibroblasts showed a shift toward deoxyhypusine-containing eIF5A, consistent with reduced hydroxylation in those cells. [Patient study](https://doi.org/10.1016/j.ajhg.2022.06.010)

| Evidence | Finding and scope |
| --- | --- |
| Original human genotype | Individual 1 carried compound heterozygous c.304delG (p.Glu102LysfsTer6) and c.840T>A (p.Tyr280Ter). On NM_031304.5, Tyr280 is TAT, which changes to TAA. NP_112594.1 from that transcript is identical to the 302-residue human UniProt Q9BU89 sequence version 1. [Primary study](https://doi.org/10.1016/j.ajhg.2022.06.010) · [RefSeq transcript](evidence/NM_031304.5.gb) · [RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Patient-cell hypusination | Figure 4 compares fibroblasts from affected individuals 1, 3 and 4 and a control by two-dimensional gel electrophoresis. Relative deoxyhypusine-containing eIF5A was about 2.7- to 4.5-fold higher across the three patients, while relative hypusinated eIF5A was lower. The eIF5A spot identities were confirmed by mass spectrometry and the assignment of the precursor spot was supported by separate control work. These measurements report the modification state in fibroblasts. [Patient study, Fig. 4 and Table S4](https://doi.org/10.1016/j.ajhg.2022.06.010) |
| Human diiron structure | The 1.70 Å X-ray structure 4D4Z contains the human enzyme in complex with glycerol. Entity positions 6–294 correspond to Q9BU89 residues 1–289 in chains A and B. The sequence includes a five-residue N-terminal construct extension. Han et al. used structures and spectroscopy to characterize the peroxo-diiron intermediate. [Han et al.](https://doi.org/10.1016/j.str.2015.03.002) · [RCSB](evidence/structure.json) · [Chain mapping](evidence/chain.json) |
| Human structure prediction and family | AF-Q9BU89-F1 v6 predicts residues 1–302 with mean pLDDT 96.06. InterPro assigns deoxyhypusine hydroxylase IPR027517 to residues 7–289. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human tissue RNA and association database | HPA ENSG00000129932 classifies DOHH as tissue enhanced in brain at 38.7 nTPM. Human STRING 9606.ENSP00000398882 lists EIF5A with combined association score 0.999 and experimental-channel score 0.979. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [ten requests](sources.tsv) were retrieved on 2026-12-07 UTC. Saved GenBank and FASTA responses have trailing whitespace trimmed. From this directory, verify saved files with `python3 verify.py evidence` or replay using the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b5a3e719ac](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b5a3e719ac2485968c635eb251ea1fa434ab7173) | Replayed ten sources and matched all 302 residues. Verified NM_031304.5 Tyr280Ter, both 4D4Z chain mappings and the original fibroblast eIF5A form measurements. |

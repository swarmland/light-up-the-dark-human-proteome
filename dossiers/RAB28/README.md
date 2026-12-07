# RAB28 retinal disease alleles and cone outer-segment phagocytosis

Human recessive cone-rod dystrophy segregates with RAB28 variants. In mice, Rab28 loss reduced the number of cone outer-segment phagosomes in the retinal pigment epithelium (RPE). The human pedigrees establish the genotype and phenotype in affected families. The mouse experiment measures a retinal cellular phenotype. [Roosing et al.](https://doi.org/10.1016/j.ajhg.2013.05.005) · [Ying et al.](https://doi.org/10.1074/jbc.RA118.005484)

| Evidence | Finding and scope |
| --- | --- |
| Family segregation and isoforms | Roosing et al. found homozygous c.565C>T in three affected siblings in family A and confirmed segregation by Sanger sequencing. The paper labels it p.Glu189Ter. The archived reference cited by the authors, NM_001017979.2, and all three current RefSeq transcripts encode CAG (Gln) at c.565–567, which becomes TAG (stop). The reference-supported name is p.Gln189Ter, as also recorded by ClinGen. [Family A, Fig. 1C](https://doi.org/10.1016/j.ajhg.2013.05.005) · [ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV%3Aassertion_e8e3c7bd-3ee5-404d-98b0-75af6ec257d1-2021-11-04T160000.000Z?page=1&search=&size=25) |
| Human sequence | Human P51157 sequence version 2 and NP_001017979.1 match at all 221 residues. Current NM_001017979.3 encodes the canonical 221-residue form, NM_004249.4 encodes the 220-residue form, and NM_001159601.2 encodes the 204-residue form. They share codon 189 and differ at their C termini. [UniProt](evidence/identity.json) · [Archived transcript](evidence/NM_001017979.2.gb) · [Current 221-residue transcript](evidence/NM_001017979.3.gb) · [220-residue transcript](evidence/NM_004249.4.gb) · [204-residue transcript](evidence/NM_001159601.2.gb) |
| Mouse retinal cells | The Rab28 knockout study reports 7.5 ± 2.6 cone outer-segment phagosomes per 2 mm retina versus 39.8 ± 6.0 in wild type. The staining and phagosome count address cone outer-segment handling in the mouse RPE. [Ying et al.](https://doi.org/10.1074/jbc.RA118.005484) |
| Human crystal and predicted coverage | PDB 2HXS is a 1.10 Å X-ray structure of human RAB28 bound to GDP-3′-phosphate. Chain A comprises four extra N-terminal residues and the 174-residue segment P51157 11–184, which excludes the disease-linked Gln189 and variable C termini. AF-P51157-F1 v6 spans 1–221 with mean pLDDT 84.12. [PDB](https://www.rcsb.org/structure/2HXS) · [SIFTS mapping](evidence/chain.json) · [AlphaFold](evidence/model.json) |
| Human family, RNA and association | InterPro maps small GTPase IPR001806 to residues 8–221 and small GTP-binding domain IPR005225 to 12–170. HPA ENSG00000157869 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000328551 gives PDE6D a combined score of 0.907 and an experimental-channel score of 0.800. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [thirteen source requests](sources.tsv) were retrieved on 2026-12-07 UTC. The saved FASTA and GenBank records have trailing whitespace trimmed. Verify the saved responses with `python3 verify.py evidence` or run the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [ab77261e52](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ab77261e52913d8a9c20bed3282f925a3d6e3e84) | Replayed thirteen sources and matched all 221 residues. All four transcript records verify CAG to TAG, resolving the original paper label as p.Gln189Ter. Checked the 2HXS SIFTS fragment and mouse RPE phagosome measurements. |

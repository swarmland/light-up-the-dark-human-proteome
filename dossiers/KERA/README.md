# Keratocan and the corneal stroma

The human KERA precursor (UniProt O60938, entry 209, sequence version 1) matches all 352 residues of RefSeq NP_008966.1. Human genetic evidence links KERA to recessive cornea plana. The direct measurements of fibril structure summarized below were made in mouse corneas. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Finding |
| --- | --- |
| Human genetics | Of 47 affected individuals studied, 46 Finnish patients shared the homozygous p.Asn247Ser founder variant and one American patient carried a homozygous premature-stop variant. These findings concern the recessive form of cornea plana. [Human study](https://pubmed.ncbi.nlm.nih.gov/10802664/) |
| Mouse ultrastructure | Transmission electron microscopy of corneas from 7.5-month-old mice showed less regular fibril packing in Kera-null stroma. Mean fibril diameters were 30.7 nm in the anterior and 32.0 nm in the posterior mutant stroma, compared with 26.6 nm and 26.9 nm in wild-type littermates. The tissue phenotype implicates keratocan in stromal organization and leaves the molecular contact geometry unresolved. [Figures 6–7, mouse study](https://pubmed.ncbi.nlm.nih.gov/12665512/) |
| Structure | AlphaFold AF-O60938-F1 v6 covers 1–352 with mean pLDDT 87.56. A predicted single chain cannot establish the orientation of the glycosylated proteoglycan among collagen fibrils. [Model](evidence/model.json) |
| Domain | InterPro assigns an N-terminal leucine-rich repeat domain at 41–75 (IPR000372) and reports six typical repeat matches (IPR003591). The broader SLRP family match IPR050333 covers 32–350. Overlapping signatures describe the same chain. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000139330 reports tissue RNA as undetected and gives no tissue-specific nTPM. The human genetic study separately reports high corneal expression. The atlas summary does not establish absence from the cornea. [HPA](evidence/atlas.json) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/10802664/) |
| Interaction | The human STRING KERA–BLMH edge scores 0.977 combined and 0.977 in the experiments channel. This record gives no assay or corneal specimen for a direct binding claim. [STRING](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [4960efbc8800](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4960efbc8800e223c346b6935ea159d366e341b0) | The human study reports 46 Finnish homozygotes with the founder missense allele. Mouse stroma measurements in Figs. 6–7 support the separate fibril diameter comparison. [Human study](https://pubmed.ncbi.nlm.nih.gov/10802664/) · [Mouse study](https://pubmed.ncbi.nlm.nih.gov/12665512/) |
| | | | |

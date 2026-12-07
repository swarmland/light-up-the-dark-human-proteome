# SLC52A2 neuropathy, riboflavin uptake and RFVT2 structure

Biallelic SLC52A2 variants cause a riboflavin transporter deficiency with sensorimotor and cranial neuropathy. Cell assays measure uptake by variant RFVT2, and a separate human cryo-EM study locates riboflavin in the transporter. [Clinical and variant study](https://pubmed.ncbi.nlm.nih.gov/24253200/) · [Structure and uptake study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044054/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics and sequence | The Foley study reported 18 affected individuals, including 13 probands, with biallelic SLC52A2 variants. This included c.916G>A (p.Gly306Arg) homozygotes. The study used NM_024531.4, whose translation matches the 445-residue human NP_078807.1 and UniProt Q9HAB3 sequence version 1. The current linked transcript is NM_024531.5. [Clinical study, Fig. 2 and Table 1](https://discovery.ucl.ac.uk/1415845/1/Brain-2014-Foley-44-56.pdf) · [Archived transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Variant uptake | In transiently transfected HEK293 cells, Gly306Arg and Leu312Pro reduced radiolabeled riboflavin uptake relative to wild-type RFVT2. Trp31Ser, Tyr305Cys and Leu339Pro were among the variants with no detectable activity in that assay. These are cellular transport readouts. [Clinical study, Fig. 5](https://discovery.ucl.ac.uk/1415845/1/Brain-2014-Foley-44-56.pdf) |
| Experimental structure | The 3.01 Å human RFVT2 entry 8XSM and map EMD-38622 capture the outward-occluded state. Deposited chain A matches all 445 canonical residues, with coordinates modeled for 375. The deposited RBF ligand entity has two instances. The sample used an N-terminal GFP and an internal GFP-binding nanobody as fiducial markers, while the deposited polymer sequence covers the transporter. The separate RFVT3 comparator, 8XSN, was reported in an inward-open state. [Structure study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044054/) · [Entry](evidence/structure.json) · [Chain](evidence/chain.json) · [Ligand](evidence/ligand.json) |
| RFVT2 and RFVT3 uptake | In transfected HEK293T cells at pH 7.5, the isotope uptake study reported apparent riboflavin Kₘ values of 0.7 µM for RFVT2 and 1.1 µM for RFVT3. At pH 5.5, the study observed enhanced RFVT3 uptake and no comparable pH effect for RFVT2. The RFVT2 cryo-EM construct retained roughly 65% of the wild-type maximum rate. [Structure study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044054/) |
| Model, family and expression | Predicted AlphaFold AF-Q9HAB3-F1 v6 spans residues 1–445, mean pLDDT 84.12. InterPro maps the SLC52 riboflavin transporter family IPR009357 to residues 9–444. The HPA record ENSG00000185803 reports low bulk RNA tissue specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives FLAD1 a combined score of 0.681 and text-mining score of 0.662, with zero in the experimental channel of this record. The score describes a database association. [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [6c26c43fd3](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6c26c43fd3918a7d7fcc77b68c7cc4d06e9dfab7) | Replayed eleven source requests, matched the archived clinical translation to the full human sequence and verified the two deposited riboflavin instances. Checked the variant uptake and comparative RFVT2/RFVT3 experiments against their primary sources. |
| | | | |

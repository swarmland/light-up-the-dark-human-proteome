# KIFBP Goldberg–Shprintzen alleles and kinesin motor regulation

Biallelic KIFBP variants were reported in families with Goldberg–Shprintzen syndrome. A human cryo-EM complex shows KIFBP bound to the KIF15 motor segment, and separate cellular assays measure kinesin-dependent cargo movement. [Original pedigrees](https://pmc.ncbi.nlm.nih.gov/articles/PMC1226183/) · [Human structure study](https://doi.org/10.1126/sciadv.abj9812) · [Cellular movement study](https://doi.org/10.7554/eLife.61481)

| Evidence | Finding and scope |
| --- | --- |
| Original human alleles | Brooks et al. reported homozygous Arg90Ter in the Moroccan pedigree and Glu84Ter in a separate family of British Pakistani ancestry. Figure 4 calls the substitutions 303C>T and 285G>T. These positions match full-transcript positions in the archival KIAA1279 clone AB033105.1, whose CDS starts at base 36. Current NM_015634.4 numbers them c.268C>T and c.250G>T. The corresponding codons are CGA→TGA and GAG→TAG. Reviewed Q96EK5 sequence version 1 matches current NP_056449.1 at all 621 residues. The archival clone has Ser66 at the position of modern Gly66. [Brooks et al., Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC1226183/) · [Follow-up clinical coordinates](https://pmc.ncbi.nlm.nih.gov/articles/PMC7693350/) · [Archival cDNA](evidence/kazusa.gb) · [Current transcript](evidence/transcript.gb) · [Protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Human KIF15 complex | 7RYP is a 4.8 Å cryo-EM model with deposited chain A matching human KIF15 Q9NS87 residues 1–375 and chain B matching all 621 residues of KIFBP. Structural comparison with the unbound motor showed that KIFBP occupies the microtubule-binding face and displaced motor helix α4 in the fitted model. The study also investigated KIF18A with separate data. [Structural study, Fig. 2](https://doi.org/10.1126/sciadv.abj9812) · [Entry](evidence/structure.json) · [KIF15 chain](evidence/entity1.json) · [KIFBP chain](evidence/entity2.json) · [KIF15 reference](evidence/kif15.json) |
| Functional motor readout | Atherton et al. observed that wild-type KIFBP reduced induced peroxisome movement driven by KIF15 and KIF1A motor-domain constructs in COS-7 cells. Recombinant pull-down experiments investigated motor association separately. This cargo movement assay measures motor function in an engineered cellular context. [Atherton et al., Fig. 5 and supplement 2](https://elifesciences.org/articles/61481/figures) |
| Human prediction, domains and tissue RNA | Predicted AF-Q96EK5-F1 v6 spans residues 1–621 with mean pLDDT 90.31. InterPro maps the TPR-like helical domain superfamily IPR011990 to 88–307 and KIF-1 binding protein IPR022083 to 247–613. HPA ENSG00000198954 reports low bulk tissue RNA specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | Human STRING gives KIF15 a combined score of 0.925 and experimental-channel score of 0.900. KIF18A has corresponding scores of 0.966 and 0.954. [STRING](evidence/partners.json) |

## Reproduction and review

The [thirteen source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [6dc4aa405e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6dc4aa405e21a30f6876d2efd93efe0d5a70902b) | Replayed thirteen public sources. Matched the 621-residue current reference and both 7RYP polymers, verified GAG and CGA in the original clone and modern transcript, and checked the source family, structural comparison and separate cellular motility assay. |

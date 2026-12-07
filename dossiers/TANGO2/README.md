# TANGO2 deficiency, acyl-CoA binding and lipid homeostasis

Human biallelic TANGO2 variants are associated with recurrent metabolic crises and rhabdomyolysis. Studies of the human protein measured binding to long-chain acyl-CoAs in vitro, while cell experiments measured localization and changes in lipid abundance. [Original family study](https://pubmed.ncbi.nlm.nih.gov/26805781/) · [Binding assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC11867700/#fig3) · [Cellular study](https://elifesciences.org/articles/85345.pdf)

| Evidence | Finding and scope |
| --- | --- |
| Original human findings | Lalani and colleagues reported 12 individuals with recurrent metabolic crises. Their series included four unrelated homozygotes for c.460G>A (p.Gly154Arg) and an affected compound heterozygote with Gly154Arg and an exon 3–9 deletion. Archived NM_152906.5 translates to NP_690870.3, the same 276-residue protein linked to current NM_152906.7 and reviewed UniProt Q6ICL3 sequence version 1. The archived GGG codon at residue 154 becomes AGG with this substitution. [Lalani et al.](https://pubmed.ncbi.nlm.nih.gov/26805781/) · [Independent discovery cohort](https://pubmed.ncbi.nlm.nih.gov/26805782/) · [Archived transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Direct binding assay | FLAG-tagged human isoform 1 purified from HEK293 cells quenched 16-NBD-16:0-CoA and 18-NBD-18:1-CoA fluorescence. Unlabeled 16:0-CoA competed with both probes. Free CoA did not compete. The measured endpoint was fluorescence quenching in the purified preparation. [Lujan et al. 2025, Fig. 3g–j](https://pmc.ncbi.nlm.nih.gov/articles/PMC11867700/#fig3) |
| Cell localization and downstream lipids | Fluorescently tagged isoform 1 localized predominantly to mitochondria in HepG2 cells, including near lipid droplets and the ER. Lipidomics after TANGO2 depletion in HepG2 cells found higher lysophosphatidic acid and lower phosphatidic acid. These readouts quantify localization and lipid abundance. [Lujan et al. 2023, Figs. 2 and 4](https://elifesciences.org/articles/85345.pdf) |
| Human structure | 8SV7 is a 1.53 Å human X-ray structure. The deposited sequences of chains A and B both match canonical residues 1–276. The deposited nonpolymer ligand is sulfate. The structural paper proposed an N-terminal nucleophile hydrolase mechanism based on the crystal fold and structural comparison. Physiological substrate and catalytic turnover remain to be demonstrated by those approaches. [Zhou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13044924/) · [Entry](evidence/structure.json) · [Polymer](evidence/chain.json) · [Ligand](evidence/ligand.json) |
| Human prediction, family and tissue RNA | Predicted AF-Q6ICL3-F1 v6 covers residues 1–276 with mean pLDDT 95.38. InterPro IPR008551 maps to residues 1–275. HPA ENSG00000183597 reports heart muscle-enhanced bulk RNA at 73.8 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | The human STRING query returns SH3GL2 with combined and experimental-channel scores of 0.819. This is a database association. The acyl-CoA binding assay measures protein–lipid association in a purified preparation. [STRING](evidence/partners.json) · [Binding assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC11867700/#fig3) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [a073127585](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/a073127585e283d8e9e4158d8d3e32d3ac24171f) | Replayed eleven source requests, confirmed the 276-residue human reference and both crystal chains, and checked the GGG-to-AGG substitution on archived NM_152906.5. Reviewed the family data, the purified acyl-CoA competition assay and the separate HepG2 localization and lipidomics experiments. |

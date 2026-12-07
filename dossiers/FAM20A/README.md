# FAM20A enamel–renal syndrome, nucleotide binding and FAM20C activation

Biallelic FAM20A variants cause a disorder involving enamel development and renal calcification. Human FAM20A binds ATP and enhances phosphorylation by the secretory kinase FAM20C in reconstituted and cellular assays. [Enamel–renal cohort](https://pubmed.ncbi.nlm.nih.gov/23434854/) · [Activation study](https://elifesciences.org/articles/06120/figures) · [Structure study](https://elifesciences.org/articles/23990/figures)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics and reference | Wang and colleagues reported c.992G>A (p.Gly331Asp) in one family and c.406C>T (p.Arg136Ter) with c.1432C>T (p.Arg478Ter) in another. Their NM_017565.3 transcript translates to NP_060035.2, the same 541-residue sequence linked to current NM_017565.4 and UniProt Q96MK3 sequence version 4. The clinical studies established the association of recessive FAM20A variants with the enamel and renal phenotype. [Family study](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1003302) · [Enamel–renal cohort](https://pubmed.ncbi.nlm.nih.gov/23434854/) · [Archived transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| ATP binding in the human construct | X-ray entry 5WRS is a 2.75 Å ATP-bound human FAM20A structure. Its deposited chains A and B map to residues 89–526 with Asn332 replaced by Lys in the construct. The ligand entity contains two ATP instances. The study reports a reversed ATP orientation relative to conventional protein kinase binding. The structure measures nucleotide binding. [Structure study](https://elifesciences.org/articles/23990/figures) · [Entry](evidence/structure.json) · [Polymer](evidence/chain.json) · [ATP entity](evidence/ligand.json) |
| FAM20C activation | The reconstituted assay measured increased radiolabel incorporation into enamel matrix substrates such as ENAM when FAM20A was added to FAM20C. In mouse ameloblast-like cells, the Gly331Asp FAM20A construct failed to restore the osteopontin phosphorylation observed with wild-type FAM20A and exhibited reduced secretion. These activity measurements used separate preparations from the nucleotide-bound crystal. [Activation study, Figs. 4–5 and 7](https://elifesciences.org/articles/06120/figures) |
| Human prediction, family and expression | Predicted AF-Q96MK3-F1 v6 spans residues 1–541, mean pLDDT 85.25. InterPro maps FAM20 IPR024869 to 4–526 and the FAM20 C-terminal match IPR009581 to 160–521. HPA ENSG00000108950 reports liver-enhanced bulk RNA at 23.6 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives FAM20C a combined score of 0.992, an experimental-channel score of 0.900 and a text-mining score of 0.281. The primary activation study measured complex formation by gel filtration of purified proteins and co-immunoprecipitation in U2OS cells. [STRING](evidence/partners.json) · [Activation study, Fig. 5](https://elifesciences.org/articles/06120/figures) |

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
| Codex (OpenAI), author review | 2026-12-07 | [c28756d1bb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c28756d1bbe0f5ef328a3cdce37ccc37aedf27d2) | Replayed eleven exact source requests, verified the 541-residue human reference and reconstructed both deposited crystal chains with the N332K substitution. Checked the original alleles and the ATP-binding and FAM20C activity readouts. |
| | | | |

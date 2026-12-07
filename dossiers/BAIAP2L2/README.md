# BAIAP2L2 (Pinkbar)

The human canonical protein has 529 residues. UniProt Q6UXY1 (entry 168, sequence version 1) matches human RefSeq NP_079321.3 residue for residue. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Observation and interpretation |
| --- | --- |
| Structure | AlphaFold model AF-Q6UXY1-F1 v6 spans residues 1–529. Mean pLDDT is 69.88 and 40.3% of residues fall in the very-low-confidence bin. The full-chain model supplies limited evidence for the relative orientation of its domains. [Model](evidence/model.json) |
| Mouse experimental structure | PDB 3OK8 is a 2.25 Å X-ray structure of a 222-residue mouse Baiap2l2 I-BAR construct. It provides an experimental view of this domain from mouse. The model above covers the full human chain. [PDB](https://www.rcsb.org/structure/3OK8) · [Entry](evidence/pdb-entry.json) · [Polymer](evidence/pdb-entity.json) |
| Domain | InterPro assigns an IMD/I-BAR domain at 1–239 (IPR013606) and an SH3 domain at 324–387 (IPR001452). These sequence classifications do not measure binding. [Domain matches](evidence/domains.json) |
| Expression | HPA ENSG00000128298 classifies human tissue RNA as group enriched, with intestine at 92.8 and kidney at 36.3 nTPM. These bulk measurements leave human cochlear hair-cell localization unresolved. [Human Protein Atlas](evidence/atlas.json) |
| Mouse localization | Yan and colleagues localized BAIAP2L2 by antibody staining at the shorter stereocilia tips of neonatal and adult mouse cochlear hair cells. Electrophysiology showed compromised mechanotransduction in knockout mice. [PMID 34346063](https://pubmed.ncbi.nlm.nih.gov/34346063/) |
| Mouse proximity | In mouse cochlear hair bundles, Halford and colleagues detected proximity-ligation signal for BAIAP2L2 and EPS8 at row 2 tips. The assay supports proximity within tissue. [Figure 1D, PMID 35044843](https://pmc.ncbi.nlm.nih.gov/articles/PMC9250357/#F1) |
| Interaction assays | In the HeLa filopodial recruitment assay, enrichment with the MYO15A tail alone did not reach significance. In a separate biochemical pull-down, the BAIAP2L2 C-terminal fragment recovered EPS8 and supported assembly with the MYO15A tail. These experiments used tagged constructs. [Figure 2, PMID 35044843](https://pmc.ncbi.nlm.nih.gov/articles/PMC9250357/#F2) |
| Network | Human STRING associates BAIAP2L2 with CLTCL1 (combined 0.901, database 0.9, experiments 0). This edge supplies no experimental evidence of direct binding. [STRING channels](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [source queries](sources.tsv) include six records retrieved on 2026-12-06 UTC and two PDB records retrieved on 2026-12-07 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [78294a739909](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/78294a73990978ec2349046c13010b22eb40a150) | Mouse cochlear hair cells showed BAIAP2L2–EPS8 proximity-ligation signal enriched at row 2 tips. The separate pull-down uses tagged constructs. [Figs. 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9250357/) |
| | | | |

# SLC26A7 thyroid disease and iodide transport

Biallelic loss of SLC26A7 can cause goitrous congenital hypothyroidism. Human cell experiments show iodide transport under defined assay conditions, and cryo-EM identifies iodide sites in an experimental human structure. [Original thyroid families](https://pubmed.ncbi.nlm.nih.gov/30333321/) · [Variant and transport study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6656751/) · [Cryo-EM study](https://pubmed.ncbi.nlm.nih.gov/40817112/)

| Evidence | Finding and scope |
| --- | --- |
| Human thyroid families and sequence | Cangul and colleagues identified recessive truncating alleles in families with goitrous congenital hypothyroidism. Ishii and colleagues identified homozygous NM_001282356.1:c.1498C>T (p.Gln500Ter) in two affected siblings. The unaffected parents and another sibling were heterozygous. Archived NM_001282356.1 encodes NP_001269285.1, whose entire 656-residue translation matches NP_439897.1 (NM_052832.4) and UniProt Q8TE54 sequence version 2. Gln500 falls within the InterPro STAS interval. [First family study](https://pubmed.ncbi.nlm.nih.gov/30333321/) · [Gln500Ter pedigree, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6656751/) · [Archived clinical transcript](evidence/historical.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Variant and assay dependence | FLAG-tagged Gln500Ter was mainly cytosolic in MDCK cells compared with membrane-localized wild type. Wild-type SLC26A7 increased current in iodide solution and accelerated quenching of an iodide-sensitive reporter in HEK293T cells. Gln500Ter lacked those increases. The earlier study found no significant SLC26A7-dependent increment in its HEK293 radioiodide uptake or efflux setup. These endpoints measure distinct transport assays and leave the native thyroid transport direction unresolved. [Variant study, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6656751/) · [Earlier study, Fig. 2E and Supplementary Fig. 3A](https://content.the-jci.org/articles/view/99631) |
| Human cryo-EM structure | The iodide-bound 3.10 Å structure 9IKV (EMD-60660) contains two human SLC26A7 protomers. The deposited polymer sequence matches all 656 canonical residues for chains A and B, with 1,124 modeled polymer residues across the entry. Four IOD instances are deposited, corresponding to two sites per protomer. The separate apo structure is 9IKX. [Structure study](https://www.nature.com/articles/s41467-025-62792-w) · [Entry](evidence/structure.json) · [Polymer](evidence/chain.json) · [Ligand](evidence/ligand.json) |
| Prediction, domains and expression | Predicted AF-Q8TE54-F1 v6 covers 1–656, mean pLDDT 80.88. InterPro assigns the SLC26A/SulP transporter domain IPR011547 to 48–444 and STAS domain IPR002645 to 492–641. HPA ENSG00000147606 reports thyroid-enriched bulk RNA at 310.2 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING assigns SLC5A5 a combined score of 0.651, a text-mining score of 0.572 and zero in the experimental channel of this record. The score describes a database association. [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved records, or run these commands for fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [599328b581](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/599328b581791b4785b0379b96b2f193a9055c7e) | Replayed eleven exact requests, compared the archived clinical translation against the human canonical sequence, and verified both deposited chains and four iodide instances. Checked the family, localization and transport assays against the primary studies. |
| | | | |

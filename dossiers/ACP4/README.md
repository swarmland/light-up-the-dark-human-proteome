# ACP4 in human enamel hypoplasia and mouse ameloblasts

Biallelic ACP4 variants segregate with generalized hypoplastic amelogenesis imperfecta in human families. Mouse experiments place ACP4 in secretory ameloblasts and show defective enamel formation in a corresponding knock-in model. Which substrates ACP4 acts on during enamel formation remains unresolved. [Human pedigrees](https://pmc.ncbi.nlm.nih.gov/articles/PMC5097978/) · [Mouse knock-in](https://pmc.ncbi.nlm.nih.gov/articles/PMC9526733/)

| Evidence | Finding and scope |
| --- | --- |
| Human recessive pedigrees | The first study used the gene name ACPT and identified biallelic variants in six apparently unrelated Turkish families with generalized hypoplastic amelogenesis imperfecta. Three families shared homozygous Ser238Leu, one had homozygous Arg111Cys, and one had homozygous Arg76Cys. The sixth family carried Ala128Pro and Glu133Lys on different parental alleles. [Pedigrees and segregation](https://pmc.ncbi.nlm.nih.gov/articles/PMC5097978/) |
| Human follow-up | A later study found a shared founder haplotype around c.254T>C in three UK families of Pakistani origin using long-read sequencing. The results and pedigree figure give Leu85Pro, consistent with Leu85 in NP_149059.1. The abstract reverses the protein substitution, and the PCR methods give c.245T>C. This dossier uses the results and pedigree figure. [Follow-up study, Fig. 2 and Results](https://link.springer.com/article/10.1007/s00223-026-01512-y) · [RefSeq](evidence/canonical.fa) |
| Mouse localization | In postnatal day 12 wild-type mouse mandibular incisors, immunostaining localized ACP4 to the Tomes’ processes and lateral membranes of secretory ameloblasts. The assay maps protein distribution in mouse tissue. [Mouse study, Fig. 4](https://www.nature.com/articles/s41598-022-20684-9#Fig4) |
| Mouse knock-in | Mouse Arg110Cys corresponds to human Arg111Cys. In homozygous mutant incisors, microscopy detected abnormal mineralization from the start of enamel secretion. By mid-secretory stage, staining showed that ameloblasts detached, lost polarity and lost the normal distal actin pattern. Amelogenin, enamelin and ameloblastin remained detectable. These readouts leave the physiological ACP4 substrate unresolved. [Mouse study, Fig. 9 and Supplementary Figs. S18–S20](https://pmc.ncbi.nlm.nih.gov/articles/PMC9526733/) |
| Human sequence and model | UniProt Q9BZG2 sequence version 1 matches all 426 residues of NP_149059.1, linked to NM_033068.3. AlphaFold v6 predicts the same canonical chain in AF-Q9BZG2-F1, covering residues 1–426 with mean pLDDT 87.62. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro places the histidine phosphatase clade 2 match IPR000560 at 32–316 and active-site signature IPR033379 at 32–46 and 282–298. These are sequence annotations. HPA ENSG00000142513 reports group-enriched bulk RNA in skin 1 (1.1 nTPM) and testis (3.5 nTPM). The atlas classification gives no measurement of secretory ameloblast protein. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives AMTN a combined score of 0.728, a text-mining score of 0.719 and an experimental score of zero. Direct binding and dephosphorylation remain open. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [67584af8f9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/67584af8f9a3739e6df2e3bac9409cc56171033d) | Replayed seven source requests, checked the RefSeq chain and verified the founder allele against the results, pedigree figure and reference residue. Checked the mouse localization and knock-in readouts against the primary paper. |
| | | | |

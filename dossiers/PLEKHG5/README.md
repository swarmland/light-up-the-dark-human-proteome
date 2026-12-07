# PLEKHG5 neuropathy, Rab26 exchange and motor neuron readouts

Human pedigrees link biallelic PLEKHG5 variants to recessive motor neuropathy. A biochemical study measured Rab26 nucleotide exchange, and separate motor neuron assays measured vesicle handling and secretion. Whether the founding Phe647Ser allele changes Rab26 exchange remains open. [Founding pedigree](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950913/) · [Exchange and motor neuron study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662736/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics and variant coordinates | The founding study identified homozygous c.1940T>C (p.Phe647Ser) in an extended family with childhood-onset recessive lower motor neuron disease. The transcript coordinate maps to NM_020631.6 and NP_065682.2, with Phe647 also present in the displayed UniProt chain. A separate study reported biallelic variants in 13 people from nine unrelated families, expanding the clinical spectrum. [Founding pedigree](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950913/) · [Versioned RefSeq](evidence/identity.json) · [Follow-up pedigrees](https://pubmed.ncbi.nlm.nih.gov/33220101/) |
| Founding cell assays | Transient expression in HEK293 and MCF10A cells showed altered mutant protein stability and localization and lower NF-κB signaling than the reference construct. The assays address a signaling reporter and expressed protein in those cells. [Founding functional study](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950913/) |
| Recombinant nucleotide exchange | A purified fragment containing the human PLEKHG5 DH and PH domains accelerated fluorescent nucleotide binding to recombinant human Rab26 compared with Rab26 alone. Rab5, Rab27b and Rab33b did not show the same increase under the assay conditions. This experiment establishes a relative preference among the tested Rab proteins. [Exchange study, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662736/) |
| Mouse motor neurons | Plekhg5 loss altered synaptic vesicle handling and autophagy in mouse motor neuron preparations. Expressing constitutively active Rab26 in deficient cultured cells rescued axonal growth and autophagy readouts. The rescue tested a mouse deficiency model. [Motor neuron study, Figs. 6–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC5662736/) |
| Human motor neuron model | A later study found less extracellular ALS-associated SOD1 after lowering PLEKHG5 expression in human induced-pluripotent-stem-cell-derived motor neurons. The experiment addresses secretion in the human cell model. [Human motor neuron experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC11452647/) |
| Human sequence and model | All 1,006 residues of UniProt O94827 sequence version 4 (displayed isoform O94827-5) match NP_065682.2. The predicted AlphaFold model AF-O94827-F1 v6 covers residues 1–1,006 with mean pLDDT 63.56. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro places the Dbl homology domain IPR000219 at 336–528 and pleckstrin homology domain IPR001849 at 584–686, which includes Phe647 in this reference. HPA ENSG00000171680 lists tissue-enhanced bulk RNA in brain (139.7 nTPM) and skin 1 (96.9 nTPM). The bulk data give no subcellular localization. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives RHOA a combined score of 0.943, an experimental-channel score of 0.781 and a text-mining score of 0.606. The database edge and the primary Rab26 assay concern distinct proteins and evidence. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [6c9c886129](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6c9c886129d296cb34912e48f999b839f37c5a99) | Replayed seven exact requests and verified all 1,006 residues. Checked Phe647Ser, the purified-protein exchange assays and the distinct mouse and human motor neuron readouts. |
| | | | |

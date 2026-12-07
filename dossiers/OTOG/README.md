# Human otogelin variants on two sequence coordinate systems

The OTOG family study reports three variants using the long human reference transcript XM_291816.8. Homozygosity mapping and exon sequencing identified the deletion in Dutch family W00-384. A separate screen of 60 Spanish families identified the compound heterozygous variants in family S1778. All three reference residues occur in the shorter chain returned by the AlphaFold prediction API. Their residue numbers shift by 994 in the shared region. [Pedigree study](https://pubmed.ncbi.nlm.nih.gov/23122587/) · [UniProt](evidence/identity.json) · [Prediction API](evidence/model.json)

| Family | Reported allele | Long chain | Modeled isoform 2 |
| --- | --- | ---: | ---: |
| Dutch, homozygous | c.5508delC, p.Ala1838ProfsTer31 | Ala1838 | Ala844 |
| Spanish, compound heterozygous | c.6347C>T, p.Pro2116Leu | Pro2116 | Pro1122 |
| Same Spanish family, second allele | c.6559C>T, p.Arg2187Ter | Arg2187 | Arg1193 |

The study linked biallelic OTOG variants to moderate hearing impairment and observed vestibular dysfunction in some affected individuals. The residues above locate each change on the reference protein. Neither the frameshift product nor the truncated protein was modeled in this comparison. OTOGL, a separate gene, has its own family study. [OTOG pedigrees](https://pubmed.ncbi.nlm.nih.gov/23122587/) · [OTOGL pedigrees](https://pubmed.ncbi.nlm.nih.gov/23122586/)

## Sequence and structure

The 2,925-residue canonical sequence (Q6ZRI0, sequence version 3) matches NP_001264198.1. Reconstructing isoform 2 from the UniProt alternative sequence annotations gives the complete 1,508-residue Q6ZRI0-2 FASTA. Canonical residues 1250–2433 form a unique, uninterrupted match starting at short-chain residue 256. That block establishes the mappings in the table. [UniProt](evidence/identity.json) · [Canonical RefSeq](evidence/canonical.fa) · [Isoform 2](evidence/isoform2.fa)

The accession query returned AF-Q6ZRI0-2-F1 v6, with mean pLDDT 59.94. Its sequence matches the entire shorter chain. Mean confidence is a chain-wide measure and supplies no site-specific evidence for a variant's effect. [AlphaFold prediction response](evidence/model.json)

## Domain, expression and association evidence

- InterPro reports four von Willebrand factor type D intervals (IPR001846) on the long chain. The fourth spans 2101–2289 and contains both reference sites from the Spanish family. That assignment locates the changes but leaves their effects on folding and secretion unresolved. [InterPro](evidence/domains.json)
- HPA ENSG00000188162 reports enhanced bulk RNA expression in pituitary gland at 1.2 nTPM. This summary gives no measurement of otogelin abundance in inner-ear extracellular matrices. [HPA](evidence/atlas.json)
- The human OTOG–STRC STRING association scores 0.958 combined, 0.063 in the experiments channel and 0.790 in text mining. The record does not identify a direct molecular contact between human proteins. [STRING](evidence/partners.json)

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here to check the saved records. To verify fresh responses, use these commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [4c8f9029160e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4c8f9029160e0f2e70d2e04830768b342eb01593) | The family study reports the deletion in W00-384 and the two variants in S1778. The verifier mapped all three reference sites between the long human sequence and the shorter prediction-chain sequence. [Pedigree study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487128/) |
| | | | |

# ABHD12 PHARC genetics and lysophosphatidylserine hydrolysis

Biallelic ABHD12 variants cause PHARC, which can involve polyneuropathy, hearing loss, ataxia, retinitis pigmentosa and cataract. Recombinant enzyme and mouse brain measurements identify lysophosphatidylserine (lyso-PS) metabolism as a function of ABHD12. The sequence from lipid changes to individual human symptoms remains open. [Human families](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933347/) · [Mouse and recombinant experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557017/)

| Evidence | Finding and scope |
| --- | --- |
| Human families | The founding report described several distinct homozygous alleles across PHARC families, including c.1054C>T (p.Arg352Ter) in one family and the Asp113 frameshift in Norwegian patients. The Arg352Ter coordinate maps to transcript NM_001042472.3 and protein NP_001035937.1. [Founding clinical study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933347/) · [Current public variant record](https://www.ncbi.nlm.nih.gov/clinvar/RCV006893628.1/) |
| Direct hydrolysis comparisons | HEK293T cell membrane preparations expressing mouse ABHD12 hydrolyzed lyso-PS more strongly than mock-transfected membranes. In a separate tissue comparison, lyso-PS hydrolysis was reduced in knockout brain membranes versus wild-type controls. A follow-up substrate panel reported preference for very-long-chain lipids and compared activity in wild-type and knockout brain membranes. [Hydrolysis study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557017/) · [Substrate profiling study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6217928/) |
| Mouse brain lipidomics | Untargeted analysis of brain extracts from 2–6-month-old knockout mice found accumulation of lyso-PS species, including very-long-chain species, compared with wild type. Older knockout mice showed microglial activation and auditory and motor abnormalities. The time course describes the mouse model. [Mouse lipidomics and phenotype study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557017/) |
| Human sequence and model | UniProt Q8N2K0 sequence version 2 matches all 398 residues of NP_001035937.1, including Asp113 and Arg352. The predicted AlphaFold model AF-Q8N2K0-F1 v6 covers residues 1–398 with mean pLDDT 84.81. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro places the α/β hydrolase fold-1 match IPR000073 at 169–274 and the broader fold match IPR029058 at 143–391. HPA ENSG00000100997 reports low bulk RNA tissue specificity. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives ABHD16A a combined score of 0.779, a text-mining score of 0.757 and an experimental score of zero. The edge represents an association and gives no direct binding measurement. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [88e6ed5b36](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/88e6ed5b362476855f47b5cd4ab3a488a3ba5034) | Replayed seven source requests and checked all 398 reference residues. Verified the human allele coordinates and the recombinant and mouse brain comparisons. |
| | | | |

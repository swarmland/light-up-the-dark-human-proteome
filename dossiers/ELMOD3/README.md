# ELMOD3 hearing pedigrees, stereocilia localization and ARL2 activity

Two human family studies reported distinct ELMOD3 alleles and inheritance patterns. Studies in mouse tissue and purified protein measured different aspects of ELMOD3 function. [Recessive study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3764207/) · [Dominant study](https://pubmed.ncbi.nlm.nih.gov/29713870/)

| Evidence | Finding and scope |
| --- | --- |
| Human recessive pedigree | Homozygosity mapping and exome sequencing identified c.794T>C (p.Leu265Ser) in Pakistani family PKDF468. The homozygous allele segregated with severe-to-profound mixed hearing loss. The paper cited NP_115589 for the Leu265 reference site. [Pedigree study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3764207/) |
| Human dominant pedigree | An independent study reported heterozygous c.512A>G (p.His171Arg) segregating with late-onset, progressive nonsyndromic hearing loss in a five-generation Chinese family. This is a separate pedigree and allele. [Dominant study](https://pubmed.ncbi.nlm.nih.gov/29713870/) |
| Expressed-protein localization | GFP-tagged reference ELMOD3 accumulated along stereocilia in postnatal mouse organ of Corti explants. The Leu265Ser construct showed negligible stereociliary enrichment and remained largely in the hair-cell body. The imaging addresses localization of expressed protein in mouse tissue. [Recessive study, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3764207/) |
| Purified-protein activity | Human GST–ELMOD3 purified from HEK293T cells stimulated ARL2 GTP hydrolysis. The Leu265Ser construct was near the GST control and had at least tenfold lower specific activity than the reference in the authors’ estimate. The assay leaves the physiological substrate in hair cells unresolved. [Recessive study, Fig. 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3764207/) |
| Mouse hearing and morphology | In a separate Elmod3 knockout line, inner hair cell stereocilia were shortened by two months. Higher auditory brainstem response thresholds were reported at five months. These observations apply to the tested mouse line. [Mouse knockout study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7305813/) |
| Human sequence and models | UniProt Q96FG2 sequence version 2 matches all 381 residues of NP_001128494.1. The 391-residue isoform NP_115589.2 shares residues 1–314 with that chain, including His171 and Leu265. AlphaFold v6 predicts both chains: AF-Q96FG2-F1 covers 1–381 with mean pLDDT 75.81, and AF-Q96FG2-6-F1 covers 1–391 with mean pLDDT 69.0. These models describe the reference proteins. [UniProt](evidence/identity.json) · [381 residues](evidence/canonical.fa) · [391 residues](evidence/alternate.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro places the ELMO domain IPR006816 at 157–324 and the broader family match IPR050868 at 38–325 on the canonical chain. HPA ENSG00000115459 reports low bulk RNA tissue specificity. The RNA summary leaves cochlear subcellular protein distribution unresolved. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives ELMOD1 a 0.763 combined score, 0.763 text-mining score and zero experimental score. The edge is separate from the purified ARL2 assay. [STRING](evidence/partners.json) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [e618304a25](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e618304a25855d90ddaabf55a7d37444b936c65a) | Replayed eight source requests, checked both RefSeq chains and confirmed that the pedigree, localization, ARL2 and knockout readouts are attributed to their primary studies. |
| | | | |

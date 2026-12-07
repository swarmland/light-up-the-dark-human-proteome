# C1QTNF5 retinal degeneration, C1q head structure and secretion

Human heterozygous C1QTNF5 variants cause late-onset retinal degeneration. The human wild-type globular head has been resolved by crystallography, and cultured retinal pigment epithelium (RPE) experiments measured how variants affect protein abundance and secretion. [Founder study](https://pubmed.ncbi.nlm.nih.gov/12944416/) · [Structure study](https://pubmed.ncbi.nlm.nih.gov/22892318/) · [Human RPE study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610255/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | The original study found Ser163Arg in seven of fourteen ascertained late-onset retinal degeneration families. A later study reported segregating Gly216Cys and Pro188Thr in two other dominant pedigrees. It also reported a separate nucleotide substitution that produces Ser163Arg. Ser163, Pro188 and Gly216 occur at those positions on human NP_001265360.1. [Founder study](https://pubmed.ncbi.nlm.nih.gov/12944416/) · [Additional variants, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610255/) · [RefSeq](evidence/canonical.fa) |
| Experimental structure | PDB 4F3J is the human wild-type globular C1q head, resolved by X-ray diffraction at 1.337 Å (1.34 Å as reported in the paper). Deposited chain A has 148 residues. Its native portion aligns exactly to human residues 103–243, with one extra N-terminal alanine and a six-histidine tag. Observed author positions 102–244 cover the native region and the flanking residues 102 and 244. The study reports a trimeric assembly. [PDB entry](evidence/pdb-entry.json) · [Deposited chain](evidence/pdb-polymer.json) · [Observed residues](evidence/pdb-coverage.json) · [Structure paper](https://pubmed.ncbi.nlm.nih.gov/22892318/) |
| Human RPE cell assays | After expression in human hTERT-RPE1 cells, immunoblots measured full-length C1QTNF5 in cell lysates and conditioned medium. Coexpression of Ser163Arg and wild-type protein reduced the lysate signal. Experiments in polarized cells compared apical and basal secretion. The authors proposed a dominant-negative mechanism from these cellular results and separate modeling. These assays do not measure assembly inside a patient’s retina. [RPE study, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610255/) |
| Human sequence and prediction | UniProt Q9BXJ0 sequence version 1 matches all 243 residues of NP_001265360.1 (NM_001278431.2). The predicted AlphaFold model AF-Q9BXJ0-F1 v6 covers 1–243 with mean pLDDT 79.75. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro places the collagen triple helix repeat IPR008160 at 36–93 and the C1q domain IPR001073 at 97–238. HPA ENSG00000223953 classifies bulk RNA as choroid plexus enriched (554.7 nTPM). The atlas measures choroid plexus bulk RNA. The human RPE evidence above comes from a different preparation. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives MFRP a combined score of 0.999, an experimental-channel score of 0.920 and a text-mining score of 0.606. The association score leaves binding interfaces and stoichiometry unresolved. [STRING](evidence/partners.json) |

## Reproduction and review

The [ten source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [cc63180464](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cc6318046498a8494dd1ecb006ef76700a01ccdf) | Replayed ten exact requests, mapped the native and tag residues in chain A, and checked variant segregation and RPE measurements against the primary papers. |
| | | | |

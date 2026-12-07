# CFAP53 laterality and cilia-type-specific dynein localization

Biallelic CFAP53 variants segregated with laterality defects in human families. Fish and mouse studies measured ciliary motility and axonemal protein localization in defined tissues. [Original family study](https://pubmed.ncbi.nlm.nih.gov/22577226/) · [Zebrafish study](https://pubmed.ncbi.nlm.nih.gov/26531781/) · [Mouse study](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009232)

| Evidence | Finding and scope |
| --- | --- |
| Human pedigrees and allele | Perles and colleagues reported homozygous c.1213+1G>A in two siblings from a consanguineous family, one with situs inversus totalis and one with complex heterotaxy. Patient fibroblast RT-PCR and cDNA sequencing showed exon 6 skipping. Immunoblotting showed a shorter protein band. On NM_145020.5, exon 6 comprises transcript bases 1088–1304 and ends at coding base 1213. RefSeqGene NG_042815.1 aligns this 217-base exon to g.28407–28623 and the next genomic base is G at g.28624. NM_145020.5 translates to NP_659457.2, identical to the 514-residue reviewed UniProt Q96M91 sequence v2. [Family study, Fig. 2](https://doi.org/10.1136/jmedgenet-2011-100457) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/276343303/) · [Transcript](evidence/transcript.gb) · [Genomic interval](evidence/splice-reference.fa) · [RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Human cilia observations | Narasimhan and colleagues examined respiratory cilia from a separate individual with homozygous CFAP53 loss and situs inversus totalis. Gur and colleagues reported longer cilia in cultured patient cells than in controls in their follow-up of the Perles family. These measurements sample human respiratory epithelium or cultured cells. [Respiratory-cilia study](https://pubmed.ncbi.nlm.nih.gov/25504577/) · [Patient-cell study](https://pubmed.ncbi.nlm.nih.gov/28621423/) |
| Zebrafish laterality organizer | Noël and colleagues used imaging to assess cilia rotation in Kupffer’s vesicle. Rotation was disrupted in cfap53 mutants. Narasimhan and colleagues reported substantially milder motility defects in zebrafish kidney cilia than in the laterality organ. [Noël et al.](https://pubmed.ncbi.nlm.nih.gov/26531781/) · [Narasimhan et al.](https://pubmed.ncbi.nlm.nih.gov/25504577/) |
| Mouse nodal and tracheal cilia | In Cfap53-null mice, embryonic nodal cilia were immotile. DNAH5 immunostaining and DNAH11::Venus imaging lost their axonemal signals at the node. Both signals were retained in tracheal cilia, which still beat with an altered waveform. The protein-trafficking model in the paper is an interpretation of these and related observations. [Mouse study, Figs. 2–5 and 10](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009232) |
| Human prediction and annotations | Predicted human AF-Q96M91-F1 v6 spans 1–514, mean pLDDT 86.0. InterPro maps CFAP53/TCHP IPR043596 to 24–510 and IPR043597 to 158–485. HPA ENSG00000172361 reports group-enriched bulk RNA in choroid plexus, fallopian tube and testis at 19.4, 26.8 and 76.5 nTPM, respectively. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | Human STRING reports MNS1 with a combined score of 0.947, an experimental-channel score of 0.807 and a text-mining score of 0.520. The mouse readouts above measure axonemal localization of other named proteins. [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [bf3fe4a87a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/bf3fe4a87a8da9f79e57d00ab945a48a4cd5ba01) | Replayed nine public source requests, independently matched all 514 human residues, aligned the complete 217-base exon and confirmed the genomic GT donor at c.1213+1. Checked the original family cDNA and immunoblot, human cilia observations, and separate zebrafish and mouse experiments. |

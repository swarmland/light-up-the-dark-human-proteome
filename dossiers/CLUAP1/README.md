# CLUAP1 retinal genetics and ciliary readouts

Human CLUAP1, now also listed as IFT38, has been implicated in a retinal disease case and a separate multisystem ciliopathy case. The localization and rescue measurements were made in different animal preparations. [Retinal report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965339/) · [Multisystem report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5495032/)

| Evidence | Finding and scope |
| --- | --- |
| Human retinal case | Whole-exome sequencing of 212 previously unsolved Leber congenital amaurosis probands identified one proband with a homozygous variant reported as p.Leu273Phe on the long transcript and p.Leu107Phe on the short transcript. These are two descriptions of the same allele. The contemporary reference chains place the same leucine at 273 and 107, respectively. [Retinal study, Fig. 1 and variant table](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965339/) |
| Human multisystem case | A separate trio exome study identified p.Met113Arg and p.Arg230Ter on opposite parental alleles in a child with Joubert and oral–facial–digital overlap features. The authors reported no retinal degeneration at the last examination at age nine. [Trio study, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5495032/) |
| Mouse retinal localization | Immunohistochemistry in adult mouse retina placed CLUAP1 near the tip and base of the acetylated α-tubulin signal marking photoreceptor connecting cilia. This staining describes endogenous protein distribution in mouse tissue. [Retinal study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965339/) |
| Zebrafish rescue | The investigators compared reference zebrafish cluap1 with zebrafish cluap1 altered at the residue corresponding to human Leu273. Their ortholog alignment cites zebrafish NP_998173.1. The altered construct rescued the spine curvature phenotype less efficiently than the reference. This endpoint leaves rescue of retinal function and the magnitude of any effect in human photoreceptors unresolved. [Retinal study, Figs. 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4965339/) · [Zebrafish reference](evidence/zebrafish.fa) |
| Frog transport comparison | In Xenopus multiciliated cells expressing tagged human CLUAP1, Met113Arg localized to the axoneme and basal body, but its mean transport velocities in both directions were lower than for wild type. The human Arg230Ter construct gave too little detectable protein for further transport assessment. [Multisystem study, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5495032/) |
| Human sequence and structure | UniProt Q96AJ1 sequence version 4 matches NP_055856.1 at all 413 residues. NP_079069.1 matches the last 247 residues of the long chain. AlphaFold returns v6 predictions for both chains, AF-Q96AJ1-F1 across 1–413 with mean pLDDT 77.44 and AF-Q96AJ1-2-F1 across 1–247 with mean pLDDT 74.69. Both are predictions for individual chains. [UniProt](evidence/identity.json) · [Long RefSeq](evidence/canonical.fa) · [Short RefSeq](evidence/short.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro reports the clusterin-associated protein 1 family match IPR019366 across 1–413. HPA ENSG00000103351 classifies the bulk RNA signal as having low tissue specificity. The expression summary gives no photoreceptor-specific protein abundance. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | The human STRING IFT57 edge has scores of 0.999 combined, 0.999 experimental and 0.814 text mining. This aggregated association gives no binding affinity or measurement of the effect of Leu273Phe on the complex. [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved files. To check fresh responses, run the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [3190a6ee87](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3190a6ee87270bddb295ec64601849369fcc1900) | Nine saved and live records passed. The study cloned the tagged construct from human cDNA and expressed it in Xenopus multiciliated cells. Both measured transport directions slowed for Met113Arg, and Arg230Ter protein signal was too low for transport assessment. [Methods and Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5495032/) |
| | | | |

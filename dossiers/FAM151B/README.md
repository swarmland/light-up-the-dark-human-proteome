# Human FAM151B and the mouse retinal phenotype

Mouse Fam151b loss disrupts photoreceptor function around eye opening and precedes rapid photoreceptor loss. The mouse experiment motivates studying the human ortholog. A human retinal disease association and the protein’s biochemical activity remain open. [Primary retinal study](https://www.nature.com/articles/s41598-019-57398-4) · [Human reference](evidence/identity.json)

| Evidence | Finding and scope |
| --- | --- |
| Mouse retinal physiology | At postnatal day 15, Fam151b-null mice had a reduced dark-adapted electroretinogram a-wave at the stronger flash intensity. The lower-intensity comparisons at that age did not reach statistical significance. At day 21, little or no a-wave remained. The study compared mutant mice with wild-type littermates. [Fig. 4](https://www.nature.com/articles/s41598-019-57398-4#Fig4) |
| Mouse retinal histology | Mutant and wild-type littermates had comparable photoreceptor nuclear counts at days 11 and 15. GFAP immunostaining increased by day 15 in the mutants, and the outer nuclear layer was markedly reduced by day 21. This timing places functional changes and retinal stress before detectable photoreceptor nuclear loss. [Fig. 3](https://www.nature.com/articles/s41598-019-57398-4#Fig3) |
| Paralog comparison | One-year-old Fam151a-null mice had ERG and retinal morphology comparable to controls. At day 21, loss of both paralogs did not worsen the observed retinal morphology of Fam151b-null littermates. This comparison concerns the tested mouse lines and endpoints. [Figs. 7–8](https://www.nature.com/articles/s41598-019-57398-4#Fig7) |
| Human identity and structure | UniProt Q6UXP7 sequence version 2 matches RefSeq NP_991111.2 at all 276 residues. AlphaFold AF-Q6UXP7-F1 v6 covers residues 1–276 with mean pLDDT 94.62. The mouse study compared a predicted human FAM151B structure with other enzyme structures. These comparisons suggest a possible fold and leave substrate and catalytic activity unresolved. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) · [Primary structural comparison](https://www.nature.com/articles/s41598-019-57398-4#Fig1) |
| Domain and expression | InterPro reports a menorin-like domain IPR019356 at 7–272. HPA ENSG00000152380 reports tissue-enhanced bulk RNA in bone marrow at 4.4 nTPM. The atlas measurement gives no photoreceptor-specific protein abundance. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING reports a LINGO3 association with a 0.879 combined score, 0.817 experimental score and 0.369 text-mining score. The aggregated record gives no direct affinity or retinal mechanism. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` here to verify the saved files. To check live responses, run the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [49d1eb4669](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/49d1eb4669e236d94dedf40b236f7271dd7001c4) | Replayed the seven source requests, compared the reference chains and checked the timing and paralog comparisons against the primary figures. |
| | | | |

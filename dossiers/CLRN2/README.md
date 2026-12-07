# Clarin-2 and the two RNA products of the human hearing-loss allele

Human CLRN2 NM_001079827.2:c.494C>A, identified by homozygosity mapping and exome sequencing, segregated with recessive prelingual hearing loss in an extended Iranian family. The same nucleotide change yielded two RNA products in exon-trapping assays. The predicted protein consequence depends on which RNA is translated. [Human pedigree and splice assays](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798/)

| Evidence | Observation and scope |
| --- | --- |
| Reporter RNA | Sequencing showed that the normally spliced product retained the variant, predicting p.Thr165Lys. The other product retained intron 2, predicting p.Gly146LysfsTer26. The investigators observed both outcomes using two exon-trapping systems across COS-7, ARPE-19 and HEK 293T cells. Among 26 cloned amplicons in the reported series, 23 were normally spliced and three showed retention. The proportions in native human cochlear cells and the abundance of either protein product remain unknown. [Fig. 3 and Supplementary Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798/) |
| Mouse bundle development | Confocal and scanning electron microscopy followed the clarinet mouse p.Trp4Ter hair bundles from birth. The bundles formed initially, then developed morphological abnormalities. Functional measurements also implicated clarin-2 in stereocilia maintenance. This mouse allele differs from the human family's c.494C>A allele. [Clarinet study](https://pubmed.ncbi.nlm.nih.gov/31448880/) |
| Mouse hearing | In a separate deletion line, homozygotes had auditory brainstem response thresholds of at least 80 dB SPL at the frequencies tested at postnatal day 21 (±1 day). Age-matched wild-type and heterozygous controls had thresholds in the 15–40 dB SPL range. These measurements characterize the mouse deletion. [Fig. 5, deletion line and controls](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798/) |
| Reference and structure | Human UniProt A0PK11 sequence version 1 matches all 232 residues of NP_001073296.1, including Thr165. AlphaFold AF-A0PK11-F1 v6 spans residues 1–232 with mean pLDDT 91.31. This model represents the reference chain. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain | InterPro's clarin family assignment IPR026748 covers residues 1–232. Membership identifies sequence relatives and leaves the biochemical effect of Thr165Lys unresolved. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000249581 classifies bulk tissue RNA as undetected and supplies no tissue-specific nTPM. The bulk summary gives no cochlear hair-cell transcript ratio. [HPA](evidence/atlas.json) |
| Association | Human STRING reports CACNG2 at 0.728 combined, with 0.728 for text mining and zero in the experimental channel. This edge supplies no assay showing direct binding. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here to verify the saved records. To repeat the comparisons against fresh responses, run the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [c458fc90c904](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c458fc90c904ad7638f5d2879c30166822f85d43) | The human c.494C>A reporter yielded 23 normally spliced and three intron-retaining clones in the reported series. These counts come from cloned amplicons in an exon-trap assay. [Fig. 3 and Supplementary Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099798/) |
| | | | |

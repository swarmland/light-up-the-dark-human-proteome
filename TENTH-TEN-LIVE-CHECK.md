# Live source check for dossiers 91–100

Ten dossier verifiers passed on 95 distinct fresh records. A [clean checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/2fb4f3a455b1074d6fd8dcc9f8c141a33f1b778b) verified all 100 unique human UniProt accessions and the matching pinned source and checkout trees. All 100 saved-evidence verifiers and nine tests passed. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/2fb4f3a455b1074d6fd8dcc9f8c141a33f1b778b/TENTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47789422500)

The initial replay ran from 2026-12-07T09:23:46Z to 2026-12-07T09:24:26Z. The PEX16 and MIA3 PubMed summaries initially returned HTTP 429. Both complete manifests and their verifiers passed on serial replay. The follow-up made 19 requests across those manifests and 13 targeted GenBank comparisons, from 2026-12-07T09:24:40Z to 2026-12-07T09:25:30Z. Final comparisons found 68 byte-identical records, 11 outer-whitespace differences and 16 GenBank line-trailing-whitespace differences. [Per-request transcript](TENTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Outer whitespace only | Line trailing whitespace only |
| --- | ---: | ---: | ---: | ---: |
| DNAJC30 | 10 | 8 | 1 | 1 |
| PEX16 | 8 | 6 | 1 | 1 |
| TMEM138 | 9 | 6 | 1 | 2 |
| SLC35A2 | 9 | 6 | 1 | 2 |
| CLPB | 10 | 8 | 1 | 1 |
| FAM149B1 | 9 | 6 | 1 | 2 |
| MIA3 | 11 | 8 | 1 | 2 |
| TTC26 | 9 | 6 | 1 | 2 |
| IFT122 | 11 | 8 | 1 | 2 |
| SCLT1 | 9 | 6 | 2 | 1 |

## Scientific review status

The pinned checkout includes 98 dossiers from the main branch and the pinned versions of LGSN and KRTAP20-2 from the first review batch. Their original PRs remain open for the distinct-review criteria. [LGSN PR](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/2) · [KRTAP20-2 PR](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/3)

At this revision, 72 dossier tables contain one dated author-review entry with a revision. Twenty-eight tables have no dated reviewer entry with a revision. No dossier table records two distinct reviewers. Record each scientific review with the checked revision, date, findings and discrepancies so it can count toward the milestone.

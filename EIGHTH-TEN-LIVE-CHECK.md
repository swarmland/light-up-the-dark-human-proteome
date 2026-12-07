# Live source check for dossiers 71–80

Ten dossier verifiers passed on 116 fresh records. A [clean checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/f822a45fab946ebfc37b51babba425912f00ba9e) verified 80 unique human accessions and their dossier trees against the listed source revisions. All 80 saved-evidence dossier checks and eight repository tests passed. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/f822a45fab946ebfc37b51babba425912f00ba9e/EIGHTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47778212815)

The initial replay ran from 2026-12-07T08:12:34Z to 2026-12-07T08:13:22Z. NCBI returned HTTP 429 for two requests each under NACC1, P4HTM and ATPSCKMT. All three manifests and verifiers passed on serial replay, with 38 requests across those manifests. Eleven other records received a serial whitespace check. The follow-up ran from 2026-12-07T08:15:33Z to 2026-12-07T08:16:53Z. Fourteen GenBank comparisons matched after removing trailing whitespace. [Per-request transcript](EIGHTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Outer whitespace only | Line trailing whitespace only |
| --- | ---: | ---: | ---: | ---: |
| NACC1 | 12 | 9 | 2 | 1 |
| P4HTM | 15 | 11 | 2 | 2 |
| PLEKHM1 | 12 | 9 | 2 | 1 |
| SLC25A46 | 10 | 8 | 1 | 1 |
| ATPSCKMT | 11 | 7 | 4 | 0 |
| KIFBP | 13 | 10 | 1 | 2 |
| CCDC47 | 11 | 8 | 1 | 2 |
| CRIPT | 12 | 9 | 1 | 2 |
| SERAC1 | 9 | 6 | 2 | 1 |
| TMEM63A | 11 | 8 | 1 | 2 |

The ten dossiers are available for scientific review. Record each review in the dossier table with the reviewed revision and findings. Two distinct reviewers per dossier are required for milestone credit.

# Live source check for dossiers 61–70

Ten dossier verifiers passed on 106 fresh records. A clean single-branch clone pinned to [`a171d983a0`](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/a171d983a0cbd2255e01074e3af84124ce69d949) verified 70 unique human accessions and their dossier trees against the listed source revisions. All 70 saved-evidence dossier checks and eight repository tests passed. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/a171d983a0cbd2255e01074e3af84124ce69d949/SEVENTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47771412902)

The initial replay ran from 2026-12-07T07:23:49Z to 2026-12-07T07:24:33Z. NCBI returned HTTP 429 for the TBC1D24 PubMed summary and the UNC45A and CPAMD8 historical GenBank records. All three full manifests and verifiers passed on serial replay. Nine GenBank responses differed in trailing whitespace on otherwise matching lines. The follow-up checks ran from 2026-12-07T07:25:56Z to 2026-12-07T07:26:53Z and verified exact text equality after removing trailing whitespace. [Per-request transcript](SEVENTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Equivalent JSON | Outer whitespace only | Line trailing whitespace only |
| --- | ---: | ---: | ---: | ---: | ---: |
| TBC1D24 | 12 | 10 | 0 | 2 | 0 |
| TTLL5 | 11 | 8 | 0 | 2 | 1 |
| UNC45A | 11 | 8 | 0 | 2 | 1 |
| SLC52A2 | 11 | 9 | 0 | 1 | 1 |
| VMA12 | 11 | 9 | 0 | 1 | 1 |
| SLC26A7 | 11 | 9 | 0 | 1 | 1 |
| CPAMD8 | 8 | 6 | 0 | 1 | 1 |
| FAM20A | 11 | 9 | 0 | 1 | 1 |
| TANGO2 | 11 | 9 | 0 | 1 | 1 |
| CFAP53 | 9 | 6 | 0 | 2 | 1 |

The ten dossiers are available for scientific review. Record each independent review in its dossier table with the reviewed revision and findings. Two distinct reviewers per dossier are required for milestone credit.

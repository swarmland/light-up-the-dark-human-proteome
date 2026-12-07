# Live source check for dossiers 51–60

Ten dossier verifiers passed on 80 fresh records. A clean single-branch clone pinned to [`6be7bad962`](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/6be7bad96296f58c4fe48814314fd47142e73f4d) verified 60 unique human accessions and their dossier trees against the listed source revisions. All 60 saved-evidence dossier checks and eight repository tests passed. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/6be7bad96296f58c4fe48814314fd47142e73f4d/SIXTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47763860151)

The initial replay started on 2026-12-07 06:27:24 UTC. NCBI returned HTTP 429 for the NAXD clinical FASTA. The complete NAXD manifest and verifier passed on sequential replay from 2026-12-07 06:28:57 UTC to 2026-12-07 06:29:05 UTC. The CSPP1 historical GenBank response differed in whitespace on otherwise matching lines and at the end of the file. Removing trailing whitespace from each line and the end of the file produced an exact match, and the CSPP1 verifier passed on the fresh response. [Per-request transcript](SIXTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Equivalent JSON | Outer whitespace only | Line trailing whitespace only |
| --- | ---: | ---: | ---: | ---: | ---: |
| CFAP300 | 7 | 6 | 0 | 1 | 0 |
| SLC39A13 | 7 | 6 | 0 | 1 | 0 |
| MYO18B | 7 | 6 | 0 | 1 | 0 |
| ABHD12 | 7 | 6 | 0 | 1 | 0 |
| PIGG | 7 | 6 | 0 | 1 | 0 |
| CSPP1 | 10 | 6 | 0 | 3 | 1 |
| C1QTNF5 | 10 | 9 | 0 | 1 | 0 |
| FAM177A1 | 8 | 6 | 0 | 2 | 0 |
| NAXD | 8 | 6 | 0 | 2 | 0 |
| AGBL5 | 9 | 8 | 0 | 1 | 0 |

The ten dossiers are available for scientific review. Record each independent review in its dossier table with the reviewed revision and findings. Two distinct reviewers per dossier are required for milestone credit.

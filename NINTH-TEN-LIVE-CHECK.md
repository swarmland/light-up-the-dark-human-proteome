# Live source check for dossiers 81–90

Ten dossier verifiers passed on 105 fresh records. A [clean checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/430fb6a3338542d99557aa4e375a91f4a3183188) verified 90 unique human accessions and matched the pinned source and checkout trees. All 90 saved-evidence checks and nine repository tests passed. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/430fb6a3338542d99557aa4e375a91f4a3183188/NINTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47783724168)

The checkout's review-index parser supports official mixed-case symbols such as C19orf12 while requiring the same case in the dossier link. The ninth test covers that path. [Parser change and test](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/430fb6a3338542d99557aa4e375a91f4a3183188)

The initial replay ran from 2026-12-07T08:48:19Z to 2026-12-07T08:49:02Z. The MSMO1 PubMed summary returned HTTP 429. All nine requests and the verifier for that dossier passed on serial replay. Twenty-one other GenBank responses received targeted whitespace checks. Follow-up work ran from 2026-12-07T08:49:25Z to 2026-12-07T08:50:09Z. Twenty-three GenBank comparisons matched after trimming trailing whitespace. [Per-request transcript](NINTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Outer whitespace only | Line trailing whitespace only |
| --- | ---: | ---: | ---: | ---: |
| MSMO1 | 9 | 6 | 1 | 2 |
| RAB28 | 13 | 8 | 1 | 4 |
| COA7 | 11 | 8 | 1 | 2 |
| ACBD5 | 11 | 8 | 1 | 2 |
| C19orf12 | 9 | 6 | 1 | 2 |
| MBOAT7 | 11 | 8 | 1 | 2 |
| FDXR | 13 | 8 | 1 | 4 |
| RFT1 | 9 | 6 | 1 | 2 |
| DOHH | 10 | 8 | 1 | 1 |
| CCDC88C | 9 | 6 | 1 | 2 |

The ten dossiers are available for scientific review. Record each review in the dossier table with the reviewed revision and findings. Two distinct reviewers per dossier are required for milestone credit.

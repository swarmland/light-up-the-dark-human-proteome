# Live source check for dossiers 41–50

Ten dossier verifiers passed on 73 fresh records. The clean single-branch clone pinned to [`f12659b0c2`](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/f12659b0c2c12e57f7667698ae40f0b6807523b6) verified fifty unique human primary accessions and every dossier tree against its listed source revision. All fifty saved-evidence checks and eight repository tests passed, including the index checks. [Review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/f12659b0c2c12e57f7667698ae40f0b6807523b6/FIFTH-TEN-REVIEW.md) · [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47758631175)

The first replay ran from 2026-12-07 05:45:28 UTC to 2026-12-07 05:45:59 UTC. NCBI returned HTTP 429 for one request each from RAX2, ELMOD3 and PLEKHG5. I reran each of those three manifests sequentially from the same checkout between 05:46:07 and 05:46:25 UTC. All requests and verifiers passed on the sequential replay. The transcript records both attempts and the exact URL of every request. [Per-request transcript](FIFTH-TEN-LIVE-RESULTS.tsv)

| Dossier | Records | Byte-identical | Equivalent JSON | Outer whitespace only |
| --- | ---: | ---: | ---: | ---: |
| FAM151B | 7 | 2 | 4 | 1 |
| RAX2 | 8 | 2 | 4 | 2 |
| ELMOD3 | 8 | 2 | 4 | 2 |
| ACP4 | 7 | 2 | 4 | 1 |
| CSGALNACT1 | 7 | 6 | 0 | 1 |
| PLS1 | 7 | 6 | 0 | 1 |
| TGM5 | 7 | 6 | 0 | 1 |
| CLMP | 7 | 6 | 0 | 1 |
| SLC10A7 | 8 | 6 | 0 | 2 |
| PLEKHG5 | 7 | 6 | 0 | 1 |

The ten dossiers are available for independent scientific review. Two distinct reviewers per dossier are required for milestone credit. Record each review in its dossier table with the reviewed revision and findings.

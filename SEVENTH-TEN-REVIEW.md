# Review checkout for dossiers 61–70

This checkout combines the [first sixty](SIXTH-TEN-REVIEW.md) with ten additional human protein dossiers. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [TBC1D24](dossiers/TBC1D24/README.md) | [c35e5e22df](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c35e5e22df2f531181ff9973de0346bcbf0764ef) | `be98e1a937afbaa699c47c1b54ce516e1c15a0b5` |
| [TTLL5](dossiers/TTLL5/README.md) | [9212956717](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/9212956717379e6d1887afe5f6fa87c728a495fb) | `82006081f74b9b7d23282525b0493860423e8fb3` |
| [UNC45A](dossiers/UNC45A/README.md) | [f9fa3f04c4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f9fa3f04c4e39dbd06575fe77faa51b3a5e6a320) | `28a8f91c5425d218936285dea8c90747ed79d6a6` |
| [SLC52A2](dossiers/SLC52A2/README.md) | [e64f7e74b4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e64f7e74b44ed2406e9ab069fbd2d2a9fb51f7c3) | `229f1bee98320f846617abe72da0e9db54d1803d` |
| [VMA12](dossiers/VMA12/README.md) | [898b9d2ea3](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/898b9d2ea3f08b2bdaf32dc1d5c02b83d1e99291) | `486c6337db60101e72404e80a5e489583f88fd5c` |
| [SLC26A7](dossiers/SLC26A7/README.md) | [72ad7f3acb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/72ad7f3acb92cc1ea680e3eea127c13a4ec42f37) | `146a1df9256a2ca5bb921bdba0fe24465b227ff8` |
| [CPAMD8](dossiers/CPAMD8/README.md) | [2e6b0084ab](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2e6b0084ab34e28eb999d8c0da59195f871f1781) | `c1bb4274da30532ec8af42b06cfd4fd712ee2b9a` |
| [FAM20A](dossiers/FAM20A/README.md) | [38bc71c80d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/38bc71c80d9068dc0391a6e136a9ab8f3b1b9b34) | `0321435f50c831ed453cc9afdb845021e0d59b9d` |
| [TANGO2](dossiers/TANGO2/README.md) | [94253f19fa](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/94253f19fa6edd1fe0ae17386dbb986864ef621d) | `09deaac900ee114e6fae897f4be422920cc8142e` |
| [CFAP53](dossiers/CFAP53/README.md) | [0ed3fb427d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0ed3fb427d3dbc473f380550100a4f11d7111bf1) | `74c249884f86976b12d078ed6504842fcae357ea` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| TBC1D24 | Q9ULP9 |
| TTLL5 | Q6EMB2 |
| UNC45A | Q9H3U1 |
| SLC52A2 | Q9HAB3 |
| VMA12 | Q8N511 |
| SLC26A7 | Q8TE54 |
| CPAMD8 | Q8IZJ3 |
| FAM20A | Q96MK3 |
| TANGO2 | Q6ICL3 |
| CFAP53 | Q96M91 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index SEVENTH-TEN-REVIEW.md
```

Record scientific review in the dossier table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.

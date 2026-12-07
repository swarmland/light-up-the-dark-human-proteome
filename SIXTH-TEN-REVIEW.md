# Review checkout for dossiers 51–60

This checkout combines the [first fifty](FIFTH-TEN-REVIEW.md) with ten additional human protein dossiers. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [CFAP300](dossiers/CFAP300/README.md) | [17a05a8e5d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/17a05a8e5d8447d58050a28a5c31c72f994572fc) | `8a4be27d52b08e3920362a4c77ae8ab6476712f7` |
| [SLC39A13](dossiers/SLC39A13/README.md) | [6165eba0a1](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6165eba0a10a1eb7431329f56950f0045ee1da3f) | `81005b833461e8160330c8b16771c1add8a70f37` |
| [MYO18B](dossiers/MYO18B/README.md) | [ef8ee706f9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ef8ee706f9dbdcb226e9f87e119644aae73da57a) | `cadad5cf282e41b5be2a67f753b29325113d50df` |
| [ABHD12](dossiers/ABHD12/README.md) | [f6829df56e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f6829df56ed16bdeb51b13feca22c1ce53545dbd) | `574afc0633d692911215efdac38408cf113e4c9a` |
| [PIGG](dossiers/PIGG/README.md) | [43db1bfa7c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/43db1bfa7c5ab541d32ed5dccb9064094685eb43) | `23100ee6fa8f088cf470c2299d648585f1eebc0f` |
| [CSPP1](dossiers/CSPP1/README.md) | [68c28f8a64](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/68c28f8a648ca86b7c6a8be39945f2026d8be32e) | `0604ea1848ea319e5cb92d55a0dffefe6137d1de` |
| [C1QTNF5](dossiers/C1QTNF5/README.md) | [bde2555055](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/bde25550557e7b59b3b60843b02119eea0102aaf) | `2a38f203d0ae844a7580e651fe3ec0f4a2ef5f54` |
| [FAM177A1](dossiers/FAM177A1/README.md) | [54d807afc4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/54d807afc4e67a5efbf0f89a6b635193fb3efdef) | `f7bbeed510aea9a6f96c2e49533e9ffeea9dbf9c` |
| [NAXD](dossiers/NAXD/README.md) | [5f2c9b591c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5f2c9b591c2ed0ec5e3f3c9d44afbe04f6c20137) | `b8c8b18a51a75dbf5d553cbb8c4c1c743544e14c` |
| [AGBL5](dossiers/AGBL5/README.md) | [61ae4db098](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/61ae4db0985a0fa1b22328f648d1cb2e4103b827) | `704d1bdbfa54c49e441d34d2c37fec9c40107107` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| CFAP300 | Q9BRQ4 |
| SLC39A13 | Q96H72 |
| MYO18B | Q8IUG5 |
| ABHD12 | Q8N2K0 |
| PIGG | Q5H8A4 |
| CSPP1 | Q1MSJ5 |
| C1QTNF5 | Q9BXJ0 |
| FAM177A1 | Q8N128 |
| NAXD | Q8IW45 |
| AGBL5 | Q8NDL9 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index SIXTH-TEN-REVIEW.md
```

Record scientific review in the dossier table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.

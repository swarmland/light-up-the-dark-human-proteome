# Review checkout for dossiers 81–90

This checkout combines the [first eighty](EIGHTH-TEN-REVIEW.md) with ten additional human protein dossiers. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [MSMO1](dossiers/MSMO1/README.md) | [47cd109dc5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/47cd109dc5381fd5c99d85b6a22c5ab3d5a84524) | `421bb9a50bc9df66d3b250094dc61e8de23fd651` |
| [RAB28](dossiers/RAB28/README.md) | [fda91405a5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fda91405a56e614f19cb4da823ea6b952b1edffa) | `033634f6b06a335e80b0c9bac0044fa7d7213d14` |
| [COA7](dossiers/COA7/README.md) | [48ae81f2f1](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/48ae81f2f1e0597916089030b478a1c8765fea7a) | `e39c6d361670f510c5de65137bead10525dadf4c` |
| [ACBD5](dossiers/ACBD5/README.md) | [111a874e0e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/111a874e0e566b57e3439fcd81e1449926b68541) | `29725a9c0a2ffad572b7d0071f7d9a08cc7e3674` |
| [C19orf12](dossiers/C19orf12/README.md) | [33fb05b8d9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/33fb05b8d9fd1113d147d64a961e0bd370f2ca31) | `6ddf666d6bb57ab31a8862d59ac188397796eb2a` |
| [MBOAT7](dossiers/MBOAT7/README.md) | [05bc1f8a66](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/05bc1f8a66ac522a4ff2aceff3b7c03e9a0dd7fb) | `22c9b70c3c90eb2ed5fe03b61ef192d0a7f03535` |
| [FDXR](dossiers/FDXR/README.md) | [75efe046be](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/75efe046be76185acee574a43895e1ff17aa8099) | `92851a7324f14a7d66b3dc6ad78a1bc406ce3250` |
| [RFT1](dossiers/RFT1/README.md) | [c53d1b1a6c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c53d1b1a6c2064ce4945dd7845e016113fe37e2d) | `de174f7f4894d5f3bc1bf1cd845197a3c264fc45` |
| [DOHH](dossiers/DOHH/README.md) | [c6dd10c44e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c6dd10c44e34859706ece293917999a8816ac0ca) | `1b89110c7a2c2067442ff930d17906fb533f1404` |
| [CCDC88C](dossiers/CCDC88C/README.md) | [40522af8d8](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/40522af8d882136036dbe722ae3623ad35d8f45a) | `9b38a30bc83c207da818ae8ab1e391e0755137b5` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| MSMO1 | Q15800 |
| RAB28 | P51157 |
| COA7 | Q96BR5 |
| ACBD5 | Q5T8D3 |
| C19orf12 | Q9NSK7 |
| MBOAT7 | Q96N66 |
| FDXR | P22570 |
| RFT1 | Q96AA3 |
| DOHH | Q9BU89 |
| CCDC88C | Q9P219 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index NINTH-TEN-REVIEW.md
```

Record scientific review in the dossier table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.

# Review checkout for dossiers 91–100

This checkout combines the [first ninety](NINTH-TEN-REVIEW.md) with ten additional human protein dossiers. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [DNAJC30](dossiers/DNAJC30/README.md) | [aa1e7a0472](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/aa1e7a04727cc47cc1700f5ce49e385d49775d94) | `84ff6ea8e1764668d82ed114c1e97a989e11329c` |
| [PEX16](dossiers/PEX16/README.md) | [65531d6421](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/65531d6421bf39f97c3f30c436f4e141e284d25d) | `26d831b00c8e6e62cd44babcb7cd87c1ec007963` |
| [TMEM138](dossiers/TMEM138/README.md) | [61e94faced](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/61e94facedc27ba9fa30d17ebdf41d499d9e0717) | `80ec960317c3c272f4b1eb739124cfb8a10e9e42` |
| [SLC35A2](dossiers/SLC35A2/README.md) | [4a0beb408c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4a0beb408ccf5e95ddd0f5bbf1cdc9892173fb32) | `13a6a1c831eaf00b2b602f92b258ab4592b517c5` |
| [CLPB](dossiers/CLPB/README.md) | [0e10007dd0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0e10007dd05217d9667f15f4737485a5ea7fb568) | `288ca6dcdf456fb3ddb988cc25b29504f717b799` |
| [FAM149B1](dossiers/FAM149B1/README.md) | [0e78d0a93f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0e78d0a93ff0f8f62aff16322220fd613657d074) | `35a6e9fdb70c210a46392d7e3601caca00102e62` |
| [MIA3](dossiers/MIA3/README.md) | [7f76f1e567](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7f76f1e5676829d4310239fdb409bbb8fd94d19d) | `fee3d85321428cbabc368aaa66bad0fd58ad4547` |
| [TTC26](dossiers/TTC26/README.md) | [f124ff51ff](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f124ff51ff0c01ed53e1968076de6cad69f2ea07) | `d0bfb7053c62e0a07a6f09da220635d4514eed92` |
| [IFT122](dossiers/IFT122/README.md) | [1f51f38d60](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/1f51f38d603dad9ee6842328672f1c645bc9a1c2) | `fa7a2b9a38716a9f33d9c62d89a35ebd621fe4db` |
| [SCLT1](dossiers/SCLT1/README.md) | [26ca2216d7](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/26ca2216d764d4c91dd29355472e8e5e7338d9f6) | `5bda5edf88febbdc996d97b6100e513c56ad0cb1` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| DNAJC30 | Q96LL9 |
| PEX16 | Q9Y5Y5 |
| TMEM138 | Q9NPI0 |
| SLC35A2 | P78381 |
| CLPB | Q9H078 |
| FAM149B1 | Q96BN6 |
| MIA3 | Q5JRA6 |
| TTC26 | A0AVF1 |
| IFT122 | Q9HBG6 |
| SCLT1 | Q96NL6 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index TENTH-TEN-REVIEW.md
```

Record scientific review in the dossier table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.

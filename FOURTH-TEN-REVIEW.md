# Review checkout for dossiers 31–40

This checkout combines the [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md) and [third ten](THIRD-TEN-REVIEW.md) with ten more human proteins. Each row pins the merged commit and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [WDR72](dossiers/WDR72/README.md) | [4ad19af82e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4ad19af82e300f94730d77aae0e4899042e28102) | `3688fdc0ffbbe82bcb904494e1759c8140761b47` |
| [TPRN](dossiers/TPRN/README.md) | [4ad19af82e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4ad19af82e300f94730d77aae0e4899042e28102) | `bebeeaa287bdcb6af96f39e89cdae32cc7adf9c9` |
| [TOMT](dossiers/TOMT/README.md) | [3d1b76d32e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d1b76d32eb16e3c446a9e57756ed40589709099) | `e58f702f701e755f6931932abafa9c5c7706e258` |
| [IMPG2](dossiers/IMPG2/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `8513756cc6b30a7fd71eee9fd326dca2fb2c2b7f` |
| [CYS1](dossiers/CYS1/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `c19aabe18a8226d8548b99f5a069343fd2655a0d` |
| [POC1B](dossiers/POC1B/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `95dd270c026fb1abeaac86ec345eeaabfb37318d` |
| [CCDC66](dossiers/CCDC66/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `768ce36e2e72052625f12dd74849b7285ea91028` |
| [LCA5](dossiers/LCA5/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `6b4710332b5b5904d894c99fb8b8cc03f9d9840e` |
| [MINAR2](dossiers/MINAR2/README.md) | [c974c9cc6a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c974c9cc6ac789419f1e7a1de649f91e101c33ad) | `4e1b279ce2653696cb967517774aee416775d11d` |
| [CLUAP1](dossiers/CLUAP1/README.md) | [ca5f7f628d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ca5f7f628de579793a025b07fe1997f2c63d607e) | `e58de4c8a17d9cec9b5b27988f9122214f02aad5` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| WDR72 | Q3MJ13 |
| TPRN | Q4KMQ1 |
| TOMT | Q8WZ04 |
| IMPG2 | Q9BZV3 |
| CYS1 | Q717R9 |
| POC1B | Q8TC44 |
| CCDC66 | A2RUB6 |
| LCA5 | Q86VQ0 |
| MINAR2 | P59773 |
| CLUAP1 | Q96AJ1 |

## Verify the checkout

Run these commands from the repository root. Record each independent scientific review with the dossier revision and the checks performed.

```sh
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index FOURTH-TEN-REVIEW.md
```

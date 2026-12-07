# Review checkout for dossiers 41–50

This checkout combines the [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md), [third ten](THIRD-TEN-REVIEW.md) and [fourth ten](FOURTH-TEN-REVIEW.md) with ten more human proteins. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM151B](dossiers/FAM151B/README.md) | [81916b05e6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/81916b05e69526633a24954aa4bef9c8c60d308d) | `5c4895ee631d03627ab21184943ae1c22d02bbd6` |
| [RAX2](dossiers/RAX2/README.md) | [ca5f7f628d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ca5f7f628de579793a025b07fe1997f2c63d607e) | `207d6d685fc848e894c7afde824d986a1896b30d` |
| [ELMOD3](dossiers/ELMOD3/README.md) | [429f8586cc](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/429f8586cc5d427cfdf6542a91ad827c2bdc3697) | `f814e86080448608c2b8a50dad8898e7dea68d84` |
| [ACP4](dossiers/ACP4/README.md) | [433835ed17](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/433835ed173cc68d92e085f32ed0cad6234b758f) | `9f1547998d170abf2e89eaceb1425e37f19deb8a` |
| [CSGALNACT1](dossiers/CSGALNACT1/README.md) | [b1cd0a7378](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b1cd0a737808051991ce099b105217a753e38f2f) | `7f52c68e46788724077aa9d27278adc0f56cc01b` |
| [PLS1](dossiers/PLS1/README.md) | [f60cb3a684](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f60cb3a6841523b200805fd0d954a038321db229) | `b4048869bd84879c840c6dc77d26272be2ca9d98` |
| [TGM5](dossiers/TGM5/README.md) | [f4f04157f4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f4f04157f4d8ae5c35721986a34887fe9e857563) | `795b049663a9ee4601a8bb6da8345ecc84c31071` |
| [CLMP](dossiers/CLMP/README.md) | [281853eb89](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/281853eb8952a61e11a61b317a9eb3dda3c489e9) | `e6c35bf93430da4754acb9fd330f2427f73bdcaa` |
| [SLC10A7](dossiers/SLC10A7/README.md) | [e2d1dbaf15](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2d1dbaf15b253b8949ff3eba0f31d14f039ac63) | `7b14e78240edb083680aef630c655f77452f719b` |
| [PLEKHG5](dossiers/PLEKHG5/README.md) | [3d2d29a443](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d2d29a4433aab83c9743ad9945e72bddb637e43) | `c0b0a80daef47a37a9c19618dc1d18447b688e65` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| FAM151B | Q6UXP7 |
| RAX2 | Q96IS3 |
| ELMOD3 | Q96FG2 |
| ACP4 | Q9BZG2 |
| CSGALNACT1 | Q8TDX6 |
| PLS1 | Q14651 |
| TGM5 | O43548 |
| CLMP | Q9H6B4 |
| SLC10A7 | Q0GE19 |
| PLEKHG5 | O94827 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index FIFTH-TEN-REVIEW.md
```

Record independent scientific review in the dossier review table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.

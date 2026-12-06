# Review checkout for dossiers 21–30

The [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md) and ten dossiers below cover thirty distinct human UniProt accessions. Each source link pins the commit containing the dossier and its saved evidence.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [OTOA](dossiers/OTOA/README.md) | [0ec238235c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0ec238235c85e72639844474652726af0e14494c) | `7bfde879275dcb152950ef1a073906a170afc97e` |
| [AMTN](dossiers/AMTN/README.md) | [dc14b17672](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dc14b17672210df201a6140b1a81ae467781e6f0) | `285a30b243d2fa53c62ec034495d49668d1f1652` |
| [KERA](dossiers/KERA/README.md) | [504f2618af](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/504f2618af6ed5a45c1f50767e114dd35bc72e40) | `92e2e535fd7521fe618ae7403de0f8388431b7aa` |
| [CEACAM16](dossiers/CEACAM16/README.md) | [396a672a3e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/396a672a3e870c33dc1bbb56cca74ea9953658e1) | `85e670ac477a8dc8ac121e3ee3409fa994f8ed92` |
| [LIM2](dossiers/LIM2/README.md) | [c1dda843ef](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c1dda843efcc7d836c455e7856f6854b0cd09bae) | `372f23d3a55876552fb5a2239962356c3c64d105` |
| [BFSP1](dossiers/BFSP1/README.md) | [5e28c312b6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5e28c312b6a95ea2af4d65e17541e67aa163db8e) | `bb84b41ef006784d9de5abe63f38851097f85cc1` |
| [CFAP418](dossiers/CFAP418/README.md) | [f5d490d98e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5d490d98e8afb8f462df244193543473f500f06) | `71bc2a35c65ff0a731623ea1561ddb77e5457593` |
| [TMEM114](dossiers/TMEM114/README.md) | [02a321a9d9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/02a321a9d926b03ee17c8201541b5815c27ec9c7) | `6c08e0257ea2a3af06199f94a5d3708ed1dfbe58` |
| [CLRN2](dossiers/CLRN2/README.md) | [66436bd240](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/66436bd240dd58ec13abb99be709651729ba5fe4) | `6bd048a7ca62a252ecfb29e3bdf385ff20a4b6e9` |
| [OTOG](dossiers/OTOG/README.md) | [37269d319b](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/37269d319be7225b73eb70dabb2c2b2a5177bbff) | `7a9356de493367bb96cf64e4c324facee0bc4eaa` |

## Human accessions

| Protein | UniProt accession |
| --- | --- |
| OTOA | Q7RTW8 |
| AMTN | Q6UX39 |
| KERA | O60938 |
| CEACAM16 | Q2WEN9 |
| LIM2 | P55344 |
| BFSP1 | Q12934 |
| CFAP418 | Q96NL8 |
| TMEM114 | B3SHH9 |
| CLRN2 | A0PK11 |
| OTOG | Q6ZRI0 |

## Verify the checkout

Run both commands from the repository root. The first checks the thirty cited source trees and the second executes each dossier’s offline evidence checks. Record independent scientific review findings in the relevant dossier, including the commit examined.

```sh
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
```

# Review checkout for dossiers 21–30

The [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md) and ten dossiers below cover thirty distinct human UniProt accessions. Each source link pins the commit containing the dossier and its saved evidence.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [OTOA](dossiers/OTOA/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `7e42518d416d59a8133d4da5f232cd9c6eadbc9f` |
| [AMTN](dossiers/AMTN/README.md) | [3d1b76d32e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d1b76d32eb16e3c446a9e57756ed40589709099) | `81eb3d0bd5ec9335d64561977b6a0eeb22806455` |
| [KERA](dossiers/KERA/README.md) | [3d1b76d32e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d1b76d32eb16e3c446a9e57756ed40589709099) | `faf5364de9cbc4c2f3206de3e25f8c1f8e843214` |
| [CEACAM16](dossiers/CEACAM16/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `c79e4218aa39a39c31e48214c057396ca33d2e05` |
| [LIM2](dossiers/LIM2/README.md) | [3d1b76d32e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d1b76d32eb16e3c446a9e57756ed40589709099) | `3528026901107dd2d0bdc9cba45054bfd9b317ec` |
| [BFSP1](dossiers/BFSP1/README.md) | [3d1b76d32e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3d1b76d32eb16e3c446a9e57756ed40589709099) | `6ea7764b5e5c41bdfded326c7750a0e00ea0b79f` |
| [CFAP418](dossiers/CFAP418/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `29faab05b8a65d70b01589be90d80dac78de1244` |
| [TMEM114](dossiers/TMEM114/README.md) | [4ad19af82e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4ad19af82e300f94730d77aae0e4899042e28102) | `bd1ffaa3cf95fc5adb4a8621db82ee73aa42ee85` |
| [CLRN2](dossiers/CLRN2/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `7591a2fe765761f9c6f73d480fd010c160e67899` |
| [OTOG](dossiers/OTOG/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `b0ad20ac9947dc3159b943fe77b5ce1c5b6adae6` |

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

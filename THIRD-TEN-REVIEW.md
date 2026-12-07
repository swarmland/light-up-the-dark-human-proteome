# Review checkout for dossiers 21–30

The [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md) and ten dossiers below cover thirty distinct human UniProt accessions. Each source link pins the commit containing the dossier and its saved evidence.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [OTOA](dossiers/OTOA/README.md) | [b66030e653](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b66030e653b182b949554f8aed202cac085bf096) | `713594b09b7c4df566380f14dea971ca2b5f8b07` |
| [AMTN](dossiers/AMTN/README.md) | [6acbefe7aa](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/6acbefe7aad0360b595d68880e0594f28f18040e) | `35df364b66844ae3b37e12b0f33fc68e5bd824b6` |
| [KERA](dossiers/KERA/README.md) | [4960efbc88](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4960efbc8800e223c346b6935ea159d366e341b0) | `30a5d04711eaba869f77e5e261ece6a117e7f515` |
| [CEACAM16](dossiers/CEACAM16/README.md) | [b22d1d0e78](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b22d1d0e786d95c16039c9493fb3010bb10fd08e) | `98d61b8e9214a18b28d7dff1635a0d867641133f` |
| [LIM2](dossiers/LIM2/README.md) | [d0b5397032](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d0b5397032ea2be0ad1009a76dbb60d4d7fa5cf8) | `972e64ab3098dbcdb8d25a22ebc600faafb229a9` |
| [BFSP1](dossiers/BFSP1/README.md) | [f3908cc09b](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f3908cc09b2808d45cccba8bb93bf9157c3aa358) | `7dcf5ced58f2427526c6b03d8847acaeb20fdd7f` |
| [CFAP418](dossiers/CFAP418/README.md) | [cef647c62e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cef647c62e54d19c7eca8217abd6125072e6a49d) | `273c69bbaa893453b565e46f0d9d747898e41642` |
| [TMEM114](dossiers/TMEM114/README.md) | [2c8982beac](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2c8982beacf3fe3cefc9c9650ba4b2db3e80c056) | `294f47c57d7175309a0a8961079f73c3b92cc477` |
| [CLRN2](dossiers/CLRN2/README.md) | [c458fc90c9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c458fc90c904ad7638f5d2879c30166822f85d43) | `cc1d4c9d0a88fbd5adf516ececfcd264285507d3` |
| [OTOG](dossiers/OTOG/README.md) | [4c8f902916](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4c8f9029160e0f2e70d2e04830768b342eb01593) | `6d18356d79044fab5d6d20bd1aeea58cffd3c75b` |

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

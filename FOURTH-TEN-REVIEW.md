# Review checkout for dossiers 31–40

This checkout combines the [first ten](FIRST-TEN-REVIEW.md), [second ten](SECOND-TEN-REVIEW.md) and [third ten](THIRD-TEN-REVIEW.md) with ten more human proteins. Each row pins the merged commit and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [WDR72](dossiers/WDR72/README.md) | [d5db5eb041](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d5db5eb0416a64da7ed8d496631af9d45efcc418) | `4b7bd94859caf0785536175a61a1ca47d7a2e905` |
| [TPRN](dossiers/TPRN/README.md) | [7cc128150f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7cc128150f746be6062d0e3ed34e6d6c50914df8) | `501889e17ae33bbe9c4ba39e09f18633e452a066` |
| [TOMT](dossiers/TOMT/README.md) | [659d55e520](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/659d55e520ec660405321cad722452ef29b954b0) | `2bc17467a4f9fd072e4f7ea1bab0ad4638fdbed0` |
| [IMPG2](dossiers/IMPG2/README.md) | [dcd9e196f1](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dcd9e196f13b5f759ce32227fd92c22b4d51f0f2) | `e9e81bd385f10539af908eeacd37735141fa8f9c` |
| [CYS1](dossiers/CYS1/README.md) | [b9a1015498](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b9a1015498f726a748268b33cfe2d850d47e3626) | `f95fca321b25cc6d2186a51b0141cf7385edb8e8` |
| [POC1B](dossiers/POC1B/README.md) | [64fbce4574](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/64fbce45746dbbd361652f18f044115dddac76fc) | `aa317db66af95210db19aea192b21668ab0b7146` |
| [CCDC66](dossiers/CCDC66/README.md) | [4983748400](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4983748400cf3283581fe6278825b1ebd7499ed9) | `4a8c5e3c0420061300ba5d83600b312dac83d1f7` |
| [LCA5](dossiers/LCA5/README.md) | [4492904b60](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4492904b6047665a246d19c247e0f2a2feb11155) | `ba20416d459a02c8d58e1a0a4ddf690866441953` |
| [MINAR2](dossiers/MINAR2/README.md) | [c974c9cc6a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c974c9cc6ac789419f1e7a1de649f91e101c33ad) | `4e1b279ce2653696cb967517774aee416775d11d` |
| [CLUAP1](dossiers/CLUAP1/README.md) | [3190a6ee87](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3190a6ee87270bddb295ec64601849369fcc1900) | `4d3e9de490e804bacc418da7e7aa560a2fb078e7` |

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

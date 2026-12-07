# Live source check for dossiers 21–30

Between 2026-12-07 04:39:18 UTC and 2026-12-07 04:39:48 UTC, ten dossier verifiers passed on 70 fresh records from a clean single-branch clone. The source trees are pinned by the [thirty-dossier checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/edbfb0685193c9d55968765211b9c00066f17798).

| Dossier | Fresh records | Byte-identical | Outer whitespace only |
| --- | ---: | ---: | ---: |
| [OTOA](dossiers/OTOA/sources.tsv) | 6 | 5 | 1 |
| [AMTN](dossiers/AMTN/sources.tsv) | 6 | 5 | 1 |
| [KERA](dossiers/KERA/sources.tsv) | 6 | 5 | 1 |
| [CEACAM16](dossiers/CEACAM16/sources.tsv) | 6 | 5 | 1 |
| [LIM2](dossiers/LIM2/sources.tsv) | 10 | 8 | 2 |
| [BFSP1](dossiers/BFSP1/sources.tsv) | 7 | 6 | 1 |
| [CFAP418](dossiers/CFAP418/sources.tsv) | 7 | 6 | 1 |
| [TMEM114](dossiers/TMEM114/sources.tsv) | 7 | 6 | 1 |
| [CLRN2](dossiers/CLRN2/sources.tsv) | 7 | 6 | 1 |
| [OTOG](dossiers/OTOG/sources.tsv) | 8 | 7 | 1 |

The [per-file transcript](THIRD-TEN-LIVE-RESULTS.tsv) records each comparison and verifier outcome. Whitespace differences occurred in FASTA responses. This is an author-run source check. Record independent scientific review in the dossier review log.

Repeat the third batch from this checkout with the command below.

```sh
python3 scripts/refresh_first_ten.py --index THIRD-TEN-REVIEW.md
```

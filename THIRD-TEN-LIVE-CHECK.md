# Live source check for dossiers 21–30

Between 18:07:41 and 18:08:10 UTC on 2026-12-06, all ten verifiers passed on freshly retrieved records for the [thirty-dossier checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/46aad3902727b41ce9ecb3470d3abe9ab1d955b3). The [per-file transcript](THIRD-TEN-LIVE-RESULTS.tsv) records all 70 comparisons and ten verifier outcomes.

| Dossier | Fresh records | Comparison to saved evidence |
| --- | ---: | --- |
| [OTOA](dossiers/OTOA/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [AMTN](dossiers/AMTN/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [KERA](dossiers/KERA/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [CEACAM16](dossiers/CEACAM16/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [LIM2](dossiers/LIM2/sources.tsv) | 10 | 8 identical, 2 outer whitespace only |
| [BFSP1](dossiers/BFSP1/sources.tsv) | 7 | 6 identical, 1 outer whitespace only |
| [CFAP418](dossiers/CFAP418/sources.tsv) | 7 | 6 identical, 1 outer whitespace only |
| [TMEM114](dossiers/TMEM114/sources.tsv) | 7 | 6 identical, 1 outer whitespace only |
| [CLRN2](dossiers/CLRN2/sources.tsv) | 7 | 6 identical, 1 outer whitespace only |
| [OTOG](dossiers/OTOG/sources.tsv) | 8 | 7 identical, 1 outer whitespace only |

From this branch, run the following command to verify the indexed Git trees and repeat the ten dossiers’ live queries.

```sh
python3 scripts/refresh_first_ten.py --index THIRD-TEN-REVIEW.md
```

The [first-ten](FIRST-TEN-LIVE-CHECK.md) and [second-ten](SECOND-TEN-LIVE-CHECK.md) reports give the earlier observation windows and input revisions. These are author-run reproducibility checks.

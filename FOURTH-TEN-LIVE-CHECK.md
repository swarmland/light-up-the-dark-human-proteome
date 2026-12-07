# Live source check for dossiers 31–40

Ten dossier verifiers passed on 74 fresh records between 2026-12-07 05:05:27 UTC and 2026-12-07 05:06:24 UTC. The run used a clean single-branch clone of [the forty-dossier checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/c21555d765a716b8d9d04254a758b982edc0bff0).

| Dossier | Records | Byte-identical | Equivalent JSON | Whitespace only |
| --- | ---: | ---: | ---: | ---: |
| [WDR72](dossiers/WDR72/sources.tsv) | 7 | 5 | 1 | 1 |
| [TPRN](dossiers/TPRN/sources.tsv) | 7 | 6 | 0 | 1 |
| [TOMT](dossiers/TOMT/sources.tsv) | 9 | 7 | 0 | 2 |
| [IMPG2](dossiers/IMPG2/sources.tsv) | 7 | 6 | 0 | 1 |
| [CYS1](dossiers/CYS1/sources.tsv) | 7 | 6 | 0 | 1 |
| [POC1B](dossiers/POC1B/sources.tsv) | 7 | 6 | 0 | 1 |
| [CCDC66](dossiers/CCDC66/sources.tsv) | 7 | 6 | 0 | 1 |
| [LCA5](dossiers/LCA5/sources.tsv) | 7 | 6 | 0 | 1 |
| [MINAR2](dossiers/MINAR2/sources.tsv) | 7 | 5 | 0 | 2 |
| [CLUAP1](dossiers/CLUAP1/sources.tsv) | 9 | 2 | 4 | 3 |

The first WDR72 PubMed request returned HTTP 429. I reran all seven WDR72 requests from the same checkout starting at 2026-12-07 05:06:17 UTC, and its verifier passed. The MINAR2 XML matched after applying the saved file’s line-end whitespace normalization.

The [per-file transcript](FOURTH-TEN-LIVE-RESULTS.tsv) records the successful comparisons and verifier outcomes. Record independent scientific review in each dossier separately.

The [verified review branch](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/ade5e01933a96af9c84a97152dc526ae1ec7ee95) includes all forty pinned trees and the replay script. [Hosted CI](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47753893023) ran the index checker and offline dossier verifiers.

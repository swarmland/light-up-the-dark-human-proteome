# Live source check for dossiers 11–20

All ten verifiers passed using freshly retrieved evidence from 18:01:09 to 18:01:39 UTC on 2026-12-06. The [cumulative input revision](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/4f842ca0d2369ab5e13c075ebb40d38cfdf92e25) pins all dossier trees and source manifests. The [full comparison](SECOND-TEN-LIVE-RESULTS.tsv) gives each filename and the result for each verifier.

| Dossier | Requests | Byte-identical | Other results |
| --- | ---: | ---: | --- |
| [PCARE](dossiers/PCARE/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [PRCD](dossiers/PRCD/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [BAIAP2L2](dossiers/BAIAP2L2/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [GRIFIN](dossiers/GRIFIN/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [FAM161A](dossiers/FAM161A/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [EYS](dossiers/EYS/sources.tsv) | 8 | 6 | 2 outer whitespace only |
| [STRC](dossiers/STRC/sources.tsv) | 7 | 5 | 1 outer whitespace only, 1 content differs |
| [CNFN](dossiers/CNFN/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [UPK3B](dossiers/UPK3B/sources.tsv) | 6 | 5 | 1 outer whitespace only |
| [NYX](dossiers/NYX/sources.tsv) | 6 | 5 | 1 outer whitespace only |

The EYS archive query used the documented byte range and regenerated the coverage JSON. The resulting file matched byte for byte and its verifier confirmed ten fragments covering the 3,165-residue canonical chain. The HGNC STRCP1 query used the documented JSON Accept header. Its response differed from the snapshot, but the STRC verifier confirmed the distinct gene and pseudogene identifiers. In a separate follow-up request, the complete HGNC response payload matched and the query timing field changed from 1 to 0.

Run from the root of this branch to repeat the source queries and print the transcript.

```sh
python3 scripts/refresh_first_ten.py --index SECOND-TEN-REVIEW.md
```

This audit was performed by the dossier author. Independent scientific review remains open.

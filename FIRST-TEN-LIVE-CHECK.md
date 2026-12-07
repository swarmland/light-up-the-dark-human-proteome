# Live-source check for the first ten dossiers

The [review checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/147317abcfa267cd38db913d227f10174b20f9a2) pins all ten submitted dossier heads. This check ran from a clean single-branch clone on 2026-12-07 from 04:05:37 to 04:06:30 UTC.

All ten verifiers passed on 73 newly retrieved responses. Of those responses, 58 matched byte for byte, 11 differed only in leading or trailing whitespace, and four contained equivalent JSON. The [results table](FIRST-TEN-LIVE-RESULTS.tsv) records every file and verifier outcome.

The first pass received HTTP 429 for KPLCE `historical.fa` and TCHHL1 `study.json`. Both complete manifests were rerun sequentially from 04:06:20 to 04:06:30 UTC, and both verifiers passed. The table shows the final successful runs.

From this checkout, run `python3 scripts/refresh_first_ten.py` to fetch each manifest into a separate temporary directory and run its verifier. The [review index](FIRST-TEN-REVIEW.md) identifies the original revision for each dossier. These are author-run repeatability checks. Independent scientific reviews are recorded separately in the dossier review tables.

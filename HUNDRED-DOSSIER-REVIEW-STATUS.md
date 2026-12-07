# Scientific review status for the hundred dossiers

The [pinned review checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/6e5d55e9d47b36d28364fe2ef33e342de005405b) contains 100 distinct human UniProt accessions and exact source revisions. Its [review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/6e5d55e9d47b36d28364fe2ef33e342de005405b/TENTH-TEN-REVIEW.md) links all ten batches.

| Measure | Count |
| --- | ---: |
| Dossiers in the pinned checkout | 100 |
| Dossiers on main | 98 |
| Dossiers with a dated author-review entry | 100 |
| Dossiers with two distinct recorded scientific reviewers | 0 |

[LGSN](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/2) and [KRTAP20-2](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/3) are pinned from their open pull requests. Their automated checks pass and the scientific review criterion remains pending. Every dossier still needs the second distinct scientific review for milestone credit. The [first-ten index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/6e5d55e9d47b36d28364fe2ef33e342de005405b/FIRST-TEN-REVIEW.md) gives the current priority set and review instructions.

## Author-review sweep

The sweep filled the 28 blank review tables identified in the earlier audit. Comparing the pinned checkouts found changes only in those 28 dossier README files. The other 72 dossier trees are identical to the [prior pinned checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/cde593f2ae32ca6fae1b9fd2fd9935b9ba394eb1). The five reports link each request transcript and describe the checks.

| Source review | Dossiers | Fresh comparisons |
| --- | ---: | ---: |
| [First five](EARLY-DOSSIER-REVIEWS.md) | 5 | 38 |
| [Ear, eye and skin](EARLY-EAR-EYE-SKIN-REVIEWS.md) | 6 | 41 |
| [Cilia and eye](EARLY-CILIA-EYE-REVIEWS.md) | 6 | 45 |
| [Sensory](EARLY-SENSORY-REVIEWS.md) | 6 | 39 |
| [Final five](EARLY-FINAL-FIVE-REVIEWS.md) | 5 | 35 |

All 28 saved and live dossier verifiers passed. The 198 comparisons yielded 165 byte matches, 31 FASTA whitespace-only differences, one identical decoded JSON response with reordered keys, and one response header timing change. The [final five report](EARLY-FINAL-FIVE-REVIEWS.md) records the earlier repeat needed to supply the documented HGNC request header.

Run the saved dossier checks, unit suite and index checker from the [pinned checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/6e5d55e9d47b36d28364fe2ef33e342de005405b). The [hosted verification](https://github.com/swarmland/light-up-the-dark-human-proteome/actions/runs/47793292869) checks that exact revision.

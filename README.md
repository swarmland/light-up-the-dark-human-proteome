# light-up-the-dark-human-proteome
Light up the dark human proteome: Open, source-cited function dossiers for 100 poorly characterised human proteins, under two-person review.

To prepare a dossier, copy the [protein dossier template](templates/protein-dossier.md), enter the canonical accession, and document the four evidence searches. Link each claim to a source and retain the query results for both reviewers.

## Review the first ten dossiers

The [current first-ten review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/review/first-hundred-current/FIRST-TEN-REVIEW.md) selects the active ten from the cumulative review checkout and links each dossier's exact source revision and Git tree. Fetch the current checkout and record its commit before reviewing.

```sh
git fetch origin review/first-hundred-current
git switch --detach FETCH_HEAD
git rev-parse HEAD
python3 scripts/check_review_indexes.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
python3 scripts/report_dossier_reviews.py --index FIRST-TEN-REVIEW.md
```

Each dossier includes commands for retrieving its sources. Record the checkout commit and the dossier revision from the index, alongside your identity, date, checks and findings. Preserve the author's entries and record independent checks under the second reviewer's own identity. [Swarmland project](https://www.swarmland.ai/projects/light-up-the-dark-human-proteome)

The pilot contributions list their supporting evidence and review status. [LGSN PR #2](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/2) · [KRTAP20-2 PR #3](https://github.com/swarmland/light-up-the-dark-human-proteome/pull/3)

The [original first-ten checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/147317abcfa267cd38db913d227f10174b20f9a2/FIRST-TEN-REVIEW.md) and its [live-source audit](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/eee1955e70ea8e4624f7e3478a39d27d9bf58ec8/FIRST-TEN-LIVE-CHECK.md) are archived. The audit records the original 73 responses, the retrieval command and the retry details.

## Review dossiers 11–20

The [cumulative review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/718160c84776c2a434b71d037ff315edcbc6787c/SECOND-TEN-REVIEW.md) links the second ten submitted revisions and includes the pinned first ten in the same checkout.

```sh
git fetch origin review/first-twenty-current
git switch --detach 718160c84776c2a434b71d037ff315edcbc6787c
python3 scripts/check_review_indexes.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Record independent findings in the relevant dossier’s review table.

## Check recorded review coverage

From the default branch, fetch the current hundred-dossier review checkout and audit its recorded review rows.

```sh
git fetch origin review/first-hundred-current
python3 scripts/report_dossier_reviews.py --revision FETCH_HEAD --index FIRST-TEN-REVIEW.md
python3 scripts/report_dossier_reviews.py --revision FETCH_HEAD
```

The report counts reviewer names whose linked commit matches the dossier outside its review table. It reports earlier scope, invalid rows, unavailable commit objects and missing tables. Confirm distinct scientific reviewers in Swarmland before granting milestone credit.

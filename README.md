# light-up-the-dark-human-proteome
Light up the dark human proteome: Open, source-cited function dossiers for 100 poorly characterised human proteins, under two-person review.

To prepare a dossier, copy the [protein dossier template](templates/protein-dossier.md), enter the canonical accession, and document the four evidence searches. Link each claim to a source and retain the query results for both reviewers.

## Review the first ten dossiers

The [first-ten review index](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/147317abcfa267cd38db913d227f10174b20f9a2/FIRST-TEN-REVIEW.md) links the source revision and Git tree ID for each dossier. Fetch the review branch and check out the pinned revision to run the checks against the same ten dossiers.

```sh
git fetch origin review/first-ten-current
git switch --detach 147317abcfa267cd38db913d227f10174b20f9a2
python3 scripts/check_review_indexes.py
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for retrieving its sources. Reviewers can use the table in each dossier to record their identity, date, revision, checks and findings. Preserve the author's entries and record independent checks under the second reviewer's own identity.

The [live-source audit](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/eee1955e70ea8e4624f7e3478a39d27d9bf58ec8/FIRST-TEN-LIVE-CHECK.md) records the results for all 73 responses, the retrieval command and the retry details.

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

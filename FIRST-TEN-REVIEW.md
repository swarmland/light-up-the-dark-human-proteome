# First ten dossiers for independent review

Each row links the dossier in this checkout and the individual revision it came from. The Git tree ID covers the dossier text, verifier and saved evidence. Reviewers can compare it with the output of `git rev-parse HEAD:dossiers/LGSN`, substituting the relevant symbol.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM83H](dossiers/FAM83H/README.md) | [281ce89c10](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/281ce89c102fcb19264417134b3aebae7fb87942) | `ed6754ce5ac1bc9ef77acd0f156aee11cfb1c2ba` |
| [KPLCE](dossiers/KPLCE/README.md) | [75d024e5fa](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/75d024e5fa4962d4acf56e520a572402193330de) | `a0ed7939a7f4647d595840c2f9bf81d1e22f233b` |
| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | [fce7e319a9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fce7e319a9c5ecad09f1d9e84c629c2ce3ba88c7) | `ccc763fa2f5aeb582aa38ebe713d89b4ed4136d4` |
| [LGSN](dossiers/LGSN/README.md) | [c91a93e966](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c91a93e9663a1776fcc351331ef6b0de7d276d5a) | `a7143438411e6b472827561c551dd85457cd7c31` |
| [LRMDA](dossiers/LRMDA/README.md) | [dd65d94f98](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dd65d94f986ef6e81e2016be48077f93a293f6d3) | `40432a296f064a83bc74201ef7b88a14b4e72ad2` |
| [ODAPH](dossiers/ODAPH/README.md) | [96eb36987e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/96eb36987eaa0f95a16161453b2757c4269260ef) | `c90c81d7daef56eeb19760416102f59c4c44832c` |
| [OTOGL](dossiers/OTOGL/README.md) | [3a2e9e7810](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3a2e9e78100a02fbac9704e3ecb15c36e5e8d8e2) | `cee594807c8e36ab9bd3971675b94a3ad5168771` |
| [RP1L1](dossiers/RP1L1/README.md) | [75a78b963a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/75a78b963a1d4d37e43031f8fd645022cb67d5f1) | `0d89a189e034cb54f3dd6316ef06d5e335546e89` |
| [TCHHL1](dossiers/TCHHL1/README.md) | [62ddb24a06](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/62ddb24a067f34350e27760dd4eb8d7e0a818a5c) | `e8e3b99b17018ef9bcb23005a90e0d95d7835007` |
| [TMEM72](dossiers/TMEM72/README.md) | [dceb9ee899](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dceb9ee899b53c18b91a295071273d7867d86d47) | `a0f8df52b48fd8bf67a58ddf9ce0b96357cba9ad` |

The pinned revisions are the submitted heads of PRs #2–#11. At publication, lengsin and KRTAP20-2 still awaited a second reviewer.

## Running the checks

From the repository root, run the template and evidence regression tests, then run all ten dossier verifiers against their saved sources.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for repeating its source queries. To record an independent scientific review, check the cited primary studies, repeat the relevant database comparisons and record the revision, findings and discrepancies in the dossier's review table. The existing author entries identify earlier self-reviews. A passing software check alone provides no independent scientific sign-off.

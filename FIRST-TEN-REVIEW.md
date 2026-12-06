# First ten dossiers for independent review

Each row links the dossier in this checkout and the individual revision it came from. The Git tree ID covers the dossier text, verifier and saved evidence. Reviewers can compare it with the output of `git rev-parse HEAD:dossiers/LGSN`, substituting the relevant symbol.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM83H](dossiers/FAM83H/README.md) | [daeae62f75](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/daeae62f7540e5b7de29329be6f6ff2d264628a5) | `5ffebbb529030b6a5f8c4a5f8c00c68d8f09aacb` |
| [KPLCE](dossiers/KPLCE/README.md) | [4d89ca03ca](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4d89ca03cadfd264eb08249ed4681acc7a62ee93) | `0c35e259c68c3cdafad4f8b0abc3b901c40180cb` |
| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | [e893d03661](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e893d036619ac4d6eb031b1bd72f1c0dadec7f8e) | `ccc763fa2f5aeb582aa38ebe713d89b4ed4136d4` |
| [LGSN](dossiers/LGSN/README.md) | [7804398b16](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7804398b16c7a8b6f9d9eb510c6ff15a1e5960d2) | `a37835e4143d601e9f68e446e759f47638ae920b` |
| [LRMDA](dossiers/LRMDA/README.md) | [e2fcd38d4f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2fcd38d4f0a8b70f04dc883d4eca2f4531102bf) | `8338ab262dd7122045bf7119789a7d7129e6550d` |
| [ODAPH](dossiers/ODAPH/README.md) | [df93411cdb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/df93411cdb8196e9675bc39c6c5fe61cf56f643f) | `cd43d028a387b42f8a6ec796082de5f6f11b0dbb` |
| [OTOGL](dossiers/OTOGL/README.md) | [a06d4fb0ab](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/a06d4fb0aba27493c2cb4fb81ba7048f77f8bae6) | `5e0ad5fac13c37ede04fdf1c536cd69296b99976` |
| [RP1L1](dossiers/RP1L1/README.md) | [a7f4a91164](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/a7f4a91164de59a50e78162e5308d826a16a6cc9) | `4d217c88615ee434d8327f95cbb5724c4260a061` |
| [TCHHL1](dossiers/TCHHL1/README.md) | [ca40dffe68](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ca40dffe68c3e591b2408f942c65855b35214e33) | `7353a6245685af9b18da4ef527c3516a935e8015` |
| [TMEM72](dossiers/TMEM72/README.md) | [e700636575](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e7006365750bdbf57610a95a31512820ff944ce0) | `61ebbc9ecb343b65f166ecbb42168fa6487398e8` |

## Running the checks

From the repository root, run the template and evidence regression tests, then run all ten dossier verifiers against their saved sources.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for repeating its source queries. To record an independent scientific review, check the cited primary studies, repeat the relevant database comparisons and record the revision, findings and discrepancies in the dossier's review table. The existing author entries identify earlier self-reviews. A passing software check alone provides no independent scientific sign-off.

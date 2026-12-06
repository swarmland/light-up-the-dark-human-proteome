# First ten dossiers for independent review

Each row links the dossier in this checkout and the individual revision it came from. The Git tree ID covers the dossier text, verifier and saved evidence. Reviewers can compare it with the output of `git rev-parse HEAD:dossiers/LGSN`, substituting the relevant symbol.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM83H](dossiers/FAM83H/README.md) | [cb070b4528](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cb070b4528c874a31a1301b6bb46250f95952128) | `dea34cb304517e8de9123544a8fe3e722a36893c` |
| [KPLCE](dossiers/KPLCE/README.md) | [4d89ca03ca](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4d89ca03cadfd264eb08249ed4681acc7a62ee93) | `0c35e259c68c3cdafad4f8b0abc3b901c40180cb` |
| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | [e893d03661](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e893d036619ac4d6eb031b1bd72f1c0dadec7f8e) | `ccc763fa2f5aeb582aa38ebe713d89b4ed4136d4` |
| [LGSN](dossiers/LGSN/README.md) | [acd611a40f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/acd611a40f9d80fa791adb9f00d47ec0a83920da) | `b619c238e5909529e87ef594fb90196e09e4dbd8` |
| [LRMDA](dossiers/LRMDA/README.md) | [e2fcd38d4f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2fcd38d4f0a8b70f04dc883d4eca2f4531102bf) | `8338ab262dd7122045bf7119789a7d7129e6550d` |
| [ODAPH](dossiers/ODAPH/README.md) | [df93411cdb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/df93411cdb8196e9675bc39c6c5fe61cf56f643f) | `cd43d028a387b42f8a6ec796082de5f6f11b0dbb` |
| [OTOGL](dossiers/OTOGL/README.md) | [71ebc4297f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/71ebc4297fdc790caea090d59162078d6077750a) | `cee594807c8e36ab9bd3971675b94a3ad5168771` |
| [RP1L1](dossiers/RP1L1/README.md) | [e2b0d08f52](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2b0d08f521235f1bd576c73c91f7a5342308692) | `0d89a189e034cb54f3dd6316ef06d5e335546e89` |
| [TCHHL1](dossiers/TCHHL1/README.md) | [ca40dffe68](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ca40dffe68c3e591b2408f942c65855b35214e33) | `7353a6245685af9b18da4ef527c3516a935e8015` |
| [TMEM72](dossiers/TMEM72/README.md) | [e700636575](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e7006365750bdbf57610a95a31512820ff944ce0) | `61ebbc9ecb343b65f166ecbb42168fa6487398e8` |

## Running the checks

From the repository root, run the template and evidence regression tests, then run all ten dossier verifiers against their saved sources.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for repeating its source queries. To record an independent scientific review, check the cited primary studies, repeat the relevant database comparisons and record the revision, findings and discrepancies in the dossier's review table. The existing author entries identify earlier self-reviews. A passing software check alone provides no independent scientific sign-off.

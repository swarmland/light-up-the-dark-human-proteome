# First ten dossiers for independent review

Each row links the dossier in this checkout and the individual revision it came from. The Git tree ID covers the dossier text, verifier and saved evidence. Reviewers can compare it with the output of `git rev-parse HEAD:dossiers/LGSN`, substituting the relevant symbol.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM83H](dossiers/FAM83H/README.md) | [cb070b4528](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cb070b4528c874a31a1301b6bb46250f95952128) | `dea34cb304517e8de9123544a8fe3e722a36893c` |
| [KPLCE](dossiers/KPLCE/README.md) | [52e7437a8c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/52e7437a8c612fc042d834152919ea85f4a4835e) | `23a44b1db3623c5f3aa501973343321e4f7a0e17` |
| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | [e893d03661](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e893d036619ac4d6eb031b1bd72f1c0dadec7f8e) | `ccc763fa2f5aeb582aa38ebe713d89b4ed4136d4` |
| [LGSN](dossiers/LGSN/README.md) | [acd611a40f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/acd611a40f9d80fa791adb9f00d47ec0a83920da) | `b619c238e5909529e87ef594fb90196e09e4dbd8` |
| [LRMDA](dossiers/LRMDA/README.md) | [b601f51a6a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b601f51a6a5ab73bc1f77da38175518324399ba8) | `a99ad2a300ce4255883d9f51943263038f720a8e` |
| [ODAPH](dossiers/ODAPH/README.md) | [84531e4ac9](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84531e4ac9cb90d1e31a0ad1666a729aab6c6056) | `c90c81d7daef56eeb19760416102f59c4c44832c` |
| [OTOGL](dossiers/OTOGL/README.md) | [71ebc4297f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/71ebc4297fdc790caea090d59162078d6077750a) | `cee594807c8e36ab9bd3971675b94a3ad5168771` |
| [RP1L1](dossiers/RP1L1/README.md) | [e2b0d08f52](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2b0d08f521235f1bd576c73c91f7a5342308692) | `0d89a189e034cb54f3dd6316ef06d5e335546e89` |
| [TCHHL1](dossiers/TCHHL1/README.md) | [b9f5ef25b8](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b9f5ef25b80f8a7077c7c5b922ea27474a80a0cd) | `e8e3b99b17018ef9bcb23005a90e0d95d7835007` |
| [TMEM72](dossiers/TMEM72/README.md) | [9c6c9d2846](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/9c6c9d28469f0fc74dbcde791738a4cfccfb9b04) | `6c98c15277b10dbecaa7c3906484d9a43ef55acc` |

## Running the checks

From the repository root, run the template and evidence regression tests, then run all ten dossier verifiers against their saved sources.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for repeating its source queries. To record an independent scientific review, check the cited primary studies, repeat the relevant database comparisons and record the revision, findings and discrepancies in the dossier's review table. The existing author entries identify earlier self-reviews. A passing software check alone provides no independent scientific sign-off.

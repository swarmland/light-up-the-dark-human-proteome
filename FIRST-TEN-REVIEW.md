# First ten dossiers for independent review

Each row links the dossier in this checkout and the individual revision it came from. The Git tree ID covers the dossier text, verifier and saved evidence. Reviewers can compare it with the output of `git rev-parse HEAD:dossiers/LGSN`, substituting the relevant symbol.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [FAM83H](dossiers/FAM83H/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `e9b5771cee466d9499ebd695cb3f25be46dae542` |
| [KPLCE](dossiers/KPLCE/README.md) | [ca5f7f628d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ca5f7f628de579793a025b07fe1997f2c63d607e) | `04defb8ef95b41f2f215d716ed19aaee6f97b46f` |
| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | [41f126d64f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/41f126d64f569c7e5e546395cf5e9a4825ebd80a) | `31ba5cda658d13d832f186ba0e1495dda88c4eb6` |
| [LGSN](dossiers/LGSN/README.md) | [e2bea3dddb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/e2bea3dddb4fe947cffa08c36df1606163f4aed4) | `88e68be013bf09932e8a99dec9ca1f3ad3a0f261` |
| [LRMDA](dossiers/LRMDA/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `b3c74f9a6071f46410e9a2da998d190d45919744` |
| [ODAPH](dossiers/ODAPH/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `38f3fff76d2194b734f1ec5feecaa3e2ec06bfeb` |
| [OTOGL](dossiers/OTOGL/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `d8ffe1d01bd4c9babef7c544bdc826355c2fb192` |
| [RP1L1](dossiers/RP1L1/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `202fc4955a1221ab9e73fca5ba7d51618bc67528` |
| [TCHHL1](dossiers/TCHHL1/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `bdf13c20b0cd080fbc9f2ec5d6ebb1d12ceeb740` |
| [TMEM72](dossiers/TMEM72/README.md) | [af2c7becc6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/af2c7becc64b59cbe5a1bd5294dc2548d83a0492) | `8160f5c5429742db4bdfeaa736733e304af109d1` |

The pinned revisions are the submitted heads of PRs #2–#11. At publication, lengsin and KRTAP20-2 still awaited a second reviewer.

## Running the checks

From the repository root, run the template and evidence regression tests, then run all ten dossier verifiers against their saved sources.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```

Each dossier includes commands for repeating its source queries. To record an independent scientific review, check the cited primary studies, repeat the relevant database comparisons and record the revision, findings and discrepancies in the dossier's review table. The existing author entries identify earlier self-reviews. A passing software check alone provides no independent scientific sign-off.

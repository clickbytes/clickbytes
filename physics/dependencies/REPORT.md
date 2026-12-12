# Audyt submodułów z przypiętych wersji

Sprawdzono 46 projektów i 63 ścieżek. Według wersji rodzica: {'same': 35, 'different': 27, 'external': 1}. Według fal: {'B': 28, 'D': 5, 'E': 5, 'A': 14, 'C': 11}.

Cykliczne odwołania między nazwami projektów: SPECIAL-THEORY-OF-OBJECTIVITY → time-matters, time-matters → SPECIAL-THEORY-OF-OBJECTIVITY

To graf nazw. Nie dowodzi cyklu wykonawczego ani pętli na konkretnych commitach. Klasyfikacja pochodzi z kodu i dokumentacji na przypiętych wersjach. Zakres prób wykonawczych oraz decyzje opisuje [README](README.md).

| Fala | Konsument | Ścieżka | Dostawca | Gitlink | Wersja rodzica | Stan | Rola i źródło |
|---|---|---|---|---|---|---|---|
| A | PRISM | `submodules/ASAP` | ASAP | `6d6c13436f` | `6d6c13436f` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/AVED` | AVED | `d17643a495` | `d17643a495` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/BABE` | BABE | `c7fbd185ea` | `c7fbd185ea` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/DESSERT` | dessert | `531ad8e064` | `531ad8e064` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/FRACTALS` | FRACTALS | `609adf5b28` | `f59bb59a7b` | different | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/MATTER` | MATTER | `4c7fbd0b5d` | `4c7fbd0b5d` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/NICEIL` | NICEIL | `9c36a171e9` | `9c36a171e9` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/Objectivity` | SPECIAL-THEORY-OF-OBJECTIVITY | `c9946cb371` | `c9946cb371` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/SEED` | SEED | `69425004d1` | `d52415943c` | different | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/SEED-G` | SEED-G | `c0584e7f0e` | `9abe0a0407` | different | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/TRUTH` | TRUTH | `fd136de73c` | `50643db7d8` | different | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/mass-confusion` | mass-confusion | `02534cb51f` | `02534cb51f` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| A | PRISM | `submodules/research-boilerplate` | research-boilerplate | `6a4b5c4781` | `6a4b5c4781` | same | [report](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/workflow/run.py#L19) |
| A | PRISM | `submodules/time-matters` | time-matters | `d5a13735bb` | `d5a13735bb` | same | [context](https://github.com/clickbytes/PRISM/blob/0e1f9429df6359a77e59238c7598cd3512f067af/docs/SUBMODULES.md#L3) |
| B | ASAP | `related/BABE` | BABE | `c7fbd185ea` | `c7fbd185ea` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/FORMULA-OF-LIFE` | FORMULA-OF-LIFE | `64dd4c2d00` | `64dd4c2d00` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/GERG` | GERG | `fb958865da` | `fb958865da` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/MATTER` | MATTER | `4c7fbd0b5d` | `4c7fbd0b5d` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/NICEIL` | NICEIL | `9c36a171e9` | `9c36a171e9` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/NOVA` | NOVA | `bbbd836535` | `bbbd836535` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/SEED` | SEED | `69425004d1` | `d52415943c` | different | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/SPECIAL-THEORY-OF-OBJECTIVITY` | SPECIAL-THEORY-OF-OBJECTIVITY | `c9946cb371` | `c9946cb371` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/dessert` | dessert | `531ad8e064` | `531ad8e064` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/fate-of-carbon` | fate-of-carbon | `112cec555a` | `112cec555a` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/half-life-3` | half-life-3 | `dfb5cec41d` | `dfb5cec41d` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/mass-confusion` | mass-confusion | `02534cb51f` | `02534cb51f` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/quasars` | quasars | `85e8605fa8` | `85e8605fa8` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/time-matters` | time-matters | `d5a13735bb` | `d5a13735bb` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/time-matters-paradox-studies` | time-matters-paradox-studies | `4fc33a7f43` | `4fc33a7f43` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | ASAP | `related/time-will-tell` | time-will-tell | `20898983de` | `20898983de` | same | [reference](https://github.com/clickbytes/ASAP/blob/6d6c13436f10b9c886d2e9b2012d045adb5c9be1/tools/check-submodules.mjs#L8) |
| B | FRACTALS | `related/ASAP` | ASAP | `6d6c13436f` | `6d6c13436f` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/AVED` | AVED | `d17643a495` | `d17643a495` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/BABE` | BABE | `c7fbd185ea` | `c7fbd185ea` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/MATTER` | MATTER | `4c7fbd0b5d` | `4c7fbd0b5d` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/NICEIL` | NICEIL | `9c36a171e9` | `9c36a171e9` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/SEED` | SEED | `69425004d1` | `d52415943c` | different | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/SEED-G` | SEED-G | `c0584e7f0e` | `9abe0a0407` | different | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/SPECIAL-THEORY-OF-OBJECTIVITY` | SPECIAL-THEORY-OF-OBJECTIVITY | `c9946cb371` | `c9946cb371` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/TRUTH` | TRUTH | `fd136de73c` | `50643db7d8` | different | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/dessert` | dessert | `531ad8e064` | `531ad8e064` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/mass-confusion` | mass-confusion | `02534cb51f` | `02534cb51f` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| B | FRACTALS | `related/time-matters` | time-matters | `d5a13735bb` | `d5a13735bb` | same | [reference](https://github.com/clickbytes/FRACTALS/blob/f59bb59a7b71c535f92929d85f6b4ef9fb8d7293/docs/SUBMODULES.md#L3) |
| C | SPECIAL-THEORY-OF-OBJECTIVITY | `related/dessert` | dessert | `bb764656af` | `531ad8e064` | different | [reference](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/c9946cb371c8ea8a7d79e251bcbbe72737149b00/README.md#L212) |
| C | SPECIAL-THEORY-OF-OBJECTIVITY | `related/mass-confusion` | mass-confusion | `9cdc54145b` | `02534cb51f` | different | [reference](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/c9946cb371c8ea8a7d79e251bcbbe72737149b00/README.md#L212) |
| C | SPECIAL-THEORY-OF-OBJECTIVITY | `related/quasars` | quasars | `06d2f9545c` | `85e8605fa8` | different | [reference](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/c9946cb371c8ea8a7d79e251bcbbe72737149b00/README.md#L212) |
| C | SPECIAL-THEORY-OF-OBJECTIVITY | `related/seed` | SEED | `95e242640f` | `d52415943c` | different | [reference](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/c9946cb371c8ea8a7d79e251bcbbe72737149b00/README.md#L212) |
| C | SPECIAL-THEORY-OF-OBJECTIVITY | `related/time-matters` | time-matters | `7dbacb507d` | `d5a13735bb` | different | [reference](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/c9946cb371c8ea8a7d79e251bcbbe72737149b00/README.md#L212) |
| C | time-matters | `related/dessert` | dessert | `4f1c691514` | `531ad8e064` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| C | time-matters | `related/mass-confusion` | mass-confusion | `dc29c881cd` | `02534cb51f` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| C | time-matters | `related/quasars` | quasars | `06d2f9545c` | `85e8605fa8` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| C | time-matters | `related/seed` | SEED | `95e242640f` | `d52415943c` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| C | time-matters | `related/theory-of-objectivity` | SPECIAL-THEORY-OF-OBJECTIVITY | `4c276f5e0f` | `c9946cb371` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| C | time-matters | `related/time-matters-paradox-studies` | time-matters-paradox-studies | `ee38a76fd5` | `4fc33a7f43` | different | [reference](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/WORKFLOW.md#L309) |
| D | AVED | `related/dessert` | dessert | `4e3de7d7e1` | `531ad8e064` | different | [compute](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/.github/workflows/ci.yml#L39) |
| D | AVED | `related/theory-of-objectivity` | SPECIAL-THEORY-OF-OBJECTIVITY | `b2732e809d` | `c9946cb371` | different | [reference](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/AGENTS.md#L141) |
| D | SEED-G | `related/AVED` | AVED | `d17643a495` | `d17643a495` | same | [reference](https://github.com/clickbytes/SEED-G/blob/9abe0a040759998020603ea1e21ef4f871fb4132/docs/SUBMODULES.md#L5) |
| D | SEED-G | `related/SEED` | SEED | `69425004d1` | `d52415943c` | different | [reference](https://github.com/clickbytes/SEED-G/blob/9abe0a040759998020603ea1e21ef4f871fb4132/docs/SUBMODULES.md#L5) |
| D | dessert | `upstream/seed` | SEED | `b99c7def53` | `d52415943c` | different | [validation](https://github.com/clickbytes/dessert/blob/531ad8e064572b3763bff2b9efa262b9f31e762a/tools/dessert.py#L234) |
| E | LINKZ | `vendor/LAMB` | LAMB | `6e4ad6d065` | `a7215a81d4` | different | [proposed](https://github.com/clickbytes/LINKZ/blob/6bb4ebf0248f96c51084122420a3de337b0a9f01/docs/DEPENDENCIES.md#L7) |
| E | LINKZ | `vendor/MATTER` | MATTER | `085534e86d` | `4c7fbd0b5d` | different | [proposed](https://github.com/clickbytes/LINKZ/blob/6bb4ebf0248f96c51084122420a3de337b0a9f01/docs/DEPENDENCIES.md#L7) |
| E | LINKZ | `vendor/omnithreads` | omnithreads | `0b27c0c0ab` | `—` | external | [proposed](https://github.com/clickbytes/LINKZ/blob/6bb4ebf0248f96c51084122420a3de337b0a9f01/docs/DEPENDENCIES.md#L7) |
| E | MATTER | `vendor/NOVA` | NOVA | `5e6eeb9bd3` | `bbbd836535` | different | [compute](https://github.com/clickbytes/MATTER/blob/4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7/analysis/q0002/run.py#L83) |
| E | model-context-language | `vendor/prompt-syntax-operators` | prompt-syntax-operators | `5650eac9a9` | `a4f0e31954` | different | [code+data](https://github.com/clickbytes/model-context-language/blob/ae08369681fa5c73a3a38e933371fa1dd8eba28e/experiments/build_archived_examples.py#L51) |

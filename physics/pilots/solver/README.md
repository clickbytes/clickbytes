# I5 task 09 · Standard Model running

**Decision for the tested revisions** — keep dessert as the reusable implementation of the five-component running kernel and SEED as the historical source. Keep AVED's threshold logic and its own dessert gitlink. A separate SM-RGE repository would add an owner and another pin without supplying an independent algorithm or question. This is a technical recommendation. No source project, historical copy or gitlink was changed.

## Reproduce

From the physics directory, with full Git objects for the named revisions in SEED, dessert and AVED, run `python -B pilots/solver/compare.py`.

The script stages only the required tracked source files in a disposable subdirectory, using git show at fixed revisions. It reads AVED's own related/dessert gitlink before staging that dependency. It checks where modules were loaded from, disables the optional Numba path and prints JSON. Exit 0 means the engineering criteria in [PLAN.md](PLAN.md) passed. [result.json](result.json) records the inputs' SHA-256 digests, Git pins and measured errors. The test ran under CPython 3.14.7 and NumPy 2.5.4. No GPU or network is needed once the objects are present.

## Provenance and scope

| Consumer | Source inspected and run | What remains project specific |
|---|---|---|
| [SEED](https://github.com/clickbytes/SEED/blob/d52415943c928275dd2272ad2275470bfbcd32da/experiments/2026-12-07-iter134/rge134.py) | Scalar run and beta | Historical experiment and [FOUNDATION definition](https://github.com/clickbytes/SEED/blob/d52415943c928275dd2272ad2275470bfbcd32da/docs/foundation.md). |
| [dessert](https://github.com/clickbytes/dessert/blob/531ad8e064572b3763bff2b9efa262b9f31e762a/src/dessert/engine.py) | Vectorized _cpu using matching.start and [sm.beta](https://github.com/clickbytes/dessert/blob/531ad8e064572b3763bff2b9efa262b9f31e762a/src/dessert/sm.py) | Batched trajectory diagnostics, threshold studies and CUDA compiler. |
| [AVED](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/analysis/fastrun.py) | _rk4_nodes_numpy using [its pinned dessert](https://github.com/clickbytes/dessert/blob/4e3de7d7e1b0ae34121e2cc9ee18f341d4452ee8/src/dessert/sm.py) | Jump location, segmented grid, valley minimization and compiled path. |

The dessert parent and AVED's dessert pin differ, but both contain Git blob abaf677672577e395bfd372acf4e59bb530ba053 for src/dessert/sm.py. Its header attributes the kernel to SEED. The three beta functions have the same syntax tree and loop constant. Their common ancestry precludes counting this as three independent confirmations.

## Outcome

Three synthetic top masses, two endpoints and two step counts gave twelve five-component endpoint vectors per implementation. The largest absolute pairwise error was zero in this run. Matching used the parent dessert initialization for SEED and dessert and the nested dessert initialization for AVED. Their initial states agreed exactly.

| Check | Observed maximum absolute error | Criterion |
|---|---:|---:|
| Initial conditions | 0 | ≤ 1e-14 |
| Endpoint agreement | 0 | ≤ 1e-12 |
| Refinement from 128 to 256 steps at 10⁴ GeV | 1.31e-12 | < 1e-8 |
| Refinement from 128 to 256 steps at 10¹² GeV | 5.52e-10 | < 1e-8 |
| Control with half the log interval | 0.2083 | > 1e-12 |

## Limits on migration

1. The derivative convention used here is with respect to ln(μ²). The scalar corrections in [AVED beta2.py](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/analysis/v02/beta2.py) use ln(μ). Any adapter mixing them must apply and test the factor of two.
2. The no-jump test leaves the scalar threshold, nonzero portal coupling, valley minimum and the endpoint/derivative conditions untested. The endpoint and tangency questions must keep their own acceptance criteria. No physical prediction or X01 result follows.
3. Before changing the provider's source layout, exercise the [AVED source-to-Numba generator](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/analysis/fastkernel.py), which depends on the literal return expression. Also run dessert's CUDA and archived regression suites and test at least two nonzero jumps using the pinned providers.
4. Preserve SEED's iteration and the Objectivity archive. For a new consumer use a reviewed dessert revision, narrow the shared interface to state, units, normalization, loop convention and running scales, and require a separate validation against an independently derived reference before any physics claim.

# I1 · PRISM R01 dependency replay

On 2026-12-12 both disposable PRISM checkouts reproduced the four archived
output files byte for byte. **The numerical replay needs no initialized
PRISM submodules.** The separate report generator still needs the pinned
research-boilerplate checkout. See the [report pilot](../../PRISM-PILOT.md).

## Reproduce

From the physics directory, with Git, CPython 3.14.7 and NumPy 2.5.4, run

```powershell
python -B -X utf8 pilots/r01/verify.py
```

The [verification script](verify.py) needs local Git objects in `PRISM` and
`../lab/research-boilerplate` for the two-way comparison. It allows only
local Git transport. It creates and removes two temporary copies beside
the script, using one CPU thread for BLAS. The original source trees and
raw files are untouched. A previous attempt at wrapping the command in
another Python process failed at temporary folder creation on Windows.
Using a project-local temporary directory fixed the issue. Two repeated
runs passed there. The [captured result](result.json) includes the four
SHA-256 values, environment and comparison diagnostics.

| Input | Commit |
|---|---|
| PRISM checkout | `0e1f9429df6359a77e59238c7598cd3512f067af` |
| Frozen R01 prediction required by replay.py | `b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0` |
| Optional tooling in second checkout | `6a4b5c47813bae2562486289996d2f348b4a77fe` |

The first checkout has zero initialized direct dependencies. The second
has only research-boilerplate. In each, both commands below returned 0
and Git reported a clean checkout.

```powershell
python research/R01-qcd/replay.py
python research/R01-qcd/compare.py
```

The frozen commit must be reachable in the local clone. A snapshot of
current files or a shallow clone missing that history is insufficient.
The replay program itself runs the analytic and nonlinear scripts inside
a fresh checkout of the frozen prediction with no initialized submodules.
Both outer checkouts therefore test the same numerical path.

## Controls and scope

| Check | Result in both contexts |
|---|---|
| Analytic and nonlinear JSON and CSV | 4 of 4 hashes matched |
| Recomputed SVD ranks, base / kaon / duplicate | 4 / 5 / 4 |
| Planted controls, six single-parameter variations | 4 and 5, all six variations rank 5 |
| Correlated duplicate, maximum information change | 2.22045 × 10⁻¹⁶ |
| Maximum derivative difference | 1.15012 × 10⁻¹⁰ |
| Maximum constrained residual | 3.33067 × 10⁻¹⁶ |
| Native analytic and finite-difference null residuals | 5.75719 × 10⁻¹⁶ and 3.21363 × 10⁻¹⁶ |

Applying the analytic matrix to the finite-difference direction gives
1.20476 × 10⁻¹⁰. The [frozen protocol](../../PRISM/research/R01-qcd/FREEZE.md)
and [comparison code](../../PRISM/research/R01-qcd/compare.py) use each
method's own null residual for acceptance. The cross-method diagnostic
exceeds 10⁻¹⁰ and is retained explicitly.

This verifies reproducibility of the existing synthetic model on Windows.
Both runs share the inputs and upstream implementations. The external
script recomputes the rank and correlated duplicate checks. No independent
physical evidence or new stage acceptance follows. PRISM remains at
2 of 12 accepted stages. R02 still needs compatible empirical inputs
and joint covariance, as recorded in [PRISM status](../../PRISM/STATUS.md).

## Platform-specific replay

The archive was produced on Windows. The original strict replay passed on
Windows and failed on Ubuntu for analytic.json. A local Linux replay had
different bytes in all four files even after normalizing line endings. Both
Jacobians matched their respective archives exactly and the frozen comparison
passed. Run `python -B pilots/r01/portable.py` from physics to verify original
archive hashes and regenerate both implementations in a temporary directory.
The portable test uses PRISM's comparison on the fresh outputs and checks ranks
and derivative tolerances against the archives. Windows retains the additional
byte-for-byte gate. Numerical agreement does not imply identical files.

The reference Windows machine selects the Haswell OpenBLAS kernel. Running
the same strict replay with OPENBLAS_CORETYPE=Haswell reproduced the hashes,
while forcing SkylakeX did not. Hosted Windows CPUs vary. The strict step
therefore requests the reference kernel explicitly. The preceding portable
comparison still runs with the default kernel on both operating systems.

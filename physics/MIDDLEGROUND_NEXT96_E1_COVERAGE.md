# E1 final-hour read-only completion coverage

20 December 2026, approximately 23:25 CET. **832/832 E1 canonical task
states passed native COMPUTED-state validation and output-existence checks
during a read-only subset verification.** The 80 growth and 752 depth
tasks came from the existing frozen release only. Every state SHA256
was checked before and after the task validation and once again after
the full subset scan. The [receipt](MIDDLEGROUND_NEXT96_E1_COVERAGE.json)
retains the exact 832 task IDs and state hashes, release hash and code
revision. The native state function includes artifact-manifest hash
validation. Time 3.557 seconds for the subset check, excluding
one-time release validation. [Verification code](MIDDLEGROUND_NEXT96_E1_COVERAGE.py).

This is a terminal-state coverage observation, not the next formal
drained-window audit or a readout of scientific G1/H1/H2 observations.
The latest published native pilot snapshot remains 819/832 E1 at
23:11 CET until the next complete audit and evidence archive. The
production writer continues with other mixed tasks. No source or task
state was changed. The next step is to archive the drained window,
then run the registered E1 readout and full-gate power planning on the
authorized complete pilot. Confirm/validation families remain sealed.

Native earlier source [23:11 window](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc/docs/material-time/mg-rel-05/window-evidence/pilot-1797804450815119753.json).
Reproduce the read-only verification against the immutable E1 task
states in the production checkout (timings may differ):

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python MIDDLEGROUND_NEXT96_E1_COVERAGE.py --production /home/ppotepa/git/labs/physics/STO-MGREL05-worktree
sha256sum -c MIDDLEGROUND_NEXT96_E1_COVERAGE.sha256
```

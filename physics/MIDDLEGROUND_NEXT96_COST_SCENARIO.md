# Planning scenario for untouched shared-probe workload

20 December 2026. **Illustrative propagation-only workload, not a production ETA.** The immutable native ledger at 5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc contains 7,680 shared-probe IDs: exactly 1,536 per generation g3–g7, half base/10 within each generation; 3,840 TD and 3,840 B grammar IDs, with existing schedule and initial-graph variants. The benchmark medians only cover synthetic g3–g5 and eight single-history native TD g6/g7 fixtures.

The [script](MIDDLEGROUND_NEXT96_COST_SCENARIO.py) reads the exact ledger
and both timing artifacts from that Git commit, checks the task denominator
and records every input SHA256. The [JSON receipt](MIDDLEGROUND_NEXT96_COST_SCENARIO.json)
multiplies each fixture median by the corresponding number of probe IDs
as an explicit uniform-representativeness scenario. No actual task
timings, held-out rows or active state were opened.

| Generation | IDs | Legacy propagation + summaries median s | Corrected median s | Legacy scenario CPU h | Corrected scenario CPU h |
|---|---:|---:|---:|---:|---:|
| g3 | 1,536 | .05393 | .05541 | .0230 | .0236 |
| g4 | 1,536 | .19880 | .08739 | .0848 | .0373 |
| g5 | 1,536 | 1.22969 | .28512 | .5247 | .1217 |
| g6 | 1,536 | 16.60552 | 3.44126 | 7.0850 | 1.4683 |
| g7 | 1,536 | 119.18309 | 21.54903 | 50.8514 | 9.1943 |
| Total | 7,680 | — | — | 58.5690 | 10.8451 |

The hypothetical legacy g7 share is 86.8%. Timings exclude the rest of
the native task (geometric probes, return/trace calculation, snapshot
verification, spectral checks, scheduler and serialization overhead).
The source fixtures do not establish representativeness for every
grammar, schedule, initial graph, history or rewired arm. These totals
are neither lower/upper statistical bounds nor an expected speedup for
all shared tasks. The corrected summary storage scenario increases
from 269.6 to 693.3 MB (decimal), before other artifacts and compression.

Consequently prioritize matched full-workload benchmarks on g7 for
both released training grammar families and the different initial graphs
and schedules. Separate the component costs and preserve measurement
parity and source provenance. Determine whether a distinct versioned
supplement can reuse verified graph outputs and whether a compatible
new unopened-probe release is feasible. A duplicate E7 pass after the
full old frozen worker does not itself save native propagation time.
A new release needs explicit versioned IDs, unchanged authoritative
prior evidence, output adapters and recovery tests. Current supervisors
and frozen release remain active, and the eight actual E7 corrected
pilot tasks remain a separate completed supplement.

Sources: [synthetic benchmark](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc/docs/material-time/mg-rel-05/deduction/next-decision-N-correction/README.md),
[native large benchmark](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc/docs/material-time/mg-rel-05/deduction/next-decision-N-supplement/BENCHMARK.md),
[full-hour source report](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5b94ff25339bb34ebaf9a9264c2ab7e4d09f1fcc/docs/material-time/mg-rel-05/deduction/next-decision-Q-hour2/READOUT.md).

Reproduce from the coordinator physics directory:

```bash
python MIDDLEGROUND_NEXT96_COST_SCENARIO.py --sto-dir ../../STO-NEXT96-analysis | cmp - MIDDLEGROUND_NEXT96_COST_SCENARIO.json
sha256sum -c MIDDLEGROUND_NEXT96_COST_SCENARIO.sha256
```

# Running a Labs profile

From the coordinator checkout, use Python 3.11 or later and Git. List the available checks with `python scripts/lab_cli.py profiles`. Each entry names a consumer revision, selected inputs and a command to run from the project directory.

```powershell
.\lab.cmd get physics --dry-run
.\lab.cmd graph PRISM --profile records
.\lab.cmd get PRISM --profile records
.\lab.cmd status PRISM --profile records
python physics/PRISM/workflow/run.py check
.\lab.cmd audit
```

At the reference pins, full PRISM context selects 23 projects. The graph profile needs one checkout. Records needs PRISM and its pinned research-boilerplate child. Profile status checks the required Git inputs and returns 2 when they are unavailable. Run the displayed scenario command separately to verify its output.

| Consumer | Profile | Inputs or environment |
|---|---|---|
| PRISM | graph | Local graph files |
| PRISM | records | research-boilerplate at the consumer pin |
| PRISM | r01 | Archived PRISM history, CPython 3.14.7 and NumPy 2.5.4 |
| MATTER | q0002 | The consumer's vendor/NOVA revision, Linux x86-64 and GCC |
| AVED | engine | The consumer's related/dessert revision |
| dessert | validation | The historical upstream/seed revision |
| model-context-language | examples | Archived prompt-syntax-operators inputs |
| ASAP | manifest | Node.js and the local Git index |
| FRACTALS | schedule | Local graph-plan inputs |
| LINKZ | docs | Local documents and planning files |
| SEED-G | integrations | Manifest and Git index |

Use `lab.cmd get all --public-only` for the public context. Use `lab.cmd audit --public-only` to verify available public trees. A fresh clone reports deferred tree checks until their objects are present. For a previous result, start a separate clone at the recorded coordinator SHA and select its profile. Preview an update with `lab.cmd update --dry-run` before advancing a clean detached checkout.

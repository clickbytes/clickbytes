# A run of one agent per repository: plan (45 minutes)

Coordination note of the lab, 2026-12-09. It plans one run: five agents work in parallel, one per repository, and the lab manager keeps them consistent and draws the conclusions. Nothing here is a result. Inputs: [PLAN.md](PLAN.md), [../physics/ALIGNMENT.md](../physics/ALIGNMENT.md), [../facts.toml](../facts.toml).

## 1. Where it all leads: the question tree

Every task of the run hangs on one tree. After each run, the manager updates the status of each node in `lab/CONCLUSIONS.md`.

```
R  Does FOUNDATION hold, and which world is ours?
├─ F  Which form of FOUNDATION is objective?            tangency (proposal, ToO); F2 at an end point is a convention
│  └─ F1  Do two residents still fix a mass under tangency?           [ToO agent, this run]
├─ I  Where does the Standard Model become unstable (Λ_I)?            1.48e11 vs 6.5e12 GeV, unexplained
│  └─ I1  Is the gap a difference of definition?                      [AVED agent, this run]
│  └─ I2  What in the other repositories rests on Λ_I?                [dessert agent, this run]
├─ W  Which world: A literally empty, B empty by the meter, C SMASH-V2
│  ├─ W1  top threshold scan (A and B against C)                      sealed: SEED E1, E14
│  ├─ W2  axion 50 to 200 µeV (kills A and B)
│  ├─ W3  Σm_ν > 0.07 eV (kills A)                                     sealed: E15 (tests A only)
│  └─ W4  n_s and r: separate the prescriptions, not the worlds
│     └─ W4a  Is the 2/L term the mark of tangency?                   [AVED agent, if time]
├─ P  Which renormalisation prescription (α = 0 or 1, the Ω question)?   AVED task 7, later
└─ K  How should the lab keep what it knows?
   └─ K1  Shared lineage of sources (Q-0029)                          [MATTER agent, this run]
```

## 2. The agents

Each agent works in a fresh clone under `D:\work\run\<repo>`, follows that repository's AGENTS.md or CLAUDE.md, and writes **before** it computes: its prediction, committed on its own. Each one ends by writing a report to `lab/runs/2026-12-09/<repo>.md` in the workspace (format in section 4).

| Agent | Repository | Task (node) | Gate fixed before the run | Merge |
|---|---|---|---|---|
| 1 | **AVED** | I1: the instability scale. Read 1307.3536 (dessert's note `literature/1307.3536.md`, then the source) for the definition and the printed value of Λ_I. Compute both definitions with the engine: where λ(μ) crosses zero, and where the effective potential does. Then compare with SMASH's 6.5e12 GeV. Also open the pull request from `research/ci-analyses` (T-0020). | reproduce the value Buttazzo et al. print at their reference point, within a tolerance written in the plan | an iteration branch, through the release tool; merged by the manager if CI passes, including the analyses suite |
| 2 | **SPECIAL-THEORY-OF-OBJECTIVITY** | F1: L11 again, with tangency in place of F1 and F2 at M_Pl. Use `archive/handover/seed_lambda/seed_lambda.py` (seconds per point). Question: does a value of y_N still appear, and where? | `seed_lambda.py` reproduces L11's y_N = 0.27 under the old conditions before the new run | research branch; merged by the manager (a new result, marked as computed and conditional) |
| 3 | **dessert** | I2: list every number in dessert that rests on Λ_I = 4.0e10 GeV (P10, P14, P15, the PQ window). For each, say how it would move if Λ_I moved by one decade or by 1.6 decades (estimate only, no rerun). | none (an audit) | **patch only**: files in `physics/dessert/suppl/`; the owner applies |
| 4 | **SEED** | Audit SEED's sealed rows (E1 to E15) against the tree. For each row: which world it tests, which form of FOUNDATION it assumes, and whether it rests on Λ_I. Then update `handoff.md` to the state of 2026-12-09. | none | documentation; merged by the manager |
| 5 | **MATTER** | K1: iteration on Q-0029 (shared lineage, NICEIL against AME2020), against a recursive query and Datalog, with the rule of I-0027 | the prediction committed before `run.py` | through the release tool; merged by the manager if CI passes |

**Not in this run:** the time-will-tell and UUL decisions, GERG's version for its claim C-0078 (a release, so the author's), the origins pull requests, time-matters, and the two-field potential (P), which needs I first.

## 3. Rules that keep the run consistent

1. **One owner per fact.** Agents read `facts.toml` and never edit it. A new or changed shared number goes into the report, under "For facts.toml", and the manager decides.
2. **Name the form and the sense.** Every text says which form of FOUNDATION (F1-end, F2-end, TAN, V2) and which sense of "empty" (meter, literal) it uses.
3. **Prediction before computation.** Committed on its own; a failed prediction is reported, not hidden.
4. **Cross-repository identifiers in words** where a validator reads them as local ("claim 11 of AVED").
5. **Stop conditions** (from the goal of 2026-12-09): a validator fails twice after one honest fix; a repository's rules forbid the change; a conflict with someone else's work appears. The leaf is skipped and reported.
6. **No agent pushes a default branch or a tag.** dessert gets patches only.

## 4. The report each agent writes (`lab/runs/2026-12-09/<repo>.md`)

```
# <repo>, run of 2026-12-09
Node: <id in the tree>
Prediction (committed at <sha>): ...
Result: ... (numbers with the file that holds them)
Prediction held: yes / no / partly
What it changes in the tree: <node> → for / against / open, and why
For facts.toml: <fact id>, new value or status, owner record
For other repositories: <repo>: <what they must now update>
Pull requests: <links>   Not done, and why: ...
```

## 5. The 45 minutes

| Minute | Who | What |
|---|---|---|
| 0 to 5 | manager | create `lab/runs/2026-12-09/`, launch the five agents with their brief (sections 2 to 4 and the tree) |
| 5 to 35 | agents, in parallel | clone, read the rules, predict and commit, compute or audit, open pull requests, write the report |
| 35 to 40 | manager | read the five reports; review each pull request (diff, CI, does the gate hold); merge or send back |
| 40 to 45 | manager | update `facts.toml` and run `scripts/facts.py --strict`; write `lab/CONCLUSIONS.md` (the tree with each node's status); LOG; a report to the author in Polish |

An agent that has not finished by minute 35 stops where it is, and its report says how far it got.

## 6. What the run can decide

| Node | Possible outcome | Consequence |
|---|---|---|
| I1 | the gap is a definition (λ = 0 against V_eff = 0) | Λ_I returns as a known convention; the windows of P10 and the PQ scan stand with a note; AVED's seal stands |
| I1 | the gap is not a definition | the engine is suspected; I2's list says what is at risk; AVED's seal gets a warning |
| F1 | under tangency two residents still fix y_N | the lab's first mass inside the desert survives in the objective form, and L11 becomes a candidate prediction |
| F1 | under tangency no y_N is fixed | "F1 and F2 predict no mass" holds in every objective form; L11 was an artefact of the end scale |
| K1 | a tie | seventh tie; the case for the plain registry strengthens; criterion 4 stays the author's |
| K1 | the form wins | the first case where MATTER does something a table does not |

## 7. The studies that matter next (after this run)

1. Whatever I1 leaves open about the instability scale.
2. The mechanism of μ* and r in AVED, with the 2/L check (W4a), predicted before the run.
3. The two-field potential along the valley (P): the Ω question shared with SPECIAL-THEORY-OF-OBJECTIVITY's carrier.
4. The three worlds as a sealed table (W), with the measurement that decides each pair.
5. If F1 keeps a mass: a sealed prediction of M_N from tangency, scored by Σm_ν and leptogenesis.
6. The author's: landing dessert P14 to P20, and the verdict of MATTER's criterion 4.

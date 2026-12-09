# Audit plan: the physics programme as a professional referee would review it

Date: 2026-12-09. Status: a plan, not yet run. Coordinator: the lab's managing model. Workers: Haiku agents (mechanical work) and Sonnet agents (reading and judgement).

The audit answers three questions a referee asks before anything else:

1. **Who checked this, other than the lab itself?** (branches A, E, F)
2. **What here is new?** (branches B, C, I)
3. **How does anyone know when a prediction was written, and against which data it will be judged?** (branch D)

Two more branches cover what can stop publication for reasons outside physics: licences (G) and the structure of the programme (H). Branch J is the coordinator's synthesis.

The audit only reads. It changes nothing in any project. Fixes are a second phase, planned from the audit's findings and the author's decisions.

## 1. The tree

```
AUDIT
├── 0  Setup (coordinator)
│   ├── 0.1  Working folders and pinned clones
│   └── 0.2  Rules card given to every agent
├── A  Independence of evidence
│   ├── A1  [Haiku]   Dependency inventory: pins and cycles
│   ├── A2  [Haiku]   Input inventory: every numeric input, per repository
│   ├── A3a [Sonnet]  Lineage of AVED claims C-0001 to C-0030        (needs A1, A2)
│   ├── A3b [Sonnet]  Lineage of AVED claims C-0031 to the last      (needs A1, A2)
│   ├── A4  [Sonnet]  The SMASH comparison, stated as it is
│   ├── A5  [Sonnet]  Independent recomputation of n_s and r         (needs C1)
│   ├── A6  [Haiku]   Test suites: run them, list every test
│   └── A7  [Sonnet]  What the tests compare against                 (needs A6)
├── B  Novelty and prior work
│   ├── B1  [Haiku]   Citation inventory: do the identifiers resolve
│   ├── B2  [Sonnet]  AVED against SMASH
│   ├── B3  [Sonnet]  AVED against Gildener–Weinberg and Froggatt–Nielsen
│   ├── B4a [Sonnet]  Objectivity, changes 1 and 2: predecessors
│   ├── B4b [Sonnet]  Objectivity, changes 3 and 4: predecessors
│   ├── B4c [Sonnet]  Objectivity, change 5 and the bundle: predecessors
│   └── B5  [Sonnet]  time-matters against relational-time work
├── C  The frame question (α)
│   ├── C1  [Haiku]   Fact sheet: where α enters, and each value
│   ├── C2  [Sonnet]  Literature note: prescriptions and quantum frame equivalence (needs C1)
│   └── C3  [Sonnet]  What each answer would cost AVED and Objectivity (needs C2)
├── D  Sealing and the choice of data
│   ├── D1  [Haiku]   Seal inventory: hashes, dates, later edits
│   ├── D2  [Sonnet]  Is the deciding dataset named in advance       (needs D1)
│   └── D3  [Haiku]   What an outside timestamp would contain        (needs D1)
├── E  The registers of claims
│   ├── E1  [Haiku]   Census of claims, compared with the status file
│   ├── E2  [Haiku]   Draw the sample                                (needs E1)
│   ├── E3a [Sonnet]  Classify the sample: time-matters, first half  (needs E2)
│   ├── E3b [Sonnet]  Classify the sample: time-matters, second half (needs E2)
│   ├── E3c [Sonnet]  Classify the sample: the other repositories    (needs E2)
│   └── E4  [Sonnet]  Open issues of time-matters and paradox-studies
├── F  Provenance of inputs
│   ├── F1  [Haiku]   Does each input have a source and a locator    (needs A2)
│   ├── F2a [Sonnet]  Check values against the primary source, part 1 (needs F1)
│   ├── F2b [Sonnet]  Check values against the primary source, part 2 (needs F1)
│   └── F3  [Haiku]   Statements about the use of AI
├── G  Licences
│   ├── G1a [Haiku]   reuse lint: physics
│   ├── G1b [Haiku]   reuse lint: origins and astrophysics
│   ├── G1c [Haiku]   reuse lint: computation, systems, lab
│   ├── G2  [Sonnet]  Resolve every "licence not verified"           (needs G1a to G1c)
│   └── G4  [Haiku]   Removed files still in git history
├── H  Structure of the programme
│   ├── H1  [Haiku]   The dessert patch queue: does it apply, in order
│   ├── H2  [Sonnet]  What changes downstream when the queue is applied (needs H1, A1)
│   ├── H3  [Haiku]   Projects without a stated hypothesis
│   └── H4  [Sonnet]  The cycle between Objectivity and time-matters (needs A1)
├── I  Objectivity (SPECIAL-THEORY-OF-OBJECTIVITY)
│   ├── I1  [Haiku]   Census of propositions and their tests
│   ├── I2a [Sonnet]  Classify propositions E, F, S, P, T            (needs I1)
│   ├── I2b [Sonnet]  Classify propositions H, C, B, N, O            (needs I1)
│   ├── I3  [Sonnet]  O6: does the theory fix the size of the drift
│   ├── I4  [Sonnet]  O5: which results hold in which form; the curvature test
│   ├── I5  [Sonnet]  R11: H5 against Kaloper and Padilla
│   └── I6  [Haiku]   Presentation: where "exact", "proved" and the progress bar appear
└── J  Synthesis (coordinator)
    ├── J1  Review of every report
    ├── J2  One table of findings
    ├── J3  The referee report
    └── J4  Decisions for the author
```

Agent runs: 19 Haiku, 28 Sonnet.

## 2. Order of work

At most ten agents run at once. A task starts only when the tasks it needs are accepted by the coordinator.

| Wave | Tasks | Why together |
|---|---|---|
| 1 | A1, A2, A6, B1, C1, D1, E1, G1a, G1b, G1c | inventories; nothing depends on judgement |
| 2 | F3, G4, H1, H3, I1, I6, A4, B2, B3, I5 | the remaining inventories, and reading tasks that need no inventory |
| 3 | E2, F1, D3, A3a, A3b, A7, C2, D2, B4a, B4b | need wave 1 |
| 4 | B4c, B5, E3a, E3b, E3c, E4, F2a, F2b, G2, H2 | need waves 1 to 3 |
| 5 | A5, C3, H4, I2a, I2b, I3, I4 | need the fact sheets and the literature notes |
| 6 | J1 to J4 | coordinator |

## 3. Setup (coordinator)

### 0.1 Working folders and pinned clones

1. Make `D:\work\audit2\`. Each task works in `D:\work\audit2\<TASK>\` and nowhere else.
2. Record the head commit of `main` of every repository in scope in `D:\work\audit2\MANIFEST.tsv` (repository, commit, date). Every agent checks out exactly that commit, so that all reports describe the same state.
3. Repositories in scope. Physics: AVED, dessert, SEED, SPECIAL-THEORY-OF-OBJECTIVITY, time-matters, time-matters-paradox-studies, time-will-tell, mass-confusion, NICEIL. For G also: every public repository of the organisation that is not a fork. Workspace files: `relations.toml`, `facts.toml`, `physics/STATUS.md`, `physics/ALIGNMENT.md`, `physics/JUNCTION.md`, `lab/CONCLUSIONS.md`, `lab/runs/2026-12-09/`.
4. Copy the accepted report of each task to `lab/audits/2026-12-09/<TASK>.md` in the workspace, by pull request.

### 0.2 Rules card (pasted, unchanged, at the top of every agent's prompt)

```
RULES. Breaking one means: stop and report.
 1. Work only in D:\work\audit2\<TASK>\. Clone each repository you need there:
      git clone https://github.com/clickbytes/<REPO> && git -C <REPO> checkout <COMMIT from MANIFEST.tsv>
 2. Read only. No push, no pull request, no issue, no comment, no tag, no edit inside a clone
    that you then leave behind as if it were the project. Scripts you write go in
    D:\work\audit2\<TASK>\scripts\, never inside a clone.
 3. Every number, quotation and statement in your report carries its place:
    <repository>/<path>:<line> for a file, or <URL> with page, table or equation number for a source.
 4. Nothing from memory. If you did not read it in this task, it is not in the report.
    If something cannot be found, write "not found in <where you looked>". Never fill a gap.
 5. Before you use a paper: open it by the identifier given, and check that the title matches
    the title given in the task. If it does not, report that and do not use the paper.
 6. Quote at most 25 words from any third-party text. Do not save full texts of papers
    anywhere but your task folder, and delete them when you finish.
 7. English in the report. Plain sentences. No verdict on the whole project: you report
    findings for your task only.
 8. Do not name any repository that is not in the list you were given.
 9. Shell: export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0='*'
    PYTHONIOENCODING=utf-8. Do not pass /tmp paths to Python.
10. Save the report as D:\work\audit2\<TASK>\REPORT.md (write it with the shell if the
    file tool refuses) and give the same text as your final message.

REPORT FORMAT
  # <TASK>: <title>
  Model, date, repositories with commits.
  ## Findings
  A table: id (<TASK>-1, <TASK>-2 ...), proposed severity, statement, evidence (place).
  ## Tables
  The tables the task asks for.
  ## Not checked
  What the task asked for and you could not do, and why.
  ## Surprises
  Anything outside the task that a referee would want to know. One line each.
  ## Commands
  The commands you ran, in order.

SEVERITY (your proposal; the coordinator decides)
  blocker  would stop a referee from reading further, or is a legal problem
  major    weakens a stated result or a stated novelty
  minor    wrong or stale, with no effect on a result
  note     worth recording
```

Scales used by several tasks:

**Independence of a check** (A3, A7):

| Level | Meaning |
|---|---|
| I0 | the same code and the same inputs produced the value and the check (a saved value compared with a re-run) |
| I1 | different code written in the lab, the same inputs and the same formulas |
| I2 | a different method or different inputs, inside the lab |
| I3 | an outside source: a published value, or code the lab did not write |

**Kind of statement** (E3, I2):

| Code | Meaning |
|---|---|
| DEF | a definition or a convention |
| IDENT | an identity: true by algebra once the definitions are given |
| KNOWN | a result found in the literature, restated; the reference is given |
| COMP | a computation whose result could have come out otherwise |
| PRED | a statement about a measurement not yet made, with a value |

## 4. Branch A: independence of evidence

### A1 [Haiku] Dependency inventory: pins and cycles

- **Repositories:** all nine physics repositories; workspace file `relations.toml`.
- **Do:**
  1. In each repository list every submodule: `git submodule status` and the content of `.gitmodules`. Also list the folders `related/`, `external/`, `upstream/` where they exist.
  2. For each dependency record: repository, dependency, path, pinned commit, the commit date (`git -C <path> log -1 --format=%cI`, after `git submodule update --init <path>`; if the update fails, write "could not initialise" and the error).
  3. Search each repository for other commit pins: `grep -rnE "[0-9a-f]{40}" --include=*.md --include=*.toml --include=*.json --include=*.py --include=*.yml .` and keep the lines that name another repository of the lab.
  4. Build the table "one dependency, many pins": for each dependency, every pinned commit and which repository pins it. Mark a dependency pinned at more than one commit.
  5. Build the directed graph of "uses" from steps 1 to 3 and list every cycle (A uses B, B uses A, also through a third).
  6. Compare with `relations.toml`: list every edge that the files show and the registry lacks, and the reverse.
- **Output tables:** dependencies; one dependency, many pins; cycles; differences from the registry.
- **Done when:** every repository has at least one row or the line "no dependency found".

### A2 [Haiku] Input inventory

- **Repositories:** AVED, dessert, SEED, mass-confusion, NICEIL, SPECIAL-THEORY-OF-OBJECTIVITY; workspace file `facts.toml`.
- **Do:**
  1. Find the input files: `data/inputs.tsv`, `data/**/README.md`, `analysis/facts/*.md`, `proofs/core_numbers.py`, any file named `constants*`, `inputs*`, `params*`. List the files found, per repository.
  2. From each, extract one row per physical input: name, value, uncertainty, unit, the source as the file states it (verbatim), file and line.
  3. Do not judge the values. Do not look anything up.
  4. Build the cross table: the same quantity (same name or obviously the same symbol) in more than one repository, with each value. Mark rows where the values differ in any digit.
  5. Count, per repository: inputs with a source string, inputs without.
- **Output tables:** inputs (all rows, as a TSV file `inputs-all.tsv` in the task folder, and the first 60 rows in the report); the cross table; the counts.
- **Done when:** every listed file is either extracted or named under "Not checked" with the reason.

### A3a, A3b [Sonnet] Lineage of AVED's claims

- **Needs:** A1, A2 (their reports are given to you).
- **Repository:** AVED. A3a takes `claims/C-0001.md` to `C-0030.md`; A3b takes `C-0031.md` to the last.
- **Do, for each claim:**
  1. Read the claim record: statement, status, `assumes`, `evidence`.
  2. Follow `evidence` to the test or script. Read it. Record: which code computes the value; whether it calls the dessert engine (through `related/dessert` or an import); which inputs of A2 it uses.
  3. Find what the value is checked against. Give the independence level I0 to I3 from the scale above, with one sentence of reason and the place.
  4. If the record or the changelog says "reproduced", "confirmed" or "verified", say by what and give that check its own level.
  5. If a claim is refuted or withdrawn, record what refuted it.
- **Output table:** claim, status, engine (dessert, own, none), inputs, checked against, level, place.
- **Then:** count claims per level. List the claims a headline rests on (those named in `HYPOTHESIS.md` or `README.md`) with their levels.
- **Stop if:** a claim's evidence cannot be found. Write that as a finding and go on to the next claim.

### A4 [Sonnet] The SMASH comparison, stated as it is

- **Files:** workspace `lab/runs/2026-12-09/` (the round reports 3 to 7), `lab/CONCLUSIONS.md` (node I), `facts.toml` (`instability-scale`); in AVED `analysis/facts/smash_lambdaI_reheating.md`.
- **Do:**
  1. List every quantity that was compared between the lab's engine and the published SMASH values: the quantity, the lab's value, the published value, the difference, the place of each.
  2. For each row give one of: agrees within the stated uncertainty; agrees only after a shift of an input (state the shift); differs; not located.
  3. Check each number in `lab/CONCLUSIONS.md`, node I, against the round report it comes from. List any that differ.
  4. Write in three sentences what a referee may say about this comparison, using only the rows.
- **Not your task:** to explain the differences.

### A5 [Sonnet] Independent recomputation of n_s and r

- **Needs:** C1 (the fact sheet says where the potential and α are defined).
- **Repository:** AVED, to read only the definition of the potential, of α, and the stated values. You may not read or run AVED's or dessert's code that computes n_s and r.
- **Do:**
  1. Write down, from the records, the potential and what α = 0 and α = 1 mean, with places. If the records do not define them fully enough to compute from, stop: that is your main finding. Say exactly what is missing.
  2. Write your own script (Python, standard library and numpy or mpmath) in your scripts folder: slow-roll n_s and r at the number of e-folds the records state, for both values of α.
  3. Compare with the ranges the fact sheet gives. Report each difference in units of the last stated digit.
  4. Vary the number of e-folds over the range the records state and report the range of n_s and r.
- **Output:** the script, the table of values, the statement "reproduced" or "not reproduced" per value.

### A6 [Haiku] Test suites: run them, list every test

- **Repositories:** all nine physics repositories.
- **Do:**
  1. In each, find how tests run: `README.md`, `AGENTS.md`, `.github/workflows/*.yml`. Use the commands of the workflow.
  2. Run them. Record: command, passed, failed, skipped, time. If a suite needs something that is not there (a data file, a submodule), say what, and run the rest.
  3. List every test: `python -m pytest --collect-only -q` (or the equivalent). Save the list as `tests-<repo>.txt`.
  4. For each test file, count the tests, and record whether the file reads a saved result (search for `json.load`, `read_text`, `results/`, `manifest`).
- **Output tables:** suites (one row per repository); test files with counts and the "reads a saved result" mark.

### A7 [Sonnet] What the tests compare against

- **Needs:** A6.
- **Do:**
  1. From A6's lists, take 12 tests per repository (the first 12 in alphabetical order of the test name whose file is marked "reads a saved result", then fill with the others in alphabetical order). For repositories with fewer than 12 tests, take all.
  2. Read each test. Say what it compares with what, and give the independence level I0 to I3.
  3. Per repository: the counts per level.
- **Output table:** repository, test, compares, level, place.

## 5. Branch B: novelty and prior work

### B1 [Haiku] Citation inventory

- **Repositories:** all nine physics repositories.
- **Do:**
  1. Collect references: `references.bib`, `CREDITS.md`, `sources/`, `literature/`, `docs/*.md` (lines with `arXiv`, `doi.org`, `DOI`).
  2. One row per work: repository, key, authors and title as the repository gives them, identifier (DOI or arXiv), place.
  3. For each identifier, fetch `https://arxiv.org/abs/<id>` or `https://doi.org/<doi>` and record: resolves or not, and the title the page shows. Mark rows where the title differs from the repository's.
  4. Count, per repository, how many files mention each of these names (case-insensitive search of the whole repository except `build/` and `related/`): SMASH, Ballesteros, Gildener, Froggatt, Dicke, Brans, Wetterich, Barbour, Hooft, Shaposhnikov, Zenhäusern, Page, Wootters, Rovelli, Connes, Duff, Okun, Bekenstein, Uzan, Flambaum, Kaloper, Bezrukov, Kamenshchik, Postma.
- **Output tables:** works; identifiers that do not resolve or whose title differs; the name counts.

### B2 [Sonnet] AVED against SMASH

- **Sources:** arXiv:1608.05414 ("Unifying inflation with the axion, dark matter, baryogenesis and the seesaw mechanism"); arXiv:1610.01639 ("Standard Model–axion–seesaw–Higgs portal inflation. Five problems of particle physics and cosmology solved in one stroke"). Check the titles (rule 5).
- **Repository:** AVED: `HYPOTHESIS.md`, `README.md`, `manuscript/`, `claims/`.
- **Do:**
  1. From the two papers, list the ingredients of SMASH: fields, symmetries, what each explains, and each prediction with its value (n_s, r, the axion mass window, reheating temperature), with section or equation numbers.
  2. From AVED, list the same: every part of the hypothesis statement and every sealed or stated prediction.
  3. Build the table, one row per ingredient and per prediction: SMASH, AVED, and one of "the same", "differs" (say how), "only in AVED", "only in SMASH".
  4. Write the paragraph a referee asks for: what AVED states that SMASH does not. If you find nothing, write "no difference found" and list what you compared.
  5. List AVED's own sentences that say what is new, with places, and mark each as supported or not by your table.

### B3 [Sonnet] AVED against Gildener–Weinberg and Froggatt–Nielsen

- **Sources:** Gildener and Weinberg, "Symmetry breaking and scalar bosons", Phys. Rev. D 13, 3333 (1976); Froggatt and Nielsen, "Standard model criticality prediction: top mass 173 ± 5 GeV and Higgs mass 135 ± 9 GeV", Phys. Lett. B 368, 96 (1996), arXiv:hep-ph/9511371. If a full text cannot be opened lawfully, use the abstract and the paper's own summaries in later open reviews, and say so.
- **Do:** the same five steps as B2, with these two works in place of SMASH. Add: which of AVED's claims about the top mass or the "one point of contact" thesis is already in either paper.

### B4a [Sonnet] Objectivity, changes 1 and 2 (coordinates; units)

- **Repository:** SPECIAL-THEORY-OF-OBJECTIVITY: `README.md`, `docs/theory.md`, `docs/correspondence.md`, `docs/bridges.md`, `CONTRIBUTORS.md`.
- **Sources:** Dicke, "Mach's principle and invariance under transformation of units", Phys. Rev. 125, 2163 (1962); Duff, Okun and Veneziano, "Trialogue on the number of fundamental constants", arXiv:physics/0110060; Wetterich, "Universe without expansion", arXiv:1303.6878; Shaposhnikov and Zenhäusern, "Scale invariance, unimodular gravity and dark energy", arXiv:0809.3406; one primary paper by 't Hooft on local conformal symmetry in gravity (find it, give its identifier, check it is by 't Hooft).
- **Do:**
  1. State change 2 as the repository states it, with the propositions that carry it (E1, E1b, E1c, E2, F1, F2, S2, S3), each with its place.
  2. For each source: what it states about units or scale as a change of description, in two sentences, with section or equation numbers.
  3. Table: each proposition of step 1 against each source: "stated there" (where), "follows at once", "not there".
  4. Is each source cited in the repository, and for what? (Use B1's counts if given.)
  5. List what, in changes 1 and 2, you could not find in any source.

### B4b [Sonnet] Objectivity, changes 3 and 4 (the reference clock; the labelling of a history)

- **Sources:** Page and Wootters, "Evolution without evolution: dynamics described by stationary observables", Phys. Rev. D 27, 2885 (1983); Gomes, Gryb and Koslowski, "Einstein gravity as a 3D conformally invariant theory", arXiv:1010.2481 (shape dynamics); Rovelli, "Forget time", arXiv:0903.3832; Connes and Rovelli, "Von Neumann algebra automorphisms and time-thermodynamics relation in general covariant quantum theories", arXiv:gr-qc/9406019.
- **Do:** the five steps of B4a for changes 3 and 4 and the propositions that carry them (P1 to P3, T1, T3, E3, E6 and its parts, and what is imported from time-matters as D1 and D5).

### B4c [Sonnet] Objectivity, change 5 and the bundle

- **Needs:** B4a and B4b.
- **Do:**
  1. State change 5 as the repository states it (B6, B7) and say which textbook statement of the renormalisation group it is, with a reference you opened.
  2. Search for any work that puts two or more of the five changes under one principle: three searches at least, the queries written in the report. Read the two closest works found.
  3. From B4a and B4b and your reading: the table of the five changes, each with "who stated it first, as far as found" and "what the repository adds".
  4. Answer: what does the bundle give that the five do not give separately? Use only what the repository proves (give the proposition) or states as its departure (O6, the closure for Λ). If the answer is "one observable, without a size", say so.

### B5 [Sonnet] time-matters against relational-time work

- **Repository:** time-matters: `HYPOTHESIS.md`, `README.md`, `registry/d1.toml`, `registry/d3.toml`, `registry/d5.toml`, `manuscript/`.
- **Sources:** the four of B4b, and Barbour and Bertotti, "Mach's principle and the structure of dynamical theories", Proc. R. Soc. A 382, 295 (1982).
- **Do:**
  1. State the project's definitions (D1, D3, D5 and any other the hypothesis uses), with places.
  2. For each definition and each source: "the same idea" (where), "differs" (how), "not there".
  3. List the project's own sentences about what is new, and mark each as supported or not.
  4. Name the one result of the project that, by your table, is furthest from the sources.

## 6. Branch C: the frame question (α)

### C1 [Haiku] Fact sheet

- **Repositories:** AVED, SPECIAL-THEORY-OF-OBJECTIVITY; workspace `lab/CONCLUSIONS.md` section 5.
- **Do:**
  1. In AVED: `grep -rnE "alpha|α|Jordan|Einstein frame|prescription" --include=*.md --include=*.py . ` outside `build/` and `related/`. Keep every line that defines α or gives a value of n_s, r or the running for a stated α.
  2. Table: quantity, α, value or range, number of e-folds stated, place. Also: where the potential is defined, where the number of e-folds is fixed, and which claims and seals carry these values.
  3. In SPECIAL-THEORY-OF-OBJECTIVITY: every line about frames (`grep -rnE "Jordan|frame|Dicke" docs proofs README.md`), with the proposition it belongs to (E2, R16).
  4. Compare the ranges with those in `lab/CONCLUSIONS.md` section 5. List differences.
- **Output:** the tables. No interpretation.

### C2 [Sonnet] Literature note: prescriptions and quantum frame equivalence

- **Needs:** C1.
- **Sources:** Bezrukov, Magnin and Shaposhnikov, "Standard Model Higgs boson mass from inflation", arXiv:0812.4950; Bezrukov and Shaposhnikov, "Standard Model Higgs boson mass from inflation: two loop analysis", arXiv:0904.1537; George, Mooij and Postma, "Quantum corrections in Higgs inflation: the real scalar case", arXiv:1310.2157; Kamenshchik and Steinwachs, "Question of quantum equivalence between Jordan frame and Einstein frame", arXiv:1408.5769; Falls and Herrero-Valea, "Frame (in)equivalence in quantum field theory and cosmology", arXiv:1812.08187.
- **Do:**
  1. For each source, in at most five sentences: what it states about the two frames at the classical level and at the quantum level, and what it calls the choice (prescription I and II, the choice of the renormalisation scale, the measure), with equation numbers.
  2. Say whether AVED's α, as C1 records its definition, is one of these choices. Answer "yes, it is <which>", "partly" or "no", and show the two definitions side by side.
  3. State what the sources agree on, and where they disagree.
  4. List what the two repositories say about frames that a source contradicts, if anything.

### C3 [Sonnet] What each answer would cost

- **Needs:** C2.
- **Do:** for each of three answers, write what would have to be true, what would have to be proved in SPECIAL-THEORY-OF-OBJECTIVITY (name the proposition it would join or replace), and what AVED would have to change (claims and seals by id):
  1. one value of α is physical;
  2. the difference is a matter of description, so n_s as now computed is not an objective quantity;
  3. the difference is physical and stands for an unknown input from higher energies.
- **Not your task:** to choose. The choice is the author's.

## 7. Branch D: sealing and the choice of data

### D1 [Haiku] Seal inventory

- **Repositories:** AVED, dessert (`sealed/`, `sealed/SEALS.sha256`), SPECIAL-THEORY-OF-OBJECTIVITY, time-matters, mass-confusion.
- **Do:**
  1. Find seals: `grep -rniE "seal|sha256|checksum" --include=*.md --include=*.toml --include=*.json --include=*.sha256 .` outside `build/` and `related/`. List every sealed prediction: repository, id, the file sealed, the hash recorded, place.
  2. Recompute each hash (`sha256sum <file>`; if the record says how line endings are treated, follow it; otherwise compute both for LF and for the file as checked out). Mark match or mismatch.
  3. For each sealed file: the date of the commit that added the seal, and every later commit that touched the file (`git log --follow --format="%h %cI %s" -- <file>`).
  4. For each seal: is there a tag or release that contains it, and its date (`git tag --contains <commit>`).
- **Output table:** repository, id, file, recorded hash, recomputed, match, sealed on, edits after sealing, first tag.

### D2 [Sonnet] Is the deciding dataset named in advance

- **Needs:** D1.
- **Sources:** arXiv:2503.14454 and arXiv:2512.05108 (open each, record the title, and find the value of n_s each gives, with table or section).
- **Do:**
  1. For each sealed prediction of D1: read the record. Does it state (a) a number or range, (b) the measurement that will decide it, (c) which dataset or combination, (d) the line beyond which it is refuted? Table with yes or no and the quoted words.
  2. Check the two values of n_s and the bound on r in `lab/CONCLUSIONS.md` section 5 against the sources. Report any difference.
  3. For AVED's n_s and r: list every choice still open after the seal (dataset combination, α, number of e-folds, any other the records leave free), and for each, how far it moves the verdict.
  4. Was each prediction sealed before or after the data it is now compared with were public? Give both dates.

### D3 [Haiku] What an outside timestamp would contain

- **Needs:** D1.
- **Do:** for each seal of D1 list the exact files a deposit would hold (the sealed file, the record that states the prediction, the script that computes it, the hash file), their sizes, and the tag that contains them. Check that each repository has `CITATION.cff` with a version and a date. Make no deposit and create no account: whether to deposit is the author's decision.

## 8. Branch E: the registers of claims

### E1 [Haiku] Census of claims

- **Repositories:** all nine; workspace `physics/STATUS.md`.
- **Do:**
  1. In each repository with `claims/`: one row per claim with id, title, and the front-matter fields `status`, `type`, `novelty` (as written). In SPECIAL-THEORY-OF-OBJECTIVITY, where claims are propositions, take them from the tables of `README.md` and `docs/correspondence.md` with their status marks. In dessert, from `STATUS.md` and `sealed/`. In SEED, from `findings/`.
  2. Counts per repository and per status.
  3. Compare with the numbers of claims and of refuted claims in `physics/STATUS.md`. List every difference.
  4. Search each repository for "withdrawn", "retracted", "superseded", "refuted" outside the claims folder, and list statements withdrawn in text that the register does not show as refuted.

### E2 [Haiku] Draw the sample

- **Needs:** E1.
- **Do:** with Python `random.Random(20261209)`, from E1's rows sorted by id: `sample` 24 claims of time-matters; 12 of AVED; from every other repository 6, or all if it has fewer. Print the script and the lists. Split time-matters' 24 into the first 12 and the last 12 by id.

### E3a, E3b, E3c [Sonnet] Classify the sample

- **Needs:** E2. E3a: the first 12 of time-matters. E3b: the last 12. E3c: all the others.
- **Do, for each claim:**
  1. Read the record and its evidence (the test, the proof file, the registry entry).
  2. Give the kind: DEF, IDENT, KNOWN, COMP or PRED (scale above), with one sentence of reason. For KNOWN give the reference; if you believe it is known and cannot give a reference you opened, write COMP or IDENT and add "possibly known: <where to look>".
  3. What observation or calculation would show the claim false? If none, write "none".
  4. Does the evidence test the claim as worded, or something narrower? One sentence.
- **Output table:** claim, kind, reason, what would refute it, evidence tests the claim (yes, narrower, no), place.
- **Then:** counts per kind.

### E4 [Sonnet] Open issues

- **Repositories:** time-matters, time-matters-paradox-studies (`gh issue list -R clickbytes/<repo> --state open --limit 100 --json number,title,labels,createdAt,body`).
- **Do:** one row per issue: number, title, age, and one of "a defect in a stated claim" (which claim), "work not yet done", "a question for the author", "stale". List the issues of the first kind with the claim's present status.

## 9. Branch F: provenance of inputs

### F1 [Haiku] Does each input have a source and a locator

- **Needs:** A2 (`inputs-all.tsv`).
- **Do:** for each row: does the source string contain an identifier (DOI, arXiv, URL, or a named data release with year)? Does it contain a locator (page, table, equation, row)? Does the identifier resolve (fetch it; record the title)? Count how many files in the repository use the input's name (a search for the name; record the command). Sort by use count.
- **Output:** the table as `inputs-sourced.tsv`, and in the report: counts, and the 40 most used inputs.

### F2a, F2b [Sonnet] Check values against the primary source

- **Needs:** F1. F2a takes the inputs ranked 1 to 20 by use; F2b takes 21 to 40.
- **Do, for each input:** open the source the repository names. Find the value. Record the locator (table and row, or equation). Give one of: "matches to all stated digits"; "matches after rounding" (show both); "differs" (show both); "the source does not contain this value" (say where you looked in it); "the source could not be opened". Where the source is an older edition of a living reference (PDG, CODATA, AME), also record the current edition's value if you can open it, without judging which should be used.
- **Output table:** input, repository value, source value, locator, verdict.

### F3 [Haiku] Statements about the use of AI

- **Repositories:** all public repositories that are not forks.
- **Do:** per repository: does `README.md`, `CONTRIBUTORS.md`, `AGENTS.md`, `CLAUDE.md` or the manuscript state that AI assistants wrote or checked parts of the work (quote the sentence, place)? Count commits with a `Co-Authored-By:` trailer naming an AI model and the total number of commits (`git log --format=%B | grep -c`). Table: repository, statement (yes or no, place), commits with the trailer, all commits.

## 10. Branch G: licences

### G1a, G1b, G1c [Haiku] reuse lint

- **Repositories:** G1a: the nine physics repositories. G1b: the origins and astrophysics repositories. G1c: computation, systems and lab repositories, and the workspace repository. The coordinator gives each agent its list.
- **Do:**
  1. `python -m pip install --user reuse` once; record the version.
  2. In each repository: `python -m reuse lint`, and save the output as `lint-<repo>.txt`.
  3. Table: repository, compliant (yes or no), files without licence information, licences used without a text in `LICENSES/`, licence texts not used, read errors.
  4. From each `REUSE.toml` list every block whose licence starts with `LicenseRef-`: repository, path, licence id, the copyright text.
- **Not your task:** to fix anything.

### G2 [Sonnet] Resolve every "licence not verified"

- **Needs:** G1a to G1c.
- **Do:** for each block with `LicenseRef-not-verified` (and any other `LicenseRef-` that names no real licence): find the file's origin from the folder's `README.md` or the source record, open the origin, and find the licence it states. Record: the licence, the exact words and place, the SPDX identifier that fits, and whether that licence lets the file stay in a public repository. Where no licence is stated at the origin, write "none stated", which means all rights reserved.
- **Output table:** repository, path, origin, licence found, may stay (yes, no, unclear), place.

### G4 [Haiku] Removed files still in git history

- **Repositories:** recurrent-abiogenesis, origins-of-organization.
- **Do:** read every `REMOVED.md` and `REMOVED-sha256.txt`. For each removed path: the commit that added it and the commit that removed it (`git log --all --diff-filter=AD --format="%h %cI %s" -- <path>`), and its size (`git cat-file -s <commit>:<path>`). List tags and releases that contain each file (`git tag --contains <adding commit>`), and whether any release asset or the GitHub Pages site holds a copy (`gh release list`, `gh release view <tag> --json assets`). Sum the sizes. Rewrite nothing.

## 11. Branch H: structure of the programme

### H1 [Haiku] The dessert patch queue

- **Files:** in the workspace checkout, `physics/dessert/suppl/ORDER-2026-12-09.md` and the patch folders it lists (copy them to your task folder; do not change them).
- **Do:**
  1. Clone dessert fresh at the manifest commit.
  2. In the order the order file gives, for each patch: `git apply --check <patch>`; if it passes, `git am <patch>` in your clone. Record pass or fail and the error.
  3. After each folder of patches, run the commands the repository's `CLAUDE.md` names for checking (`python tools/dessert.py check`, `python -m pytest -q`). Record the result. One failure (the pinned test for E14) is expected after the folder that makes the four-loop term exact: record whether that is the only one.
  4. Never push. Delete the clone's remote when you start: `git remote remove origin`.
- **Output table:** folder, patch, applies, tests after the folder.

### H2 [Sonnet] What changes downstream

- **Needs:** H1, A1.
- **Do:** from the patches, list every output of the engine that changes when the queue is applied (the quantity, before, after, from the patch notes and the tests). From A1 and A3, list every claim in AVED, SPECIAL-THEORY-OF-OBJECTIVITY and mass-confusion that uses such an output. For each: does the claim's stated value change beyond its stated uncertainty? Use only numbers in the patch notes and the records; where a number is not there, write "not computed".

### H3 [Haiku] Projects without a stated hypothesis

- **Repositories:** time-will-tell, mass-confusion, NICEIL.
- **Do:** quote the statement section of `HYPOTHESIS.md` (or the line that says none is stated yet). Count open questions, tasks and claims. List the commits of the last 14 days (`git log --since="14 days ago" --format="%cI %s"`). Say what each `README.md` gives as the project's question.

### H4 [Sonnet] The cycle between Objectivity and time-matters

- **Needs:** A1.
- **Do:** list exactly what SPECIAL-THEORY-OF-OBJECTIVITY takes from time-matters (the rows marked imported: D1, D5; any other), and what time-matters takes from it, each with its place. For each import: is it used as a premise of something marked proved? Draw the chain. Then state the two ways out without choosing: prove the imported statement inside the theory (say what would have to be shown), or state it as a postulate (say which rows change their mark).

## 12. Branch I: Objectivity

### I1 [Haiku] Census of propositions and their tests

- **Repository:** SPECIAL-THEORY-OF-OBJECTIVITY.
- **Do:**
  1. From `README.md`, `docs/correspondence.md`, `docs/bridges.md` and `docs/theory.md`: one row per proposition id (E1, F2, H10, O6 and so on): the statement, the status mark as written, place.
  2. Run `python -m pytest -q` and `python -m pytest --collect-only -q`. For each id find the function that proves or tests it (`grep -rn "<id>" proofs tests`), and record the file, the function and whether it passed.
  3. List ids with no test, and tests that name no id.
  4. Copy the findings of `docs/review.md` that are not marked fixed: number, text, state.

### I2a, I2b [Sonnet] Classify the propositions

- **Needs:** I1. I2a: ids starting with E, F, S, P, T. I2b: ids starting with H, C, B, N, O.
- **Do, for each id:** read the statement and the proof function. Give the kind (DEF, IDENT, KNOWN, COMP, PRED) with one sentence of reason; for KNOWN the reference (the repository's own, or one you opened). Say what the proof function does: symbolic algebra, a numerical check at chosen values, or a comparison with a stored number. Say whether the status mark as written ("exact", "differs", "imported", "open") fits what the function shows.
- **Then:** counts per kind; the list of ids whose mark says more than the proof shows.

### I3 [Sonnet] O6: does the theory fix the size of the drift

- **Repository:** SPECIAL-THEORY-OF-OBJECTIVITY: everything on O6 and N2 to N11 (`grep -rn "O6" .`), `proofs/scale.py`, `docs/theory.md`.
- **Do:**
  1. State O6 as written, and every quantity it involves.
  2. Is the size of the drift fixed by the theory, bounded from below, bounded only from above by experiment, or free? Show the equations that decide this, with places.
  3. List the experimental bounds the repository uses, each with its source as stated. Open each source and check the number (rule 5).
  4. What result of a ²²⁹Th nuclear clock would refute the theory? If none, say exactly what would have to be added to the theory for one to exist.

### I4 [Sonnet] O5: forms and the curvature test

- **Repository:** SPECIAL-THEORY-OF-OBJECTIVITY: `docs/decision-o5.md`, `proofs/closure.py`, `proofs/selfconsistency.py`.
- **Do:**
  1. Table: every proposition H1 to H10 and C1 to C5: holds in the global form, in the local form, or in both, with the place that shows it.
  2. State what the global form requires of spatial curvature, as written (H5, H6, H8), including sign and any size.
  3. Find the present measured value of the curvature parameter in one primary source you open (a Planck or DESI cosmology paper); record value, uncertainty, dataset, table.
  4. Write the test as a referee would want it sealed: the measured quantity, the value beyond which the global form is refuted, and what the local form predicts instead. Mark every part you had to assume.

### I5 [Sonnet] R11: H5 against Kaloper and Padilla

- **Sources:** Kaloper and Padilla, "Sequestering the Standard Model vacuum energy", arXiv:1309.6562; their follow-up papers on vacuum energy sequestering (find them; give identifiers); D'Amico, Kaloper, Padilla and collaborators 2017 on the same mechanism (find it; give the identifier).
- **Do:** state H5 as written. Find the sentence of the source it contradicts (the review names it under R11). Read the follow-ups for any statement that changes or defends that sentence. Verdict, one of: "H5 contradicts the source and the source was not withdrawn"; "the source's later papers change the statement" (how); "no contradiction: different assumptions" (which). Show the assumptions of both sides, side by side.

### I6 [Haiku] Presentation

- **Repository:** SPECIAL-THEORY-OF-OBJECTIVITY.
- **Do:** count and list, with places, every use of "exact", "proved", "proof", "theorem", "new", "ours", "first" in `README.md` and `docs/*.md`. Say where the progress figure appears and quote the sentence that calls it hypothetical. List every place where the name of the theory is set beside Einstein's or relativity's. Change nothing.

## 13. Branch J: synthesis (coordinator)

### J1 Review of every report

For each report, before it is accepted:

1. The format is complete, and "Not checked" is filled or says "nothing".
2. Five findings chosen at random are opened at the place given: the file and line exist and say what the report says.
3. Every number that goes into J2 is opened at its place.
4. A report that states something without a place is sent back once, with the list of lines. A second failure: the task is given to a Sonnet agent, or done by the coordinator.
5. Where two reports disagree (A3 and E3 on the same claim, B4 and I2 on the same proposition), the coordinator reads the source and decides, and the decision is written in J2.

### J2 One table of findings

One row per finding kept: id, branch, repository, severity as decided, the statement in one sentence, the evidence, and what would close it. Sorted by severity, then by repository. Saved as `lab/audits/2026-12-09/FINDINGS.md`.

### J3 The referee report

Written as a referee writes to an editor, in English, at most four pages, saved as `lab/audits/2026-12-09/REPORT.md`:

1. What the programme claims, in five sentences.
2. What is well done.
3. Blockers, each with its evidence.
4. Major points.
5. Answers to the three questions at the top of this plan, each with the counts that support the answer: claims per independence level; statements per kind; seals with a deciding dataset named.
6. What a first paper could honestly state today.

A report to the author in Polish follows, with corrections first.

### J4 Decisions for the author

A list, each with the options and what each option costs, drawn from the findings. Known in advance:

- the frame question (C3's three answers);
- the form of the closure for Λ (I4);
- an outside timestamp for each seal (D3);
- the purge of removed files from git history (G4);
- the dessert patch queue (H1, H2);
- the projects without a hypothesis (H3);
- the imported statement in Objectivity (H4);
- the name and the progress figure of Objectivity (I6).

## 14. What the audit does not do

- It does not repair. Every repair is planned after J4.
- It does not judge whether the physics is right. It reports who checked what, what is new, and what is sealed.
- It does not touch dessert's repository, write to any project, or publish anything outside the lab's own audit folder.

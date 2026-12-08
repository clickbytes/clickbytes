# clickbytes

Research programmes, each in its own repository. Not peer reviewed. The section below is compiled automatically from every project's records.

## Domains

Every project belongs to one domain. Each domain has a status file with its projects, their state, open pull requests and issues, and the notes of whoever runs it. The overview is [STATUS.md](STATUS.md).

| Domain | Projects |
| --- | --- |
| [Fundamental physics](physics/STATUS.md) | SEED, dessert, AVED, THEORY-OF-OBJECTIVITY, time-matters, time-matters-paradox-studies, time-will-tell, mass-confusion, NICEIL |
| [Astrophysics and cosmic structure](astrophysics/STATUS.md) | quasars, GERG, BABE |
| [Origins of life and organised matter](origins/STATUS.md) | recurrent-abiogenesis, recurrent-abiogenesis-supplement, lifeform-wannabies, fate-of-carbon, half-life-3, half-life-3-demo, reasoning-trail, origins-of-organization, FORMULA-OF-LIFE |
| [Computation and relational formalisms](computation/STATUS.md) | NOVA, NOVA-X, MATTER |
| [Hardware and systems](systems/STATUS.md) | MOSAIC, SENSILICA, RELIVE, powershellx, UUL |
| [Documents and AI tooling](tooling/STATUS.md) | md-squared and the md2 forks |
| [Lab infrastructure](lab/STATUS.md) | research-boilerplate |

The assignment is [domains.json](domains.json); [scripts/status.py](scripts/status.py) writes the status files from it, from the findings below and from GitHub, and pins every submodule at the head of its project's default branch.

## The workspace

This repository is also the lab's workspace. Every project is a submodule at `<domain>/<repository>`, next to its domain's `STATUS.md`:

```text
lab-workspace/
├── STATUS.md  domains.json  index.json  findings/  scripts/
├── physics/        STATUS.md, SEED, dessert, AVED, THEORY-OF-OBJECTIVITY, time-matters, ...
├── astrophysics/   STATUS.md, quasars, GERG, BABE
├── origins/        STATUS.md, recurrent-abiogenesis, FORMULA-OF-LIFE, half-life-3, ...
├── computation/    STATUS.md, NOVA, NOVA-X, MATTER
├── systems/        STATUS.md, MOSAIC, SENSILICA, RELIVE, powershellx, UUL
├── tooling/        STATUS.md, md-squared and the md2 forks
└── lab/            STATUS.md, research-boilerplate
```

Fetch only what you need, and never recursively: several projects hold each other as submodules (THEORY-OF-OBJECTIVITY and time-matters hold one another), and a recursive update nests them.

```sh
git clone https://github.com/clickbytes/clickbytes lab && cd lab
git submodule update --init physics/SEED physics/dessert   # chosen projects
git submodule update --init                                # or all of them, one level, never --recursive
```

Anything else in the workspace folder (private repositories, data, drafts) is ignored by `.gitignore`. A local `workspace.local.json`, never committed, can list moves into that layout; `python scripts/workspace.py --apply` performs those it can and reports the folders that a running process still holds.

<!-- findings:start -->

<!-- Compiled by .github/workflows/compile.yml from every project's findings. Edits between the markers are overwritten. -->

## Most interesting findings

- A harmonic oscillator that reads its own Jacobi time with nominal energy (1 + eps) times its true energy, eps >= 0, undercounts each period by the fraction (2/pi) arctan(sqrt(eps)), while free motion undercounts by 1 - (1 + eps)^(-1/2) [D1-002](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-002).
- Across six lab projects, 504 parameters map onto the balance equation: 48 measured and 347 assumed, with 46 concerning production by existing material (β), of which 6 are measured [C-0004](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0004.md).
- Correcting one calibration point changed a polymer exchange forecast error from 0.3657 to 0.3625 log units, while the physical comparison remained unresolved [C-0005](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0005.md).
- For fixed sky positions, velocities and amplitudes observed without attenuation and with a state that does not change with emission time, the PPV image after convolution with point and line spread functions does not depend on the emitters' line-of-sight coordinates [C-0024](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0024.md).
- The claim that no chain and no body is marked as found on the Earth or beyond it is refuted [C-0078](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0078.md).
- Matter in the Hubble volume has ticked about 1.1e121 times since the Big Bang, with dark matter carrying 0.843 of the ticks, against a de Sitter count of 3.3e122 [C-0002](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0002.md).
- In a 166-equation physics corpus, 102 laws (61%) have exactly one dimensionless group versus 6 of 31 (19%) in a chemistry, biology and economics corpus, but the finding is withdrawn as stated because on 100 Feynman equations the unit-fixed share is 26%, below a 40% vocabulary null [F001](https://github.com/clickbytes/SEED/blob/HEAD/findings/F001-units-fix-most-physics-laws.md).
- Every finite Dudenhefner CM2 program and configuration translates effectively into a valid REL counter-source program and configuration preserving each transition and halting status, a theorem about abstract natural-number source semantics rather than unbounded physical JavaScript execution [C-0002](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0002.md).

| Finding | Project | Status | Novelty |
| --- | --- | --- | --- |
| [D1-002](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-002) An oscillator is a square-root clock | [HRCM: the relational time of matter](https://github.com/clickbytes/time-matters) | derived | new |
| [C-0002](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0002.md) Every Dudenhefner CM2 machine has an effective step-preserving translation into the REL counter source format | [REL (Relational Emergence Language)](https://github.com/clickbytes/NOVA) | derived | reformulation |
| [C-0004](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0004.md) Six lab projects define 504 parameters of the balance equation, of which 48 are measured and 347 assumed | [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE) | computed | new |
| [C-0005](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0005.md) Correcting one calibration point changed polymer exchange forecast error from 0.3657 to 0.3625 log units while the physical comparison remained unresolved | [Origins of Organization](https://github.com/clickbytes/origins-of-organization) | computed | new |
| [C-0024](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0024.md) Without attenuation and for a static state, the position-position-velocity image is the same for every depth of the emitters along the line of sight | [GERG: the Galactic Fingerprint](https://github.com/clickbytes/GERG) | derived | – |
| [C-0078](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0078.md) No chain and no body is marked as found on the Earth or beyond it (the second half of prediction R2 of the second iteration) | [Fate of Carbon](https://github.com/clickbytes/fate-of-carbon) | refuted | – |
| [C-0002](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0002.md) Matter in the Hubble volume has ticked about 1.1e121 times since the Big Bang, 84 percent of it dark, against a de Sitter count of 3.3e122 | [Mass Confusion](https://github.com/clickbytes/mass-confusion) | computed | reformulation |
| [C-0033](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0033.md) For H = J sigma1.sigma2 / 4 the singlet and the m=0 triplet have energies -3J/4 and J/4 and the same one-spin state I/2, and any single value is at least J/2 f… | [MATTER](https://github.com/clickbytes/MATTER) | derived | known |
| [C-0009](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0009.md) The central black hole of a galaxy grew from the remnant of one first-generation star | [BABE — Beyond Atoms, Before Everything](https://github.com/clickbytes/BABE) | refuted | – |
| [F001](https://github.com/clickbytes/SEED/blob/HEAD/findings/F001-units-fix-most-physics-laws.md) Units fix most physics laws — withdrawn | [SEED and FOUNDATION](https://github.com/clickbytes/SEED) | refuted | – |

## Projects

| Project | Version | Claims standing | Overturned | Last push | Read from |
| --- | --- | --- | --- | --- | --- |
| [BABE — Beyond Atoms, Before Everything](https://github.com/clickbytes/BABE) | 0.14.0 | 28 | 3 | 2026-12-07 | project |
| [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE) | 0.13.0 | 31 | 6 | 2026-12-07 | project |
| [GERG: the Galactic Fingerprint](https://github.com/clickbytes/GERG) | 0.30.0 | 78 | 0 | 2026-12-07 | project |
| [MATTER](https://github.com/clickbytes/MATTER) | 0.27.0 | 67 | 2 | 2026-12-07 | project |
| [MOSAIC](https://github.com/clickbytes/MOSAIC) | – | 8 | 0 | 2026-12-06 | summary |
| [NICEIL — Nuclear Interactions, Configurations, Emergence & Invariance Landscape](https://github.com/clickbytes/NICEIL) | 0.3.0 | 3 | 0 | 2026-12-06 | project |
| [REL (Relational Emergence Language)](https://github.com/clickbytes/NOVA) | 0.2.0 | 13 | 0 | 2026-12-06 | project |
| [NOVA-X](https://github.com/clickbytes/NOVA-X) | – | 12 | 0 | 2026-12-07 | summary |
| [RELIVE (Resilient Electronics Lifecycle, Initialization & Versioning Ecosystem)](https://github.com/clickbytes/RELIVE) | – | 12 | 0 | 2026-12-08 | summary |
| [SEED and FOUNDATION](https://github.com/clickbytes/SEED) | – | 11 | 1 | 2026-12-08 | summary |
| [SENSILICA](https://github.com/clickbytes/SENSILICA) | 0.32.0 | 55 | 1 | 2026-12-07 | project |
| [Objectivity: the General Theory of Objectivity](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY) | – | 11 | 0 | 2026-12-08 | summary |
| [UUL](https://github.com/clickbytes/UUL) | – | 0 | 0 | 2026-12-06 | summary |
| [DESSERT](https://github.com/clickbytes/dessert) | – | 10 | 2 | 2026-12-08 | summary |
| [Fate of Carbon](https://github.com/clickbytes/fate-of-carbon) | 0.2.0 | 76 | 3 | 2026-12-05 | project |
| [Half-Life 3](https://github.com/clickbytes/half-life-3) | 0.7.0 | 32 | 1 | 2026-12-05 | project |
| [half-life-3-demo](https://github.com/clickbytes/half-life-3-demo) | – | 11 | 0 | 2026-12-05 | summary |
| [Project LIFE](https://github.com/clickbytes/lifeform-wannabies) | 0.6.10 | 6 | 0 | 2026-12-05 | project |
| [Mass Confusion](https://github.com/clickbytes/mass-confusion) | 0.1.0 (in progress) | 12 | 0 | 2026-12-08 | project |
| [Origins of Organization](https://github.com/clickbytes/origins-of-organization) | 0.8.0 | 16 | 0 | 2026-12-05 | project |
| [powershellx](https://github.com/clickbytes/powershellx) | – | 1 | 0 | 2026-12-08 | summary |
| [From singularity to silence: are quasars the final stage of a black hole's life?](https://github.com/clickbytes/quasars) | – | 9 | 3 | 2026-12-07 | summary |
| [Reasoning Trail](https://github.com/clickbytes/reasoning-trail) | – | 8 | 0 | 2026-12-07 | summary |
| [Recurrent Abiogenesis on Earth](https://github.com/clickbytes/recurrent-abiogenesis) | 5.208 | 106 | 0 | 2026-12-06 | project |
| [LIFE · What persists when a photogranule breaks?](https://github.com/clickbytes/recurrent-abiogenesis-supplement) | v0.2 | 3 | 0 | 2026-12-04 | project |
| [HRCM: the relational time of matter](https://github.com/clickbytes/time-matters) | 0.10.66 | 246 | 2 | 2026-12-08 | project |
| [Time Matters Paradox Studies](https://github.com/clickbytes/time-matters-paradox-studies) | 0.2.0 | 6 | 0 | 2026-12-04 | project |
| [Time Will Tell](https://github.com/clickbytes/time-will-tell) | 0.1.0 (in progress) | 0 | 0 | 2026-12-08 | project |

### [BABE — Beyond Atoms, Before Everything](https://github.com/clickbytes/BABE)

> BABE has two parts, both adopted by D-0006. **The instrument.** BABE investigates whether local, conservation-constrained transformations of weighted matter populations can describe the evolution of matter across elementary, nuclear, atomic, chemical, thermodynamic, stellar and gravitational regimes, with observables that converge under numerical refinement. **The idea it is built to test.** The author proposes a primordial field holding only subatomic matter, with no atoms, out of which matter formed as it cooled (C-0011). The field was large enough that matter gathered at many places independently, and the first stars that formed there seeded the galaxies (C-0007, C-0008), with matter cyc…

- **Last decision** (I-0014, 2026-12-07 · cut neutral): No claim on the hypothesis changes.
- [C-0009](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0009.md) · refuted · The central black hole of a galaxy grew from the remnant of one first-generation star
- [C-0015](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0015.md) · refuted · The observed expansion is motion of matter away from a local centre, not expansion of space
- [C-0031](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0031.md) · computed · A five-term liquid-drop formula fitted to the AME2020 binding energies has an RMS residual of 3.3 MeV, leaves shell structure, and is below 1 percent of B only above A of about 60
- [C-0016](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0016.md) · refuted · The redshift of distant galaxies has a cause other than recession
- [C-0025](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0025.md) · computed · A cold, pressureless, uniform sphere shows no stable size-dependent fragmentation under gravity alone
- **Overturned:** [C-0009](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0009.md) The central black hole of a galaxy grew from the remnant of one first-generation star; [C-0015](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0015.md) The observed expansion is motion of matter away from a local centre, not expansion of space; [C-0016](https://github.com/clickbytes/BABE/blob/HEAD/claims/C-0016.md) The redshift of distant galaxies has a cause other than recession

### [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE)

> Organised material of every kind the lab's projects study, from one-carbon compounds to lineages, obeys one balance: what is present at each organisation rung and age is what was supplied fresh, what arrived already old, and what existing material made, less what was lost (C-0001). The origin of a self-maintaining organisation is the crossing, on some rung and in a setting closed to influx, of the threshold R = r·q·τ above one, where r is the rate at which existing units make new ones, q the fidelity with which they keep their state, and τ their lifetime (C-0002, D-0002). Below the threshold a pattern lasts only as long as it is supplied; above it, it keeps itself. How probably a setting ho…

- **Last decision** (I-0013, 2026-12-07 · cut against): By the rule fixed before the run, D-0013: the origin term of D-0012 is **not** extended to settings with exchange or with influx, and the mean-field grid of coupled chains is not adopted.
- [C-0004](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0004.md) · computed · Six lab projects define 504 parameters of the balance equation, of which 48 are measured and 347 assumed
- [C-0006](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0006.md) · computed · Discretised on the lab's axes, the balance equation has 3636 parameters; the projects' own identifiability limits reduce it to 243, a rung model to 217, of which 6 decide the origin question
- [C-0036](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0036.md) · computed · With exchange and influx, the grid of coupled chains predicts the share of sites keeping a unit within 0.019 in all twenty cases, one-sidedly high
- [C-0037](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0037.md) · computed · The same prediction fails site by site: in every configuration, including influx without exchange, a bin of at least 200 sites is off by more than 0.05, up to 0.087
- [C-0016](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0016.md) · computed · Under closure for its 20-million-year water age, Desulforudis should carry 6,000 to 60,000 core changes between Siberia and South Africa; 30 are observed
- **Overturned:** [C-0012](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0012.md) With saturation in the fitted model the bias goes but the threshold stays blurred: R 0.9 and 1.1 are placed on the corr…; [C-0013](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0013.md) A window of up to 24 lifetimes after the drive cut does not separate R 0.9 from 1.1: the correct side of one plateaus a…; [C-0017](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0017.md) A set of kinds that make each other can cross the threshold when no kind does alone: the threshold is the spectral radi…; [C-0021](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0021.md) Halving measurement noise lets the drive-cut measurements separate R 0.9 from 1.1: at 5 percent noise 83 and 80 percent…; [C-0022](https://github.com/clickbytes/FORMULA-OF-LIFE/blob/HEAD/claims/C-0022.md) More readings after the drive cut do not help: at 2 percent noise 64 readings separate R 0.9 from 1.1 worse than 10

### [GERG: the Galactic Fingerprint](https://github.com/clickbytes/GERG)

> GERG (Galactic Environment Reconstruction Gauge) asks how much of the spatial, chemical, dynamical and temporal state of matter in another galaxy can be recovered from the light that reaches us, and by which methods. It proposes no answer in advance. The first galaxy is M31; the first yardstick is the neighbourhood of the Sun of radius 500 light-years (SOL-500), with the radius as a parameter. The programme follows five lines of inquiry. Each is a question, not a prediction; each may be taken up, narrowed or dropped without changing the aim. - **H1.** Does combining kinematics, photometry, spectra and extinction recover more than the Doppler shift alone, and for which observables? - **H2.**…

- **Last decision** (I-0030, 2026-12-07 · cut neutral): 1.
- [C-0024](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0024.md) · derived · Without attenuation and for a static state, the position-position-velocity image is the same for every depth of the emitters along the line of sight
- [C-0025](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0025.md) · derived · A quantity whose logarithm changes at most at the rate 1 over tau changes by at most exp(Delta t over tau) minus 1, in relative terms, between epochs Delta t apart
- [C-0077](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0077.md) · computed · On a synthetic galaxy of four features with the Sun's place as reference, an observer who knows the inclination keeps the rank correlation of true and observed similarity of regions at 1.000 under in…
- [C-0005](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0005.md) · computed · In the toy line of sight with no dust, no model reports information on depth: the posterior over the eight depth cells equals the uniform prior in every one of 200 noise realisations
- [C-0006](https://github.com/clickbytes/GERG/blob/HEAD/claims/C-0006.md) · computed · In the toy line of sight with a known dust screen of optical depth 1, the H-alpha line alone does not tell gas in front of the screen from gas behind it, at peak signal to noise 20

### [MATTER](https://github.com/clickbytes/MATTER)

> The formulation is loose on purpose (D-0002). It gives the programme a direction, and the iterations are meant to narrow it; it is not yet a prediction with a threshold. 1. **Relations in context.** What is known about a system can be written as relations between things together with their context: the conditions under which each relation holds, its units and frame, how it is known and from where, and whether a value is unknown, absent, inapplicable or contradictory. 2. **One small core.** Such descriptions can be stored and transformed by one small, fixed relational core that has no operation made for a particular domain, with every piece of work done outside the core shown and counted. 3.…

- **Last decision** (I-0027, 2026-12-07 · cut against): **A result against the direction as formulated, on three cases, and the author's to weigh.** Criterion 4 says that when every tested case is done as well by an existing method with nothing gained in what is made explicit, the direction is…
- [C-0033](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0033.md) · derived · For H = J sigma1.sigma2 / 4 the singlet and the m=0 triplet have energies -3J/4 and J/4 and the same one-spin state I/2, and any single value is at least J/2 from the energy of one of them
- [C-0013](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0013.md) · checked · Natural numbers carried as chains of entities are added, multiplied, tested for equality and ordered by loops of the core's own instructions, exactly, for every pair in 0..12 whose entities fit in 32…
- [C-0014](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0014.md) · checked · Integers as differences of naturals and positive rationals as pairs of naturals are added, multiplied and compared exactly by the core, unreduced, in every case of a small domain whose entities fit,…
- [C-0031](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0031.md) · derived · The routines of 0.6.0 need x + y + xy entities for a product of x and y and 2x + y for a sum, so a product fits in the 32 entities of the core exactly when (x + 1)(y + 1) is at most 33, and 77 of the…
- [C-0032](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0032.md) · derived · The 31 ordered tuples of arity 0 to 4 over two identities, with the two identities, need 33 entities, one more than the 32 of the core, so no encoding that spends one entity on each tuple and one on…
- **Overturned:** [C-0049](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0049.md) The capacity that limits the hydrogen runs on the core is the absence of deallocation as much as the encoding of a numb…; [C-0053](https://github.com/clickbytes/MATTER/blob/HEAD/claims/C-0053.md) On the pinned core, rewriting the one addend chain as well as the accumulator counts the orbitals through level 24 in 2…

### [MOSAIC](https://github.com/clickbytes/MOSAIC)

> The project proposes to determine which partition of computational functions into physical and logical modules gives the best feasible tradeoffs under given workloads, resource limits and technology envelopes. It proposes that boundary economics is workload and technology dependent (H-0001), that separating logical from physical granularity may improve feasible frontiers (H-0002), and that joint placement/representation selection may outperform independent choices after search and migration costs (H-0003). The charter marks all three hypotheses unconfirmed.

- [M00, M01](https://github.com/clickbytes/MOSAIC/blob/HEAD/README.md) · supported · Initial CI controls passed 2 of 8 gates
- [E-0001](https://github.com/clickbytes/MOSAIC/blob/HEAD/README.md) · reported · First frozen experiment is a synthetic exact partition oracle, not hardware evidence
- [M02](https://github.com/clickbytes/MOSAIC/blob/HEAD/ROADMAP.md) · open · Dimensional cost model is next and is prerequisite for chiplet economics
- [H-0001](https://github.com/clickbytes/MOSAIC/blob/HEAD/CHARTER.md) · open · Boundary economics is proposed to be workload and technology dependent
- [H-0002](https://github.com/clickbytes/MOSAIC/blob/HEAD/CHARTER.md) · open · Separating logical from physical granularity may improve feasible frontiers
- *This entry is a machine summary of the repository, not computed from records.*

### [NICEIL — Nuclear Interactions, Configurations, Emergence & Invariance Landscape](https://github.com/clickbytes/NICEIL)

- **Last decision** (I-0003, 2026-12-06 · cut neutral): Close Q-0006 as answered for the currently archived FRDM2012/HFB-24 source set: extensive descriptive coverage exists, but an independent predictive test is not established without auditable exact fit membership.
- [C-0003](https://github.com/clickbytes/NICEIL/blob/HEAD/claims/C-0003.md) · computed · The analytic Gaussian controls are empirically distinguishable using second-moment diagnostics in the exploratory pilot
- [C-0001](https://github.com/clickbytes/NICEIL/blob/HEAD/claims/C-0001.md) · computed · Example: the Monte Carlo estimator returns 3.14700 for pi at 100,000 draws with the fixed seed

### [REL (Relational Emergence Language)](https://github.com/clickbytes/NOVA)

> The candidate hypothesis is that one small, fixed REL core, with the same domain-independent semantics across a preregistered pilot, can represent and execute selected models from at least three domain families while preserving their specified outputs and declared invariants against independent references, without adding problem-specific core primitives during the pilot. The pilot is limited to five preregistered examples per family. It does not claim that every model is representable, that a shorter representation runs faster, that REL makes new physical predictions, or that REL resolves P versus NP. Transfer, fidelity, and compactness are separate sub-hypotheses in C-0004, C-0005, and C-0…

- **Last decision** (I-0008, 2026-12-06 · cut neutral): D-0005 accepts ASM-002 as a bounded empirical conformance result.
- [C-0002](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0002.md) · derived · Every Dudenhefner CM2 machine has an effective step-preserving translation into the REL counter source format
- [C-0010](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0010.md) · checked · C17 and x86-64 Assembly REL steps matched across the ASM-002 20,000-program campaign
- [C-0011](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0011.md) · checked · The ASM-002 linked-entity addition test yielded 207 successes and 49 explicit capacity errors
- [C-0012](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0012.md) · checked · The ASM-002 unary, conditional, CM2, and directed reachability workloads matched independent oracles
- [C-0013](https://github.com/clickbytes/NOVA/blob/HEAD/claims/C-0013.md) · checked · ASM-002 collected 500 benchmark measurements per workload with separate execution and setup costs

### [NOVA-X](https://github.com/clickbytes/NOVA-X)

> NOVA-X proposes observable-directed relational computation and a measurable, sound mechanism for goal-conditioned computation, adaptive representation, incremental updates and hardware execution, to reduce the work required for a specified result. It asks whether one bounded execution contract can discover, select, verify and maintain cheaper representations across computational domains. Exact persistent reduction is sufficient if Q=q∘R and R∘T_a=U_a∘R for all admitted states and inputs; approximate reductions require explicit full-horizon error contracts, numerical assumptions and monitoring.

- [X10](https://github.com/clickbytes/NOVA-X/blob/HEAD/STATUS.md) · supported · Frozen 24-category pilot holds soundness but misses coverage, parity and specialisation targets
- [X08](https://github.com/clickbytes/NOVA-X/blob/HEAD/STATUS.md) · supported · Strict six-opcode RTL matches the C reference and passes formal properties
- [X09](https://github.com/clickbytes/NOVA-X/blob/HEAD/STATUS.md) · supported · Gather-reduce engine is bit-exact and uses fewer cycles, but the gain is mostly removed instruction fetch
- [X11](https://github.com/clickbytes/NOVA-X/blob/HEAD/STATUS.md) · supported · Sky130hd synthesis estimate puts the engine at about a quarter of PicoRV32 fast area, without signoff
- [X06](https://github.com/clickbytes/NOVA-X/blob/HEAD/STATUS.md) · supported · Certified support truncation saves work on a linear stencil but is dominated by a cached Green kernel on repeated queries
- *This entry is a machine summary of the repository, not computed from records.*

### [RELIVE (Resilient Electronics Lifecycle, Initialization & Versioning Ecosystem)](https://github.com/clickbytes/RELIVE)

> The first product candidate is an optional, motherboard-resident maintenance path for the motherboard's own BIOS/UEFI: identify the exact platform, discover or import a compatible authorized package, obtain owner approval, stage it through a supported platform update engine, and verify activation across a reboot with a documented independent recovery path. No OS, mandatory network or arbitrary SPI writes. For a subset of consumer PC components exposing supported pre-boot update mechanisms, a motherboard-resident UEFI maintenance coordinator can discover compatible firmware, verify and stage owner-approved updates, and preserve normal offline boot without modifying the operating-system kerne…

- [A-31, A-32, A-37, A-38](https://github.com/clickbytes/RELIVE/blob/HEAD/README.md) · supported · Debian 13.8 boots offline two of two times, including after the RELIVE inventory
- [A-66, A-80](https://github.com/clickbytes/RELIVE/blob/HEAD/README.md) · supported · Windows 11 boots offline six of six times and two of two times after inventory
- [A-01 to A-10, A-34, A-35](https://github.com/clickbytes/RELIVE/blob/HEAD/README.md) · supported · ReliveInventory 0.3.0 reads PCI, SMBIOS, FMP and ESRT, with A-04 still unrun
- [T1, T2](https://github.com/clickbytes/RELIVE/blob/HEAD/README.md) · supported · The emulated twin matches the recorded Windows SMBIOS, ESRT and FMP view
- [H3](https://github.com/clickbytes/RELIVE/blob/HEAD/README.md) · supported · One Windows-side snapshot records the owner's PC and four ESRT entries
- *This entry is a machine summary of the repository, not computed from records.*

### [SEED and FOUNDATION](https://github.com/clickbytes/SEED)

> Behind the measured constants of physics there may be a short list of inputs, the SEED, with observables O_k = F_k(λ; K) from one decoder and one parameter λ. Below it there may be one condition on the Higgs field at the Planck scale, the FOUNDATION, λ_H(M_Pl) = 0 and β_λ(M_Pl) = 0, which removes one input and ties the Higgs mass to the top mass.

- [F001](https://github.com/clickbytes/SEED/blob/HEAD/findings/F001-units-fix-most-physics-laws.md) · refuted · Units fix most physics laws — withdrawn
- [iteration 118](https://github.com/clickbytes/SEED/blob/HEAD/README.md) · supported · The three gauge couplings miss a common point by 77σ in the Standard Model alone
- [F003](https://github.com/clickbytes/SEED/blob/HEAD/findings/F003-no-short-formula-for-codata-ratios.md) · supported · No short formula reproduces the precise CODATA mass ratios
- [F005](https://github.com/clickbytes/SEED/blob/HEAD/findings/F005-laws-are-compressible-by-shared-pieces.md) · supported · Laws of an independent corpus are compressible by a small dictionary of shared pieces, within source
- [F008](https://github.com/clickbytes/SEED/blob/HEAD/findings/F008-pi-is-geometry-cycle-or-normalisation.md) · supported · The π in formulas is a sphere or circle, a cycle, or a Gaussian normalisation
- **Overturned:** [F001](https://github.com/clickbytes/SEED/blob/HEAD/findings/F001-units-fix-most-physics-laws.md) Units fix most physics laws — withdrawn
- *This entry is a machine summary of the repository, not computed from records.*

### [SENSILICA](https://github.com/clickbytes/SENSILICA)

> SENSILICA investigates whether systematic, hierarchical hardware-software co-design can discover a manufacturable, non-dominated sensory computing architecture for audio, vision and tactile sensing at matched task quality, latency and safety. CPU, DSP, miniGPU, NPU, event-driven, neuromorphic, fixed-function, near-memory, mixed-signal and hybrid designs compete; no architecture is predetermined. Temporal redundancy, local state, prediction and selective activation are candidate mechanisms, not mandatory features. The primary comparison is against strong optimized references on a declared workload envelope, including data movement and full-system energy.

- **Last decision** (I-0032, 2026-12-07 · cut neutral): C-0056 recorded as computed.
- [C-0010](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0010.md) · refuted · On three synthetic streams no delta operator lowers the worst-case step below the dense one
- [C-0056](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0056.md) · computed · Under the assumed 45 nm model thresholded delta uses less modelled energy than dense on three of five scenarios and more on noisy audio; the sign follows the MAC-to-memory energy ratio
- [C-0009](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0009.md) · computed · Thresholded delta cuts counted MACs 14 to 27 times and bytes 3 to 5 times on three synthetic sensory streams, and loses rare events on touch
- [C-0011](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0011.md) · computed · Exact delta cuts counted MACs 13 to 500 times on noise-free synthetic streams but only 1.5 times at 0.8 LSB of sensor noise
- [C-0012](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0012.md) · computed · Dense with int4 weights moves as few bytes as exact delta on synthetic audio and touch streams
- **Overturned:** [C-0010](https://github.com/clickbytes/SENSILICA/blob/HEAD/claims/C-0010.md) On three synthetic streams no delta operator lowers the worst-case step below the dense one

### [Objectivity: the General Theory of Objectivity](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY)

> The repository presents the project as a proposal, not a confirmed theory, and proposes that a statement about the world is objective exactly when it stays the same under every admissible change of description at once, applied to five changes: coordinates, units, the reference clock, the labelling of a history, and the renormalisation scale. It proposes that an objective theory contains no absolute structure except the causal class, with general relativity as the sector in which changes 2 to 5 are frozen. It departs from general relativity in one observable, a composition-dependent drift of v/Λ_QCD ("O6"), and leaves the form of the closure for Λ open (O5).

- [E7](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/HEAD/README.md) · supported · General relativity is the frozen sector of objectivity
- [E1, E1b, E1c](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/HEAD/README.md) · supported · Only dimensionless ratios are objective under a common change of units
- [S3, E2](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/HEAD/README.md) · supported · Free fall follows a = −c²∇ln m, with a universal mass field acting as a metric change
- [P1, P2, E3](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/HEAD/README.md) · supported · Proper time is accumulated scale breaking
- [E6, E6b, E6c, E6d](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/HEAD/README.md) · supported · A bound clock reads its whole mass, binding included
- *This entry is a machine summary of the repository, not computed from records.*

### [UUL](https://github.com/clickbytes/UUL)

> No repository files were included in the prompt, so no project proposal can be stated from the repository text.

- *This entry is a machine summary of the repository, not computed from records.*

### [DESSERT](https://github.com/clickbytes/dessert)

> The project proposes to write 'the desert is empty' as one number, |D| < B with B = 0.0019 in λ(M_Pl) = λ_SM(M_Pl) + D, and to test it by using the top-quark mass as a meter for D when λ(M_Pl) = 0. It continues SEED's FOUNDATION conditions F1 (λ(M_Pl) = 0) and F2 (β_λ(M_Pl) = 0) and studies what can and cannot be tested about the empty desert.

- [P4](https://github.com/clickbytes/dessert/blob/HEAD/README.md) · refuted · The simplest Higgs-tied dark-matter filler is ruled out
- [P12](https://github.com/clickbytes/dessert/blob/HEAD/README.md) · refuted · The GAMBIT comparison fails its scale gate and validates nothing
- [P7](https://github.com/clickbytes/dessert/blob/HEAD/README.md) · supported · The top mass reads D about +0.010, roughly five budgets from an empty desert
- [P9](https://github.com/clickbytes/dessert/blob/HEAD/README.md) · supported · The second FOUNDATION condition adds nothing and does not fix the resident's parameters
- [P10](https://github.com/clickbytes/dessert/blob/HEAD/README.md) · supported · SMASH can fill the meter, but the data do not select it
- **Overturned:** [P4](https://github.com/clickbytes/dessert/blob/HEAD/README.md) The simplest Higgs-tied dark-matter filler is ruled out; [P12](https://github.com/clickbytes/dessert/blob/HEAD/README.md) The GAMBIT comparison fails its scale gate and validates nothing
- *This entry is a machine summary of the repository, not computed from records.*

### [Fate of Carbon](https://github.com/clickbytes/fate-of-carbon)

> Life may still be arising on the Earth. This is the hypothesis of the parent project, *Recurrent Abiogenesis on Earth*, which states it of heredity: systems that copy themselves with heritable variation continue to form from matter that was not part of an existing lineage. This repository holds the same hypothesis and no other. It is held loosely. What can be noticed now are materials at stages on the way. The whole may never be observed, because it is a matter of chance and no laboratory holds the setting it needs. It may have been easier early, which does not exclude that it still happens. What this repository does is follow carbon along the road, atom by atom: from the compounds of a sin…

- **Last decision** (I-0002, 2026-12-04 · cut neutral): Q-0009 is answered at the level of its reading, as its own text allows.
- [C-0078](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0078.md) · refuted · No chain and no body is marked as found on the Earth or beyond it (the second half of prediction R2 of the second iteration)
- [C-0010](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0010.md) · computed · In the two coprecipitates richest in carbon, about a third of the iron is new after five weeks at the highest dose, and diffraction still finds 85 and 94 percent ferrihydrite
- [C-0011](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0011.md) · computed · A second method puts a third to a half of the iron-57 of the carbon-rich coprecipitates in lepidocrocite-like sites, where diffraction finds almost no lepidocrocite
- [C-0021](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0021.md) · refuted · The size of the lake particles after a binder of calcium and iron does not depend on the binder's concentration (a prediction of the first iteration)
- [C-0022](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0022.md) · refuted · In iron solids with organic matter the exchange of iron does not fall in step with what is kept: at the highest carbon per iron it is at least half of what it is at the lowest (a prediction of the fi…
- **Overturned:** [C-0021](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0021.md) The size of the lake particles after a binder of calcium and iron does not depend on the binder's concentration (a pred…; [C-0022](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0022.md) In iron solids with organic matter the exchange of iron does not fall in step with what is kept: at the highest carbon…; [C-0078](https://github.com/clickbytes/fate-of-carbon/blob/HEAD/claims/C-0078.md) No chain and no body is marked as found on the Earth or beyond it (the second half of prediction R2 of the second itera…

### [Half-Life 3](https://github.com/clickbytes/half-life-3)

- **Last decision** (I-0007, 2026-12-05 · cut against): Lenses are lab data keyed by census class; the public site reads them at this version (half-life-3-demo issue 26).
- [C-0033](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0033.md) · computed · Lenses other than radiocarbon reach few census classes: two natural structures have two independent lenses at abstract level, nine have any
- [C-0028](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0028.md) · computed · Of the proposed studies, only two inform models of nature at an acceptable cost; the rest test methods, because their material is made in the laboratory or by life
- [C-0029](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0029.md) · computed · A radiocarbon profile across a structure tells layered growth from replacement only for structures about a millimetre thick and layered since before about 1990, given an independent reservoir offset
- [C-0030](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0030.md) · computed · The count of the lab's cases on the ladder cannot show whether the middle in nature is empty: no case could enter that cell as measured and not met
- [C-0031](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0031.md) · computed · Of 97 classes of natural carbon-based structures, the radiocarbon of the structure itself is measured in six, and an offset from the structure's own source pool is read in three
- **Overturned:** [C-0012](https://github.com/clickbytes/half-life-3/blob/HEAD/claims/C-0012.md) S04 Bright structure in rewetted soil crust: the crust's organic carbon is measured, the structure is not

### [half-life-3-demo](https://github.com/clickbytes/half-life-3-demo)

> The project proposes a popular-science, interactive view of the clickbytes lab's radiocarbon axis: the ¹⁴C of the carbon in carbon-based structures, how old it is, where it came from, how little has been measured, and where to look next. Every number on the page is to come from a lab table at a pinned tag, and the bomb-pulse curve is a labelled schematic.

- [F-01](https://github.com/clickbytes/half-life-3-demo/blob/HEAD/ROADMAP.md) · supported · The lens data are thin
- [F-02](https://github.com/clickbytes/half-life-3-demo/blob/HEAD/ROADMAP.md) · supported · No marker separates any recorded twin pair after cleaning
- [F-03](https://github.com/clickbytes/half-life-3-demo/blob/HEAD/ROADMAP.md) · open · The molecular-complexity hypothesis is a debated proposal, not a matrix column
- [F-04](https://github.com/clickbytes/half-life-3-demo/blob/HEAD/ROADMAP.md) · reported · The Lost City case file keeps a radiocarbon-separation panel for pairs 5–8
- [D-0004](https://github.com/clickbytes/half-life-3-demo/blob/HEAD/ROADMAP.md) · reported · The road of precursors follows fate-of-carbon D-0004
- *This entry is a machine summary of the repository, not computed from records.*

### [Project LIFE](https://github.com/clickbytes/lifeform-wannabies)

- **Last decision** (D-0003, –): Natural microgels are kept as a test bed.
- [OC-0001-R](https://github.com/clickbytes/lifeform-wannabies/blob/HEAD/cards/OC-0001.md) · checked · A bright structure appears in rewetted soil crust where the dry panel shows none: the card closed as no record
- [OC-0002-R](https://github.com/clickbytes/lifeform-wannabies/blob/HEAD/cards/OC-0002.md) · computed · One aggregate becomes two in a display film, and the film is the only record of the moment between: the card closed as does not distinguish
- [OC-0003-R](https://github.com/clickbytes/lifeform-wannabies/blob/HEAD/cards/OC-0003.md) · checked · Three FR2 windows exceed a null whose four parameters nobody measured: the card closed as no record
- [OC-0002](https://github.com/clickbytes/lifeform-wannabies/blob/HEAD/cards/OC-0002.md) · open · One aggregate becomes two in a display film, and the film is the only record of the moment between
- [OC-0001](https://github.com/clickbytes/lifeform-wannabies/blob/HEAD/cards/OC-0001.md) · open · A bright structure appears in rewetted soil crust where the dry panel shows none

### [Mass Confusion](https://github.com/clickbytes/mass-confusion)

> Within general relativity the rate of clocks can be assigned to matter, and that assignment is a convention for as long as every kind of matter shares one scale (C-0001, taken from the sibling project time-matters). It becomes a physical claim only where two kinds of matter carry different scales. **Mass Confusion asks whether any standing paradox of physics is such a case**, that is, whether the paradox goes away once one kind of matter is allowed a scale of its own relative to another: 1. the electron relative to the proton and to gravity in the epoch of recombination (the Hubble tension); 2. dark matter relative to ordinary matter (the dark-matter problem); 3. a neutron in a beam relativ…

- [C-0002](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0002.md) · computed · Matter in the Hubble volume has ticked about 1.1e121 times since the Big Bang, 84 percent of it dark, against a de Sitter count of 3.3e122
- [C-0004](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0004.md) · computed · In the radial acceleration relation, ordinary and dark matter contribute equally at (ln 2)² g† = 5.8e-11 m/s², a surface density of about 137 solar masses per square parsec at g†
- [C-0007](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0007.md) · computed · Under a pure cosmological constant the CMB cools below a black hole's Hawking temperature after 309 Gyr for one solar mass and 770 Gyr for the heaviest possible quasar hole
- [C-0003](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0003.md) · computed · A three-energy model of a cold sphere, with no fitted parameter, peaks at Jupiter's size and collapses near the Chandrasekhar mass
- [C-0009](https://github.com/clickbytes/mass-confusion/blob/HEAD/claims/C-0009.md) · computed · The dark-energy scale of 2.24 meV misses v²/M_Pl by a factor 451, or 90 with the reduced Planck mass: no relation between the Higgs scale and Λ by numerology

### [Origins of Organization](https://github.com/clickbytes/origins-of-organization)

> Adopted by D-0007 (4 December 2026), in part; revised on review before release (5 December 2026). Natural compartments such as microgels, vesicles, coacervates and mineral pores can hold many chemical species at once; whether these interact as networks is part of H1. Two senses of a new start are kept apart, in the words of the shared vocabulary (D-0006): - **Sense A**: `new:to-nature` with non-biological `origin:provenance`, that is, nothing in the system was made by a living thing. - **Sense B**: `new:unit-from-existing`, "a new unit of propagation formed from pre-existing, possibly biological, material". (`new:unit-from-existing` is a sense of *new*, not of *origin*.) A result in sense B…

- **Last decision** (I-0008, 2026-12-04 · cut neutral): D-0007, `formulation: changed`.
- [C-0005](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0005.md) · computed · Correcting one calibration point changed polymer exchange forecast error from 0.3657 to 0.3625 log units while the physical comparison remained unresolved
- [C-0011](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0011.md) · computed · Retrospective Frantz–Granick Figure 4 audit leaves the fixed forecast incompletely testable
- [C-0013](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0013.md) · computed · Capacity gives the largest retention change in a fixed synthetic fresh-A sensitivity grid
- [C-0001](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0001.md) · computed · Depth alignment changes product yield at fixed depth-averaged inputs
- [C-0002](https://github.com/clickbytes/origins-of-organization/blob/HEAD/claims/C-0002.md) · computed · Log-linear interpolation beat the uniform reference for 25 of 28 chamber solutes and the normalization-only reference for 20 in a post hoc comparison

### [powershellx](https://github.com/clickbytes/powershellx)

> powershellx is the reference implementation of research track R6 (the shell and the management surface) of the Windows AOT working paper. R6 proposes that a developer edition let the default shell be chosen at setup, keep Windows PowerShell 5.1 as a compatibility package, and expose a shell-neutral typed schema of management operations (mgmt.*) from which commands and language bindings are generated. Every statement is treated as a hypothesis until a tool in the repository measures it on Windows 10 IoT Enterprise LTSC 2021.

- [F-01](https://github.com/clickbytes/powershellx/blob/HEAD/README.md) · reported · No R6 tool has been built or measured yet
- *This entry is a machine summary of the repository, not computed from records.*

### [From singularity to silence: are quasars the final stage of a black hole's life?](https://github.com/clickbytes/quasars)

> The project proposes to test whether the quasar is the final stage of a black hole's life by separating three readings of "final": end of existence, last luminous stage, and end of the growth phase. It registers predictions and kill conditions before testing and assembles a catalogue of black holes and quasars with provenance for every mass. It also registers H_C (relighting by a disrupted star or return from inside the horizon) and H_D (an inverse singularity or white hole) as research directions.

- [R1](https://github.com/clickbytes/quasars/blob/HEAD/README.md) · refuted · R1, the quasar phase as the end of a black hole's existence, is excluded by constants.
- [H_A, R2](https://github.com/clickbytes/quasars/blob/HEAD/README.md) · refuted · R2, the claim that the hole stays dark for ever after the quasar phase, is excluded as stated.
- [H_C2](https://github.com/clickbytes/quasars/blob/HEAD/README.md) · refuted · H_C2, matter returning from inside the horizon as a bounce, is excluded as quasar fuel by timescale in the Planck-star version.
- [H_B, R3](https://github.com/clickbytes/quasars/blob/HEAD/README.md) · supported · R3, the quasar as a phase set by fuel, is supported at abstract level.
- [F-05](https://github.com/clickbytes/quasars/blob/HEAD/README.md) · supported · SDSS-RM reverberation quasars sit at a median log(L/L_Edd) of -1.05.
- **Overturned:** [R1](https://github.com/clickbytes/quasars/blob/HEAD/README.md) R1, the quasar phase as the end of a black hole's existence, is excluded by constants.; [H_A, R2](https://github.com/clickbytes/quasars/blob/HEAD/README.md) R2, the claim that the hole stays dark for ever after the quasar phase, is excluded as stated.; [H_C2](https://github.com/clickbytes/quasars/blob/HEAD/README.md) H_C2, matter returning from inside the horizon as a bounce, is excluded as quasar fuel by timescale in the Planck-star…
- *This entry is a machine summary of the repository, not computed from records.*

### [Reasoning Trail](https://github.com/clickbytes/reasoning-trail)

> The project asks whether we have more signatures of the origin of life than we thought, especially around the stars within about 500 light-years. It presents an interactive map of how that question was reasoned about, explicitly as a trail of reasoning rather than evidence. It states that nothing in it is a detection of life or of its origin, and that it is unpublished and not peer reviewed.

- [F-01](https://github.com/clickbytes/reasoning-trail/blob/HEAD/README.md) · reported · 31 planets are compared with flare and quiescent NUV thresholds
- [F-02](https://github.com/clickbytes/reasoning-trail/blob/HEAD/README.md) · reported · Flare detector sensitivity is shown from injected artificial flares
- [F-03](https://github.com/clickbytes/reasoning-trail/blob/HEAD/README.md) · reported · The reasoning graph has 50 nodes and 25 cross-links
- [F-04](https://github.com/clickbytes/reasoning-trail/blob/HEAD/README.md) · reported · Per-planet provenance records measured, partial, model and missing values
- [F-05](https://github.com/clickbytes/reasoning-trail/blob/HEAD/README.md) · reported · The balance equation's parameter count fell from 3636 to 217, with 6 deciding the origin question
- *This entry is a machine summary of the repository, not computed from records.*

### [Recurrent Abiogenesis on Earth](https://github.com/clickbytes/recurrent-abiogenesis)

> Is life still arising on Earth, and did it ever stop? The question is posed as a bound on an origination rate rather than as a verdict. No independent origin has been observed, no rate of origin measured and no bound set.

- **Last decision** (D-0046, –): The controlled vocabulary of likeness in recurrent-abiogenesis docs/VOCABULARY.md defines, for this repository, the six causes of likeness, the nine dimensions of comparison, the terms listed there and the senses of the general words.
- [9.1](https://github.com/clickbytes/recurrent-abiogenesis/blob/HEAD/claims/clue-09.01.md) · open · Parakaryon myojinensis: one cell, collected from a worm at 1,240 m depth and studied by electron microscopy.
- [3.3](https://github.com/clickbytes/recurrent-abiogenesis/blob/HEAD/claims/clue-03.03.md) · reported · Obelisks are RNAs of about 1 kb whose sequencing reads assemble into circles (a circular assembly does not by itself show a covalently closed molecule, and their discoverers write "apparently circula…
- [4.3](https://github.com/clickbytes/recurrent-abiogenesis/blob/HEAD/claims/clue-04.03.md) · reported · Bacterial DNA polymerases and primases are not homologous to those of archaea and eukaryotes.
- [6.6](https://github.com/clickbytes/recurrent-abiogenesis/blob/HEAD/claims/clue-06.06.md) · open · Corrected in version 5.31 against the full text, which this source makes open.
- [10.1](https://github.com/clickbytes/recurrent-abiogenesis/blob/HEAD/claims/clue-10.01.md) · reported · The author of the proposal that viroids are relics of an RNA world later found no unequivocal evidence of ancient origin and suggested that they may have evolved de novo more recently.

### [LIFE · What persists when a photogranule breaks?](https://github.com/clickbytes/recurrent-abiogenesis-supplement)

> After breakup, a fragment that retains the parent's spatial organisation recovers oxygen production sooner than rearranged material from the same parent with comparable biomass, composition and initial activity. Define recovery in advance as the first sustained return to a specified fraction of the parent's biomass-normalised production under matched conditions. If the fragment already exceeds that threshold immediately after breakup, score it as retained activity and analyse it separately. Similar recovery times across paired fragments, estimated precisely enough to exclude a meaningful advantage, would weaken the hypothesis. Loss of track identity or a wide interval around the difference…

- **Last decision** (DEC-001, –): Use the parent as the pairing unit.
- [CLM-001.1](https://github.com/clickbytes/recurrent-abiogenesis-supplement/blob/HEAD/research/CLM-001.md) · open · Shape persists
- [CLM-001.2](https://github.com/clickbytes/recurrent-abiogenesis-supplement/blob/HEAD/research/CLM-001.md) · open · Oxygen function persists across breakup
- [CLM-001.3](https://github.com/clickbytes/recurrent-abiogenesis-supplement/blob/HEAD/research/CLM-001.md) · open · A fragment recovers function

### [HRCM: the relational time of matter](https://github.com/clickbytes/time-matters)

> There may exist a more fundamental structure, independent of any distinguished observer, provisionally called binding. We do not prejudge its nature, nor do we regard time, space, matter, the wave function, the division into systems or even dynamics as fundamental in advance. We investigate whether their known properties can be recovered from consistent rules of admissible states, processes or histories. The aim is not only to reproduce the laws of physics, but also to explain where the possibility of physical measurement and of a common description of reality comes from. Every concrete realisation must have explicit assumptions, mathematical consequences and conditions for rejection.

- **Last decision** (0.10.66, 2026-12-04): Exact restricted-locality exclusion (#16, D1-127). Two independently sealed proofs and exact symbolic checks exclude every coefficient tuple of the frozen mass-linear two-split-step family, including its boundary. A simple complex branch point would have to move along k=i*m/2, contradicting the ent…
- [D1-002](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-002) · derived · An oscillator is a square-root clock
- [D1-004](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-004) · derived · A clock read from the length of its path: when it is good
- [D5-009](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d5-009) · derived · Tunnelling selects the reading
- [D1-043](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-043) · derived · The gap-coupled rate is the Lorentz rate of the excitation's own limiting speed
- [D1-044](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d1-044) · derived · In the family spanned by the two couplings, relativity selects gap coupling
- **Overturned:** [ARC-014](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#arc-014) Cubic correction to Schwarzschild (withdrawn); [D3-003](https://github.com/clickbytes/time-matters/blob/HEAD/claims/README.md#d3-003) Strong form: all of gravity can be carried by matter

### [Time Matters Paradox Studies](https://github.com/clickbytes/time-matters-paradox-studies)

> The change in delay in the OPERA GPS-fibre-to-master-clock path caused by the improperly connected fibre is sufficient, within the published measurement uncertainties, to explain the difference between the corrected means of OPERA–LVD cosmic-muon timing in 2011 and January–March 2012.

- **Last decision** (I-0003, 2026-12-03 · cut for): Q-0004 is answered by C-0007; the independent-reference question Q-0005 is answered by C-0008.
- [C-0003](https://github.com/clickbytes/time-matters-paradox-studies/blob/HEAD/claims/C-0003.md) · reproduced · MINOS timing summaries reproduce the published fractional speed result
- [C-0007](https://github.com/clickbytes/time-matters-paradox-studies/blob/HEAD/claims/C-0007.md) · computed · The fibre delay passes the selected muon timing check and zero fails
- [C-0008](https://github.com/clickbytes/time-matters-paradox-studies/blob/HEAD/claims/C-0008.md) · computed · The LVD timing endpoints do not bound a January–March shift

### [Time Will Tell](https://github.com/clickbytes/time-will-tell)


<!-- findings:end -->

## How the physics and mathematics projects relate

Fourteen of the projects above work on physics, mathematics or the computation behind them, and most of them were written to be read together: SEED measures what the constants and formulas have in common and holds the FOUNDATION (the Higgs self-coupling and its beta function vanish at the Planck scale) as its one candidate relation; DESSERT tests the assumption that the desert beneath that condition is empty; THEORY-OF-OBJECTIVITY states the principle that ties them; time-matters, mass-confusion and the others import what their siblings settled.

- [RELATIONS.md](RELATIONS.md): the map, every declared relation with the file that states it, and the proposals waiting for the author. Source: [`relations.toml`](relations.toml). Each project's README carries the block generated for it (`python scripts/relations.py render NAME`), and a workflow reports a README that does not.
- [GLOSSARY.md](GLOSSARY.md): one meaning per term and per identifier namespace (E1 in SEED is not E1 in THEORY-OF-OBJECTIVITY), the three top masses, the reading levels side by side.
- [CONSISTENCY.md](CONSISTENCY.md): where the projects differ, the evidence, and how each difference is settled or left to the author.

## How this page is made

`.github/workflows/compile.yml` runs `scripts/compile.py` every day and whenever a project signals a change. For each repository of the account it runs the project's `tools/findings.py`, which prints the project's claims, their status and novelty, as computed from its records. A repository without records is summarised by opencode instead, and its entry says so. Findings are ranked by status and novelty; only the part between the markers is rewritten.

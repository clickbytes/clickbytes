# Bridge battery for SEED, pilot of 2026-12-08

Plan sealed before computing: `bridge_battery_PLAN.md`, sha256 5e22f886…14eb4d4. Results: `bridge_battery_results.csv` (52 rows).

## What was run
SEED's three-loop running (iteration 134 engine, inputs of 1307.3536 at 173.34 GeV) for g1, g2, g3, y_t, λ up to M_Pl;
light fermions at one loop above 173.34 GeV, two-loop QCD and one-loop QED below, from PDG 2024 (SEED data).
13 bridges at three scales fixed in advance (173.34 GeV, μ12 = 1.18e13 GeV where g1 = g2, M_Pl), each against
20,000 random relations of the same form (Koide: all 84 triples); Benjamini–Hochberg over the 39 fixed-scale tests.

## Results
- 4 of 39 fixed-scale tests pass Benjamini–Hochberg. **One of them is void by design**: g1 = g2 at μ12, which is defined as the
  scale where g1 = g2 (an error of the plan, kept and named here). The other three are **one relation at three scales**:
  Gatto–Sartori–Tonin, sqrt(m_d/m_s) = |V_us|, R = 0.9996 (p ≈ 0.0003), unchanged by the running at this order. It is a known
  relation (texture zeros of the quark mass matrix). |V_us| = 0.2243 was recalled, not read.
- Koide, leptons: pole masses give Q = 0.6666645 (2/3 = 0.6666667); running masses give R = 1.0018 at every scale above 173 GeV
  (p 0.02–0.04, no pass). Koide holds for pole masses, not for running ones (with the crude QED conversion used here).
- Gauge couplings do not meet: g2/g3 = 1.037 at M_Pl, g1/g3 = 0.94 at μ12 (known; SEED's 77σ).
- b–τ (R = 0.70 at μ12) and both Georgi–Jarlskog relations (1.32 and 1.12 at μ12) fail at the unification scale; they cross 1 at
  1.9e6, 4.8e6 and 6.7e9 GeV, three different scales. Known for the Standard Model alone.
- Pendleton–Ross: y_t²/g3² is 2.8–3.0 times 2/9 at every scale.
- Look-elsewhere: 26 % of random coupling ratios and about 5 % of random mass relations cross 1 somewhere between 173 GeV and
  M_Pl, so "holds at some scale" is weak evidence by itself.

## What it means
The battery found nothing new: its one robust survivor is a textbook relation, which shows that the method can find a real
bridge among controls. The relations that fail in the Standard Model alone (gauge meeting, b–τ, Georgi–Jarlskog) are those that
residents of the desert are known to restore in other models, so they are candidates for DESSERT P13's second meter.

## Limits
Pilot: light-fermion running at one loop, no matching constants at quark thresholds, |V_us| recalled; the bridges were chosen
because physicists found them to fit roughly, so their p-values are optimistic.

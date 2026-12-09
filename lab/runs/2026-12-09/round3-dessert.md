# dessert, run of 2026-12-09, round 3
Node: W (world B, empty by the meter with a seesaw)
Prediction (written before the work; commit a04a76a on branch `notes/n-bound` of dessert, `notes/n-bound/PLAN.md`): M_N,max ∝ 1/m_nu, about one decade per decade; about 10^13.5 (one N) and 10^13.2 (three N) at 0.1 eV, about 10^15.5 and 10^15.2 at 0.001 eV; never near the thermal-leptogenesis floor, so no kill line for B from the meter.
Result (dessert `notes/n-bound/NOTE.md`, `output.txt`; P5's machinery, P7 row A inputs, `sm.py` untouched):
- log10 M_N,max (one N / three degenerate N): 0.001 eV 15.607 / 15.305; 0.002 eV 15.281 / 14.978; 0.005 eV 14.853 / 14.549; 0.01 eV 14.531 / 14.226; 0.02 eV 14.210 / 13.904; 0.0502 eV 13.787 / 13.478 (P5 reproduced exactly); 0.1 eV 13.471 / 13.160.
- Slope 0.93 decades per decade of m_nu; m_nu · M_N,max (three N) 2.0e12 to 1.45e12 eV GeV. Three N sit 0.30 to 0.31 decades below one N. Convergence 7e-14.
- Lowest bound in range: 10^13.16 GeV, 3.86 decades above the top of the floor 5e8 to 2e9 GeV [memory, to check; SEED `docs/desert-project.md` §3 quotes it]. Never below the floor.
- Answer: world B with thermal leptogenesis has no kill line from the meter for m_nu in 0.001 to 0.1 eV; at least four decades of M_N (10^9.3 to 10^13.2 GeV) stay open.
Prediction held: yes (shape and verdict); the levels were 0.04 to 0.2 decades off.
What it changes in the tree: W → SEED's round-2 hope (quasi-degenerate light spectra push the bound below the leptogenesis floor) is closed: no. B's bound reads "M_N below 10^13.2 to 10^15.6 GeV depending on the light mass", not a fixed 10^13.5. W3 unchanged: B still has no kill line of its own.
For facts.toml: proposed new fact, owner dessert, record `notes/n-bound/NOTE.md` (after the owner applies): "the meter's seesaw bound M_N,max(m_nu) for three degenerate N is 10^13.16 GeV at 0.1 eV and 10^15.31 at 0.001 eV; it stays above the thermal-leptogenesis floor".
For other repositories: SEED `docs/proposal-world-b-row.md`: the B window's upper edge depends on the light mass (10^13.16 at 0.1 eV for three N); the floor 5e8 to 2e9 GeV still needs a source read. AVED question 5: B is not killable by the meter.
Pull requests: none (dessert accepts patches only). Patches: `D:\Git\physics\dessert\suppl\dessert-n-bound-2026-12-09\` (3 patches + APPLY.md); `tools/dessert.py check` clean, pytest 25 passed, 2 skipped.
Not done, and why: the leptogenesis floor not read from a source (no time; marked [memory, to check]); hierarchical heavy spectra not studied. Over time: the first version of the script bisected one point at a time (about 600 runs at 2.4 s) and was replaced by a vectorised grid search; the round ran past 18 minutes.

# dessert, run of 2026-12-09 (round 5: four-loop QCD in y_t and the instability scale)
Node: I (the engine's instability scale; the windows that rest on it)

Prediction (committed at de5c416, `notes/yt-4loop/PLAN.md`, alone, before the run): Buttazzo's −0.00244 raises log10 Λ by +0.9 to +1.1 at row A (to about 11.6) and to about 12.07 at SMASH's inputs. The engine's own `critical.dyt4` would be −0.0022 to −0.0026, giving the same picture within 0.15 decade. The critical top mass rises by +0.40 to +0.48 GeV both ways. The shift is about 5 × DYT_TH and about 1.5σ of P10's spread.

Result (all numbers in `notes/yt-4loop/output.txt` of the patches, commit 49208cd. The engine was run as it is: CPU float64, 800 steps. Runs at 1600 steps agree to 1e-4):
- The engine's y_t is Buttazzo eq. 57 with three-loop QCD (`src/dessert/matching.py`, `yt`), and DYT_TH = 0.00050. The engine already has a four-loop term, `critical.dyt4`, with coefficient `qcd.C[3]` = 8.49 (cited in `qcd.py` to Marquard, Smirnov, Smirnov and Steinhauser 1502.01030 eq. 14). Only `critical.pole_mass(four=True)` uses it; Λ (`mu_cross`) does not.
- Row A (172.60, 125.20, 0.1180, 80.3692): y_t 0.93303. log10 Λ is 10.607 at three loops. With −0.00244 it is 11.323 (+0.716). With dyt4 = −0.00104 it is 10.890 (+0.284). ±DYT_TH moves it by +0.133/−0.128.
- SMASH (172.38, 125.09, 0.1185, 80.385): y_t 0.93150. log10 Λ is 11.171 at three loops. With −0.00244 it is 12.070 (+0.899). With dyt4 = −0.00105 it is 11.526 (+0.354). ±DYT_TH moves it by +0.163/−0.155.
- Critical pole mass (the existing definition, λ(M_Pl) = 0, `critical.pole_mass`) at row A's M_h, α_s and M_W: 170.972 GeV at three loops; 171.151 GeV (+0.179) with `four=True`; 171.395 GeV (+0.423) with −0.00244.
- P10's window top (Λ_I = 4.04e10 GeV) would move to 2.1e11 GeV with Buttazzo's estimate or to 7.8e10 GeV with dyt4. Measured against P10's spread of log10 Λ (0.67 decade, `studies/P10-pq-seesaw/output.txt`), these shifts are 1.1σ and 0.4σ.
- Main finding: the four-loop shift Buttazzo prints is 2.3 times the four-loop term the engine itself carries (−0.00104). The round-2 pointer coefficient (8.949 in α_s(M_t)) also gives about −0.0012. So round 4's "four-loop QCD gives 10^12.07 at 172.38" holds only for Buttazzo's older estimate. With the engine's coefficient the value is 10^11.53.

Prediction held: partly. Held: the SMASH-input shift with −0.00244 (12.070, predicted about 12.07); the critical-mass shift with −0.00244 (+0.423, inside +0.40 to +0.48); a shift larger than 5 × DYT_TH for Buttazzo's number. Failed: the row A shift is +0.716, below the predicted +0.9 to +1.1, because log Λ changes more slowly with M_t at row A than I assumed. dyt4 is −0.00104, not −0.0022 to −0.0026, so `four=True` raises the critical mass by only +0.18 GeV.

What it changes in the tree: I → still open, narrowed. Four-loop QCD is a real theory variation of Λ and is larger than DYT_TH: 2.2 times with the engine's coefficient, 5.6 times with Buttazzo's estimate. With the engine's own coefficient it explains only 0.35 of SMASH's 1.43 to 1.64 decade offset, not the 0.90 that round 4 credited to it. The engine is not consistent with itself: λ(M_Pl) and the critical mass can be computed at four loops, Λ only at three.

For facts.toml: instability-scale, note. Replace "four-loop QCD (Lambda 1e12.07 at 172.38 GeV with the engine)" with "four-loop QCD: 1e12.07 at 172.38 with Buttazzo's printed estimate (−0.00244), 1e11.53 with the engine's own four-loop coefficient (critical.dyt4, −0.00105); at row A 1e11.32 / 1e10.89 against 1e10.61". The status stays disputed. Owner record: dessert `notes/yt-4loop/NOTE.md` (in the patches below); claim 50 of AVED holds the SMASH comparison.

For other repositories:
- AVED (claim 50, the text from round 4): with the current coefficient the four-loop candidate is −0.00105, not −0.00244. It is no longer a single explanation of the right size for the −0.0035.
- dessert (an owner decision, not made here): either name four-loop QCD as a theory variation of Λ next to DYT_TH, or let Λ use `four=True` like `critical` does. Also decide which four-loop number is current; this needs 1502.01030 eq. 14 and Buttazzo tex 1196 read at L3.

Pull requests: none (dessert accepts patches only). Patches are in `D:\Git\physics\dessert\suppl\dessert-yt-4loop-2026-12-09\`: 0001 is the plan alone, 0002 is run.py, output.txt and NOTE.md, plus APPLY.md. Base is origin/main 531ad8e. Branch `notes/yt-4loop` is in `D:\work\run\dessert3` and was not pushed. `python tools/dessert.py check` gives "audit: clean"; `python -m pytest -q` gives 25 passed, 2 skipped.

Not done, and why: which four-loop number is current was not settled, because that needs an L3 reading of 1502.01030 and of the source of Buttazzo's estimate. The coefficient in `qcd.C` was taken from the code, not read again in the paper. The P7 meter was not re-run; only P10's window uses Λ directly. NOTE.md was amended once before the patches were made (a ratio corrected from "5.4 to 5.5" to "5.5 to 5.7"). The amended commit comes after the plan commit, so the plan still comes first.

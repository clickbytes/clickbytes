# Shared running kernel · engineering check

This local protocol precedes the numerical run. It is not a scientific preregistration.

Use the SEED, dessert and AVED parent pins recorded in compare.py. Use the actual nested dessert revision requested by AVED, including its matching function. Compare all five float64 components at 1e4 and 1e12 GeV starting at three synthetic top masses 171.0, 172.6 and 174.0 GeV. Set Higgs mass 125.20 GeV, W mass 80.3692 GeV and alpha_s 0.1180, with zero matching shifts. These are fixtures. Use the built-in loops=3 implementation, SU(5) hypercharge, squared couplings, t = ln(mu²), no jump, and 128 and 256 equal RK4 steps. No fitted inputs or physical conclusion.

Require identical syntax trees of beta, identical loop factor K, aligned initial states to absolute tolerance 1e-14 and all pairwise endpoint errors at most 1e-12 absolute. Require finite states, and a maximum 128 vs 256 step drift below 1e-8. Deliberately halve the log interval in a control and require the endpoint test to detect it. A pass establishes interchangeability only for these code paths and fixtures. Preserve native implementations if any criterion fails. Even a pass does not establish common criticality conditions or justify merging projects.

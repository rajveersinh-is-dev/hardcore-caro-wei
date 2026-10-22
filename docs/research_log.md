# Research log

## 2026-10-22

- [established:local] Extracted verbatim Conjecture A (arXiv:2501.03379v2 §8), DSSST Thm 1 (arXiv:2605.05149v1) and DSSST §6 LP-limitation text. Exact rational re-verification of the §6 P3 example: E = 203/179, τ = 497/494, LP optimum 1 < 497/494; slack 11319/88426.
- [proved-here] Confirmed the equivalence package (F-differential form, shield form, balance identities Φ_v) by hand; recorded in problem_statement.md, proofs to be written into proof_ledger.md and reverified symbolically/in exact arithmetic by experiments/tests_identities.py.
- Created repository scaffold; next: adversarial-first computational sweep (counterexample hunt) over all graphs n ≤ 7, exact rationals where feasible.
- Plan of record (subject to revision by evidence): (1) exhaustive small-graph sweep; (2) extremal-instance analysis to locate thin-slack regimes; (3) pursuit of the Φ_u-balanced second-order occupancy scheme vs. alternative proofs on graph classes; (4) honest write-up of whatever is genuinely established.

## 2026-10-22 (later)

- [proved-here] Theorem M landed: DSSST's multivariate strengthening (arXiv:2605.05149, "any λ in the positive orthant") is FALSE. Witness on P3 = K_{1,2} at (Λ,b,c) = (20, 3/4, 2): E = 103/101, τ = 627/610, slack = −497/61610 (DP formula + brute force agree exactly). Threshold theory proved: d slump/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)² (FIXED in code — the earlier JSON's monotonicity check disagreed only because its reference formula was miswritten; finite differences match the corrected formula).
- [corrected] Ledger L9's earlier claim "equal leaves never fail" was WRONG for leaf values x > 1: limit slack 2/3 − 2x/(1+2x) < 0 exactly when x > 1. Failure-region floor on the quarter-grid: (b,c) = (5/4, 5/4), Λ* ≈ 10.1372 (rigorous dyadic bracket). Hand-checkable lattice witness: (41/4, 5/4, 5/4): slack = −12/31115 < 0; (10, 5/4, 5/4): +25/52297 > 0. The (20, 5/4, 5/4) failure was already inside the earlier n=3 scan results (slack −3375/171227); our earlier reading was a misinterpretation, now corrected in ledger L9.
- [corrected] Count fix: the exhaustive n ≤ 6 sweep covers 33,867 labeled graphs (= Σ_{n≤6} 2^{C(n,2)}), not 65,536 as previously written; corrected ledger/lab/docs and results/labeled6exact.json (which also had a UTF-8 BOM — rewritten clean).
- [conjecture-ours + computational] J1 (ratio monotonicity): r(λ) = E/τ non-decreasing ⟹ Conjecture A (endpoints r(0+) = 1 with E and τ agreeing through λ² [proved elementary expansion], r(∞) = α/Σ 1/(d_v+1) ≥ 1 by Caro–Wei). Verified EXACTLY on all 33,867 labeled n ≤ 6 graphs, 1,388,547 adjacent ratio pairs: zero violations; closest margin ≈ 2.92e−5; the 278 zero-increment graphs are exactly the cluster graphs (Σ_{n≤6} Bell = 278), matching L6's equality family. Recorded as ledger L11. n = 7 float tier queued.
- [computational] b/c dichotomy probe added: for bc < 1, A2 > 0 (proved) and slack(0+) > 0 (proved); grid check of disc = A1² − 4A2A0 supports "no failure ever when bc < 1" — exact P3 dichotomy "fails ⟺ (bc ≥ 1 AND y > 2/3)" recorded in results/multivariate_theorem.json (bc_less1_dichotomy).


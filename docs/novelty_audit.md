# Novelty audit

**Status: provisional — will be re-run against published literature before
final write-up (citations of 2501.03379 and 2605.05149 through October 2026).**

| Idea in this repo | Closest prior work | Delta | Category |
|---|---|---|---|
| Conjecture A ⟺ F_G non-decreasing | SSSZ Thm 1.7 (integrated, univariate); Lee–Seo Thm 1.1 (integrated, multivariate) | both prior results are F_G ≥ 0; the pointwise-derivative form F'_G ≥ 0 is the open conjecture itself; we state the equivalence cleanly and prove no implication from F ≥ 0 exists | `[proved-here]` |
| Shield form Σ q_v ≥ Σ (1+λ)/(1+(d_v+1)λ) | not stated in 2501.03379/2605.05149 (checked verbatim texts) | new packaging of the same statement | `[proved-here]` |
| Φ_v = Σ_{k≥2}(k−1)P(Y_v=k) as exact LP-missing mass, balance identity | DSSST §6 states LP failure on K_{1,2} empirically | we give the exact identity quantifying what the LP misses and prove it vanishes exactly on the equality family | `[proved-here]` |
| Exact sweep all graphs n ≤ 7 + structured n ≤ 16, exact rationals | DSSST proof-oriented; no exhaustive sweep known to us | adversarial-first verification + extremal-instance map | `[computational]` |

Rules of this audit: no invented citations; every row will be re-checked at
final write-up with a fresh literature search and updated with dates fetched.

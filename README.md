# Conjecture A at large fugacity — a research attack

**Status: ONGOING RESEARCH — the conjecture is NOT resolved here.**
This repository documents a serious, honest attempt to resolve Davies–Kang
**Conjecture A** (from *The hard-core model in graph theory*, arXiv:2501.03379,
Survey §8, January 2025) at large fugacity, where the state of the art stops at
λ_u < 1/Δ (multivariate; arXiv:2605.05149).

Everything in this repository carries a **claim category**:

| Label | Meaning |
|---|---|
| `[established]` | Published or textbook result, cited to a source |
| `[established:local]` | Published result (re-)verified verbatim against the actual source text kept in provenance notes |
| `[proved-here]` | New claim, full proofs in `docs/proof_ledger.md` |
| `[conditional]` | Claim proved only under an explicitly stated hypothesis |
| `[conjecture]` | Target conjectures, believed but not proved |
| `[heuristic]` | Intuition, not proved |
| `[computational]` | Verified by exact/float machine computation only, machine-checked, not a proof |
| `[unverified]` | Not yet checked by us or a source |

**Honest bottom line so far:** Conjecture A (the univariate conjecture of
Davies–Kang) remains open. This repository contains: (i) verbatim primary-source
extracts of the target conjecture and the strongest partial results;
(ii) a new exact reformulation package (differential-equivalence, shield form,
balance identities, equality-family forcing) proved here in full;
(iii) **Theorem M `[proved-here]`**: DSSST's own multivariate strengthening
"the bound should hold for any 𝛌 in the positive orthant" (arXiv:2605.05149 §6)
is FALSE — exact-rational witness on P₃ = K_{1,2} at (Λ,b,c) = (20, 3/4, 2) with
slack −497/61610, plus a complete failure-region theory for n = 3 (thresholds
Λ*(b,c), the bc < 1 / y > 2/3 dichotomy);
(iv) **Conjecture J1 `[conjecture-ours]`**: ratio monotonicity
r(λ) = E|X|/τ(λ) non-decreasing implies Conjecture A; verified exactly on all
33,867 labeled graphs n ≤ 6 (1,388,547 adjacent ratio pairs, zero violations);
(v) exhaustive evidence: all 33,867 labeled graphs n ≤ 6 (exact), all
2,097,152 labeled graphs n = 7 (documented float protocol with exact
certification of every extremum and every negative candidate — verdict
NO COUNTEREXAMPLE), and 356 structured family instances to n = 16 —
**no counterexample anywhere**; (vi) an identified mechanism
(`Φ_u`, the second-order occupancy mass) that explains *why* the linear-programming
relaxation fails exactly where the conjecture is tight; and (vii) manuscript +
audits under `paper/` and `docs/`.

## Layout

```
docs/problem_statement.md   — verbatim target + all known partial results + equivalences
docs/literature_review.md   — prior work, with [claim categories] and sources
docs/proof_ledger.md        — every lemma used, its status, and its proof
docs/research_log.md        — dated research log
docs/novelty_audit.md       — search for simultaneous/previous work, comparison table
docs/adversarial_reviews.md — hostile specialist / proof auditor / senior editor reviews
experiments/                — exact-arithmetic verification code (language: Python, Fractions)
results/                    — machine-readable outputs of runs
paper/main.tex              — manuscript (LaTeX source; compiled PDFs are not delivered)
```

## Quick start (reproducing the computational claims)

```
python experiments/lab.py --tier labeled6exact  # all 33,867 labeled graphs on n <= 6, exact rationals
python experiments/lab.py --tier labeled7float  # all 2,097,152 labeled graphs on n = 7 (float sweep + exact tie-ups)
python experiments/lab.py --tier families       # 356 structured family instances up to n = 16
python experiments/lab.py --tier multivariate   # Theorem M closed forms, brackets, floor/volume scans
python experiments/lab.py --tier dssst_examples # DSSST S6 LP example re-verified exactly
python experiments/tests_identities.py          # L1-L6 identity unit tests (exact)
python experiments/j1_ratio.py --tier n6exact   # Conjecture J1 on all labeled n <= 6 (exact)
python experiments/j1_ratio.py --tier n7float   # Conjecture J1 on all labeled n = 7 (certified float)
```

Experiments are exact-arithmetic (Python `fractions.Fraction`) except
`labeled7float`, which is a documented float64 sweep that re-verifies every
per-λ minimum, the global minimum, and every negative candidate in exact
rationals (output `results/labeled7float.json`). Every number in the papers and
docs is reproducible by these scripts.

## What is open, precisely (as of 2026-10-22)

Conjecture A holds (per arXiv:2605.05149 Thm 1) multivariately, for every
graph, whenever all fugacities are < 1/Δ. **What is known false**: DSSST's
stated strengthening "any 𝛌 in the positive orthant" is refuted by Theorem M
(L9): on P₃ = K_{1,2} with center fugacity Λ and leaf fugacities b, c, the
bound fails whenever bc ≥ 1 and b/(1+2b) + c/(1+2c) > 2/3 hold and Λ is
sufficiently large (threshold Λ*(b,c) exactly computable as a quadratic root;
e.g. b = c = 5/4 fails from Λ > 10.1372…, with hand-checkable witness
(41/4, 5/4, 5/4), slack −12/31115). **The open part is the univariate
fugacity λ ≥ 1/Δ regime of Conjecture A itself** — machine-verified to n = 6
(exhaustive, exact), to n = 7 (exhaustive float sweep of all 2,097,152 labeled
graphs with exact certification of every per-λ minimum, the global minimum and
every negative candidate: verdict NO COUNTEREXAMPLE, `results/labeled7float.json`;
J1 likewise verified at n = 7, `results/j1_n7float.json`), and on all 356
structured families to n = 16 — plus the
question of which *restricted* multivariate regimes remain valid (Theorem M
shows some structure, e.g. a bound on fugacity ratios, is necessary).
Interior residues: the LP relaxation of local occupancy is already insufficient
on a 3-vertex path at λ = 7/5 (arXiv:2605.05149 §6) — recovered and verified in
`results/dssst_examples.json`. Our conjecture **J1** (ratio monotonicity
implies Conjecture A; L11) is offered as the univariate attack surface:
it is the integrated-vs-differential gap in its purest form, and exhaustive
ratio scans show zero violations at n ≤ 6 (exact) and n = 7 (certified float).

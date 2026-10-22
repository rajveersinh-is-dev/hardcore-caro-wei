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

**Honest bottom line so far:** Conjecture A remains open. This repository
contains: (i) verbatim primary-source extracts of the target conjecture and the
three strongest partial results; (ii) a new exact reformulation package
(differential-equivalence, shield form, balance identities, equality-family
forcing) proved here in full; (iii) an exact-arithmetic computational sweep over
all graphs to size 7 (plus larger structured families), which found **no
counterexample** so far and produced the extremal-instance map that any proof
must survive; (iv) an identified mechanism (`Φ_u` — the second-order occupancy
mass) that explains *why* the published linear-programming relaxation fails
exactly where the conjecture is tight; and (v) manuscript + audits under
`paper/` and `docs/`.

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
python experiments/lab.py --tier labeled6   # all 32,768 labeled graphs on 6 vertices, exact rationals
python experiments/lab.py --tier labeled7   # all 2,097,152 labeled graphs on 7 vertices (float sweep)
python experiments/lab.py --tier families   # structured families up to n=16
```

All experiments are exact-arithmetic (Python `fractions.Fraction`), or
documented floating point where marked. Every number in the papers/docs is
reproducible by these scripts.

## What is open, precisely (as of 2026-10-22)

Conjecture A holds (per arXiv:2605.05149 Thm 1) multivariately, for every graph,
 whenever all fugacities are < 1/Δ. The **open part** is the univariate
fugacity λ ≥ 1/Δ regime (and the multivariate regime with some λ_u ≥ 1/Δ).
The published LP relaxation of local occupancy is already insufficient on a
3-vertex path at λ = 7/5 (arXiv:2605.05149 §6) — recovered and verified in
`results/p3_check.json`.

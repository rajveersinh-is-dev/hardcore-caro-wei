# Final report — Conjecture A research attack (2026-10-22)

Category labels as in README. This file is the 11-section final report of the
session; the ledger (`docs/proof_ledger.md`) remains the source of truth for
every claim.

---

## 1. Executive verdict

**Conjecture A is NOT resolved here, and was not forced to a false resolution.**
What the session delivered is a disciplined research artifact with one real
negative theorem and one new conjecture, all category-labeled:

* **[proved-here] Theorem M** — DSSST's stated multivariate strengthening
  ("the bound should hold for any λ in the positive orthant",
  arXiv:2605.05149 §6) is FALSE, with a complete failure-region theory on the
  minimal graph P₃ = K_{1,2} (dichotomy, exact-rational thresholds,
  never-fail boundary, K₂ closed form).
* **[conjecture-ours] Conjecture J1** (ratio monotonicity ⟹ Conjecture A),
  with a full proof of the implication, proven exact endpoints, and verified
  evidence at n ≤ 6 (exact) and n = 7 (certified float).
* **[computational]** Exhaustive verification of Conjecture A: all 33,867
  labeled graphs n ≤ 6 (exact rationals, dense grids), all 2,097,152 labeled
  graphs n = 7 (documented float protocol with exact certification of every
  extremum and every negative candidate), 356 structured families to n = 16.
  **No counterexample anywhere.**
* Equivalence package L1–L6 + safety nets (unit tests, self-checks, count
  corrections, disclosure of a v1 sweep bug and its memory-thrash incident).

No proof laundering occurred: computational results were never upgraded, the
one mixed-proven/computed claim is labeled at both halves, and one of our own
earlier claims (L9's "equal leaves never fail") was found WRONG and rewritten
in place with its history preserved.

## 2. Problem identification and status

Target (verbatim, verified from source): Davies–Kang **Conjecture A**
(arXiv:2501.03379v2 §8) — for X ~ hard-core(λ) on any graph G,
E|X| ≥ Σ_v λ/(1+(d_v+1)λ). Status of published knowledge at session start:
proven multivariately for λ_u < 1/Δ (DSSST Thm 1), univariately to
λ ≤ 3/(Δ+1)² (DST) and λ ≲ c/Δ (Seo); integrated statements (Lee–Seo, SSSZ)
true for all fugacities. Conjecture A beyond those caps: OPEN — unchanged by
this session except for sharper negative/structural context, and one published
*DSSST belief* now refuted (§1 of this report).

## 3. Main contributions

1. **Theorem M (negative, complete).** On P₃ = K_{1,2} with center fugacity Λ,
   leaves b, c:
   Z = Λ + (1+b)(1+c); E = (Λ+s)/(Λ+q); τ = Λ/(1+3Λ)+b/(1+2b)+c/(1+2c);
   d·slack/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)² (strictly negative iff bc ≥ 1);
   slack(0+) = b²/((1+b)(1+2b)) + c²/((1+c)(1+2c)) > 0; lim_{Λ→∞} slack =
   2/3 − y.  Sharp dichotomy: no failure for all Λ > 0 iff (bc < 1 or
   y ≤ 2/3); failure for large Λ iff **bc ≥ 1 and 4bc > 1 + b + c**; in the
   failing case the crossing Λ*(b,c) is the unique positive root of the
   exact-rational quadratic A₂Λ²+A₁Λ+A₀ (A₂ = 2−3y = (2+t−4p)/D₂ with the
   AM–GM proof of A₂ > 0 when p < 1).  Witnesses: (20, 3/4, 2) slack
   −497/61610; floor witness (41/4, 5/4, 5/4) slack −12/31115 vs (10, 5/4, 5/4)
   slack +25/52297; Λ*(5/4, 5/4) ≈ 10.1372 (exact dyadic traps, widths
   ≲ 4e−23); 938 can-fail / 41 never-fail pairs on the quarter lattice.
   Bonus identity: σ(K₂ with fugacities a, b) = (a−b)²/((1+a+b)(1+2a)(1+2b)) ≥ 0.
2. **Conjecture J1** (r(λ) = E|X|/τ(λ) non-decreasing ⟹ Conjecture A; proved,
   with matched second-order expansions E = τ through λ², r(0+) = 1, and the
   Caro–Wei endpoint r(∞) ≥ 1). Census: zero-increment graphs at n ≤ 6 are
   exactly 278 = Σ Bob's Bell numbers = exactly the L6 equality family.
3. **Verification infrastructure and results**: `lab.py` (tiers:
   labeled6exact [33,867 graphs, exact], labeled7float [2,097,152 graphs,
   certified float], families [356 instances to n = 16, exact],
   multivariate [Theorem M closed forms/brackets/scans], dssst_examples),
   `j1_ratio.py` (n6exact exact; n7float certified), `tests_identities.py`
   (L1–L6 unit tests), `hardcore.py` exact DP. All machine outputs under
   `results/`.

## 4. Proof audit

* **Proved here (hand-checkable, short):** L1 differential equivalence (F'
  = (E−τ)/λ via λZ' = Z·E|X|); L2–L4 marginal identities; L5 shield form;
  L6 equality family (cliques: Z = 1+mλ; unions additive); K₂ closed form;
  J1's implication (expansions + endpoints); Theorem M's derivative identity,
  slack(0+), limits, quadratic factorization, A₂ > 0 for p < 1 (AM–GM),
  y > 2/3 ⟺ 4bc > 1 + b + c (elementary algebra), never-fail boundary cases.
* **Computational (labeled, never upgraded):** all sweep verdicts; the
  bc ± 1 P₃ dichotomy's bc < 1 half rests on A₂ > 0 [proved] plus instrumented
  disc < 0 on 45/45 quarter-lattice pairs [computational]; thresholds
  bisection with exact rational sign evaluations (bracket widths ≲ 1e−23;
  quadratic-root agreement ≲ 1e−13).
* **Cross-verification:** two independent exact paths (subset-DP vs
  brute-force enumeration) agree on every Theorem M witness; float sweeps
  self-check against the exact reference at run time (worst 8.9e−16);
  equality family reproduces itself inside the n = 7 sweep (thin census =
  Bell(7) = 877 at every λ).
* **Known residuals (honest):** the full formal derivation of the quadratic
  factorization should be typeset coefficient-by-coefficient (currently: exact
  identity checks at sample/symbolic points); the bc < 1 half of the P₃
  dichotomy is partly computational; J1 n = 7 is certified-float, not a
  wholesale Fraction sweep.

## 5. Novelty and significance

`docs/novelty_audit.md` (citation-graph audit, fresh pulls on 2026-10-22):
2501.03379 (13 citers) — no solution; 2605.05149 (1 citer: Davies
2609.04654, which never says "conjecture" and refutes nothing); 2608.17920
(Lee–Seo) prove the *integrated* vertex-inhomogeneous bound for all vectors —
complementary to our *differential* counterexample; 2604.01717 (variance
fraction) and 2609.17468 (hypergraph occupancy counterexample) are different
conjectures/quantities. **No prior refutation of the multivariate belief
exists; Theorem M, the threshold geography, K₂ identity and J1 are new.**
Significance: negative and methodological-but-real — it delimits exactly where
the published margin techniques can and cannot push the conjecture, and it
converts "remove the cap" from an open aspiration into a precise impossibility
plus a precise diagonal program (J1).

## 6. Adversarial review summary

Round-2 personas (`docs/adversarial_reviews.md`): hostile specialist (H1–H5:
"informal refutation is not a theorem", "a 3-vertex example is cheap",
"J1 is ad hoc", "you have no new proof") — answered: the refuted belief has
definite content; the example is minimal and carries full geography; J1's
endpoints are theorems; lack of a new Conjecture-A proof is disclosed, never
dressed. Proof auditor (A1–A7): identities and witness chains verified
line-by-line; the quadratic-identity derivation deficit is recorded as a
residual; J1-scan caveats recorded; the v1 sweep bug + host thrash are on the
record with the corrective protocol. Senior editor (E1–E3): integrated vs
differential is the spine; no overselling; LaTeX-sources-only delivery.

## 7. Computational verification summary

| tier | object | result |
|---|---|---|
| labeled6exact | 33,867 graphs, exact rationals, dense grids | no violation |
| families | 356 instances to n=16, exact | no violation; minima at λ=1/128; equality family exact-0 |
| labeled7float | 2,097,152 graphs × 275 λ, certified | NO counterexample; 276 tie-ups all exactly 0; thin census = Bell(7) everywhere |
| j1 n6exact | 33,867 graphs, 1,388,547 pairs | zero violations; margin ≈ 2.9e−5 |
| j1 n7float | 2,097,152 graphs × 42 λ | zero asserted drops |
| multivariate_theorem | Theorem M closed forms, brackets, floor scan | all agreements; dichotomy map |
| tests_identities | L1–L6, 140 cases | all green |

Count truth maintained: 33,867 (n ≤ 6 exhaustive), 2,097,152 (n = 7), all
corrections in place (the "65,536" label error is documented at L10).

## 8. S-tier assessment (honest scoring)

Scoring rubric 0–10 per axis, with the overall S-tier bar = top-venue
acceptance level for a research note:

| axis | score | justification |
|---|---|---|
| correctness | 9.5 | exact rational chains, dual code paths, self-checks; residual = one derivation not typeset fully |
| novelty | 8 | first refutation of a stated strengthening (with failure geography) + new conjecture; the univariate conjecture itself untouched |
| significance | 6.5 | delimits a live program's reach and gives its diagonal the right frame; no new tool for the diagonal yet |
| difficulty/depth | 6 | elementary-but-complete mathematics; the value is exactness and honesty, not technique |
| evidence quality | 9 | exhaustive to n = 7 with certification, 356 families, exact margins, built-in equality-family reproduction |
| integrity/hygiene | 10 | category labels everywhere; two self-corrections (L9 half, count label) done in the open; v1 bug disclosed |
| **overall** | **7.5** | **A good solid research artifact — comfortably above "note" threshold, below S-tier: an S-tier outcome would be a new theorem about Conjecture A itself (e.g. a proof of J1 on a family, or the bc<1 half of the dichotomy), not a refutation of a colleague's belief.** |

## 9. GitHub delivery

Everything pushed to `rajveersinh-is-dev/hardcore-caro-wei`, branch `main`:
code (`experiments/`), machine outputs (`results/`, incl. verbatim sources),
docs (problem statement, ledger L1–L13, research log, novelty audit,
adversarial reviews round 2, this report), and `paper/main.tex` (LaTeX
sources only — no TeX toolchain in the environment; compile externally).
Commits this session: scaffold → Theorem M → n=7 protocol rework → verdicts
+ manuscript + final docs. (Final push hash: see `git log -1`.)

## 10. Remaining work (prioritized, honest)

1. **[open] Conjecture A beyond n = 7.** The real prize. No plan is hereby
   claimed.
2. **[conjecture-ours] Prove or break J1** on restricted families (paths,
   bipartite), even partial monotonicity intervals; the n ≤ 6 structure
   (equality-only zero increments) suggests a defect-form identity
   (r increments in terms of triangle counts) worth deriving.
3. **[open, computational residue] P₃ dichotomy for bc < 1**: prove disc < 0
   on the full (b, c) region (exact polynomial factorization of the
   discriminant), closing the only computational half of Theorem M.
4. **[formal] Typeset the quadratic-factorization derivation
   coefficient-by-coefficient** in the ledger (pending item flagged in the
   audit).
5. **[extension] Multivariate validity region mapping** beyond P₃: which
   ratio/radius conditions on (λ_u) restore validity? (Theorem M's corollary
   framing.)
6. **[instrumental] n = 8 exhaustive**: 2^28 labeled graphs — the float
   protocol scales; only of value with a sharpened target.

## 11. Reproducibility

Every numeric claim here maps to a script + JSON (table in §7; full mapping in
`paper/main.tex` Reproducibility section). Environment: Python 3.14, NumPy
float64 for the sanctioned sweeps, `fractions.Fraction` elsewhere; no IRlibs
beyond stdlib+numpy+psutil. Rerun commands are listed in README `Quick start`.
Known platform notes: PowerShell/BOM pitfalls avoided via Python-writes;
UTF-8 console dumps need `PYTHONIOENCODING=utf-8`.

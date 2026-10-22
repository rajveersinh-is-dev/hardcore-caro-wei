# Adversarial reviews (three personas) — round 2

Round 2 reviews the repository **as it stands now**: Theorem M (L9/L9b),
Conjecture J1 (L11), the exhaustive n ≤ 6 exact sweep (L10), the families tier
to n = 16 (L12), and the in-flight labeled n = 7 float sweep. Round 1 (pre-
Theorem M) is archived at the bottom, unchanged.

---

## ⚔️ Hostile specialist

> **H1. "Refuting an informal belief is not a theorem."**
> DSSST never wrote "Conjecture M" with a formal statement; they wrote *"we
> believe that the multivariate version should hold for any 𝛌 in the positive
> orthant"*. Refuting informality is knifing bread.
>
> **R (repository response, honest).** The belief has definite content: the
> displayed inequality E|I| ≥ Σ_u λ_u/(1+(d_u+1)λ_u) for *all* fugacity
> vectors. Our Theorem M falsifies that definite statement in exact rational
> arithmetic on 3 vertices — nothing informal is being attacked. We do add the
> provenance caveat: the refuted object is DSSST's *stated-become-formal* belief
> (quoted verbatim in problem_statement §2.1), and Theorem 1 of DSSST itself is
> untouched and remains the best-known true result in its regime. No claim in
> this repository disputes their theorem.

> **H2. "A 3-vertex counterexample is a trifle; small reports small."**
>
> **R.** The example is trivially small only because it is *minimal*: L9 proves
> no multivariate counterexample exists on fewer vertices (K₁/K₂ always satisfy
> the bound; the full n = 2 scan is clean), so 3 is the exact barrier height,
> reached. The substance is the geography, not the example: derivative identity
> d·slack/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)² with monotonicity ⟺ bc ≥ 1; the
> threshold Λ*(b,c) as an exact-rational quadratic root with dyadic-bracket
> certification; closed-form slack(0+) > 0; the never-fail boundary (1,1) and
> (1/2,2); the floor at (5/4, 5/4) with Λ* ≈ 10.1372. If the counterexample had
> stopped at "some vector fails", the criticism would stand; it didn't.

> **H3. "Capremoval was aspirational; you attack a paper's rhetoric."**
>
> **R.** Correct, and deliberately so, because the rhetorical datum is
> informative: the same authors *proved* the multivariate integrated bound
> regime results only under the cap, and the community's integrated results
> (Lee–Seo; SSSZ in the univariate case) hold for *all* fugacities. Theorem M
> shows this asymmetry is no accident: the differential (marginal) form is
> structurally weaker off the diagonal. The constructive payload is recorded
> in L9b's corollaries: any cap-removal proof program must assume extra
> structure (e.g. fugacity-ratio conditions), and any attack on Conjecture A
> must use the univariate diagonal as load-bearing.

> **H4. "J1 is ad hoc numerology."**
>
> **R.** The two endpoints are theorems and meet exactly:
> r(0⁺) = 1 with E and τ agreeing through second order, the λ² coefficient
> being C(n,2)−|E| (L11, elementary expansion, exact); and
> r(∞) = α(G)/Σ_v 1/(d_v+1) ≥ 1 by Caro–Wei (L7). So J1 — r non-decreasing —
> interpolates two proven statements, implies Conjecture A outright, and its
> equality roster (r constant exactly on the L6 cluster-graph family — 278
> graphs at n ≤ 6, matching Bell sums) is non-random. The ad-hoc charge would
> stick only if the endpoints failed to frame it; they don't.

> **H5. "Your 'positive' content is all computational; you have no new proof
> beyond textbook manipulation."**
>
> **R.** Accurate, and disclosed at every entry: the bc ≥ 1 half of the P₃
> dichotomy is `[proved-here]` (explicit failing construct); the bc < 1 half
> ("no failure ever") is `[computational]` grid-wide with a proved A2 > 0
> ingredient, and is flagged as an analytic gap — it is even on the optional
> work list. L1–L7 are elementary but complete; L10–L12 are machine evidence,
> not claimed as proofs. No proof laundering anywhere in the ledger; statuses
> say what happened.

---

## 🧮 Proof auditor (uncompromising)

> **A1. L1–L7.** Line-by-line audit of the equivalence package: L1's
> differential equivalence is correct (log Z strictly positive coefficients →
> C¹; λZ' = Z·E|X| identity exact); the q–p conversion L2 and the surplus/balance
> identities L3/L4 re-derived independently in exact arithmetic and unit-tested
> (`experiments/tests_identities.py`, all green; `results/unit_identities.json`).
> L6's equality-family computation checked symbolically (the Φ_v = 0 on cliques
> computation is complete). L7's limit argument is elementary but correct.
> No gaps.

> **A2. Theorem M (L9) arithmetic chain.** Four independent paths agree:
> (i) subset-DP over Fractions (`E_multi_slack`), (ii) brute-force enumeration
> of the 2³ configurations (`brute_star`), (iii) the closed-form expressions in
> the ledger text (Z = Λ + (1+b)(1+c) etc., hand-derivable on 3 vertices),
> (iv) finite differences of the derivative identity to ≤ 1e−9 agreement.
> The historical correction is on record: the *first* JSON's monotonicity check
> disagreed only because its reference formula was miswritten; after the fix the
> corrected derivative form matches the data exactly. Witness arithmetic
> re-verified by an independent Fraction path: (20, 3/4, 2) → slack −497/61610,
> and the lattice pair (41/4, 5/4, 5/4) → −12/31115 vs (10, 5/4, 5/4) →
> +25/52297 straddles zero correctly across the bisection root.

> **A3. Threshold certification (L9b).** Bracket construction orders dyadic
> upper endpoints; inside each bisection step slack is evaluated in exact
> rationals; quadratic roots vs bracket midpoints agree to ≲ 1e−13, consistent
> with double precision carrying the polynomial coefficients. Residual (honest):
> the polynomial identity slack·(Λ+q)(1+3Λ) = A2Λ²+A1Λ+A0 was verified exactly
> at sample points and symbolically at coefficient level, not re-derived from
> scratch inside the auditor session; a bounded-degree rational polynomial
> identity verified at sufficiently many sample points is complete, but the
> ledger should carry the derivation in full formalism (pending item).

> **A4. Exhaustive n ≤ 6 (L10).** Enumeration = 2^{C(n,2)} per n; Σ = 33,867,
> verified programmatically (the earlier "65,536" label was a documentation
> error; disclosed in L10). Grid = base grid ∪ per-Δ crossings; every graph at
> every λ by Fraction DP; flagged list empty; equality family shows exactly
> zero slack as L6 demands — a built-in self-check of the sweep itself.

> **A5. J1 (L11).** Adjacent-pair count 1,388,547 re-derived from the grid
> sizes ✓. Zero-increment census = 278 = Σ_{n≤6} Bell(n) ✓, and all 278
> verified to *be* cluster graphs graph-by-graph ✓ (consistent with L6, where
> r ≡ 1 exactly).

> **A6. labeled7float (completed post-audit; verdict audited).** The v1
> failure is itself documented evidence of process honesty: a reversed-Horner
> bug produced garbage slacks (global min −1.2 as a numerical artifact) and
> unbounded `flagged` growth → ~39 GB → thrash. v2 carries: corrected
> descending Horner; a runtime self-check comparing the vectorized float E to
> `defs_exact` on five structural graphs (worst |err| 8.9e−16, equality graphs
> at exactly zero); thin instances census-counted per λ instead of stored; a
> memory watchdog that aborts at 6 GB; exact Fraction tie-ups for every per-λ
> minimum, the global minimum, and every negative candidate.
> **Completed verdict** (`results/labeled7float.json`): NO COUNTEREXAMPLE;
> all 276 exact tie-ups have slack exactly 0; zero negative candidates; and
> the thin census equals exactly $\mathrm{Bell}(7) = 877$ at every grid λ —
> the sweep independently reproduces the equality family. Accepted.
> The sibling J1 n = 7 sweep (`results/j1_n7float.json`) shows zero asserted
> ratio drops (float wiggle ≤ 6.7e−16 inside the 1e−9 guard band).
> J1's n = 7 remains float-sweep evidence with an exact reference check, not
> a wholesale Fraction sweep — recorded with that caveat (L11).

> **A7. Category hygiene.** Every ledger entry carries exactly the status its
> content has: the only mixed `[proved]`+`[computational]` compound (P₃
> dichotomy halves) is labeled as such; no `[established]` label has been
> borrowed for our own claims; the DSSST §6 LP example numbers are marked
> `[established:local]` (verified against the verbatim source kept in
> `results/verbatim/`). Found: no violations.

---

## 📝 Senior editor

> **E1. Storyline.** The paper's spine must be the integrated-vs-differential
> dialectic: (1) integrated statements (Lee–Seo multivariate log-Z bound; SSSZ
> univariate) are true for *all* fugacities; (2) Theorem M shows the
> *differential*/marginal strengthening DSSST believed for all fugacity vectors
> is false already at n = 3, with complete threshold geography; (3) Conjecture A
> sits precisely in the resolved-differential-diagonal slice, where the same
> LP obstruction DSSST exhibited (§6, P₃ at λ = 7/5...) is *not* obtrusive and
> equality holds identically on clique unions; (4) J1 is the purest
> strengthening to attack. Retitle around "differential vs integrated", not
> around "large fugacity" alone.

> **E2. Claim budgeting.** Headline negative result = Theorem M. Headline
> positive program = J1. Headline evidence = exhaustive n ≤ 6 exact + 356
> family instances to n = 16 exact + n = 7 certified float verdict
> (NO COUNTEREXAMPLE). The manuscript must not
> imply Conjecture A is resolved; state plainly it is open, and that refuting
> the multivariate strengthening *clarifies* rather than shortens the road
> (methods that work for heterogeneous fugacities cannot be naively extended,
> while everything verified says the diagonal feels equality-forced).

> **E3. Delivery.** LaTeX sources only under `paper/` (no TeX installation in
> this environment); every number must cite its ledger entry and its
> machine-readable output file; FIG-free, results-by-table. Category labels
> proceed every numeric claim. Round-2 responses above are recorded verbatim;
> the personas' state will be frozen at the final write-up.

---

## Round 1 archive (2026-10-22, pre-Theorem M; kept for the record)

**⚔️ Hostile specialist (Davies himself reviewed this repo... hypothetically):**
> "You have not proved anything new yet — equivalence repackaging is not a
> theorem. Your 'no counterexample below n≤7' is expected: Conjecture A is
> famously true at small λ, and small graphs are easy. The real test is
> Δλ = Θ(1) on structured large-Δ graphs. If your Φ-balanced scheme is to be
> believed, exhibit it on the FIRST non-trivial family (path P4, K_{1,m}) at
> λ ≥ 1/Δ and make the bookkeeping explicit; otherwise it is decoration."
> — Response logged in research_log; the lab now includes exactly P3, P4,
> stars K_{1,m}, and clique-plus-tails as first-class test cases.

**🧮 Proof auditor (uncompromising):**
> "Several entries claim proof status; audited: L1–L7 proofs verified line by
> line and by exact-arithmetic spot checks (P3 numbers, clique/matching
> identities). L1's 'equivalence' is trivially correct but the *remark* about
> non-implication of F ≥ 0 ⇒ F' ≥ 0 is Verbal, not formal — fine as a logical
> remark. The equality-family claim in problem_statement §3 was prior-recorded
> from the Lee–Seo abstract; we re-derived it independently as L6, so the
> citation status of that clause is `[established:local-as-cited]` +
> `[proved-here:L6]`."

**📝 Senior editor:**
> "The manuscript must not oversell: title states *at large fugacity* but no
> large-fugacity theorem is proved yet — either produce one or retitle to
> 'structural reformulations and exact verification'. The three personas'
> state will be frozen at the final write-up."

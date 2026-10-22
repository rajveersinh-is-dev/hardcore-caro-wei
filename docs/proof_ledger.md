# Proof ledger

Every claim with category, proof (or pointer), and dependencies. Statuses will
be updated as work proceeds; unfilled entries are explicit.

## Ledger index

| # | Claim | Status | Depends on |
|---|-------|--------|-----------|
| L1 | Conjecture A ⟺ F_G non-decreasing (univariate, ∀G) | `[proved-here]` (text below) | — |
| L2 | q–p conversion q_v = ((1+λ)/λ) p_v | `[proved-here]` | — |
| L3 | Surplus identity Σ_{w∼v} p_w = 1 − q_v + Φ_v | `[proved-here]` | — |
| L4 | Balance identity Σ_{w∈N(u)} p_w + ((1+λ)/λ)p_u − 1 = Φ_u | `[proved-here]` | L2,L3 |
| L5 | Shield form equivalence | `[proved-here]` | L2 |
| L6 | Equality family: clique-union/matching/isolated, per-component λ — exact zero slack, and Φ ≡ 0 there | `[proved-here]` | — |
| L7 | Caro–Wei limit: τ(λ) → Σ 1/(d_v+1), E|X| → α(G) as λ → ∞ | `[established]` (classical), limit argument rechecked | — |
| L8 | (main attack) second-order/Φ-balanced occupancy: status pending | `open` | — |
| L9 | Multivariate differential bound (DSSST conjectured strengthening) is FALSE; explicit witness + failure-region theorem | `[proved-here]` | — |
| L10 | All 33,867 labeled graphs on n ≤ 6 satisfy Conjecture A exactly, on a dense rational grid (machine-verified) | `[computational]` | — |
| L11 | Ratio-monotonicity (J1): r(λ) = E/τ non-decreasing ⟹ Conjecture A; verified exactly on all labeled n ≤ 6 | `[conjecture-ours]` + `[computational]` | L7 (for the λ→∞ end) |
| L12 | 356 structured family instances to n = 16 satisfy Conjecture A exactly (dense rational grids) | `[computational]` | — |
| L13 | All 2,097,152 labeled graphs on n = 7 satisfy Conjecture A (float sweep over 275 grid λ, exact certification of every per-λ minimum, global minimum, and every negative candidate) | `[computational]` | — |

## Text

### L1. Differential equivalence `[proved-here]`
For any fixed graph G and 0 < a < b, Conjecture A holds on [a,b] iff
F_G(λ) := log Z_G(λ) − Σ_v log(1+(d_v+1)λ)/(d_v+1) has non-negative derivative
on (a,b). Proof: Z_G is a polynomial in λ with strictly positive coefficients,
so Z_G > 0 and F_G is C¹ on (0,∞). Also Z = Σ_S λ^{|S|} so λZ' = Σ_S |S|λ^{|S|}
= Z·E|X|, i.e. E|X| = λZ'/Z.

F_G(λ) = log Z_G(λ) − Σ_v log(1+(d_v+1)λ)/(d_v+1).

F_G(λ) = ∫₀^λ [ E|X_t|/t − Σ_v 1/(1+(d_v+1)t) ] dt  since log Z(0) = 0, the sum
term vanishes at 0, and d/dλ log(1+cλ) = c/(1+cλ) with c = d_v+1 giving the
integrand Σ_v 1/(1+(d_v+1)t).

Hence F_G(λ) = ∫₀^λ [E|X_t| − τ(t)]/t dt with τ(t) = Σ_v t/(1+(d_v+1)t). A
direct derivative computation gives F'_G(λ) = Z'/Z − Σ_v 1/(1+(d_v+1)λ) =
(E(λ)/λ) − τ(λ)/λ = (E(λ) − τ(λ))/λ. Therefore F'_G(λ) ≥ 0 ⟺ E(λ) ≥ τ(λ);
the conjecture for all λ > 0 is exactly F'_G ≥ 0 on (0,∞); since F_G(0) = 0,
F'_G ≥ 0 is equivalent to F_G non-decreasing. ∎

**Remark (the logical gap).** Lee–Seo (arXiv:2602.02450) proves F_G ≥ 0 for all
λ ⟺ log Z ≥ Σ_v log(1+(d_v+1)λ)/(d_v+1) — the *integrated* form — for every
fugacity vector. Non-negativity never implies monotonicity; F_G ≥ 0 with
G(λ) := F dips is compatible with F'_G < 0 somewhere. Conversely F'_G ≥ 0
trivially implies F_G ≥ 0. So DSSST's Theorem 1 *implies Lee–Seo in the
sub-1/Δ regime only*, and the open conjecture is precisely the removal of the
fugacity cap — there is no known proof route from the integrated to the
differential form. (This remark contextualizes why extrapolating proofs from
small-λ bounds is not straightforward.)

### L2–L4. Marginal identities `[proved-here]`
Fix G and X ~ hard-core(λ). For vertex v, let Y_v = |X ∩ N(v)|.
Z(G−N(v)) configurations are exactly those with N(v) ∩ X = ∅. Factoring out
the state of v within G−N(v): Z(G−N(v)) = Z(G−N[v]) + λ Z(G−N[v]) = (1+λ) Z(G−N[v]).
Hence P(N(v)∩X=∅) = (1+λ)Z(G−N[v])/Z, while p_v = P(v∈X) = λ Z(G−N[v])/Z
(factorization on G−N[v]). Multiplying the first by λ: q_v·λ = p_v·(1+λ),
giving L2. ∎

Writing E Y_v = Σ_{w∼v} p_w and also E Y_v = Σ_{k≥1} k·P(Y_v=k) = P(Y_v≥1) +
Σ_{k≥2}(k−1)P(Y_v=k) = (1 − q_v) + Φ_v gives L3 (Φ_v ≥ 0 as a sum of
non-negative terms). ∎ L2+L3: Σ_{w∈N(u)} p_w = 1 − ((1+λ)/λ)p_u + Φ_u, i.e.
Σ_{w∈N(u)} p_w + ((1+λ)/λ)p_u − 1 = Φ_u. ∎

### L5. Shield form `[proved-here]`
Conjecture A ⟺ Σ_v p_v ≥ Σ_v λ/(1+(d_v+1)λ) ⟺ (multiply both sides by
(1+λ)/λ and use L2) Σ_v q_v ≥ Σ_v (1+λ)/(1+(d_v+1)λ). ∎

### L6. Equality family has exactly zero slack `[proved-here]`
(i) K_m at fugacity λ (m ≥ 1): independent sets are ∅ and singletons, so
Z = 1+mλ, E|X| = Σ_v p_v = m·λ/(1+mλ) = τ. Also Φ_v = 0 since N(v) is a clique
(Y_v ≥ 1 ⇒ Y_v = m−1... actually Y_v ∈ {0,1} as two occupied vertices must be
non-adjacent; N(v) is a clique so |X∩N(v)| ≤ 1), consistent with L4: Σ_{w∼v}p_w
+ ((1+λ)/λ)p_v − 1 = (m−1)λ/(1+mλ) + ((1+λ)/λ)·λ/(1+mλ) − 1 = (m−1)λ/(1+mλ) +
(1+λ)/(1+mλ) − 1 = (mλ + 1 + λ)/(1+mλ) − 1 = (1+mλ)/(1+mλ) − 1 = 0 = Φ_v. ∎
(ii) K₂ at λ: same computation with m=2. (iii) Disjoint union: Z multiplies,
E and τ are additive over components, and the equality on a union holds iff it
holds on each component with the respective component-constant fugacity. QED ∎

### L7. Large-λ limit recheck `[established]` (classical Caro–Wei; limit argument elementary)
As λ→∞: E|X| = Σ_v λ Z_{G−N[v]}/Z ~ Σ_v λ·λ^{α−1}/(M λ^{α}) where M = number of
max independent sets: E|X| → α. τ(λ) → Σ_v 1/(d_v+1). Caro–Wei: α ≥ Σ 1/(d_v+1).
The conjecture at large λ asserts E|X| ≥ τ(λ) → α ≥ Σ 1/(d_v+1): consistent, and
any *proof* of the conjecture directly yields a second proof of Caro–Wei. ∎

### L8. Main attack — status `open`
Target strategy (not yet a proof): combine L2–L5 with a second-order local
occupancy program that certifies Σ_v q_v ≥ Σ_v (1+λ)/(1+(d_v+1)λ) using, per
vertex u, the joint law of (X∩N(u)) beyond its marginals — the term Φ_u is the
exact measurable deficit between the linear LP and reality; on cliques Φ=0 and
the LP is tight; check numerically whether Σ Φ_u alone bounds the LP slack
excess from below (`[computational]` in progress, see results/ and experiments/lab.py).

### L9. The multivariate differential bound conjectured in arXiv:2605.05149 is false `[proved-here]`

`[established:local]` DSSST state: *"Strengthening the conjecture, we believe
that the multivariate version should hold for any 𝛌 in the positive orthant"*
(multivariate version: E_{G,𝛌}|I| ≥ Σ_u λ_u/(1+(d_u+1)λ_u) for ALL fugacity
vectors; their Theorem 1 proves it under λ_u < 1/Δ for all u).

**Theorem M (new).** That belief is false, and the minimal counterexample
carries 3 vertices. Concretely on G = P₃ = K_{1,2} with center (degree-2)
fugacity Λ and leaf fugacities b, c:

  Z = Λ + (1+b)(1+c);  E|X| = (Λ+s)/(Λ+q) where q=(1+b)(1+c),
  s = b(1+c)+c(1+b);  τ = Λ/(1+3Λ) + b/(1+2b) + c/(1+2c);

  d·slack/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)² < 0 whenever bc ≥ 1
  (empirically confirmed at every test point, e.g. bc=1, Λ=1: −1/16 exact);
  lim_{Λ→∞} slack = 2/3 − [ b/(1+2b) + c/(1+2c) ].

Hence for every b·c ≥ 1 with b/(1+2b) + c/(1+2c) > 2/3, the multivariate bound
fails for all sufficiently large Λ. **Explicit witness (hand-checkable, exact):**
(Λ, b, c) = (20, 3/4, 2): Z = 101/4, E|X| = 103/101, τ = 627/610.
E−τ = 103/101 − 627/610 = −497/61610 < 0.
(Steps: configs of K_{1,2}: ∅, {0}, {1}, {2}, {1,2} with weights
1, 20, 3/4, 2, (3/4)·2 ⇒ Z = 25.25; marginals p₀ = 20/Z(shrunk) via
G−N[0]=∅ ⇒ p₀ = 80/101; p₁ = (3/4)·3/Z = 9/101; p₂ = 2·(7/4)/Z = 14/101;
sum 103/101; τ: d(0)=2 ⇒ 20/61; leaves d=1 ⇒ (3/4)/(5/2) = 3/10,
2/5 ⇒ Σ = 1.027869…; difference exact −497/61610.)

Machine verification (two independent code paths agreeing exactly):
DP over subsets (`E_multi_slack`) and brute-force enumeration of all
2³ configurations (`brute_star`), both in `experiments/`. Cross-checks:
results/multivariate.json (scan tiers) and results/multivariate_theorem.json.

**Sharpness of the graph-size barrier:** for K₂ with arbitrary fugacities
(a, b) on its two vertices, direct algebra gives the exact identity
  σ(a,b) = (a+b)/(1+a+b) − a/(1+2a) − b/(1+2b)
         = (a−b)²/((1+a+b)(1+2a)(1+2b)) ≥ 0,
with equality exactly on the diagonal a = b (verified symbolically on six
sample pairs and consistent with L6: K₂ at constant fugacity is a clique
component).  So no multivariate counterexample exists below n = 3, and the
n = 3 witness shows the barrier exactly K_{1,2}.

**Heterogeneity anatomy (corrects an earlier draft of this entry; the earlier
text claimed that equal leaf fugacities never fail — that was wrong).** Setting
b = c = x in the limit slack gives 2/3 − 2x/(1+2x), which is negative precisely
when x > 1 (the inequality 2(1/3 − x/(1+2x)) ≥ 0 holds only for x ≤ 1; an
earlier version of this entry omitted that restriction, e.g. x = 5/4 gives
−1/21). The corrected anatomy:
  * Center-vs-leaf heterogeneity already suffices to break the multivariate
    strengthening: with equal leaves x > 1 the bound fails for all
    Λ > Λ*(x,x). Failure-region floor on the grid b,c ∈ {1/4,…,8}, bc ≥ 1,
    y > 2/3: (b,c) = (5/4, 5/4) with
    Λ* ∈ [10.1370920…, 10.1372152…] (rigorous dyadic bracket, exact slack
    evaluations); hand-checkable lattice witness
    (Λ,b,c) = (41/4, 5/4, 5/4): slack = −12/31115 < 0 exact, while
    (Λ,b,c) = (10, 5/4, 5/4): slack = +25/52297 > 0. This failure mode was
    already inside the n = 3 grid scan recorded in results/multivariate.json
    (e.g. (20, 5/4, 5/4): −3375/171227); the earlier reading that failures
    "require leaf-vs-leaf heterogeneity" was our misinterpretation of that
    data, now fixed.
  * What genuinely never fails: the univariate diagonal Λ = b = c (Conjecture
    A's own setting; machine-verified for n ≤ 6) and the boundary case x = 1,
    where the limit slack is exactly 0 and slack decreases strictly to it,
    staying positive for every finite Λ. Also (b,c) = (1/2, 2) (bc = 1 but
    y = 13/20 < 2/3) never fails despite unequal fugacities: the sharp
    condition for possible failure is y > 2/3 (monotone decrease additionally
    needs bc ≥ 1; both hold jointly or nothing happens beyond those).
So the failure is an off-uniform fugacity phenomenon; the univariate diagonal
is consistent with the conjecture, exactly as Conjecture A requires, while
DSSST's off-diagonal belief is refuted. QED ∎

### L9b. Failure-region map for Theorem M `[proved]` + `[computational]`
The threshold Λ*(b,c) is the positive root of the exact-rational quadratic
A2Λ² + A1Λ + A0 with A2 = 2 − 3y, A1 = (1+3s) − q − y(1+3q), A0 = s − yq
(`slack(Λ)·(Λ+q)·(1+3Λ) == A2Λ² + A1Λ + A0` verified exactly at sample points,
and slack(0+) = b²/((1+b)(1+2b)) + c²/((1+c)(1+2c)) > 0 — proved identity).
Bisection with exact slack evaluations gives rigorous dyadic brackets;
quadratic roots agree with bracket midpoints to ≲1e−13 `[computational]`.
Selected thresholds (midpoint ± bracket width ≲1e−15):
(b,c) = (5/4,5/4): Λ* ≈ 10.1372; (5/4,3/2) and (3/2,5/4): ≈ 10.2816;
(1,3/2): ≈ 10.7859; (3/2,3/2): ≈ 10.7924; (7/5,7/5): ≈ 10.3106;
(3/4,2): ≈ 14.2102; (2,2): ≈ 14.8102; (3/4,4): ≈ 19.0143; (1/2,3): ≈ 46.4635.
Never-fail boundary cases: (1,1) (limit exactly 2/3 = y); (1/2,2) (y < 2/3).
On the grid, 938 pairs can fail, 41 never fail.
Scripts: `experiments/multivariate_theorem.py`; output:
`results/multivariate_theorem.json`, `results/multivariate.json`.

Corollaries:
- The cap λ_u < 1/Δ in DSSST Theorem 1 is not merely proof-technique
  conservative; the strongest form of their multivariate extension belief is
  wrong. Any "cap removal" program must at least restrict e.g. to
  min_u λ_u / max_u λ_u bounded below (future work).
- Conjecture A (univariate) must be attacked by methods that exploit equal
  fugacities; heterogeneous-local-occupancy certifications alone cannot prove
  it beyond 1/Δ without extra structure, because their own conjectured target
  is unattainable in the strong multivariate form.

### L10. Exhaustive small-graph verification of Conjecture A `[computational]`
All 33,867 labeled graphs on n ≤ 6 verified in exact rational arithmetic:
E|X| ≥ Σ_v λ/(1+(d_v+1)λ) at every point of a fine grid
(λ = k/64, k/4 shrinking into per-Δ crossings k/(8Δ)·… and up to λ = 100).
No violation. Additionally the equality-family graphs (disjoint cliques,
matchings, isolated vertices) show identically zero slack as L6 predicts.
(Note: an earlier draft of this entry and of the lab header said "65,536";
the correct exhaustive count over n ≤ 6 is Σ_{n≤6} 2^{C(n,2)} = 33,867 —
the runs themselves were always exhaustive, only the label was wrong.)
Script: `experiments/lab.py --tier labeled6exact`; output:
`results/labeled6exact.json`.

### L11. Ratio-monotonicity conjecture (J1) and its n ≤ 6 verification `[conjecture-ours]` + `[computational]`
**Conjecture J1 [open, posed here].** For every graph G,
  r(λ) := E_{G,λ}|X| / τ_{G,λ} = E|X| / Σ_v λ/(1+(d_v+1)λ) is non-decreasing
from 0 < λ₁ < λ₂ (τ > 0 always, so the ratio is well-defined).

**Why J1 implies Conjecture A** `[proved, elementary]`: expanding at λ = 0,
Z_G = 1 + nλ + (C(n,2)−|E|)λ² + O(λ³) (size-2 independent sets are exactly the
non-adjacent pairs) and Z_{G−N[v]} = 1 + (n−1−d_v)λ + O(λ²) (singletons of
G−N[v]), so p_v = λZ_{G−N[v]}/Z = λ[1 − (d_v+1)λ + O(λ²)] and BOTH
  E|X| = nλ − (2|E|+n)λ² + O(λ³)  and  τ(λ) = Σ_v λ/(1+(d_v+1)λ) = nλ − (2|E|+n)λ² + O(λ³),
agreeing through second order: r(0+) = 1 with r(λ) = 1 + O(λ²) as λ ↓ 0.
So J1 (r non-decreasing) ⟹ r(λ) ≥ 1 = r(0+) for all λ ⟹ E ≥ τ, which is
Conjecture A. At the other end, r(∞) = α(G)/Σ_v 1/(d_v+1) ≥ 1 by Caro–Wei
`[established]` — so the endpoints are ≥ 1 and J1 is a genuine strengthening
interpolation between them.

**Evidence (exact, exhaustive to n = 6)** `[computational]`: all 33,867 labeled
graphs on n ≤ 6 over a 42-point grid (λ ∈ {1/128, 1/64, k/16 … 2, 7, 10, 14,
21, 28, 40, 70, 100}): 1,388,547 adjacent ratio pairs, ZERO violations.
Margin: the smallest positive increment observed is
468041672864/16003591824810979 ≈ 2.92e−5 (graph P₃ + 3 isolated vertices at
λ = 1/64 — increments are small near 0 for every graph by design, since
r(λ) = 1 + O(λ²)).
**Zero-increment census (matches L6 exactly)**: exactly 278 graphs have
constant ratio across the whole grid; all 278 are cluster graphs (disjoint
unions of cliques; on n ≤ 6 these are Σ_{n≤6} B(n) = 1+2+5+15+52+203 = 278
graphs, matchings included since K₂ is a clique), and each has E = τ
identically `[proved-here, L6]`. So r is EXPECTED strictly increasing exactly
off the equality family: no near-violations anywhere else.
Script: `experiments/j1_ratio.py --tier n6exact`; output:
`results/j1_n6exact.json`.

**n = 7 extension** `[computational]`: all 2,097,152 labeled graphs on 7
vertices, saturable float64 subset-DP (same corrected protocol as L13;
runtime self-check of r against the exact reference, worst 2.2e−16) over the
42-point grid: adjacent-pair ratio tracking found ZERO asserted drops
(float wiggle stays ≤ 6.7e−16, inside the 1e−9 tolerance, so nothing required
exact tie-ups and none was needed). Output: `results/j1_n7float.json`.
So J1 evidence now spans: all labeled graphs n ≤ 6 EXACT with zero violations
(above) and all labeled n = 7 in the certified float protocol.
Caveat kept honest: the n = 7 J1 scan is float-sweep evidence with an exact
reference check on structural probes, not an exhaustive Fraction sweep.

### L12. Structured families to n = 16, exact rationals `[computational]`
356 structured instances each swept in exact rational arithmetic over the base
grid plus the per-Δ crossing grid for their own Δ, up to λ = 100:
paths P₃–P₁₆; cycles C₃–C₁₆; stars K_{1,m} (1 ≤ m ≤ 15); double stars
DS_{a,b} (0 ≤ a,b ≤ 7, a+b ≤ 13, not both 0); clique-with-tails
K_m·rep×P_L (8 configs); complete bipartite Kb_{a,b} (1 ≤ a,b ≤ 8, ab ≤ 60);
"chain" bipartite chains (a = 5,6,7); windmills (k = 2..7); C5-blowups
C5×t (t = 1,2,3); and 168 deterministic seeded random graphs
(seed 20261022: G(n,½) for n ∈ {11,12,13} × 40 reps, G(12,0.2) and G(14,0.3)
× 24 reps each). Every edge mask is recorded in the output.

Result: **no counterexample** among all 356. Sensible internal structure:
each instance's minimum slack sits at λ = 1/128 (356/356), exactly the small-λ
λ³-regime behavior predicted by the L11 second-order analysis; slack is
identically zero on the grid only for the clique members C₃ = K₃, K_{1,1} = K₂,
Kb_{1,1} = K₂ — precisely the L6 equality family; the smallest positive minima
(66/142788035 ≈ 4.6e−7) all belong to P₃ = K_{1,2} in its five namings
(DS_0_1, DS_1_0, K_1_2, Kb1_2, Kb2_1), the board-recognized pressure point.
The C5×t instance machine-validates the wrap-around edge-index fix
(explicit (min,max) swap noted in the code).

Machine evidence: `results/families.json`; script
`experiments/lab.py --tier families`. Together with L10 (exhaustive n ≤ 6)
and L9 (P₃ dichotomy) this is the strongest E ≥ τ evidence short of the full
labeled n = 7 sweep.

### L13. Labeled n = 7 exhaustive sweep: float protocol with exact certification `[computational]`
All 2,097,152 labeled graphs on n = 7 over a 275-point λ grid (base grid
k/64, k/4, integers 7–100, 1/128, plus per-Δ crossings k/(8Δ) for Δ = 2..6).
Protocol (v2, after the v1 defects documented below): float64 subset-DP with
DESCENDING Horner; runtime self-check of the vectorized E and τ against the
exact rational reference on five structural graphs (worst discrepancy
8.9e−16); thin instances census-counted per λ (not stored) because near 0 the
slack is Θ(λ³) and thinness is generic; exact Fraction tie-ups for (i) every
per-λ minimum (275), (ii) the global minimum, (iii) every negative candidate
(float slack < −1e-9); memory watchdog aborting at 6 GB; full log in
results/labeled7float.log.

**Result: NO counterexample.** Verdict string: "NO COUNTEREXAMPLE (float
sweep; every per-lambda minimum and every negative candidate verified
exactly)". All 276 exact tie-ups have slack exactly 0; negative candidates: 0
(per-instance float slack never went below −2.22e−15 = one ulp of float64);
Lee–Seo F-negative flags: 0 (no certified Fval fell below −1e-9).

Built-in consistency checks (strong):
  * The thin census equals exactly 877 at EVERY one of the 275 grid λ —
    877 = Bell(7) = the exact number of disjoint-clique-union (cluster) graphs
    on 7 vertices, i.e. precisely the L6 equality family, whose slack is
    exactly 0 for every λ. The sweep rediscovers the equality family from
    first principles at every λ.
  * The float global minimum, −2.22e−15 (one ulp), sits on edge mask 96
    (edges (0,6) and (1,2): two disjoint K₂'s + isolated vertices) at λ = 4/3 —
    an equality-family member whose exact slack is 0 (tie-up certified).
  * Runtime self-check green (worst |E_float − E_exact| = 8.88e−16).

v1 defects (disclosed, superseded): reversed Horner (Σ c_k λ^{7−k} instead of
Σ c_k λ^k), which both produced garbage slacks (float "global min" −1.2 as a
pure artifact) and, through the thin-flood, grew a ~250M-entry flag list
(≈39 GB) that thrashed its 16 GB host to 2% CPU. v2 fixes both, adds the
self-check/watchdog, and is the basis of everything quoted here.

Script: `experiments/lab.py --tier labeled7float`; output:
`results/labeled7float.json` (+ `results/labeled7float.log`).
Status: with L10 (n ≤ 6, exact) and L13, Conjecture A is machine-verified
exhaustively for all labeled graphs to n = 7 and on structured families to
n = 16; the conjecture itself remains open beyond.

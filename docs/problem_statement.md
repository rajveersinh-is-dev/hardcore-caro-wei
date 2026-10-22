# Problem statement and state of the art

All quotes below are verbatim from the cited sources (provenance: HTML sources
of arXiv listings fetched 2026-10-22; local copies transcribed into
`results/verbatim/`). Claim categories follow README.

---

## 1. The target: Conjecture A — verbatim `[established:local]`

Source: E. Davies, R. Kang, ***The hard-core model in graph theory***
(arXiv:2501.03379v2, book-chapter survey; §8 *Open problems*).

Context in source (preceding the conjecture): *"Given λ>0, let
f_λ(d)=λ/(1+(d+1)λ)... For a graph G of maximum degree Δ, the occupancy
fraction of the hard-core model at fugacity λ satisfies α_G(λ) ≥ f_λ(Δ), and
that this is sharp when G is a disjoint union of K_{Δ+1}s. We propose the
following conjecture."*

> ###### Conjecture A
> With f_λ as above, let X be a random independent set in a graph G=(V,E),
> chosen according to the hard-core model at fugacity λ. Then
>
>  **E|X| ≥ Σ_{v∈V} f_λ(deg(v))**,  i.e.  E|X| ≥ Σ_{v∈V} λ/(1+(deg(v)+1)λ).

Source context after the conjecture: *"As f_λ is convex, this summation is
bounded from below by f_λ(deg-bar(G))·|V|... Thus, Conjecture A is a stronger
form of the first occupancy fraction bound we gave, while remaining sharp when
G is a disjoint union of complete graphs. Its proof would moreover
simultaneously refine and strengthen the bound in (8.6), the Caro–Wei theorem,
and an analogous lower bound on log Z_G(λ) given by Sah, Sawhney, Stoner and
Zhao [68, Theorem 1.7]. Conjecture A implies the latter result by
integration."*

**Setting [established:local]**: hard-core(λ) measure on independent sets:
P(X = I) ∝ λ^{|I|}; Z_G(λ) = Σ_{I independent} λ^{|I|};
E|X| = Σ_v P(v ∈ X) = Σ_v λ·Z(G−N[v])/Z(G).

---

## 2. Strongest published partial results (all verbatim-checked)

### 2.1 DSSST, Theorem 1 — multivariate, λ_u < 1/Δ `[established:local]`

Source: E. Davies, J. Singh Sandhu, J. Seo, B. Tan, *Degree-sequence bounds for
independent sets via multivariate local occupancy* (arXiv:2605.05149v1, 6 May
2026; revised 24 Aug 2026), Theorem 1:

> ###### Theorem 1
> Let G be a graph of maximum degree Δ. Let 𝛌∈[0,∞)^{V(G)} be such that
> λ_u < 1/Δ for all u∈V(G). Then
> **E_{G,𝛌}|I| ≥ Σ_{u∈V(G)} λ_u/(1+(d_u+1)λ_u)**.

Do not confound: source text states *"Theorem 1 gives the best-known progress
towards a conjecture of the first author and Kang [13, Conj. A] which states
that the bound holds when 𝛌=λ·1 for any λ>0"* and *"those results [Lee–Seo,
SSSZ] hold for all (nonnegative real) fugacities, however, so via Theorem 1 one
only recovers these bounds subject to the stated upper bound on the
fugacities"*, and *"the upper bound on the entries of 𝛌 can be removed."*
The removal belief, in its strongest reading — the same bound for EVERY
fugacity vector in the positive orthant — is **false** `[proved-here]`
(Theorem M, `docs/proof_ledger.md` L9: witness P₃ = K_{1,2} at
(Λ,b,c) = (20, 3/4, 2), slack −497/61610 < 0 exactly; failure-region theory
L9b). What DSSST's Theorem 1 remains is the best-known true statement in its
regime; only the unrestricted strengthening is refuted.

### 2.2 Lee–Seo integrated multivariate partition function `[established:local-as-cited]`

Source as cited inside arXiv:2605.05149: Lee–Seo (arXiv:2602.02450), Thm 1.1:
for **all** fugacity vectors 𝛌 ∈ [0,∞)^{V},
Z_G(𝛌) ≥ Π_{v∈V} (1+(d_v+1)λ_v)^{1/(d_v+1)},
equality iff (per component: constant λ + component is a clique) — the equality
characterization `[established:local]` (checked from the source in a previous
session; re-verified on our equality-family numerics below). In the univariate
set λ·1 this was Sah–Sawhney–Stoner–Zhao, Thm 1.7 `[established:local-as-cited]`.

**Crucial logical point `[proved-here]`:** Conjecture A ⟺
F_G(λ) := log Z_G(λ) − Σ_v log(1+(d_v+1)λ)/(d_v+1) is non-decreasing in λ.
Lee–Seo establishes only F_G ≥ 0; non-negativity is strictly weaker than
monotonicity, and no implication either way is known to us — the gap between
them is *exactly* Conjecture A. (Full proof in proof ledger, L1.)

### 2.3 Davies–Sandhu–Tan via induction on LP bounds `[established:local]`

Survey v2, *Notes added*: *"Also in May 2025, Davies, Sandhu and Tan [34] ...
established the conjecture in graphs of maximum degree Δ for values
λ ≤ 3/(Δ+1)² (alternatively, for each n≥1 the conjecture holds in all
n-vertex graphs for λ ≤ 3/n²)."* Source: arXiv:2505.13396.
Furthermore DSSST §1.1 records: *"While the third author [Seo] showed that the
induction technique gives the univariate version of Theorem 1 up to λ=c/Δ for
some absolute constant c, the analysis is not straightforward and we do not see
how to get c close to 1."* `[established:local-as-cited]`

### 2.4 DSSST Theorem 2 (locally sparse graphs) `[established:local]`

Same source as 2.1: For graphs with mad(G[N(u)]) ≤ b for every u, there is
c = c(b) ∈ (0,1) (c(0) = 0.109597; c(b) = 0.0896883/b for b ≥ 1) such that for
0 < λ < c/Δ, E ≥ Σ_u 1/(β_u + d_u γ_u) with Lambert-W-type β, γ — a degree-sequence
generalization of Shearer's bound, not of the Conjecture-A form directly.

### 2.5 DSSST §6 — why the linear LP fails: verbatim `[established:local]`

> One cannot rely on the local occupancy LP (2) alone for arbitrarily large
> fugacities. The smallest graph which is not a union of complete graphs is
> G=K_{1,2}, and this already provides a counterexample. For 𝛌=(7/5,7/5,7/5)
> and the local occupancy parameters from Proposition 5, it is easy to check
> that when the vertex of degree 2 is first in the indexing order, x=(1,0,0)^T
> is feasible in the LP built from K_{1,2} (in fact, it is optimal). At this x
> the objective value is 1, but the function we hope to show is a lower bound
> on the expected size of an independent set evaluates to 497/494 > 1.
> Overcoming this loss in the LP relaxation in the case of heterogeneous
> degrees and large fugacities is a problem for future work.

Hand-verified by us (exact rationals): on P3 = K_{1,2} at λ = 7/5,
Z = 179/25, E|X| = 203/179, τ = 497/494, slack = 11319/88426 ≈ 0.128 > 0.
LP certificates only E ≥ 1 < 497/494. `[computational]` + `[established:local]`

---

## 3. Equivalences and identities proved here (setting up the attack)

Everything below is `[proved-here]`; full proofs in `docs/proof_ledger.md`
(L1–L8). Let G have n vertices, X ~ hard-core(λ), p_v = P(v∈X),
d_v = deg_G(v), N(v) the open neighborhood, Y_v = |X ∩ N(v)|,
q_v := P(Y_v = 0) = P(N(v)∩X = ∅), and

  Φ_v := Σ_{k≥2} (k−1)·P(Y_v = k) ≥ 0.

**Fact A (q–p conversion).** q_v = ((1+λ)/λ)·p_v  (cf. Z(G−N(v)) = (1+λ)Z(G−N[v])).

**Fact B (surplus identity).** Σ_{w∼v} p_w = E Y_v = 1 − q_v + Φ_v.

**Fact C (balance identity).** Σ_{w∈N(u)} p_w + ((1+λ)/λ)·p_u − 1 = Φ_u.

**Equivalent form 1 (differential).** Conjecture A at a fixed λ ⟺
F_G(λ) ≥ (F at all smaller λ points), and for all λ simultaneously ⟺ F_G is
non-decreasing on (0,∞); indeed F_G(λ) = ∫₀^λ (E|X_t|/t − Σ_v 1/(1+(d_v+1)t)) dt
and F'_G(λ) = (E(λ) − τ(λ))/λ with τ(λ) := Σ_v λ/(1+(d_v+1)λ).

**Equivalent form 2 (shield).** Conjecture A ⟺ Σ_v q_v ≥ Σ_v (1+λ)/(1+(d_v+1)λ).

**Equality forcing `[established:local]`+`[computational]`.** On every
component that is a clique K_m with its own fugacity λ: Z = 1+mλ, E = mλ/(1+mλ)
= Σ_v λ/(1+(m+1−1)λ)·... equality E|X| = τ exactly, and Φ_v = 0, and q_v =
(1+λ)/(1+mλ) exactly. Hence **any proof must produce exactly zero slack on
disjoint unions of cliques** (with λ constant per component), on matchings
(K₂), and on isolated vertices — the equality family. See L6 for the exact
statement and proof of the equality family (L9 is the unrelated multivariate
counterexample).

---

## 4. The open regime, precisely

```
known true (univariate):  0 < λ ≤ 3/(Δ+1)²      [DST 2025]
known true (univariate):  λ ≤ c/Δ, c absolute, method "not straightforward" [Seo, as cited]
known true (multivariate): λ_u < 1/Δ ∀u          [DSSST 2026]
REFUTED (multivariate):    ∀λ_u ≥ 0 unconditionally  [Theorem M, this work: P₃ witness]
open (univariate):         λ ≥ ~1/Δ              ← CONJECTURE A BEYOND DSSST
open (multivariate):       which validity regions beyond λ_u < 1/Δ? (e.g. ratio
                           conditions min_u λ_u / max_u λ_u near 1) — Theorem M
                           shows some extra structure must be assumed
limit cases:               τ(λ→∞) vs Caro–Wei:  α(G) ≥ Σ_v 1/(d_v+1)   [established]
```

Note the interesting structural tension: as λ→∞ the conjecture's right side
tends to Σ 1/(d_v+1) and E|X| → α(G); so the large-fugacity regime *evaluates
to* Caro–Wei plus a control of convergence. Any proof must (a) be exactly
tight on clique-unions, and (b) control the transient regime where
λ·Δ = Θ of 1.

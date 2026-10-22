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

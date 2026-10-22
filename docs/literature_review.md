# Literature review

All `[claim categories]` per README. Core primary sources with verbatim text in
`results/verbatim/`.

1. **Davies–Kang survey** (arXiv:2501.03379v2, Jan 2025; v2 notes Sept 2025-ish).
   Defines local occupancy, proves occupancy-fraction bounds f_λ(Δ), surveys
   triangle-free/K₄-free regimes, and poses Conjectures A, B, C (§8). Notes
   added list 2025 developments (Buys–van den Heuvel–Kang March 2025; Klartag
   April 2025; Campos–Jenssen–Michelen–Sahasrabudhe May 2025 R(3,k);
   Davies–Sandhu–Tan May 2025: Conj. A for λ ≤ 3/(Δ+1)²). `[established:local]`

2. **Sah–Sawhney–Stoner–Zhao** Thm 1.7: univariate integrated bound
   log Z_G(λ) ≥ Σ_v (1/(d_v+1))·log(1+(d_v+1)λ). As cited by survey & DSSST.
   `[established:local-as-cited]`

3. **Lee–Seo** (arXiv:2602.02450, Thm 1.1): multivariate partition function
   lower bound for ALL fugacities; equality iff per-component constant λ and
   clique. As cited by DSSST. `[established:local-as-cited]`

4. **Davies–Sandhu–Tan** (arXiv:2505.13396, May 2025): Conjecture A for
   λ ≤ 3/(Δ+1)² via induction on local-occupancy-type bounds; §4 documents a
   false analogue generalization (upper-bound version). `[established:local]`

5. **Davies–Sandhu–Seo–Tan** (arXiv:2605.05149, May 2026, rev. Aug 2026):
   Theorem 1 (`λ_u < 1/Δ` multivariate, spectral local occupancy, no induction,
   bypasses cluster-expansion radius λ < ((Δ−1)/Δ)^{Δ−1} ~ 1/(eΔ)); Theorem 2
   (locally sparse, mad(G[N(u)]) ≤ b, λ < c(b)/Δ); §6: LP failure on K_{1,2}
   at λ = 7/5; Seo's [30] induction extends univariate to c/Δ "not
   straightforward" and "we do not see how to get c close to 1".
   `[established:local]`

6. **Classical**: Caro–Wei α(G) ≥ Σ_v 1/(d_v+1) (`[established]`);
   Khintchine/local occupancy for hard-core (Bennett, Davies); Shearer's bound
   for triangle-free R(3,k) (survey §4); cluster expansion tight radius
   ((Δ−1)^{Δ−1}/Δ^Δ ~ 1/(eΔ)) hooking small-λ methods
   (`[established:local-as-cited]`).

## What the field believes (`[conjecture]` or `[heuristic]`)

- DSSST believe the multivariate bound removes the fugacity cap entirely
  (`[conjecture]`).
- The survey believes single-vertex-fugacity version Conjecture A for all λ
  (`[conjecture]`), and that proving it would refine occupancy fraction,
  Caro–Wei, and SSSZ/Lee–Seo simultaneously (`[heuristic]`).

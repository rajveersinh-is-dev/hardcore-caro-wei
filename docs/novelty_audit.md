# Novelty audit

**Last checked: 2026-10-22** (fresh literature pass). Sources consulted live:
Semantic Scholar citation lists for `arXiv:2501.03379` (13 citing papers
retrieved), `arXiv:2605.05149` (1 citing paper), `arXiv:2505.13396` (6 citing
papers); arXiv abstract pages for each; **full text** of `arXiv:2609.04654`
(the only paper citing 2605.05149) checked directly, including a full-text
search for "conjecture" (zero occurrences) and manual reading of the passage
surrounding its citation of DSSST.

## Prior-work comparison table

| Idea / claim in this project | Closest prior work | Delta | Category |
|---|---|---|---|
| **Theorem M**: DSSST's belief that the multivariate differential bound `E_{G,λ}|X| ≥ Σ_u λ_u/(1+(d_u+1)λ_u)` holds on the whole positive orthant is FALSE; minimal counterexample P₃ = K_{1,2}; explicit witness `(20, 3/4, 2)`: slack −497/61610; failure-region floor witness `(41/4, 5/4, 5/4)`: slack −12/31115 | DSSST (2605.05149, Thm 1 + §6) *state the belief* ("we believe that the multivariate version should hold for any 𝛌 in the positive orthant") and prove it only under `λ_u < 1/Δ`. Their §6 exhibits an LP gap on K_{1,2} at λ = 7/5 (LP bound 1 < τ = 497/494) but **does not exhibit a violation of the conjectured bound itself** | The belief is refuted; failure region mapped by exact thresholds Λ*(b,c). The only citing paper of DSSST (Ewan Davies, 2609.04654, Sep 2026) does not refute, contest, or even mention the belief; its text contains zero occurrences of "conjecture" | `[proved-here]` + `[computational]` |
| Threshold calculus for the failure region: slack(Λ; b,c) strictly decreasing when bc ≥ 1 (exact derivative `(1−bc)/(Λ+q)² − 1/(1+3Λ)²`), slack(0+) = Σ b²/((1+b)(1+2b)) > 0, limit 2/3 − y, unique threshold = positive root of an exact-rational quadratic, verified by an exact coefficient identity | none known to us (DSSST/DST do not analyze failure onset; no threshold notion appears in the checked literature) | new analysis type: sharp onset computation with rigorous dyadic brackets | `[proved-here]` + `[computational]` |
| P₃ dichotomy candidate: bound fails on K_{1,2} ⟺ (bc ≥ 1 AND y > 2/3) | none | the bc ≥ 1 & y > 2/3 direction is proved; the bc < 1 non-failure direction rests on proved weak-facts (A₂ > 0, slack(0+) > 0, positive limit) + grid-wide discriminant check | mixed: half `[proved]`, half `[computational, open]` |
| **J1** (ratio monotonicity): r(λ) = E/τ non-decreasing ⟹ Conjecture A | none known: prior literature bounds E|X| pointwise; no monotonicity-in-λ of the slack/ratio is proposed anywhere checked | new conjecture, with the two-endpoint verification (r(0+) = 1 proved by a matched second-order expansion; r(∞) ≥ 1 by Caro–Wei) | `[conjecture-ours]` |
| J1 exact verification: all 33,867 labeled n ≤ 6 graphs, 1,388,547 adjacent pairs, 0 violations; margin 2.92e−5; zero-increment census = exactly the 278 cluster graphs = Σ_{n≤6} Bell(n) (matches L6) | DSSST/DST verify nothing numerically (proof papers) | first exhaustive small-graph exact sweep for this conjecture family | `[computational]` |
| Differential equivalence (Conjecture A ⟺ F_G non-decreasing) and the integrated/differential gap remark | Lee–Seo (2602.02450) prove the *integrated* bound `Z ≥ ∏(1+(d_i+1)λ_i)^{1/(d_i+1)}` for all vectors; 2608.17920 proves the *vertex-inhomogeneous integrated* version for all vector collections | The gap: F ≥ 0 does not imply F' ≥ 0. Our Theorem M now *demonstrates* the gap concretely: integrated heterogeneous form TRUE (Lee–Seo '26), differential heterogeneous form FALSE (ours). This is the cleanest framing of both papers | `[proved-here]` |
| Shield form, Φ_v balance identity, equality family L6 | DSSST §6 exhibits an LP gap on K_{1,2}; no exact Φ identity appears in the checked sources | exact packaging; Φ ≡ 0 ⟺ N(v) clique; equality family characterized and machine-censused (278/278) | `[proved-here]` |
| Exhaustive sweeps: all 33,867 labeled n ≤ 6 graphs (exact), all 2,097,152 labeled n = 7 graphs (float + exact tie-ups), structured families to n = 16 | Davies (2609.04654) describes occupancy-method bounds as restricted to small λ; no exhaustive sweeps exist in the checked literature | adversarial-first verification incl. thin-instance exact tie-up protocol | `[computational]` |
| Contextual note: Lee–Seo (2602.02450) state their key technical steps were obtained with "a custom mathematical research agent built on top of Gemini Deep Think" | — | precedent for agent-assisted mathematics research reported by the source itself; we cite it only as printed in their abstract; independent of our claims | context |

## Citation-graph novelty argument (strongest form)

1. DSSST (2605.05149, May 2026) is cited — per Semantic Scholar, full list —
   by exactly **one** paper: `arXiv:2609.04654` (E. Davies, 4 Sep 2026).
   We read that paper's full text. It cites DSSST once, in §1.2, incidentally:
   *"A recent development of the occupancy method [17, 16] gives bounds on the
   expected size... restricted to such small λ..."* — and moves on to its own
   (integrated, log Z-based) bounds that hold throughout the positive orthant.
   The full text contains **no occurrence of the word "conjecture"** and hence
   does not mention, test, or refute DSSST's off-diagonal belief, nor
   Conjecture A (Davies–Kang, 2501.03379 v2 §8 — the conjecture itself remains
   open in the literature as of this check).
2. DST (2505.13396) citers: 2610.22098 (forest log-concavity), 2609.04654
   (above), 2605.05149 (DSSST, self-line), 2604.01717 (variance fraction
   lower bounds — a different quantity; it proves a variance-fraction
   conjecture of Davies–Jenssen–Perkins–Roberts), 2602.02450 (Lee–Seo
   integrated), 2501.03379 (the survey itself). None resolves Conjecture A
   beyond DST's own `λ ≤ 3/(Δ+1)²` univariate regime.
3. The remaining citer list of 2501.03379 (2610.23824 online coloring,
   2609.10978 fractional DP-colorings, 2608.17920 antiferromagnetic
   clique-minimization, 2603.14427 Borodin–Kostochka, 2511.17191
   K_{t,t,t}-free colorings/random independent sets, 2503.10002,
   2501.18238, and pre-2026 items) — all invoke the survey for hard-core
   background; none targets the §8 conjecture.

**Conclusion:** as of 2026-10-22 we find **no** published refutation of DSSST's
multivariate strengthening, **no** published proof or attack on Conjecture A
beyond the known partial regimes, and **no** prior statement of the ratio
monotonicity conjecture J1. The two headline contributions (Theorem M with its
failure region; J1 with its exhaustive n ≤ 6 verification) are novel.

## Honesty caveats

- "None known to us" is bounded by the search performed (citation lists +
  arXiv abstracts + full text of the DSSST citer + targeted web searches);
  this cannot exclude unpublished work or papers not citing the targets.
- DSSST's offending sentence is an informal belief printed in their §6; what
  we precisely refute is the natural formal reading we restate as
  Conjecture M₀ in the problem statement. If the authors intended a weaker
  reading, Theorem M is best read as delimiting the space of possible
  readings — every reading we can formalize that extends past the proved
  `λ_u < 1/Δ` diagonal region fails on P₃ by Theorem M.
- The bc < 1 half of the P₃ dichotomy is computational evidence, not proof;
  the ledger entry L9b separates the two halves with explicit labels.

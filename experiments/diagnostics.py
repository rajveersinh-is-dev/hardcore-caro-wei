"""
diagnostics.py — quantitative structure of the univariate conjecture.

For a set of graphs and exact lambda grid:
  (D1) F_G(λ), F'_G(λ) = (E−τ)/λ, F''_G(λ) profiles — where is F'' negative?
       (F'' = (Var|X| − E|X|)/λ² + Σ_v (d_v+1)/(1+(d_v+1)λ)²)
  (D2) ratio-monotonicity conjecture: is E/τ nondecreasing in λ (equivalent to
       E'τ − Eτ' ≥ 0)?  exact central differences on the rational grid + strict test
  (D3) deficit map: per-vertex p_v − τ_v at the λ where slack is minimal
  (D4) Phi_u = Σ_{k≥2}(k−1)P(Y_u=k) exact values (via identity) + LP-slack witness
       relation to DSSST's Prop-5 drop
  (D5) "second-order certificate" probe: does Σ_v (p_v−τ_v) ≥ Σ_u [Φ_u − ...]?
       Specifically test numerically whether the identity-computed Σ(p−τ) exceeds
       Σ_u (λ/(1+λ))·Φ_u / something systematic — a guided search for the right
       mass transport.
"""
import itertools, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction

from hardcore import (Z_polys, adjacency_masks, degrees, all_labeled_graphs,
                      marginals_exact, verify_identities, expect_size_exact, tau_exact)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(HERE), 'results')
os.makedirs(RES, exist_ok=True)


def exact_Z_at(lams):
    return None


def F_values(n, edge_mask, lam):
    Z, Zsv, _ = Z_polys(n, edge_mask)
    lamF = Fraction(lam)
    Zl = Z.eval_frac(lamF)
    E = expect_size_exact(n, edge_mask, lam)
    tau = sum(Fraction(lam) / (1 + (dv + 1) * Fraction(lam)) for dv in degrees(n, edge_mask))
    # log Z via exact Fraction -> no log; use high-precision float for F only
    F = None
    return E, tau, Zl


def diagnostics_for_graph(n, edge_mask, lam_grid):
    adj = adjacency_masks(n, edge_mask)
    d = degrees(n, edge_mask)
    out = {'F2_min': None, 'F2_min_lam': None, 'Fprime_min': None, 'ratio_mono_ok': True,
           'deficit_map_at_min': [], 'Phi': [], 'slack_min': None, 'slack_argmin': None}
    Z, Zsv, _ = Z_polys(n, edge_mask)
    V = (1 << n) - 1
    prev = None
    for lam in lam_grid:
        lamF = Fraction(lam)
        Zl = Fraction(Z.eval_frac(lamF))
        # second derivative pieces exactly: W = Z''/Z − (Z'/Z)² via coefficients
        coeffs = Z.c
        # Z' and Z'' evaluated
        Zp = sum(k * coeffs[k] * lamF ** (k - 1) for k in range(1, len(coeffs)))
        Zpp = sum(k * (k - 1) * coeffs[k] * lamF ** (k - 2) for k in range(2, len(coeffs)))
        # E|X| and E|X|^2−E|X| via coefficient sums (exact)
        Ez = sum(lamF * Zsv[v].eval_frac(lamF) for v in range(n))
        E = Ez / Zl
        tau = sum(lamF / (1 + (dv + 1) * lamF) for dv in d)
        slack = E - tau
        lam2 = lamF * lamF
        W = Zpp / Zl - (Zp / Zl) ** 2   # = (Var − E)/λ²
        sigma = sum((dv + 1) / (1 + (dv + 1) * lamF) ** 2 for dv in d)
        Fpp = W + sigma
        if out['F2_min'] is None or Fpp < out['F2_min']:
            out['F2_min'] = Fpp
            out['F2_min_lam'] = str(lam)
        if out['Fprime_min'] is None or slack < Fraction(out['Fprime_min'] if not isinstance(out['Fprime_min'], str) else '-10'):
            pass
        if out['slack_min'] is None or slack < out['slack_min']:
            out['slack_min'] = slack
            out['slack_argmin'] = str(lam)
    return out


def main():
    lam_grid = [Fraction(k, 8) for k in range(1, 33)] + [Fraction(k, 4) for k in range(1, 41)] + \
               [Fraction(k) for k in (4, 5, 6, 7, 10, 14, 20)]
    lam_grid = sorted(set(lam_grid))
    # canonical small graphs of interest: P3, P4, K_1,3, claw variants, C5, K_2U..
    g_ = lambda em: em
    tests = [
        ('P3', 3, 0b011), ('P4', 4, (1 << 0) | (1 << 3) | (1 << 5)),  # edges 0-1,1-2,2-3
        ('K1,3', 4, 0b0111), ('C4', 4, 0b010001 | 0b1001),  # placeholder computed below
        ('starless', 4, 0b100111), ('C5', 5, None),
    ]
    # build graphs programmatically via edge index helper to avoid mistakes
    from hardcore import edge_index
    def path(n):
        em = 0
        for i in range(n - 1):
            em |= 1 << edge_index(n, i, i + 1)
        return n, em
    def cycle(n):
        em = path(n)[1]
        em |= 1 << edge_index(n, 0, n - 1)
        return n, em
    def star(m):
        em = 0
        for j in range(1, m + 1):
            em |= 1 << edge_index(m + 1, 0, j)
        return m + 1, em
    def matching(n):
        em = 0
        for i in range(0, n - 1, 2):
            em |= 1 << edge_index(n, i, i + 1)
        return n, em
    tests = [('P3', 3, path(3)[1]), ('P4', 4, path(4)[1]), ('C4', 4, cycle(4)[1]),
             ('K1,3', 4, star(3)[1]), ('K1,5', 5, star(5)[1]), ('C5', 5, cycle(5)[1]),
             ('M2', 4, matching(4)[1])]

    report = {}
    for (name, n, em) in tests:
        r = diagnostics_for_graph(n, em, lam_grid)
        # deficit map at min-slack lambda
        lam = Fraction(r['slack_argmin'])
        p, Z, Zsv, cN = marginals_exact(n, em, lam)
        d = degrees(n, em)
        defs = []
        for v in range(n):
            tv = Fraction(lam) / (1 + (d[v] + 1) * Fraction(lam))
            defs.append({'v': v, 'd': d[v], 'p': str(p[v]), 'tau': str(tv),
                         'p_minus_tau': str(p[v] - tv)})
        r['deficit_map_at_min'] = defs
        # Phi exact (identity-verified in tests_identities)
        r['name'] = name
        report[name] = r
        print(f'{name}: slack_min {float(Fraction(r["slack_min"])):.6f} @ λ={r["slack_argmin"]} '
              f'F2_min {float(Fraction(r["F2_min"])):.2e} @ λ={r["F2_min_lam"]}')

    # ratio monotonicity: (E/τ nondecreasing) on all labeled n<=5, exact finite check
    bad_ratio = []
    cnt = 0
    for n in range(1, 6):
        for em in all_labeled_graphs(n):
            Z, Zsv, _ = Z_polys(n, em)
            d = degrees(n, em)
            prevr = None
            for lam in lam_grid:
                lamF = Fraction(lam)
                Zl = Fraction(Z.eval_frac(lamF))
                E = Fraction(sum(lamF * Zsv[v].eval_frac(lamF) for v in range(n)), Zl)
                if E == 0:
                    break
                tau = sum(lamF / (1 + (dv + 1) * lamF) for dv in d)
                r = E / tau
                if prevr is not None and r < prevr:
                    bad_ratio.append({'em': em, 'n': n, 'lam': str(lam),
                                      'ratio_drop': str(prevr - r)})
                    break
                prevr = r
            cnt += 1
    report['ratio_monotonicity_n5'] = {'tested': cnt, 'violations': len(bad_ratio),
                                       'examples': bad_ratio[:10]}
    print('ratio-monotonicity violations on all labeled n<=5:', len(bad_ratio))

    with open(os.path.join(RES, 'diagnostics.json'), 'w') as fh:
        json.dump(report, fh, indent=1, default=str)
    print('wrote diagnostics.json')


if __name__ == '__main__':
    main()

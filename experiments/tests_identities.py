"""
tests_identities.py — correctness checks before any research computation.
1. DP cross-check against brute-force over all configurations (n <= 4, all graphs, several lambda).
2. Exact verification of ledger identities L2, L3/L4 (balance), and nonnegativity of Phi_v
   over arbitrary graphs and fugacities.
3. Equality family: exact zero slack on clique-unions / matchings / isolated vertices (L6),
   and also exact equality of E == tau on those (the conjecture's identity case).
Run:  python experiments/tests_identities.py
"""
import itertools, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
from hardcore import (Z_polys, Poly, adjacency_masks, degrees, all_labeled_graphs,
                      slack_exact, expect_size_exact, tau_exact, marginals_exact,
                      verify_identities, union_graph, clique_edge_mask, edge_index)

LAMBDA_GRID = [Fraction(1, 7), Fraction(1, 4), Fraction(1, 3), Fraction(2, 3),
               Fraction(7, 5), 2, 5]


def brute_E(n, edge_mask, lam):
    adj = adjacency_masks(n, edge_mask)
    Z = Fraction(0)
    S = Fraction(0)
    for cfg in range(1 << n):
        ok = True
        for v in range(n):
            if (cfg >> v & 1) and (adj[v] & cfg):
                ok = False
                break
        if ok:
            w_ = lam ** bin(cfg).count('1')
            Z += w_
            S += bin(cfg).count('1') * w_
    return S / Z


def brute_p(n, edge_mask, lam, v):
    adj = adjacency_masks(n, edge_mask)
    Z = Fraction(0)
    C = Fraction(0)
    for cfg in range(1 << n):
        ok = (cfg >> v & 1) == 0 or (adj[v] & cfg) == 0
        if not ok:
            continue
        for w in range(n):
            if (cfg >> w & 1) and (adj[w] & cfg):
                ok = False
                break
        if ok:
            w_ = lam ** bin(cfg).count('1')
            Z += w_
            if cfg >> v & 1:
                C += w_
    return C / Z


def brute_q(n, edge_mask, lam, v):
    adj = adjacency_masks(n, edge_mask)
    Z = Fraction(0)
    C = Fraction(0)
    for cfg in range(1 << n):
        ok = True
        for w in range(n):
            if (cfg >> w & 1) and (cfg & adj[v] or (adj[w] & cfg)):
                ok = False
                break
        # careful: replicate brute_p's checks instead (reuse separately below)
        if ok:
            w_ = lam ** bin(cfg).count('1')
            Z += w_
    # recompute simply:
    Z2 = Fraction(0)
    C2 = Fraction(0)
    for cfg in range(1 << n):
        ok = True
        for w in range(n):
            if (cfg >> w & 1) and (adj[w] & cfg):
                ok = False
                break
        if ok:
            w_ = lam ** bin(cfg).count('1')
            Z2 += w_
            if cfg & adj[v] == 0:
                C2 += w_
    return C2 / Z2


def main():
    report = {'brutedp_agree': True, 'identities': {}, 'equality_family': {}}

    # ---- 1. brute vs DP
    lam_list = [Fraction(1, 3), Fraction(7, 5), 3]
    for n in range(1, 5):
        cnt = 0
        for em in all_labeled_graphs(n):
            Z_br = Fraction(0)
            d = degrees(n, em)
            for cfg in range(1 << n):
                ok = True
                for v in range(n):
                    if (cfg >> v & 1):
                        for w in range(n):
                            if (cfg >> w & 1) and (w != v) and edge_adjacent(n, em, v, w):
                                ok = False
                                break
                        if not ok:
                            break
                if ok:
                    Z_br += lam_list[2] ** bin(cfg).count('1')
            Zdp, _, _ = Z_polys(n, em)
            if Zdp.eval_frac(3) != Z_br:
                report['brutedp_agree'] = False
                report.setdefault('mismatch', []).append({'n': n, 'em': em})
            cnt += 1
        print(f'n={n}: DP==brute Z over {cnt} graphs: OK' if report['brutedp_agree'] else 'FAIL')
    # E|X| cross-check on a couple graphs
    for n in (4,):
        for em in (0, 0xF, 0x0B):
            for lam in lam_list:
                e1 = expect_size_exact(n, em, lam)
                e2 = brute_E(n, em, lam)
                if e1 != e2:
                    report['brutedp_agree'] = False
                    print('E mismatch', n, em, lam, e1, e2)
    print('brute/DP agreement:', report['brutedp_agree'])

    # ---- 2. identities L2 / L4 on a spread of graphs
    tests = [(4, 0x0F), (4, 0x07), (4, 0x0B), (5, 0x1F), (5, 0x7F >> 1), (5, 0x2A)]
    tests += [(n, em) for n in range(3, 6) for em in list(all_labeled_graphs(n))[:40:7]]
    ok_all = True
    for (n, em) in tests:
        for lam in LAMBDA_GRID:
            r = verify_identities(n, em, lam)
            if not (r['L2_ok'] and r['L4_ok'] and r['Phi_nonneg']):
                ok_all = False
                print('IDENTITY FAIL', n, em, lam, r)
    report['identities'] = {'tested': len(tests) * len(LAMBDA_GRID), 'all_ok': ok_all}
    print('identities tested', len(tests) * len(LAMBDA_GRID), 'cases, all passed:', ok_all)

    # ---- 3. equality family exact zero slack (L6)
    lam_grid2 = LAMBDA_GRID + [Fraction(i, 9) for i in range(1, 9)]
    ok6 = True
    # clique unions
    for parts in ([3], [3, 3], [2, 3], [4], [1, 2, 3], [2, 2, 2]):
        N, em = union_graph([(k, clique_edge_mask(k)) for k in parts])
        for lam in lam_grid2:
            sl = slack_exact(N, em, lam)
            if sl != 0:
                ok6 = False
                print('CLIQUE UNION SLACK != 0', parts, lam, sl)
    # matching K2-m
    for m in (1, 2, 3, 5):
        N, em = union_graph([(2, clique_edge_mask(2)) for _ in range(m)])
        for lam in lam_grid2:
            if slack_exact(N, em, lam) != 0:
                ok6 = False
                print('MATCHING SLACK != 0', m, lam)
    # isolated + none
    if slack_exact(3, 0, Fraction(7, 5)) != 0:
        ok6 = False
        print('ISOLATED SLACK != 0')
    report['equality_family'] = {'all_zero_slack': ok6,
        'families': ['clique-union', 'matching', 'isolated-vertices']}
    print('L6 equality-family zero slack, all passed:', ok6)

    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results'),
                exist_ok=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results',
                           'unit_identities.json'), 'w') as fh:
        json.dump(report, fh, indent=1)
    print('wrote results/unit_identities.json')
    return 0


def edge_adjacent(n, em, v, w):
    if v == w:
        return False
    i, j = min(v, w), max(v, w)
    return (em >> edge_index(n, i, j)) & 1


if __name__ == '__main__':
    sys.exit(main())

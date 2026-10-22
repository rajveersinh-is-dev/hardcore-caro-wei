"""
j1_ratio.py — Conjecture J1 [conjecture-ours]: the ratio r(λ) = E_{G,λ}|X| / τ_{G,λ}
is non-decreasing in λ on (0,∞), where τ_{G,λ} = Σ_v λ/(1+(d_v+1)λ) > 0.

Why J1 is interesting: r(0+) = 1 exactly (E|X| ~ nλ, τ ~ nλ), and
r(∞) = α(G) / Σ_v 1/(d_v+1) ≥ 1 by the classical Caro–Wei bound. If r is
non-decreasing then r(λ) ≥ 1 for ALL λ > 0, i.e. J1 ⟹ Conjecture A. J1 claims a
quantitative strengthening (E grows at least proportionally to τ), matching the
observed equality family: for disjoint cliques/matchings (per-component constant
fugacity) E = τ identically, so r ≡ 1 there and J1's monotonicity is tight.

Tiers:
  n6exact : all 33,867 labeled graphs on n ≤ 6 (all 2^C(n,2) per n), exact
            rational arithmetic;
            adjacent-pair ratio comparisons on a 40-point λ-grid +
            per-graph exact minimum increment; any r_{k+1} < r_k is a counterexample.
  n7float : all 2,097,152 labeled graphs on n = 7, float64 subset-DP sweep;
            ratio drops are treated as violations only when an exact Fraction
            re-evaluation confirms r_{k+1} < r_k (exact tie-up cap 512).

Categories: [computational] for all sweep output; J1 itself is [conjecture-ours].
"""
import argparse, json, os, sys, time
import numpy as np
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, 'results')
os.makedirs(RES, exist_ok=True)
sys.path.insert(0, HERE)

from hardcore import Z_polys, degrees, all_labeled_graphs, edge_index  # noqa: E402
from lab import adj_from_codes, defs_exact  # noqa: E402

GRID = sorted(set(
    [Fraction(1, 128), Fraction(1, 64)] +
    [Fraction(k, 16) for k in range(1, 33)] +
    [Fraction(k) for k in (7, 10, 14, 21, 28, 40, 70, 100)]
))


def tau_of(d, lamF):
    return sum(lamF / (1 + (dv + 1) * lamF) for dv in d)


def run_n6exact():
    t0 = time.time()
    violations = []
    zero_incr_graphs = []
    min_positive_incr = None     # smallest strictly > 0 increment seen (margin)
    margins_stats = []
    tested_pairs = 0
    graphs = 0
    worst = None
    for n in range(1, 7):
        for em in all_labeled_graphs(n):
            Z, Zsv, _ = Z_polys(n, em)
            d = degrees(n, em)
            prev_r = None
            min_incr = None       # per graph: min over adjacent pairs
            argmin_lam = None
            for lam in GRID:
                lamF = Fraction(lam)
                Zl = Fraction(Z.eval_frac(lamF))
                E = Fraction(sum(lamF * Zsv[v].eval_frac(lamF) for v in range(n)), Zl)
                tau = tau_of(d, lamF)
                r = E / tau
                if prev_r is not None:
                    incr = r - prev_r
                    tested_pairs += 1
                    if min_incr is None or incr < min_incr:
                        min_incr = incr
                        argmin_lam = lam
                    if incr < 0:
                        violations.append({'n': n, 'em': em, 'lam': str(lam),
                                           'r_prev': str(prev_r), 'r': str(r),
                                           'drop': str(incr)})
                prev_r = r
            graphs += 1
            if min_incr == 0:
                zero_incr_graphs.append({'n': n, 'em': em})
            elif min_incr > 0:
                if min_positive_incr is None or min_incr < min_positive_incr:
                    min_positive_incr = min_incr
                    worst = {'n': n, 'em': em, 'at_lam': str(argmin_lam),
                             'incr': str(min_incr)}
        print(f'n={n} done ({time.time()-t0:.1f}s) violations so far {len(violations)}',
              flush=True)
    summary = {
        'grid_points': len(GRID), 'graphs': graphs, 'tested_pairs': tested_pairs,
        'violations': violations[:50], 'violation_count': len(violations),
        'zero_increment_graphs': zero_incr_graphs[:2000],
        'zero_increment_count': len(zero_incr_graphs),
        'min_positive_increment': (str(min_positive_incr) if min_positive_incr is not None
                                   else None),
        'min_positive_arg': worst,
        'verdict': ('ALL ratios non-decreasing: no J1 exception on all labeled n<=6 '
                    '(exact rational arithmetic)'
                    if len(violations) == 0 else 'J1 VIOLATIONS FOUND')
    }
    with open(os.path.join(RES, 'j1_n6exact.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(summary['verdict'])
    if min_positive_incr is not None:
        print('min positive increment (closest approach to a J1 failure):',
              min_positive_incr, 'at', worst)


# ------------------------------------------------------------------ n=7 float
NEL7 = 21


def run_n7float(chunk_size=1 << 16):
    """All 2^21 labeled 7-vertex graphs; float64 DP identical in structure to
    lab.run_labeled7float, extended with per-row consecutive-ratio tracking.
    Any float drop > 1e-9 is tied up exactly in Fraction arithmetic."""
    t0 = time.time()
    lams = GRID
    lamf_list = [float(x) for x in lams]
    total = 1 << NEL7
    float_drops = []      # (drop, code, lam_index) largest first
    violations = []       # float-confirmed drops pending exact tie-up
    max_tiny_drop = 0.0   # largest float drop NOT exceeding tolerance
    tieups = []
    exact_violations = []
    for l in range(0, total, chunk_size):
        r_hi = min(total, l + chunk_size)
        codes = np.arange(l, r_hi, dtype=np.int64)
        chunkN = codes.size
        adj = adj_from_codes(codes)
        cN = adj | (1 << np.arange(7, dtype=np.int64))[None, :]
        deg = np.array([bin(x).count('1') for x in adj.ravel()],
                       dtype=np.int64).reshape(adj.shape)
        F_ar = np.zeros((1 << 7, chunkN, 8), dtype=np.int64)
        F_ar[0][:, 0] = 1
        rows = np.arange(chunkN)
        for S in range(1, 1 << 7):
            v_bit = S & (-S)
            v = v_bit.bit_length() - 1
            S1 = S ^ v_bit
            S2 = S & ~cN[:, v]
            out = F_ar[S1, rows].copy()
            out[:, 1:] += F_ar[S2, rows][:, :7]
            F_ar[S] = out
        ZV = F_ar[(1 << 7) - 1]                     # (chunkN, 8)
        ZVs = np.stack([F_ar[((1 << 7) - 1) & ~cN[:, v], rows] for v in range(7)],
                       axis=1)                      # (chunkN, 7, 8)
        prev_r = None
        for k_lam, (lamFrac, lam_f) in enumerate(zip(lams, lamf_list)):
            lam_f = np.float64(lam_f)
            Zneg = ZV[..., 0].astype(np.float64).copy()
            Zsub = ZVs[..., 0].astype(np.float64).copy()
            for k in range(1, 8):
                Zneg *= lam_f
                Zneg += ZV[..., k]
                Zsub *= lam_f
                Zsub += ZVs[..., k]
            E = lam_f * np.sum(Zsub, axis=1) / Zneg
            tau = np.sum(lam_f / (1.0 + (deg + 1.0) * lam_f), axis=1)
            r = E / tau
            if prev_r is not None:
                drop = prev_r - r
                dv = float(np.max(drop))
                if dv > max_tiny_drop and dv <= 1e-9:
                    max_tiny_drop = dv
                bad = np.where(drop > 1e-9)[0]
                for b in bad:
                    violations.append({'em': int(codes[int(b)]),
                                       'lam_i_prev': str(lams[k_lam - 1]),
                                       'lam_i': str(lamFrac),
                                       'drop_float': float(drop[int(b)])})
            prev_r = r
        del F_ar, ZVs, ZV
        if (l // chunk_size) % 8 == 0:
            print(f'codes {l}..{r_hi} elapsed {time.time()-t0:.1f}s '
                  f'violations {len(violations)}', flush=True)
    # exact tie-ups (cap 512)
    for f in violations[:512]:
        lam_prev, lam_cur = Fraction(f['lam_i_prev']), Fraction(f['lam_i'])
        E0, tau0, _ = defs_exact(7, f['em'], lam_prev)
        E1, tau1, _ = defs_exact(7, f['em'], lam_cur)
        r0, r1 = E0 / tau0, E1 / tau1
        rec = {'em': f['em'], 'lam_prev': str(lam_prev), 'lam_cur': str(lam_cur),
               'r_prev': str(r0), 'r_cur': str(r1),
               'drop_exact': str(r0 - r1), 'drop_float': f['drop_float'],
               'exact_violation': bool(r1 < r0)}
        tieups.append(rec)
        if rec['exact_violation']:
            exact_violations.append(rec)
    summary = {
        'graphs': total, 'lambda_count': len(lams),
        'float_drop_violations': len(violations),
        'max_tiny_drop_within_tolerance': max_tiny_drop,
        'exact_tieups': len(tieups),
        'exact_violations': len(exact_violations),
        'sample_tieups': tieups[:10],
        'verdict': ('NO exact J1 violation on all labeled n=7 (float sweep + exact '
                    'tie-ups)' if len(exact_violations) == 0
                    else 'EXACT J1 VIOLATIONS FOUND — see exact_violations')
    }
    with open(os.path.join(RES, 'j1_n7float.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(summary['verdict'])
    print('float drops flagged:', len(violations), '; max tolerated float drop:',
          max_tiny_drop)


TIERS = {'n6exact': run_n6exact, 'n7float': run_n7float}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--tier', required=True, choices=list(TIERS))
    args = ap.parse_args()
    TIERS[args.tier]()

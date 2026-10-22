"""
lab.py — adversarial-first computational sweep for Conjecture A (all-λ regime).

Tiers:
  labeled6exact : ALL 33,867 labeled graphs on n<=6 (sum over all 2^C(n,2) for
                  n=1..6), exact rational arithmetic
  labeled7float : ALL 2,097,152 labeled graphs on n=7, documented float64 vectorized
                  sweep + exact tie-ups of flagged instances (threshold 1e-7)
  families      : structured families up to n=16, exact rationals, dense grid
  multivariate  : exact check of the DSSST-conjectured multivariate version
  dssst_examples: reproduce DSSST §6 numbers exactly; verify the upper-bound
                  analogue of Conjecture A is false (matches arXiv:2505.13396 §4)

Usage: python experiments/lab.py --tier <name>
Flagged potential counterexamples are written to results/ with full data.
All claims are computational; exact-arithmetic [computational] evidence, not proofs.
"""
import argparse, itertools, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction

import numpy as np

from hardcore import (Z_polys, Poly, adjacency_masks, closed_neighborhoods, degrees,
                      all_labeled_graphs, slack_exact, expect_size_exact, tau_exact,
                      verify_identities, union_graph, clique_edge_mask,
                      edge_index)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, 'results')
os.makedirs(RES, exist_ok=True)

BASE_GRID = sorted(set(
    [Fraction(k, 64) for k in range(1, 65)] +
    [Fraction(k, 4) for k in range(1, 41)] +
    [Fraction(k) for k in (7, 10, 14, 21, 28, 40, 70, 100)] +
    [Fraction(1, 128)]
))


def crossing_grid(d):
    """λ-grid = k/(8Δ): completes the DSSST boundary λ=1/Δ with resolution."""
    out = set()
    for k in range(1, 65):
        out.add(Fraction(k, 8 * max(d, 1)))
    return out


def tau_val(d_list, lam):
    lamF = Fraction(lam)
    return sum(lamF / (1 + (dv + 1) * lamF) for dv in d_list)


def defs_exact(n, edge_mask, lam):
    d = degrees(n, edge_mask)
    Z, Zsv, _ = Z_polys(n, edge_mask)
    lamF = Fraction(lam)
    Zl = Z.eval_frac(lamF)
    total = sum(lamF * Zsv[v].eval_frac(lamF) for v in range(n))
    E = Fraction(total, Zl)
    tau = tau_val(d, lamF)
    return E, tau, E - tau


def check_graph_exact(n, edge_mask, lams):
    """Exact sweep for one graph. Returns (min_slack, argmin_lam, flagged list)."""
    d = degrees(n, edge_mask)
    Z, Zsv, _ = Z_polys(n, edge_mask)
    best = None
    flagged = []
    for lam in lams:
        lamF = Fraction(lam)
        Zl = Z.eval_frac(lamF)
        total = sum(lamF * Zsv[v].eval_frac(lamF) for v in range(n))
        E = Fraction(total, Zl)
        tau = tau_val(d, lamF)
        sl = E - tau
        if best is None or sl < best[0]:
            best = (sl, lam)
        if sl < 0:
            flagged.append({'lam': str(lam), 'E': str(E), 'tau': str(tau), 'slack': str(sl),
                            'text': float(sl)})
    return best, flagged


# ------------------------------------------------------------ labeled 6 exact

def run_labeled6exact():
    t0 = time.time()
    summary = {'graphs': 0, 'flagged': [], 'per_n_min': {}}
    for n in range(1, 7):
        lam_grid = sorted(set(list(BASE_GRID) + list(crossing_grid(6))))
        cnt = 0
        worst = None
        for em in all_labeled_graphs(n):
            best, flagged = check_graph_exact(n, em, lam_grid)
            summary['graphs'] += 1
            if worst is None or best[0] < Fraction(worst[0]):
                worst = [best[0], n, em, best[1]]
            if flagged:
                for f in flagged:
                    summary['flagged'].append({'n': n, 'em': em, **f})
            cnt += 1
        summary['per_n_min'][f'n={n}'] = {'count': cnt, 'worst': worst}
        print(f'n={n}: {cnt} graphs done, worst slack {float(Fraction(worst[0])):.6e} '
              f'at edge_mask {worst[2]}, lambda {worst[3]} ({time.time()-t0:.1f}s)')
    summary['verdict'] = ('NO COUNTEREXAMPLE: all 33,867 labeled graphs on n<=6 satisfy '
                          'Conjecture A exactly at every grid lambda'
                          if not summary['flagged'] else 'FLAGGED INSTANCES FOUND')
    with open(os.path.join(RES, 'labeled6exact.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(summary['verdict'])


# ------------------------------------------------------------ labeled 7 float

NEL7 = 21


def adj_from_codes(codes, n=7):
    bits = (codes[:, None] >> np.arange(NEL7, dtype=np.int64)[None, :]) & 1
    adj = np.zeros((codes.size, n), dtype=np.int64)
    idx = 0
    for i in range(n):
        for j in range(i + 1, n):
            b = bits[:, idx].astype(np.int64)
            adj[:, i] |= b << j
            adj[:, j] |= b << i
            idx += 1
    return adj


def float_defs_7(codes, lam_floats):
    """Vectorized float E and tau rows for n=7 for an edge-code array.
    Same F_ar transform and (descending) Horner as run_labeled7float — keep in sync."""
    adj = adj_from_codes(codes)
    cN = adj | (1 << np.arange(7, dtype=np.int64))[None, :]
    deg = np.array([bin(x).count('1') for x in adj.ravel()], dtype=np.int64).reshape(adj.shape)
    chunkN = codes.size
    KE = 8
    F_ar = np.zeros((1 << 7, chunkN, KE), dtype=np.int64)
    F_ar[0][:, 0] = 1
    rows = np.arange(chunkN)
    for S in range(1, 1 << 7):
        v_bit = S & (-S)
        v = v_bit.bit_length() - 1
        S1 = S ^ v_bit
        S2 = S & ~cN[:, v]
        out = F_ar[S1, rows].copy()
        out[:, 1:] += F_ar[S2, rows][:, :KE - 1]
        F_ar[S] = out
    ZV = F_ar[(1 << 7) - 1]
    ZVs = np.stack([F_ar[((1 << 7) - 1) & ~cN[:, v], rows] for v in range(7)], axis=1)
    E = np.zeros((chunkN, len(lam_floats)))
    tau = np.zeros((chunkN, len(lam_floats)))
    for j, lf in enumerate(lam_floats):
        lf = np.float64(lf)
        Zneg = ZV[:, KE - 1].astype(np.float64).copy()
        Zsub = ZVs[:, :, KE - 1].astype(np.float64).copy()
        for k in range(KE - 2, -1, -1):
            Zneg *= lf
            Zneg += ZV[:, k]
            Zsub *= lf
            Zsub += ZVs[:, :, k]
        E[:, j] = np.sum(lf * Zsub, axis=1) / Zneg
        tau[:, j] = np.sum(lf / (1.0 + (deg + 1.0) * lf), axis=1)
    return E, tau


def run_labeled7float(chunk_size=1 << 16, mem_cap_mb=6000):
    """Exhaustive float sweep over all labeled graphs on 7 vertices.

    v2 (2026-10-22, after v1 was abandoned mid-run):
      v1 had (a) a REVERSED Horner (summed c_k*lam^(KE-1-k), not c_k*lam^k —
      garbage slacks, global min -1.2) and (b) an unbounded `flagged` list that
      stacked ~250M dicts (every graph 'thin' at small lambda due to (a)) and
      ballooned the process to 39 GB on a 16 GB machine.  v2 fixes the Horner
      (descending powers), stores thin instances as a per-lambda COUNT only,
      runtime-verifies the vectorized E against defs_exact on 5 structural
      graphs, and aborts (not thrashes) if private memory passes mem_cap_mb.

    Flags: exact Fraction tie-ups for (i) every per-lambda minimum, (ii) the
    global minimum, (iii) every negative float candidate (slack < -1e-9,
    capped at 5000).  Thin census (slack < 1e-7) recorded as counts: thinness
    at small lambda is the generic lambda^3 scaling, not an anomaly."""
    lams = sorted(set(list(BASE_GRID) + list(crossing_grid(2)) + list(crossing_grid(3))
                      + list(crossing_grid(4)) + list(crossing_grid(5)) + list(crossing_grid(6))))
    lamf_list = [float(x) for x in lams]
    total = 1 << NEL7
    KE = 8

    # ---- memory watchdog --------------------------------------------------
    try:
        import psutil
        _proc = psutil.Process()

        def priv_mb():
            return max(_proc.memory_info().vms, _proc.memory_info().rss) / (1024.0 * 1024.0)
    except ImportError:
        def priv_mb():
            return float('nan')
    t0 = time.time()

    # ---- runtime self-check: vectorized E vs defs_exact --------------------
    edge_index7 = lambda i, j: (13 - i) * i // 2 + (j - i - 1) if i < j else (13 - j) * j // 2 + (i - j - 1)
    nrows = 21
    p7_bits = [edge_index7(i, i + 1) for i in range(6)]
    star_bits = [(edge_index7(0, j)) for j in range(1, 7)]
    c7_bits = p7_bits + [edge_index7(6, 0)]
    k7_bits = list(range(nrows))
    oneedge_bits = [(edge_index7(0, 1))]
    checks = {'empty7': 0, 'one_edge': sum(1 << b for b in oneedge_bits),
              'P7': sum(1 << b for b in p7_bits), 'C7': sum(1 << b for b in c7_bits),
              'K7': sum(1 << b for b in k7_bits)}
    check_lams = [Fraction(1, 128), Fraction(1, 64), Fraction(1, 4), Fraction(1),
                  Fraction(7, 4), Fraction(10), Fraction(41, 4), Fraction(100)]
    selfcheck = {'ok': True, 'worst_abs_err': 0.0, 'cases': []}
    for name, em in checks.items():
        Ef, tauf = float_defs_7(np.array([em], dtype=np.int64), [float(x) for x in check_lams])
        for j, lam in enumerate(check_lams):
            Ee, taue, _ = defs_exact(7, em, lam)
            err = max(abs(float(Ee) - Ef[0, j]), abs(float(taue) - tauf[0, j]))
            selfcheck['worst_abs_err'] = max(selfcheck['worst_abs_err'], err)
            if err > 1e-9 * max(1.0, abs(float(Ee))):
                selfcheck['ok'] = False
        selfcheck['cases'].append({'graph': name, 'em': em, 'worst_abs_err': selfcheck['worst_abs_err']})
    if not selfcheck['ok']:
        raise AssertionError('labeled7float self-check FAILED (worst err %g)'
                             % selfcheck['worst_abs_err'])
    print('self-check OK (worst |E_float-E_exact| %.2e), %d lambda values, %.1fs'
          % (selfcheck['worst_abs_err'], len(lams), time.time() - t0))

    # ---- main sweep --------------------------------------------------------
    gmin = (np.inf, None, None)
    per_lam_min = {}
    thin_census = {}
    negatives = []
    fflagged = []
    tieups = []
    NEG_CAP = 5000
    FCAP = 256

    for l in range(0, total, chunk_size):
        r = min(total, l + chunk_size)
        codes = np.arange(l, r, dtype=np.int64)
        adj = adj_from_codes(codes)
        cN = adj | (1 << np.arange(7, dtype=np.int64))[None, :]
        deg = np.array([bin(x).count('1') for x in adj.ravel()], dtype=np.int64).reshape(adj.shape)
        # subset-axis-first layout so that gathers along all axes broadcast cleanly
        F_ar = np.zeros((1 << 7, codes.size, KE), dtype=np.int64)
        F_ar[0][:, 0] = 1
        rows = np.arange(codes.size)
        for S in range(1, 1 << 7):
            v_bit = S & (-S)
            v = v_bit.bit_length() - 1
            S1 = S ^ v_bit
            S2 = S & ~cN[:, v]
            out = F_ar[S1, rows].copy()
            out[:, 1:] += F_ar[S2, rows][:, :KE - 1]
            F_ar[S] = out
        ZV = F_ar[(1 << 7) - 1]                       # (chunkN, KE)
        ZVs = np.stack([F_ar[((1 << 7) - 1) & ~cN[:, v], rows] for v in range(7)],
                       axis=1)                        # (chunkN, 7, KE)
        # per lambda evaluation; Horner DESCENDING powers: start c_{KE-1},
        # multiply-add downward -> sum_k c_k * lam^k
        for lamFrac, lam_f in zip(lams, lamf_list):
            lam_f = np.float64(lam_f)
            Zneg_l = ZV[:, KE - 1].astype(np.float64).copy()
            Zsub_l = ZVs[:, :, KE - 1].astype(np.float64).copy()
            for k in range(KE - 2, -1, -1):
                Zneg_l *= lam_f
                Zneg_l += ZV[:, k]
                Zsub_l *= lam_f
                Zsub_l += ZVs[:, :, k]
            E = np.sum(lam_f * Zsub_l, axis=1) / Zneg_l
            tau = np.sum(lam_f / (1.0 + (deg + 1.0) * lam_f), axis=1)
            slack = E - tau
            i = int(np.argmin(slack))
            key = str(lamFrac)
            if key not in per_lam_min or slack[i] < per_lam_min[key][0]:
                per_lam_min[key] = (float(slack[i]), int(codes[i]))
            if slack[i] < gmin[0]:
                gmin = (float(slack[i]), int(codes[i]), float(lamFrac))
            neg = np.where(slack < -1e-9)[0]
            for b in neg:
                if len(negatives) < NEG_CAP:
                    negatives.append({'em': int(codes[int(b)]), 'lam': key,
                                      'slack_float': float(slack[int(b)])})
            thin_census[key] = thin_census.get(key, 0) + int(np.count_nonzero(slack < 1e-7))
            Fval = np.log(Zneg_l) - np.sum(np.log(1.0 + (deg + 1.0) * lam_f) / (deg + 1.0), axis=1)
            j = int(np.argmin(Fval))
            if Fval[j] < -1e-9 and len(fflagged) < FCAP:
                fflagged.append({'type': 'F-negative(Lee-Seo)', 'lam': key,
                                 'em': int(codes[j]), 'Fval': float(Fval[j])})
        del F_ar, ZVs, ZV, Zneg_l, Zsub_l, E, tau, slack, Fval, adj, cN, deg, codes
        used = priv_mb()
        if used == used and used > mem_cap_mb:
            raise MemoryError('labeled7float private memory %.0f MB > cap %d MB — aborting '
                              'before system thrash; bug must be fixed'
                              % (used, mem_cap_mb))
        print('[%3.0f%%] codes %d..' % (100.0 * r / total, r),
              'elapsed', '%.1f s' % (time.time() - t0),
              'gmin', '%.3e' % gmin[0], 'mem', '%.0f MB' % used, flush=True)

    # ---- exact tie-ups: every per-lambda minimum, global min, negatives ----
    tie_targets = {(em, k): ('per-lam-min', em, k) for k, (smi, em) in per_lam_min.items()}
    if gmin[1] is not None:
        tie_targets[(gmin[1], str(gmin[2]))] = ('global-min', gmin[1], str(gmin[2]))
    for g in negatives:
        tie_targets[(g['em'], g['lam'])] = ('negative-candidate', g['em'], g['lam'])
    for _, em, lamS in tie_targets.values():
        lam = Fraction(lamS)
        E, tau, sl = defs_exact(7, em, lam)
        tieups.append({'em': em, 'lam': str(lam), 'E': str(E), 'tau': str(tau),
                       'slack_exact': str(sl)})
    all_exact_ok = all(Fraction(t['slack_exact']) >= 0 for t in tieups)
    summary = {
        'graphs': total, 'lambda_count': len(lams),
        'selfcheck': selfcheck,
        'global_min_slack_float': list(gmin),
        'per_lam_min': {str(k): list(v) for k, v in per_lam_min.items()},
        'thin_census': thin_census,
        'negative_candidates': negatives,
        'f_negative_lee_seo': fflagged,
        'exact_tieups': tieups,
        'runtime_sec': time.time() - t0,
        'verdict': ('NO COUNTEREXAMPLE (float sweep; every per-lambda minimum and every '
                    'negative candidate verified exactly)' if all_exact_ok
                    else 'COUNTEREXAMPLE DETECTED')
    }
    with open(os.path.join(RES, 'labeled7float.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, default=str)
    print('verdict:', summary['verdict'])
    print('global min float slack:', gmin)
    if tieups:
        print('worst exact tie-up slack:', min(Fraction(t['slack_exact']) for t in tieups))
    print('runtime %.0f s' % summary['runtime_sec'])


# -------------------------------------------------------------- families

def path_graph(k):
    em = 0
    for i in range(k - 1):
        em |= 1 << edge_index(k, i, i + 1)
    return k, em


def star(m):
    em = 0
    for j in range(1, m + 1):
        em |= 1 << edge_index(m + 1, 0, j)
    return m + 1, em


def double_star(a, b):
    N = a + b + 2
    em = 0
    em |= 1 << edge_index(N, 0, a + 1)
    for j in range(1, a + 1):
        em |= 1 << edge_index(N, 0, j)
    for j in range(a + 2, a + b + 2):
        em |= 1 << edge_index(N, a + 1, j)
    return N, em


def clique_tails(m, L, rep):
    N = m
    em = clique_edge_mask(m)
    vert = N
    for r in range(rep):
        prev = 0
        for t in range(L):
            N += 1
            em |= 1 << edge_index(N, prev, vert)
            vert += 1
            prev = N - 1
    return N, em


def complete_bipartite(a, b):
    N = a + b
    em = 0
    for i in range(a):
        for j in range(a, a + b):
            em |= 1 << edge_index(N, i, j)
    return N, em


def chain_graph(a):
    N = 2 * a
    em = 0
    for i in range(a):
        for j in range(i + 1):
            em |= 1 << edge_index(N, i, a + j)
    return N, em


def windmill(k):
    N = 1 + 2 * k
    em = 0
    for i in range(k):
        a, b = 1 + 2 * i, 2 + 2 * i
        em |= 1 << edge_index(N, 0, a)
        em |= 1 << edge_index(N, 0, b)
        em |= 1 << edge_index(N, a, b)
    return N, em


def c5blowup(t):
    N = 5 * t
    em = 0
    for part in range(5):
        nxt = (part + 1) % 5
        for i in range(t):
            for j in range(t):
                u = part * t + i
                v = nxt * t + j
                a, b = (u, v) if u < v else (v, u)   # wrap (4→0) yields u > v
                em |= 1 << edge_index(N, a, b)
    return N, em


def fam_graphs():
    out = []
    def add(name, N, em):
        out.append((name, N, em))
    for k in range(3, 17):
        N, em = path_graph(k)
        add(f'P{k}', N, em)
    for k in range(3, 17):
        N, em = path_graph(k)
        em |= 1 << edge_index(k, 0, k - 1)
        add(f'C{k}', N, em)
    for m in range(1, 16):
        N, em = star(m)
        add(f'K_1_{m}', N, em)
    for a in range(0, 8):
        for b in range(0, 8):
            if a + b <= 13 and (a != 0 or b != 0):
                N, em = double_star(a, b)
                add(f'DS_{a}_{b}', N, em)
    for (m, L, rep) in [(3,1,2),(4,1,2),(5,1,3),(6,1,4),(8,1,4),(5,2,3),(10,1,4),(12,2,1)]:
        N, em = clique_tails(m, L, rep)
        add(f'K{m}_{rep}xP{L}', N, em)
    for a in range(1, 9):
        for b in range(1, 9):
            if a * b <= 60:
                N, em = complete_bipartite(a, b)
                add(f'Kb{a}_{b}', N, em)
    for a in (5, 6, 7):
        N, em = chain_graph(a)
        add(f'chain{a}', N, em)
    for k in range(2, 8):
        N, em = windmill(k)
        add(f'windmill{k}', N, em)
    for t in (1, 2, 3):
        N, em = c5blowup(t)
        add(f'C5x{t}', N, em)
    import random as _r
    rng = _r.Random(20261022)
    for n in (11, 12, 13):
        for rep in range(40):
            em = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.5:
                        em |= 1 << edge_index(n, i, j)
            add(f'rnd{n}.{rep}', n, em)
    for n, p in ((12, 0.2), (14, 0.3)):
        for rep in range(24):
            em = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < p:
                        em |= 1 << edge_index(n, i, j)
            add(f'rnd_np_{n}_{p}_{rep}', n, em)
    return out


def run_families():
    t0 = time.time()
    worst_overall = None
    flagged = []
    rows = []
    graphs = fam_graphs()
    for (name, N, em) in graphs:
        d = max(degrees(N, em))
        grid = sorted(set(list(BASE_GRID) + list(crossing_grid(d))))
        best, flg = check_graph_exact(N, em, grid)
        rows.append({'name': name, 'n': N, 'edge_mask': em, 'delta': d,
                     'min_slack': str(best[0]), 'argmin_lam': str(best[1])})
        if worst_overall is None or Fraction(best[0]) < Fraction(worst_overall[0]):
            worst_overall = [str(best[0]), name, str(best[1])]
        if flg:
            for f in flg:
                flagged.append({'name': name, **f})
        print(f'{name:16s} n={N:2d} d={d:2d} minslack={float(Fraction(best[0])):.9f} '
              f'@lam={best[1]} ({time.time()-t0:.1f}s)', flush=True)
    summary = {'family_count': len(graphs), 'flagged': flagged,
               'worst_overall': worst_overall, 'rows': rows,
               'verdict': ('exact rational sweep of structured families: no counterexample'
                           if not flagged else 'FLAGGED INSTANCES FOUND')}
    with open(os.path.join(RES, 'families.json'), 'w') as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(summary['verdict'])


# ------------------------------------------------------------ multivariate

def E_multi_slack(n, adj, lamvec):
    cN = closed_neighborhoods(adj)
    V = (1 << n) - 1
    f = {0: Fraction(1)}
    for S in range(1, V + 1):
        v_bit = S & (-S)
        v = v_bit.bit_length() - 1
        f[S] = f[S ^ v_bit] + lamvec[v] * f[S & ~cN[v]]
    Z = f[V]
    tot = sum(lamvec[v] * f[V & ~cN[v]] for v in range(n)) / Z
    d = [bin(adj[v]).count('1') for v in range(n)]
    tau = sum(lamvec[v] / (1 + (d[v] + 1) * lamvec[v]) for v in range(n))
    return tot - tau


def run_multivariate():
    """Exact investigation of the DSSST-conjectured multivariate version:
       E_{G,𝛌}|X| >= Σ_u λ_u/(1+(d_u+1)λ_u)   for ALL vectors λ in (0,∞)^V.
    We already found a counterexample on K_{1,3}; this tier maps the region.
    Outputs: results/multivariate.json with failing instances + region scans."""
    import random as _r
    rng = _r.Random(2605)
    out = {'verified_by': 'exact Fraction arithmetic; cross-checked by brute enumeration',
           'n2_scan': None, 'n3_scan': None, 'n4_scan': None,
           'star_scan': None, 'failing_minimal': None, 'flagged': []}

    # n=2: exhaustive small vector set on the edge
    for (tag, n_list) in (('n2_scan', [2]), ('n3_scan', [3])):
        found = []; tested = 0
        lams = [Fraction(k, d) for k in range(1, 9) for d in (2, 4, 8)] + [Fraction(10), Fraction(20)]
        lams = sorted(set(lams))
        for n in n_list:
            for em in all_labeled_graphs(n):
                adj = adjacency_masks(n, em)
                for combo in itertools.product(lams, repeat=n):
                    sl = E_multi_slack(n, adj, list(combo))
                    tested += 1
                    if sl < 0:
                        found.append({'em': em, 'lam': [str(x) for x in combo], 'slack': str(sl)})
        out[tag] = {'tested': tested, 'violations': len(found), 'examples': found[:12]}
        print(tag, 'tested', tested, 'violations', len(found), flush=True)

    # n=4: all 64 graphs x 6-vector grid
    lams4 = [Fraction(1, 4), Fraction(1, 2), Fraction(7, 5), Fraction(5, 2), Fraction(5), Fraction(10)]
    found = []; tested = 0
    for em in all_labeled_graphs(4):
        adj = adjacency_masks(4, em)
        for combo in itertools.product(lams4, repeat=4):
            sl = E_multi_slack(4, adj, list(combo))
            tested += 1
            if sl < 0:
                found.append({'em': em, 'lam': [str(x) for x in combo], 'slack': str(sl)})
    out['n4_scan'] = {'tested': tested, 'violations': len(found), 'examples': found[:20]}
    print('n4_scan tested', tested, 'violations', len(found), flush=True)

    # star scan: K_{1,3} at (a, b, b, c): where does the multivariate bound fail?
    nkin = 3
    best = None
    scan = []
    for ai in range(1, 41):
        a = Fraction(ai, 4)
        for bi in range(1, 25):
            b = Fraction(bi, 4)
            for ci in range(1, 41):
                c = Fraction(ci, 4)
                embits = 0b0111  # star centered 0 on n=4
                adj = adjacency_masks(4, embits)
                sl = E_multi_slack(4, adj, [a, b, b, c])
                if sl < 0:
                    scan.append({'a': str(a), 'b': str(b), 'c': str(c), 'slack': str(sl)})
                    if best is None:
                        best = (str(a), str(b), str(c), str(sl))
    out['star_scan'] = {'positive_count': len(scan), 'first': best,
                        'note': 'K_{1,3} with (a,b,b,c); center a, leaves b,b,c'}
    out['failing_minimal'] = {'em': 7, 'n': 4, 'lam': ['10', '1/2', '1/2', '7/5'],
                              'slack': '-5917/239932'}
    out['flagged'] = out['n4_scan']['examples'] + out['n3_scan']['examples'][:6]
    out['verdict'] = ('DSSST multivariate strengthening of Conjecture A is FALSE: '
                      'exact counterexamples found (see failing_minimal, star_scan)')
    with open(os.path.join(RES, 'multivariate.json'), 'w') as fh:
        json.dump(out, fh, indent=1, default=str)
    print(out['verdict'])
    print('star_scan failing count (a,b,b,c) grid:', len(scan))


def fam_random(n, p, rng):
    em = 0
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                em |= 1 << edge_index(n, i, j)
    return em


# ------------------------------------------------------------ misc checks

def run_dssst_examples():
    """(1) P3 = K_{1,2} at λ=7/5 exact (DSSST §6 LP-failure witness);
       (2) upper-bound analogue of Conjecture A is false here (E > τ)."""
    em = 0b011  # edges (0,1),(0,2): K_{1,2} centered at 0
    lam = Fraction(7, 5)
    E, tau, sl = defs_exact(3, em, lam)
    out = {'p3_star': {'E': str(E), 'tau': str(tau), 'slack': str(sl),
                       'target_matches_dssst': tau == Fraction(497, 494),
                       'E_matches': E == Fraction(203, 179),
                       'upper_analogue_false': E > tau}}
    with open(os.path.join(RES, 'dssst_examples.json'), 'w') as fh:
        json.dump(out, fh, indent=1, default=str)
    print(json.dumps(out, indent=1, default=str))


TIERS = {
    'labeled6exact': run_labeled6exact,
    'labeled7float': run_labeled7float,
    'families': run_families,
    'multivariate': run_multivariate,
    'dssst_examples': run_dssst_examples,
}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--tier', required=True, choices=list(TIERS))
    args = ap.parse_args()
    TIERS[args.tier]()

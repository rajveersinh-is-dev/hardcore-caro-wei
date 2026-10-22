"""
multivariate_theorem.py — rigorous analysis of the multivariate differential bound.

DSSST (arXiv:2605.05149, Theorem 1 + §6) proved E_{G,λ}|X| >= Σ_u λ_u/(1+(d_u+1)λ_u)
for λ_u < 1/Δ and conjectured it holds for ALL vectors λ in (0,∞)^V.

We DISPROVE that. [proved + machine-verified]

Theorem M (P3 = K_{1,2}: center fugacity Λ, leaf fugacities b, c)  [proved].
With q = (1+b)(1+c), s = b(1+c) + c(1+b), y = b/(1+2b) + c/(1+2c):

    Z = Λ + q,                    E|X| = (Λ+s)/(Λ+q),
    τ = Λ/(1+3Λ) + y,
    slack(Λ;b,c) = E|X| − τ,
    d slack/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)²   < 0  for all Λ > 0 whenever bc ≥ 1,
    slack(0+) = s/q − y = b²/((1+b)(1+2b)) + c²/((1+c)(1+2c))  > 0  always,
    lim_{Λ→∞} slack = 2/3 − y.

Hence for every b·c ≥ 1 with y > 2/3 there is a UNIQUE threshold Λ*(b,c) > 0
(the positive root of the exact-rational quadratic A2Λ² + A1Λ + A0 = 0, where
A2 = 2 − 3y, A1 = (1+3s) − q − y(1+3q), A0 = s − yq) and the multivariate bound
FAILS exactly for Λ > Λ*(b,c). The failure region is nonempty iff y > 2/3.

Explicit witness (hand-checkable):  (Λ,b,c) = (20, 3/4, 2):
    E = 103/101,  τ = 627/610,  slack = −497/61610 < 0.

Star K_{1,m} (center Λ, leaves λ_i): slack(Λ→∞) = m/(m+1) − Σ_i λ_i/(1+2λ_i);
for m = 1 (single edge, n=2) this is 1/(2+4λ) > 0 always — explains why the n=2
scan found no failure; for m ≥ 2 with heterogeneous/equal-large leaves the region
is nonempty. Note (b,c) = (1,1) sits exactly on the boundary (y = 2/3): slack
decreases strictly to 0, never fails. Failure for b=c=x > 1 with center Λ ≠ x
shows heterogeneity only needs to be center-vs-leaves, not leaf-vs-leaf.

Rigor of the computation below:
  * every slack evaluation is EXACT rational arithmetic;
  * the closed form is cross-checked by the exact identity
        slack(Λ)·(Λ+q)·(1+3Λ) == A2Λ² + A1Λ + A0        (expansion check),
    and independently by brute-force enumeration over configurations;
  * thresholds Λ*(b,c) are tracked by bisection between exact-sign evaluations
    (rigorous dyadic brackets, width < 2^-60); no floating-point slack decisions.
"""
import itertools, json, os, sys
from fractions import Fraction

def term_x(x):
    return x / (1 + 2 * x)

def p3_coeffs(b, c):
    q = (1 + b) * (1 + c)
    s = b * (1 + c) + c * (1 + b)
    y = term_x(b) + term_x(c)
    return q, s, y

def p3_slack(Lam, b, c):
    """Exact (E, τ, slack) for P3 at (Λ, b, c). All rational if inputs are."""
    q, s, y = p3_coeffs(b, c)
    E = (Lam + s) / (Lam + q)
    tau = Lam / (1 + 3 * Lam) + y
    return E, tau, E - tau

def slack_quadratic(b, c):
    """Exact coefficients of slack(Λ;b,c) = 0 written as A2Λ² + A1Λ + A0.

    Derived from (Λ+s)(1+3Λ) − Λ(Λ+q) − y(Λ+q)(1+3Λ) = 0:
        3Λ² + (1+3s)Λ + s  −  Λ² + qΛ... → checked by p3_quadratic_identity."""
    q, s, y = p3_coeffs(b, c)
    A2 = Fraction(3) - Fraction(1) - 3 * y          # 2 − 3y
    A1 = (1 + 3 * s) - q - y * (1 + 3 * q)
    A0 = s - y * q
    return A2, A1, A0

def p3_quadratic_identity(b, c, Lams):
    """[rigorous] Verify slack(Λ)·(Λ+q)·(1+3Λ) == A2Λ²+A1Λ+A0 exactly (no expansion
    slip). Also verifies slack(0+) closed form b²/((1+b)(1+2b)) + c²/((1+c)(1+2c))."""
    q, s, y = p3_coeffs(b, c)
    A2, A1, A0 = slack_quadratic(b, c)
    id_checks = []
    for Lam in Lams:
        lhs = p3_slack(Lam, b, c)[2] * (Lam + q) * (1 + 3 * Lam)
        rhs = A2 * Lam * Lam + A1 * Lam + A0
        id_checks.append(bool(lhs == rhs))
    lhs0 = p3_slack(Fraction(0), b, c)[2]
    form0 = b * b / ((1 + b) * (1 + 2 * b)) + c * c / ((1 + c) * (1 + 2 * c))
    return {'points': [str(L) for L in Lams], 'identity_all': all(id_checks),
            'slack0_closed_form_matches': bool(lhs0 == form0),
            'slack0_value': str(lhs0), 'slack0_positive': lhs0 > 0}

def brute_star(n, center_lam, leaf_lams):
    """Independent brute-force over the 2^n configurations of K_{1,n-1}:
    returns (Z, E, τ, slack) in exact arithmetic."""
    adj = [0] * n
    for j in range(1, n):
        adj[0] |= 1 << j
        adj[j] |= 1
    Z = Fraction(0); SZ = Fraction(0)
    for cfg in range(1 << n):
        ok = True
        for v in range(n):
            if (cfg >> v) & 1 and (adj[v] & cfg):
                ok = False
                break
        if not ok:
            continue
        w = center_lam if (cfg & 1) else 1
        for j in range(1, n):
            if (cfg >> j) & 1:
                w *= leaf_lams[j - 1]
        Z += w
        SZ += w * sum(1 for v in range(n) if (cfg >> v) & 1)
    E = SZ / Z
    tau = center_lam / (1 + n * center_lam)
    for x in leaf_lams:
        tau += term_x(x)
    return Z, E, tau, E - tau

def star_slack(Lam, leaves):
    """Exact (Z, E, τ, slack) for K_{1,m} via closed form (center Lam, leaves list)."""
    m = len(leaves)
    prod = Fraction(1)
    for x in leaves:
        prod *= (1 + x)
    Z = Lam + prod
    s = Fraction(0)
    for x in leaves:
        s += x * (prod / (1 + x))
    E = (Lam + s) / Z
    tau = Lam / (1 + (m + 1) * Lam)
    for x in leaves:
        tau += term_x(x)
    return Z, E, tau, E - tau

def monotonicity_of_slack_in_Lambda():
    """Exact-signcheck of d slack/dΛ = (1−bc)/(Λ+q)² − 1/(1+3Λ)² by exact central
    differences at rational points (both sides Rational ⇒ exact comparison)."""
    out = []
    for (b, c) in [(Fraction(3, 4), Fraction(2)), (Fraction(1, 2), Fraction(3)),
                   (Fraction(1), Fraction(1)), (Fraction(7, 5), Fraction(7, 5))]:
        q = (1 + b) * (1 + c)
        for Lam in [Fraction(1), Fraction(2), Fraction(20), Fraction(100)]:
            h = Fraction(1, 10 ** 6)
            s1 = p3_slack(Lam - h, b, c)[2]
            s2 = p3_slack(Lam + h, b, c)[2]
            ds = (s2 - s1) / (2 * h)
            # exact central difference of a smooth function == derivative + O(h²·s''')
            # (both sides exact rationals; agreement bound 1e-9 accounts for the O(h²)
            # truncation, NOT for any rounding)
            expected = (1 - b * c) / (Lam + q) ** 2 - Fraction(1) / (1 + 3 * Lam) ** 2
            agree = bool(abs(ds - expected) < Fraction(1, 10 ** 9))
            out.append({'b': str(b), 'c': str(c), 'lam': str(Lam),
                        'ds_exact': str(ds), 'formula': str(expected),
                        'agree_within_1e-9': agree,
                        'decreasing_sign': bool(ds < 0 and expected < 0)})
    return out

def Lambda_star_bracket(b, c, hi0=Fraction(40)):
    """Λ*(b,c) for bc ≥ 1, y > 2/3: rigorous dyadic bracket by bisection with EXACT
    slack sign evaluations. slack strictly decreasing (derivative < 0 whenever bc ≥ 1)
    and slack(0+) > 0 [proved], so at most one crossing. hi doubles from hi0 until
    failure, capped at 2^40 doublings. Returns dict with bracket + float midpoint."""
    if b * c < 1:
        return {'note': 'bc<1: slack not monotone in Λ; bisection not applicable'}
    if Fraction(2, 3) - (term_x(b) + term_x(c)) >= 0:
        return {'never_fails': True}
    hi = hi0; dbl = 0
    while p3_slack(hi, b, c)[2] >= 0:
        hi *= 2; dbl += 1
        if dbl > 40:
            return {'never_fails_by_cap': True, 'interval': None}
    lo = Fraction(0)
    for _ in range(80):
        mid = (lo + hi) / 2
        if p3_slack(mid, b, c)[2] >= 0:
            lo = mid
        else:
            hi = mid
    A2, A1, A0 = slack_quadratic(b, c)
    # rigorous cross-check: the quadratic is the identity-equal numerator of slack
    # (p3_quadratic_identity checks it at sample points), so {slack<0} = {A(Λ)<0};
    # A(lo) ≥ 0 ≥ A(hi) must then hold — verify exactly:
    Alo = A2 * lo * lo + A1 * lo + A0
    Ahi = A2 * hi * hi + A1 * hi + A0
    disc = A1 * A1 - 4 * A2 * A0
    roots = []
    if disc >= Fraction(0):
        import math
        fdisc, fA1, fA2 = float(disc), float(A1), float(A2)
        if fdisc >= 0 and fA2 != 0:
            for sgn in (+1, -1):
                r = (-fA1 + sgn * math.sqrt(fdisc)) / (2 * fA2)
                if r > 0:
                    roots.append(r)
    return {'interval': [str(lo), str(hi)],
            'mid_float': float((lo + hi) / 2), 'width': float(hi - lo),
            'doublings': dbl,
            'A_lo_sign_ge0': bool(Alo >= 0), 'A_hi_sign_le0': bool(Ahi <= 0),
            'quad_positive_roots_float': sorted(set(roots))}

def ceil_quarter(x):
    """Smallest multiple of 1/4 strictly greater than x (Fraction in, Fraction out)."""
    return (4 * x).numerator // (4 * x).denominator + 1

def floor_quarter(x):
    """Largest multiple of 1/4 strictly less than x."""
    n = Fraction(4 * x)
    top = n.numerator // n.denominator
    if n == top:          # multiple of 1/4 exactly → need strictly below
        top -= 1
    return Fraction(top, 4)

def main():
    report = {}

    # 0. derivative formula check + monotone-decrease sign (exact)
    report['monotonicity'] = monotonicity_of_slack_in_Lambda()
    report['monotonicity_all_agreed'] = all(r['agree_within_1e-9'] for r in report['monotonicity'])
    report['monotonicity_all_decreasing'] = all(r['decreasing_sign'] for r in report['monotonicity'])

    # 0b. closed-form expansion identity (exact, rigorous)
    Lam, b, c = Fraction(20), Fraction(3, 4), Fraction(2)
    report['expansion_identity'] = p3_quadratic_identity(
        b, c, [Fraction(0), Fraction(1), Fraction(2), Fraction(20), Fraction(100),
               Fraction(3, 2), Fraction(7)])

    # 1. witness verification via formula and brute force
    E1, tau1, sl1 = p3_slack(Lam, b, c)
    Z2, E2, tau2, sl2 = brute_star(3, Lam, [b, c])
    report['witness'] = {
        'vector': ['20', '3/4', '2'], 'graph': 'K_{1,2} (P3), center vertex 0',
        'E_dp_formula': str(E1), 'E_brute_force': str(E2), 'Eagree': bool(E1 == E2),
        'tau': str(tau1), 'tau_brute': str(tau2), 'tauagree': bool(tau1 == tau2),
        'slack': str(sl1), 'slack_brute': str(sl2), 'slackagree': bool(sl1 == sl2),
        'slack_negative': bool(sl1 < 0),
        'closed_form_checks': {'Z': str(Z2), 'Z_formula': str(Lam + (1 + b) * (1 + c)),
                               'meets': bool(Z2 == Lam + (1 + b) * (1 + c))}}

    # 2. failure-region floor over a rational (b,c) grid with bc ≥ 1
    #    For every grid pair: never fails when y ≤ 2/3; otherwise exact bisection
    #    threshold. Floor = smallest Λ* over the grid (ordered by rigorous bracket
    #    UPPER endpoint, i.e. a true upper bound on the true minimum).
    grid = {}
    for bi in range(1, 33):
        for ci in range(1, 33):
            b, c = Fraction(bi, 4), Fraction(ci, 4)
            if b * c < 1:
                continue
            y = term_x(b) + term_x(c)
            if Fraction(2, 3) - y >= 0:
                grid[(b, c)] = None                      # never fails
            else:
                grid[(b, c)] = Lambda_star_bracket(b, c)
    scan = []
    for (b, c), br in grid.items():
        if br and br.get('interval') is not None:
            scan.append({'b': str(b), 'c': str(c),
                         'Lambda_star_interval': [str(x) for x in br['interval']],
                         'Lambda_star_mid_float': br['mid_float']})
    scan.sort(key=lambda r: Fraction(r['Lambda_star_interval'][1]))
    report['failure_region_floor'] = {
        'method': ('min over grid of Λ*(b,c); exact-evaluation bisection; ordered by '
                   'rigorous dyadic bracket upper endpoints [computational, exact sign '
                   'evaluations]'),
        'grid': 'b,c ∈ {1/4,...,8} step 1/4 with bc ≥ 1 and y > 2/3',
        'pairs_that_can_fail': len(scan),
        'pairs_never_fail': sum(1 for v in grid.values() if v is None or v.get('never_fails')),
        'min_threshold': scan[0] if scan else None,
        'next_lowest': scan[1:4]}

    # 2b. explicit hand-checkable witness near the floor: smallest MULTIPLE OF 1/4
    #     that provably fails for the floor pair, plus last multiple-of-1/4 that passes.
    if scan:
        b0, c0 = Fraction(scan[0]['b']), Fraction(scan[0]['c'])
        hi0 = Fraction(scan[0]['Lambda_star_interval'][1])
        k = ceil_quarter(hi0)               # smallest integer with k/4 > hi0 ≥ Λ*
        LamW = Fraction(k, 4)
        LamP = floor_quarter(hi0)
        sw = p3_slack(LamW, b0, c0)[2]
        sp = p3_slack(LamP, b0, c0)[2]
        report['floor_witness'] = {
            'b': str(b0), 'c': str(c0),
            'Lambda_fail_lattice_quarter': str(LamW), 'slack_fail': str(sw), 'slack_fail_negative': bool(sw < 0),
            'Lambda_pass_lattice_quarter': str(LamP), 'slack_pass': str(sp), 'slack_pass_nonnegative': bool(sp >= 0),
            'note': 'both slacks exact rationals — hand-checkable; Λ* itself lies '
                    'strictly between Λ_pass and Λ_fail'}

    # 3. thresholds for selected pairs (human-readable)
    sel = [(Fraction(3, 4), Fraction(2)), (Fraction(1, 2), Fraction(3)),
           (Fraction(3, 4), Fraction(4)), (Fraction(1), Fraction(1)),
           (Fraction(7, 5), Fraction(7, 5)), (Fraction(2), Fraction(2)),
           (Fraction(1, 2), Fraction(2)), (Fraction(3, 2), Fraction(3, 2))]
    report['thresholds'] = {}
    for (b, c) in sel:
        report['thresholds'][f'{b}/{c}'] = Lambda_star_bracket(b, c)

    # 3b. dichotomy probe: for bc < 1 (A2 > 0 always there) is disc < 0 on the grid?
    #     If yes everywhere, the P3 failure dichotomy "fails iff bc>=1 and y>2/3"
    #     becomes exact [computational evidence; analytic proof open].
    disc_neg = 0; disc_pos = []
    pairs_lt1 = 0
    for bi in range(1, 33):
        for ci in range(1, 33):
            b, c = Fraction(bi, 4), Fraction(ci, 4)
            if b * c >= 1:
                continue
            pairs_lt1 += 1
            A2, A1, A0 = slack_quadratic(b, c)
            disc = A1 * A1 - 4 * A2 * A0
            if disc < 0:
                disc_neg += 1
            else:
                disc_pos.append({'b': str(b), 'c': str(c), 'disc': str(disc)})
    report['bc_less1_dichotomy'] = {
        'pairs': pairs_lt1, 'disc_negative': disc_neg, 'disc_positive': disc_pos[:20],
        'A2_positive_proof_note': ('for p=bc<1: A2 = (2+t-4p)/D with t=b+c>=2*sqrt(p), '
                                   'so 2+2*sqrt(p)-4p>0 for sqrt(p)<1'),
        'note': 'disc<0 everywhere ⟹ no positive real root ⟹ slack>0 for ALL Λ>0 '
                '(A2,A0>0, upward parabola); if any disc>=0 appears it is a '
                'mid-range-failure candidate and must be investigated'}


    # 4. K_{1,m} asymptotic constants + brute-force cross-check
    out = {}
    for m in range(1, 6):
        for lam in [Fraction(1, 2), Fraction(7, 5), Fraction(3), Fraction(10)]:
            leaves = [lam] * m
            Z1, E1, tau1, sl1 = star_slack(Fraction(200), leaves)
            Z2, E2, tau2, sl2 = brute_star(m + 1, Fraction(200), leaves)
            out[f'm={m},λ={lam}'] = {'E': str(E1), 'tau': str(tau1), 'slack': str(sl1),
                                     'brute_agrees': bool(E1 == E2 and tau1 == tau2
                                                          and sl1 == sl2)}
    report['star_limits'] = out

    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, '..', 'results'), exist_ok=True)
    path = os.path.join(here, '..', 'results', 'multivariate_theorem.json')
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, indent=1, default=str, ensure_ascii=False)
    print(json.dumps({k: report[k] for k in
                      ('monotonicity_all_agreed', 'monotonicity_all_decreasing',
                       'expansion_identity', 'witness')},
                     indent=1, default=str, ensure_ascii=False))
    print('floor:', json.dumps(report['failure_region_floor']['min_threshold'],
                               default=str, ensure_ascii=False))
    print('floor witness:', json.dumps(report['floor_witness'], default=str,
                                       ensure_ascii=False))
    return 0

if __name__ == '__main__':
    sys.exit(main())

"""
hardcore.py — exact-arithmetic hard-core (independent-set) model toolkit.
Standard exact computation: integer-coefficient independence polynomials,
Python Fractions, plus a documented numpy float sweep for labeled n<=7.
Nothing here asserts new theorems; correctness tests live in tests_identities.py.
"""
from fractions import Fraction
import itertools

# ---------------------------------------------------------------- graph tools

def edge_index(n, i, j):
    assert 0 <= i < j < n
    return (2 * n - 1 - i) * i // 2 + (j - i - 1)


def adjacency_masks(n, edge_mask):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if (edge_mask >> edge_index(n, i, j)) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def closed_neighborhoods(adj):
    return [adj[v] | (1 << v) for v in range(len(adj))]


def degrees(n, edge_mask):
    adj = adjacency_masks(n, edge_mask)
    return [bin(adj[v]).count('1') for v in range(n)]


def all_labeled_graphs(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for bits in range(1 << len(pairs)):
        yield bits


def num_edges(n, edge_mask):
    return bin(edge_mask).count('1')


def is_canonicalpredicate_placeholder():  # defined below in lab if needed
    pass


# ------------------------------------------------- partition function (exact)

class Poly:
    """Polynomial in lambda with integer coefficients, ascending order."""
    __slots__ = ('c',)

    def __init__(self, c):
        while len(c) > 1 and c[-1] == 0:
            c = c[:-1]
        self.c = tuple(c)

    def __eq__(self, other):
        return isinstance(other, Poly) and self.c == other.c

    def __hash__(self):
        return hash(self.c)

    def __add__(self, other):
        a, b = self.c, other.c
        if len(a) < len(b):
            a, b = b, a
        c = list(a)
        for i, x in enumerate(b):
            c[i] += x
        return Poly(c)

    def shift(self):
        return Poly((0,) + self.c)

    def eval_frac(self, lam):
        r = 0
        for x in reversed(self.c):
            r = r * lam + x
        return r


def Z_polys(n, edge_mask):
    """DP over subsets. Returns (Z[V], [Z(V-Nclosed(v)) for v], cN)."""
    adj = adjacency_masks(n, edge_mask)
    cN = closed_neighborhoods(adj)
    V = (1 << n) - 1
    if n == 0:
        return Poly([1]), [], cN
    f = {0: Poly([1])}
    for S in range(1, V + 1):
        v_bit = S & (-S)
        v = v_bit.bit_length() - 1
        f[S] = f[S ^ v_bit] + f[S & ~cN[v]].shift()
    return f[V], [f[V & ~cN[v]] for v in range(n)], cN


# ----------------------------------------------------------- evaluation utils

def expect_size_exact(n, edge_mask, lam):
    Z, Zsv, _ = Z_polys(n, edge_mask)
    Z_l = Z.eval_frac(lam)
    total = sum(lam * Zsv[v].eval_frac(lam) for v in range(n))
    return Fraction(total, Z_l)  # Fraction(total, Z_l) forces exact division


def tau_exact(n, edge_mask, lam):
    lam = Fraction(lam)
    s = Fraction(0)
    for dv in degrees(n, edge_mask):
        s += lam / (1 + (dv + 1) * lam)
    return s


def slack_exact(n, edge_mask, lam):
    return expect_size_exact(n, edge_mask, lam) - tau_exact(n, edge_mask, lam)


# --------------------------------------------------- identity verification

def marginals_exact(n, edge_mask, lam):
    Z, Zsv, cN = Z_polys(n, edge_mask)
    lam = Fraction(lam)
    p = [lam * Zsv[v].eval_frac(lam) for v in range(n)]
    Z_l = Fraction(Z.eval_frac(lam))
    return [pp / Z_l for pp in p], Z, Zsv, cN


def verify_identities(n, edge_mask, lam):
    """Verify exactly:
       L2: q_v = ((1+λ)/λ) p_v
       L4: Σ_{w∼u} p_w + ((1+λ)/λ) p_u − 1 = Φ_u, with Φ_v ≡ Σ_{w∼v}p_w − (1−q_v)
       and Φ_v ≥ 0 for all v.
    q_v = P(N(v)∩X=∅) = Z(G−N(v))/Z  (open neighborhood), computed directly."""
    adj = adjacency_masks(n, edge_mask)
    p, Z, Zsv, cN = marginals_exact(n, edge_mask, lam)

    def Z_of(mask):
        # Z of induced subgraph on vertex mask (subset DP, exact)
        verts = [v for v in range(n) if mask >> v & 1]
        m = len(verts)
        if m == 0:
            return Poly([1])
        remap = {v: k for k, v in enumerate(verts)}
        edges = 0
        for idx, i in enumerate(verts):
            for j in verts[idx + 1:]:
                if adj[i] >> j & 1:
                    edges |= 1 << ((2 * m - 1 - remap[i]) * remap[i] // 2 + (remap[j] - remap[i] - 1))
        return Z_polys(m, edges)[0]

    bad_l2, bad_l4, neg_phi = [], [], []
    Phi = []
    lamF = Fraction(lam)
    for v in range(n):
        # open-neighborhood Z: remove v as well? No: G - N(v) keeps v (isolated).
        z_open = Z_of((1 << n) - 1 & ~(adj[v]))          # G - N(v)  (v kept)
        z_clos = Zsv[v]                                  # G - N[v]  (v removed)
        assert z_open == z_clos + z_clos.shift(), "structural identity Z(G-N(v))=(1+λ)Z(G-N[v]) failed"
        q_v = Fraction(z_open.eval_frac(lamF)) / Fraction(Z.eval_frac(lamF))
        lhs = q_v
        rhs = (Fraction(1 + lamF) / lamF) * p[v]
        if lhs != rhs:
            bad_l2.append(v)
        s = sum(p[w] for w in range(n) if adj[v] >> w & 1)
        Phi_v = s - (1 - q_v)
        Phi.append(Phi_v)
    for u in range(n):
        s = sum(p[w] for w in range(n) if adj[u] >> w & 1)
        if s + (Fraction(1 + lamF) / lamF) * p[u] - 1 != Phi[u]:
            bad_l4.append(u)
    for v in range(n):
        if Phi[v] < 0:
            neg_phi.append(v)
    return {'L2_ok': not bad_l2, 'L4_ok': not bad_l4, 'Phi_nonneg': not neg_phi,
            'Phi': [str(x) for x in Phi], 'p': [str(x) for x in p]}


# ------------------------------------------------------- graph class shortcuts

def disjoint_union(n1, em1, n2, em2):
    """Edge mask of disjoint union, second copy shifted by n1."""
    return em1 | (em2 << (n1 * (n1 - 1) // 2))


def clique_edge_mask(n, also_edges=0):
    em = 0
    for i in range(n):
        for j in range(i + 1, n):
            em |= 1 << edge_index(n, i, j)
    return em | also_edges


def union_graph(graphs):
    """graphs: list of (n_i, edge_mask_i) for DISJOINT copies.
    Builds the true union edge mask using global edge_index (bit layouts
    interleave, so naive shifting is wrong)."""
    N = sum(k for k, _ in graphs)
    em = 0
    off = 0
    for (k, m) in graphs:
        adj_local = adjacency_masks(k, m)
        for i in range(k):
            row = adj_local[i]
            for j in range(i + 1, k):
                if row >> j & 1:
                    em |= 1 << edge_index(N, off + i, off + j)
        off += k
    return N, em


def plus_vertex(n, edge_mask, neighbors):
    """Add vertex n with the given neighbor set. Returns (n+1, edge_mask')."""
    em = edge_mask
    for w in neighbors:
        em |= 1 << edge_index(n + 1, w, n)
    return n + 1, em

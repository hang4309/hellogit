#!/usr/bin/env python3
"""Independent, bounded diagnostics for the round-eight capacity review.

Public CLI:
python3 audit/narayanan01/round8/review_capacity/check.py --draft research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md --technical research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md --repository-root .

This is not a graph-order search, a rerun of an older audit, or a proof of
the original conjecture. Ten named five-vertex supports test the local
orientation/identity risks. Sparse polynomial identities test the algebra.
The repository and drafts are read only. All mathematics below is independently
implemented; no author diagnostic is imported or executed.
"""

import argparse
import hashlib
import itertools as it
import subprocess
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

BASELINE = "ecd253c4b1e4794585aea963a1bfdeb4c371e837"
DRAFT_HASH = "7bd8ce8d821f93a616903afa9ea0bf008e7926a5805acc763275f6b5e597cc41"
TECH_HASH = "e645f6d313cd745249debd7178a3dbb19836f6b33a892b04a33a0ad21e93ae26"
DEPENDENCIES = {
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md": "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
    "research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md": "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md": "120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b",
    "research/NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md": "c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28",
    "research/NARAYANAN_01_MERGE_AND_MATCHING.md": "28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316",
    "research/NARAYANAN_01_MIXED_34_HALL.md": "db6c18d4eda0cd7d9929fe6610bc5d438df2a3b5e897c54edbaabd65b3a7c4dc",
    "research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md": "5b3094911bfbaa6fa9a1b6720dad1a9f5815016a2831fa077a77b933cc3924cd",
    "research/NARAYANAN_01_ODD_SPLIT.md": "70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c",
    "research/NARAYANAN_01_EVEN_SKELETON_HALL.md": "8ce1b62665642bc131c0044257aae50c7158f4fa88cfeaebbca95c2866c45fa4",
    "research/NARAYANAN_01_JOINT_SHARED_HALL.md": "48e16b14c1ad97263cc5407b7d57c4396481cdb32b966bb580ae369500c88a40",
}


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def verify_hash(path, expected, label):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    require(digest == expected, "hash mismatch: " + label)
    print("HASH", label, digest)


def edge(a, b):
    return tuple(sorted((a, b)))


def canon(c):
    c = tuple(c)
    return min(c[j:] + c[:j] for j in range(len(c)))


def cycle_edges(c):
    return {edge(c[j], c[(j + 1) % len(c)]) for j in range(len(c))}


def legal(c, edges):
    return cycle_edges(c) <= edges


def cycles(vertices, edges):
    vertices = tuple(sorted(vertices))
    return {c for tail in it.permutations(vertices[1:])
            if legal(c := (vertices[0],) + tail, edges)}


def d_target(v, p, q):
    return ("D", v, tuple(sorted((edge(*p), edge(*q)))))


def v_target(v, c):
    return ("V", v, canon(c))


def p_forward(p, edges):
    out = set()
    for j, v in enumerate(p):
        r = p[j + 1:] + p[:j]
        out.add(d_target(v, r[:2], r[2:]))
        if edge(r[0], r[-1]) in edges:
            out.add(v_target(v, r))
    return out


def b_forward(b, edges):
    q, ab = b
    out = set()
    a, z = ab
    for v in q:
        x, y = sorted(set(q) - {v})
        out.add(d_target(v, (x, y), ab))
        for c in ((x, y, a, z), (x, y, z, a)):
            if legal(c, edges):
                out.add(v_target(v, c))
                out.add(v_target(v, c[::-1]))
    return out


def p_reverse(target, edges):
    kind, v, obj = target
    out = set()
    if kind == "D":
        for blocks in it.permutations(obj):
            for flips in it.product((False, True), repeat=2):
                c = (v,) + tuple(x for block, flip in zip(blocks, flips)
                                 for x in (block[::-1] if flip else block))
                if legal(c, edges):
                    out.add(canon(c))
    else:
        for j in range(4):
            c = obj[:j + 1] + (v,) + obj[j + 1:]
            if legal(c, edges):
                out.add(canon(c))
    return out


def b_reverse(target, edges):
    kind, v, obj = target
    out = set()
    if kind == "D":
        choices = [(obj[j], obj[1 - j]) for j in range(2)]
    else:
        choices = [((obj[(j + 2) % 4], obj[(j + 3) % 4]),
                    edge(obj[j], obj[(j + 1) % 4])) for j in range(4)]
    for qpair, ab in choices:
        for pair in (qpair, qpair[::-1]):
            q = (v,) + pair
            if legal(q, edges):
                out.add((canon(q), edge(*ab)))
    return out


def fraction_sum(values):
    return sum(values, F(0))


def local_check(name, edges):
    vertices = set(range(5))
    ps = cycles(vertices, edges)
    bs = {(q, edge(*sorted(vertices - set(q))))
          for triangle in it.combinations(vertices, 3)
          for q in cycles(triangle, edges)
          if edge(*sorted(vertices - set(q))) in edges}
    pf = {p: p_forward(p, edges) for p in ps}
    bf = {b: b_forward(b, edges) for b in bs}
    pin = defaultdict(set)
    binv = defaultdict(set)
    for p, outputs in pf.items():
        require(sum(t[0] == "D" for t in outputs) == 5, name + " P-D forward")
        require(sum(t[0] == "V" for t in outputs) == len(edges) - 5,
                name + " contraction/chord bijection")
        for t in outputs:
            pin[t].add(p)
    for b, outputs in bf.items():
        for t in outputs:
            binv[t].add(b)
    for t in set(pin) | set(binv):
        require(p_reverse(t, edges) == pin[t], name + " P exact inverse")
        require(b_reverse(t, edges) == binv[t], name + " B exact inverse")
    kp = {p: fraction_sum(F(1, len(pin[t])) for t in outputs)
          for p, outputs in pf.items()}
    kb = {b: fraction_sum(F(1, len(binv[t])) for t in outputs)
          for b, outputs in bf.items()}
    for p, value in kp.items():
        require(value == F(15, 8) if len(edges) == 10 else value >= F(5, 2),
                name + " K_P bound")
    for b, outputs in bf.items():
        q, (a, z) = b
        A = {v for v in q if edge(a, v) in edges}
        B = {v for v in q if edge(z, v) in edges}
        c = len(A & B)
        matching = len(A) * len(B) - c
        require(bool(matching) == bool(ps), name + " Hamilton matching criterion")
        for t in outputs:
            _, v, _ = t
            ev, hv = int(v in A), int(v in B)
            expected = 2 * (1 + ev * hv) if t[0] == "D" else 2 * (1 + ev) * (1 + hv)
            require(len(binv[t]) == expected, name + " B inverse degree formula")
        kd = fraction_sum(F(1, len(binv[t])) for t in outputs if t[0] == "D")
        require(kd == F(3, 2) - F(c, 4), name + " K_BD formula")
        require(kb[b] >= F(9, 4) if ps else kd >= F(5, 4), name + " K_B bound")
        if len(edges) == 9:
            ki = kb[b] - kd
            require((ki, kd) == (F(3, 2), F(1)), name + " missing-edge B coefficients")
    if len(edges) == 9:
        for p, outputs in pf.items():
            vd = tuple(fraction_sum(F(1, len(pin[t])) for t in outputs if t[0] == kind)
                       for kind in ("V", "D"))
            require(vd == (F(3, 2), F(1)), name + " missing-edge P coefficients")

    # Fully clear the old I pool, then normalize each actual local P row.
    # Test simultaneous column sums, not separate P and B matchings.
    loads = {t: F(0) for t in set(pin) | set(binv)}
    for p, outputs in pf.items():
        row = fraction_sum(F(1, len(pin[t])) / kp[p] for t in outputs)
        require(row == 1, name + " normalized P row")
        for t in outputs:
            loads[t] += F(1, len(pin[t])) / kp[p]
    residual = {t: 1 - load for t, load in loads.items()}
    b_rows = {}
    for b, outputs in bf.items():
        b_rows[b] = fraction_sum(residual[t] / len(binv[t]) for t in outputs)
        lower = F(21, 20) if len(edges) == 10 else (F(27, 20) if ps else F(5, 4))
        require(b_rows[b] >= lower, name + " joint local B row")
        for t in outputs:
            loads[t] += residual[t] / len(binv[t])
    require(all(0 <= load <= 1 for load in loads.values()), name + " joint columns")
    print("LOCAL", name, "edges=" + str(len(edges)), "P=" + str(len(ps)),
          "B=" + str(len(bs)), "min_KP=" + (str(min(kp.values())) if kp else "none"),
          "min_KB=" + (str(min(kb.values())) if kb else "none"),
          "min_B_after_P=" + (str(min(b_rows.values())) if b_rows else "none"),
          "max_joint_column=" + str(max(loads.values(), default=F(0))))


def coefficient_check():
    # Twenty compositions of three common-neighbor positions. This checks a
    # coefficient identity, not a sweep through all five-vertex graphs.
    count = 0
    for a in range(4):
        for b in range(4 - a):
            for c in range(4 - a - b):
                d = 3 - a - b - c
                bits = [(1, 0)] * a + [(0, 1)] * b + [(1, 1)] * c + [(0, 0)] * d
                lhs = F(0)
                for j, (x, y) in enumerate(bits):
                    others = [bits[k] for k in range(3) if k != j]
                    m = others[0][0] * others[1][1] + others[0][1] * others[1][0]
                    lhs += F(4 * m, (1 + x) * (1 + y))
                rhs = a * b * (2 + 2 * d - c) + c * (5 - c + d - 2 * d * d + c * d)
                require(lhs == rhs, "B coefficient identity")
                count += 1
    print("COEFFICIENT common-neighbor compositions=" + str(count) + " exact identity")


# Sparse polynomials and rational functions in e,z,i,eta. Equality is formal
# cross multiplication over Q, rather than evaluation at sample parameters.
NV = 4


def poly(value):
    return {(0,) * NV: F(value)} if value else {}


def padd(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def pmul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            out[k] = out.get(k, F(0)) + va * vb
    return {k: v for k, v in out.items() if v}


class Rat:
    def __init__(self, value=0, numerator=None, denominator=None):
        self.n = poly(value) if numerator is None else numerator
        self.d = poly(1) if denominator is None else denominator

    @staticmethod
    def cast(other):
        return other if isinstance(other, Rat) else Rat(other)

    def __add__(self, other):
        other = self.cast(other)
        return Rat(numerator=padd(pmul(self.n, other.d), pmul(other.n, self.d)),
                   denominator=pmul(self.d, other.d))

    __radd__ = __add__

    def __neg__(self):
        return Rat(numerator={k: -v for k, v in self.n.items()}, denominator=self.d)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        other = self.cast(other)
        return Rat(numerator=pmul(self.n, other.n), denominator=pmul(self.d, other.d))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        require(bool(other.n), "formal zero denominator")
        return Rat(numerator=pmul(self.n, other.d), denominator=pmul(self.d, other.n))

    def __rtruediv__(self, other):
        return self.cast(other) / self

    def __eq__(self, other):
        other = self.cast(other)
        return pmul(self.n, other.d) == pmul(other.n, self.d)


def variable(j):
    exponent = tuple(int(k == j) for k in range(NV))
    return Rat(numerator={exponent: F(1)})


def algebra_check():
    e, z, i, eta = map(variable, range(NV))
    av, ad = 1 - 3 * z / (7 * e - 4), 1 - z / e
    full = F(5, 4) * av + F(5, 8) * ad
    almost = F(3, 2) * av + ad
    require(full == F(15, 8) - 5 * (13 * e - 4) * z / (8 * e * (7 * e - 4)), "K5 zeta")
    require(almost == F(5, 2) - (23 * e - 8) * z / (2 * e * (7 * e - 4)), "K5-e zeta")
    require((F(3, 2) * av + F(3, 4) * ad) * (1 - 1 / full)
            == F(6, 5) * (full - 1), "K5 row identity")
    tfull = e * (7 * e - 4) / (15 * (13 * e - 4))
    talmost = e * (7 * e - 4) / (23 * e - 8)
    require(F(5, 4) * (1 - 3 * tfull / (7 * e - 4))
            + F(5, 8) * (1 - tfull / e) == F(11, 6), "K5 boundary")
    require(F(3, 2) * (1 - 3 * talmost / (7 * e - 4))
            + 1 - talmost / e == 2, "K5-e boundary")
    require(F(9, 4) * (1 - F(7, 45) - F(2, 5)) == 1, "proper boundary")
    require(F(5, 4) * (1 - F(1, 5)) == 1, "no Hamilton boundary")
    require(6 * (e - 1) / (7 * e - 4) + e / (7 * e - 1)
            == 1 - (17 * e - 2) / ((7 * e - 4) * (7 * e - 1)), "B old-row exclusion")
    require(1 / (i + eta) - (1 - eta) / i
            == eta * (i + eta - 1) / (i * (i + eta)), "non-I priority edge monotonicity")
    require(i * ((1 - eta) / i) + eta == 1, "eta<1 unit row")
    require(eta * (1 / eta) == 1, "eta>=1 unit row")
    print("ALGEBRA formal rational identities: four thresholds, two zeta formulas, K5 row, old exclusion, both priority branches")
    print("SIGNS analytic assumptions: e>=6; 0<=z<=e; i>0; eta>=0; i+eta>=1")


def inverse_grid_check():
    # A fixed root and two fixed matching blocks, not a graph search.
    grid = []
    for a, c in it.product((1, 2), (3, 4)):
        b, d = 3 - a, 7 - c
        grid.append(cycle_edges((0, a, b, d, c)))
    pair_sizes = sorted(len(x | y) for x, y in it.combinations(grid, 2))
    triple_sizes = sorted(len(set().union(*g)) for g in it.combinations(grid, 3))
    require(min(pair_sizes) == 7 and triple_sizes == [9] * 4
            and len(set().union(*grid)) == 10, "2x2 inverse grid edge unions")
    print("GRID pair-union edges=" + str(pair_sizes), "triple-union edges=" + str(triple_sizes), "four-union edges=10")


def old_long_inverse_check():
    for e, neighbors in ((6, {0, 3}), (8, {0, 3}), (8, {0, 5})):
        r = tuple(range(e))
        slots = set()
        z = 0
        for j in range(e):
            if r[j] in neighbors and r[(j + 3) % e] in neighbors:
                z += 1
                pair = edge(r[(j + 1) % e], r[(j + 2) % e])
                path = tuple(r[(j + 3 + k) % e] for k in range(e - 2))
                for p in (path, path[::-1]):
                    slots.add((canon((-1,) + p), pair))
        require(len(slots) == 2 * z, "old I direction/borrowed-block uniqueness")
        require(z == (2 if e == 6 else 1), "three-step count boundary")
        require(canon(r) != canon(r[::-1]), "R reverse remains distinct")
        print("OLD_LONG_I e=" + str(e), "root_neighbors=" + str(sorted(neighbors)), "z=" + str(z), "distinct_inverse_sources=" + str(len(slots)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--draft", type=Path, required=True)
    parser.add_argument("--technical", type=Path, required=True)
    parser.add_argument("--repository-root", type=Path, required=True)
    args = parser.parse_args()
    verify_hash(args.draft, DRAFT_HASH, "draft")
    verify_hash(args.technical, TECH_HASH, "technical")
    for relative, expected in DEPENDENCIES.items():
        verify_hash(args.repository_root / relative, expected, relative)
    completed = subprocess.run(["git", "-C", str(args.repository_root), "merge-base", "--is-ancestor", BASELINE, "HEAD"], capture_output=True)
    require(completed.returncode == 0, "repository baseline is not an ancestor of HEAD")
    print("BASELINE_ANCESTOR", BASELINE, "true (successor HEAD permitted)")

    complete = set(it.combinations(range(5), 2))
    pentagon = cycle_edges((0, 1, 2, 3, 4))
    triangle_pair = cycle_edges((0, 1, 2)) | {(3, 4)}
    supports = [
        ("C5", pentagon),
        ("C5_plus_02", pentagon | {(0, 2)}),
        ("C5_plus_02_03", pentagon | {(0, 2), (0, 3)}),
        ("C5_plus_02_13", pentagon | {(0, 2), (1, 3)}),
        ("K5_minus_disjoint_01_23", complete - {(0, 1), (2, 3)}),
        ("K5_minus_incident_01_02", complete - {(0, 1), (0, 2)}),
        ("K5_minus_01", complete - {(0, 1)}),
        ("K5", complete),
        ("triangle_pair_one_bridge", triangle_pair | {(0, 3)}),
        ("triangle_pair_common_root", triangle_pair | {(0, 3), (0, 4)}),
    ]
    for name, edges in supports:
        local_check(name, edges)
    coefficient_check()
    inverse_grid_check()
    old_long_inverse_check()
    algebra_check()
    print("SCOPE: ten named five-point supports; three named long-ring slots; coefficient/formal-algebra diagnostics only")
    print("NOT_RUN: old audit scripts; graph-order enumeration; Lean; Lake; CI; remote operations")
    print("RESULT: all stated diagnostics passed; the original inequality remains unproved")


if __name__ == "__main__":
    main()

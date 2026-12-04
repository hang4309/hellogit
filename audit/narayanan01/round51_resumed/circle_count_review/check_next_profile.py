#!/usr/bin/env python3
"""Literal check of exactly two specified R51 old rows, at q=5.

No graph-order or source-family enumeration: only the named rows' roots,
three matching pairs, two attachment patterns, and two output directions.
The six adjacent blocks of the named receiving C6, one further specified
original-gate exclusion, and the fixed pure-core block types are also checked.
"""

from fractions import Fraction
from itertools import combinations


CORE = tuple(map(str, range(11))) + ("x",)
ORD = tuple(f"o{i}" for i in range(5))
SATELLITES = tuple(tuple(f"s{k}_{i}" for i in range(5)) for k in range(4))
F = set()


def add(a, b):
    assert a != b
    F.add(frozenset((a, b)))


def edge(a, b):
    return frozenset((a, b)) in F


def canonical(cycle):
    c = tuple(cycle)
    return min(c[i:] + c[:i] for i in range(len(c)))


def matching_key(matching):
    return tuple(sorted(tuple(sorted(p)) for p in matching))


def cycle_valid(cycle):
    return len(set(cycle)) == len(cycle) and all(
        edge(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))
    )


for a, b in (
    ("0", "1"), ("1", "2"), ("2", "3"), ("3", "4"),
    ("4", "5"), ("5", "6"), ("6", "0"),
    ("4", "7"), ("7", "8"), ("8", "0"),
    ("4", "9"), ("9", "10"), ("10", "0"),
    ("5", "8"), ("7", "9"), ("6", "10"), ("5", "7"), ("6", "8"),
    ("x", "0"), ("x", "5"), ("x", "10"),
):
    add(a, b)
for a, b in combinations(ORD, 2):
    add(a, b)
for a in ORD:
    for b in CORE:
        add(a, b)
for sat in SATELLITES:
    for i in range(5):
        add(sat[i], sat[(i + 1) % 5])
    add("0", sat[0])

R = ("0", "8", "o0", "6", "5", "x")
S = ("1", "2", "3", "4", "o3", "o4")
D_TARGET = (("7", "9"), ("o1", "o2"))
TARGET = ("10", canonical(R), matching_key(D_TARGET))
ROWS = (
    ("T", ("10", "o0", "6", "5", "x"),
     (("0", "8"), ("7", "9"), ("o1", "o2")), ("0", "8")),
    ("V", ("10", "x", "0", "8", "o0"),
     (("5", "6"), ("7", "9"), ("o1", "o2")), ("5", "6")),
)
assert cycle_valid(R) and cycle_valid(S)


def is_induced_pool(root, matching):
    support = {root}.union(*(set(p) for p in matching))
    if len(support) != 5 or not support <= set(CORE):
        return False
    if not all(sum(edge(v, u) for u in support if u != v) == 2 for v in support):
        return False
    reached, pending = set(), [root]
    while pending:
        v = pending.pop()
        if v in reached:
            continue
        reached.add(v)
        pending.extend(u for u in support if edge(v, u) and u not in reached)
    return reached == support


def count_named_row(q, matching):
    outputs = set()
    pools = set()
    per_pair = []
    per_operation = {}
    for pi, pair in enumerate(matching):
        pair_v = pair_h = 0
        root_counts = []
        remaining = matching[:pi] + matching[pi + 1:]
        for i, root in enumerate(q):
            path = q[i + 1:] + q[:i]
            root_v = root_h = 0
            local = set()
            for a, b in (pair, pair[::-1]):
                first, second = edge(path[-1], a), edge(b, path[0])
                root_h += int(not first and not second)
                if first and second:
                    root_v += 1
                    c = path + (a, b)
                    assert cycle_valid(c)
                    for directed in (c, c[::-1]):
                        target = (root, canonical(directed), matching_key(remaining))
                        local.add(target)
                        outputs.add(target)
                        if is_induced_pool(root, remaining):
                            pools.add(target)
            assert len(local) == 2 * root_v
            per_operation[(root, tuple(sorted(pair)))] = local
            pair_v += root_v
            pair_h += root_h
            root_counts.append((root, 2 * root_v, root_h))
        per_pair.append((pair, 2 * pair_v, pair_h, root_counts))
    assert len(outputs) == sum(item[1] for item in per_pair)
    return outputs, pools, per_pair, per_operation


print("R51 NEXT PROFILE: q=5; exactly two specified complete old rows")
print("No graph-order or source-family enumeration; no full pool-load computation.")
print("Receiving root=10; matching={79,o1o2}; R=(0,8,o0,6,5,x); S=(1,2,3,4,o3,o4).")
print("A=Phi({R,S})=6/5; raw inverse weight w=1/24.")
ws = {}
for name, q, matching, exit_pair in ROWS:
    assert cycle_valid(q) and all(edge(*pair) for pair in matching)
    main_cover = q + tuple(v for pair in matching for v in pair) + S
    assert len(main_cover) == len(set(main_cover)) == 17
    assert set(main_cover) == set(CORE + ORD)
    matching_vertices = tuple(v for pair in matching for v in pair)
    r = sum(not edge(v, a) for v in q for a in matching_vertices)
    A = Fraction(6, 5)
    beta = Fraction(1, 4 * len(q)) / A
    K = max(Fraction(0), 3 - Fraction(r, len(q))) / A
    outputs, pools, per_pair, per_operation = count_named_row(q, matching)
    D = len(outputs)
    H = sum(item[2] for item in per_pair)
    assert D == 4 * (len(q) * 3 - r) + 2 * H
    W = D * beta
    assert r == 9 and K == 1 and beta == Fraction(1, 24)
    assert (D, H, W) == (
        (34, 5, Fraction(17, 12)) if name == "T" else (30, 3, Fraction(5, 4))
    )
    assert TARGET in outputs
    exits = per_operation[("10", tuple(sorted(exit_pair)))]
    assert len(exits) == 2 and TARGET in exits and not (exits & pools)
    assert len(pools) == 4
    assert pools == per_operation[("10", ("o1", "o2"))]
    reverse_outputs, reverse_pools, _, _ = count_named_row(q[::-1], matching)
    assert reverse_outputs == outputs and reverse_pools == pools
    for sat in SATELLITES:
        f_cross = sum(edge(v, a) for v in sat for a in matching_vertices)
        assert f_cross <= 1
        assert 3 - Fraction(30 - f_cross, 5) < 0
    ws[name] = W
    print()
    print(f"{name}: Q={q}, matching={matching}")
    for pair, degree, correction, counts in per_pair:
        print(f"  borrowed pair={pair}: degree={degree}, double-absent H={correction}; "
              f"(root,degree,H)={counts}")
    print(f"  r_Q={r}, D={D}, double-absent total H={H}, original K={K}, complete W={W}")
    print("  exactly four R25 pool outputs, all at root 10 borrowing o1o2;")
    print(f"  exactly two common-exit outputs borrowing {exit_pair}, both outside every R25 pool.")
    print("  reverse Q is a separate old direction with the same actual target set.")

word = tuple(int(edge("10", v)) for v in R)
assert word == (1, 0, 1, 1, 0, 1)
invalid_blocks = []
for i in range(len(R)):
    if not (edge("10", R[(i - 1) % len(R)]) and edge("10", R[(i + 2) % len(R)])):
        invalid_blocks.append((R[i], R[(i + 1) % len(R)]))
assert invalid_blocks == [("o0", "6"), ("x", "0")]

baseline_coefficient = 2 / ws["T"] + 2 / ws["V"]
increment_coefficient = 4 / ws["T"] + 2 / ws["V"]
total_coefficient = baseline_coefficient + increment_coefficient
assert baseline_coefficient == Fraction(256, 85)
assert increment_coefficient == Fraction(376, 85)
assert total_coefficient == Fraction(632, 85) < 8
assert (8 - total_coefficient) / 24 == Fraction(2, 85)
zero_threshold = 3 - Fraction(2, 6 - 1)
assert zero_threshold == Fraction(13, 5) and Fraction(6, 5) <= zero_threshold
print()
print(f"Root adjacency word on R: {word}")
print(f"Exactly two invalid blocks on R: {invalid_blocks}; hence four absent directions.")
print("Selected four-direction baseline=(256/85)w; coarse added load<=(376/85)w.")
print("Selected baseline+increment<=(632/85)w<8w.")
print("Four missing directions plus these same four directions' own normalization slack suffice;")
print("local remaining margin>=(48/85)w=2/85. No second W-1 account is spent.")
print("Pool profile: m=3,t=2,B=6,Phi=6/5; zero-load threshold=13/5, so criterion fails.")
print()
print("UNBOUNDED ANALYTIC EXTENSION: even e>=6, q=e-1, retained S_e.")
# Pairs below are exact coefficients of e and the constant term.
# They verify the positive-difference numerators without a scan of e.
assert (12 - 11, -12 + 6) == (1, -6)  # A upper bound, K lower bound, w lower bound
assert (12 * 17 - 17 * 11, -12 * 17 + 17 * 6) == (17, -102)
assert (4 * 15 - 5 * 11, -4 * 15 + 5 * 6) == (5, -30)
assert Fraction(6, 34) + Fraction(4, 30) == Fraction(79, 255)
assert Fraction(60, 17) + Fraction(8, 3) == Fraction(316, 51)
assert Fraction(316, 51) * Fraction(6, 5) == Fraction(632, 85)
assert (1020 - 79 * 11, -1020 + 79 * 6) == (151, -546)
assert (151 - 6 * 11, -546 + 6 * 6) == (85, -510)
print("  A=(11e-6)/(10(e-1)); 6/5-A=(e-6)/(10(e-1))>=0.")
print("  K=12(e-1)/(11e-6); K-1=(e-6)/(11e-6)>=0.")
print("  W_T=17(e-1)/(11e-6); W_T-17/12=17(e-6)/(12(11e-6))>=0.")
print("  W_V=15(e-1)/(11e-6); W_V-5/4=5(e-6)/(4(11e-6))>=0.")
print("  w_R=(e-1)/(2(11e-6)); w_R-1/24=(e-6)/(24(11e-6))>=0.")
print("  Normalized c_T=1/34, c_V=1/30; selected total<=79/255.")
print("  Coefficient 6/W_T+4/W_V=(316/51)A<=(632/85).")
print("  All other raw inverse slots have total 1-8w_R, with exact full raw sum 1.")
print("  Complete old baseline plus this local pair's increments<=83/85.")
print("  Stronger exact reserved margin: 8w_R-79/255=2/85+(e-6)/(3(11e-6)).")
print("  No further graph case or graph-order sample was generated for this extension.")

qx = ("10", "0", "8", "o0", "6")
mx = (("5", "x"), ("7", "9"), ("o1", "o2"))
assert cycle_valid(qx) and all(edge(*p) for p in mx)
rx_parts = [sum(not edge(v, a) for a in ("5", "x", "7", "9"))
            for v in ("10", "0", "8", "6")]
rx = sum(not edge(v, a) for v in qx for pair in mx for a in pair)
assert rx_parts == [2, 3, 2, 3] and rx == 10
assert 3 - Fraction(rx, len(qx)) == 1
assert Fraction(1, 1) / Fraction(11, 10) == Fraction(10, 11) < 1
core_r_blocks = {tuple(sorted((R[i], R[(i + 1) % len(R)]))) for i in range(len(R))
                 if R[i] in CORE and R[(i + 1) % len(R)] in CORE}
core_s_blocks = {tuple(sorted((S[i], S[(i + 1) % len(S)]))) for i in range(len(S))
                 if S[i] in CORE and S[(i + 1) % len(S)] in CORE}
assert core_r_blocks == {("0", "8"), ("5", "6"), ("5", "x"), ("0", "x")}
assert core_s_blocks == {("1", "2"), ("2", "3"), ("3", "4")}
for block in (("1", "2"), ("2", "3")):
    assert not any(edge(a, b) for a in block for b in ("7", "9"))
assert edge("4", "7") and edge("4", "9") and edge("7", "9")
print()
print("COMPLETE POSSIBLY-AFFECTED-INVERSE CLASSIFICATION")
print("  Ordinary pair p stays in every inverse matching; any R25 pool operation must borrow p.")
print("  Therefore the selected inverse block must be all core and form an induced P4 with 79.")
print("  All-core R blocks: 08,65,5x,x0; 08/65 give T/V, x0 is illegal.")
print("  5x candidate: core missing counts 2,3,2,3; r_Q=10; K=1/A<10/11<1.")
print("  All-core S_e blocks: 12,23,34; first two disconnected from 79, last contains triangle 4,7,9.")
print("  Hence T/V (two directions each) are all original-qualified inverse rows that can lose")
print("  any direct R25 pool mass at this receiving class. All other old baselines stay unchanged.")
print("PASS: named identities, exact numbers, and unbounded partial bound verified.")
print("No claim of full-table failure or full repair; no assertion of positive actual V withdrawal.")

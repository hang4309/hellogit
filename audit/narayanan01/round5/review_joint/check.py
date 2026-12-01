#!/usr/bin/env python3
"""Independent, self-contained fixed local checks for the round-5 joint draft.

No repository imports, author code, graph-order search, exhaustive graph
enumeration, Lean, or CI.  The code checks actual canonical objects, not objects
tagged with a chosen source type or a chosen new cycle.  Python 3 stdlib only.
Run from any directory: python3 /path/to/check.py
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import factorial


CHANNELS = ("I", "S", "C", "P")


def edge(x, y):
    assert x != y
    return (min(x, y), max(x, y))


def canon(c):
    c = tuple(c)
    assert len(c) >= 2 and len(set(c)) == len(c)
    if len(c) == 2:
        return tuple(sorted(c))
    return min(c[i:] + c[:i] for i in range(len(c)))


def reverse(c):
    return canon(tuple(reversed(c)))


def family(cs):
    return tuple(sorted(canon(c) for c in cs))


@dataclass(frozen=True)
class Source:
    q: tuple
    evens: tuple
    pairs: tuple


@dataclass(frozen=True)
class Target:
    root: int
    cycles: tuple


def source(q, evens=(), pairs=()):
    return Source(canon(q), family(evens), family(pairs))


def target(root, cycles):
    return Target(root, family(cycles))


def all_source_cycles(s):
    return (s.q,) + s.evens + s.pairs


def source_vertices(s):
    return frozenset(x for c in all_source_cycles(s) for x in c)


def target_parts(t):
    odds = tuple(c for c in t.cycles if len(c) % 2)
    evens = tuple(c for c in t.cycles if len(c) >= 4 and len(c) % 2 == 0)
    pairs = tuple(c for c in t.cycles if len(c) == 2)
    return odds, evens, pairs


@dataclass(frozen=True)
class Graph:
    n: int
    missing: frozenset = frozenset()

    def has(self, x, y):
        return x != y and edge(x, y) not in self.missing

    def cycle(self, c):
        return all(self.has(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))

    def valid_source(self, s):
        cs = all_source_cycles(s)
        vs = tuple(x for c in cs for x in c)
        return (len(s.q) >= 3 and len(s.q) % 2 == 1
                and all(len(c) >= 4 and len(c) % 2 == 0 for c in s.evens)
                and all(len(c) == 2 for c in s.pairs)
                and len(vs) == self.n and set(vs) == set(range(self.n))
                and all(self.cycle(c) for c in cs))

    def valid_target(self, t):
        odds, _, _ = target_parts(t)
        vs = (t.root,) + tuple(x for c in t.cycles for x in c)
        return (len(odds) in (0, 2)
                and len(vs) == self.n and set(vs) == set(range(self.n))
                and all(self.cycle(c) for c in t.cycles))


def D(a, b):
    return 2 * a * b + a + b + 3 * (a == 3) + 3 * (b == 3)


def phi(evens):
    return sum((F(len(c), 2 * (len(c) - 1)) for c in evens), F())


def A(s):
    return phi(s.evens) + F(len(s.q) + 1, 2 * len(s.q))


def after(c, v):
    i = c.index(v)
    return c[i + 1:] + c[:i]


def forward(s, g):
    """Construct output objects directly from the original source."""
    assert g.valid_source(s)
    out = {k: [] for k in CHANNELS}
    for v in s.q:
        path = after(s.q, v)
        for j, pair in enumerate(s.pairs):
            remaining = s.pairs[:j] + s.pairs[j + 1:]
            for block in (pair, tuple(reversed(pair))):
                cycle = path + block
                if g.cycle(cycle):
                    for direction in (canon(cycle), reverse(cycle)):
                        out["I"].append(target(v, s.evens + remaining + (direction,)))
        for a in range(3, len(s.q) - 3, 2):
            left, right = path[:a], path[a:]
            if g.cycle(left) and g.cycle(right):
                out["S"].append(target(v, s.evens + s.pairs + (left, right)))

    for j, c in enumerate(s.evens):
        remaining = s.evens[:j] + s.evens[j + 1:]
        for v in c:
            contracted = after(c, v)
            if g.cycle(contracted):
                out["C"].append(target(v, (s.q,) + remaining + s.pairs + (contracted,)))

    for i, j in combinations(range(len(s.pairs)), 2):
        vertices = s.pairs[i] + s.pairs[j]
        remaining = tuple(p for k, p in enumerate(s.pairs) if k not in (i, j))
        for v in vertices:
            triple = tuple(sorted(x for x in vertices if x != v))
            if g.cycle(triple):
                for direction in (canon(triple), reverse(triple)):
                    out["P"].append(target(v, (s.q,) + s.evens + remaining + (direction,)))

    # These are candidate lists: multiplicity is tested before making any set.
    seen = set()
    for channel, values in out.items():
        assert len(values) == len(set(values)), ("duplicate forward", channel, s)
        assert not seen.intersection(values), ("cross-channel duplicate", channel, s)
        assert all(g.valid_target(t) for t in values)
        seen.update(values)
    return out


def opened(c, cut):
    """Delete directed edge c[cut] -> c[cut+1], retaining its directed path."""
    return c[cut + 1:] + c[:cut + 1]


def inverse(t, g):
    """Recover sources solely from unmarked target cycles and the root."""
    assert g.valid_target(t)
    odds, evens, pairs = target_parts(t)
    incoming = {k: [] for k in CHANNELS}

    def put(channel, s):
        if g.valid_source(s):
            incoming[channel].append(s)

    if not odds:
        for j, c in enumerate(evens):
            remaining = evens[:j] + evens[j + 1:]
            for i in range(len(c)):
                block = (c[i], c[(i + 1) % len(c)])
                rest = tuple(c[(i + 2 + k) % len(c)] for k in range(len(c) - 2))
                q = (t.root,) + rest
                for direction in (canon(q), reverse(q)):
                    put("I", source(direction, remaining, pairs + (block,)))
    else:
        assert len(odds) == 2
        for first, second in (odds, tuple(reversed(odds))):
            for i in range(len(first)):
                for j in range(len(second)):
                    q = (t.root,) + opened(first, i) + opened(second, j)
                    put("S", source(q, evens, pairs))

        for old, generated in (odds, tuple(reversed(odds))):
            for i in range(len(generated)):
                restored = generated[:i + 1] + (t.root,) + generated[i + 1:]
                put("C", source(old, evens + (restored,), pairs))
            if len(generated) == 3:
                for partner in generated:
                    other = tuple(x for x in generated if x != partner)
                    put("P", source(old, evens, pairs + ((t.root, partner), other)))

    seen = set()
    for channel, values in incoming.items():
        assert len(values) == len(set(values)), ("duplicate inverse slot", channel, t)
        assert not seen.intersection(values), ("cross-channel inverse duplicate", channel, t)
        seen.update(values)
    return incoming


def weight(channel, s, t):
    if channel == "I":
        return F(1, 4 * len(s.q)) / A(s)
    odds, _, _ = target_parts(t)
    return F(1, D(*(len(c) for c in odds)))


def column(t, incoming):
    return sum((weight(k, s, t) for k in CHANNELS for s in incoming[k]), F())


def row_bounds(s, g, out):
    L, m = len(s.q), len(s.pairs)
    mv = tuple(x for p in s.pairs for x in p)
    r = sum(not g.has(x, y) for x in s.q for y in mv)
    u = sum(not g.has(x, y) for x, y in combinations(mv, 2))
    K = max(F(), F(m) - F(r, L)) / A(s)
    S = sum((F(1, D(a, L - 1 - a))
             for v in s.q for a in range(3, L - 3, 2)
             if g.has(after(s.q, v)[0], after(s.q, v)[a - 1])
             and g.has(after(s.q, v)[a], after(s.q, v)[-1])), F())
    C = sum((F(sum(g.has(c[(i - 1) % len(c)], c[(i + 1) % len(c)])
                   for i in range(len(c))), D(L, len(c) - 1))
             for c in s.evens), F())
    P = F(max(0, 4 * m * (m - 1) - 4 * u), D(L, 3))
    actual = {k: sum((weight(k, s, t) for t in out[k]), F()) for k in CHANNELS}
    assert actual["I"] >= K and actual["S"] == S
    assert actual["C"] == C and actual["P"] >= P
    assert len(out["I"]) >= max(0, 4 * L * m - 4 * r)
    assert len(out["P"]) >= max(0, 4 * m * (m - 1) - 4 * u)
    return r, u, K + S + C + P, sum(actual.values(), F())


def make_source(L, even_lengths, m):
    at = L
    evens = []
    for p in even_lengths:
        evens.append(tuple(range(at, at + p)))
        at += p
    pairs = [tuple(range(at + 2 * i, at + 2 * i + 2)) for i in range(m)]
    at += 2 * m
    return source(tuple(range(L)), evens, pairs), at


def make_target(odd_lengths, even_lengths, m):
    at = 1
    cycles = []
    for p in tuple(odd_lengths) + tuple(even_lengths) + (2,) * m:
        cycles.append(tuple(range(at, at + p)))
        at += p
    return target(0, cycles), at


def counts(mapping):
    return ",".join(f"{k}:{len(mapping[k])}" for k in CHANNELS)


def check_target(name, t, g, expected=None):
    incoming = inverse(t, g)
    c = tuple(len(incoming[k]) for k in CHANNELS)
    if expected is not None:
        assert c == expected, (name, c, expected)
    load = column(t, incoming)
    assert load <= 1
    recovered = 0
    for k in CHANNELS:
        for s in incoming[k]:
            assert t in forward(s, g)[k], ("inverse lacks forward", name, k)
            if k == "I":
                assert A(s) == phi(target_parts(t)[1])
            recovered += 1
    print(f"target {name}: {counts(incoming)}; load={load}; inverse_to_forward={recovered}")
    return incoming


def check_source(name, s, g):
    out = forward(s, g)
    recovered = 0
    for k in CHANNELS:
        for t in out[k]:
            incoming = inverse(t, g)
            assert s in incoming[k], ("forward lacks inverse", name, k)
            assert column(t, incoming) <= 1
            recovered += 1
    r, u, gamma, actual = row_bounds(s, g, out)
    assert actual >= gamma
    print(f"source {name}: {counts(out)}; r={r}; u={u}; Gamma={gamma}; row={actual}; forward_to_inverse={recovered}")
    return out, gamma, actual


def main():
    print("Independent round-5 JOINT fixed local checks; Python stdlib; no graph-order search.")
    print("Canonical objects: cycle rotations identified, reversals retained, cycle families unordered.")

    for name, odd_lengths, even_lengths, m, expected in (
        ("T44_equal_old_new", (), (4, 4), 1, (16, 0, 0, 0)),
        ("T46_different_odd_sources", (), (4, 6), 1, (20, 0, 0, 0)),
        ("T0_pairs_only", (), (), 3, (0, 0, 0, 0)),
        ("T33_equal_identities_plus_two_old_fours", (3, 3), (4, 4), 1, (0, 18, 6, 6)),
        ("T35_all_three_source_types", (3, 5), (4,), 1, (0, 30, 8, 3)),
        ("T55_equal_without_triangle", (5, 5), (4,), 1, (0, 50, 10, 0)),
    ):
        t, n = make_target(odd_lengths, even_lengths, m)
        incoming = check_target(name + "_complete", t, Graph(n), expected)
        if name == "T46_different_odd_sources":
            groups = Counter(len(s.q) for s in incoming["I"])
            assert groups == Counter({3: 8, 5: 12})
            print("I competition at T46: old-odd-length 3 has 8 sources; old-odd-length 5 has 12 sources; common A=19/15.")
        if odd_lengths:
            second_first = 1 + odd_lengths[0]
            missing = frozenset((edge(0, 1), edge(0, second_first), edge(1, second_first)))
            check_target(name + "_missing_three_reconnections", t, Graph(n, missing))
        elif even_lengths:
            second_first = 1 + even_lengths[0]
            missing = frozenset((edge(0, 1), edge(0, second_first)))
            check_target(name + "_missing_root_edges", t, Graph(n, missing))

    s9, n9 = make_source(9, (4, 4), 2)
    check_source("Q9_E44_M2_complete", s9, Graph(n9))
    missing9 = frozenset(map(lambda p: edge(*p), ((0, 17), (1, 19), (17, 19), (9, 11), (0, 2))))
    check_source("Q9_E44_M2_missing_five_edges", s9, Graph(n9, missing9))

    s3, n3 = make_source(3, (4,), 2)
    base, _, _ = check_source("Q3_E4_M2_complete", s3, Graph(n3))
    for name, missing, expected_I_loss, expected_P_loss in (
        ("one_Q_M_edge", ((0, 7),), 4, 0),
        ("one_M_M_edge", ((7, 9),), 0, 4),
        ("two_overlapping_M_M_edges", ((7, 9), (7, 10)), 0, 6),
        ("both_old_four_diagonals", ((3, 5), (4, 6)), 0, 0),
    ):
        graph = Graph(n3, frozenset(edge(*p) for p in missing))
        out, _, _ = check_source("Q3_E4_M2_" + name, s3, graph)
        assert len(base["I"]) - len(out["I"]) == expected_I_loss
        assert len(base["P"]) - len(out["P"]) == expected_P_loss
        if name == "both_old_four_diagonals":
            assert len(out["C"]) == 0
    all_forbidden = frozenset(
        [edge(x, y) for x in s3.q for p in s3.pairs for y in p]
        + [edge(x, y) for x in s3.pairs[0] for y in s3.pairs[1]])
    out, _, _ = check_source("Q3_E4_M2_clipped_I_P_bounds", s3, Graph(n3, all_forbidden))
    assert len(out["I"]) == len(out["P"]) == 0

    # A fixed witness for the analytic C_L disjoint-union K_(2m) family.
    sp, np = make_source(7, (), 5)
    q_edges = {edge(sp.q[i], sp.q[(i + 1) % 7]) for i in range(7)}
    missing = frozenset(edge(x, y) for x, y in combinations(range(np), 2)
                        if not (x >= 7 and y >= 7) and edge(x, y) not in q_edges)
    out, gamma, _ = check_source("C7_disjoint_K10_pairing_only", sp, Graph(np, missing))
    assert tuple(len(out[k]) for k in CHANNELS) == (0, 0, 0, 80)
    assert gamma == F(16, 11)

    # A fixed witness for the completely zero local relation on C_L.
    sz, nz = make_source(7, (), 0)
    missing = frozenset(edge(x, y) for x, y in combinations(range(nz), 2)
                        if edge(x, y) not in q_edges)
    out, gamma, _ = check_source("chordless_C7_zero_relation", sz, Graph(nz, missing))
    assert all(not out[k] for k in CHANNELS) and gamma == 0
    matching_target = target(0, ((1, 2), (3, 4), (5, 6)))
    assert Graph(nz, missing).valid_target(matching_target)
    print("chordless C7: the tested relation is empty; an all-even singleton-root target exists.")

    # Exact inverse-spectrum exclusion, using complete actual targets.
    exclusions = []
    for target_name, lengths, expected_pattern in (
        ("T4", (4,), (3, ())),
        ("T6", (6,), (5, ())),
        ("T44", (4, 4), (3, (4,))),
    ):
        t, n = make_target((), lengths, 1)
        patterns = {(len(s.q), tuple(sorted(map(len, s.evens)))) for s in inverse(t, Graph(n))["I"]}
        assert patterns == {expected_pattern}
        exclusions.append(f"{target_name}<-{expected_pattern}")
    print("S0 merge exact preimage patterns: " + "; ".join(exclusions))

    # Labeled cycle counts at one fixed m, with the factorial dependence shown.
    m = 0
    n = 9 + 2 * m
    target_count = F(factorial(n), 3 * 5 * 2 ** m * factorial(m))
    source_counts = (
        F(factorial(n), 9 * 2 ** m * factorial(m)),
        F(factorial(n), 3 * 6 * 2 ** m * factorial(m)),
        F(factorial(n), 5 * 4 * 2 ** m * factorial(m)),
        F(factorial(n), 5 * 2 ** (m + 2) * factorial(m + 2)),
    )
    ratios = tuple(x / target_count for x in source_counts)
    assert ratios == (F(5, 3), F(5, 6), F(3, 4), F(3, 8))
    assert sum(ratios[:3], F()) == F(13, 4)
    assert sum(ratios, F()) == F(29, 8)
    print("T35 labeled counts at m=0: target=24192; sources=" + str(tuple(int(x) for x in source_counts))
          + "; ratios=" + str(tuple(str(x) for x in ratios)) + "; total=29/8.")
    print("General P/T35 ratio retained symbolically: 3/[4(m+1)(m+2)], including the matching factorials.")

    frontier, nf = make_source(3, (6,), 0)
    out, gamma, _ = check_source("complete_Q3_E6_short_odd_frontier", frontier, Graph(nf))
    assert gamma == F(6, 41) < 1
    assert D(3, 2 * 3 - 1) == 14 * 3 - 1
    assert 8 * F(4, D(3, 3)) == F(16, 15) > 1
    print("Contraction family arithmetic: q=8 four-cycles with L=3 gives 16/15; frontier r=3 gives 6/41.")
    print("All assertions passed. These are fixed local recovery/capacity checks, not a proof by finite enumeration.")


if __name__ == "__main__":
    main()

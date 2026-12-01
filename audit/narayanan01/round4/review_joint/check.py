#!/usr/bin/env python3
"""Independent fixed-template checks; standard library, stdout only.

This is a diagnostic of local relations, not a whole-graph search or a proof
of unbounded-parameter Hall. It reads no author implementation and no files.
All main templates use the same 15 labels: Q3, R4, and four matched pairs.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations


N = 15
Q0 = (0, 1, 2)
R0 = (3, 4, 5, 6)
M0 = ((7, 8), (9, 10), (11, 12), (13, 14))
S0 = (Q0, R0, M0)
B5 = F(7, 228)


def edge(a, b):
    return tuple(sorted((a, b)))


def cycle(xs):
    xs = tuple(xs)
    i = xs.index(min(xs))
    return xs[i:] + xs[:i]


def matching(xs):
    return tuple(sorted(edge(*p) for p in xs))


def cycles_on(xs):
    xs = sorted(xs)
    return [(xs[0],) + p for p in permutations(xs[1:])]


def target(kind, root, cs, ms):
    return (kind, root, tuple(sorted(cycle(c) for c in cs)), matching(ms))


def adjacent(a, b, missing):
    return a != b and edge(a, b) not in missing


def valid_cycle(c, missing):
    return all(adjacent(c[i], c[(i + 1) % len(c)], missing)
               for i in range(len(c)))


def valid_matching(m, missing):
    return all(adjacent(*p, missing) for p in m)


def valid34(s, missing):
    q, r, m = s
    return (valid_cycle(q, missing) and valid_cycle(r, missing)
            and valid_matching(m, missing))


def without(m, p):
    return tuple(e for e in m if e != p)


def path_after_removal(c, i):
    return tuple(c[(i + j) % len(c)] for j in range(1, len(c)))


def cut_path(c, i):
    return tuple(c[(i + 1 + j) % len(c)] for j in range(len(c)))


def unique(values, label):
    result = set(values)
    assert len(result) == len(values), ("duplicate actual target", label)
    return result


def ab_pair(s, p, missing):
    q, r, m = s
    out_a, out_b = [], []
    for i, root in enumerate(q):
        path = path_after_removal(q, i)
        for ordered in (p, p[::-1]):
            new = path + ordered
            if valid_cycle(new, missing):
                out_a.append(target("T44", root, (r, new), without(m, p)))
    for root, inserted in (p, p[::-1]):
        for i in range(3):
            new = q[:i + 1] + (inserted,) + q[i + 1:]
            if valid_cycle(new, missing):
                out_b.append(target("T44", root, (r, new), without(m, p)))
    a = unique(out_a, "34-A")
    b = unique(out_b, "34-B")
    assert a.isdisjoint(b)
    return a, b


def forward_ab(s, missing):
    out_a, out_b = [], []
    for p in s[2]:
        a, b = ab_pair(s, p, missing)
        out_a.extend(a)
        out_b.extend(b)
    a = unique(out_a, "34-A across pairs")
    b = unique(out_b, "34-B across pairs")
    assert a.isdisjoint(b)
    return a, b


def forward_merge(s, missing):
    q, r, m = s
    out_1, out_2 = [], []
    for i, root in enumerate(q):
        for j in range(4):
            new = path_after_removal(q, i) + cut_path(r, j)
            if valid_cycle(new, missing):
                out_1.append(target("T6", root, (new,), m))
    for i, root in enumerate(r):
        for j in range(3):
            new = path_after_removal(r, i) + cut_path(q, j)
            if valid_cycle(new, missing):
                out_2.append(target("T6", root, (new,), m))
    a = unique(out_1, "merge-Q-root")
    b = unique(out_2, "merge-R-root")
    assert a.isdisjoint(b)
    return a, b


def forward_d(s):
    q, r, m = s
    return unique([target("T4", v, (r,), m + (path_after_removal(q, i),))
                   for i, v in enumerate(q)], "direct deletion")


def forward_33(s, missing):
    q, r, m = s
    return unique([target("T33", v, (q, path_after_removal(r, i)), m)
                   for i, v in enumerate(r)
                   if valid_cycle(path_after_removal(r, i), missing)],
                  "four-cycle contraction")


def forward_3(s, missing):
    q, m = s
    outs = []
    for i, v in enumerate(q):
        path = path_after_removal(q, i)
        for p in m:
            for ordered in (p, p[::-1]):
                new = path + ordered
                for directed in (new, new[::-1]):
                    if valid_cycle(directed, missing):
                        outs.append(target("T4", v, (directed,), without(m, p)))
    return unique(outs, "S3 lift")


def q5(u, missing):
    return sum(edge(a, b) in missing for a, b in combinations(u, 2))


def forward_5_pair(s, p, missing):
    q, m = s
    aux = cycles_on(q) if q5(q, missing) == 0 else [q]
    outs = []
    for qprime in aux:
        for i, v in enumerate(qprime):
            path = path_after_removal(qprime, i)
            for ordered in (p, p[::-1]):
                new = path + ordered
                if valid_cycle(new, missing):
                    outs.append(target("T6", v, (new,), without(m, p)))
        for root, inserted in (p, p[::-1]):
            for i in range(5):
                new = qprime[:i + 1] + (inserted,) + qprime[i + 1:]
                if valid_cycle(new, missing):
                    outs.append(target("T6", root, (new,), without(m, p)))
    return unique(outs, "S5 auxiliary cycles")


def inverse_44(t, missing):
    _, v, cs, m = t
    a, b = set(), set()
    for j, c in enumerate(cs):
        old_r = cs[1 - j]
        for i in range(4):
            block = (c[i], c[(i + 1) % 4])
            rest = (c[(i + 2) % 4], c[(i + 3) % 4])
            src = (cycle(rest + (v,)), old_r, matching(m + (block,)))
            if valid34(src, missing):
                a.add(src)
            src = (cycle(path_after_removal(c, i)), old_r,
                   matching(m + ((v, c[i]),)))
            if valid34(src, missing):
                b.add(src)
    assert a.isdisjoint(b)
    assert len(a) <= 8 and len(b) <= 8
    return a, b


def inverse_6(t, missing):
    _, v, (c,), m = t
    a, b = set(), set()
    for i in range(6):
        seq = c[i:] + c[:i]
        src = (cycle(seq[:2] + (v,)), cycle(seq[2:]), m)
        if valid34(src, missing):
            a.add(src)
        src = (cycle(seq[3:]), cycle(seq[:3] + (v,)), m)
        if valid34(src, missing):
            b.add(src)
    assert a.isdisjoint(b)
    assert len(a) <= 6 and len(b) <= 6
    return a, b


def inverse_d(t, missing):
    _, v, (r,), m = t
    result = set()
    for p in m:
        for ordered in (p, p[::-1]):
            src = (cycle((v,) + ordered), r, without(m, p))
            if valid34(src, missing):
                result.add(src)
    return result


def inverse_3(t, missing):
    _, v, (r,), m = t
    result = set()
    for i in range(4):
        p = (r[i], r[(i + 1) % 4])
        old_pair = (r[(i + 2) % 4], r[(i + 3) % 4])
        for ordered in (p, p[::-1]):
            q = cycle((v,) + ordered)
            sm = matching(m + (old_pair,))
            if valid_cycle(q, missing) and valid_matching(sm, missing):
                result.add((q, sm))
    return result


def inverse_33(t, missing):
    _, v, cs, m = t
    result = set()
    for j, c in enumerate(cs):
        for i in range(3):
            r = cycle(c[:i + 1] + (v,) + c[i + 1:])
            s = (cs[1 - j], r, m)
            if valid34(s, missing):
                result.add(s)
    assert len(result) <= 6
    return result


def inverse_5(t, missing):
    _, v, (c,), m = t
    result = {}
    slot_weights = []
    slots = []
    for i in range(6):
        seq = c[i:] + c[:i]
        slots.append((cycle(seq[2:] + (v,)), edge(*seq[:2])))
    for i in range(6):
        slots.append((cycle(path_after_removal(c, i)), edge(v, c[i])))
    for prime, p in slots:
        if not valid_cycle(prime, missing) or not adjacent(*p, missing):
            slot_weights.append(F(0))
            continue
        zero = q5(prime, missing) == 0
        originals = cycles_on(prime) if zero else [prime]
        weight = F(1, 24) if zero else F(1)
        slot_total = F(0)
        for q in originals:
            s = (q, matching(m + (p,)))
            assert s not in result, "one actual S5 edge assigned two slots"
            assert t in forward_5_pair(s, p, missing)
            result[s] = weight
            slot_total += weight
        assert slot_total <= 1
        slot_weights.append(slot_total)
    assert len(slot_weights) == 12
    assert sum(result.values(), F(0)) <= 12
    return result


def state_t4(t, missing):
    _, v, (r,), m = t
    h = sum(adjacent(v, r[i], missing)
            and adjacent(v, r[(i + 1) % 4], missing) for i in range(4))
    a = sum(adjacent(v, x, missing) and adjacent(v, y, missing) for x, y in m)
    return h, a


def check_shared_t4(t, missing):
    h, a = state_t4(t, missing)
    old = inverse_3(t, missing)
    new = inverse_d(t, missing)
    assert len(old) == 2 * h and len(new) == 2 * a
    for s in old:
        assert t in forward_3(s, missing)
    for s in new:
        assert t in forward_d(s)
    w = (1 - F(h, 6)) / (2 * a) if a else None
    load = F(len(old), 12) + (len(new) * w if a else 0)
    assert load <= 1
    return h, a, len(old), len(new), load


def exhaustive_local_6(t, missing):
    """Enumerate only possible source structures on this target's seven points."""
    _, v, (c,), m = t
    active = set(c) | {v}
    actual34, actual5 = set(), {}
    checked34 = checked5 = 0
    for qu in combinations(sorted(active), 3):
        ru = active - set(qu)
        for q in cycles_on(qu):
            for r in cycles_on(ru):
                s = (q, r, m)
                if valid34(s, missing):
                    checked34 += 1
                    x, y = forward_merge(s, missing)
                    if t in x | y:
                        actual34.add(s)
    cached_zero = {}
    for u in combinations(sorted(active), 5):
        p = edge(*sorted(active - set(u)))
        if not adjacent(*p, missing):
            continue
        sm = matching(m + (p,))
        zero = q5(u, missing) == 0
        for q in cycles_on(u):
            if not valid_cycle(q, missing):
                continue
            s = (q, sm)
            checked5 += 1
            if zero:
                key = (u, p)
                if key not in cached_zero:
                    cached_zero[key] = forward_5_pair(s, p, missing)
                outs = cached_zero[key]
            else:
                outs = forward_5_pair(s, p, missing)
            if t in outs:
                actual5[s] = F(1, 24) if zero else F(1)
    a, b = inverse_6(t, missing)
    expected5 = inverse_5(t, missing)
    assert actual34 == a | b
    assert actual5 == expected5
    return actual34, actual5, checked34, checked5


def exhaustive_local_44(t, missing):
    """Keep one target four-cycle; enumerate the other five active points."""
    _, v, cs, m = t
    found = set()
    checked = 0
    for j, new in enumerate(cs):
        active = set(new) | {v}
        old_r = cs[1 - j]
        for u in combinations(sorted(active), 3):
            p = edge(*sorted(active - set(u)))
            for q in cycles_on(u):
                s = (q, old_r, matching(m + (p,)))
                if valid34(s, missing):
                    checked += 1
                    a, b = forward_ab(s, missing)
                    if t in a | b:
                        found.add(s)
    a, b = inverse_44(t, missing)
    assert found == a | b
    return found, checked


def check_triangle_masks():
    minimum = [None] * 7
    for mask in range(64):
        cross = [(q, x) for q in Q0 for x in M0[0]]
        missing = {edge(*e) for i, e in enumerate(cross) if (mask >> i) & 1}
        a, b = ab_pair(S0, M0[0], missing)
        na = {q for q in Q0 if adjacent(q, 7, missing)}
        nb = {q for q in Q0 if adjacent(q, 8, missing)}
        fa, fb, common = len(na), len(nb), len(na & nb)
        t = fa + fb
        assert len(a) == fa * fb - common
        assert len(b) == fa * (fa - 1) // 2 + fb * (fb - 1) // 2
        total = len(a | b)
        assert total == t * (t - 1) // 2 - common
        assert total >= max(0, 2 * t - 4, 4 * t - 12)
        minimum[t] = total if minimum[t] is None else min(minimum[t], total)
    print("triangle_pair_masks=64 actual_minima_by_t=" + repr(minimum))


def run_template(name, missing):
    missing = {edge(*e) for e in missing}
    degrees = Counter(x for e in missing for x in e)
    max_degree = max(degrees.values(), default=0)
    assert max_degree <= 5
    assert valid34(S0, missing)
    a, b = forward_ab(S0, missing)
    p, q = forward_merge(S0, missing)
    direct = forward_d(S0)
    contract = forward_33(S0, missing)
    u = sum(edge(x, y) in missing for x in Q0 for pair in M0 for y in pair)
    r = sum(edge(x, y) in missing for x in Q0 for y in R0)
    qr = sum(edge(*e) in missing for e in ((3, 5), (4, 6)))
    assert len(a | b) >= 32 - 2 * u
    assert len(p | q) >= max(0, 24 - 4 * r)
    assert len(contract) == 4 - 2 * qr
    assert u + r <= 15
    direct_weight = F(0)
    t4_summary = []
    for t in sorted(direct):
        h, denom, n3, n34, load = check_shared_t4(t, missing)
        assert denom >= 1
        direct_weight += (1 - F(h, 6)) / (2 * denom)
        t4_summary.append((t[1], h, denom, n3, n34, str(load)))
    direct_bound = F(3, 30 - u)
    assert direct_weight >= direct_bound
    total_weight = F(len(a | b), 16) + len(p | q) * B5 + direct_weight
    assert total_weight >= 1
    i44, i6, i33 = [], [], []
    for t in a | b:
        ia, ib = inverse_44(t, missing)
        assert S0 in ia | ib
        for source in ia | ib:
            ra, rb = forward_ab(source, missing)
            assert t in ra | rb
        i44.append(len(ia | ib))
    for t in p | q:
        ia, ib = inverse_6(t, missing)
        assert S0 in ia | ib
        for source in ia | ib:
            ra, rb = forward_merge(source, missing)
            assert t in ra | rb
        i6.append(len(ia | ib))
    for t in contract:
        inv = inverse_33(t, missing)
        assert S0 in inv
        for source in inv:
            assert t in forward_33(source, missing)
        i33.append(len(inv))
    print(f"template={name} n={N} missing={len(missing)} max_G_degree={max_degree}")
    print(f"  forward A={len(a)} B={len(b)} T44={len(a|b)} bound44={32-2*u}; "
          f"merge_Q={len(p)} merge_R={len(q)} T6={len(p|q)} bound6={max(0,24-4*r)}")
    print(f"  u={u} r={r} D={direct_weight} D_bound={direct_bound} "
          f"total_source_weight={total_weight}; q_R={qr} T33={len(contract)}")
    print("  T4(root,h,a,S3_preimages,S34_preimages,combined_load)=" + repr(t4_summary))
    print(f"  all_actual_outputs_roundtripped: T44={len(i44)} max_inverse={max(i44,default=0)}; "
          f"T6={len(i6)} max_inverse={max(i6,default=0)}; "
          f"T33={len(i33)} max_inverse={max(i33,default=0)}")
    if a | b:
        t = min(a | b)
        actual, candidates = exhaustive_local_44(t, missing)
        ia, ib = inverse_44(t, missing)
        print(f"  T44_independent_candidates={candidates} actual_preimages={len(actual)} "
              f"A_inverse={len(ia)} B_inverse={len(ib)} load={F(len(actual),16)}")
        if name == "complete_F":
            print("  T44_actual_target=" + repr(t))
            print("  T44_recovered_source=" + repr(min(actual)))
    if p | q:
        t = min(p | q)
        inv34, inv5, tested34, tested5 = exhaustive_local_6(t, missing)
        base5 = sum(inv5.values(), F(0))
        zero5 = sum(q5(s[0], missing) == 0 for s in inv5)
        load = base5 / 19 + len(inv34) * B5
        assert load <= 1
        print(f"  T6_independent_candidates S34={tested34} S5={tested5}; "
              f"actual_preimages S34={len(inv34)} S5_q0={zero5} S5_qpos={len(inv5)-zero5}; "
              f"S5_base={base5} shared_load={load}")
        if name == "complete_F":
            print("  T6_actual_target=" + repr(t))
            print("  T6_recovered_S34=" + repr(min(inv34)))
    return len(a | b), len(p | q), len(direct), len(contract)


def check_zero_denominator():
    t = target("T4", 0, (R0,), ((1, 2),) + M0)
    missing = {edge(0, x) for x in (1, 7, 9, 11, 13)}
    h, a, n3, n34, load = check_shared_t4(t, missing)
    assert (h, a, n3, n34, load) == (4, 0, 8, 0, F(2, 3))
    print(f"a_zero_target: h={h} a={a} S3={n3} S34={n34} "
          f"combined_load={load}; no division performed")


def check_directions():
    empty = set()
    aq, bq = forward_ab(S0, empty)
    for name, source in (
        ("reverse_Q", (cycle(Q0[::-1]), R0, M0)),
        ("reverse_R", (Q0, cycle(R0[::-1]), M0)),
    ):
        a, b = forward_ab(source, empty)
        assert len(a | b) == 48
        assert (aq | bq).isdisjoint(a | b)
        for t in a | b:
            ia, ib = inverse_44(t, empty)
            assert source in ia | ib
        print(f"direction={name} actual_T44=48 shared_with_original=0 inverse_recovered=48")


def check_arithmetic():
    values5 = []
    for u in range(16):
        for r in range(13):
            if u + r <= 15:
                w = F(32 - 2 * u, 16) + F(3, 30 - u) + B5 * max(0, 24 - 4 * r)
                values5.append((w, u, r))
    minimum = min(values5)
    assert minimum == (F(57, 56), 9, 6)
    b6 = (1 - F(12, 22)) / 12
    assert b6 >= F(1, 32)
    assert F(1, 8) - 4 * B5 == F(1, 456)
    assert F(1, 456) - F(3, 21**2) < 0
    assert F(5, 8) + F(14, 19) == F(207, 152) > 1
    values4 = []
    for u in range(13):
        for r in range(13):
            if u + r <= 12:
                w = F(24 - 2 * u, 16) + F(3, 24 - u) + F(1, 48) * max(0, 24 - 4 * r)
                values4.append((w, u, r))
    min4 = min(values4)
    assert min4 == (F(3, 4), 12, 0)
    assert F(3, 4) + F(1, 3) == F(13, 12)
    print(f"rational_bounds Delta5_integer_min={minimum}; Delta6_b={b6}; "
          f"Delta5_k8_lower={F(207,152)}; Delta4_integer_min={min4}; "
          f"Delta4_diagonal_extension={F(13,12)}")


def check_bridge():
    vertices = set(range(7))
    present = {edge(*p) for p in combinations(range(4), 2)}
    present |= {edge(*p) for p in combinations((4, 5, 6), 2)}
    present.add((3, 4))
    missing = {edge(*p) for p in combinations(vertices, 2)} - present
    degree = Counter(x for p in missing for x in p)
    assert max(degree.values()) == 4
    q = (4, 5, 6)
    four_cycles = [c for c in cycles_on(range(4)) if valid_cycle(c, missing)]
    pairings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    assert len(four_cycles) == 6 and len(pairings) == 3
    for r in four_cycles:
        s = (q, r, ())
        a, b = forward_ab(s, missing)
        p, z = forward_merge(s, missing)
        assert len(a | b) == 0 and len(p | z) == 0
        assert len(forward_d(s)) == 3
        assert len(forward_33(s, missing)) == 4
    for m in pairings:
        assert len(forward_3((q, m), missing)) == 0
    print("bridge_exact_given_objects: n=7 k=3 max_G_degree=4 A_D_S34=6 A_D_S3=3; "
          "each_S34(T44,T6,D,T33)=(0,0,3,4); each_S3_T4=0; "
          "B_residual_path=(0,5) is nonempty and outside declared domain")


def main():
    print("Independent joint-review local diagnostics; no author code executed.")
    print("Main vertex set fixed at 15; finite six-cross-edge masks and chosen missing-edge templates only.")
    check_triangle_masks()
    templates = [
        ("complete_F", []),
        ("one_cross_hole", [(0, 3)]),
        ("balanced_external_holes", [(0, x) for x in (7, 8, 9, 10, 11)]
         + [(1, x) for x in (7, 8, 12, 13, 14)]
         + [(2, x) for x in (9, 10, 11, 12, 13)]),
        ("root_capacity_skew", [(0, x) for x in (3, 4, 5, 6, 7)]
         + [(1, 3), (1, 5), (2, 3)]),
        ("mixed_holes_two_diagonals", [(0, 3), (0, 4), (1, 5), (2, 6),
         (0, 7), (0, 8), (0, 9), (1, 7), (1, 10), (1, 11),
         (2, 12), (2, 13), (2, 14), (3, 5), (4, 6)]),
        ("one_missing_diagonal", [(3, 5)]),
    ]
    outputs = [run_template(name, missing) for name, missing in templates]
    check_zero_denominator()
    check_directions()
    check_arithmetic()
    check_bridge()
    print("Completed actual output counts by template (T44,T6,D,T33)=" + repr(outputs))
    print("All stated local assertions completed. This is not external peer review or formal verification.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Round 9 targeted independent diagnostics; standard library only.

This is not an exhaustive graph search, a proof assistant, or a full Hall
verification for the Narayanan problem.  It binds the reviewed draft bytes,
checks a few local relations, and records their measured values.
"""
import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
import hashlib
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess

BASELINE = "5bfe060ba72d72768568b8346b54cbfa8b2e35f0"
DRAFT_SHA = "f27680391cd36424f5433d8a908fdb142d79208ba0fc61cb38851bc78b24dcfc"
TECHNICAL_SHA = "036c81272dc8c1c23ea2b6d33e6a02ba33e05518b713edfa8fb9e6c458a49b9e"
DEPENDENCIES = {
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md": "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
    "research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md": "7bd8ce8d821f93a616903afa9ea0bf008e7926a5805acc763275f6b5e597cc41",
    "research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md": "37cfc2a1b65a99752b95566310009537b27bdf386349d77c1ab786f53c563a9f",
    "research/NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md": "120d56f743f56c0e4d823ec3e57851a36e1104a1e32d054ad3c95a8a07ed6c4b",
    "research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md": "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md": "e645f6d313cd745249debd7178a3dbb19836f6b33a892b04a33a0ad21e93ae26",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def cycle(values):
    values = tuple(values)
    require(len(values) >= 3 and len(set(values)) == len(values), "invalid cycle")
    k = values.index(min(values))
    return values[k:] + values[:k]


def match(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def source(q, evens=(), pairs=()):
    return (cycle(q), tuple(sorted(cycle(c) for c in evens)), match(pairs))


def target(root, odds, evens=(), pairs=()):
    return (root, tuple(sorted(cycle(c) for c in odds)),
            tuple(sorted(cycle(c) for c in evens)), match(pairs))


def edges(c):
    return tuple(zip(c, c[1:] + c[:1]))


def cycle_legal(c, adjacent):
    return all(adjacent(x, y) for x, y in edges(tuple(c)))


def source_legal(s, adjacent, vertices):
    q, evens, pairs = s
    flat = list(q) + [x for c in evens for x in c] + [x for p in pairs for x in p]
    return (len(flat) == len(set(flat)) and set(flat) == vertices
            and cycle_legal(q, adjacent)
            and all(cycle_legal(c, adjacent) for c in evens)
            and all(adjacent(*p) for p in pairs))


def denominator(a, b):
    return 2*a*b+a+b+3*(a == 3)+3*(b == 3)


def split(q, root, a, adjacent, evens=(), pairs=()):
    q = tuple(q)
    k = q.index(root)
    p = q[k+1:] + q[:k]
    a_path, b_path = p[:a], p[a:]
    require(len(a_path) >= 3 and len(b_path) >= 3, "short odd segment")
    require(len(a_path) % 2 == len(b_path) % 2 == 1, "nonodd segment")
    if not adjacent(a_path[-1], a_path[0]) or not adjacent(b_path[-1], b_path[0]):
        return None
    return target(root, (a_path, b_path), evens, pairs)


def all_s_outputs(q, adjacent, evens=(), pairs=()):
    q = tuple(q)
    result = set()
    successful_slots = 0
    for k, root in enumerate(q):
        p = q[k+1:] + q[:k]
        for a in range(3, len(q)-3, 2):
            if adjacent(p[a-1], p[0]) and adjacent(p[-1], p[a]):
                successful_slots += 1
                result.add(target(root, (p[:a], p[a:]), evens, pairs))
    require(len(result) == successful_slots, "S forward duplicate")
    return result


def i_outputs(q, adjacent, evens, pairs):
    q, pairs = tuple(q), match(pairs)
    outputs = set()
    successful_slots = 0
    for k, root in enumerate(q):
        p = q[k+1:] + q[:k]
        for pair in pairs:
            other_pairs = tuple(x for x in pairs if x != pair)
            for ab in (pair, pair[::-1]):
                if adjacent(p[-1], ab[0]) and adjacent(ab[-1], p[0]):
                    c = p + ab
                    for oriented in (c, c[::-1]):
                        successful_slots += 1
                        outputs.add(target(root, (), tuple(evens)+(oriented,), other_pairs))
    require(len(outputs) == successful_slots, "I forward duplicate")
    return outputs


def p_outputs(q, adjacent, evens, pairs):
    result = set()
    for p1, p2 in combinations(match(pairs), 2):
        four = p1+p2
        remaining = tuple(p for p in match(pairs) if p not in (p1, p2))
        for root in four:
            tri = tuple(x for x in four if x != root)
            if cycle_legal(tri, adjacent):
                result.add(target(root, (q, tri), evens, remaining))
                result.add(target(root, (q, tri[::-1]), evens, remaining))
    return result


def inverse_slots(t, adjacent):
    root, (a, b), evens, pairs = t
    vertices = {root} | set(a) | set(b)
    vertices |= {x for c in evens for x in c} | {x for p in pairs for x in p}
    restored = {"S": set(), "C": set(), "P": set()}
    accepted_slots = Counter()
    for first, second in ((a, b), (b, a)):
        for j in range(len(first)):
            p1 = first[j+1:] + first[:j+1]
            for k in range(len(second)):
                p2 = second[k+1:] + second[:k+1]
                if adjacent(root, p1[0]) and adjacent(p1[-1], p2[0]) and adjacent(p2[-1], root):
                    s = source((root,)+p1+p2, evens, pairs)
                    require(source_legal(s, adjacent, vertices), "illegal S inverse")
                    require(split(s[0], root, len(first), adjacent, evens, pairs) == t,
                            "S inverse does not replay")
                    restored["S"].add(s)
                    accepted_slots["S"] += 1
        for j, (x, y) in enumerate(edges(second)):
            if adjacent(root, x) and adjacent(root, y):
                c = second[:j+1] + (root,) + second[j+1:]
                s = source(first, evens+(c,), pairs)
                require(source_legal(s, adjacent, vertices), "illegal C inverse")
                restored["C"].add(s)
                accepted_slots["C"] += 1
        if len(second) == 3:
            for partner in second:
                if adjacent(root, partner):
                    other = tuple(x for x in second if x != partner)
                    s = source(first, evens, pairs+((root, partner), other))
                    require(source_legal(s, adjacent, vertices), "illegal P inverse")
                    restored["P"].add(s)
                    accepted_slots["P"] += 1
    for name in restored:
        require(len(restored[name]) == accepted_slots[name], name+" inverse duplicate")
    for x, y in combinations(restored, 2):
        require(restored[x].isdisjoint(restored[y]), "cross-channel source duplicate")
    da = sum(adjacent(root, x) for x in a)
    db = sum(adjacent(root, x) for x in b)
    ca = sum(adjacent(root, x) and adjacent(root, y) for x, y in edges(a))
    cb = sum(adjacent(root, x) and adjacent(root, y) for x, y in edges(b))
    formula_s = sum(
        (adjacent(root, xp) and adjacent(x, yp) and adjacent(y, root))
        + (adjacent(root, yp) and adjacent(y, xp) and adjacent(x, root))
        for x, xp in edges(a) for y, yp in edges(b))
    counts = tuple(len(restored[k]) for k in ("S", "C", "P"))
    require(counts[0] == formula_s, "exact S root formula")
    require(counts[1] == ca+cb, "exact C root formula")
    require(counts[2] == (len(a) == 3)*da+(len(b) == 3)*db, "exact P root formula")
    upper = 2*da*db+ca+cb+(len(a) == 3)*da+(len(b) == 3)*db
    require(sum(counts) <= upper <= denominator(len(a), len(b)), "joint inverse bound")
    return counts, (da, db, ca, cb), upper


def algebra():
    # Coefficients of 2(e-10)(5e+77)+2(e-12)(3e+54)
    # minus (3e+54)(5e+77), computed without a CAS.
    numerator = (2*(-10)*77+2*(-12)*54-54*77,
                 2*(77-50)+2*(54-36)-(3*77+5*54), 2*5+2*3-3*5)
    require(numerator == (-6994, -411, 1), "amplification numerator")
    for e in (428, 432):
        f = F(2*(e-10), 3*e+54)+F(2*(e-12), 5*e+77)
        require(f-1 == F(e*e-411*e-6994, (3*e+54)*(5*e+77)), "amplification identity")
        print("algebra e=%d numerator=%d f=%s" % (e, e*e-411*e-6994, f))
    g18 = F(32, 97)+F(32, 126)+F(8, 125)
    require(g18 == F(494888, 763875) and F(2, 3)-g18 == F(14362, 763875), "eta endpoint")
    require((2*(2*7-29), 2*(2*11-72), -8*7) == (-30, -100, -56), "eta derivative numerators")
    print("algebra eta_bound_at_18=%s deficit_from_2/3=%s derivative_numerators=(-30,-100,-56)" % (g18, F(2, 3)-g18))


def local_k5():
    p_rows, b_rows = {}, {}
    for tail in permutations(range(1, 5)):
        q = (0,)+tail
        out = set()
        for k, root in enumerate(q):
            path = q[k+1:]+q[:k]
            out.add(("V", root, cycle(path)))
            out.add(("D", root, match((path[:2], path[2:]))))
        p_rows[cycle(q)] = out
    for support in combinations(range(5), 3):
        pair = tuple(x for x in range(5) if x not in support)
        for q in (support, support[::-1]):
            out = set()
            for k, root in enumerate(q):
                path = q[k+1:]+q[:k]
                out.add(("D", root, match((path, pair))))
                for ab in (pair, pair[::-1]):
                    c = path+ab
                    out.add(("V", root, cycle(c)))
                    out.add(("V", root, cycle(c[::-1])))
            b_rows[(cycle(q), match((pair,)))] = out
    require(len(p_rows) == 24 and len(b_rows) == 20, "local source counts")
    pc = Counter(t for row in p_rows.values() for t in row)
    bc = Counter(t for row in b_rows.values() for t in row)
    require(set(pc) == set(bc) and Counter(t[0] for t in pc) == {"V": 30, "D": 15}, "local target counts")
    for t in pc:
        require(pc[t] == (4 if t[0] == "V" else 8), "P inverse degree")
        require(bc[t] == (8 if t[0] == "V" else 4), "B inverse degree")
    pw = lambda t: F(2, 15) if t[0] == "V" else F(1, 15)
    bw = lambda t: F(1, 18) if t[0] == "V" else F(1, 9)
    require(all(sum(map(pw, row)) == 1 for row in p_rows.values()), "P row")
    require(all(sum(map(bw, row)) == 1 for row in b_rows.values()), "B row")
    loads = {pc[t]*pw(t)+bc[t]*bw(t) for t in pc}
    require(loads == {F(44, 45)}, "local joint load")
    print("local_K5 P=24 B=20 V=30 D=15 P_edges=%d B_edges=%d all_rows=1 all_columns=44/45" % (sum(pc.values()), sum(bc.values())))


def residual(blocked):
    old = {"old_a", "old_b", "modern_P"}
    new = {"new_B"}
    rel = {"old_a": {"y"} if blocked else {"y", "z"},
           "old_b": {"w"}, "modern_P": {"x", "y"}, "new_B": {"x"}}
    current = {("old_a", "y"): F(1), ("old_b", "w"): F(1), ("modern_P", "x"): F(1)}
    targets = {"w", "x", "y", "z"}
    graph = defaultdict(list)
    def add(u, v, capacity):
        ui, vi = len(graph[u]), len(graph[v])
        graph[u].append([v, vi, F(capacity), F(capacity)])
        graph[v].append([u, ui, F(0), F(0)])
        return u, ui
    def used(ref):
        e = graph[ref[0]][ref[1]]
        return e[3]-e[2]
    forward, backward = {}, {}
    for s in sorted(new):
        add("a", "s:"+s, 1)
    for s in sorted(rel):
        for t in sorted(rel[s]):
            forward[s, t] = add("s:"+s, "t:"+t, 5)
    for (s, t), weight in sorted(current.items()):
        backward[s, t] = add("t:"+t, "s:"+s, weight)
    for t in sorted(targets):
        add("t:"+t, "z", 1-sum(w for (s, v), w in current.items() if v == t))
    value, paths = F(0), []
    while True:
        parent, queue = {"a": None}, deque(["a"])
        while queue and "z" not in parent:
            u = queue.popleft()
            for index, edge in enumerate(graph[u]):
                v, rev, capacity, original = edge
                if capacity > 0 and v not in parent:
                    parent[v] = (u, index)
                    queue.append(v)
        if "z" not in parent:
            break
        path, cursor, amount = [], "z", F(100)
        while cursor != "a":
            u, index = parent[cursor]
            amount = min(amount, graph[u][index][2])
            path.append(cursor)
            cursor = u
        path.append("a")
        cursor = "z"
        while cursor != "a":
            u, index = parent[cursor]
            edge = graph[u][index]
            edge[2] -= amount
            graph[cursor][edge[1]][2] += amount
            cursor = u
        paths.append(" -> ".join(path[::-1]))
        value += amount
    all_sources = sorted(old | new)
    cuts = []
    for mask in range(1 << len(all_sources)):
        x = {s for i, s in enumerate(all_sources) if mask >> i & 1}
        y = set().union(*(rel[s] for s in x)) if x else set()
        direct = len(new-x)+sum(w for (s, t), w in current.items() if t in y and s not in x)
        direct += sum(1-sum(w for (s, v), w in current.items() if v == t) for t in y)
        simplified = len(new-x)+len(y)-len(old & x)
        require(direct == simplified, "residual cut identity")
        cuts.append((F(simplified), tuple(sorted(x)), tuple(sorted(y))))
    mincut = min(cuts)
    require(value == mincut[0] == (0 if blocked else 1), "residual max-flow/min-cut")
    updated = {}
    for key, ref in forward.items():
        updated[key] = current.get(key, 0)+used(ref)-(used(backward[key]) if key in backward else 0)
    require(all(w >= 0 for w in updated.values()), "restored nonnegativity")
    require(all(sum(w for (s, t), w in updated.items() if s == u) == 1 for u in old), "old unit rows")
    require(all(sum(w for (s, v), w in updated.items() if v == t) <= 1 for t in targets), "restored column capacity")
    if not blocked:
        require(sum(w for (s, t), w in updated.items() if s == "new_B") == 1, "new row")
        matching = {}
        def augment(s, visited):
            for t in sorted(rel[s]):
                if updated[s, t] > 0 and t not in visited:
                    visited.add(t)
                    if t not in matching or augment(matching[t], visited):
                        matching[t] = s
                        return True
            return False
        require(all(augment(s, set()) for s in all_sources), "deterministic matching extraction")
        print("residual feasible flow=1 cut_min=1 matching="+repr(sorted(matching.items())))
        print("residual augmenting_path="+paths[0])
    else:
        print("residual restricted flow=0 cut_min=0 witness_sources=%s witness_targets=%s" % (mincut[1], mincut[2]))


def carrier():
    e, v = 432, 432
    s_vertices, hubs = set(range(e, e+5)), {1, 2}
    def adjacent(x, y):
        if x == y:
            return False
        if x in s_vertices and y in s_vertices:
            return True
        if (x in s_vertices) != (y in s_vertices):
            return (y if x in s_vertices else x) % 3 == 0
        delta = (x-y) % e
        return x % 2 != y % 2 or delta in {2, 4, e-2, e-4} or x in hubs or y in hubs
    q0 = (v,)+tuple(range(3, e))+(0,)
    pairs0 = ((1, 2), (433, 434), (435, 436))
    all_outputs = all_s_outputs(q0, adjacent, (), pairs0)
    counts = Counter(tuple(sorted(len(c) for c in t[1])) for t in all_outputs)
    srow = sum(F(1, denominator(*(len(c) for c in t[1]))) for t in all_outputs)
    s_lower = F(2*(e-8), 7*e-29)+F(2*(e-10), 11*e-72)
    s_upper = F(2*(e-2), 7*e-29)+F(2*(e-2), 11*e-72)
    require(set(counts) == {(3, e-5), (5, e-7)} and s_lower <= srow <= s_upper, "anchor S bounds")
    r_d = sum(not adjacent(x, y) for pair in pairs0 for x in pair for y in q0)
    a_d, a_v = F(e, 2*(e-1)), F(7*e-4, 6*(e-1))
    k_d = max(F(0), 3-F(r_d, e-1))/a_d
    r_v = sum(not adjacent(x, y) for x in (1, 2) for y in q0)
    k_v = max(F(0), 1-F(r_v, e-1))/a_v
    u_d = sum(not adjacent(x, y) for x, y in combinations([x for p in pairs0 for x in p], 2))
    p_lower = max(0, 24-4*u_d)
    p_count = len(p_outputs(q0, adjacent, (), pairs0))
    c_count = sum(adjacent(c[(j-1) % 4], c[(j+1) % 4]) for c in [(433, 434, 435, 436)] for j in range(4))
    eta_d, eta_v = srow+F(p_count, 7*e-1), srow+F(c_count, 7*e-1)
    gamma_d, gamma_v = k_d+srow+F(p_lower, 7*e-1), k_v+srow+F(c_count, 7*e-1)
    require(r_d == 8*e//3-6 and r_v == 2 and u_d == 8 and p_lower == 0, "original qualification inputs")
    require(k_d == F(2, 3)+F(6, e) and k_v == F(6*(e-3), 7*e-4), "original K")
    require(p_count == 8 and c_count == 4 and gamma_d > 1 and gamma_v > 1, "Gamma qualification")
    require(0 < eta_v < eta_d < F(2, 3), "actual eta")
    d_i = len(i_outputs(q0, adjacent, (), pairs0))
    v_i = len(i_outputs(q0, adjacent, ((433, 434, 435, 436),), ((1, 2),)))
    require(F(d_i, 2*e) == 2-F(2, e), "D actual I")
    require(F(v_i, 1)/(4*(e-1)*a_v) == k_v, "V actual I")
    print("carrier e=432 anchor_S_counts=%s S=%s" % (sorted(counts.items()), srow))
    print("carrier original_qualification r_D=%d r_V=%d u_D=%d K_D=%s K_V=%s Gamma_D=%s Gamma_V=%s" % (r_d, r_v, u_d, k_d, k_v, gamma_d, gamma_v))
    print("carrier actual_eta_D=%s actual_eta_V=%s I_counts_D=%d I_counts_V=%d P_old_count=8 C_count=4" % (eta_d, eta_v, d_i, v_i))
    # Four source configurations on this one carrier, with both hub statuses,
    # both directions, and both preserved even skeleton types.
    for removed_i, direction, kind in ((0, 1, "V"), (0, -1, "D"), (210, 1, "D"), (210, -1, "V")):
        label = lambda q: (removed_i+q) % e
        q = (v,)+tuple(label(j) for j in range(3, e))+(label(0),)
        if direction == -1:
            q = (v,)+q[:0:-1]
        evens = ((433, 434, 435, 436),) if kind == "V" else ()
        pairs = ((label(1), label(2)),) + (() if kind == "V" else ((433, 434), (435, 436)))
        require(source_legal(source(q, evens, pairs), adjacent, set(range(e+5))), "carrier source")
        observed = []
        for a in (3, 5):
            outputs, accepted = set(), 0
            for side, roots in (("after", range(4, e-a-1)), ("before", range(a+4, e-1))):
                for natural_root in roots:
                    root = label(natural_root)
                    if root in hubs:
                        continue
                    cut = a if ((side == "after") == (direction == 1)) else e-2-a
                    t = split(q, root, cut, adjacent, evens, pairs)
                    require(t is not None, "selected S edge absent")
                    short = next(c for c in t[1] if len(c) == a)
                    segment = range(natural_root+1, natural_root+a+1) if side == "after" else range(natural_root-a, natural_root)
                    require(set(short) == {label(j) for j in segment}, "short support or direction construction")
                    accepted += 1
                    outputs.add(t)
            require(len(outputs) == accepted >= 2*(e-a-7), "selected output lower bound or duplicates")
            observed.append((a, len(outputs)))
            root = label(6)
            cut = a if direction == 1 else e-2-a
            t = split(q, root, cut, adjacent, evens, pairs)
            scp, data, upper = inverse_slots(t, adjacent)
            actual = sum(scp)
            u = 3*e+54 if a == 3 else 5*e+77
            require(actual <= upper <= u < denominator(a, e-2-a), "carrier inverse amplification bound")
            print("carrier_inverse i=%d direction=%+d skeleton=%s a=%d S_C_P=%s dA_dB_cA_cB=%s joint_bound=%d U=%d Dstar=%d" % (removed_i, direction, kind, a, scp, data, upper, u, denominator(a, e-2-a)))
        print("carrier_selected i=%d direction=%+d skeleton=%s counts=%s" % (removed_i, direction, kind, observed))


def equal_triangle_targets():
    t = target(0, ((1, 2, 3), (4, 5, 6)), (), ((7, 8),))
    for label, neighbors, expected in (("complete", set(range(1, 9)), (18, 6, 6)),
                                       ("restricted_root", {1, 2, 4, 5}, (8, 2, 4))):
        def adjacent(x, y):
            return x != y and (x != 0 and y != 0 or (y if x == 0 else x) in neighbors)
        counts, data, upper = inverse_slots(t, adjacent)
        require(counts == expected, "equal-triangle identities")
        print("equal_triangles %s S_C_P=%s dA_dB_cA_cB=%s joint=%d Dstar=30" % (label, counts, data, upper))


def eta_zero():
    length, q = 7, tuple(range(7))
    pairs = ((7, 8), (9, 10), (11, 12))
    def adjacent(x, y):
        if x == y:
            return False
        if x < length and y < length:
            return (x-y) % length in {1, length-1}
        if x >= length and y >= length:
            return tuple(sorted((x, y))) in pairs
        return {x, y} != {0, 7}
    zero_s_outputs = all_s_outputs(q, adjacent, (), pairs)
    require(not zero_s_outputs, "eta-zero S nonempty")
    require(not p_outputs(q, adjacent, (), pairs), "eta-zero P nonempty")
    r = sum(not adjacent(x, y) for pair in pairs for x in pair for y in q)
    k = (3-F(r, length))/F(length+1, 2*length)
    require(r == 1 and k == F(6*length-2, length+1) > 1, "eta-zero original qualification")
    even = tuple(range(1, 7))+(7, 8)
    require(cycle_legal(even, adjacent), "eta-zero actual I output")
    require(cycle_legal((0, 9, 10), adjacent), "eta-zero actual B source")
    old_target = target(0, (), (even,), ((9, 10), (11, 12)))
    require(old_target in i_outputs(q, adjacent, (), pairs), "eta-zero old I adjacency")
    require(source_legal(source((0, 9, 10), (even,), ((11, 12),)), adjacent, set(range(13))), "eta-zero B coverage")
    g_cross = [(x, y) for x in q for y in range(7, 13) if not adjacent(x, y)]
    require(g_cross == [(0, 7)], "eta-zero complement bridge")
    print("eta_zero L=7 e=8 original_r=1 original_K=%s S=0 C=0 P_old=0 actual_old_I_and_B_D_share_target=True G_cross_edges=%s" % (k, g_cross))
    d = 0
    threshold = d*d//2+d
    old_vacuous_gate = len(zero_s_outputs) >= threshold
    repaired_gate = d >= 1 and len(zero_s_outputs) >= threshold
    require(old_vacuous_gate and not repaired_gate, "d=0 counterexample exclusion")
    require(1*1//2+1 == 1 and len(zero_s_outputs) < 1, "positive threshold excludes zero outputs")
    print("P1_d0_control threshold_at_0=0 empty_S_count=0 old_numeric_gate=True repaired_positive_d_gate=False threshold_at_1=1")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True, type=Path)
    parser.add_argument("--technical", required=True, type=Path)
    parser.add_argument("--repository-root", required=True, type=Path)
    args = parser.parse_args()
    root = args.repository_root.resolve()
    subprocess.run(["git", "merge-base", "--is-ancestor", BASELINE, "HEAD"], cwd=root, check=True)
    print("scope=targeted diagnostics only; no old tests, no Lean/CI, no graph-order enumeration")
    print("baseline_ancestor="+BASELINE)
    for name, path, expected in (("draft", args.draft, DRAFT_SHA), ("technical", args.technical, TECHNICAL_SHA)):
        actual = digest(path)
        require(actual == expected, name+" hash mismatch")
        print(name+"_sha256="+actual)
    section = args.draft.read_text(encoding="utf-8").split("### 4.3 ", 1)[1].split("## 5.", 1)[0]
    require("设 d 为整数且 d≥1。" in section and "对同一个整数 d≥1" in section,
            "repaired degree-domain condition absent")
    for path, expected in sorted(DEPENDENCIES.items()):
        actual = digest(root/path)
        require(actual == expected, "dependency hash mismatch: "+path)
        print("dependency_sha256="+actual+"  "+path)
    algebra()
    residual(False)
    residual(True)
    equal_triangle_targets()
    local_k5()
    carrier()
    eta_zero()
    print("completed=all stated targeted assertions held")
    print("not_machine_verified=all-e structural proof; all qualified O sources; full current table; full Hall; Narayanan inequality")


if __name__ == "__main__":
    main()

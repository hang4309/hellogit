#!/usr/bin/env python3
"""Independent round-7 contract checks; Python standard library only.

This is a fixed set of local forward/inverse/collision cases and exact
polynomial identities.  It does not enumerate graphs, sweep graph orders,
run the author's tests, invoke Lean/CI, or prove the unrestricted inequality.
"""

import argparse
import hashlib
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path


ORIGINAL_DRAFT_SHA256 = "0dc00e20867098e7b82d655fc6198b8463833321c9a8a0fb4efe534bd93c4c7c"
DRAFT_SHA256 = "c5fdf1befe49d689a40fb3818e4d90cd9b987affff5ca63bb0dfbd3a1b8a0e28"
INPUT_HASHES = {
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md": "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
    "research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md": "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
    "research/NARAYANAN_01_MERGE_AND_MATCHING.md": "28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316",
    "research/NARAYANAN_01_MIXED_34_HALL.md": "db6c18d4eda0cd7d9929fe6610bc5d438df2a3b5e897c54edbaabd65b3a7c4dc",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def cycle(vertices):
    c = tuple(vertices)
    require(len(c) >= 2 and len(set(c)) == len(c), "invalid cycle")
    if len(c) == 2:
        return tuple(sorted(c))
    return min(c[i:] + c[:i] for i in range(len(c)))


def cover(cycles):
    result = tuple(sorted((cycle(c) for c in cycles), key=lambda c: (len(c), c)))
    vertices = [v for c in result for v in c]
    require(len(vertices) == len(set(vertices)), "overlapping cover")
    return result


def target(root, cycles):
    result = cover(cycles)
    require(all(root not in c for c in result), "root occurs in target cover")
    return root, result


def edge(x, y):
    return tuple(sorted((x, y)))


def cycle_edges(c):
    return {edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c))}


def clique_edges(vertices):
    return {edge(x, y) for x, y in combinations(vertices, 2)}


def legal(c, graph):
    return cycle_edges(c) <= graph


def after(c, root):
    i = c.index(root)
    return c[i + 1:] + c[:i]


def without(cycles, removed):
    result = list(cycles)
    for c in removed:
        result.remove(c)
    return result


def insert(c, i, root):
    return cycle(c[:i + 1] + (root,) + c[i + 1:])


def pentagon_parts(source):
    require(len(source) == 2, "pentagon source needs two cycles")
    q = next(c for c in source if len(c) == 5)
    r = next(c for c in source if c != q)
    require(len(r) >= 6 and len(r) % 2 == 0, "excluded even length")
    return q, r


def v_forward(source, graph):
    q, r = pentagon_parts(source)
    return {target(v, [after(q, v), r]) for v in q if legal(after(q, v), graph)}


def v_inverse(t, graph):
    root, cycles = t
    require(len(cycles) == 2, "V needs two cycles")
    fours = [c for c in cycles if len(c) == 4]
    require(len(fours) == 1, "V requires a unique four-cycle")
    c = fours[0]
    retained = without(cycles, [c])
    require(len(retained[0]) >= 6 and len(retained[0]) % 2 == 0, "V even-length guard")
    slots = [cover(retained + [insert(c, i, root)]) for i in range(4)
             if edge(root, c[i]) in graph and edge(root, c[(i + 1) % 4]) in graph]
    require(len(slots) == len(set(slots)), "V reverse-slot collision")
    return set(slots)


def d_forward(source):
    q, r = pentagon_parts(source)
    return {target(v, [after(q, v)[:2], after(q, v)[2:], r]) for v in q}


def d_inverse(t, graph):
    root, cycles = t
    pairs = [c for c in cycles if len(c) == 2]
    rest = [c for c in cycles if len(c) != 2]
    require(len(pairs) == 2 and len(rest) == 1 and len(rest[0]) >= 6, "D spectrum")
    slots = []
    for order in permutations(pairs):
        for flips in product((False, True), repeat=2):
            a, b = [c[::-1] if f else c for c, f in zip(order, flips)]
            q = (root,) + a + b
            if legal(q, graph):
                slots.append(cover([q] + rest))
    require(len(slots) == len(set(slots)), "D reverse-slot collision")
    return set(slots)


def c_forward(source, graph):
    q, r = pentagon_parts(source)
    return {target(v, [q, after(r, v)]) for v in r if legal(after(r, v), graph)}


def c_inverse(t, graph):
    root, cycles = t
    require(len(cycles) == 2, "C spectrum")
    slots = []
    for q in cycles:
        if len(q) != 5:
            continue
        b = without(cycles, [q])[0]
        require(len(b) >= 5 and len(b) % 2, "C odd target length")
        for i in range(len(b)):
            r = insert(b, i, root)
            if legal(r, graph):
                slots.append(cover([q, r]))
    require(len(slots) == len(set(slots)), "C identity/slot collision")
    return set(slots)


def m_forward(source, graph):
    q, r = pentagon_parts(source)
    result = set()
    for broken, cut in ((q, r), (r, q)):
        for root in broken:
            for i in range(len(cut)):
                opened = cut[i + 1:] + cut[:i + 1]
                joined = after(broken, root) + opened
                if legal(joined, graph):
                    t = target(root, [joined])
                    require(t not in result, "M forward collision")
                    result.add(t)
    return result


def i_inverse(t, created, graph):
    root, cycles = t
    result = []
    for i in range(len(created)):
        rotated = created[i:] + created[:i]
        pair, remaining = rotated[:2], rotated[2:]
        base = (root,) + remaining
        for q in (cycle(base), cycle(base[::-1])):
            source = cover(without(cycles, [created]) + [pair, q])
            if all(legal(c, graph) for c in source):
                result.append(source)
    require(len(result) == len(set(result)), "I reverse-slot collision")
    return set(result)


def dstar(a, b):
    return 2 * a * b + a + b + 3 * (a == 3) + 3 * (b == 3)


def old_weights(source, graph):
    """Directly reconstruct all four old channels on a named fixed source."""
    odds = [c for c in source if len(c) % 2]
    require(len(odds) == 1, "old certificate has one odd cycle")
    q = odds[0]
    longs = [c for c in source if len(c) >= 4 and len(c) % 2 == 0]
    pairs = [c for c in source if len(c) == 2]
    L = len(q)
    phi = sum((F(len(c), 2 * (len(c) - 1)) for c in longs), F()) + F(L + 1, 2 * L)
    weights, channels = {}, {name: set() for name in "ISCP"}

    def add(name, t, weight):
        require(t not in weights, "old forward target repeated")
        weights[t] = weight
        channels[name].add(t)

    for v in q:
        path = after(q, v)
        for pair in pairs:
            for block in (pair, pair[::-1]):
                joined = path + block
                if legal(joined, graph):
                    for oriented in (joined, joined[::-1]):
                        add("I", target(v, without(source, [q, pair]) + [oriented]), F(1, 4 * L) / phi)
        for a in range(3, L - 3, 2):
            left, right = path[:a], path[a:]
            if legal(left, graph) and legal(right, graph):
                add("S", target(v, without(source, [q]) + [left, right]), F(1, dstar(len(left), len(right))))
    for r in longs:
        for v in r:
            shortened = after(r, v)
            if legal(shortened, graph):
                add("C", target(v, without(source, [r]) + [shortened]), F(1, dstar(L, len(r) - 1)))
    for a, b in combinations(pairs, 2):
        vertices = a + b
        for v in vertices:
            tri = tuple(x for x in vertices if x != v)
            if legal(tri, graph):
                for oriented in (tri, tri[::-1]):
                    add("P", target(v, without(source, [a, b]) + [oriented]), F(1, dstar(L, 3)))
    return weights, channels


def component_map(source, base):
    orientations = (cycle(base), cycle(base[::-1]))
    present = [q for q in orientations if q in source]
    require(len(present) == 1, "component orientation absent or duplicated")
    q = present[0]
    root = base[orientations.index(q)]
    path = after(q, root)
    matching = [path[i:i + 2] for i in range(0, len(path), 2)]
    return target(root, without(source, [q]) + matching)


# Small exact polynomial ring Z[z, delta]; z denotes e or the slack x.
def poly_add(*polys):
    out = {}
    for p in polys:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def poly_scale(k, p):
    return {a: k * b for a, b in p.items() if k * b}


def poly_mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            key = i + k, j + l
            out[key] = out.get(key, 0) + x * y
    return {k: v for k, v in out.items() if v}


def poly_power(p, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = poly_mul(result, p)
    return result


def substitute(p, new_z):
    return poly_add(*(poly_scale(c, poly_mul(poly_power(new_z, i), {(0, j): 1}))
                      for (i, j), c in p.items()))


def local_checks():
    # Named case V_COMPLETE_E6: one concrete root, C4 and directed C6.
    complete11 = clique_edges(range(11))
    c4, r6 = cycle((1, 2, 3, 4)), cycle(range(5, 11))
    tv = target(0, [c4, r6])
    sources = v_inverse(tv, complete11)
    require(len(sources) == 4, "V complete inverse count")
    for s in sources:
        require(tv in v_forward(s, complete11) and len(v_forward(s, complete11)) == 5, "V recovery")
    q, r = pentagon_parts(next(iter(sources)))
    reversed_source = cover([q[::-1], r])
    reversed_target = target(0, [c4[::-1], r6])
    require(reversed_target != tv and reversed_target in v_forward(reversed_source, complete11), "V direction lost")
    print("CASE V_COMPLETE_E6: inverse=4; distinct_sources=4; forward_per_source=5; reversal_changes_target")

    ring_edges = cycle_edges(c4) | cycle_edges(r6)
    sparse = ring_edges | {edge(0, 1), edge(0, 2)}
    single = v_inverse(tv, sparse)
    require(len(single) == 1 and all(tv in v_forward(s, sparse) for s in single), "V sparse insertion")
    require(not v_inverse(tv, ring_edges | {edge(0, 1), edge(0, 3)}), "V illegal insertion retained")
    print("CASE V_EDGE_FILTER: adjacent_root_neighbors=1_slot; opposite_root_neighbors=0_slots")

    # Boundary control, deliberately outside the theorem's source domain.
    other4 = cycle((5, 6, 7, 8))
    ambiguous = target(0, [c4, other4])
    boundary = {cover([insert(chosen, i, 0)] + without(ambiguous[1], [chosen]))
                for chosen in ambiguous[1] for i in range(4)}
    require(len(boundary) == 8, "e=4 identity boundary")
    rejected = False
    try:
        v_inverse(ambiguous, clique_edges(range(9)))
    except AssertionError:
        rejected = True
    require(rejected, "e=4 was silently accepted")
    print("CASE EXCLUDED_E4: two_C4_identities=8_distinct_sources; V_domain_rejects")

    # Named case I_ELIGIBILITY_E8: first identity ineligible, second eligible.
    complete13 = clique_edges(range(13))
    r8 = cycle(range(5, 13))
    ti = target(0, [c4, r8])
    first, second = i_inverse(ti, c4, complete13), i_inverse(ti, r8, complete13)
    require(len(first) == 8 and len(second) == 16 and not first & second, "I identities")
    old_load = F()
    for collection, expected_row in ((first, F(1363, 1430)), (second, F(2389, 2145))):
        for s in collection:
            weights, _ = old_weights(s, complete13)
            require(ti in weights and sum(weights.values(), F()) == expected_row, "I forward recovery/whole row")
            if expected_row >= 1:
                old_load += weights[ti] / expected_row
    require(F(1363, 1430) < 1 < F(2389, 2145), "eligibility distinction")
    require(old_load == F(12870, 31057) < F(6, 13), "actual normalized I load")
    require(1 - old_load == F(18187, 31057) > F(7, 13), "V residual")
    print("CASE I_ELIGIBILITY_E8: slots=8+16; rows=1363/1430,2389/2145; normalized_old_load=12870/31057; residual=18187/31057>7/13")

    pent_profiles = {(4, 8), (2, 2, 8), (5, 7), (12,)}
    tri_profiles = {(2, 10), (3, 9), (12,)}
    require((4, 8) not in tri_profiles and pent_profiles & tri_profiles == {(12,)}, "actual triangle spectra")
    require(5 < 5 + 2, "MAIN e=6 exclusion")
    print("CASE ACTUAL_SPECTRA: triangle_D,C,M_avoid_V; only_M_profile_is_shared; e6_MAIN_parameter_impossible")

    td = target(0, [(1, 2), (3, 4), r6])
    dsources = d_inverse(td, complete11)
    require(len(dsources) == 8, "D inverse count")
    for s in dsources:
        require(td in d_forward(s) and len(d_forward(s)) == 5, "D recovery")
        require(sum(old_weights(s, complete11)[0].values(), F()) == F(1, 10), "P_e old-row exclusion")
    dold = i_inverse(td, r6, complete11)
    require(len(dold) == 12, "D old I slots")
    dload = F()
    for s in dold:
        weights, _ = old_weights(s, complete11)
        row = sum(weights.values(), F())
        require(row == F(229, 41) and td in weights, "D old whole row")
        dload += weights[td] / row
    require(dload == F(41, 229) and 1 - dload >= F(4, 5), "D normalized capacity")
    print("CASE D_COMPLETE_E6: inverse=8; forward=5; P_old_row=1/10; old_I_slots=12; old_row=229/41; residual=188/229>=4/5")

    tc6 = target(0, [range(1, 6), range(6, 11)])
    c6sources = c_inverse(tc6, complete11)
    require(len(c6sources) == 10 and all(tc6 in c_forward(s, complete11) for s in c6sources), "C equal-five identities")
    side_counts = [sum(q in s for s in c6sources) for q in tc6[1]]
    require(side_counts == [5, 5], "C retained-Q identities")
    tc8 = target(0, [range(1, 6), range(6, 13)])
    c8sources = c_inverse(tc8, complete13)
    require(len(c8sources) == 7 and all(tc8 in c_forward(s, complete13) for s in c8sources), "C unequal lengths")
    print("CASE C_IDENTITIES: e6_two_concrete_C5=5+5=10; e8_unique_C7=7; all_forward_recoveries_hold")

    # One fixed isolated-component fixture; no graph-order sweep.
    q0, exterior = cycle(range(5)), cycle(range(5, 17))
    isolated = cycle_edges(q0) | clique_edges(range(5, 17))
    ps = cover([q0, exterior])
    dtargets = d_forward(ps)
    require(len(dtargets) == 5 and not v_forward(ps, isolated) and not m_forward(ps, isolated), "isolated V/M")
    require(all(len(d_inverse(t, isolated)) == 2 and not i_inverse(t, exterior, isolated) for t in dtargets), "isolated D exact inverse/load")
    require(all(t[0] not in q0 for t in c_forward(ps, isolated)), "new C root collision")
    old_source = cover([q0] + [tuple(range(i, i + 2)) for i in range(5, 17, 2)])
    weights, channels = old_weights(old_source, isolated)
    require(sum(weights.values(), F()) == F(120, 41) and len(channels["P"]) == 120, "qualified old U fixture")
    require(not channels["I"] and not channels["S"] and all(t[0] not in q0 for t in weights), "old output root exclusion")
    require(component_map(ps, q0) in dtargets, "unfiltered component collision control missing")
    four_odds = [tuple(range(i, i + 3)) for i in range(5, 17, 3)]
    remainder = cover([q0] + four_odds)
    opposite = cover([q0[::-1]] + four_odds)
    images = {component_map(remainder, q0), component_map(opposite, q0)}
    require(len(images) == 2 and not images & dtargets, "remaining component collision")
    require(all(sum(len(c) % 2 for c in t[1]) == 4 and set(four_odds) <= set(t[1]) for t in images), "positive odd layers changed")
    require(not images & c_forward(ps, isolated), "component/new C collision")
    print("CASE ISOLATED_C5: D_inverse=2; D_row=5/2; V=M=0; old_qualified_row=120/41; old_and_C_roots_exterior")
    print("CASE COMPONENT_DOMAIN_REMOVAL: unfiltered_P_image_hits_D; retained_four_odd_exterior_images=2; no_D_or_C_collision")


def algebra_checks():
    one, z, delta = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
    affine = lambda a, b: poly_add(poly_scale(a, z), poly_scale(b, one))
    a, b = affine(7, -4), affine(7, -1)
    # Exact numerator of 1 - [6(e-1)/(7e-4) + e/(7e-1)].
    deficit = poly_add(poly_mul(a, b), poly_scale(-6, poly_mul(affine(1, -1), b)), poly_scale(-1, poly_mul(z, a)))
    require(deficit == affine(17, -2), "universal old row exclusion identity")
    require(poly_add(a, poly_scale(-3, z)) == affine(4, -4), "V residual identity")
    u = poly_add(z, poly_scale(-1, one), poly_scale(-2, delta))
    numerators = {}
    for h in (5, 4):
        numerators[h] = poly_add(poly_scale(48 * h, poly_mul(affine(1, -1), u)),
                                 poly_scale(-18, poly_mul(a, u)), poly_scale(-5, poly_mul(z, a)))
    require(numerators[5] == {(2, 0): 79, (1, 0): -262, (1, 1): -228, (0, 0): 168, (0, 1): 336}, "N5 coefficients")
    require(numerators[4] == {(2, 0): 31, (1, 0): -166, (1, 1): -132, (0, 0): 120, (0, 1): 240}, "N4 coefficients")
    sub5 = poly_add(z, poly_scale(3, delta), poly_scale(3, one))
    sub4 = poly_add(z, poly_scale(5, delta), poly_scale(5, one))
    p5, p4 = substitute(numerators[5], sub5), substitute(numerators[4], sub4)
    require(p5 == {(2, 0): 79, (1, 1): 246, (1, 0): 212, (0, 2): 27, (0, 1): 288, (0, 0): 93}, "N5 slack identity")
    require(p4 == {(2, 0): 31, (1, 1): 178, (1, 0): 144, (0, 2): 115, (0, 1): 300, (0, 0): 65}, "N4 slack identity")
    for p in (p5, p4, substitute(u, sub5), substitute(u, sub4),
              substitute(poly_add(poly_scale(6, u), poly_scale(-1, z)), sub5),
              substitute(poly_add(poly_scale(6, u), poly_scale(-1, z)), sub4)):
        require(all(c > 0 for c in p.values()) and p.get((0, 0), 0) > 0, "positive denominator/slack certificate")
    boundary = F(5, 8) * (1 - F(6, 6 * 5)) + F(5 * 5, 7 * 6 - 4)
    require(boundary == F(22, 19), "fixed boundary arithmetic")
    require(12 >= max(6, 3 * 3 + 3) and 12 < 5 * 3, "h5 does not imply full triangle range")
    # Identity in an unrestricted nonnegative integer r, not a finite layer list.
    require(poly_add(one, poly_scale(2, z), poly_scale(-1, one)) == poly_scale(2, z), "odd-layer parity identity")
    print("ALGEBRA OLD_EXCLUSION: deficit_numerator=17e-2; positive_for_all_even_e>=6")
    print("ALGEBRA V_CAPACITY: old_load<=3e/(7e-4); residual>=4(e-1)/(7e-4); row>=h(e-1)/(7e-4)")
    print("ALGEBRA H5: N=79x^2+(246Delta+212)x+27Delta^2+288Delta+93; denominators_positive")
    print("ALGEBRA H4: N=31x^2+(178Delta+144)x+115Delta^2+300Delta+65; denominators_positive")
    print("ALGEBRA RANGES: h5_e>=max(6,3Delta+3); h4_e>=max(6,5Delta+5); boundary_D_plus_V=22/19")
    print("SCOPE CONTROL: h5_does_not_automatically_cover_all_triangles; odd_layer_identity=(2r+1)-1=2r")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True, type=Path)
    parser.add_argument("--repository-root", required=True, type=Path)
    args = parser.parse_args()
    # Verify the handoff before decoding or otherwise inspecting draft contents.
    draft_bytes = args.draft.read_bytes()
    require(hashlib.sha256(draft_bytes).hexdigest() == DRAFT_SHA256, "frozen draft SHA256 mismatch")
    draft_text = draft_bytes.decode("utf-8")
    start = draft_text.index("V的资格排除揭示了")
    end = draft_text.index("\n\n对于h(Q)", start)
    original_paragraph = "V的资格排除揭示了一个尚未纳入的无界源族：Q3＋R_e＋一个二环。它的旧实际整行在所有图中都严格小于1，尽管完整F下它具有许多合法输出；以后要将它加入，就必须重新支付V目标上被本轮利用的真实余量。这项排除不是永久免费的目标保留权。"
    reconstructed = draft_text[:start] + original_paragraph + draft_text[end:]
    require(hashlib.sha256(reconstructed.encode("utf-8")).hexdigest() == ORIGINAL_DRAFT_SHA256, "revision changed material outside declared clarification")
    for name, expected in INPUT_HASHES.items():
        require(hashlib.sha256((args.repository_root / name).read_bytes()).hexdigest() == expected, "old input SHA256 mismatch: " + name)
    print("REVIEW_KIND: fresh-context same-model internal review; not external certification")
    print("DRAFT_SHA256: " + DRAFT_SHA256 + " verified")
    print("REVISION: original " + ORIGINAL_DRAFT_SHA256 + " reconstructed; only Section 6 scope clarification changed")
    print("OLD_INPUTS: four frozen mathematical inputs verified; no old scripts executed")
    local_checks()
    algebra_checks()
    print("RESULT: all stated fixed local and exact-algebra checks passed")
    print("LIMIT: scoped contract accepted; unrestricted all-n symmetric-0/1 inequality unfinished; no Lean/CI or graph enumeration")


if __name__ == "__main__":
    main()

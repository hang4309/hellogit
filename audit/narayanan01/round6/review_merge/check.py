#!/usr/bin/env python3
"""Independent named local checks for the frozen round-6 merge note.

Python standard library only. This does not enumerate graphs, graph orders,
all cycle covers, or all signed configurations. The loops inspect the local
slots of a few explicitly named sources/targets. General proofs are in
review.md. Optional input directories permit the handoff hashes to be checked.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path


FROZEN = {
    "merge/NARAYANAN_01_MERGE_AND_MATCHING.md":
        "28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316",
    "nonuniform/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md":
        "7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b",
}
OLD = {
    "research/NARAYANAN_01_COMPLEMENT_CANCELLATION.md":
        "53a47da75d1e5ae57964682542df0e5c8c9d6d72e1ad00a4a95c52adca5790e7",
    "research/NARAYANAN_01_BLOCK_RECOVERY.md":
        "0807694c79c71ffac0ab21ea8eb7234b42fe07c1d8db8366b57c4773d7c17e08",
    "research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md":
        "c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2",
}


def verify_files(root, expected):
    for rel, want in expected.items():
        got = sha256((root / rel).read_bytes()).hexdigest()
        assert got == want, (rel, got, want)
        print(f"SHA256 {rel} = {got}")


def edge(x, y):
    assert x != y
    return tuple(sorted((x, y)))


def canon(seq):
    seq = tuple(seq)
    assert len(seq) >= 2 and len(set(seq)) == len(seq)
    i = seq.index(min(seq))
    return seq[i:] + seq[:i]


def rot(seq, i):
    return tuple(seq[i:]) + tuple(seq[:i])


def cycle_edges(seq):
    return {edge(seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))}


def complete(vertices):
    return {edge(x, y) for x, y in combinations(vertices, 2)}


def valid_cycle(seq, graph):
    return cycle_edges(seq) <= graph


@dataclass(frozen=True)
class Source:
    q: tuple
    evens: tuple
    pairs: tuple = ()


def source(q, evens=(), pairs=()):
    return Source(canon(q), tuple(sorted(canon(x) for x in evens)),
                  tuple(sorted(canon(x) for x in pairs)))


def target(root, cycles):
    return root, tuple(sorted(canon(c) for c in cycles))


def merge_forward(s, graph, only=None):
    """Return candidate records without deduplication, so collisions are visible."""
    out = []
    q = s.q
    indices = range(len(s.evens)) if only is None else (only,)
    for ri in indices:
        r = s.evens[ri]
        rest = s.evens[:ri] + s.evens[ri + 1:] + s.pairs
        for vi, v in enumerate(q):
            qp = rot(q, vi)[1:]
            for cut in range(len(r)):
                rp = rot(r, cut)
                required = {edge(qp[-1], rp[0]), edge(rp[-1], qp[0])}
                if required <= graph:
                    out.append((target(v, rest + (qp + rp,)), "J_Q", required))
        for vi, v in enumerate(r):
            rp = rot(r, vi)[1:]
            for cut in range(len(q)):
                qp = rot(q, cut)
                required = {edge(qp[-1], rp[0]), edge(rp[-1], qp[0])}
                if required <= graph:
                    out.append((target(v, rest + (qp + rp,)), "J_R", required))
    return out


def merge_inverse(t, chosen_cycle, a, graph):
    v, cycles = t
    c = cycles[chosen_cycle]
    b = len(c) + 1 - a
    assert a >= 3 and a % 2 and b >= 4 and not b % 2
    rest = cycles[:chosen_cycle] + cycles[chosen_cycle + 1:]
    evens = tuple(x for x in rest if len(x) >= 4)
    pairs = tuple(x for x in rest if len(x) == 2)
    recovered = []
    for start in range(len(c)):
        p = rot(c, start)
        q, r = (v,) + p[:a - 1], p[a - 1:]
        if valid_cycle(q, graph) and valid_cycle(r, graph):
            recovered.append((source(q, evens + (r,), pairs), "J_Q"))
        q, r = p[:a], (v,) + p[a:]
        if valid_cycle(q, graph) and valid_cycle(r, graph):
            recovered.append((source(q, evens + (r,), pairs), "J_R"))
    return recovered


def check_merges():
    graph = complete(range(9))
    q, r = (0, 1, 2), (3, 4, 5, 6, 7, 8)
    for reverse_q, reverse_r in product((False, True), repeat=2):
        s = source(q[::-1] if reverse_q else q,
                   (r[::-1] if reverse_r else r,))
        records = merge_forward(s, graph)
        assert len(records) == len({z[0] for z in records}) == 36
        for t, _, _ in records:
            inv = merge_inverse(t, 0, 3, graph)
            assert len(inv) == len({x[0] for x in inv}) == 16
            assert s in {x[0] for x in inv}
    print("K9, named Q3 + R6: four specified input orientation pairs; "
          "36 distinct outputs each; every output recovers the exact input direction; "
          "16 distinct fixed-length inverse slots.")

    s = source((0, 1, 2), ((3, 4, 5, 6), (7, 8, 9, 10)))
    records = merge_forward(s, complete(range(11)))
    assert len(records) == len({x[0] for x in records}) == 48
    for t, _, _ in records:
        ci = next(i for i, c in enumerate(t[1]) if len(c) == 6)
        assert s in {x[0] for x in merge_inverse(t, ci, 3, complete(range(11)))}
    print("K11, named Q3 + R4 + R4: 48 distinct outputs; repeated even lengths "
          "do not confuse the retained and modified supports.")

    graph = complete(range(11))
    t = target(0, (tuple(range(1, 11)),))
    by_length = {}
    for a in (3, 5, 7):
        inv = merge_inverse(t, 0, a, graph)
        assert len(inv) == len({x[0] for x in inv}) == 20
        for s, _ in inv:
            assert t in {z[0] for z in merge_forward(s, graph)}
        by_length[a] = {x[0] for x in inv}
    all_sources = set().union(*by_length.values())
    assert len(all_sources) == 60 == 10 * (10 - 4)
    print("Fixed K11 target [0] + directed C10: a=3,5,7 give 20 distinct "
          "sources each; union = 60 = c(c-4), with every inverse slot forwarding back.")

    s = source(q, (r,))
    graph = complete(range(9))
    base = merge_forward(s, graph)
    one = {edge(2, 3)}
    surviving = merge_forward(s, graph - one)
    lost = [x for x in base if x[0] not in {y[0] for y in surviving}]
    assert len(surviving) == 32 and len(lost) == 4
    assert [sum(z[1] == tag for z in lost) for tag in ("J_Q", "J_R")] == [2, 2]
    two = {edge(2, 3), edge(1, 8)}
    surviving2 = merge_forward(s, graph - two)
    assert len(surviving2) == 29 >= 36 - 4 * len(two)
    print("Named missing cross edges in Q3 + R6: one edge removes 4 outputs "
          "(2 J_Q, 2 J_R); two edges sharing a candidate leave 29 >= 28, "
          "so overlapping failures are not subtracted as distinct outputs.")


def matching_forward(s, root):
    p = rot(s.q, s.q.index(root))[1:]
    pairs = tuple(p[i:i + 2] for i in range(0, len(p), 2))
    return target(root, s.evens + s.pairs + pairs)


def matching_inverse(root, pairs, j):
    out = []
    for chosen in combinations(range(len(pairs)), j):
        rest = tuple(pairs[i] for i in range(len(pairs)) if i not in chosen)
        for order in permutations(chosen):
            for flips in product((0, 1), repeat=j):
                path = ()
                for idx, flip in zip(order, flips):
                    path += pairs[idx][::-1] if flip else pairs[idx]
                out.append(source((root,) + path, (), rest))
    return out


def check_matching():
    pairs = ((1, 2), (3, 4), (5, 6), (7, 8))
    inv = matching_inverse(0, pairs, 2)
    expected = 2**2 * factorial(4) // factorial(2)
    assert len(inv) == len(set(inv)) == expected == 48
    t = target(0, pairs)
    assert all(matching_forward(s, 0) == t for s in inv)
    assert any(source(s.q[::-1], (), s.pairs) in set(inv) for s in inv)
    n, j, count_pairs = 9, 2, 4
    source_count = F(factorial(n), (2*j + 1) * 2**(count_pairs-j) * factorial(count_pairs-j))
    target_count = F(factorial(n), 2**count_pairs * factorial(count_pairs))
    assert source_count / target_count == F(expected, 2*j + 1) == F(48, 5)
    minimum = F(2**2 * factorial(2), 5)
    next_ratio = F(2**3 * factorial(3), 7)
    assert minimum == F(8, 5) and next_ratio / minimum == F(30, 7)
    print("Fixed matching target with t=4,j=2: 48 distinct inverse sources; "
          "all return to the same target; complete-support source/target ratio = 48/5.")
    print("Pure matching bottleneck: j=t=2 has exact ratio 8/5; "
          "j=t=3 divided by j=t=2 is 30/7, agreeing with the general growth formula.")


# Small exact polynomial arithmetic in (d,x), without a symbolic dependency.
def padd(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def pscale(p, k):
    return {a: v*k for a, v in p.items() if v*k}


def pmul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = (ka[0] + kb[0], ka[1] + kb[1])
            out[k] = out.get(k, F(0)) + va*vb
    return {k: v for k, v in out.items() if v}


def check_exact_algebra():
    c = 10
    direct = c * sum((F(1, a*(c+1-a)) for a in (3, 5, 7)), F(0))
    harmonic = F(c, c+1) * sum((F(1, j) for j in range(3, c-1)), F(0))
    assert direct == harmonic == F(31, 28)
    assert {3, 5, 7} | {c+1-a for a in (3, 5, 7)} == set(range(3, c-1))
    print("Harmonic identity at the named threshold c=10: direct = harmonic = 31/28.")

    # Equation (10) is at least 1 if e = 12d+8+x, d,x >= 0:
    # its positive-denominator numerator is x^2+(10d+10)x+16d+12.
    one, d, x = {(0, 0): F(1)}, {(1, 0): F(1)}, {(0, 1): F(1)}
    e = padd(pscale(d, 12), pscale(one, 8), x)
    left = padd(pscale(pmul(padd(e, pscale(d, -2)), padd(e, pscale(d, -4))), 3),
                pscale(pmul(padd(e, pscale(one, 2)), padd(e, one, pscale(d, -2))), -2))
    want = {(0, 2): F(1), (1, 1): F(10), (0, 1): F(10),
            (1, 0): F(16), (0, 0): F(12)}
    assert left == want
    print("Exact polynomial identity for the single-merge sufficient threshold: "
          "3(e-2d)(e-4d)-2(e+2)(e+1-2d) "
          "= x^2+(10d+10)x+16d+12 at e=12d+8+x.")

    c, delta = 8, 0
    q_lower = F(2*(c-1-2*delta), c)
    rho_lower = 1 - 1/q_lower
    assert q_lower == F(7, 4) and rho_lower == F(3, 7)
    e = c-2
    merge_row = F(6*(e-2*delta), 2*(e+2)) * rho_lower
    formula = F(3*(e-2*delta)*(e-4*delta), 2*(e+2)*(e+1-2*delta))
    assert merge_row == formula == F(27, 28)
    print("Normalization check c=8,d=0: q >= 7/4, residual >= 3/7, "
          "merge row >= 27/28. Entire old rows, not just an I-row lower bound, "
          "are the normalization denominators.")


def isolated_map(cycles, known_q, roots=(0, 1)):
    support = set(known_q)
    q = next(c for c in cycles if set(c) == support)
    q = canon(q)
    epsilon = int(q[1] > q[-1])
    v = roots[epsilon]
    p = rot(q, q.index(v))[1:]
    pairs = tuple(p[i:i+2] for i in range(0, len(p), 2))
    outside = tuple(c for c in cycles if set(c) != support)
    return target(v, outside + pairs)


def isolated_inverse(t, known_q, roots=(0, 1)):
    v, cycles = t
    epsilon = roots.index(v)
    q0 = canon(known_q)
    if q0[1] > q0[-1]:
        q0 = canon(q0[::-1])
    q = canon(q0[::-1]) if epsilon else q0
    outside = tuple(c for c in cycles if not set(c) <= set(known_q))
    return tuple(sorted(outside + (q,)))


def direct_triangle(s):
    return {target(v, s.evens + (tuple(x for x in s.q if x != v),)) for v in s.q}


def contractions(s, graph):
    out = set()
    for ri, r in enumerate(s.evens):
        for vi, v in enumerate(r):
            p = rot(r, vi)[1:]
            if valid_cycle(p, graph):
                out.add(target(v, (s.q,) + s.evens[:ri] + s.evens[ri+1:] + s.pairs + (p,)))
    return out


def pair_to_triangle(s, graph):
    out = []
    for i, j in combinations(range(len(s.pairs)), 2):
        vertices = s.pairs[i] + s.pairs[j]
        rest = tuple(p for k, p in enumerate(s.pairs) if k not in (i, j))
        for v in vertices:
            tri = tuple(x for x in vertices if x != v)
            if valid_cycle(tri, graph):
                for direction in (tri, tri[::-1]):
                    out.append(target(v, (s.q,) + s.evens + rest + (direction,)))
    assert len(out) == len(set(out))
    return set(out)


def validate_singleton_output(t, all_vertices, graph):
    v, cycles = t
    flat = [x for c in cycles for x in c]
    assert len(flat) == len(set(flat)) == len(all_vertices)-1
    assert set(flat) | {v} == set(all_vertices) and v not in flat
    assert len(flat) > 0 and not len(flat) % 2
    assert all(valid_cycle(c, graph) for c in cycles)


def check_compatibility():
    q = (0, 1, 2)
    graph = cycle_edges(q) | complete(range(3, 11))  # C3 disjoint union K8
    old = source(q, (), ((3,4), (5,6), (7,8), (9,10)))
    old_p = pair_to_triangle(old, graph)
    assert len(old_p) == 48 and all(t[0] not in q for t in old_p)
    old_q = F(len(old_p), 30)
    assert old_q == F(8, 5) >= 1
    print("C3 disjoint union K8, specified old U5 source Q3 + four pairs: "
          "48 P outputs, q=8/5, every output root outside Q0; I has no cross-component edges.")

    r = tuple(range(3, 11))
    new0, new1 = source(q, (r,)), source(q[::-1], (r,))
    direct = direct_triangle(new0)
    assert direct == direct_triangle(new1) and len(direct) == 3
    assert not merge_forward(new0, graph)
    new_c = contractions(new0, graph)
    assert len(new_c) == 8 and all(t[0] not in q for t in new_c)
    assert direct.isdisjoint(old_p)
    assert isolated_map((new0.q,) + new0.evens, q) in direct
    assert isolated_map((new1.q,) + new1.evens, q) in direct
    print("Same graph, specified A8 pair of opposite triangle directions: "
          "the same 3 D targets, 2 inverse directions per target, D row=3/2; "
          "M=0 and 8 C outputs have outside roots. The A8 sources must be "
          "removed before adjoining the isolated-component injection.")

    outside_cases = (
        ((3,4,5,6), (7,8,9,10)),  # two evens, not the one-even A8 spectrum
        ((3,4,5), (6,7,8,9,10)),  # two odd cycles outside Q0
    )
    injected = set()
    odd_counts = set()
    for outside in outside_cases:
        for oriented_q in (q, q[::-1]):
            cycles = tuple(sorted(canon(c) for c in (oriented_q,) + outside))
            t = isolated_map(cycles, q)
            validate_singleton_output(t, range(11), graph)
            assert isolated_inverse(t, q) == cycles
            assert t not in injected
            injected.add(t)
            odd_counts.add(sum(len(c) % 2 for c in t[1]))
    assert len(injected) == 4 and odd_counts == {0, 2}
    assert injected.isdisjoint(direct | new_c | old_p)
    print("Same graph, four specified residual sources (outside R4+R4 or Q3+Q5): "
          "exact direction recovery, 4 distinct positive images, "
          "0 collisions with the tested old/new outputs; positive odd-cycle counts 0 and 2.")

    q5 = tuple(range(5))
    outside = ((5,6,7), (8,9,10), (11,12,13), (14,15,16))
    graph5 = cycle_edges(q5) | set().union(*(cycle_edges(c) for c in outside))
    images = set()
    for oriented_q in (q5, q5[::-1]):
        cycles = tuple(sorted(canon(c) for c in (oriented_q,) + outside))
        t = isolated_map(cycles, q5)
        validate_singleton_output(t, range(17), graph5)
        assert isolated_inverse(t, q5) == cycles
        assert sum(len(c) % 2 for c in t[1]) == 4
        images.add(t)
    assert len(images) == 2
    print("C5 disjoint union four triangles: two specified Q0 directions recover "
          "exactly; both positive images retain 4 odd cycles. The proof permits "
          "any even number of outside odd cycles; this named example is not that proof.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--input-root", type=Path)
    parser.add_argument("--repository-root", type=Path)
    parser.add_argument("--draft", type=Path, help="Explicit frozen merge-note path")
    parser.add_argument("--main", type=Path, help="Explicit frozen main-certificate path")
    args = parser.parse_args()
    print("Fresh-context, same-model internal review checks; not external certification.")
    print("Only named local slots, explicit configurations, exact fractions and "
          "one polynomial identity; no graph-order enumeration, Lean or CI.")
    if args.input_root:
        verify_files(args.input_root, FROZEN)
    for path, key in ((args.draft, "merge/NARAYANAN_01_MERGE_AND_MATCHING.md"),
                      (args.main, "nonuniform/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md")):
        if path is not None:
            got = sha256(path.read_bytes()).hexdigest()
            assert got == FROZEN[key], (str(path), got, FROZEN[key])
            print(f"SHA256 {path.name} = {got}")
    if args.repository_root:
        verify_files(args.repository_root, OLD)
    check_merges()
    check_matching()
    check_exact_algebra()
    check_compatibility()
    print("ALL NAMED CHECKS COMPLETED: assertions above held; "
          "the general mathematical judgment and scope are recorded in review.md.")


if __name__ == "__main__":
    main()

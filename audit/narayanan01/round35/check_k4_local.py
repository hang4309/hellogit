"""Independent local-identity check, not graph-order enumeration.

Analytic symmetry covers arbitrary B and all spectator orientations. This
checks B=4, all roots, all borrowed K4 pairs, both triangle directions,
every actual emitted C4 tour, and every inverse slot of every touched
mixed column. No external packages or repository imports.
"""
from itertools import combinations, permutations
from fractions import Fraction
import json


def cycle(xs):
    xs = tuple(xs)
    return min(xs[j:] + xs[:j] for j in range(len(xs)))


def edge(a, b):
    return tuple(sorted((a, b)))


def construct(B):
    M = 2 * B - 5
    U = tuple(range(2 * M + 1))
    start = len(U)
    blocks = [tuple(range(start + 4*i, start + 4*i + 4)) for i in range(B)]
    start += 4 * B
    satellites = [tuple(range(start + 5*i, start + 5*i + 5)) for i in range(4)]
    F = set()
    for c in [U] + satellites:
        F.update(edge(c[j], c[(j + 1) % len(c)]) for j in range(len(c)))
    for block in blocks:
        F.update(combinations(block, 2))
        F.update(edge(u, x) for u in U for x in block)
    F.update(edge(U[0], c[0]) for c in satellites)
    return M, U, blocks, satellites, F


def pairing(U, v):
    j = U.index(v)
    path = U[j+1:] + U[:j]
    return tuple(sorted(edge(path[k], path[k+1]) for k in range(0, len(path), 2)))


def forward(odd, even, matching, F):
    outputs = set()
    per_channel = []
    for i, Q in enumerate(odd):
        before = len(outputs)
        for z, v in enumerate(Q):
            path = Q[z+1:] + Q[:z]
            x, y = path[0], path[-1]
            for p in matching:
                a, b = p
                for first, last in [(a, b), (b, a)]:
                    if edge(x, first) in F and edge(y, last) in F:
                        R = path + (last, first)
                        for C in [cycle(R), cycle(tuple(reversed(R)))]:
                            target = (v, tuple(sorted(odd[:i] + odd[i+1:])),
                                      tuple(sorted(even + (C,))),
                                      tuple(q for q in matching if q != p))
                            assert target not in outputs, ("duplicate fixed-row output", target)
                            outputs.add(target)
        per_channel.append(len(outputs) - before)
    return outputs, per_channel


def qualification(odd, even, matching, F):
    phi = sum((Fraction(len(C), 2*(len(C)-1)) for C in even), Fraction(0))
    points = [u for p in matching for u in p]
    K = Fraction(0)
    rs = []
    for Q in odd:
        r = sum(edge(x, y) not in F for x in Q for y in points)
        rs.append(r)
        A = phi + Fraction(len(Q)+1, 2*len(Q))
        K += max(Fraction(0), len(matching)-Fraction(r, len(Q))) / A
    return K, rs


def inverses(target, F):
    v, odds, evens, matching = target
    out = []
    for i, C in enumerate(evens):
        for j in range(len(C)):
            p = edge(C[j], C[(j+1) % len(C)])
            rest = tuple(C[(j+2+k) % len(C)] for k in range(len(C)-2))
            if edge(v, rest[0]) not in F or edge(v, rest[-1]) not in F:
                continue
            T = (v,) + rest
            for Q in [cycle(T), cycle(tuple(reversed(T)))]:
                oldodd = tuple(sorted(odds + (Q,)))
                oldeven = evens[:i] + evens[i+1:]
                oldmatching = tuple(sorted(matching + (p,)))
                K, rs = qualification(oldodd, oldeven, oldmatching, F)
                out.append((i, p, Q, K, rs))
    return out


def run(B=4):
    M, U, blocks, satellites, F = construct(B)
    S = tuple(cycle(c) for c in satellites)
    E = tuple(cycle(c) for c in blocks)
    w = Fraction(1, 8*B)
    row_count = 0
    touched_mixed = set()
    pool_tours = {i: set() for i in range(B)}
    mixed_formal = set()
    mixed_baseline = set()
    mixed_retained_K = set()
    mixed_extra_K = set()
    for v in U:
        Dv = pairing(U, v)
        for i, block in enumerate(blocks):
            for p in combinations(block, 2):
                a, b = (x for x in block if x not in p)
                for T in [cycle((v, a, b)), cycle((v, b, a))]:
                    row_count += 1
                    odd = (T,) + S
                    even = E[:i] + E[i+1:]
                    matching = tuple(sorted(Dv + (p,)))
                    K, rs = qualification(odd, even, matching, F)
                    assert K == 1 and rs[0] == 2*M-2, (K, rs)
                    outputs, counts = forward(odd, even, matching, F)
                    assert counts == [8*B, 0, 0, 0, 0], counts
                    pool = []
                    mixed = []
                    for t in outputs:
                        root, _, evens, pairs = t
                        if root == v and pairs == Dv:
                            pool.append(t)
                            created = [C for C in evens if set(C) == set(block)]
                            assert len(created) == 1
                            pool_tours[i].add(created[0])
                        elif root == v:
                            mixed.append(t)
                            touched_mixed.add(t)
                    assert len(pool) == 4 and len(mixed) == 4*M
                    assert len(outputs)*w - 4*w + len(mixed)*w/M == 1
    assert all(len(tours) == 6 for tours in pool_tours.values())
    # All actual tours at every pool column, not only the emitted reference tour.
    pool_inverse_checks = 0
    for v in U:
        for i, block in enumerate(blocks):
            tours = sorted({cycle(p) for p in permutations(block)})
            assert len(tours) == 6
            for C in tours:
                evens = tuple(sorted(E[:i] + (C,) + E[i+1:]))
                t = (v, tuple(sorted(S)), evens, pairing(U, v))
                inv = inverses(t, F)
                assert len(inv) == 8*B and all(x[3] == 1 for x in inv)
                pool_inverse_checks += 1
    for t in touched_mixed:
        v, _, evens, pairs = t
        mixed_idx = next(i for i, C in enumerate(evens) if any(u in U for u in C))
        inv = inverses(t, F)
        qual = [x for x in inv if x[3] >= 1]
        retained = [x for x in inv if x[0] != mixed_idx]
        mixed = [x for x in inv if x[0] == mixed_idx]
        assert len(qual) == 2 and all(x[0] == mixed_idx for x in qual)
        assert len(mixed) in (2, 4)
        mixed_formal.add(len(mixed))
        mixed_baseline.add(str(len(qual)*w))
        mixed_retained_K.update(str(x[3]) for x in retained)
        mixed_extra_K.update(str(x[3]) for x in mixed if x[3] < 1)
        # Exact zero-domino inverse fails via singleton degree >= 3.
        support = {v} | {x for p in pairs for x in p}
        deg = sum(edge(v, x) in F for x in support if x != v)
        assert deg >= 3
        assert 2*w*(1 + Fraction(1, M)) == Fraction(M+1, 4*B*M)
    return {"B": B, "M": M, "n": len(U)+4*B+20,
            "old_rows": row_count, "row_degree": 8*B, "row_K": "1", "row_W": "1",
            "pool_tours_per_K4": [len(x) for x in pool_tours.values()],
            "pool_columns_checked": pool_inverse_checks, "pool_inverse_count": 8*B,
            "distinct_mixed_columns_checked": len(touched_mixed),
            "mixed_cycle_formal_inverse_counts": sorted(mixed_formal),
            "mixed_qualified_inverse_count": 2,
            "mixed_baseline_load": sorted(mixed_baseline),
            "retained_K4_inverse_K": sorted(mixed_retained_K),
            "extra_mixed_inverse_K": sorted(mixed_extra_K),
            "mixed_final_load": str(Fraction(M+1, 4*B*M)),
            "note": "Local identities; spectator tours/directions are invariant by analytic proof."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

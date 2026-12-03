#!/usr/bin/env python3
"""One named ROUND37 C5 family diagnostic; exact fractions, not an infinite proof."""
from fractions import Fraction
from itertools import combinations
import argparse
import json


def canonical(c):
    c = tuple(c)
    return min(c[i:] + c[:i] for i in range(len(c)))


def source(odds, evens, matching):
    return (tuple(sorted(map(canonical, odds))), tuple(sorted(map(canonical, evens))),
            tuple(sorted(tuple(sorted(p)) for p in matching)))


def target(v, odds, evens, matching):
    s = source(odds, evens, matching)
    return (v,) + s


def run(e, dense=False):
    assert e >= (3 if dense else 2)
    m = 3 * e - (3 if dense else 1)
    edges = set()
    vertex_next = 0

    def new(length):
        nonlocal vertex_next
        out = tuple(range(vertex_next, vertex_next + length))
        vertex_next += length
        return out

    def add(a, b):
        assert a != b
        edges.add(tuple(sorted((a, b))))

    def has(a, b):
        return tuple(sorted((a, b))) in edges

    def cycle(c):
        for a, b in zip(c, c[1:] + c[:1]):
            add(a, b)

    C = new(5)
    v, c1, c2, c3, c4 = C
    p = new(2)
    D = new(2 * m - 2)
    E = [new(6) for _ in range(e)]
    S = [new(5) for _ in range(4)]
    cycle(C)
    add(*p)
    for a, b in zip(D, D[1:]):
        add(a, b)
    M = [p] + [D[i:i + 2] for i in range(0, len(D), 2)]
    add(v, D[0])
    add(v, D[-1])
    if dense:
        add(v, c2)
        add(v, c3)
        for a in p:
            add(v, a)
    for c in (c1, c2, c3):
        for a in p + D:
            add(c, a)
    for a in p:
        add(c4, a)
    for c in E + S:
        cycle(c)
        add(v, c[0])

    def phi(evens):
        return sum((Fraction(len(c), 2 * (len(c) - 1)) for c in evens), Fraction())

    def kval(row):
        odds, evens, matching = row
        endpoints = [a for p_ in matching for a in p_]
        ph = phi(evens)
        out = Fraction()
        for c in odds:
            L = len(c)
            r = sum(not has(a, b) for a in c for b in endpoints)
            out += max(Fraction(), len(matching) - Fraction(r, L)) / (ph + Fraction(L + 1, 2 * L))
        return out

    def operations(row):
        odds, evens, matching = row
        result = {}
        for c in odds:
            L = len(c)
            w = Fraction(1, 4 * L) / (phi(evens) + Fraction(L + 1, 2 * L))
            otherodds = list(odds)
            otherodds.remove(c)
            for j, root in enumerate(c):
                path = c[j + 1:] + c[:j]
                for p_ in matching:
                    newmatching = list(matching)
                    newmatching.remove(p_)
                    for a, b in (p_, p_[::-1]):
                        if not (has(path[-1], a) and has(b, path[0])):
                            continue
                        R = path + (a, b)
                        for actual in (R, R[::-1]):
                            t = target(root, otherodds, list(evens) + [actual], newmatching)
                            assert t not in result, 'duplicate actual edge generated'
                            result[t] = w
        return result

    def induced_cycle(vertices):
        vertices = set(vertices)
        if any(sum(has(a, b) for b in vertices if b != a) != 2 for a in vertices):
            return False
        reached = {next(iter(vertices))}
        stack = list(reached)
        while stack:
            a = stack.pop()
            for b in vertices - reached:
                if has(a, b):
                    reached.add(b)
                    stack.append(b)
        return reached == vertices

    def collision(t):
        root, odds, evens, matching = t
        if len(matching) < 2:
            return False
        U = (root,) + tuple(a for p_ in matching for a in p_)
        return (induced_cycle(U)
                and all(len(c) >= 5 and len(c) % 2 == 1 and induced_cycle(c) for c in odds)
                and tuple(sorted(U)) == min([tuple(sorted(U))] + [tuple(sorted(c)) for c in odds]))

    def inverses(t):
        root, odds, evens, matching = t
        out = {}
        for R in evens:
            q = len(R)
            retained = list(evens)
            retained.remove(R)
            w = Fraction(1, 4 * (q - 1)) / phi(evens)
            for j in range(q):
                p_ = (R[j], R[(j + 1) % q])
                path = tuple(R[(j + 2 + k) % q] for k in range(q - 2))
                if not (has(root, path[0]) and has(root, path[-1])):
                    continue
                c = (root,) + path
                for actual in (c, c[::-1]):
                    row = source(list(odds) + [actual], retained, list(matching) + [p_])
                    assert row not in out
                    out[row] = (kval(row), w)
        return out

    summaries = []
    for direction in (C, C[::-1]):
        row = source([direction] + S, E, M)
        ops = operations(row)
        collision_ops = {t: w for t, w in ops.items() if collision(t)}
        byroot = {str(a): sum(t[0] == a for t in ops) for a in C}
        assert kval(row) == 1
        assert sum(ops.values()) == 1
        assert len(ops) == 4 * m + (24 if dense else 16)
        assert [byroot[str(a)] for a in C] == [4, (8 if dense else 4), 4 * m, 4, (8 if dense else 4)]
        assert len(collision_ops) == 4
        assert {t[0] for t in collision_ops} == {v}
        assert all(collision(t) for t in ops if t[0] == v)
        details = []
        for t, w in sorted(collision_ops.items()):
            inv = inverses(t)
            qualified = {s: x for s, x in inv.items() if x[0] >= 1}
            assert len(inv) == (12 if dense else 4) and len(qualified) == 2
            expected_k = ([Fraction()] * 8 + [Fraction(m + 4, m + 6)] * 2 + [Fraction(1)] * 2) if dense else [0, 0, 1, 1]
            assert sorted(k for k, w_ in inv.values()) == expected_k
            assert sum(w_ for k, w_ in qualified.values()) == 2 * w
            details.append({'formal_inverse_rows': len(inv), 'qualified_inverse_rows': len(qualified),
                            'qualified_load': str(sum(w_ for k, w_ in qualified.values()))})
        summaries.append({'K': str(kval(row)), 'W': str(sum(ops.values())), 'degree': len(ops),
                          'by_root': byroot, 'collision_edges': len(collision_ops),
                          'collision_mass': str(sum(collision_ops.values())),
                          'same_root_outside_edges': sum(t[0] == v and not collision(t) for t in ops),
                          'pool_inverse_checks': details})
    return {'purpose': 'named exact boundary C5 diagnostic; not an infinite proof',
            'variant': 'dense_noninduced' if dense else 'induced',
            'e': e, 'm': m, 'n': vertex_next, 'F_edges': len(edges),
            'spectator_orientation_factor_not_enumerated': 2 ** (e + 4),
            'orientation_reason': 'changing retained directions only changes actual labels; analytic proof handles all',
            'old_C_directions_checked': summaries,
            'Lean_Lake_CI_run': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--e', type=int, default=2)
    parser.add_argument('--dense', action='store_true')
    args = parser.parse_args()
    print(json.dumps(run(args.e, args.dense), indent=2, sort_keys=True))

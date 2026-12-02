#!/usr/bin/env python3
"""Independent, graph-specific round-7 diagnostics; Python standard library only.

Run from any working directory:
  python3 check.py --draft /path/to/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md

No project modules, old checks, network, Lean, Lake, or CI are invoked.
The selected cases are convention and map diagnostics, not an all-graph search.
"""

from __future__ import annotations

import argparse
import hashlib
from dataclasses import dataclass
from functools import cache
from itertools import combinations, permutations
from pathlib import Path


EXPECTED_DRAFT = "4be9d91adae05c6fa57e00c381ba23fff11f6f146ccf85ba2866b9690ba24012"


@dataclass(frozen=True)
class Graph:
    vertices: tuple[str, ...]
    edges: frozenset[frozenset[str]]

    def adjacent(self, u: str, v: str) -> bool:
        return frozenset((u, v)) in self.edges

    def induced(self, keep) -> Graph:
        keep = frozenset(keep)
        return Graph(tuple(v for v in self.vertices if v in keep),
                     frozenset(e for e in self.edges if e <= keep))

    def neighbors(self, v: str) -> frozenset[str]:
        return frozenset(u for u in self.vertices if self.adjacent(u, v))


def graph(vertices, edges) -> Graph:
    vertices = tuple(vertices)
    assert len(set(vertices)) == len(vertices)
    edges = frozenset(frozenset(e) for e in edges)
    assert all(len(e) == 2 and e <= set(vertices) for e in edges)
    return Graph(vertices, edges)


def complement(g: Graph) -> Graph:
    return graph(g.vertices, (e for e in combinations(g.vertices, 2)
                              if not g.adjacent(*e)))


def subsets(vertices):
    vertices = tuple(vertices)
    for size in range(len(vertices) + 1):
        yield from combinations(vertices, size)


@cache
def permanent(g: Graph) -> int:
    """Row-by-row exact permanent of I + Adj(g), independently of paths."""
    n = len(g.vertices)
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(1 << n):
        row = mask.bit_count()
        if row == n:
            continue
        u = g.vertices[row]
        for j, v in enumerate(g.vertices):
            if not (mask >> j) & 1 and (u == v or g.adjacent(u, v)):
                dp[mask | (1 << j)] += dp[mask]
    return dp[-1]


@cache
def hamilton_count(g: Graph) -> int:
    """Subset/end-vertex DP for directed Hamilton lists, with H(empty)=1."""
    n = len(g.vertices)
    if not n:
        return 1
    dp = [[0] * n for _ in range(1 << n)]
    for j in range(n):
        dp[1 << j][j] = 1
    for mask in range(1 << n):
        for j, u in enumerate(g.vertices):
            if not dp[mask][j]:
                continue
            for k, v in enumerate(g.vertices):
                if not (mask >> k) & 1 and g.adjacent(u, v):
                    dp[mask | (1 << k)][k] += dp[mask][j]
    return sum(dp[-1])


def deficit(g: Graph) -> int:
    return permanent(g) - hamilton_count(g)


@cache
def paths(g: Graph) -> tuple[tuple[str, ...], ...]:
    """Literal vertex lists, including one empty list; no reversal quotient."""
    return tuple(p for p in permutations(g.vertices)
                 if all(g.adjacent(u, v) for u, v in zip(p, p[1:])))


def near_graph(ordinary, nx, ny, ordinary_edges=(), xy=False):
    ordinary = tuple(ordinary)
    edges = list(ordinary_edges)
    edges += [("v", w) for w in ordinary]
    edges += [("x", w) for w in nx]
    edges += [("y", w) for w in ny]
    if xy:
        edges.append(("x", "y"))
    return graph(("v", "x", "y") + ordinary, edges)


def forward(pair, small, large, nsmall):
    p, q = pair
    ordinary_p, ordinary_q = p[1:], q[:-1]
    assert ordinary_p and ordinary_q
    if p[0] == small:
        center, root, branch = large, small, 1
    elif ordinary_p[0] in nsmall:
        center, root, branch = small, large, 2
    else:
        center, root, branch = large, small, 3
    return (ordinary_q + (center,) + ordinary_p, (root,)), branch


def inverse(pair, small, large, nsmall):
    u, singleton = pair
    if singleton == (large,):
        cut = u.index(small)
        ordinary_q, ordinary_p = u[:cut], u[cut + 1:]
        assert ordinary_q and ordinary_p
        return ((large,) + ordinary_p, ordinary_q + (small,))
    assert singleton == (small,)
    cut = u.index(large)
    ordinary_q, ordinary_p = u[:cut], u[cut + 1:]
    assert ordinary_q and ordinary_p
    if ordinary_p[0] in nsmall:
        return ((small,) + ordinary_p, ordinary_q + (large,))
    if ordinary_q[-1] in nsmall:
        return ((large,) + ordinary_p, ordinary_q + (small,))
    return None


def examine(name: str, g: Graph):
    x, y, v = "x", "y", "v"
    ordinary = tuple(w for w in g.vertices if w not in (v, x, y))
    wset = frozenset(ordinary)
    special = frozenset((x, y))
    b = g.induced(set(g.vertices) - {v})
    assert g.neighbors(v) == wset
    nx, ny = g.neighbors(x) & wset, g.neighbors(y) & wset
    ordinary_subsets = [frozenset(t) for t in subsets(ordinary)]

    gz = {}
    for z in (x, y):
        for t in ordinary_subsets:
            gz[z, t] = 0 if not t else sum(
                p[-1] == z for p in paths(b.induced(t | {z})))
    hxy = {t: sum(p[0] == x and p[-1] == y
                  for p in paths(b.induced(t | special)))
           for t in ordinary_subsets}
    d = {t: gz[x, t] - gz[y, t] for t in ordinary_subsets}

    # Enumerate only the exceptional input/output sets, directly from their
    # endpoint definitions. Do not import or rerun the old keep/swap map.
    exceptional_a, exceptional_e = set(), set()
    leading = 0
    supports_with_special = supports_with_both = 0
    for s in subsets(b.vertices):
        sset = frozenset(s)
        rest = frozenset(b.vertices) - sset
        left_paths, right_paths = paths(b.induced(s)), paths(b.induced(rest))
        cx = sum(not p or (p[0] in wset and p[-1] in wset)
                 for p in left_paths)
        leading += cx * deficit(b.induced(rest))
        supports_with_special += bool(cx and sset & special)
        supports_with_both += bool(cx and special <= sset)
        for p in left_paths:
            for q in right_paths:
                if (p and q and p[-1] in wset and q[0] in wset
                        and p[0] in special and q[-1] in special):
                    exceptional_a.add((p, q))
                if ((not p or (p[0] in wset and p[-1] in wset))
                        and q and q[0] in special and q[-1] in special):
                    exceptional_e.add((p, q))

    ex = {pair for pair in exceptional_e if pair[1] == (x,)}
    ey = {pair for pair in exceptional_e if pair[1] == (y,)}
    exy = exceptional_e - ex - ey
    a_formula = sum(gz[x, t] * gz[y, wset - t]
                    + gz[y, t] * gz[x, wset - t] for t in ordinary_subsets)
    ex_formula = sum(gz[y, t] * gz[y, wset - t] for t in ordinary_subsets)
    ey_formula = sum(gz[x, t] * gz[x, wset - t] for t in ordinary_subsets)
    convolution = sum(d[t] * d[wset - t] for t in ordinary_subsets)
    exy_formula = 2 * sum(hxy[t] * hamilton_count(b.induced(wset - t))
                          for t in ordinary_subsets)
    assert len(exceptional_a) == a_formula
    assert len(ex) == ex_formula and len(ey) == ey_formula
    assert len(exy) == exy_formula
    assert len(ex) + len(ey) - len(exceptional_a) == convolution
    correction = len(exceptional_e) - len(exceptional_a)
    assert correction == convolution + exy_formula
    assert deficit(g) == leading + convolution + exy_formula
    assert gz[x, frozenset()] == gz[y, frozenset()] == 0
    assert hxy[frozenset()] == int(g.adjacent(x, y))

    if not ordinary:
        assert not exceptional_a and not ex and not ey
        assert correction == 2 * int(g.adjacent(x, y))
    if len(ordinary) == 1:
        w, = ordinary
        assert not exceptional_a and not ex and not ey
        assert correction == 2 * (int(g.adjacent(x, y))
                                  + int(g.adjacent(x, w) and g.adjacent(w, y)))

    comparable = nx <= ny or ny <= nx
    branch_counts = [0, 0, 0]
    long_segments = 0
    if comparable:
        small, large = (x, y) if nx <= ny else (y, x)
        nsmall = g.neighbors(small) & wset
        assert all(gz[small, t] <= gz[large, t] for t in ordinary_subsets)
        assert all(d[t] * d[wset - t] >= 0 for t in ordinary_subsets)
        singletons = ex | ey
        images = set()
        for inp in sorted(exceptional_a):
            out, branch = forward(inp, small, large, nsmall)
            assert out in singletons
            assert out not in images, (name, "collision", inp, out)
            assert inverse(out, small, large, nsmall) == inp
            # Literal equality tests preserve both ordinary segment directions.
            center = out[0][len(inp[1]) - 1]
            assert out[0] == inp[1][:-1] + (center,) + inp[0][1:]
            long_segments += len(inp[0]) >= 3 and len(inp[1]) >= 3
            branch_counts[branch - 1] += 1
            images.add(out)
        for out in sorted(singletons):
            recovered = inverse(out, small, large, nsmall)
            if recovered is None:
                assert out not in images
                assert out[1] == (small,)
                cut = out[0].index(large)
                assert out[0][cut - 1] not in nsmall
                assert out[0][cut + 1] not in nsmall
            else:
                assert recovered in exceptional_a
                assert forward(recovered, small, large, nsmall)[0] == out
                assert out in images
        assert len(singletons - images) == convolution
        assert {p for p in singletons if p[1] == (large,)} <= images
        assert correction >= 0

    signs = tuple(sum((value > 0) - (value < 0) == sign for value in d.values())
                  for sign in (-1, 0, 1))
    print(f"CASE {name} n={len(g.vertices)} C={permanent(g)} "
          f"H={hamilton_count(g)} D={deficit(g)} leading={leading} "
          f"A={len(exceptional_a)} Ex={len(ex)} Ey={len(ey)} Exy={len(exy)} "
          f"convolution={convolution} correction={correction} "
          f"d_signs(-,0,+)={signs[0]},{signs[1]},{signs[2]} "
          f"nested={str(comparable).lower()}")
    if exceptional_a and comparable:
        print(f"MAP {name} branches={','.join(map(str, branch_counts))} "
              f"images={len(images)} collisions=0 "
              f"left_inverse={len(exceptional_a)} right_inverse={len(images)} "
              f"unmatched_singletons={convolution} both_long_segments={long_segments}")
    return dict(g=g, ordinary=wset, A=len(exceptional_a), Ex=len(ex), Ey=len(ey),
                Exy=len(exy), convolution=convolution, correction=correction,
                hxy=hxy, gz=gz, d=d, comparable=comparable,
                branch_counts=branch_counts, long_segments=long_segments,
                supports_with_special=supports_with_special,
                supports_with_both=supports_with_both, leading=leading)


def hereditary_restriction(g: Graph):
    counts = [0, 0, 0]
    for rest in subsets(v for v in g.vertices if v != "v"):
        j = g.induced(("v",) + rest)
        nonneighbors = set(j.vertices) - {"v"} - set(j.neighbors("v"))
        counts[len(nonneighbors)] += 1
        if len(nonneighbors) == 2:
            ordinary = set(j.vertices) - {"v", "x", "y"}
            assert j.neighbors("x") & ordinary <= j.neighbors("y") & ordinary
    assert counts == [16, 32, 16]
    print("HEREDITY strict_nested retained_specials=0:16,1:32,2:16 "
          "all_two_special_restrictions_nested=true")


def leaf_cactus():
    f = graph(tuple("axvybcdei"),
              (("a", "x"), ("x", "v"), ("v", "y"), ("y", "a"),
               ("a", "b"), ("b", "c"), ("c", "d"), ("d", "e"), ("e", "b")))
    degrees = []
    original_g = complement(f)
    for vertex in ("i", "v", "x", "y", "a", "d", "c", "e", "b"):
        neighbors = f.neighbors(vertex)
        degree = len(neighbors)
        assert degree <= 2
        if degree == 2:
            x, y = sorted(neighbors)
            ordinary = set(f.vertices) - {vertex, x, y}
            assert f.neighbors(x) & ordinary == f.neighbors(y) & ordinary
            assert f.neighbors(x) & ordinary == {"a" if vertex == "v" else "b"}
        degrees.append(degree)
        assert deficit(complement(f)) >= 0
        f = f.induced(set(f.vertices) - {vertex})
    assert not f.vertices and deficit(complement(f)) == 0
    assert degrees == [0, 2, 1, 1, 1, 2, 1, 1, 0]
    print(f"CACTUS two_C4_bridge_plus_isolate n=9 C={permanent(original_g)} "
          f"H={hamilton_count(original_g)} D={deficit(original_g)} "
          "deletion=i,v,x,y,a,d,c,e,b degrees=0,2,1,1,1,2,1,1,0 "
          "leaf_C4_equal_neighborhoods=2 terminal_vertices=0")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True, type=Path)
    args = parser.parse_args()
    frozen_bytes = args.draft.read_bytes()
    digest = hashlib.sha256(frozen_bytes).hexdigest()
    if digest != EXPECTED_DRAFT:
        raise SystemExit(f"DRAFT_HASH_MISMATCH expected={EXPECTED_DRAFT} actual={digest}")
    # Hash comparison precedes decoding or semantic inspection of the draft.
    frozen_bytes.decode("utf-8")
    print(f"DRAFT sha256={digest} verified_before_decode=true")
    empty = graph((), ())
    singleton = graph(("z",), ())
    assert permanent(empty) == hamilton_count(empty) == 1
    assert deficit(empty) == 0 and hamilton_count(singleton) == 1
    print("CONVENTIONS C(empty)=1 H(empty)=1 D(empty)=0 H(singleton)=1 g(empty)=0")

    cases = [
        ("W_empty_no_xy", near_graph((), (), ())),
        ("W_empty_xy", near_graph((), (), (), xy=True)),
        ("W_single_one_spoke", near_graph(("w",), ("w",), ())),
        ("W_single_direct_xy", near_graph(("w",), (), (), xy=True)),
        ("W_single_both_spokes", near_graph(("w",), ("w",), ("w",))),
        ("W_single_both_and_xy", near_graph(("w",), ("w",), ("w",), xy=True)),
        ("equal_nonempty", near_graph(("a", "b"), ("a", "b"), ("a", "b"),
                                      (("a", "b"),))),
        ("strict_nested", near_graph(tuple("abcd"), tuple("ab"), tuple("abcd"),
                                     combinations("abcd", 2))),
        ("strict_nested_xy", near_graph(tuple("abcd"), tuple("ab"), tuple("abcd"),
                                        combinations("abcd", 2), xy=True)),
        ("strict_reverse", near_graph(tuple("abcd"), tuple("abcd"), tuple("ab"),
                                      combinations("abcd", 2))),
        ("P5_incomparable", near_graph(("a", "b"), ("a",), ("b",))),
    ]
    results = {name: examine(name, g) for name, g in cases}
    strict, toggle = results["strict_nested"], results["strict_nested_xy"]
    assert strict["branch_counts"] == [36, 12, 24]
    assert strict["long_segments"] > 0
    assert strict["supports_with_special"] > 0 and strict["supports_with_both"] > 0
    print(f"SUPPORTS strict_nested cX_nonzero_with_special={strict['supports_with_special']} "
          f"cX_nonzero_with_both={strict['supports_with_both']}")
    for key in ("A", "Ex", "Ey", "convolution"):
        assert strict[key] == toggle[key]
    assert all(strict["hxy"][t] == toggle["hxy"][t]
               for t in strict["hxy"] if t)
    xy_delta = toggle["Exy"] - strict["Exy"]
    assert xy_delta == 2 * hamilton_count(strict["g"].induced(strict["ordinary"])) == 48
    print("XY_TOGGLE strict_nested A_Ex_Ey_convolution_unchanged=true "
          "hxy_nonempty_unchanged=true delta_Exy=48 expected_2H_W=48")

    boundary = results["W_single_both_spokes"]
    w = boundary["ordinary"]
    wrong_g = {(z, t): (1 if not t else boundary["gz"][z, t])
               for z in ("x", "y") for t in (frozenset(), w)}
    wrong_a = sum(wrong_g["x", t] * wrong_g["y", w - t]
                  + wrong_g["y", t] * wrong_g["x", w - t]
                  for t in (frozenset(), w))
    assert wrong_a == 4 and boundary["A"] == 0
    print("EMPTY_G_GUARD W_single_both_spokes actual_A=0 "
          "incorrect_singleton_substitution_A=4")

    p5 = results["P5_incomparable"]
    assert not p5["comparable"] and p5["convolution"] == -2 and p5["Exy"] == 0
    assert (permanent(p5["g"]), hamilton_count(p5["g"]), deficit(p5["g"]),
            p5["leading"]) == (8, 2, 6, 8)
    hereditary_restriction(strict["g"])
    leaf_cactus()
    print("RESULT 11_named_formula_cases_passed residual_maps_mutually_inverse_on_image=true "
          "old_tests_run=0 all_graph_searches=0 external_certification=false")


if __name__ == "__main__":
    main()

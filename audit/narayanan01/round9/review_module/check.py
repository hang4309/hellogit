#!/usr/bin/env python3
"""Independent, finite diagnostics for the frozen round-nine module draft.

Public CLI after integration:
  python3 audit/narayanan01/round9/review_module/check.py \
    --draft research/NARAYANAN_01_MODULE_NONNEIGHBORS.md --repository-root .

Only the standard library is used. This is not a proof for unbounded graphs.
The fixed cases below are named structural examples, not a graph-order scan.
No permanent is evaluated on any compressed/auxiliary graph.
"""

import argparse
import hashlib
import json
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


BASELINE = "5bfe060ba72d72768568b8346b54cbfa8b2e35f0"
DRAFT_SHA256 = "f75a1a9259d8fda262a186fc96cebbb0de893bbcaa508739982474c86adeb3d9"
OLD_INPUTS = {
    "research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md":
        "16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5",
    "research/NARAYANAN_01_TWIN_NONNEIGHBORS.md":
        "8f3f21432eeab6ba5dfdce06c9bb28e66047992b5ea0ce23612188ea5a20deca",
    "research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md":
        "4be9d91adae05c6fa57e00c381ba23fff11f6f146ccf85ba2866b9690ba24012",
    "research/NARAYANAN_01_JOIN_CLOSURE.md":
        "b8cca445e4a4f7aeeb2a2853840a42a66b2f06ab44455ac5fa1ee0bce5afda24",
}


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def emit(kind, **data):
    print(json.dumps({"kind": kind, **data}, ensure_ascii=False, sort_keys=True))


@dataclass(frozen=True)
class Graph:
    vertices: tuple
    edges: frozenset

    def adjacent(self, a, b):
        return a != b and frozenset((a, b)) in self.edges


@dataclass(frozen=True)
class Case:
    name: str
    graph: Graph
    x: frozenset

    @property
    def w(self):
        return frozenset(self.graph.vertices) - self.x


def graph(vertices, edges):
    vertices = tuple(vertices)
    edge_set = frozenset(frozenset(e) for e in edges)
    need(len(vertices) == len(set(vertices)), "duplicate graph vertex")
    need(all(len(e) == 2 and e <= set(vertices) for e in edge_set), "bad graph edge")
    return Graph(vertices, edge_set)


def module_case(name, x, x_edges, w, w_edges, neighbors):
    x, w = tuple(x), tuple(w)
    edges = list(x_edges) + list(w_edges)
    edges.extend((a, b) for a in x for b in neighbors)
    return Case(name, graph(x + w, edges), frozenset(x))


def is_module(g, x, universe=None):
    universe = frozenset(g.vertices) if universe is None else frozenset(universe)
    x = frozenset(x)
    need(x <= universe, "module support outside universe")
    return all(len({g.adjacent(w, a) for a in x}) <= 1 for w in universe - x)


def all_paths(vertices, adjacent):
    """Enumerate all oriented simple paths on subsets of one fixed graph."""
    vertices = tuple(vertices)
    table = [[] for _ in range(1 << len(vertices))]
    table[0].append(())

    def visit(path, mask):
        table[mask].append(path)
        for i, a in enumerate(vertices):
            if not (mask >> i) & 1 and adjacent(path[-1], a):
                visit(path + (a,), mask | (1 << i))

    for i, a in enumerate(vertices):
        visit((a,), 1 << i)
    return table


def covering_pairs(table):
    full = len(table) - 1
    for mask, left_paths in enumerate(table):
        for left in left_paths:
            for right in table[full ^ mask]:
                yield left, right


def is_a(pair, x):
    p, q = pair
    return (not p or p[-1] not in x) and (not q or q[0] not in x)


def is_ax(pair, x):
    p, q = pair
    return is_a(pair, x) and bool(p and q) and p[0] in x and q[-1] in x


def is_t(pair, x):
    u, _ = pair
    return not u or (u[0] not in x and u[-1] not in x)


def is_e(pair, x):
    _, v = pair
    return is_t(pair, x) and bool(v) and v[0] in x and v[-1] in x


def is_r(pair, x):
    return is_e(pair, x) and not any(a in x for a in pair[0])


def compress_path(path, x):
    answer = []
    run = []
    for a in path:
        if a in x:
            run.append(a)
        else:
            if run:
                answer.append(tuple(run))
                run = []
            answer.append(a)
    if run:
        answer.append(tuple(run))
    return tuple(answer)


def compress(pair, x):
    return tuple(compress_path(path, x) for path in pair)


def expand(pair):
    return tuple(tuple(v for a in path for v in (a if isinstance(a, tuple) else (a,)))
                 for path in pair)


def layer(pair, x):
    return tuple(sorted(a for path in compress(pair, x) for a in path
                        if isinstance(a, tuple)))


def atom_adjacency(case):
    def adjacent(a, b):
        a_block, b_block = isinstance(a, tuple), isinstance(b, tuple)
        if a_block and b_block:
            return False
        if not a_block and not b_block:
            return case.graph.adjacent(a, b)
        w = b if a_block else a
        return bool(case.x) and all(case.graph.adjacent(w, v) for v in case.x)
    return adjacent


def legal_pair(pair, vertices, adjacent):
    flat = pair[0] + pair[1]
    return (len(flat) == len(vertices) and len(set(flat)) == len(flat)
            and set(flat) == set(vertices)
            and all(adjacent(a, b) for p in pair for a, b in zip(p, p[1:])))


def unmark(marked, z):
    u, x, y = marked
    first = next(i for i, a in enumerate(u) if a in z)
    cut = u.index(y)
    need(cut >= first, "marked twin precedes first twin")
    if cut == first:
        return (u, (x,)), "first"
    return (u[:first + 1] + u[cut + 1:], (x,) + u[first + 1:cut + 1]), "later"


def remark(pair, z, wrong_last_anchor=False):
    u, v = pair
    positions = [i for i, a in enumerate(u) if a in z]
    need(positions, "inverse has no anchor")
    anchor = positions[-1] if wrong_last_anchor else positions[0]
    x = v[0]
    if len(v) == 1:
        return u, x, u[anchor]
    j = v[1:]
    return u[:anchor + 1] + j + u[anchor + 1:], x, j[-1]


def exceptional_forward(pair, z):
    p, q = pair
    x, y = p[0], q[-1]
    marked = p[1:][::-1] + (y,) + q[:-1][::-1], x, y
    return unmark(marked, z)


def exceptional_inverse(pair, z):
    u, x, y = remark(pair, z)
    cut = u.index(y)
    return (x,) + u[:cut][::-1], u[cut + 1:][::-1] + (y,)


def forward(pair, case):
    if not is_ax(pair, case.x):
        p, q = pair
        return ((q, p) if p and p[0] in case.x else pair), "ordinary"
    atoms = compress(pair, case.x)
    z = frozenset(layer(pair, case.x))
    out, branch = exceptional_forward(atoms, z)
    return expand(out), branch


def inverse(pair, case):
    if not is_e(pair, case.x):
        u, v = pair
        return (v, u) if v and v[0] in case.x else pair
    atoms = compress(pair, case.x)
    z = frozenset(layer(pair, case.x))
    return expand(exceptional_inverse(atoms, z))


def permanent_original(g, vertices):
    """0/1 permanent of an ORIGINAL graph induced matrix, never an atom graph."""
    vertices = tuple(vertices)

    @lru_cache(None)
    def count(mask):
        row = mask.bit_count()
        if row == len(vertices):
            return 1
        a = vertices[row]
        return sum(count(mask | (1 << j)) for j, b in enumerate(vertices)
                   if not (mask >> j) & 1 and (a == b or g.adjacent(a, b)))

    return count(0)


def hamilton_original(g):
    vertices = g.vertices
    if not vertices:
        return 1

    @lru_cache(None)
    def count(mask, end):
        if mask == 1 << end:
            return 1
        smaller = mask ^ (1 << end)
        return sum(count(smaller, prev) for prev in range(len(vertices))
                   if (smaller >> prev) & 1 and g.adjacent(vertices[prev], vertices[end]))

    return sum(count((1 << len(vertices)) - 1, end) for end in range(len(vertices)))


def original_counts(case, table):
    b = case.graph
    n = len(b.vertices)
    full = (1 << n) - 1
    c = [sum(not p or (p[0] not in case.x and p[-1] not in case.x)
             for p in paths) for paths in table]
    h = [len(paths) for paths in table]
    cperm = [permanent_original(b, tuple(a for i, a in enumerate(b.vertices)
                                        if (mask >> i) & 1)) for mask in range(1 << n)]
    convolution = sum(c[mask] * (cperm[full ^ mask] - h[full ^ mask])
                      for mask in range(1 << n))
    t_count = sum(c[mask] * h[full ^ mask] for mask in range(1 << n))
    x_mask = sum(1 << i for i, a in enumerate(b.vertices) if a in case.x)
    w_mask = full ^ x_mask
    remainder = 0
    remainder_terms = []
    for tmask in range(1 << n):
        if tmask & ~w_mask:
            continue
        p_count = (sum(bool(p) and p[0] in case.x and p[-1] in case.x
                       for p in table[x_mask | tmask]) if case.x else 0)
        term = h[w_mask ^ tmask] * p_count
        remainder += term
        if term:
            remainder_terms.append({"T": [a for i, a in enumerate(b.vertices)
                                           if (tmask >> i) & 1],
                                    "H": h[w_mask ^ tmask], "p": p_count, "term": term})
    g = graph(b.vertices + ("v",), [tuple(e) for e in b.edges]
              + [("v", w) for w in sorted(case.w)])
    pg = permanent_original(g, g.vertices)
    hg = hamilton_original(g)
    need(pg == sum(c[mask] * cperm[full ^ mask] for mask in range(1 << n)),
         case.name + ": original cut-cycle identity mismatch")
    return {"C_G": pg, "H_G": hg, "D_G": pg - hg,
            "defect_convolution": convolution, "T0_convolution": t_count,
            "remainder_convolution": remainder, "remainder_terms": remainder_terms}


def verify_module_case(case):
    need(is_module(case.graph, case.x), case.name + ": fixture is not a module")
    table = all_paths(case.graph.vertices, case.graph.adjacent)
    counts = Counter()
    branches = Counter()
    by_layer = defaultdict(Counter)
    a_objects, targets, remainders = set(), set(), set()
    adjacency = atom_adjacency(case)
    boundary = Counter()
    for pair in covering_pairs(table):
        counts["all_pairs"] += 1
        lam = layer(pair, case.x)
        atoms = compress(pair, case.x)
        vertices = tuple(sorted(case.w)) + lam
        need(legal_pair(atoms, vertices, adjacency), case.name + ": compression illegal")
        need(expand(atoms) == pair, case.name + ": expansion did not recover vertices")
        by_layer[lam]["all_pairs"] += 1
        for name, predicate in (("A", is_a), ("AX", is_ax), ("T0", is_t),
                                ("E", is_e), ("R", is_r)):
            present = predicate(pair, case.x)
            need(present == predicate(atoms, frozenset(lam)),
                 case.name + ": endpoint family not preserved")
            if present:
                counts[name] += 1
                by_layer[lam][name] += 1
        if is_a(pair, case.x):
            a_objects.add(pair)
            if not pair[0] or not pair[1]:
                boundary["A_with_empty_segment"] += 1
        if is_t(pair, case.x):
            targets.add(pair)
        if is_r(pair, case.x):
            remainders.add(pair)
            if not pair[0]:
                boundary["R_with_empty_U"] += 1
        if pair[0] and pair[1] and pair[0][-1] in case.x and pair[1][0] in case.x:
            boundary["two_X_ends_across_segment_boundary"] += 1

    image = set()
    available_targets = targets - remainders
    for source in a_objects:
        output, branch = forward(source, case)
        branches[branch] += 1
        need(output in available_targets, case.name + ": image outside T0 minus R")
        need(layer(source, case.x) == layer(output, case.x), case.name + ": directed layer changed")
        need(inverse(output, case) == source, case.name + ": inverse failed on a source")
        need(output not in image, case.name + ": forward collision")
        image.add(output)
    need(image == available_targets, case.name + ": image is not exactly T0 minus R")
    for output in available_targets:
        source = inverse(output, case)
        need(source in a_objects, case.name + ": inverse outside A")
        need(forward(source, case)[0] == output, case.name + ": forward failed on a target")

    atom_pair_count = 0
    for lam, observed in by_layer.items():
        atom_table = all_paths(tuple(sorted(case.w)) + lam, adjacency)
        reconstructed = Counter()
        for atoms in covering_pairs(atom_table):
            expanded = expand(atoms)
            need(legal_pair(expanded, case.graph.vertices, case.graph.adjacent),
                 case.name + ": atom expansion illegal")
            need(layer(expanded, case.x) == lam, case.name + ": maximum blocks merged")
            need(compress(expanded, case.x) == atoms, case.name + ": atom order not recovered")
            reconstructed["all_pairs"] += 1
            for name, predicate in (("A", is_a), ("AX", is_ax), ("T0", is_t),
                                    ("E", is_e), ("R", is_r)):
                if predicate(atoms, frozenset(lam)):
                    reconstructed[name] += 1
        need(reconstructed == observed, case.name + ": compressed layer census mismatch")
        need(observed["E"] - observed["AX"] == observed["R"],
             case.name + ": correction differs from R in a fixed directed layer")
        atom_pair_count += reconstructed["all_pairs"]

    restriction_count = 0
    for mask in range(1 << len(case.graph.vertices)):
        retained = frozenset(a for i, a in enumerate(case.graph.vertices) if (mask >> i) & 1)
        need(is_module(case.graph, case.x & retained, retained),
             case.name + ": module condition not inherited")
        restriction_count += 1

    numbers = original_counts(case, table)
    need(numbers["H_G"] == counts["A"], case.name + ": direct Hamilton count differs from A")
    need(numbers["T0_convolution"] == counts["T0"], case.name + ": T0 convolution mismatch")
    need(numbers["remainder_convolution"] == counts["R"], case.name + ": R weight mismatch")
    need(counts["E"] - counts["AX"] == counts["R"], case.name + ": correction mismatch")
    need(numbers["D_G"] == numbers["defect_convolution"] + numbers["remainder_convolution"],
         case.name + ": proposed defect identity failed")
    emit("module_case", name=case.name, counts=dict(sorted(counts.items())),
         directed_layers=len(by_layer), block_counts=sorted({len(lam) for lam in by_layer}),
         atom_pairs=atom_pair_count, branches=dict(sorted(branches.items())),
         boundaries=dict(sorted(boundary.items())), inherited_restrictions=restriction_count,
         original_graph_arithmetic=numbers)
    return counts, branches, boundary, len(by_layer)


def direct_local_unmarking():
    z = frozenset("abcd")
    vertices = tuple("abcd") + ("r", "s")
    edges = [(a, b) for i, a in enumerate(vertices) for b in vertices[i + 1:]
             if frozenset((a, b)) != frozenset(("r", "s"))]
    g = graph(vertices, edges)
    table = all_paths(g.vertices, g.adjacent)
    target = {pair for pair in covering_pairs(table) if is_e(pair, z) and not is_r(pair, z)}
    marked = set()
    for pair in target:
        u, v = pair
        if len(v) == 1:
            marked.update((u, v[0], y) for y in u if y in z)
    image = set()
    branches = Counter()
    for item in marked:
        output, branch = unmark(item, z)
        need(output in target, "clique twins: unmark outside target")
        need(remark(output, z) == item, "clique twins: mark not restored")
        need(output not in image, "clique twins: unmark collision")
        image.add(output)
        branches[branch] += 1
    need(image == target, "clique twins: unmark not onto")
    for output in target:
        need(unmark(remark(output, z), z)[0] == output, "clique twins: target not restored")
    witness = (("r", "a", "b", "s"), ("c", "d"))
    need(witness in target, "wrong-anchor witness not a target")
    wrong = remark(witness, z, wrong_last_anchor=True)
    wrong_result = unmark(wrong, z)[0]
    need(wrong_result != witness, "wrong-last-anchor negative control was not detected")
    emit("local_unmarking", name="clique_four_twins_two_safe_vertices",
         marked_sources=len(marked), unmarked_targets=len(target), branches=dict(sorted(branches.items())),
         wrong_last_anchor_target=witness, wrong_last_anchor_roundtrip=wrong_result,
         negative_control_detected=True)


def directed_and_maximality_negatives(cases):
    case = next(c for c in cases if c.name == "P3_plus_isolate")
    source = (("a", "r", "b", "c", "s"), ("t", "d"))
    need(legal_pair(source, case.graph.vertices, case.graph.adjacent) and is_ax(source, case.x),
         "reversal negative witness is not an exceptional input")
    p, q = source
    atoms = compress(source, case.x)
    pa, qa = atoms
    correct = expand((pa[1:][::-1] + (qa[-1],) + qa[:-1][::-1], (pa[0],)))
    wrong = (p[1:][::-1] + (q[-1],) + q[:-1][::-1], (p[0],))
    need(layer(correct, case.x) == layer(source, case.x), "atomic reversal changed layer")
    need(layer(wrong, case.x) != layer(source, case.x), "vertex reversal mutation undetected")
    emit("negative_control", name="vertex_reversal_changes_directed_layer", source=source,
         correct_marked_pair=correct, mutated_marked_pair=wrong,
         source_layer=layer(source, case.x), mutated_layer=layer(wrong, case.x), detected=True)

    case = next(c for c in cases if c.name == "P4_mixed_external")
    original_layer = (("a",), ("b", "c", "d"))
    bad_atoms = ((), original_layer + ("r", "s", "t", "u"))
    expanded = expand(bad_atoms)
    need(not atom_adjacency(case)(original_layer[0], original_layer[1]),
         "correct atom graph unexpectedly joins blocks")
    need(legal_pair(expanded, case.graph.vertices, case.graph.adjacent),
         "maximality witness does not expand to a real path pair")
    need(layer(expanded, case.x) != original_layer, "cross-block edge mutation undetected")
    emit("negative_control", name="retained_cross_block_edge_merges_maximum_blocks",
         intended_layer=original_layer, expanded_pair=expanded,
         actual_layer=layer(expanded, case.x), detected=True)


def broken_module_control():
    case = Case("C6_after_deleting_v", graph(("a", "b", "c", "r", "s"),
                (("r", "a"), ("a", "b"), ("b", "c"), ("c", "s"))), frozenset("abc"))
    need(not is_module(case.graph, case.x), "broken-module fixture is still a module")
    table = all_paths(case.graph.vertices, case.graph.adjacent)
    counts = Counter()
    for pair in covering_pairs(table):
        for name, predicate in (("A", is_a), ("AX", is_ax), ("T0", is_t),
                                ("E", is_e), ("R", is_r)):
            counts[name] += bool(predicate(pair, case.x))
    numbers = original_counts(case, table)
    need((counts["AX"], counts["E"], counts["R"]) == (4, 0, 0), "C6 diagnosis differs")
    need(numbers["D_G"] == numbers["defect_convolution"] + counts["E"] - counts["AX"],
         "general signed identity failed on nonmodule")
    need(numbers["D_G"] != numbers["defect_convolution"] + numbers["remainder_convolution"],
         "broken-module identity negative control was not detected")
    witness = (("a", "r"), ("s", "c", "b"))
    need(legal_pair(witness, case.graph.vertices, case.graph.adjacent) and is_ax(witness, case.x),
         "nonmodule witness invalid")
    atoms = compress(witness, case.x)
    bad_output = expand(exceptional_forward(atoms, frozenset(layer(witness, case.x)))[0])
    need(not legal_pair(bad_output, case.graph.vertices, case.graph.adjacent),
         "unchecked nonmodule map remained legal")
    emit("broken_module", name=case.name, counts=dict(sorted(counts.items())),
         signed_correction=counts["E"] - counts["AX"], original_graph_arithmetic=numbers,
         unchecked_source=witness, unchecked_illegal_output=bad_output, detected=True)


def whole_neighborhood_scope():
    f = graph(("a0", "a1", "b", "c", "d", "e"),
              (("a0", "b"), ("a1", "b"), ("b", "c"), ("c", "d"),
               ("d", "e"), ("e", "a0"), ("e", "a1")))
    proper_module = frozenset(("a0", "a1"))
    need(is_module(f, proper_module), "doubled C5 clone pair is not a module")
    witnesses = {}
    for v in f.vertices:
        x = frozenset(a for a in f.vertices if f.adjacent(a, v))
        universe = frozenset(f.vertices) - {v}
        need(not is_module(f, x, universe), "doubled C5 has a modular whole neighborhood")
        candidates = [(w, a, b) for w in sorted(universe - x) for a in sorted(x)
                      for b in sorted(x) if f.adjacent(w, a) and not f.adjacent(w, b)]
        witnesses[v] = candidates[0]
    emit("scope_control", name="C5_with_one_false_twin_doubled",
         proper_module=sorted(proper_module), nonmodular_whole_neighborhoods=len(witnesses),
         distinguishing_w_x_y=witnesses,
         conclusion="whole-neighborhood condition does not forbid every nontrivial module")


def verify_bindings(draft, repository_root):
    digest = hashlib.sha256(draft.read_bytes()).hexdigest()
    need(digest == DRAFT_SHA256, "frozen draft SHA256 mismatch")
    emit("binding", artifact="NARAYANAN_01_MODULE_NONNEIGHBORS.md", sha256=digest)
    head_process = subprocess.run(["git", "-C", str(repository_root), "rev-parse", "HEAD"],
                                  text=True, capture_output=True, check=False)
    need(head_process.returncode == 0, "cannot read repository HEAD")
    head = head_process.stdout.strip()
    ancestry = subprocess.run(["git", "-C", str(repository_root), "merge-base", "--is-ancestor",
                               BASELINE, head], capture_output=True, check=False)
    need(ancestry.returncode == 0, "repository HEAD is not the baseline or a successor")
    emit("repository_binding", baseline=BASELINE, observed_head=head,
         requirement="baseline-or-successor")
    for name, expected in OLD_INPUTS.items():
        actual = hashlib.sha256((repository_root / name).read_bytes()).hexdigest()
        need(actual == expected, "old-input SHA256 mismatch: " + name)
        emit("binding", artifact=name, sha256=actual)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True, type=Path)
    parser.add_argument("--repository-root", required=True, type=Path)
    args = parser.parse_args()
    verify_bindings(args.draft, args.repository_root)

    p4 = (("a", "b"), ("b", "c"), ("c", "d"))
    c4 = p4 + (("d", "a"),)
    cases = [
        module_case("P4_mixed_external", "abcd", p4, ("r", "s", "t", "u"),
                    (("r", "s"), ("s", "t"), ("t", "u"), ("u", "r"), ("r", "t")),
                    ("r", "s", "t")),
        module_case("C4_two_external_types", "abcd", c4, ("r", "s", "t"),
                    (("r", "s"), ("s", "t")), ("r", "s")),
        module_case("P3_plus_isolate", "abcd", (("a", "b"), ("b", "c")),
                    ("r", "s", "t"), (("r", "s"),), ("r", "s", "t")),
        module_case("paw_two_external_types", "abcd", p4 + (("a", "c"),),
                    ("r", "s", "t"), (("r", "s"), ("s", "t")), ("r", "s")),
        module_case("two_disjoint_edges", "abcd", (("a", "b"), ("c", "d")),
                    ("r", "s", "t"), (("r", "s"), ("s", "t")), ("r", "s", "t")),
        module_case("empty_B", (), (), (), (), ()),
        module_case("empty_X_safe_path3", (), (), ("r", "s", "t"),
                    (("r", "s"), ("s", "t")), ()),
        module_case("singleton_X_mixed", ("a",), (), ("r", "s"), (("r", "s"),), ("r",)),
        module_case("W_empty_P4", "abcd", p4, (), (), ()),
        module_case("one_W_C4", "abcd", c4, ("r",), (), ("r",)),
    ]
    total, total_branches, total_boundary = Counter(), Counter(), Counter()
    layers = 0
    for case in cases:
        counts, branches, boundary, observed_layers = verify_module_case(case)
        total.update(counts)
        total_branches.update(branches)
        total_boundary.update(boundary)
        layers += observed_layers
    need(total_branches["first"] > 0 and total_branches["later"] > 0,
         "module diagnostics did not exercise both unmarking branches")
    need(total_boundary["two_X_ends_across_segment_boundary"] > 0,
         "module diagnostics did not exercise the cross-segment block boundary")
    direct_local_unmarking()
    directed_and_maximality_negatives(cases)
    broken_module_control()
    whole_neighborhood_scope()
    emit("summary", named_module_cases=len(cases), directed_layers=layers,
         counts=dict(sorted(total.items())), branches=dict(sorted(total_branches.items())),
         boundaries=dict(sorted(total_boundary.items())),
         result="all fixed diagnostics satisfied their explicit assertions",
         scope="finite object diagnostics; unbounded conclusions require the analytic proof",
         auxiliary_permanent_evaluations=0, graph_order_sweeps=0)


if __name__ == "__main__":
    main()

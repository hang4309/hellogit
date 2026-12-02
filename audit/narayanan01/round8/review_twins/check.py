#!/usr/bin/env python3
"""Reviewer-owned targeted diagnostics for the round-8 full-twin note.

Public invocation after integration:
  python3 audit/narayanan01/round8/review_twins/check.py \
    --draft research/NARAYANAN_01_TWIN_NONNEIGHBORS.md --repository-root .

Only six explicitly named graphs are counted. This is not an all-graph or
graph-order sweep. Old notes are hash-bound frozen inputs; their tests and
programs are neither imported nor executed. Python standard library only.
"""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import hashlib
from itertools import combinations
from pathlib import Path
import subprocess


BASELINE = "ecd253c4b1e4794585aea963a1bfdeb4c371e837"
DRAFT_SHA256 = "8f3f21432eeab6ba5dfdce06c9bb28e66047992b5ea0ce23612188ea5a20deca"
FROZEN_INPUTS = {
    "research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md":
        "16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5",
    "research/NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md":
        "4be9d91adae05c6fa57e00c381ba23fff11f6f146ccf85ba2866b9690ba24012",
    "research/NARAYANAN_01_COMPLEMENT_CANCELLATION.md":
        "53a47da75d1e5ae57964682542df0e5c8c9d6d72e1ad00a4a95c52adca5790e7",
    "research/NARAYANAN_01_BLOCK_RECOVERY.md":
        "0807694c79c71ffac0ab21ea8eb7234b42fe07c1d8db8366b57c4773d7c17e08",
}


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def bind_inputs(draft, root):
    require(sha256(draft.read_bytes()) == DRAFT_SHA256, "draft hash mismatch")
    print(f"draft_sha256={DRAFT_SHA256} verified")
    ancestry = subprocess.run(
        ["git", "-C", str(root), "merge-base", "--is-ancestor", BASELINE, "HEAD"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    require(ancestry.returncode == 0, "HEAD must equal or descend from baseline")
    print(f"baseline={BASELINE} ancestry=baseline-or-descendant")
    for relative, expected in FROZEN_INPUTS.items():
        current = sha256((root / relative).read_bytes())
        old = subprocess.run(
            ["git", "-C", str(root), "show", f"{BASELINE}:{relative}"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        require(old.returncode == 0, f"frozen input absent from baseline: {relative}")
        require(current == expected == sha256(old.stdout),
                f"frozen input hash mismatch: {relative}")
        print(f"frozen_input={relative} sha256={expected} baseline-and-current=verified")


@dataclass
class Graph:
    vertices: tuple[str, ...]
    adj: dict[str, frozenset[str]]

    @classmethod
    def build(cls, vertices, edges):
        vertices = tuple(sorted(vertices))
        adj = {v: set() for v in vertices}
        for u, v in edges:
            require(u != v and u in adj and v in adj, "invalid simple edge")
            adj[u].add(v)
            adj[v].add(u)
        return cls(vertices, {v: frozenset(adj[v]) for v in vertices})

    def induced(self, vertices):
        keep = frozenset(vertices)
        return Graph.build(keep, ((u, v) for u in keep for v in self.adj[u] & keep if u < v))

    def complement(self):
        return Graph.build(self.vertices, ((u, v) for u, v in combinations(self.vertices, 2)
                                          if v not in self.adj[u]))


def twins_in(graph, special):
    special = frozenset(special)
    ordinary = frozenset(graph.vertices) - special
    if len({graph.adj[x] & ordinary for x in special}) > 1:
        return False
    states = {y in graph.adj[x] for x, y in combinations(sorted(special), 2)}
    return len(states) <= 1


def verify_hypotheses(graph, distinguished, special):
    special = frozenset(special)
    ordinary = frozenset(graph.vertices) - special - {distinguished}
    require(len(special) >= 2, "requires at least two special vertices")
    require(graph.adj[distinguished] == ordinary, "X must be the full nonneighbor set")
    require(twins_in(graph.induced(set(graph.vertices) - {distinguished}), special),
            "X must have a common external signature and homogeneous internal edges")
    return ordinary


def fixture(name, ordinary_count, clique, common, ordinary_edges=()):
    special = tuple(f"x{i}" for i in range(4))
    ordinary = tuple(f"w{i}" for i in range(ordinary_count))
    edges = [("v", w) for w in ordinary]
    edges += [(x, ordinary[i]) for x in special for i in common]
    edges += [(ordinary[i], ordinary[j]) for i, j in ordinary_edges]
    if clique:
        edges += list(combinations(special, 2))
    return name, Graph.build(("v",) + special + ordinary, edges), frozenset(special)


def all_ordered_paths(graph):
    """Enumerate each oriented simple path once, indexed by exact support."""
    vertices = graph.vertices
    index = {v: i for i, v in enumerate(vertices)}
    table = {mask: [] for mask in range(1 << len(vertices))}
    table[0] = [()]

    def extend(path, mask):
        table[mask].append(path)
        for nxt in sorted(graph.adj[path[-1]]):
            bit = 1 << index[nxt]
            if not mask & bit:
                extend(path + (nxt,), mask | bit)

    for i, vertex in enumerate(vertices):
        extend((vertex,), 1 << i)
    return table


def permanent_count(graph, vertices):
    """Independent subset DP for per(I+Adj), with fixed points allowed."""
    vertices = tuple(vertices)
    size = len(vertices)
    table = [0] * (1 << size)
    table[0] = 1
    for mask in range((1 << size) - 1):
        row = vertices[mask.bit_count()]
        for column, vertex in enumerate(vertices):
            bit = 1 << column
            if not mask & bit and (vertex == row or vertex in graph.adj[row]):
                table[mask | bit] += table[mask]
    return table[-1]


def hamilton_count(graph, vertices):
    """Independent endpoint DP; reversed vertex orders are not identified."""
    vertices = tuple(vertices)
    size = len(vertices)
    if size == 0:
        return 1
    table = [[0] * size for _ in range(1 << size)]
    for i in range(size):
        table[1 << i][i] = 1
    for mask in range(1, 1 << size):
        for last in range(size):
            amount = table[mask][last]
            if not amount:
                continue
            for nxt in range(size):
                bit = 1 << nxt
                if not mask & bit and vertices[nxt] in graph.adj[vertices[last]]:
                    table[mask | bit][nxt] += amount
    return sum(table[-1])


def marked_forward(bad):
    first, second = bad
    x, y = first[0], second[-1]
    return (first[1:][::-1] + (y,) + second[:-1][::-1], (x,)), y


def marked_inverse(source, anchor):
    path, root = source
    position = path.index(anchor)
    left, right = path[:position], path[position + 1:]
    require(left and right, "marked vertex must be internal")
    return (root + left[::-1], right[::-1] + (anchor,))


def interval_forward(source, special, d):
    path, root = source
    positions = [i for i, vertex in enumerate(path) if vertex in special]
    for i in range(len(positions) - d):
        begin, end = positions[i], positions[i + d]
        moved = path[begin + 1:end + 1]
        target = (path[:begin + 1] + path[end + 1:], root + moved)
        yield target, path[begin], len(moved)


def interval_inverse(target, anchor):
    first, second = target
    position = first.index(anchor)
    return (first[:position + 1] + second[1:] + first[position + 1:], second[:1])


def deterministic_matching(left, adjacency):
    """Lexicographic BFS augmenting paths; no root marks in final objects."""
    left_to_right, right_to_left = {}, {}
    for start in sorted(left):
        queue, seen_left, parent_right = deque([start]), {start}, {}
        free = None
        while queue and free is None:
            source = queue.popleft()
            for target in sorted(adjacency[source]):
                if target in parent_right:
                    continue
                parent_right[target] = source
                if target not in right_to_left:
                    free = target
                    break
                owner = right_to_left[target]
                if owner not in seen_left:
                    seen_left.add(owner)
                    queue.append(owner)
        require(free is not None, "regular relation failed to supply augmenting path")
        target = free
        while True:
            source = parent_right[target]
            previous = left_to_right.get(source)
            left_to_right[source] = target
            right_to_left[target] = source
            if source == start:
                break
            require(previous is not None, "broken alternating path")
            target = previous
    return left_to_right


def check_template(name, graph, special):
    ordinary = verify_hypotheses(graph, "v", special)
    base = graph.induced(set(graph.vertices) - {"v"})
    paths = all_ordered_paths(base)
    full = (1 << len(base.vertices)) - 1
    bad, extra = set(), set()
    for mask, firsts in paths.items():
        for first in firsts:
            for second in paths[full ^ mask]:
                pair = (first, second)
                if (first and second and first[0] in special and first[-1] in ordinary
                        and second[0] in ordinary and second[-1] in special):
                    bad.add(pair)
                if ((not first or (first[0] in ordinary and first[-1] in ordinary))
                        and second and second[0] in special and second[-1] in special):
                    extra.add(pair)
    single = {obj for obj in extra if len(obj[1]) == 1}
    middle = {obj for obj in extra if len(obj[1]) >= 2 and special.intersection(obj[0])}
    residual = extra - single - middle
    require(all(not special.intersection(obj[0]) for obj in residual), "residual misses partition")
    require(len(extra) == len(single) + len(middle) + len(residual), "partition overlap")
    for first, second in bad:
        require((second[::-1], first[::-1]) in bad, "missing reversed Hamilton direction")
    for first, second in extra:
        require((first[::-1], second) in extra and (first, second[::-1]) in extra,
                "missing independently reversed path direction")

    marked = {(source, y) for source in single for y in source[0] if y in special}
    actual_marked = set()
    for obj in bad:
        source, anchor = marked_forward(obj)
        require((source, anchor) in marked, "bad-to-marked output invalid")
        require(marked_inverse(source, anchor) == obj, "marked inverse lost order")
        actual_marked.add((source, anchor))
    require(actual_marked == marked and len(actual_marked) == len(bad), "marked bijection fails")
    for source, anchor in marked:
        require(marked_forward(marked_inverse(source, anchor)) == (source, anchor),
                "marked reverse round trip fails")

    k = len(special)
    matchings, inverse_matchings, relation_records = {}, {}, []
    moved_singletons = 0
    for d in range(1, k - 1):
        b = k - 1 - d
        targets = {obj for obj in middle if len(special.intersection(obj[1])) == d + 1}
        adjacency = {}
        forward_incidences, reverse_incidences = set(), set()
        sources_at_target = {target: set() for target in targets}
        for source in single:
            moves = list(interval_forward(source, special, d))
            adjacency[source] = {target for target, _, _ in moves}
            require(len(moves) == b == len(adjacency[source]), "row degree or repeated neighbor")
            for target, anchor, moved_length in moves:
                require(target in targets, "interval target invalid")
                require(interval_inverse(target, anchor) == source, "interval inverse loses source")
                forward_incidences.add((source, target, anchor))
                sources_at_target[target].add(source)
                moved_singletons += int(moved_length == 1)
        for target in targets:
            anchors = [vertex for vertex in target[0] if vertex in special]
            recovered = set()
            for anchor in anchors:
                source = interval_inverse(target, anchor)
                require(source in single, "inverse anchor does not yield L")
                require(any(t == target and a == anchor
                            for t, a, _ in interval_forward(source, special, d)),
                        "inverse fails to recover exact complete interval")
                reverse_incidences.add((source, target, anchor))
                recovered.add(source)
            require(len(anchors) == b == len(recovered), "inverse anchors collapse or missing")
            require(recovered == sources_at_target[target], "forward and inverse neighbor sets differ")
        require(forward_incidences == reverse_incidences, "incidence maps are not inverse")
        require(len(targets) == len(single), "fixed-d cardinality differs from L")
        matching = deterministic_matching(single, adjacency)
        require(set(matching) == single and set(matching.values()) == targets,
                "matching does not cover both actual object families")
        require(all(target in adjacency[source] for source, target in matching.items()),
                "matching used nonexistent relation edge")
        matchings[d] = matching
        inverse_matchings[d] = {target: source for source, target in matching.items()}
        relation_records.append((d, b, len(single), len(targets), len(forward_incidences)))

    def unmarked_forward(obj):
        source, anchor = marked_forward(obj)
        rank = [x for x in source[0] if x in special].index(anchor) + 1
        return source if rank == 1 else matchings[rank - 1][source]

    def unmarked_inverse(target):
        if target in single:
            source, rank = target, 1
        else:
            d = len(special.intersection(target[1])) - 1
            source, rank = inverse_matchings[d][target], d + 1
        anchor = [x for x in source[0] if x in special][rank - 1]
        return marked_inverse(source, anchor)

    images = {unmarked_forward(obj) for obj in bad}
    require(images == single | middle and len(images) == len(bad), "unmarked cancellation not bijective")
    for obj in bad:
        require(unmarked_inverse(unmarked_forward(obj)) == obj, "unmarked input round trip fails")
    for target in single | middle:
        require(unmarked_forward(unmarked_inverse(target)) == target, "unmarked output round trip fails")
    require(len(bad) == (k - 1) * len(single), "bad coefficient mismatch")
    require(len(middle) == (k - 2) * len(single), "nonsingleton-extra coefficient mismatch")
    require(len(extra) - len(bad) == len(residual), "net correction mismatch")

    h_values, c_values = {}, {}
    for mask in paths:
        support = tuple(vertex for i, vertex in enumerate(base.vertices) if mask & (1 << i))
        h_values[mask] = hamilton_count(base, support)
        c_values[mask] = permanent_count(base, support)
        require(h_values[mask] == len(paths[mask]), "path enumeration disagrees with endpoint DP")
    convolution = 0
    for mask, orders in paths.items():
        coefficient = sum(not path or (path[0] in ordinary and path[-1] in ordinary) for path in orders)
        convolution += coefficient * (c_values[full ^ mask] - h_values[full ^ mask])
    special_mask = sum(1 << i for i, vertex in enumerate(base.vertices) if vertex in special)
    residual_formula = 0
    for mask, orders in paths.items():
        if mask & special_mask == special_mask:
            endpoints = sum(path[0] in special and path[-1] in special for path in orders)
            residual_formula += endpoints * h_values[full ^ mask]
    require(residual_formula == len(residual), "R product formula mismatches actual objects")
    c_full = permanent_count(graph, graph.vertices)
    h_full = hamilton_count(graph, graph.vertices)
    deficit = c_full - h_full
    require(deficit == convolution + residual_formula, "exact new deficit identity fails")
    if not ordinary:
        require(not bad and not single and not middle, "empty-W exceptional family nonempty")
        require(deficit == c_values[full], "isolated v boundary fails")
    if len(ordinary) == 1:
        require(not bad and not single and not middle, "singleton-W exceptional family nonempty")

    extra_x_in_segments = sum(bool(special.intersection(first[1:] + second[:-1]))
                              for first, second in bad)
    replaced_edge_inside_x = sum(first[1] in special for first, _ in bad)
    print(f"template={name} n={len(graph.vertices)} k={k} W={len(ordinary)}")
    print(f"  objects bad={len(bad)} L={len(single)} M={len(middle)} R={len(residual)} E={len(extra)}")
    print(f"  counts C={c_full} H={h_full} D={deficit} convolution={convolution} correction={residual_formula}")
    print(f"  recovery marked={len(marked)} unmarked={len(images)} both-directions=verified")
    print(f"  segment_extra_X={extra_x_in_segments} replaced_edge_inside_X={replaced_edge_inside_x} moved_singletons={moved_singletons}")
    for d, b, left, right, edges in relation_records:
        degrees = f"{b}/{b}" if left else "empty/empty"
        print(f"  relation d={d} b={b} left={left} right={right} actual_edges={edges} observed_row_column_degrees={degrees}")
    return {"L": len(single), "bad": len(bad), "M": len(middle), "R": len(residual),
            "extra_X": extra_x_in_segments, "internal_replacement": replaced_edge_inside_x,
            "singleton_moves": moved_singletons, "unmarked": len(images)}


def check_structural_restrictions(named):
    count = 0
    for name, graph, special in named:
        ordinary = sorted(set(graph.vertices) - special - {"v"})
        choices = [({"x0", "x2", "x3"}, ordinary[:2]),
                   ({"x1"}, ordinary), (set(), ordinary[::2])]
        for kept_x, kept_w in choices:
            subgraph = graph.induced({"v"} | kept_x | set(kept_w))
            require(set(subgraph.vertices) - subgraph.adj["v"] - {"v"} == kept_x,
                    "restriction changes full nonneighbor accounting")
            if len(kept_x) >= 2:
                verify_hypotheses(subgraph, "v", kept_x)
            else:
                require(len(kept_x) <= 1, "old 0/1-nonneighbor boundary not reached")
            count += 1
    print(f"hereditary_restrictions={count} retained_X_sizes=3,1,0 per-template hypotheses=verified")


def check_leaf_biclique():
    side_a, side_b = {"a", "u1", "u2"}, {f"b{i}" for i in range(4)}
    block_edges = [(a, b) for a in side_a for b in side_b]
    core = {"a", "c1", "c2", "c3"}
    original = Graph.build(side_a | side_b | core | {"t"},
                           block_edges + list(combinations(sorted(core), 2)) + [("a", "t")])
    graph = original
    observations = []
    for vertex in ["t", "u1", "u2", "b0", "b1", "b2", "b3"]:
        neighbors = graph.adj[vertex]
        if len(neighbors) >= 2:
            verify_hypotheses(graph.complement(), vertex, neighbors)
            observations.append(f"{vertex}:twins{len(neighbors)}")
        else:
            observations.append(f"{vertex}:degree{len(neighbors)}")
        graph = graph.induced(set(graph.vertices) - {vertex})
    require(set(graph.vertices) == core and graph.adj == original.induced(core).adj,
            "leaf deletion changes attached core")
    print("leaf_K3_4_on_K4_core_plus_bridge steps=" + ",".join(observations) + " core=unchanged")
    graph = Graph.build(side_a | side_b, block_edges)
    for vertex in ["u1", "u2", "b0", "b1", "b2", "b3", "a"]:
        if len(graph.adj[vertex]) >= 2:
            verify_hypotheses(graph.complement(), vertex, graph.adj[vertex])
        else:
            require(len(graph.adj[vertex]) <= 1, "single-block old deletion fails")
        graph = graph.induced(set(graph.vertices) - {vertex})
    require(not graph.vertices, "single component does not peel to empty")
    print("isolated_K3_4_component final_degree_zero_step=verified remaining_vertices=0")
    broken = Graph.build(original.vertices,
                         [(u, v) for u in original.vertices for v in original.adj[u] if u < v]
                         + [("b0", "c1")])
    require(not twins_in(broken.induced(set(broken.vertices) - {"u1"}), side_b),
            "extra block attachment must break the claimed twin condition")
    print("nonleaf_extra_attachment_control twin_condition=rejected")


def check_assumption_controls(selected):
    _, graph, special = selected
    edges = [(u, v) for u in graph.vertices for v in graph.adj[u] if u < v]
    for name, removed in [("unequal_external_signatures", frozenset(("x0", "w0"))),
                          ("nonneighbors_not_all_in_X", frozenset(("v", "w0")))]:
        mutated = Graph.build(graph.vertices, [(u, v) for u, v in edges
                                               if frozenset((u, v)) != removed])
        rejected = False
        try:
            verify_hypotheses(mutated, "v", special)
        except AssertionError:
            rejected = True
        require(rejected, f"assumption control accepted: {name}")
        print(f"assumption_control={name} rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", required=True, type=Path)
    parser.add_argument("--repository-root", required=True, type=Path)
    args = parser.parse_args()
    bind_inputs(args.draft, args.repository_root)
    print("scope=six named k=4 templates; oriented object diagnostics; no all-graph/order sweep")
    selected = [
        fixture("true4_empty_W", 0, True, []),
        fixture("false4_empty_W", 0, False, []),
        fixture("true4_single_W", 1, True, [0]),
        fixture("false4_single_W", 1, False, [0]),
        fixture("true4_partial_common_neighborhood", 3, True, [0, 2], [(0, 1), (1, 2)]),
        fixture("false4_alternating_K4_4_base", 4, False, [0, 1, 2, 3]),
    ]
    records = [check_template(*item) for item in selected]
    require(records[-2]["L"] > 0 and records[-1]["L"] > 0, "substantive relation fixtures vacuous")
    require(records[-2]["internal_replacement"] > 0 and records[-2]["singleton_moves"] > 0,
            "true twins failed to exercise internal-X replacement or singleton interval")
    require(records[-1]["internal_replacement"] == records[-1]["singleton_moves"] == 0,
            "false twins unexpectedly use internal-X edges")
    require(records[-2]["extra_X"] > 0 and records[-1]["extra_X"] > 0,
            "ordinary segments containing other X were not exercised")
    check_structural_restrictions(selected[-2:])
    check_leaf_biclique()
    check_assumption_controls(selected[-1])
    print("executed_summary templates=6 marked_roundtrips=" + str(sum(r["bad"] for r in records))
          + " unmarked_roundtrips=" + str(sum(r["unmarked"] for r in records)))
    print("PASS: targeted diagnostics agree with the frozen twin draft; not an all-n proof or external certification")


if __name__ == "__main__":
    main()

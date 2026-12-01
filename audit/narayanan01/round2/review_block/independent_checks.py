#!/usr/bin/env python3
"""Reviewer-written targeted checks; no imports from the author's code.

This checks selected configurations and boundary obstructions, not graph orders
or all configurations, and is not evidence in place of the general argument.
"""
from collections import deque
from hashlib import sha256
from pathlib import Path

SOURCE = Path('/workspace/scratch/3db789d8a59e/round2_cactus/CACTUS_BLOCK_INJECTION.md')
EXPECTED = 'ae463c30741fa49f427baeae58511419ffd51591ebc3c64eac58957e5e3ea563'


def edges_of_cycle(c):
    return {tuple(sorted((c[i], c[(i+1) % len(c)]))) for i in range(len(c))}


def canonical(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def config(cycles, path):
    return tuple(sorted(canonical(c) for c in cycles)), tuple(path)


class Graph:
    def __init__(self, n, edges):
        self.V = tuple(range(n))
        self.E = {tuple(sorted(e)) for e in edges}
        assert all(a != b and a in self.V and b in self.V for a, b in self.E)
        self.A = {v: set() for v in self.V}
        for a, b in self.E:
            self.A[a].add(b)
            self.A[b].add(a)
        # Independent Tarjan edge-stack decomposition, including bridges.
        discovery, low, stack, blocks = {}, {}, [], []
        def visit(u, parent=None):
            discovery[u] = low[u] = len(discovery)
            for v in sorted(self.A[u]):
                if v not in discovery:
                    stack.append(tuple(sorted((u, v))))
                    visit(v, u)
                    low[u] = min(low[u], low[v])
                    if low[v] >= discovery[u]:
                        block = set()
                        while True:
                            e = stack.pop()
                            block.add(e)
                            if e == tuple(sorted((u, v))):
                                break
                        blocks.append(block)
                elif v != parent and discovery[v] < discovery[u]:
                    stack.append(tuple(sorted((u, v))))
                    low[u] = min(low[u], discovery[v])
        for u in self.V:
            if u not in discovery:
                visit(u)
        assert not stack
        self.B = sorted(blocks, key=lambda b: sorted({x for e in b for x in e}))
        self.BV = [frozenset(x for e in b for x in e) for b in self.B]
        self.T = {('v', v): set() for v in self.V}
        for i, vertices in enumerate(self.BV):
            self.T[('b', i)] = {('v', v) for v in vertices}
            for v in vertices:
                self.T[('v', v)].add(('b', i))
        self.components = []
        remaining = set(self.T)
        while remaining:
            start = min(remaining)
            seen, queue = {start}, deque([start])
            while queue:
                u = queue.popleft()
                for v in self.T[u]:
                    if v not in seen:
                        seen.add(v)
                        queue.append(v)
            incidence_edges = sum(len(self.T[u]) for u in seen) // 2
            assert incidence_edges == len(seen)-1, ('incidence-not-tree', seen)
            self.components.append(seen)
            remaining -= seen

    def bipartite(self, i):
        A = {v: set() for v in self.BV[i]}
        for a, b in self.B[i]:
            A[a].add(b)
            A[b].add(a)
        colour = {}
        for start in A:
            if start in colour:
                continue
            colour[start] = 0
            todo = deque([start])
            while todo:
                u = todo.popleft()
                for v in A[u]:
                    if v in colour:
                        if colour[v] == colour[u]:
                            return False
                    else:
                        colour[v] = 1-colour[u]
                        todo.append(v)
        return True

    def odd_cycle_block(self, i):
        vertices, edges = self.BV[i], self.B[i]
        return (len(vertices) >= 3 and len(vertices) % 2 == 1
                and len(edges) == len(vertices)
                and all(sum(v in e for e in edges) == 2 for v in vertices))

    def admissible(self):
        return all(self.bipartite(i) or self.odd_cycle_block(i) for i in range(len(self.B)))

    def roots_and_parents(self, path):
        roots, parent = [], {}
        for component in self.components:
            nodes = [node[1] for node in component if node[0] == 'v']
            root = path[0] if path and path[0] in nodes else min(nodes)
            roots.append(root)
            root = ('v', root)
            parent[root] = None
            queue = deque([root])
            while queue:
                u = queue.popleft()
                for v in self.T[u]:
                    if v != parent[u]:
                        assert v not in parent
                        parent[v] = u
                        queue.append(v)
        return tuple(sorted(roots)), parent

    def validate(self, state):
        cycles, path = state
        used = set()
        for c in cycles:
            assert len(c) >= 2 and len(c) == len(set(c))
            assert edges_of_cycle(c) <= self.E
            assert not used.intersection(c)
            used.update(c)
        assert len(path) == len(set(path))
        assert set(path) == set(self.V)-used
        assert all(tuple(sorted((a, b))) not in self.E for a, b in zip(path, path[1:]))
        return len(used)

    def cycle_at(self, i, direction):
        assert self.odd_cycle_block(i)
        A = {v: set() for v in self.BV[i]}
        for a, b in self.B[i]:
            A[a].add(b)
            A[b].add(a)
        start = min(A)
        c = [start, sorted(A[start])[direction]]
        while True:
            next_vertex, = A[c[-1]]-{c[-2]}
            if next_vertex == start:
                break
            c.append(next_vertex)
        assert set(c) == set(A)
        return tuple(c)

    def matching_without(self, i, v):
        remaining = self.BV[i]-{v}
        A = {u: set() for u in remaining}
        for a, b in self.B[i]:
            if a in remaining and b in remaining:
                A[a].add(b)
                A[b].add(a)
        walk = [min(u for u in A if len(A[u]) == 1)]
        while len(walk) < len(A):
            options = A[walk[-1]]-set(walk)
            assert len(options) == 1
            walk.append(options.pop())
        return {canonical(walk[j:j+2]) for j in range(0, len(walk), 2)}

    def forward(self, state):
        assert self.admissible()
        assert self.validate(state) % 2 == 1
        cycles, path = state
        c = min((c for c in cycles if len(c) % 2), key=lambda c: sorted(c))
        i, = [i for i, vertices in enumerate(self.BV) if vertices == frozenset(c)]
        assert self.odd_cycle_block(i)
        roots, parent = self.roots_and_parents(path)
        attachment = parent[('b', i)][1]
        candidates = sorted(self.BV[i]-{attachment})
        assert len(candidates) >= 2
        if path:
            assert all(tuple(sorted((v, path[0]))) not in self.E for v in candidates)
        direction = int(c[1] > c[-1])
        v = candidates[direction]
        matching = self.matching_without(i, v)
        result = config((set(cycles)-{c}) | matching, (v,)+path)
        covered = self.validate(result)
        assert covered > 0 and covered % 2 == 0
        assert parent[('v', v)] == ('b', i)
        return result, {'Q': sorted(c), 'attachment': attachment, 'candidates': candidates[:2],
                        'direction': direction, 'roots': roots, 'covered_out': covered,
                        'released_child_blocks': len(self.T[('v', v)])-1}

    def recover(self, state):
        cycles, path_out = state
        v, path = path_out[0], path_out[1:]
        roots, parent = self.roots_and_parents(path)
        assert parent[('v', v)] is not None
        kind, i = parent[('v', v)]
        assert kind == 'b' and self.odd_cycle_block(i)
        attachment = parent[('b', i)][1]
        candidates = sorted(self.BV[i]-{attachment})[:2]
        direction = candidates.index(v)
        matching = self.matching_without(i, v)
        assert matching <= set(cycles)
        original = config((set(cycles)-matching) | {self.cycle_at(i, direction)}, path)
        assert self.validate(original) % 2 == 1
        # Using the entire output path would make v a root, so it has no parent.
        assert self.roots_and_parents(path_out)[1][('v', v)] is None
        return original, roots


def run():
    digest = sha256(SOURCE.read_bytes()).hexdigest()
    print('INPUT_SHA256', digest, 'MATCH', digest == EXPECTED)
    assert digest == EXPECTED
    counts = {'configurations': 0, 'graphs_with_configurations': 0}
    def check_family(name, graph, cases):
        assert graph.admissible()
        counts['graphs_with_configurations'] += 1
        outputs = {}
        print('\nGRAPH', name, 'n', len(graph.V), 'blocks', [sorted(v) for v in graph.BV],
              'incidence_components', len(graph.components))
        for label, state, expected_path in cases:
            result, facts = graph.forward(state)
            recovered, roots = graph.recover(result)
            assert recovered == state
            assert roots == facts['roots']
            assert result not in outputs, (name, label, outputs[result])
            outputs[result] = label
            assert result[1] == expected_path
            counts['configurations'] += 1
            print('CASE', label, 'INPUT', state, 'OUTPUT', result, 'FACTS', facts,
                  'recovery=exact', 'output-path-root-parent=None')
        print('DISTINCT_OUTPUTS', len(outputs), '/', len(cases))

    butterfly = Graph(5, edges_of_cycle((0,1,2)) | edges_of_cycle((0,3,4)))
    check_family('butterfly_four_directions_empty_path', butterfly, [
        ('Q012_forward', config([(0,1,2),(3,4)], []), (1,)),
        ('Q012_reverse', config([(0,2,1),(3,4)], []), (2,)),
        ('Q034_forward', config([(0,3,4),(1,2)], []), (3,)),
        ('Q034_reverse', config([(0,4,3),(1,2)], []), (4,)),
    ])
    attachment = Graph(4, edges_of_cycle((0,1,2)) | {(1,3)})
    check_family('endpoint_changes_attachment_away_from_minimum', attachment, [
        ('forward', config([(0,1,2)], [3]), (0,3)),
        ('reverse', config([(0,2,1)], [3]), (2,3)),
    ])
    disconnected = Graph(5, edges_of_cycle((2,3,4)))
    check_family('other_component_and_different_path_tails', disconnected, [
        ('tail01_forward', config([(2,3,4)], [0,1]), (3,0,1)),
        ('tail01_reverse', config([(2,4,3)], [0,1]), (4,0,1)),
        ('tail10_forward', config([(2,3,4)], [1,0]), (3,1,0)),
        ('tail10_reverse', config([(2,4,3)], [1,0]), (4,1,0)),
    ])
    central_edges = set().union(*(edges_of_cycle(c) for c in
                                 [(0,1,2),(0,3,4),(1,5,6),(2,7,8),(1,9,10)]))
    child_blocks = Graph(11, central_edges)
    pairs = [(3,4),(5,6),(7,8),(9,10)]
    check_family('every_Q_vertex_is_a_cut_vertex_and_v_has_two_children', child_blocks, [
        ('forward', config([(0,1,2)]+pairs, []), (1,)),
        ('reverse', config([(0,2,1)]+pairs, []), (2,)),
    ])
    bipartite_edges = {(a,b) for a in (0,1,2) for b in (3,4,5)}
    large_block = Graph(8, bipartite_edges | edges_of_cycle((0,6,7)))
    check_family('noncactus_bipartite_block_with_preserved_directed_even_cycle', large_block, [
        ('forward', config([(0,6,7),(1,3,2,4)], [5]), (6,5)),
        ('reverse', config([(0,7,6),(1,3,2,4)], [5]), (7,5)),
    ])
    three_edges = set().union(*(edges_of_cycle(c) for c in [(0,1,2),(3,4,5),(6,7,8)]))
    multiple_odd = Graph(9, three_edges | {(2,3),(5,6)})
    check_family('three_selected_odd_cycles_and_changed_unselected_orientation', multiple_odd, [
        ('remaining_orientation0', config([(0,1,2),(3,4,5),(6,7,8)], []), (1,)),
        ('remaining_orientation1', config([(0,1,2),(3,5,4),(6,7,8)], []), (1,)),
    ])
    singleton = Graph(1, set())
    assert singleton.admissible() and singleton.B == [] and len(singleton.components) == 1
    assert singleton.validate(config([], [0])) == 0
    print('\nBOUNDARY n=1 incidence_isolated_vertex=True negative_domain_empty=True')
    for name, edges, expected_available in [
            ('diamond', edges_of_cycle((0,1,2)) | {(1,3),(2,3)}, [0]),
            ('K4', {(a,b) for a in range(4) for b in range(a+1,4)}, [])]:
        graph = Graph(4, edges)
        available = [v for v in (0,1,2) if tuple(sorted((v,3))) not in graph.E]
        assert not graph.admissible()
        assert graph.BV == [frozenset(range(4))]
        assert available == expected_available
        print('EXCLUDED', name, 'blocks', [sorted(v) for v in graph.BV],
              'triangle_Q_is_block=False', 'G_neighbors_of_r_on_Q', available)
    print('\nOBSERVED_COUNTS', counts)
    print('SCOPE targeted configurations only; no all-graph or all-n enumeration; no Lean run.')


if __name__ == '__main__':
    run()

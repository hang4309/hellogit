"""Targeted configuration checks, not enumeration or a proof."""
from collections import deque
class Graph(dict):
    def add_nodes_from(self, vertices):
        for v in vertices:
            self.setdefault(v, set())

    def add_edges_from(self, edges):
        for a, b in edges:
            self.setdefault(a, set()).add(b)
            self.setdefault(b, set()).add(a)

    def has_edge(self, a, b):
        return b in self[a]

    def subgraph(self, vertices):
        vertices = set(vertices)
        q = Graph()
        q.add_nodes_from(vertices)
        q.add_edges_from((a, b) for a in vertices for b in self[a] if b in vertices)
        return q

    def degree(self, v):
        return len(self[v])


def connected_components(f):
    unseen = set(f)
    while unseen:
        todo = [next(iter(unseen))]
        component = set(todo)
        while todo:
            for v in f[todo.pop()]:
                if v not in component:
                    component.add(v)
                    todo.append(v)
        unseen -= component
        yield component


def biconnected_components(f):
    discovered, low, stack, result = {}, {}, [], []
    def visit(u, parent):
        discovered[u] = low[u] = len(discovered)
        for v in f[u]:
            if v == parent:
                continue
            if v not in discovered:
                stack.append((u, v))
                visit(v, u)
                low[u] = min(low[u], low[v])
                if low[v] >= discovered[u]:
                    block = set()
                    while True:
                        e = stack.pop()
                        block.update(e)
                        if e == (u, v):
                            break
                    result.append(block)
            elif discovered[v] < discovered[u]:
                stack.append((u, v))
                low[u] = min(low[u], discovered[v])
    for u in f:
        if u not in discovered:
            visit(u, None)
    return result


def is_bipartite(f):
    color = {}
    for component in connected_components(f):
        root = next(iter(component))
        color[root] = 0
        todo = [root]
        while todo:
            u = todo.pop()
            for v in f[u]:
                if v in color:
                    if color[v] == color[u]:
                        return False
                else:
                    color[v] = 1 - color[u]
                    todo.append(v)
    return True


def canon(c):
    i = c.index(min(c))
    c = tuple(c[i:] + c[:i])
    if len(c) == 2:
        c = tuple(sorted(c))
    return c


def norm(cycles, path):
    return tuple(sorted(canon(tuple(c)) for c in cycles)), tuple(path)


def rooted_blocks(f, path):
    blocks = tuple(sorted(tuple(sorted(b)) for b in biconnected_components(f)))
    t = Graph()
    t.add_nodes_from(('v', v) for v in f)
    for b in blocks:
        t.add_edges_from((('b', b), ('v', v)) for v in b)
    assert sum(map(len, t.values())) // 2 == len(t) - len(list(connected_components(t)))
    parent = {}
    for component in connected_components(f):
        root = path[0] if path and path[0] in component else min(component)
        node = ('v', root)
        parent[node] = None
        todo = deque([node])
        while todo:
            u = todo.popleft()
            for v in t[u]:
                if v == parent[u]:
                    continue
                assert v not in parent
                parent[v] = u
                todo.append(v)
    return blocks, parent


def direction(f, block):
    q = f.subgraph(block)
    assert len(block) % 2 and all(q.degree(v) == 2 for v in block)
    start = min(block)
    out = [start, min(q[start])]
    while len(out) < len(block):
        out.append(next(v for v in q[out[-1]] if v != out[-2]))
    assert f.has_edge(out[-1], out[0])
    return tuple(out)


def legal(f, config, negative):
    cycles, path = config
    flattened = [v for c in cycles for v in c] + list(path)
    assert sorted(flattened) == sorted(f)
    assert len(flattened) == len(set(flattened))
    for c in cycles:
        assert len(c) >= 2
        assert all(f.has_edge(a, b) for a, b in zip(c, c[1:] + c[:1]))
    assert all(not f.has_edge(a, b) for a, b in zip(path, path[1:]))
    covered = sum(map(len, cycles))
    assert covered > 0 and covered % 2 == int(negative)


def forward(f, config):
    legal(f, config, True)
    cycles, path = config
    blocks, parent = rooted_blocks(f, path)
    chosen = min((c for c in cycles if len(c) % 2), key=lambda c: tuple(sorted(c)))
    block = tuple(sorted(chosen))
    assert block in blocks
    q = direction(f, block)
    epsilon = 0 if chosen == q else 1
    assert epsilon == 0 or chosen == canon(tuple(reversed(q)))
    attachment = parent[('b', block)][1]
    candidates = sorted(set(block) - {attachment})[:2]
    assert len(candidates) == 2
    assert not path or all(not f.has_edge(v, path[0]) for v in candidates)
    v = candidates[epsilon]
    assert parent[('v', v)] == ('b', block)
    i = q.index(v)
    order = q[i + 1:] + q[:i]
    pairs = tuple(tuple(order[j:j + 2]) for j in range(0, len(order), 2))
    output = norm(tuple(c for c in cycles if c != chosen) + pairs, (v,) + path)
    legal(f, output, False)
    return output


def inverse(f, output):
    cycles, expanded = output
    v, path = expanded[0], expanded[1:]
    _, parent = rooted_blocks(f, path)
    block_node = parent[('v', v)]
    assert block_node and block_node[0] == 'b'
    block = block_node[1]
    q = direction(f, block)
    attachment = parent[block_node][1]
    candidates = sorted(set(block) - {attachment})[:2]
    epsilon = candidates.index(v)
    orientation = q if epsilon == 0 else canon(tuple(reversed(q)))
    i = q.index(v)
    order = q[i + 1:] + q[:i]
    pairs = {canon(tuple(order[j:j + 2])) for j in range(0, len(order), 2)}
    assert pairs <= set(cycles)
    return norm(tuple(c for c in cycles if c not in pairs) + (orientation,), path)


def case(name, n, edges, examples):
    f = Graph()
    f.add_nodes_from(range(n))
    f.add_edges_from(edges)
    for b in biconnected_components(f):
        q = f.subgraph(b)
        assert is_bipartite(q) or (len(b) % 2 and all(q.degree(v) == 2 for v in b))
    images = set()
    for cycles, path in examples:
        config = norm(cycles, path)
        output = forward(f, config)
        assert output not in images
        images.add(output)
        assert inverse(f, output) == config
    print(f'{name}: {len(examples)} selected configurations, valid outputs, distinct images, exact inverses')


tri = [(0, 1), (1, 2), (2, 0)]
case('butterfly_empty_path', 5, tri + [(0, 3), (3, 4), (4, 0)], [
    (((0, 1, 2), (3, 4)), ()),
    (((0, 2, 1), (3, 4)), ()),
    (((0, 3, 4), (1, 2)), ()),
    (((0, 4, 3), (1, 2)), ()),
])
case('endpoint_changes_root_attachment', 4, tri + [(2, 3)], [
    (((0, 1, 2),), (3,)), (((0, 2, 1),), (3,)),
])
case('endpoint_in_other_component', 4, tri, [
    (((0, 1, 2),), (3,)), (((0, 2, 1),), (3,)),
])
branched = tri + [(0, 3), (3, 4), (4, 0), (1, 5), (5, 6), (6, 1), (2, 7), (7, 8), (8, 2)]
case('all_triangle_vertices_have_branches_empty_path', 9, branched, [
    (((0, 1, 2), (3, 4), (5, 6), (7, 8)), ()),
    (((0, 2, 1), (3, 4), (5, 6), (7, 8)), ()),
])
case('all_triangle_vertices_have_branches_nonempty_path', 10, branched + [(1, 9)], [
    (((0, 1, 2), (3, 4), (5, 6), (7, 8)), (9,)),
    (((0, 2, 1), (3, 4), (5, 6), (7, 8)), (9,)),
])
case('arbitrary_bipartite_block_K23', 7, tri + [(a, b) for a in (2, 3) for b in (4, 5, 6)], [
    (((0, 1, 2), (3, 4)), (5, 6)),
    (((0, 2, 1), (3, 4)), (5, 6)),
])
print('TOTAL: 14 selected configurations; no whole-graph configuration enumeration.')

#!/usr/bin/env python3
"""Independent focused ROUND37 C5/repair checks on named actual F graphs.

This script imports no author diagnostic. It performs no graph-order sweep and
does not test or prove the arbitrary-n Narayanan conjecture. All arithmetic is
exact. The finite checks supplement the accompanying analytic audit.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
import json


def cyc(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def pair(p):
    return tuple(sorted(p))


def row(odds, evens, matching):
    return (tuple(sorted(cyc(c) for c in odds)),
            tuple(sorted(cyc(c) for c in evens)),
            tuple(sorted(pair(p) for p in matching)))


def target(v, odds, evens, matching):
    return (v,) + row(odds, evens, matching)


class Graph:
    def __init__(self):
        self.names = []
        self.adj = []

    def vertices(self, prefix, n):
        start = len(self.names)
        self.names.extend(f'{prefix}{i}' for i in range(n))
        self.adj.extend(set() for _ in range(n))
        return tuple(range(start, start + n))

    def add(self, a, b):
        assert a != b
        self.adj[a].add(b)
        self.adj[b].add(a)

    def edge(self, a, b):
        return b in self.adj[a]

    def cycle(self, c):
        for i, v in enumerate(c):
            self.add(v, c[(i + 1) % len(c)])

    def connected(self, vertices=None):
        verts = set(range(len(self.adj))) if vertices is None else set(vertices)
        if not verts:
            return False
        seen = {min(verts)}
        todo = list(seen)
        while todo:
            v = todo.pop()
            for w in (self.adj[v] & verts) - seen:
                seen.add(w)
                todo.append(w)
        return seen == verts


def phi(evens):
    return sum((Q(len(c), 2 * (len(c) - 1)) for c in evens), Q())


def channel_data(g, s):
    odds, evens, matching = s
    endpoints = {x for p in matching for x in p}
    out = {}
    for c in odds:
        # These are complement G edges, not F cross edges.
        r_G = sum(1 for x in c for y in endpoints if not g.edge(x, y))
        e_F = sum(1 for x in c for y in endpoints if g.edge(x, y))
        assert r_G + e_F == 2 * len(matching) * len(c)
        A = phi(evens) + Q(len(c) + 1, 2 * len(c))
        out[c] = dict(r_G=r_G, e_F=e_F, A=A,
                      K=max(Q(), Q(len(matching)) - Q(r_G, len(c))) / A)
    return out


def qualification(g, s):
    return sum((d['K'] for d in channel_data(g, s).values()), Q())


def validate_row(g, s):
    odds, evens, matching = s
    parts = list(odds) + list(evens) + list(matching)
    flat = [v for c in parts for v in c]
    assert len(flat) == len(set(flat)) == len(g.adj)
    assert set(flat) == set(range(len(g.adj)))
    assert len(odds) >= 5 and len(odds) % 2 == 1
    for c in odds:
        assert len(c) >= 3 and len(c) % 2 == 1
        assert all(g.edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
    for c in evens:
        assert len(c) >= 4 and len(c) % 2 == 0
        assert all(g.edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c)))
    assert all(g.edge(*p) for p in matching)


def operations(g, s):
    odds, evens, matching = s
    out = {}
    for c in odds:
        L = len(c)
        w = Q(1, 4 * L) / (phi(evens) + Q(L + 1, 2 * L))
        other = tuple(o for o in odds if o != c)
        for i, v in enumerate(c):
            path = tuple(c[(i + j) % L] for j in range(1, L))
            for p in matching:
                rest = tuple(q for q in matching if q != p)
                for a, b in (p, p[::-1]):
                    if g.edge(path[-1], a) and g.edge(b, path[0]):
                        R = path + (a, b)
                        for directed in (R, tuple(reversed(R))):
                            t = target(v, other, evens + (directed,), rest)
                            assert t not in out, 'same actual source-target edge twice'
                            out[t] = dict(w=w, C=c, p=p, R=cyc(directed))
    return out


def induced_actual_cycle(g, c):
    V = set(c)
    return (len(c) >= 3 and len(V) == len(c)
            and all(g.adj[v] & V == {c[(i - 1) % len(c)], c[(i + 1) % len(c)]}
                    for i, v in enumerate(c)))


def collision(g, t, rank=None):
    """Literal R27 path, alternating matching, endpoints, source, selector test."""
    v, odds, evens, matching = t
    if len(matching) < 2 or not g.connected():
        return False
    P = {x for p in matching for x in p}
    deg = {x: len(g.adj[x] & P) for x in P}
    ends = sorted(x for x in P if deg[x] == 1)
    if len(ends) != 2 or any(deg[x] != 2 for x in P - set(ends)):
        return False
    path = [ends[0]]
    prev = None
    while True:
        nxt = (g.adj[path[-1]] & P) - ({prev} if prev is not None else set())
        if not nxt:
            break
        if len(nxt) != 1:
            return False
        u = next(iter(nxt))
        if u in path:
            return False
        prev = path[-1]
        path.append(u)
    if set(path) != P or path[-1] != ends[1]:
        return False
    alternating = {pair(path[j:j + 2]) for j in range(0, len(path), 2)}
    if alternating != set(matching) or g.adj[v] & P != set(ends):
        return False
    if len(odds) < 4 or len(odds) % 2:
        return False
    if not all(len(c) >= 5 and len(c) % 2 and induced_actual_cycle(g, c) for c in odds):
        return False
    key = (lambda xs: tuple(sorted(xs))) if rank is None else (lambda xs: tuple(sorted(rank[x] for x in xs)))
    return key(P | {v}) == min([key(P | {v})] + [key(c) for c in odds])


def inverses(g, t, validate=False):
    v, odds, evens, matching = t
    result = {}
    for R in evens:
        q = len(R)
        retained = tuple(E for E in evens if E != R)
        for i in range(q):
            p = pair((R[i], R[(i + 1) % q]))
            remainder = tuple(R[(i + j) % q] for j in range(2, q))
            if not (g.edge(v, remainder[0]) and g.edge(v, remainder[-1])):
                continue
            C = (v,) + remainder
            for oriented in (C, C[::-1]):
                s = row(odds + (oriented,), retained, matching + (p,))
                assert s not in result
                w = Q(1, 4 * (q - 1)) / phi(evens)
                if validate:
                    validate_row(g, s)
                    assert operations(g, s)[t]['w'] == w
                result[s] = dict(K=qualification(g, s), w=w, R=R, p=p,
                                 consumed_C=cyc(oriented), channels=channel_data(g, s))
    return result


def directions(odds, evens, mode='all'):
    cycles = list(odds) + list(evens)
    bits = product((0, 1), repeat=len(cycles)) if mode == 'all' else [tuple(0 for _ in cycles), tuple(1 for _ in cycles)]
    for choices in bits:
        oriented = [c if b == 0 else c[::-1] for c, b in zip(cycles, choices)]
        yield oriented[:len(odds)], oriented[len(odds):]


def vh(g, C, matching):
    V = H = 0
    for a, b in matching:
        vp = hp = 0
        for i in range(len(C)):
            x, y = C[(i - 1) % len(C)], C[(i + 1) % len(C)]
            for aa, bb in ((a, b), (b, a)):
                vp += int(g.edge(x, aa) and g.edge(y, bb))
                hp += int(not g.edge(x, aa) and not g.edge(y, bb))
        eF = sum(g.edge(x, z) for x in C for z in (a, b))
        assert vp - hp == 2 * (eF - len(C))
        V += vp
        H += hp
    return V, H


def make_c5(e, dense=False, spectator_lengths=(5, 5, 5, 5), extra_chords=False):
    g = Graph()
    C = g.vertices('C', 5)
    p = g.vertices('p', 2)
    m = 3 * e - (3 if dense else 1)
    D = g.vertices('D', 2 * m - 2)
    E = [g.vertices(f'E{j}_', 6) for j in range(e)]
    S = [g.vertices(f'S{j}_', L) for j, L in enumerate(spectator_lengths)]
    g.cycle(C)
    g.add(*p)
    for x, y in zip(D, D[1:]):
        g.add(x, y)
    v, c1, c2, c3, c4 = C
    for endpoint in (D[0], D[-1]):
        g.add(v, endpoint)
    for c in (c1, c2, c3):
        for x in p + D:
            g.add(c, x)
    for x in p:
        g.add(c4, x)
    if dense:
        for x in (c2, c3) + p:
            g.add(v, x)
    if extra_chords:
        for i in range(5):
            for j in range(i + 1, 5):
                g.add(C[i], C[j])
    for c in E + S:
        g.cycle(c)
        g.add(v, c[0])
    M = (p,) + tuple(D[j:j + 2] for j in range(0, len(D), 2))
    return g, C, p, D, tuple(E), tuple(S), M


def check_c5(name, e, dense=False, lengths=(5, 5, 5, 5), chords=False, mode='all'):
    g, C, p, D, E, S, M = make_c5(e, dense, lengths, chords)
    m = len(M)
    assert g.connected()
    assert len(g.adj) == 5 + 2 * m + 6 * e + sum(lengths)
    assert induced_actual_cycle(g, C) == (not dense and not chords)
    # Ambient matching triangles are present even in the induced-C5 variant.
    assert g.edge(C[1], p[0]) and g.edge(C[1], p[1]) and g.edge(*p)
    expected_D = 4 * m + (24 if dense else 16)
    expected_roots = [4, 8 if dense else 4, 4 * m, 4, 8 if dense else 4]
    expected_r = 4 * m - (6 if dense else 4)
    expected_w = Q(1, 12 * (e + 1))
    pool_groups = {}
    rows_checked = inverse_checks = 0
    observed_K_by_block = defaultdict(set)
    qualified_loads = set()
    for odds, evens in directions((C,) + S, E, mode):
        s = row(odds, evens, M)
        validate_row(g, s)
        K = qualification(g, s)
        assert K == 1
        c = next(o for o in s[0] if set(o) == set(C))
        cd = channel_data(g, s)
        assert cd[c]['r_G'] == expected_r
        assert cd[c]['A'] == Q(3 * (e + 1), 5)
        assert all(d['K'] == 0 for other, d in cd.items() if other != c)
        ops = operations(g, s)
        assert len(ops) == expected_D
        assert sum(d['w'] for d in ops.values()) == 1
        assert set(d['w'] for d in ops.values()) == {expected_w}
        assert [sum(t[0] == x for t in ops) for x in C] == expected_roots
        assert all(set(d['C']) == set(C) for d in ops.values())
        V, H = vh(g, c, M)
        assert H == 0 and 2 * V == len(ops)
        hits = {t: d for t, d in ops.items() if collision(g, t)}
        assert len(hits) == 4 and {t[0] for t in hits} == {C[0]}
        assert all(d['p'] == pair(p) for d in hits.values())
        assert sum(d['w'] for d in hits.values()) == Q(1, 3 * (e + 1))
        assert not [t for t in ops if t[0] == C[0] and t not in hits]
        assert 1 - Q(2, 2 * m - 1) * sum(d['w'] for d in hits.values()) < 1
        for t, d in hits.items():
            U = (C[0],) + D
            group = (tuple(sorted(U)), t[1], t[2])
            pool_groups[group] = tuple(U)
            inv = inverses(g, t, validate=True)
            inverse_checks += len(inv)
            qualified = {ss: x for ss, x in inv.items() if x['K'] >= 1}
            if not chords:
                assert len(inv) == (12 if dense else 4)
                assert len(qualified) == 2
                load = sum(x['w'] for x in qualified.values())
                assert load == 2 * expected_w
                qualified_loads.add(load)
                for ss, x in inv.items():
                    assert set(x['R']) == set(C[1:] + p)
                    cc = x['consumed_C']
                    numerator = 5 * m - x['channels'][cc]['r_G']
                    observed_K_by_block[tuple(sorted(g.names[z] for z in x['p']))].add(numerator)
                    assert x['K'] == max(Q(), Q(numerator, 3 * (e + 1)))
                assert all(set(ss[0][-1]) != set() for ss in qualified)
        rows_checked += 1
    other_root_targets = 0
    root_loads = defaultdict(set)
    for (Usorted, odds, evens), U in pool_groups.items():
        for i, root in enumerate(U):
            remaining = tuple(U[(i + j) % len(U)] for j in range(1, len(U)))
            matching = tuple(remaining[j:j + 2] for j in range(0, len(remaining), 2))
            t = target(root, odds, evens, matching)
            assert collision(g, t)
            inv = inverses(g, t)
            if root != C[0] and not chords:
                assert not inv
                other_root_targets += 1
            root_loads['v' if root == C[0] else 'other_U_roots'].add(sum(x['w'] for x in inv.values() if x['K'] >= 1))
    if not chords:
        expected_numerators = ({('C1', 'C2'): 7 - 3 * m, ('C2', 'C3'): 8 - 3 * m,
                                ('C3', 'C4'): 5 - m, ('C4', 'p0'): m + 4,
                                ('C4', 'p1'): m + 4, ('p0', 'p1'): m + 6,
                                ('C1', 'p0'): 6 - m, ('C1', 'p1'): 6 - m}
                               if dense else {('C2', 'C3'): 6 - 3 * m, ('p0', 'p1'): m + 4})
        assert dict(observed_K_by_block) == {k: {v} for k, v in expected_numerators.items()}
    # A real selector mutation leaves K/W but removes the claimed collision.
    s0 = row((C,) + S, E, M)
    ops0 = operations(g, s0)
    first_hit = next(t for t in ops0 if collision(g, t))
    first_spectator = S[0][0]
    rank = {x: x + 1 for x in range(len(g.adj))}
    rank[first_spectator] = 0
    assert not collision(g, first_hit, rank=rank)
    # A chord in the recovered U is an actual-F negative control.
    g.add(D[0], D[3])
    assert qualification(g, s0) == 1
    assert sum(d['w'] for d in operations(g, s0).values()) == 1
    assert not collision(g, first_hit)
    return dict(name=name, e=e, m=m, n=len(g.adj), mode=mode,
                full_actual_rows_checked=rows_checked, all_source_channels_checked=True,
                K='1', W='1', G_cross_edges_r_C=expected_r, directed_degree=expected_D,
                actual_outputs_by_root=expected_roots, main_channel_H_GG=0,
                collision_edges_per_row=4, collision_mass=str(4 * expected_w),
                same_root_outside_edges=0, actual_new_groups_checked=len(pool_groups),
                other_U_root_targets_with_zero_formal_inverses=other_root_targets,
                inverse_roundtrips_checked=inverse_checks,
                qualified_loads_at_v=sorted(map(str, qualified_loads)),
                root_loads={k: sorted(map(str, v)) for k, v in root_loads.items()},
                inverse_raw_numerators_by_block={'/'.join(k): sorted(v) for k, v in observed_K_by_block.items()},
                negative_controls=['spectator-first selector removes collision', 'U chord removes collision with K/W unchanged'])


def make_repair(name):
    g = Graph()
    D = g.vertices('M', 8)
    M = tuple(D[i:i + 2] for i in range(0, 8, 2))
    if name == 'd2_two_collision_pairs':
        for i, j in ((0, 1), (1, 2), (2, 3), (3, 6), (1, 4), (4, 5), (5, 6), (6, 7)):
            g.add(D[i], D[j])
        endpoints = (D[0], D[7])
        p = M[1]
    else:
        for a, b in zip(D[:6], D[1:6]):
            g.add(a, b)
        g.add(D[6], D[7])
        endpoints = (D[0], D[5])
        p = M[-1]
    specs = ([[(0, 2)], [(0, 3)], [(0, 4)], [(0, 2)], [(0, 4)]]
             if name == 'five_collision_channels' else
             [[(0, 2), (2, 3), (4, 4)]] if name == 'three_roots_one_C9' else
             [[(0, 3 if name == 'd3_type0_exit' else 4 if name == 'd4_type1_exit' else 2)]])
    L = 9 if name == 'three_roots_one_C9' else 3 if name == 'd2_two_collision_pairs' else 5
    cycles = []
    for j, lows in enumerate(specs):
        C = g.vertices(f'C{j}_', L)
        g.cycle(C)
        lowmap = dict(lows)
        for i, v in enumerate(C):
            neighbors = endpoints + p[:lowmap[i] - 2] if i in lowmap else D
            for w in neighbors:
                g.add(v, w)
        if name == 'chorded_shared_single_cap':
            g.add(C[0], C[2])
        cycles.append(C)
    while len(cycles) < 5:
        S = g.vertices(f'S{len(cycles)}_', 5)
        g.cycle(S)
        g.add(cycles[0][0], S[0])
        cycles.append(S)
    E = g.vertices('E_', 6)
    g.cycle(E)
    g.add(cycles[0][0], E[0])
    return g, tuple(cycles), (E,), M


def cap_for(g, t, R, p):
    q = len(R)
    eps = [int(g.edge(t[0], r)) for r in R]
    usable = {j for j in range(q) if eps[(j - 1) % q] and eps[(j + 2) % q]}
    claims = defaultdict(set)
    for j in usable:
        if not eps[j]:
            claims[(j + 1) % q].add(j)
        if not eps[(j + 1) % q]:
            claims[(j - 1) % q].add(j)
    assert all(k not in usable and 1 <= len(js) <= 2 for k, js in claims.items())
    j = next(j for j in range(q) if pair((R[j], R[(j + 1) % q])) == p)
    assert j in usable
    relative = sum((Q(1, len(js)) for js in claims.values() if j in js), Q())
    w = Q(1, 4 * (q - 1)) / phi(t[2])
    assert 2 * len(usable) * w + sum(2 * w for _ in claims) <= 2 * q * w
    return relative * w, ''.join(map(str, eps)), relative


def check_repair(name):
    g, cycles, evens, M = make_repair(name)
    assert g.connected()
    added = defaultdict(dict)
    rows_checked = 0
    max_inc_over_w = Q()
    cap_ratios = set()
    roots_per_row = set()
    channels_per_row = set()
    observed_dc = set()
    for odds, E in directions(cycles, evens):
        s = row(odds, E, M)
        validate_row(g, s)
        assert qualification(g, s) >= 1
        ops = operations(g, s)
        W = sum(d['w'] for d in ops.values())
        assert W >= 1
        groups = defaultdict(list)
        for t, d in ops.items():
            if collision(g, t):
                groups[(d['C'], t[0])].append(t)
        assert groups
        h = Q(2, 2 * len(M) - 1)
        total_loss = total_added = Q()
        roots_per_row.add(len(groups))
        channels_per_row.add(len({C for C, _ in groups}))
        for (C, v), hits in groups.items():
            j = C.index(v)
            x, y = C[(j - 1) % len(C)], C[(j + 1) % len(C)]
            ends = {z for p in M for z in p}
            assert g.adj[x] & ends == ends == g.adj[y] & ends
            types = {pair(p): len(g.adj[v] & set(p)) for p in M}
            d = sum(types.values())
            pairs_hit = {ops[t]['p'] for t in hits}
            c = len(pairs_hit)
            observed_dc.add((d, c))
            if d == 2:
                assert Counter(types.values()) == Counter({0: len(M) - 2, 1: 2})
                assert c <= 2
                chosen = [p for p, kind in types.items() if kind == 1]
            elif d == 3:
                assert Counter(types.values()) == Counter({0: len(M) - 3, 1: 3})
                assert c <= 3
                chosen = [min(p for p, kind in types.items() if kind == 0)]
            else:
                assert d == 4
                assert Counter(types.values()) == Counter({0: len(M) - 3, 1: 2, 2: 1})
                assert c == 1
                chosen = [min(p for p, kind in types.items() if kind == 1)]
            loss = sum(h * ops[t]['w'] / W for t in hits)
            w = ops[hits[0]]['w']
            assert loss <= 4 * c * h * w / W
            escapes = [t for t, dd in ops.items() if dd['C'] == C and t[0] == v and dd['p'] in chosen]
            assert len(escapes) == (8 if d == 2 else 4)
            assert all(not collision(g, t) for t in escapes)
            increment = loss / len(escapes)
            for t in escapes:
                dd = ops[t]
                cap, word, rel = cap_for(g, t, dd['R'], dd['p'])
                assert increment <= cap
                assert s not in added[t], 'same actual row-edge counted twice'
                added[t][s] = increment
                total_added += increment
                max_inc_over_w = max(max_inc_over_w, increment / w)
                cap_ratios.add(rel)
                if d == 3:
                    assert rel == 2
                else:
                    assert rel >= Q(1, 2)
                if induced_actual_cycle(g, C) and len(C) >= 5 and d != 3:
                    assert rel == 1
            total_loss += loss
        assert 1 - total_loss + total_added == 1
        rows_checked += 1
    max_column_load = Q()
    inverse_count = 0
    for t, claims in added.items():
        inv = inverses(g, t)
        assert set(claims) <= set(inv)
        assert not collision(g, t)
        # Keep every qualified raw baseline, including inverses through all
        # retained even cycles and sources outside the chosen sample rows.
        baseline = sum(x['w'] for x in inv.values() if x['K'] >= 1)
        load = baseline + sum(claims.values())
        assert load <= 1
        max_column_load = max(max_column_load, load)
        inverse_count += len(inv)
        for s, inc in claims.items():
            x = inv[s]
            cap, _, _ = cap_for(g, t, x['R'], x['p'])
            assert inc <= cap
    if name == 'chorded_shared_single_cap':
        assert Q(1, 2) in cap_ratios
    if name == 'd2_two_collision_pairs':
        assert observed_dc == {(2, 2)}
    if name == 'five_collision_channels':
        assert channels_per_row == {5}
    if name == 'three_roots_one_C9':
        assert roots_per_row == {3} and channels_per_row == {1}
    return dict(name=name, n=len(g.adj), m=len(M), full_actual_rows_checked=rows_checked,
                collision_channel_root_counts=sorted(roots_per_row), collision_channels=sorted(channels_per_row),
                degree_collision_pair_counts=sorted(observed_dc),
                actual_escape_targets=len(added), full_inverse_identities_at_escapes=inverse_count,
                cap_per_old_direction_over_w=sorted(map(str, cap_ratios)),
                maximum_assigned_increment_over_w=str(max_inc_over_w),
                maximum_complete_raw_I_baseline_plus_sample_increments=str(max_column_load),
                source_mass_after_whole_row_normalization_and_repair='1')


def check_words():
    out = []
    for q in (6, 8, 10, 14):
        counts = set()
        for a, b in product((0, 1), repeat=2):
            eps = [1] + [0] * (q - 4) + [1, a, b]
            usable = [j for j in range(q) if eps[(j - 1) % q] and eps[(j + 2) % q]]
            assert len(usable) == (2 if q == 6 else 1)
            # Construct a real cycle-plus-root graph for the word, rather than
            # relying on a shortest-distance reinterpretation.
            g = Graph()
            R = g.vertices('R', q)
            v = g.vertices('v', 1)[0]
            g.cycle(R)
            for j in range(q):
                if eps[j]:
                    g.add(v, R[j])
            p = (R[-2], R[-1])
            C = (v,) + R[:-2]
            assert induced_actual_cycle(g, C)
            for RR in (R, R[::-1]):
                count = sum(g.edge(v, RR[(j - 1) % q]) and g.edge(v, RR[(j + 2) % q]) for j in range(q))
                assert count == len(usable)
            counts.add(len(usable))
        out.append(dict(q=q, endpoint_words_checked=4, both_directions=True,
                        structural_borrowed_blocks=sorted(counts)))
    return out


def main():
    named = [check_c5('induced_e2_all_directions', 2),
             check_c5('dense_e3_all_directions', 3, dense=True),
             check_c5('induced_e4_mixed_spectator_lengths', 4, lengths=(5, 7, 9, 11), mode='two'),
             check_c5('dense_e5_mixed_spectator_lengths', 5, dense=True, lengths=(5, 7, 9, 11), mode='two'),
             check_c5('all_C5_chords_added_e2', 2, chords=True)]
    repairs = [check_repair(name) for name in
               ('d2_two_collision_pairs', 'd3_type0_exit', 'd4_type1_exit',
                'chorded_shared_single_cap', 'five_collision_channels', 'three_roots_one_C9')]
    print(json.dumps(dict(status='all named finite exact checks passed',
                          independent_implementation=True, graph_order_sweep=False,
                          finite_C5_actual_F_checks=named, finite_rootwise_repair_actual_F_checks=repairs,
                          finite_actual_word_checks=check_words(),
                          analytic_infinite_claims_require_separate_proof=True,
                          main_manuscript_checked=False, Lean_Lake_CI_run=False), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

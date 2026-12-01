#!/usr/bin/env python3
"""Independent targeted review; fixed constructions only, no graph-order search."""
from itertools import combinations, permutations, product
from math import factorial
from collections import deque
import hashlib
from pathlib import Path

ROOT = Path('/workspace/scratch/3db789d8a59e')
EXPECTED = {
    'round2_encoding/K4_BLOCK_CERTIFICATE.md': 'be517e9a051fe75602c5b4a9628940753c1f82779822fa218e6996e856d8147c',
    'round2_switching/LOCAL_SWITCHING_REPORT.md': 'b08be0bc6a270201dab28070a068099c9399d15148f85b8aacaada9ff69408ae',
    'round2_cactus/CACTUS_BLOCK_INJECTION.md': 'ae463c30741fa49f427baeae58511419ffd51591ebc3c64eac58957e5e3ea563',
}

def edge(a, b):
    return frozenset((a, b))

def graph(n, cliques, extra=()):
    return (set(range(n)), set(edge(a, b) for C in cliques for a, b in combinations(C, 2)) | set(edge(*e) for e in extra))

def cyc(c):
    c = tuple(c)
    k = c.index(min(c))
    return c[k:] + c[:k]

def family(C):
    return tuple(sorted(cyc(c) for c in C))

def covered(C):
    return set(v for c in C for v in c)

def direction(c):
    c = cyc(c)
    return int(c[1] > c[-1])

def oriented_triangle(S, eps):
    a, b, c = sorted(S)
    return (a, b, c) if eps == 0 else (a, c, b)

def path_ok(E, P):
    return all(edge(a, b) not in E for a, b in zip(P, P[1:]))

def config_ok(V, E, C, P):
    flat = tuple(v for c in C for v in c) + tuple(P)
    assert len(flat) == len(V) and set(flat) == V and len(set(flat)) == len(flat)
    assert all(len(c) >= 2 and all(edge(a, b) in E for a, b in zip(c, c[1:] + c[:1])) for c in C)
    assert path_ok(E, P)

def derangements(S):
    S = tuple(sorted(S))
    return sum(all(a != b for a, b in zip(S, p)) for p in permutations(S))

def slot_counts(A, E, sigma):
    eligible = []
    for i in range(len(sigma) + 1):
        neighbors = sigma[max(0, i - 1):min(len(sigma), i + 1)]
        eligible.append(set(v for v in A if all(edge(v, x) not in E for x in neighbors)))
    mandatory = set(i for i in range(1, len(sigma)) if edge(sigma[i-1], sigma[i]) in E)
    R = []
    for j in range(len(A) + 1):
        count, paths = 0, set()
        for slots in combinations(range(len(eligible)), j):
            if not mandatory <= set(slots):
                continue
            for vs in permutations(sorted(A), j):
                if all(v in eligible[i] for i, v in zip(slots, vs)):
                    place = dict(zip(slots, vs))
                    P = tuple(z for i in range(len(sigma) + 1) for z in ((place[i],) if i in place else ()) + (sigma[i:i+1]))
                    assert path_ok(E, P)
                    assert P not in paths, ('double-counted endpoint/slot', P)
                    paths.add(P)
                    count += 1
        R.append(count)
    return R, mandatory

def direct_group(V, E, B, D, sigma):
    """Count raw paths by full permutations, independently of the slot formula."""
    A = sorted(set(B) - covered(D))
    T = V - set(B) - covered(D)
    assert set(sigma) == T and len(sigma) == len(T)
    for c in D:
        assert not set(c) <= set(B)
    local_even = local_odd = residual_positive = empty_cycle = 0
    by_path_vertices = [0] * (len(A) + 1)
    for k in range(len(A) + 1):
        for S in combinations(A, k):
            remaining = sorted(T | (set(A) - set(S)))
            pc = sum(tuple(v for v in P if v in T) == sigma and path_ok(E, P) for P in permutations(remaining))
            by_path_vertices[len(A) - k] += pc
            ways = pc * derangements(S)
            if k >= 2:
                if (k + len(covered(D))) % 2 == 0:
                    local_even += ways
                else:
                    local_odd += ways
            elif k == 0:
                if D:
                    assert len(covered(D)) % 2 == 0
                    residual_positive += ways
                else:
                    empty_cycle += ways
    return A, by_path_vertices, local_even, local_odd, residual_positive, empty_cycle

def biconnected(V, E):
    adj = {v: set() for v in V}
    for a, b in (tuple(e) for e in E):
        adj[a].add(b)
        adj[b].add(a)
    disc, low, stack, blocks = {}, {}, [], []
    def dfs(v, parent):
        disc[v] = low[v] = len(disc)
        for w in sorted(adj[v]):
            if w not in disc:
                stack.append((v, w))
                dfs(w, v)
                low[v] = min(low[v], low[w])
                if low[w] >= disc[v]:
                    B = set()
                    while True:
                        e = stack.pop()
                        B.update(e)
                        if e == (v, w):
                            break
                    blocks.append(frozenset(B))
            elif w != parent and disc[w] < disc[v]:
                stack.append((v, w))
                low[v] = min(low[v], disc[w])
    for v in sorted(V):
        if v not in disc:
            dfs(v, None)
    return sorted(blocks, key=lambda x: tuple(sorted(x)))

def parents(V, E, P):
    blocks = biconnected(V, E)
    adj = {('v', v): [] for v in V}
    for i, B in enumerate(blocks):
        adj[('b', i)] = [('v', v) for v in B]
        for v in B:
            adj[('v', v)].append(('b', i))
    roots = ([P[0]] if P else []) + sorted(V)
    par = {}
    for v in roots:
        r = ('v', v)
        if r in par:
            continue
        par[r] = None
        todo = deque([r])
        while todo:
            x = todo.popleft()
            for y in adj[x]:
                if y not in par:
                    par[y] = x
                    todo.append(y)
    return blocks, par

def release(V, E, C, P, Q):
    config_ok(V, E, C, P)
    assert len(covered(C)) % 2 == 1
    blocks, par = parents(V, E, P)
    matches = [i for i, B in enumerate(blocks) if set(Q) <= B]
    assert len(matches) == 1
    i = matches[0]
    assert not P or P[0] not in blocks[i]
    a = par[('b', i)][1]
    candidates = sorted(set(Q) - {a})[:2]
    v = candidates[direction(Q)]
    new = family([c for c in C if c != Q] + [tuple(sorted(set(Q) - {v}))])
    out = new, (v,) + tuple(P)
    config_ok(V, E, *out)
    assert len(covered(new)) > 0 and len(covered(new)) % 2 == 0
    return out

def reverse_release(V, E, C, P):
    v, tail = P[0], P[1:]
    blocks, par = parents(V, E, tail)
    typ, i = par[('v', v)]
    assert typ == 'b'
    B = blocks[i]
    candidates = [c for c in C if len(c) == 2 and set(c) <= B]
    assert len(candidates) == 1
    e = candidates[0]
    S = set(e) | {v}
    a = par[('b', i)][1]
    eps = sorted(S - {a})[:2].index(v)
    Q = oriented_triangle(S, eps)
    return (family([c for c in C if c != e] + [Q]), tail), Q, B

def even_covers(B):
    B = tuple(sorted(B))
    results = set()
    for p in permutations(B):
        if any(a == b for a, b in zip(B, p)):
            continue
        f, done, C = dict(zip(B, p)), set(), []
        for v in B:
            if v in done:
                continue
            c, w = [], v
            while w not in done:
                done.add(w)
                c.append(w)
                w = f[w]
            C.append(c)
        results.add(family(C))
    return sorted(results)

def known_block_encode(B, a, r, eps):
    if r != a:
        answers = []
        for D in even_covers(B):
            if len(D) == 1:
                c = D[0]
                if c[(c.index(a) + 2) % 4] == r and direction(c) == eps:
                    answers.append(D)
        assert len(answers) == 1
        return answers[0]
    b, c, d = sorted(set(B) - {a})
    return family(((a, b), (c, d))) if eps == 0 else family(((a, c), (b, d)))

def main():
    for path, expected in EXPECTED.items():
        observed = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        assert observed == expected
        print('HASH', path, observed)
    K4, K3 = tuple(range(4)), tuple(range(3))
    groups = [
        ('K4_empty_word', graph(4, [K4]), K4, (), ()),
        ('K4_one_outside_vertex_two_endpoints', graph(5, [K4]), K4, (), (4,)),
        ('K4_one_mandatory_gap', graph(6, [K4], [(0,4),(4,5)]), K4, (), (4,5)),
        ('K4_two_mandatory_gaps', graph(7, [K4], [(0,4),(4,5),(5,6)]), K4, (), (4,5,6)),
        ('K4_no_mandatory_three_different_exclusions', graph(7, [K4], [(0,4),(1,5),(2,6)]), K4, (), (4,5,6)),
        ('K4_D_covers_cut_vertex_t3_empty_word', graph(5, [K4], [(0,4)]), K4, ((0,4),), ()),
        ('K4_D_covers_cut_vertex_t3_one_outside', graph(6, [K4], [(0,4),(1,5)]), K4, ((0,4),), (5,)),
        ('K4_D_covers_two_cuts_t2', graph(6, [K4], [(0,4),(1,5)]), K4, ((0,4),(1,5)), ()),
        ('K4_D_covers_three_cuts_t1', graph(7, [K4], [(0,4),(1,5),(2,6)]), K4, ((0,4),(1,5),(2,6)), ()),
        ('K4_D_covers_all_cuts_t0', graph(8, [K4], [(0,4),(1,5),(2,6),(3,7)]), K4, ((0,4),(1,5),(2,6),(3,7)), ()),
        ('K4_external_C4_covers_cut', graph(8, [K4], [(0,4),(4,5),(5,6),(6,0),(1,7)]), K4, ((0,4,5,6),), (7,)),
        ('K3_one_mandatory_gap', graph(5, [K3], [(0,3),(3,4)]), K3, (), (3,4)),
    ]
    for label, (V,E), B, D, sigma in groups:
        A, pathcounts, pos, neg, residual, empty = direct_group(V,E,B,D,sigma)
        R, mandatory = slot_counts(A,E,sigma)
        assert R == pathcounts, (label, R, pathcounts)
        t = len(A)
        formula = sum((-1)**(t-j) * derangements(range(t-j)) * R[j] for j in range(max(0,t-1)))
        assert formula == pos - neg and formula >= 0
        print('GROUP', label, 't=', t, 'mandatory=', sorted(mandatory), 'R=', R, 'local_pos=', pos, 'local_neg=', neg, 'L=', formula, 'discarded_positive=', residual, 'empty_cycle_terms=', empty)

    # An exact out-of-scope negative group, not an inequality counterexample.
    V,E = graph(7, [K4, (3,4,5,6)])
    pos = neg = 0
    for k in range(2,5):
        for S in combinations(K4,k):
            P = tuple(set(K4) - set(S))
            if path_ok(E,P):
                count = derangements(S)
                if (k+3)%2: neg += count
                else: pos += count
    assert (pos,neg) == (8,9)
    print('ODD_OUTSIDE_GROUP', 'positive=', pos, 'negative=', neg, 'signed=', pos-neg)

    B = set(K4)
    all_codes = even_covers(B)
    assert len(all_codes) == 9
    for a in sorted(B):
        codes = [known_block_encode(B,a,r,eps) for r in sorted(B) for eps in (0,1)]
        assert len(set(codes)) == 8
        for r, eps in product(sorted(B), (0,1)):
            D = known_block_encode(B,a,r,eps)
            if len(D) == 1:
                c = D[0]
                recovered = c[(c.index(a)+2)%4], direction(c)
            else:
                recovered = a, [known_block_encode(B,a,a,e) for e in (0,1)].index(D)
            assert recovered == (r,eps)
        print('KNOWN_BLOCK_8_TO_9', 'reference=',a, 'unique=',len(set(codes)), 'unused=',set(all_codes)-set(codes))

    # All nine exact collisions, using the fixed seven-vertex construction.
    V,E = graph(7, [K4,(4,5,6)], [(3,4)])
    B_in = family(((1,2,3),(4,6))), (0,5)
    config_ok(V,E,*B_in)
    assert len(covered(B_in[0])) == 5
    for index, D in enumerate(all_codes,1):
        A = family(list(D)+[(4,5,6)]), ()
        Y = release(V,E,*A,(4,5,6))
        candidate = family(list(D)+[(4,6)]), (5,)
        assert Y == candidate and A != B_in
        recovered,Q,block = reverse_release(V,E,*Y)
        assert recovered == A and Q == (4,5,6) and block == frozenset((4,5,6))
        print('NINE_CODE_COLLISION',index,'D=',D,'Y=',Y)
    prescribed = known_block_encode(B,3,0,0)
    assert prescribed == family(((0,1,3,2),))
    print('SPECIFIC_8_CODE_COLLISION',prescribed)

    # K4 release: fourth block vertex already covered in an external block;
    # same input permits selection of either of two triangles in different K4s.
    V,E = graph(11, [(0,1,2,3),(3,4,5,6),(8,9,10)], [(3,7)])
    outputs = set()
    for Q0, Q1 in product((oriented_triangle((0,1,2),e) for e in (0,1)), (oriented_triangle((4,5,6),e) for e in (0,1))):
        C, P = family((Q0,Q1,(3,7),(8,9,10))), ()
        for Q in (Q0,Q1):
            Y = release(V,E,C,P,Q)
            recovered, oldQ, block = reverse_release(V,E,*Y)
            assert recovered == (C,P) and oldQ == Q and len(block) == 4
            assert Y not in outputs
            outputs.add(Y)
            print('K4_RELEASE_FOURTH_EXTERNALLY_COVERED','Q=',Q,'released=',Y[1][0],'recovered_block=',sorted(block))
    assert len(outputs) == 8

    # A released vertex may itself be a cut vertex with child blocks.
    V,E = graph(9,[K4,(1,4,5),(2,6,7)],[(3,8)])
    for eps in (0,1):
        Q=oriented_triangle((0,1,2),eps)
        C,P=family((Q,(4,5),(6,7),(3,8))),()
        Y=release(V,E,C,P,Q)
        recovered,oldQ,block=reverse_release(V,E,*Y)
        assert recovered==(C,P) and oldQ==Q and block==frozenset(K4)
        assert Y[1][0] in (1,2)
        print('K4_RELEASE_CUT_VERTEX','orientation=',eps,'released=',Y[1][0],'recovered_block=',sorted(block))

    # Same component, outside-first path, and parent attachment not in Q.
    V,E=graph(6,[K4],[(3,4)])
    for eps in (0,1):
        Q=oriented_triangle((0,1,2),eps)
        C,P=family((Q,)),(4,5,3)
        Y=release(V,E,C,P,Q)
        recovered,oldQ,block=reverse_release(V,E,*Y)
        assert recovered==(C,P) and oldQ==Q and block==frozenset(K4)
        print('K4_RELEASE_PARENT_OUTSIDE_Q','orientation=',eps,'released=',Y[1][0],'tail=',P)

    # Endpoint in a different component; empty/disconnected root cases above.
    V,E = graph(6,[K4])
    C,P = family(((0,1,2),)),(5,3,4)
    for eps in (0,1):
        Q=oriented_triangle((0,1,2),eps)
        C=family((Q,))
        Y=release(V,E,C,P,Q)
        recovered,oldQ,block=reverse_release(V,E,*Y)
        assert recovered==(C,P) and oldQ==Q and block==frozenset(K4)
        print('K4_RELEASE_OTHER_COMPONENT','orientation=',eps,'released=',Y[1][0],'tail=',Y[1][1:])

    # General capacity formulas are the proof; these are only arithmetic spot checks.
    for m in (4,6,8,10):
        inputs=m*factorial(m-2)
        outputs=factorial(m-1)
        assert inputs>outputs
        print('EVEN_COMPLETE_CAPACITY','m=',m,'negative_inputs=',inputs,'single_cycle_targets=',outputs,'deficit=',inputs-outputs)
    print('RESULT: all specified targeted assertions completed; no graph-family enumeration performed.')

if __name__ == '__main__':
    main()

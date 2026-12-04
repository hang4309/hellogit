#!/usr/bin/env python3
"""Author's fixed-theta signature and named weak-chain control, not a proof by enumeration."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
UB = (0, 1, 2, 3, 4, 5, 6)
UC = (0, 1, 2, 3, 4, 7, 8)
T = frozenset(range(9))


def pair(a, b):
    return tuple(sorted((a, b)))


def canon(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def matching(c, v):
    j = c.index(v)
    path = c[j + 1:] + c[:j]
    return frozenset(pair(*path[k:k + 2]) for k in range(0, 6, 2))


DS = {(name, v): matching(c, v) for name, c in [('b', UB), ('c', UC)] for v in c}
syntactic = []
actual = []
for v, w in product(UB, UC):
    edges = DS['b', v] | DS['c', w]
    ends = [x for edge in edges for x in edge]
    if len(edges) <= 4 and len(ends) == len(set(ends)):
        syntactic.append([v, w])
        if v not in ends and w not in ends:
            actual.append([v, w])
assert actual == [[0, 0], [2, 2], [4, 4]]

# One named q=4 complete ordinary-clique carrier. No size sweep.
adj = {v: set() for v in range(33)}


def add(a, b):
    adj[a].add(b)
    adj[b].add(a)


def circle(c):
    for a, b in zip(c, c[1:] + c[:1]):
        add(a, b)


circle(UB)
circle(UC)
for o in range(9, 13):
    for x in range(o):
        add(o, x)
satellites = [tuple(range(s, s + 5)) for s in (13, 18, 23, 28)]
for c in satellites:
    circle(c)
    add(0, c[0])


def outputs(c, M):
    answer = set()
    by_root = {}
    for j, z in enumerate(c):
        path = c[j + 1:] + c[:j]
        selected = set()
        for e in M:
            for a, b in (e, e[::-1]):
                if a not in adj[path[-1]] or b not in adj[path[0]]:
                    continue
                new = path + (a, b)
                for oriented in (canon(new), canon(tuple(reversed(new)))):
                    selected.add((z, tuple(sorted(M - {e})), oriented))
        by_root[z] = len(selected)
        answer.update(selected)
    return answer, by_root


def profile(c, M):
    phi = Q(len(c) + 1, 2 * len(c))
    endpoints = {x for e in M for x in e}
    odd = [c] + satellites
    rs = [sum(y not in adj[x] for x in C for y in endpoints) for C in odd]
    Ds = [len(outputs(C, M)[0]) for C in odd]
    K = sum((max(Q(), 4 - Q(r, len(C))) /
             Q(len(C) + 1, 2 * len(C))) for C, r in zip(odd, rs))
    W = sum(Q(D, 4 * len(C)) / Q(len(C) + 1, 2 * len(C)) for C, D in zip(odd, Ds))
    out, by_root = outputs(c, M)
    signatures = [(name, v) for (name, v), d in DS.items() if v in c and d <= M]
    return {'C': c, 'M': sorted(M), 'r': rs, 'D': Ds, 'K': str(K), 'W': str(W),
            'root_degrees': by_root, 'signatures': signatures, 'phi': str(phi)}, out


chain = (0, 8, 7, 9, 10)
M1 = frozenset(((1, 2), (3, 4), (5, 6), (11, 12)))
single = (7, 11, 12, 9, 10)
M2 = frozenset(((0, 8), (1, 2), (3, 4), (5, 6)))
p1, out1 = profile(chain, M1)
p2, out2 = profile(single, M2)
assert p1['K'] == '5/3' and p1['W'] == '13/6' and p1['D'] == [26, 0, 0, 0, 0]
assert p2['K'] == p2['W'] == '14/3' and p2['D'] == [56, 0, 0, 0, 0]
assert p1['signatures'] == [('b', 0)] and p2['signatures'] == [('c', 7)]
N = tuple(sorted(DS['b', 0]))
R = canon((0, 8, 11, 12, 9, 10))
target = (7, N, R)
assert target in out1 and target in out2
assert frozenset((7, *[x for e in N for x in e])) not in (frozenset(UB), frozenset(UC))
for z in (0, 8, 7):
    assert not [t for t in out1 if t[0] == z and frozenset(t[1]) != DS['b', 0]]
epsilon = [int(x in adj[7]) for x in R]
invalid = [j for j in range(len(R)) if not(epsilon[j-1] and epsilon[(j+2) % len(R)])]
assert epsilon == [0, 1, 1, 1, 1, 1] and len(invalid) == 2
assert outputs(tuple(reversed(chain)), M1)[0] == out1
assert outputs(tuple(reversed(single)), M2)[0] == out2

result = {
    'scope': 'Author transcription controls on the fixed 14 signatures and one q4 actual graph; analytic proof is in SIGNATURES.md. No graph-size sweep, no forced-withdrawal claim.',
    'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    'signature_table': [{'support': a, 'root': v, 'D': sorted(d)} for (a, v), d in DS.items()],
    'syntactically_compatible_pairs': syntactic,
    'actual_root_outside_matching_pairs': actual,
    'named_graph': {'q': 4, 'n': 33, 'F_edges': sorted(pair(a, b) for a in adj for b in adj[a] if a < b)},
    'weak_chain': p1, 'single_theta': p2,
    'shared_target': {'root': 7, 'matching': N, 'R': R, 'epsilon': epsilon, 'invalid_block_starts': invalid},
    'two_old_directions_remain_distinct_but_have_same_output_sets': True,
    'original_qualification_checked': True,
    'forced_positive_withdrawals_checked': False,
    'Lean_Lake_CI_run': False,
}
(HERE / 'SIGNATURES_results.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'actual_signature_pairs': actual, 'weak_chain_K_W': [p1['K'], p1['W']],
                  'single_theta_K_W': [p2['K'], p2['W']], 'shared_target': result['shared_target']}, indent=2))

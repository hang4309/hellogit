#!/usr/bin/env python3
"""Independent symbolic review; no SG evaluator and no parameter loop."""
import ast
import hashlib
import json
import re
import subprocess
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
BASE = 'a38867595284c3eb0d2bc1a6f8de761e0f88ddef'
DRAFT = ROOT / 'q_first_zero_draft.md'
EXPECTED_SHA = '3038e0073bffbddf6ffb8d111ca57bd7ed5a9904afad52b17b098ef539b71d0c'
raw = DRAFT.read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA
draft = raw.decode()

# Affine coordinates are (coefficient of d, constant).
C = lambda n: (0, n)
D = (1, 0)
add = lambda x, y: (x[0] + y[0], x[1] + y[1])
sub = lambda x, y: (x[0] - y[0], x[1] - y[1])

def coord(s):
    s = s.strip()
    if s == 'd':
        return D
    if re.fullmatch(r'd[+-]\d+', s):
        return (1, int(s[1:]))
    assert re.fullmatch(r'\d+', s), s
    return C(int(s))

def tup(s):
    m = re.search(r'\(([^()]*)\)', s)
    assert m, s
    return tuple(coord(x) for x in m.group(1).split(','))

def fmt(p):
    def f(x):
        a, b = x
        if a == 0:
            return str(b)
        assert a == 1
        return 'd' + (f'{b:+}' if b else '')
    return '(' + ','.join(map(f, p)) + ')'

def rows(p):
    result = []
    s = C(0)
    for c in p:
        assert c[0] >= 0 and 3 * c[0] + c[1] >= 0
        s = add(s, c)
        result.append(s)
    return result

def increments(s):
    s = list(s)
    while s and s[0] == C(0):
        s.pop(0)
    previous = C(0)
    result = []
    for r in s:
        result.append(sub(r, previous))
        previous = r
    return tuple(result)

def all_moves(p):
    # Generate from cumulative row lengths, independently of the draft table.
    s = rows(p)
    result = {}
    for j, c in enumerate(p):
        if 3 * c[0] + c[1] > 0:
            q = increments([sub(r, C(1)) if k >= j else r
                            for k, r in enumerate(s)])
            result.setdefault(q, []).append(f'D{j + 1}')
    for j in range(len(s)):
        q = increments(s[:j] + s[j + 1:])
        label = f'M{j + 1},{j + 2}' if j + 1 < len(s) else 'drop'
        result.setdefault(q, []).append(label)
    return result

def equality_root(p, q):
    if len(p) != len(q):
        return None
    root = None
    for x, y in zip(p, q):
        a, b = sub(x, y)
        if a == 0:
            if b:
                return None
        else:
            r = Fraction(-b, a)
            if root is not None and root != r:
                return None
            root = r
    return 'identical' if root is None else root

K = tup('(1,0,1,1,d,1)')
A = tup('(1,0,1,1,d,1,1)')
ASTAR = tup('(1,0,1,1,d,0,1)')
PI = tup('(1,0,1,1)')
options = all_moves(K)
section2 = draft.split('## 2.', 1)[1].split('## 3.', 1)[0]
table = []
for line in section2.splitlines():
    if line.startswith('|'):
        cells = [x.strip() for x in line.strip('|').split('|')]
        if len(cells) == 3 and cells[1].startswith('('):
            table.append((tup(cells[1]), cells[2]))
assert len(table) == 10
assert len({p for p, _ in table}) == 10
assert {p for p, _ in table} == set(options)
assert sum(map(len, options.values())) == 11
collisions = []
for p, q in combinations(options, 2):
    root = equality_root(p, q)
    if root == 'identical' or (root is not None and root >= 3):
        collisions.append((fmt(p), fmt(q), str(root)))
assert not collisions, collisions
print('DRAFT_SHA256', EXPECTED_SHA)
print('K_MOVE_TABLE', json.dumps({fmt(p): labels for p, labels in options.items()}))
print('MOVE_COUNTS', json.dumps({'formal': 11, 'distinct': 10,
                               'collisions_for_d_at_least_3': collisions}))

reply_claims = [
    (tup('(1,0,1,1,d-1,1)'), tup('(1,1,1,d-1,1)'), ['M1,2', 'M2,3']),
    (tup('(1,0,1,d+1,1)'), tup('(1,d+1,1)'), ['D1']),
    (tup('(1,0,1,1,d)'), PI, ['drop']),
]
for p, q, labels in reply_claims:
    assert all_moves(p).get(q) == labels
assert all_moves(A).get(K) == ['drop']
assert all_moves(ASTAR).get(K) == ['M5,6', 'M6,7']
print('REPLIES', json.dumps([(fmt(p), fmt(q), labels) for p, q, labels in reply_claims]))
print('CONSEQUENCE_MOVES', json.dumps({'A_to_K': all_moves(A)[K],
                                     'Astar_to_K': all_moves(ASTAR)[K]}))

# The independent transcription is checked against the pinned source by AST;
# the old certificate is not imported or executed.
TRANS = ((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
         (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPTING = {0,1,2,4,10,14,16}
source = subprocess.check_output(['git','show',f'{BASE}:research/crim4_family_automaton_check.py'],
                                 cwd=REPO, text=True)
for node in ast.parse(source).body:
    if isinstance(node, ast.Assign):
        names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        if 'TRANSITIONS' in names:
            assert ast.literal_eval(node.value) == TRANS
        if 'ACCEPTING' in names:
            assert isinstance(node.value, ast.Call)
            assert ast.literal_eval(node.value.args[0]) == ACCEPTING

def run(s, word):
    for letter in word:
        assert letter in 'EN'
        s = TRANS[s][letter == 'N']
    return s

def word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return ''.join('E' * b + 'N' for a, b in p)

def symbolic_dfa(p):
    indexes = [i for i, (a, _) in enumerate(p) if a]
    assert len(indexes) == 1
    j = indexes[0]
    a, b = p[j]
    assert a == 1
    before = run(0, word(p[:j]))
    # d=3+2k: a fixed initial run, then any number of EE cycles.
    after = run(before, 'E' * (3 + b))
    assert run(after, 'EE') == after
    suffix = 'N' + word(p[j+1:])
    final = run(after, suffix)
    return before, after, suffix, final

section3 = draft.split('## 3.',1)[1].split('## 4.',1)[0]
prefix_observations = []
dfa_rows = []
for line in section3.splitlines():
    if not line.startswith('|'):
        continue
    cells = [x.strip() for x in line.strip('|').split('|')]
    if not cells[0].startswith('('):
        continue
    p = tup(cells[0])
    if len(cells) == 3:
        assert word(p) == cells[1]
        observed = run(0, word(p))
        assert observed == int(cells[2])
        prefix_observations.append((fmt(p), cells[1], observed))
    elif len(cells) == 5:
        observed = symbolic_dfa(p)
        claimed = (int(cells[1]), int(cells[2]), cells[3], int(cells[4]))
        assert observed == claimed
        assert observed[-1] in ACCEPTING
        dfa_rows.append((p, observed))
assert len(prefix_observations) == 5
assert len(dfa_rows) == 6
claimed_zero_rows = {p for p, info in table if info == 'P'}
assert claimed_zero_rows == {p for p, _ in dfa_rows}
assert len(claimed_zero_rows) == 6
cycle_claims = [(10, 'EEE', 4), (2, 'E', 4), (5, 'E', 8), (5, 'EE', 5)]
for start, seed, target in cycle_claims:
    assert run(start, seed) == target and run(target, 'EE') == target
suffix_claims = [(4, 'NEN', 2), (8, 'NN', 2), (5, 'N', 2)]
for start, suffix, target in suffix_claims:
    assert run(start, suffix) == target
print('PREFIX_STATES', json.dumps(prefix_observations))
print('E_CYCLES', json.dumps(cycle_claims))
print('SUFFIX_STATES', json.dumps(suffix_claims))
print('SIX_ZERO_ROWS', json.dumps([(fmt(p), obs) for p, obs in dfa_rows]))

# Conjugation checked both by boundary reversal/exchange and Ferrers transpose.
def conjugate(p):
    bottom = [b for a,b in rows(p) if a == 0]
    assert len(bottom) == len(p)
    top = list(reversed(bottom))
    columns = [sum(r >= j for r in top) for j in range(1, top[0]+1)]
    return increments(list(map(C, reversed(columns))))

pi_word = word(PI)
conjugate_word = pi_word[::-1].translate(str.maketrans('EN', 'NE'))
pi_transpose = conjugate(PI)
assert pi_word == 'ENNENEN'
assert conjugate_word == 'ENENEEN'
assert pi_transpose == tup('(1,1,2)')
assert word(pi_transpose) == conjugate_word
assert {conjugate(p) for p in all_moves(PI)} == set(all_moves(pi_transpose))
print('CONJUGATION', json.dumps({'source': fmt(PI), 'word': pi_word,
                               'transpose': fmt(pi_transpose), 'word_transpose': conjugate_word,
                               'immediate_move_correspondence': True}))

# Structural check of the fixed-boundary parent; no child value computation.
X = tup('(1,1,1,1,d,1,1)')
x_options = all_moves(X)
assert len(x_options) == 14
assert A in x_options
remaining = [tup('(1,1,0,1,d,1,1)'), tup('(1,1,2,d,1,1)')]
assert all(p in x_options for p in remaining)
print('PARENT_STRUCTURE', json.dumps({'distinct_children': len(x_options),
                                     'newly_closed_child': fmt(A),
                                     'remaining_at_d5': [fmt(p).replace('d','5') for p in remaining]}))
assert hashlib.sha256(DRAFT.read_bytes()).hexdigest() == EXPECTED_SHA
print('RESULT: all draft move rows, reply edges, six DFA rows, and conjugation identities agree with independent symbolic calculations.')

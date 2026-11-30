"""One-layer symbolic evidence for the local O-D6 first-decrement obstruction.

No SG evaluator, recursive game-tree traversal, parameter sweep, or old checker
is invoked. Positive values are proved in the accompanying manuscript.
"""
import argparse
import ast
import hashlib
import itertools
import json
import subprocess
from pathlib import Path

import sympy as s

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, required=True,
                    help='Git worktree containing the accepted sources and pinned commit')
parser.add_argument('--output-dir', type=Path, required=True,
                    help='Directory for author_observations.json and source_hashes.json')
args = parser.parse_args()
ROOT = args.repo.expanduser().resolve()
OUT = args.output_dir.expanduser().resolve()
OUT.mkdir(parents=True, exist_ok=True)
HEAD = '72d33fcc7e748547fafff40c010b604be76cd7a2'
SOURCES = [
    'research/CRIM4_COMPOSITION_GAME.md',
    'research/crim4_family_automaton_check.py',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
    'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'research/CRIM4_Q_D4_U1_OBSTRUCTION.md',
    'research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md',
]
hashes = {}
for rel in SOURCES:
    data = (ROOT / rel).read_bytes()
    assert data == subprocess.check_output(['git', 'show', HEAD + ':' + rel], cwd=ROOT)
    hashes[rel] = hashlib.sha256(data).hexdigest()
(OUT / 'source_hashes.json').write_text(json.dumps({'commit': HEAD, 'sha256': hashes}, indent=2) + '\n')

tree = ast.parse((ROOT / SOURCES[1]).read_text())
TRANSITIONS = next(ast.literal_eval(n.value) for n in tree.body
                   if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets))
ACCEPT = {0, 1, 2, 4, 10, 14, 16}
d = s.Symbol('d', integer=True)


def canonical(t):
    t = tuple(t)
    while t and t[0] == 0:
        t = t[1:]
    return t


def moves(t):
    """Every raw operation on this one affine tuple, on odd d>=3."""
    out = {}
    for i, a in enumerate(t):
        a = s.sympify(a)
        if a != 0:
            assert a.coeff(d) >= 0 and a.subs(d, 3) > 0
            out[f'D{i+1}'] = canonical(t[:i] + (a - 1,) + t[i+1:])
    for i in range(len(t) - 1):
        out[f'M{i+1}{i+2}'] = t[:i] + (s.expand(t[i] + t[i+1]),) + t[i+2:]
    out['drop'] = t[:-1]
    return out


def run(q, word):
    for ch in word:
        q = TRANSITIONS[q][ch == 'N']
    return q


def word(t):
    return ''.join('E' * int(a) + 'N' for a in t)


def profile(t):
    ii = [i for i, a in enumerate(t) if d in s.sympify(a).free_symbols]
    if not ii:
        w = word(t)
        return {'word': w, 'state': run(0, w)}
    assert len(ii) == 1
    i = ii[0]
    assert s.expand(t[i]).coeff(d) == 1
    b = int(t[i] - d)
    u = word(t[:i])
    v = 'N' + word(t[i+1:])
    q = run(0, u)
    seed = 3 + b
    assert seed >= 1
    r = run(q, 'E' * seed)
    assert run(r, 'EE') == r
    return {'u': u, 'q': q, 'seed': seed, 'r': r, 'v': v, 'state': run(r, v)}


def no_collision(x, y):
    """Solve affine equalities exactly, intersect with odd d>=3."""
    if len(x) != len(y):
        return True
    roots = []
    for a, b in zip(x, y):
        z = s.expand(a - b)
        if z == 0:
            continue
        if d not in z.free_symbols:
            return True
        roots.append(s.Rational(-z.subs(d, 0), z.coeff(d)))
    assert roots
    return (len(set(roots)) != 1
            or not (roots[0].is_integer and roots[0] >= 3 and int(roots[0]) % 2 == 1))


def tup(t):
    return '(' + ','.join(map(str, t)) + ')'


# Each parent/table below is specified explicitly; d always means arbitrary odd >=3.
TABLES = {
    'H_even_ge4': ((d+1,0,0), [
        ('D1', (d,0,0), 2),
        ('M12 M23 drop', (d+1,0), 2),
    ]),
    'D1_odd': ((1,0,d,0,0), [
        ('D1', (d,0,0), 2),
        ('D3', (1,0,d-1,0,0), 2),
        ('M12 M23', (1,d,0,0), 9),
        ('M34 M45 drop', (1,0,d,0), 2),
    ]),
    'D2_actual2': ((1,0,0,2,0,0), [
        ('D1', (2,0,0), 5),
        ('D4', (1,0,0,1,0,0), 10),
        ('M12 M23 M34', (1,0,2,0,0), 2),
        ('M45 M56 drop', (1,0,0,2,0), 9),
    ]),
    'D2_odd': ((1,0,0,d,0,0), [
        ('D1', (d,0,0), 2),
        ('D4', (1,0,0,d-1,0,0), 12),
        ('M12 M23 M34', (1,0,d,0,0), 5),
        ('M45 M56 drop', (1,0,0,d,0), 12),
    ]),
    'D2_even_ge4': ((1,0,0,d+1,0,0), [
        ('D1', (d+1,0,0), 5),
        ('D4', (1,0,0,d,0,0), 9),
        ('M12 M23 M34', (1,0,d+1,0,0), 2),
        ('M45 M56 drop', (1,0,0,d+1,0), 9),
    ]),
    'D3_odd': ((1,0,0,0,d,0,0), [
        ('D1', (d,0,0), 2),
        ('D5', (1,0,0,0,d-1,0,0), 2),
        ('M12 M23 M34 M45', (1,0,0,d,0,0), 9),
        ('M56 M67 drop', (1,0,0,0,d,0), 2),
    ]),
    'D4_actual2': ((1,0,0,0,0,2,0,0), [
        ('D1', (2,0,0), 5),
        ('D6', (1,0,0,0,0,1,0,0), 10),
        ('M12 M23 M34 M45 M56', (1,0,0,0,2,0,0), 2),
        ('M67 M78 drop', (1,0,0,0,0,2,0), 9),
    ]),
    'D4_odd': ((1,0,0,0,0,d,0,0), [
        ('D1', (d,0,0), 2),
        ('D6', (1,0,0,0,0,d-1,0,0), 12),
        ('M12 M23 M34 M45 M56', (1,0,0,0,d,0,0), 5),
        ('M67 M78 drop', (1,0,0,0,0,d,0), 12),
    ]),
    'D4_even_ge4': ((1,0,0,0,0,d+1,0,0), [
        ('D1', (d+1,0,0), 5),
        ('D6', (1,0,0,0,0,d,0,0), 9),
        ('M12 M23 M34 M45 M56', (1,0,0,0,d+1,0,0), 2),
        ('M67 M78 drop', (1,0,0,0,0,d+1,0), 9),
    ]),
    'A3_even_ge2': ((1,0,0,0,d-1,1,0), [
        ('D1', (d-1,1,0), 2),
        ('D5', (1,0,0,0,d-2,1,0), 2),
        ('D6', (1,0,0,0,d-1,0,0), 2),
        ('M12 M23 M34 M45', (1,0,0,d-1,1,0), 9),
        ('M56', (1,0,0,0,d,0), 2),
        ('M67 drop', (1,0,0,0,d-1,1), 8),
    ]),
    'T_odd': ((1,1,0,0,0,d,1,0), [
        ('D1', (1,0,0,0,d,1,0), 2),
        ('D2', (1,0,0,0,0,d,1,0), 12),
        ('D6', (1,1,0,0,0,d-1,1,0), 12),
        ('D7', (1,1,0,0,0,d,0,0), 12),
        ('M12', (2,0,0,0,d,1,0), 5),
        ('M23 M34 M45 M56', (1,1,0,0,d,1,0), 5),
        ('M67', (1,1,0,0,0,d+1,0), 12),
        ('M78 drop', (1,1,0,0,0,d,1), 12),
    ]),
}

obs = {
    'scope': 'Complete affine one-layer tables; exact collision equations; DFA seed/EE/suffix identities; literal replies; conjugations and OAE-prefix tile identities. No SG evaluation or parameter sweep.',
    'parameter': 'd is an arbitrary odd integer >=3; d-1 covers all positive even >=2 and d+1 all even >=4.',
    'tables': {},
    'replies': [],
}
for name, (parent, rows) in TABLES.items():
    actual = moves(parent)
    expected = {}
    out = []
    for labels, child, state in rows:
        p = profile(child)
        assert p['state'] == state, (name, labels, p)
        for label in labels.split():
            assert label not in expected
            expected[label] = child
        out.append({'operations': labels, 'child': tup(child), 'profile': p, 'P': state in ACCEPT})
    assert actual == expected, (name, actual, expected)
    for x, y in itertools.combinations([row[1] for row in rows], 2):
        assert no_collision(x, y), (name, x, y)
    obs['tables'][name] = {
        'parent': tup(parent),
        'raw_operations': len(expected),
        'distinct_children': len(rows),
        'pair_comparisons': len(rows) * (len(rows)-1) // 2,
        'rows': out,
    }

B = (1,0,0,0,0,d,0,0)
A3 = (1,0,0,0,d-1,1,0)
T = (1,1,0,0,0,d,1,0)
Y = (1,1,0,0,0,d,1,1)
U6 = (1,1,1,0,0,0,d,1,1)
REPLIES = [
    ('A3 zero-merge child', (1,0,0,d-1,1,0), 'drop', (1,0,0,d-1,1)),
    ('T D2 child', (1,0,0,0,0,d,1,0), 'D7', B),
    ('T central even child', (1,1,0,0,0,d-1,1,0), 'D1', A3),
    ('T D7 child', (1,1,0,0,0,d,0,0), 'D2', B),
    ('T M67 child', (1,1,0,0,0,d+1,0), 'D1', (1,0,0,0,d+1,0)),
    ('T final-merge/drop child', (1,1,0,0,0,d,1), 'D1', (1,0,0,0,d,1)),
    ('Fatal Y row', Y, 'D8', T),
    ('U6 proposed first reply', U6, 'D1', Y),
]
for name, source, operation, target in REPLIES:
    assert moves(source)[operation] == target
    obs['replies'].append({'name': name, 'source': tup(source), 'operation': operation, 'target': tup(target)})

CONJUGATIONS = [
    ('H2', (2,0,0), (3,0)),
    ('D2_actual1', (1,0,0,1,0,0), (3,3)),
    ('D4_actual1', (1,0,0,0,0,1,0,0), (3,5)),
    ('A_actual1_diagnostic', (1,0,0,0,0,1,1,0), (2,1,5)),
]
obs['fixed_conjugations'] = []
for name, source, target in CONJUGATIONS:
    a, b = word(source), word(target)
    assert ''.join('N' if ch == 'E' else 'E' for ch in a[::-1]) == b
    obs['fixed_conjugations'].append({'name': name, 'source_word': a, 'target_word': b, 'target': tup(target)})

blocks = (('E',1),('N',1),('E',d),('N',3))
conjugate_blocks = tuple(('N' if letter == 'E' else 'E', count) for letter,count in blocks[::-1])
assert conjugate_blocks == (('E',3),('N',d),('E',1),('N',1))
obs['D0_symbolic_conjugation'] = {
    'source': '(1,d,0,0)', 'source_word': 'E N E^d N^3',
    'target': '(3,0^(d-1),1)', 'target_word': 'E^3 N^d E N',
    'old_contract': 'Old Theorem4 at leading=3, zero_count=d-1>=2, q=0, leading+zero_count=d+2 odd',
}
obs['OAE_prefixes'] = []
for source, tiles in [((2,0,0,0), ('EE','NN','NN')), ((1,1,0,0), ('ENEN','NN'))]:
    assert word(source) == ''.join(tiles)
    obs['OAE_prefixes'].append({'prefix': tup(source), 'word': word(source), 'tiles': tiles})

obs['induction'] = {
    'order': 'H and D0 odd; D1 even/odd; D2 from actual c2; D3 even/odd; D4 from actual c2; A3 even; T odd; Y exclusion.',
    'D2_and_D4_rank': 'c-2, for integer c>=2',
    'base': 'Actual c1 is P; actual c2 full option values are (2,0,0,1), giving3.',
    'step': 'For c>=3, the sole same-family call is c-1, decreasing c-2 by1; no same-family call at c=0.',
    'odd_values': 'For D2,D4 and odd c>=3, option values (0,3,1,3) give2.',
    'even_values': 'For D2,D4 and even c>=4, option values (1,2,0,1) give3.',
}
obs['totals'] = {
    key: sum(table[key] for table in obs['tables'].values())
    for key in ('raw_operations', 'distinct_children', 'pair_comparisons')
}
obs['totals']['tables'] = len(TABLES)
obs['totals']['variable_DFA_rows'] = sum('u' in row['profile'] for tab in obs['tables'].values() for row in tab['rows'])
obs['totals']['fixed_DFA_rows'] = sum('word' in row['profile'] for tab in obs['tables'].values() for row in tab['rows'])
(OUT / 'author_observations.json').write_text(json.dumps(obs, indent=2) + '\n')
print(json.dumps(obs['totals'], sort_keys=True))
print('8 literal legal replies; 4 actual conjugations; 1 symbolic block conjugation; 2 exact OAE tile identities. No SG evaluation.')

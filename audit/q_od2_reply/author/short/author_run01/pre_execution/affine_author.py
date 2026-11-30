"""New one-layer affine inventory; no SG evaluator or recursive expansion."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import ast
import json
import subprocess

ROOT = Path('/workspace/scratch/41e6a1a96562/open-math-research')
PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'


def constant(n):
    return (0, n)


def plus(x, y):
    return (x[0] + y[0], x[1] + y[1])


def text_coordinate(x):
    a, b = x
    return str(b) if not a else ('d' if b == 0 else 'd' + ('+' if b > 0 else '') + str(b))


def tuple_text(t):
    return '(' + ','.join(map(text_coordinate, t)) + ')'


def one_layer(t, lower):
    moves = []
    for i, x in enumerate(t):
        if x[0] * lower + x[1] > 0:
            y = list(t)
            y[i] = (x[0], x[1] - 1)
            while y and y[0] == (0, 0):
                y.pop(0)
            moves.append(('D' + str(i + 1), tuple(y)))
    for i in range(len(t) - 1):
        y = t[:i] + (plus(t[i], t[i + 1]),) + t[i + 2:]
        moves.append(('M' + str(i + 1) + str(i + 2), y))
    moves.append(('drop', t[:-1]))
    return moves


raw = subprocess.check_output(['git', '-C', str(ROOT), 'show', PIN + ':research/crim4_family_automaton_check.py'])
assert sha256(raw).hexdigest() == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
literal = {}
for node in ast.parse(raw.decode()).body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        name = node.targets[0].id
        if name == 'TRANSITIONS':
            literal[name] = ast.literal_eval(node.value)
        if name == 'ACCEPTING':
            literal[name] = ast.literal_eval(node.value.args[0])
transitions, accepting = literal['TRANSITIONS'], literal['ACCEPTING']


def delta(q, word):
    for letter in word:
        q = transitions[q][0 if letter == 'E' else 1]
    return q


def profile(t, lower):
    variable = [i for i, x in enumerate(t) if x[0]]
    if not variable:
        word = ''.join('E' * b + 'N' for a, b in t)
        final = delta(0, word)
        return dict(fixed_word=word, final=final, P=final in accepting)
    assert len(variable) == 1
    i = variable[0]
    assert t[i][0] == 1
    u = ''.join('E' * b + 'N' for a, b in t[:i])
    v = 'N' + ''.join('E' * b + 'N' for a, b in t[i + 1:])
    seed = lower + t[i][1]
    assert seed >= 0
    q = delta(0, u)
    r = delta(q, 'E' * seed)
    ee = delta(r, 'EE')
    assert ee == r
    final = delta(r, v)
    return dict(u=u, q=q, exponent='d' + (('+' if t[i][1] > 0 else '') + str(t[i][1]) if t[i][1] else ''),
                minimum_exponent=seed, r=r, EE=ee, v=v, final=final, P=final in accepting)


def collision(a, b, lower):
    if len(a) != len(b):
        return {'reason': 'different lengths', 'collision_in_domain': False}
    roots = set()
    equations = []
    for x, y in zip(a, b):
        aa, bb = x[0] - y[0], x[1] - y[1]
        equations.append([aa, bb])
        if aa:
            roots.add(Fraction(-bb, aa))
        elif bb:
            return {'equations_so_far': equations, 'reason': 'nonzero constant', 'collision_in_domain': False}
    if len(roots) > 1:
        return {'equations': equations, 'roots': list(map(str, sorted(roots))), 'reason': 'inconsistent roots', 'collision_in_domain': False}
    assert roots, 'identical rows were not grouped'
    root = next(iter(roots))
    inside = root.denominator == 1 and root >= lower and (int(root) - lower) % 2 == 0
    return {'equations': equations, 'root': str(root), 'collision_in_domain': inside}


def inventory(name, sequence, lower=3):
    t = tuple((1, 0) if x == 'd' else constant(x) for x in sequence)
    moves = one_layer(t, lower)
    groups = {}
    for label, target in moves:
        groups.setdefault(target, []).append(label)
    rows = list(groups)
    pairs = []
    for i, a in enumerate(rows):
        for j in range(i + 1, len(rows)):
            c = collision(a, rows[j], lower)
            assert not c['collision_in_domain']
            pairs.append({'i': i, 'j': j, **c})
    return dict(name=name, source=tuple_text(t), lower=lower, step=2, raw_count=len(moves), row_count=len(rows),
                pair_count=len(pairs), source_profile=profile(t, lower),
                rows=[dict(operations=groups[t], tuple=tuple_text(t), affine=t, profile=profile(t, lower)) for t in rows],
                collisions=pairs)


if __name__ == '__main__':
    # Deliberately named sole root: O's D2 child. No automatic expansion of its options.
    result = inventory('O_D2', (1, 0, 1, 0, 0, 1, 'd', 1, 1))
    out = Path('/workspace/scratch/41e6a1a96562/od2_initial_inventory.json')
    assert not out.exists()
    out.write_text(json.dumps(result, indent=2) + '\n')
    print(result['source'], result['source_profile'])
    print('counts', result['raw_count'], result['row_count'], result['pair_count'])
    for row in result['rows']:
        print(','.join(row['operations']), row['tuple'], json.dumps(row['profile']))

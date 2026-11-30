"""Named, one-layer affine inventories; no Grundy evaluator or recursive search."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import ast
import json
import subprocess

PIN = 'e223fab2ac62853f5fba48fcc040e4f5ea14294a'
REPO = Path('/workspace/scratch/41e6a1a96562/open-math-research')
SOURCES = [
    'CRIM4_COMPOSITION_GAME.md', 'crim4_family_automaton_check.py',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
    'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',
]


def inputs(repo=REPO):
    data = {name: subprocess.check_output(['git', '-C', str(repo), 'show', PIN + ':research/' + name])
            for name in SOURCES}
    tree = ast.parse(data['crim4_family_automaton_check.py'].decode())
    literals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in ('TRANSITIONS', 'ACCEPTING'):
                    expr = node.value
                    if isinstance(expr, ast.Call):
                        assert target.id == 'ACCEPTING' and isinstance(expr.func, ast.Name) and expr.func.id == 'frozenset'
                        expr = expr.args[0]
                    literals[target.id] = ast.literal_eval(expr)
    return data, literals['TRANSITIONS'], set(literals['ACCEPTING'])


def tup(*coordinates):
    return tuple((1, 0) if x == 'd' else (0, x) for x in coordinates)


def fmt(pos):
    def coord(x):
        a, b = x
        if not a: return str(b)
        assert a == 1
        return 'd' + (('+' + str(b)) if b > 0 else (str(b) if b < 0 else ''))
    return '(' + ','.join(coord(x) for x in pos) + ')'


def moves(pos, minimum=3):
    result = []
    for i, (a, b) in enumerate(pos):
        assert a >= 0 and a * minimum + b >= 0
        if a * minimum + b > 0:
            child = list(pos); child[i] = (a, b - 1)
            while child and child[0] == (0, 0): child.pop(0)
            result.append(('D' + str(i + 1), tuple(child)))
    for i in range(len(pos) - 1):
        child = pos[:i] + ((pos[i][0] + pos[i+1][0], pos[i][1] + pos[i+1][1]),) + pos[i+2:]
        result.append(('M' + str(i + 1) + str(i + 2), child))
    result.append(('drop', pos[:-1]))
    return result


def unequal(x, y, minimum=3):
    if len(x) != len(y):
        return {'reason': 'different_lengths', 'left_length': len(x), 'right_length': len(y)}
    equations = [(a-c, b-e) for (a,b),(c,e) in zip(x,y)]
    roots = set()
    for a, b in equations:
        if not a and b: return {'reason': 'nonzero_constant', 'equations': equations}
        if a: roots.add(Fraction(-b, a))
    assert roots, 'Identity rows should already be grouped'
    if len(roots) > 1:
        return {'reason': 'inconsistent_roots', 'equations': equations, 'roots': sorted(map(str, roots))}
    root = next(iter(roots))
    assert root.denominator != 1 or root < minimum or int(root) % 2 != minimum % 2, (fmt(x), fmt(y), root)
    return {'reason': 'root_outside_domain', 'equations': equations, 'root': str(root), 'minimum': minimum, 'parity': minimum % 2}


def profile(pos, transitions, accepting, minimum=3):
    indices = [i for i, x in enumerate(pos) if x[0]]
    assert len(indices) == 1
    at = indices[0]; assert pos[at][0] == 1
    def word(fixed):
        assert all(a == 0 and b >= 0 for a,b in fixed)
        return ''.join('E' * b + 'N' for a,b in fixed)
    u = word(pos[:at]); v = 'N' + word(pos[at+1:]); seed = minimum + pos[at][1]
    assert seed >= 0
    def delta(state, letters):
        for letter in letters: state = transitions[state][0 if letter == 'E' else 1]
        return state
    q = delta(0, u); r = delta(q, 'E' * seed); ee = delta(r, 'EE'); final = delta(r, v)
    assert ee == r, (fmt(pos), q, seed, r, ee)
    return {'u':u, 'q':q, 'minimum_exponent':seed, 'r':r, 'EE':ee, 'v':v, 'final':final, 'zero':final in accepting}


def table(name, pos, transitions, accepting, minimum=3):
    raw = moves(pos, minimum); grouped = {}
    for label, child in raw: grouped.setdefault(child, []).append(label)
    rows = [{'labels': labels, 'tuple': fmt(child), 'affine_tuple': child,
             'profile': profile(child, transitions, accepting, minimum)} for child,labels in grouped.items()]
    pairs = [{'left': fmt(x), 'right': fmt(y), **unequal(x,y,minimum)} for x,y in combinations(grouped,2)]
    return {'name': name, 'source':fmt(pos), 'minimum':minimum, 'parity':minimum%2,
            'raw': [{'label':l,'tuple':fmt(c)} for l,c in raw], 'rows':rows, 'pairs':pairs,
            'counts': {'raw':len(raw), 'rows':len(rows), 'pairs':len(pairs), 'profiles':len(rows)}}


def build(repo=REPO):
    data, transitions, accepting = inputs(repo)
    registry = [
        ('T_odd', tup(2,1,0,0,'d',0,0)),
        ('F_odd', tup(2,1,0,0,'d',0,1)),
    ]
    return {'fixed_input': PIN, 'sources': {n:{'sha256':sha256(v).hexdigest(),'bytes':len(v)} for n,v in data.items()},
            'tables':[table(name,pos,transitions,accepting) for name,pos in registry]}


if __name__ == '__main__':
    result = build()
    out = Path(__file__).with_name('initial_named_tables.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    for tab in result['tables']:
        print(tab['name'], tab['source'], tab['counts'])
        for row in tab['rows']:
            p=row['profile']
            print(','.join(row['labels']),row['tuple'],json.dumps(p))

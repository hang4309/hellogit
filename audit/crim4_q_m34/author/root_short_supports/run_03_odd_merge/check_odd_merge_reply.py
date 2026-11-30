"""Author-only one-step transcription for R_d, fixed F, and P_d.

No SG evaluator, recursive expansion, parameter samples, or old-code execution.
"""
from pathlib import Path
import ast
import hashlib
import itertools
import json
import subprocess

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent / 'open-math-research'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'
OLD_PATH = 'research/crim4_family_automaton_check.py'
source = subprocess.check_output(['git', 'show', BASE + ':' + OLD_PATH], cwd=REPO)
syntax = ast.parse(source)
constants = {}
for node in syntax.body:
    if isinstance(node, ast.Assign):
        names = [x.id for x in node.targets if isinstance(x, ast.Name)]
    elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
        names = [node.target.id]
    else:
        continue
    for name in names:
        if name in {'TRANSITIONS', 'ACCEPTING'}:
            value = node.value
            if isinstance(value, ast.Call):
                assert isinstance(value.func, ast.Name) and value.func.id == 'frozenset'
                assert len(value.args) == 1 and not value.keywords
                value = value.args[0]
            constants[name] = ast.literal_eval(value)
T, ACCEPT = constants['TRANSITIONS'], set(constants['ACCEPTING'])
assert len(T) == 17 and ACCEPT == {0, 1, 2, 4, 10, 14, 16}


def fix(n): return (0, n)
def tup(*items): return tuple(x if isinstance(x, tuple) else fix(x) for x in items)
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def step(s, word):
    for ch in word:
        s = T[s][0 if ch == 'E' else 1]
    return s


def apply(parent, label, minimum=1):
    out = list(parent)
    if label == 'drop':
        assert out
        out.pop()
    elif label.startswith('D'):
        i = int(label[1:]) - 1
        a, b = out[i]
        assert a * minimum + b >= 1 and a >= 0
        out[i] = (a, b - 1)
        while out and out[0] == fix(0):
            out.pop(0)
    else:
        i, j = int(label[1]) - 1, int(label[2]) - 1
        assert j == i + 1
        out[i:j + 1] = [add(out[i], out[j])]
    return tuple(out)


def labels(parent):
    assert all(a >= 0 and a + b >= 0 for a, b in parent)
    return ([f'D{i+1}' for i, (a, b) in enumerate(parent) if a + b > 0]
            + [f'M{i+1}{i+2}' for i in range(len(parent)-1)] + ['drop'])


def profile(child):
    variable = [i for i, (a, b) in enumerate(child) if a]
    if not variable:
        word = ''.join('E' * b + 'N' for a, b in child)
        return {'fixed_word': word, 'state': step(0, word)}
    assert len(variable) == 1
    i = variable[0]
    a, b = child[i]
    assert a == 1 and 1 + b >= 0
    prefix = ''.join('E' * z + 'N' for _, z in child[:i])
    tail = 'N' + ''.join('E' * z + 'N' for _, z in child[i + 1:])
    q = step(0, prefix)
    seed = step(q, 'E' * (1 + b))
    assert step(seed, 'EE') == seed
    return {'prefix': prefix, 'q': q, 'b': b, 'seed_exponent': 1+b,
            's': seed, 'EE_fixed': step(seed, 'EE'), 'tail': tail,
            'state': step(seed, tail)}


def intersection(left, right):
    if len(left) != len(right): return None
    candidate = None
    for (a, b), (x, y) in zip(left, right):
        coefficient, constant = a - x, y - b
        if coefficient == 0:
            if constant != 0: return None
        else:
            if constant % coefficient: return None
            solution = constant // coefficient
            if candidate is not None and candidate != solution: return None
            candidate = solution
    if candidate is None: return 'all'
    return candidate if candidate >= 1 and candidate % 2 == 1 else None


d = (1, 0)
parents = {'R': tup(2,2,d), 'F': tup(5,0,1), 'P': tup(3,2,d,1)}
expected = {
    'R': {'D1': tup(1,2,d), 'D2': tup(2,1,d), 'D3': tup(2,2,(1,-1)),
          'M12': tup(4,d), 'M23': tup(2,(1,2)), 'drop': tup(2,2)},
    'F': {'D1': tup(4,0,1), 'D3': tup(5,0,0), 'M12': tup(5,1),
          'M23': tup(5,1), 'drop': tup(5,0)},
    'P': {'D1': tup(2,2,d,1), 'D2': tup(3,1,d,1),
          'D3': tup(3,2,(1,-1),1), 'D4': tup(3,2,d,0),
          'M12': tup(5,d,1), 'M23': tup(3,(1,2),1),
          'M34': tup(3,2,(1,1)), 'drop': tup(3,2,d)},
}
state_expectations = {
    'R': {'D1':12,'D2':5,'D3':5,'M12':5,'M23':5,'drop':2},
    'F': {'D1':8,'D3':2,'M12':2,'M23':2,'drop':5},
    'P': {'D1':2,'D2':2,'D3':8,'D4':2,'M12':5,'M23':5,'M34':2,'drop':5},
}
actual, profiles, pairs, counts = {}, {}, {}, {}
for name, parent in parents.items():
    actual[name] = {label:apply(parent,label) for label in labels(parent)}
    assert actual[name] == expected[name]
    profiles[name] = {label:profile(child) for label,child in actual[name].items()}
    observed_states={label:p['state'] for label,p in profiles[name].items()}
    assert observed_states == state_expectations[name], (name,observed_states,state_expectations[name])
    pairs[name] = []
    for (label1,left),(label2,right) in itertools.combinations(actual[name].items(),2):
        outcome=intersection(left,right)
        expected_outcome='all' if name=='F' and {label1,label2}=={'M12','M23'} else None
        assert outcome==expected_outcome,(name,label1,label2,outcome)
        pairs[name].append({'rows':[label1,label2],'intersection':outcome})
    unique=set(actual[name].values())
    p_children={child for label,child in actual[name].items() if profiles[name][label]['state'] in ACCEPT}
    counts[name]={'operations':len(actual[name]),'distinct':len(unique),
                  'P_distinct':len(p_children),'N_distinct':len(unique)-len(p_children),
                  'affine_pairs':len(pairs[name])}

assert apply(actual['R']['D2'],'D1')==tup(1,1,d)
assert apply(actual['R']['D3'],'D1')==tup(1,2,(1,-1))
assert apply(actual['P']['D3'],'D3',minimum=3)==tup(3,2,(1,-2),1)
assert apply(tup(3,2,0,1),'M12')==parents['F']
assert apply(actual['P']['M12'],'D3')==tup(5,d,0)
assert apply(actual['P']['M23'],'D3')==tup(3,(1,2),0)
assert apply(actual['P']['drop'],'D1')==parents['R']
assert apply(tup(1,2,2,d,1),'M12')==parents['P']

source_paths=[OLD_PATH,'research/CRIM4_COMPOSITION_GAME.md',
    'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
    'research/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md']
source_hashes={path:hashlib.sha256(subprocess.check_output(
    ['git','show',BASE+':'+path],cwd=REPO)).hexdigest() for path in source_paths}
out={'role':'Authoring provenance only; independent verification required.',
     'fixed_input':BASE,'domain':'R and P for all odd d>=1; F is fixed',
     'parents':parents,'children':actual,'profiles':profiles,'collision_pairs':pairs,
     'counts':counts,'source_hashes':source_hashes,
     'induction':'P_1 actual base via F; for odd d>=3 the prescribed reply is P_(d-2)',
     'positive_contracts':'Exact old contracts are stated in ODD_MERGE_REPLY.md; no values are computed.'}
(ROOT/'odd_merge_observations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(counts,sort_keys=True))
print('Author-only symbolic transcription completed; no independent verdict.')

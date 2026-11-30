"""Author-only exact one-step check of Eshort_c=(3,1,1,c), even c>=2.

No SG evaluator, recursive expansion, parameter sample, or old-code execution.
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
def subone(a): return (a[0], a[1] - 1)
def step(s, word):
    for ch in word:
        s = T[s][0 if ch == 'E' else 1]
    return s


def apply(parent, label):
    out = list(parent)
    if label == 'drop':
        out.pop()
    elif label.startswith('D'):
        i = int(label[1:]) - 1
        a, b = out[i]
        assert a * 2 + b >= 1 and a >= 0
        out[i] = subone(out[i])
        while out and out[0] == fix(0):
            out.pop(0)
    else:
        i, j = int(label[1]) - 1, int(label[2]) - 1
        assert j == i + 1
        out[i:j + 1] = [add(out[i], out[j])]
    return tuple(out)


def symbolic_profile(child):
    variable = [i for i, (a, b) in enumerate(child) if a]
    if not variable:
        word = ''.join('E' * b + 'N' for a, b in child)
        return {'fixed_word': word, 'state': step(0, word)}
    assert len(variable) == 1
    i = variable[0]
    a, b = child[i]
    assert a == 1 and 2 + b >= 0
    prefix = ''.join('E' * z + 'N' for _, z in child[:i])
    tail = 'N' + ''.join('E' * z + 'N' for _, z in child[i + 1:])
    q = step(0, prefix)
    seed = step(q, 'E' * (2 + b))
    assert step(seed, 'EE') == seed
    return {'prefix': prefix, 'prefix_state': q, 'offset': b,
            'seed_exponent': 2 + b, 'seed_state': seed,
            'EE_fixed': step(seed, 'EE'), 'tail': tail,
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
    return candidate if candidate >= 2 and candidate % 2 == 0 else None


parent = tup(3, 1, 1, (1, 0))
expected = {
    'D1': tup(2, 1, 1, (1, 0)),
    'D2': tup(3, 0, 1, (1, 0)),
    'D3': tup(3, 1, 0, (1, 0)),
    'D4': tup(3, 1, 1, (1, -1)),
    'M12': tup(4, 1, (1, 0)),
    'M23': tup(3, 2, (1, 0)),
    'M34': tup(3, 1, (1, 1)),
    'drop': tup(3, 1, 1),
}
actual = {label: apply(parent, label) for label in
          ['D1', 'D2', 'D3', 'D4', 'M12', 'M23', 'M34', 'drop']}
assert actual == expected
assert len(set(actual.values())) == 8
collisions = []
for (a, left), (b, right) in itertools.combinations(actual.items(), 2):
    result = intersection(left, right)
    assert result is None, (a, b, result)
    collisions.append({'rows': [a, b], 'domain_intersection': None})
profiles = {label: symbolic_profile(child) for label, child in actual.items()}
for label in ['D1', 'D2', 'D3', 'D4', 'M12', 'M23']:
    assert profiles[label]['state'] == 2
for label in ['M34', 'drop']:
    assert profiles[label]['state'] not in ACCEPT
assert apply(actual['M34'], 'D3') == tup(3, 1, (1, 0))
assert apply(actual['drop'], 'D3') == tup(3, 1, 0)
assert apply(tup(1, 2, 1, 1, (1, 0)), 'M12') == parent

sources = {}
for path in [OLD_PATH, 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
             'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md']:
    data = subprocess.check_output(['git', 'show', BASE + ':' + path], cwd=REPO)
    sources[path] = hashlib.sha256(data).hexdigest()
out = {'role': 'Authoring provenance only; independent verification required.',
       'fixed_input': BASE, 'domain': 'every even c>=2',
       'parent': parent, 'children': actual, 'profiles': profiles,
       'affine_pairs': collisions, 'source_hashes': sources,
       'positive_calls': {
           'M34_reply': 'G(3,1,c)=1, Four Part III.4, even c>=2',
           'drop_reply': 'G(3,1,0)=1, Old Lemma 2, d=3 and n=1'},
       'counts': {'operations': 8, 'distinct_children': 8, 'P': 6,
                  'literal_SG1_replies': 2, 'affine_pairs': 28}}
(ROOT / 'even_short_observations.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out['counts'], sort_keys=True))
print('Author-only symbolic transcription completed; no independent verdict.')

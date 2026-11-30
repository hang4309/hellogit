#!/usr/bin/env python3
"""Independent structural verification of three frozen mathematical manuscripts.

This program does NOT evaluate SG values, recurse over game trees, execute any
repository program, or enumerate parameter values. Every variable is 2*n+b with
n an arbitrary nonnegative integer. Imported positive theorems and mex reasoning
are reviewed separately in the verifier report.
"""
from __future__ import annotations

import ast
import argparse
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, required=True,
                    help='Git repository containing the fixed source commit')
parser.add_argument('--draft-dir', type=Path, required=True,
                    help='Directory containing the three frozen manuscripts under their research filenames')
parser.add_argument('--output-dir', type=Path, required=True,
                    help='Directory for new verifier observations; inputs are never modified')
args = parser.parse_args()
OUT = args.output_dir.resolve()
REPO = args.repo.resolve()
DRAFTS = args.draft_dir.resolve()
HEAD = '6495f318a05ab106f31f42c5a8a606964a938a08'
MANUSCRIPTS = {
    'short': (DRAFTS / 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md',
              '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a'),
    'od3': (DRAFTS / 'CRIM4_Q_D4_O_D3_REPLY.md',
            'cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806'),
    'next': (DRAFTS / 'CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md',
             'c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440'),
}
observed = {'method': 'exact affine identities over n>=0; no parameter sweep',
            'inputs': {}, 'sources': {}, 'tables': [], 'profiles': [],
            'fixed_zeros': [], 'replies': [], 'conjugations': []}

def require(claim, msg):
    if not claim:
        raise AssertionError(msg)

observed['source_commit'] = HEAD
observed['observed_worktree_head'] = subprocess.check_output(
    ['git', '-C', str(REPO), 'rev-parse', 'HEAD'], text=True).strip()
require(subprocess.check_output(['git', '-C', str(REPO), 'rev-parse',
                                HEAD+'^{commit}'], text=True).strip() == HEAD,
        'fixed source commit must be available')
texts = {}
for name, (path, expected) in MANUSCRIPTS.items():
    data = path.read_bytes()
    actual = sha256(data).hexdigest()
    require(actual == expected, f'{name}: manuscript SHA-256')
    observed['inputs'][name] = {'path': str(path), 'sha256': actual}
    texts[name] = data.decode()

source_names = [
    'CRIM4_COMPOSITION_GAME.md', 'crim4_family_automaton_check.py',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md', 'CRIM4_Q_D4_U1_OBSTRUCTION.md',
    'CRIM4_Q_D4_U2_OBSTRUCTION.md', 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
    'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md', 'CRIM4_Q_D4_O_TWO_REDUCTION.md',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
    'CRIM4_Q_TERMINAL_TWO_SUPPORT.md',
]
source_bytes = {}
for name in source_names:
    data = subprocess.check_output(['git', '-C', str(REPO), 'show',
                                    f'{HEAD}:research/{name}'])
    source_bytes[name] = data
    observed['sources']['research/' + name] = sha256(data).hexdigest()
for manuscript in ['od3', 'next']:
    for path, digest in re.findall(r'\| `([^`]+)` \| `([0-9a-f]{64})` \|', texts[manuscript]):
        require(observed['sources'][path] == digest, f'published source hash: {path}')

# Only literal data are extracted. The old Python program is never imported,
# executed, or used to generate any of the structural checks below.
tree = ast.parse(source_bytes['crim4_family_automaton_check.py'])
literal_assignments = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id in {'TRANSITIONS', 'ACCEPTING'}:
                value = node.value
                if target.id == 'ACCEPTING':
                    require(isinstance(value, ast.Call) and isinstance(value.func, ast.Name)
                            and value.func.id == 'frozenset' and len(value.args) == 1,
                            'literal ACCEPTING syntax')
                    value = value.args[0]
                literal_assignments[target.id] = ast.literal_eval(value)
TRANSITIONS = literal_assignments['TRANSITIONS']
ACCEPTING = set(literal_assignments['ACCEPTING'])
require(len(TRANSITIONS) == 17, '17-state automaton')
require(ACCEPTING == {0, 1, 2, 4, 10, 14, 16}, 'accepting set')

@dataclass(frozen=True)
class Aff:
    a: int
    b: int

    def __add__(self, other):
        other = aff(other)
        return Aff(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        other = aff(other)
        return Aff(self.a - other.a, self.b - other.b)

    def __str__(self):
        if self.a == 0:
            return str(self.b)
        return f'{self.a}*n{self.b:+d}'

def aff(value):
    return value if isinstance(value, Aff) else Aff(0, value)

def tup(*items):
    return tuple(aff(x) for x in items)

def display(position):
    return '(' + ','.join(map(str, position)) + ')'

def canonical(position):
    position = tuple(position)
    require(all(x.a >= 0 and x.b >= 0 for x in position), 'nonnegative on n>=0')
    while position and position[0] == Aff(0, 0):
        position = position[1:]
    if position:
        require(position[0].b > 0, 'canonical first coordinate positive for all n')
    return position

def one_layer(position):
    """Generate just the immediate legal operations, never recurse."""
    position = canonical(position)
    children = {}
    for i, x in enumerate(position):
        if x == Aff(0, 0):
            continue
        require(x.b >= 1, 'decrement uniformly legal')
        child = list(position)
        child[i] = x - 1
        children[f'D{i+1}'] = canonical(child)
    for i in range(len(position) - 1):
        children[f'M{i+1}{i+2}'] = canonical(position[:i] +
            (position[i] + position[i+1],) + position[i+2:])
    if position:
        children['drop'] = canonical(position[:-1])
    return children

def collision(left, right):
    """Solve simultaneous affine equalities exactly over integers n>=0."""
    if len(left) != len(right):
        return 'none:length'
    candidate = None
    for x, y in zip(left, right):
        da, db = x.a-y.a, x.b-y.b
        if da == 0:
            if db:
                return 'none:constant'
        else:
            root = Fraction(-db, da)
            if candidate is not None and candidate != root:
                return 'none:inconsistent'
            candidate = root
    if candidate is None:
        return 'all'
    if candidate.denominator == 1 and candidate >= 0:
        return f'point:n={candidate}'
    return f'none:root={candidate}'

even, odd = Aff(2, 2), Aff(2, 3)
table_data = {}

def table(name, parent, rows, expected_raw):
    generated = one_layer(parent)
    expected, groups = {}, {}
    for index, (labels, child) in enumerate(rows):
        for label in labels.split(','):
            require(label not in expected, f'{name}: duplicate listed operation')
            expected[label], groups[label] = child, index
    require(generated == expected, f'{name}: full one-layer table mismatch')
    require(len(generated) == expected_raw, f'{name}: raw count')
    raw_pairs = []
    for a, b in combinations(generated, 2):
        solution = collision(generated[a], generated[b])
        require((solution == 'all') if groups[a] == groups[b]
                else solution.startswith('none:'), f'{name}: {a}/{b} collision {solution}')
        raw_pairs.append({'left': a, 'right': b, 'solution': solution})
    named_pairs = []
    for (a, x), (b, y) in combinations(rows, 2):
        solution = collision(x, y)
        require(solution.startswith('none:'), f'{name}: named row collision')
        named_pairs.append({'left': a, 'right': b, 'solution': solution})
    record = {'name': name, 'parent': display(parent), 'raw_operations': len(generated),
              'distinct_children': len(rows), 'rows':
              [{'operations': a, 'child': display(b)} for a, b in rows],
              'raw_pair_solutions': raw_pairs, 'named_pair_solutions': named_pairs}
    observed['tables'].append(record)
    table_data[name] = generated

for c, suffix in [(even, 'even'), (odd, 'odd')]:
    if suffix == 'even':
        table('short_R_even', tup(2,0,0,0,c), [
            ('D1',tup(1,0,0,0,c)), ('D5',tup(2,0,0,0,c-1)),
            ('M12,M23,M34,M45',tup(2,0,0,c)), ('drop',tup(2,0,0,0))], 7)
        table('short_L_even', tup(1,1,0,0,0,c), [
            ('D1',tup(1,0,0,0,c)), ('D2',tup(1,0,0,0,0,c)),
            ('D6',tup(1,1,0,0,0,c-1)), ('M12',tup(2,0,0,0,c)),
            ('M23,M34,M45,M56',tup(1,1,0,0,c)), ('drop',tup(1,1,0,0,0))], 9)
    table('short_V_'+suffix, tup(2,1,0,0,0,c), [
        ('D1',tup(1,1,0,0,0,c)), ('D2',tup(2,0,0,0,0,c)),
        ('D6',tup(2,1,0,0,0,c-1)), ('M12',tup(3,0,0,0,c)),
        ('M23,M34,M45,M56',tup(2,1,0,0,c)), ('drop',tup(2,1,0,0,0))], 9)
d = odd
table('short_B_odd', tup(2,1,0,0,1,d), [
    ('D1',tup(1,1,0,0,1,d)), ('D2',tup(2,0,0,0,1,d)),
    ('D5',tup(2,1,0,0,0,d)), ('D6',tup(2,1,0,0,1,d-1)),
    ('M12',tup(3,0,0,1,d)), ('M23,M34,M45',tup(2,1,0,1,d)),
    ('M56',tup(2,1,0,0,d+1)), ('drop',tup(2,1,0,0,1))], 10)
table('od3_B', tup(2,0,0,0,0,d,1), [
    ('D1',tup(1,0,0,0,0,d,1)), ('D6',tup(2,0,0,0,0,d-1,1)),
    ('D7',tup(2,0,0,0,0,d,0)), ('M12,M23,M34,M45,M56',tup(2,0,0,0,d,1)),
    ('M67',tup(2,0,0,0,0,d+1)), ('drop',tup(2,0,0,0,0,d))], 10)
table('od3_R', tup(1,1,0,0,0,0,d,0), [
    ('D1',tup(1,0,0,0,0,d,0)), ('D2',tup(1,0,0,0,0,0,d,0)),
    ('D7',tup(1,1,0,0,0,0,d-1,0)), ('M12',tup(2,0,0,0,0,d,0)),
    ('M23,M34,M45,M56,M67',tup(1,1,0,0,0,d,0)),
    ('M78,drop',tup(1,1,0,0,0,0,d))], 11)
table('od3_K', tup(1,1,0,0,0,1,d,1), [
    ('D1',tup(1,0,0,0,1,d,1)), ('D2',tup(1,0,0,0,0,1,d,1)),
    ('D6',tup(1,1,0,0,0,0,d,1)), ('D7',tup(1,1,0,0,0,1,d-1,1)),
    ('D8',tup(1,1,0,0,0,1,d,0)), ('M12',tup(2,0,0,0,1,d,1)),
    ('M23,M34,M45,M56',tup(1,1,0,0,1,d,1)),
    ('M67',tup(1,1,0,0,0,d+1,1)), ('M78',tup(1,1,0,0,0,1,d+1)),
    ('drop',tup(1,1,0,0,0,1,d))], 13)
table('next_J', tup(1,0,0,1,d,2), [
    ('D1',tup(1,d,2)), ('D4',tup(1,0,0,0,d,2)),
    ('D5',tup(1,0,0,1,d-1,2)), ('D6',tup(1,0,0,1,d,1)),
    ('M12,M23,M34',tup(1,0,1,d,2)), ('M45',tup(1,0,0,d+1,2)),
    ('M56',tup(1,0,0,1,d+2)), ('drop',tup(1,0,0,1,d))], 10)

def delta(state, word):
    for letter in word:
        require(letter in 'EN', 'word alphabet')
        state = TRANSITIONS[state][letter == 'N']
    return state

def fixed_word(position):
    require(all(x.a == 0 for x in position), 'fixed-word input')
    return ''.join('E'*x.b+'N' for x in position)

def profile(position):
    indices = [i for i, x in enumerate(position) if x.a]
    require(len(indices) == 1, 'exactly one variable coordinate')
    i = indices[0]
    x = position[i]
    require(x.a == 2 and x.b >= 0, 'nonnegative seed and step two')
    u, v = fixed_word(position[:i]), 'N'+fixed_word(position[i+1:])
    q = delta(0, u)
    r = delta(q, 'E'*x.b)
    after_ee = delta(r, 'EE')
    require(after_ee == r, 'full-domain EE identity')
    s = delta(r, v)
    return {'u': u, 'q': q, 'seed': x.b, 'r': r, 'EE(r)': after_ee,
            'v': v, 's': s, 'P': s in ACCEPTING}

profile_count = 0
for line in texts['short'].splitlines():
    cells = [x.strip().strip('`') for x in line.strip().strip('|').split('|')]
    if len(cells) == 7 and cells[0].startswith(('V_even ', 'B_odd ')):
        row, u, q, seed, r, v, s = cells
        family, operation = row.split()
        name = 'short_'+family
        actual = profile(table_data[name][operation])
        claimed = {'u': u, 'q': int(q), 'seed': int(seed), 'r': int(r), 'v': v, 's': int(s)}
        require(all(actual[k] == value for k, value in claimed.items()), 'short profile '+row)
        require(actual['P'], 'short zero profile is accepting')
        observed['profiles'].append({'name': name+' '+operation, **actual})
        profile_count += 1
require(profile_count == 9, 'all nine short profiles read')
section = None
od_profile_count = 0
for line in texts['od3'].splitlines():
    match = re.fullmatch(r'### ([BRK]) profiles', line)
    if match:
        section = 'od3_'+match.group(1)
        continue
    cells = [x.strip().strip('`') for x in line.strip().strip('|').split('|')]
    if section and len(cells) == 7 and cells[2].isdigit():
        operations, u, q, seed, r, v, s = cells
        claimed = {'u': u, 'q': int(q), 'seed': int(seed), 'r': int(r), 'v': v, 's': int(s)}
        for operation in operations.split(','):
            actual = profile(table_data[section][operation])
            require(all(actual[k] == value for k, value in claimed.items()),
                    section+' profile '+operation)
        observed['profiles'].append({'name': section+' '+operations, **actual})
        od_profile_count += 1
require(od_profile_count == 22, 'all 22 O-D3 profiles read')
next_profile_count = 0
for line in texts['next'].splitlines():
    cells = [x.strip().strip('`') for x in line.strip().strip('|').split('|')]
    if len(cells) == 7 and cells[2].isdigit():
        operations, u, q, seed, r, v, s = cells
        claimed = {'u': u, 'q': int(q), 'seed': int(seed), 'r': int(r), 'v': v, 's': int(s)}
        for operation in operations.split(','):
            actual = profile(table_data['next_J'][operation])
            require(all(actual[k] == value for k, value in claimed.items()),
                    'next_J profile '+operation)
        observed['profiles'].append({'name': 'next_J '+operations, **actual})
        next_profile_count += 1
require(next_profile_count == 8, 'all eight next-J profiles read')
for name, position, expected_state in [
    ('next_S', tup(3,0,0,1,d,1,1), 2),
    ('next_W', tup(1,0,0,1,d,1,1), 8),
]:
    actual = profile(position)
    require(actual['s'] == expected_state, name+' full-domain state')
    if name == 'next_S':
        require(actual == {'u': 'EEENNNEN', 'q': 8, 'seed': 3, 'r': 5,
                          'EE(r)': 5, 'v': 'NENEN', 's': 2, 'P': True},
                'all next_S stated transition data')
    else:
        require(not actual['P'], 'next_W non-P claim')
    observed['profiles'].append({'name': name, **actual})

for name, position in [('short_R_drop', tup(2,0,0,0)),
                       ('short_V_drop', tup(2,1,0,0,0))]:
    word = fixed_word(position)
    state = delta(0, word)
    require(state in ACCEPTING, name+' accepting')
    require(word.startswith('EE') and word.endswith('NN') and len(word)%2 == 0,
            name+' protected ends')
    observed['fixed_zeros'].append({'name': name, 'word': word, 'state': state})

def reply(name, position, operation, target):
    generated = one_layer(position)
    require(operation in generated and generated[operation] == target, name+' literal edge')
    observed['replies'].append({'name': name, 'source': display(position),
        'operation': operation, 'target': display(target), 'uniformly_legal': True})

reply('short_V1_zero', tup(2,1,0,0,0,1), 'drop', tup(2,1,0,0,0))
reply('short_V1_one', tup(2,1,0,0,0,1), 'D6', tup(2,1,0,0,0,0))
reply('short_V1_two', tup(2,1,0,0,0,1), 'D1', tup(1,1,0,0,0,1))
reply('short_V_odd_A_no_one', tup(2,0,0,0,0,d), 'M12', tup(2,0,0,0,d))
reply('short_V_odd_C_no_one', tup(3,0,0,0,d), 'D1', tup(2,0,0,0,d))
reply('short_V_odd_E_no_one', tup(2,1,0,0,d), 'D1', tup(1,1,0,0,d))
reply('short_K_no_two', tup(1,1,1,0,0,1,d), 'M12', tup(2,1,0,0,1,d))
reply('short_V89_candidate', tup(1,1,1,0,0,1,d,2), 'drop', tup(1,1,1,0,0,1,d))
reply('short_V78_candidate', tup(1,1,1,0,0,1,d+1,1), 'M78', tup(1,1,1,0,0,1,d+2))
reply('od3_B_drop_reply', tup(2,0,0,0,0,d), 'drop', tup(2,0,0,0,0))
reply('od3_B_central_induction', tup(2,0,0,0,0,d-1,1), 'D6', tup(2,0,0,0,0,d-2,1))
reply('od3_R_last', tup(1,1,0,0,0,0,d), 'M23', tup(1,1,0,0,0,d))
reply('od3_K_D1', tup(1,0,0,0,1,d,1), 'drop', tup(1,0,0,0,1,d))
reply('od3_K_D8', tup(1,1,0,0,0,1,d,0), 'D6', tup(1,1,0,0,0,0,d,0))
reply('od3_K_M12', tup(2,0,0,0,1,d,1), 'D5', tup(2,0,0,0,0,d,1))
reply('od3_K_M78', tup(1,1,0,0,0,1,d+1), 'M67', tup(1,1,0,0,0,d+2))
reply('od3_K_drop', tup(1,1,0,0,0,1,d), 'D1', tup(1,0,0,0,1,d))
reply('od3_O_D3', tup(1,1,1,0,0,1,d,1,1), 'D3', tup(1,1,0,0,0,1,d,1,1))
reply('od3_U_drop', tup(1,1,0,0,0,1,d,1,1), 'drop', tup(1,1,0,0,0,1,d,1))
reply('next_J_D1', tup(1,d,2), 'D1', tup(d,2))
reply('next_J_M45', tup(1,0,0,d+1,2), 'D5', tup(1,0,0,d+1,1))
reply('next_W', tup(1,0,0,1,d,1,1), 'M67', tup(1,0,0,1,d,2))
reply('next_U_D1', tup(1,0,1,0,0,1,d,1,1), 'D1', tup(1,0,0,1,d,1,1))
reply('next_V12', tup(2,1,0,0,1,d,1,1), 'M12', tup(3,0,0,1,d,1,1))
reply('next_V23', tup(1,2,0,0,1,d,1,1), 'M12', tup(3,0,0,1,d,1,1))
reply('next_O_D2', tup(1,1,1,0,0,1,d,1,1), 'D2', tup(1,0,1,0,0,1,d,1,1))

def conjugation(name, left, right):
    a, b = fixed_word(left), fixed_word(right)
    require(a[::-1].translate(str.maketrans('EN','NE')) == b, name+' reverse/swap')
    observed['conjugations'].append({'name': name, 'left': display(left),
        'right': display(right), 'left_word': a, 'right_word': b})

conjugation('short_L_drop', tup(1,1,0,0,0), tup(4,1))
conjugation('short_V0', tup(2,1,0,0,0,0), tup(5,1,0))
conjugation('short_B_drop', tup(2,1,0,0,1), tup(1,3,1,0))
conjugation('od3_rectangle', tup(2,0,0,0,0), tup(5,0))
conjugation('od3_B1', tup(2,0,0,0,0,1,1), tup(1,1,5,0))
conjugation('od3_optional_K1', tup(1,1,0,0,0,1,1,1), tup(1,1,1,4,1))
conjugation('next_W1', tup(1,0,0,1,1,1,1), tup(1,1,1,1,3))

observed['summary'] = {
    'structural_checks': 'all identities verified',
    'parameter_domain': 'n arbitrary nonnegative integer; d=3+2n or c=2+2n',
    'complete_table_instances': len(observed['tables']),
    'raw_operations': sum(t['raw_operations'] for t in observed['tables']),
    'named_successor_rows': sum(t['distinct_children'] for t in observed['tables']),
    'raw_pair_equations': sum(len(t['raw_pair_solutions']) for t in observed['tables']),
    'named_pair_equations': sum(len(t['named_pair_solutions']) for t in observed['tables']),
    'uniform_DFA_profiles': len(observed['profiles']),
    'literal_edges': len(observed['replies']),
    'fixed_conjugations': len(observed['conjugations']),
    'SG_values_computed': 0,
    'parameter_values_sampled': 0,
    'repository_programs_executed': 0,
}
OUT.mkdir(parents=True, exist_ok=True)
(OUT/'observations.json').write_text(json.dumps(observed, indent=2, ensure_ascii=False)+'\n')
print(json.dumps(observed['summary'], indent=2))
for record in observed['tables']:
    print(record['name'], record['raw_operations'], 'operations;',
          record['distinct_children'], 'distinct successors;',
          len(record['named_pair_solutions']), 'exact named-pair solutions')
for record in observed['profiles']:
    print(record['name'], ':', record['u'], 'E^(2*n+'+str(record['seed'])+')',
          record['v'], '; q=',record['q'], 'r=',record['r'],
          'EE(r)=',record['EE(r)'], 's=',record['s'], 'P=',record['P'])

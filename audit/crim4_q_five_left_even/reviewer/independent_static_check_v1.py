#!/usr/bin/env python3
"""Independent symbolic review of four frozen Q manuscripts.

This is not an SG evaluator. Only fourteen expressly named new families get
one complete immediate operation table. Reply checks execute exactly the
single prescribed operation. DFA execution is a finite state orbit, never
a parameter sweep. Old proofs are read for contracts; no old module loads.
"""
from __future__ import annotations
import ast
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
OUT = ROOT / 'even5_reviewer'
HEAD = 'afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
NEW = {
    'support': ('even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md', 'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb'),
    'zero': ('even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md', 'f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3'),
    'interface': ('even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md', 'fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c'),
    'assembly': ('even5_assembly_author/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md', '66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278'),
}
OLD = {
    'composition': ('CRIM4_COMPOSITION_GAME.md', '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67'),
    'old': ('CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md', '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415'),
    'two': ('CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md', '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1'),
    'four': ('CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md', '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e'),
    'odd_u': ('CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md', 'd560d9f77b4d1a0c531d742d1ad8296e1cff56b77a4e5b2bfbd213d2ae73701f'),
    'base': ('CRIM4_Q_SIX_LEFT_EVEN_BASE.md', 'ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26'),
    'first_merge': ('CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md', '42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec'),
    'vstar': ('CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md', 'aed65d89782d07c50251e343d6f2f57c130282fe6004dd6a919576e8afcdce44'),
    'four_base': ('CRIM4_Q_FOUR_LEFT_BASE_D3.md', 'd022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd'),
    'r2': ('CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md', '38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc'),
    'parent': ('CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md', '2912c29f671820f02df65211a4445c10a92996a7e451b64e590ac26c0d0a797f'),
    'dfa': ('crim4_family_automaton_check.py', '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'),
}
LOG = []

def emit(kind, **data):
    rec = {'kind': kind, **data}
    LOG.append(rec)
    print(json.dumps(rec, ensure_ascii=False), flush=True)

def require(condition, message, **observed):
    if not condition:
        emit('FAIL', message=message, **observed)
        raise AssertionError(message)

require(subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == HEAD, 'Repository HEAD mismatch')
texts = {}
for key, (relative, expected) in NEW.items():
    data = (ROOT / relative).read_bytes()
    actual = sha256(data).hexdigest()
    require(actual == expected, 'New handoff hash mismatch', source=key, actual=actual)
    emit('handoff_hash', source=key, path=str(ROOT / relative), expected=expected, actual=actual)
    texts[key] = data.decode()
for key, (name, expected) in OLD.items():
    data = (REPO / 'research' / name).read_bytes()
    actual = sha256(data).hexdigest()
    fixed = subprocess.check_output(['git', 'show', f'{HEAD}:research/{name}'], cwd=REPO)
    require(actual == expected and data == fixed, 'Fixed source hash/commit mismatch', source=key, actual=actual)
    emit('old_source_hash', source=key, path=str(REPO / 'research' / name), expected=expected, actual=actual, equals_fixed_commit=True)
    texts[key] = data.decode()

# No import, exec, runpy, subprocess, or function call from the old DFA file.
tree = ast.parse(texts['dfa'])
transition_nodes = [n for n in tree.body if isinstance(n, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets)]
require(len(transition_nodes) == 1, 'Unique literal TRANSITIONS required')
TRANSITIONS = ast.literal_eval(transition_nodes[0].value)
require(len(TRANSITIONS) == 17 and all(len(row) == 2 for row in TRANSITIONS), 'Unexpected DFA shape')
# The fixed Python file contains no P_STATES identifier. Read the explicit
# accepting-state set from the already accepted mathematical source instead.
require(not any(isinstance(n, ast.Name) and n.id == 'P_STATES' for n in ast.walk(tree)), 'Unexpected P_STATES source change')
acceptance = re.search(r'accepting states are\s*\$\\\{([0-9, ]+)\\\}\$', texts['old'])
require(acceptance is not None, 'Accepted P-state set not found in Old')
P_STATES = frozenset(int(x) for x in acceptance.group(1).split(','))
require(P_STATES == frozenset({0, 1, 2, 4, 10, 14, 16}), 'Unexpected P states')
emit('dfa_source', transitions=TRANSITIONS, accepting_states=sorted(P_STATES), method='AST literal TRANSITIONS only; P set parsed from Old opening statement; old code never executed')

@dataclass(frozen=True, order=True)
class Aff:
    slope: int = 0
    const: int = 0
    def __add__(self, other):
        other = to_aff(other)
        return Aff(self.slope + other.slope, self.const + other.const)
    __radd__ = __add__
    def __sub__(self, other):
        other = to_aff(other)
        return Aff(self.slope - other.slope, self.const - other.const)
    def __neg__(self):
        return Aff(-self.slope, -self.const)
    def text(self):
        if self.slope == 0:
            return str(self.const)
        return f'{self.slope}*k{self.const:+d}'

def to_aff(x):
    return x if isinstance(x, Aff) else Aff(0, x)

def tup(*items):
    return tuple(to_aff(x) for x in items)

def show(position):
    return '(' + ','.join(x.text() for x in position) + ')'

ZERO = Aff()
ODD = Aff(2, 3)
EVEN = Aff(2, 4)

def eval_aff(node, env):
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return to_aff(node.value)
    if isinstance(node, ast.Name) and node.id in env:
        return to_aff(env[node.id])
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        a, b = eval_aff(node.left, env), eval_aff(node.right, env)
        return a + b if isinstance(node.op, ast.Add) else a - b
    raise ValueError(f'Forbidden tuple expression: {ast.dump(node)}')

def parse_tuple(cell, env):
    m = re.search(r'\(([^()]*)\)', cell)
    require(m is not None, 'No literal tuple in manuscript cell', cell=cell)
    return tuple(eval_aff(ast.parse(part.strip(), mode='eval').body, env) for part in m.group(1).split(','))

def trim_leading(position):
    position = list(position)
    while position and position[0] == ZERO:
        position.pop(0)
    return tuple(position)

def literal_move(position, label):
    require(position and position[0].const > 0 and position[0].slope >= 0, 'Noncanonical move source', source=show(position))
    if label == 'drop':
        return position[:-1]
    if label.startswith('D'):
        i = int(label[1:]) - 1
        require(0 <= i < len(position), 'Decrement index invalid', label=label, source=show(position))
        x = position[i]
        require(x.slope >= 0 and x.const > 0, 'Decrement not positive throughout k>=0', label=label, source=show(position))
        return trim_leading(position[:i] + (x - 1,) + position[i+1:])
    require(re.fullmatch(r'M[1-9][1-9]', label) is not None, 'Invalid merge label', label=label)
    i, j = int(label[1]) - 1, int(label[2]) - 1
    require(j == i + 1 and 0 <= i < j < len(position), 'Merge not adjacent or out of range', label=label)
    return position[:i] + (position[i] + position[j],) + position[j+1:]

def immediate_operations(position):
    # This function is called ONLY for the fourteen named new parents.
    result = {}
    for i, x in enumerate(position, 1):
        require(x.slope >= 0 and x.const >= 0, 'Bad affine nonnegative domain', source=show(position))
        if x.const > 0:
            result[f'D{i}'] = literal_move(position, f'D{i}')
        else:
            require(x == ZERO, 'Parameter-dependent legality not covered')
    for i in range(1, len(position)):
        result[f'M{i}{i+1}'] = literal_move(position, f'M{i}{i+1}')
    result['drop'] = literal_move(position, 'drop')
    return result

def collision_domain(left, right):
    if len(left) != len(right):
        return {'kind': 'none', 'reason': 'different tuple lengths'}
    root = None
    equations = []
    for a, b in zip(left, right):
        delta = a - b
        equations.append([delta.slope, delta.const])
        if delta.slope == 0:
            if delta.const != 0:
                return {'kind': 'none', 'reason': 'inconsistent constant coordinate', 'equations': equations}
        else:
            candidate = Fraction(-delta.const, delta.slope)
            if root is not None and candidate != root:
                return {'kind': 'none', 'reason': 'incompatible affine roots', 'equations': equations}
            root = candidate
    if root is None:
        return {'kind': 'all', 'equations': equations}
    allowed = root.denominator == 1 and root >= 0
    return {'kind': 'isolated' if allowed else 'none', 'root': str(root), 'root_in_k_nonnegative_integers': allowed, 'equations': equations}

def read_word(state, word):
    for char in word:
        require(char in 'EN', 'Bad boundary letter')
        state = TRANSITIONS[state][0 if char == 'E' else 1]
    return state

def finite_dfa_orbit(position):
    variable = [i for i, x in enumerate(position) if x.slope != 0]
    require(len(variable) <= 1, 'Multiple variable E blocks not implemented')
    require(all(x.const >= 0 and x.slope >= 0 for x in position), 'Invalid canonical exponent')
    if not variable:
        word = ''.join('E' * x.const + 'N' for x in position)
        return {'constant_word': word, 'final_states': [read_word(0, word)]}
    i = variable[0]
    x = position[i]
    require(x.slope == 2, 'Only a parity progression is allowed')
    prefix = ''.join('E' * y.const + 'N' for y in position[:i])
    tail = 'N' + ''.join('E' * y.const + 'N' for y in position[i+1:])
    prefix_state = read_word(0, prefix)
    seed = read_word(prefix_state, 'E' * x.const)
    orbit = []
    state = seed
    while state not in orbit:
        orbit.append(state)
        state = read_word(state, 'EE')
        require(len(orbit) <= 17, 'DFA orbit cannot exceed finite state set')
    finals = sorted(set(read_word(s, tail) for s in orbit))
    return {'prefix_word': prefix, 'prefix_state': prefix_state,
            'variable_E_exponent': x.text(), 'minimum_E_exponent': x.const,
            'state_after_minimum_exponent': seed, 'EE_orbit': orbit,
            'cycle_start': orbit.index(state), 'cycle_length': len(orbit) - orbit.index(state),
            'tail': tail, 'final_states': finals}

def section(source, begin, end=None):
    data = texts[source]
    start = data.index(begin)
    stop = data.index(end, start + len(begin)) if end else len(data)
    return data[start:stop]

def manuscript_rows(source, begin, end=None, parent_filter=None, env=None, expected_state_column=None):
    rows = []
    for line in section(source, begin, end).splitlines():
        if not line.startswith('|'):
            continue
        cells = [x.strip() for x in line.split('|')[1:-1]]
        if parent_filter:
            if cells[0] != parent_filter:
                continue
            cells = cells[1:]
        labels = re.findall(r'\bD\d+\b|\bM\d\d\b', cells[0])
        if 'drop' in cells[0] or 'delete final' in cells[0]:
            labels.append('drop')
        if not labels:
            continue
        expected = parse_tuple(cells[1], env or {})
        state = int(cells[expected_state_column]) if expected_state_column is not None else None
        rows.append({'labels': labels, 'child': expected, 'expected_state': state, 'source_line': line})
    return rows

FAMILIES = {}
def add_family(name, parent, source, begin, end=None, parent_filter=None, state_column=None, env=None):
    rows = manuscript_rows(source, begin, end, parent_filter, env, state_column)
    require(rows, 'No manuscript rows found', family=name)
    FAMILIES[name] = {'parent': parent, 'source': source, 'rows': rows}

for a in [3, 5]:
    add_family(f'W{a}', tup(a, ODD, 0), 'support', '## 2.', '## 3.', env={'a': a, 'd': ODD})
add_family('R', tup(1,1,3,ODD,0), 'support', '## 3.', '## 4.', env={'d': ODD})
add_family('Ustar', tup(2,1,1,0,ODD,0), 'zero', '## 2.', '## 3.', env={'d': ODD})
add_family('Z', tup(1,1,1,1,1,ODD,0), 'zero', '## 4.', '### Completeness', env={'d': ODD})
for name, parent in [
    ('H1', tup(2,0,0,1,EVEN,0)), ('H2', tup(2,1,0,0,EVEN,0)),
    ('H3', tup(3,0,1,EVEN,0)), ('H4', tup(4,1,EVEN,0))]:
    add_family(name, parent, 'interface', '## 2.', '## 3.', parent_filter=name, env={'c': EVEN})
add_family('Theta', tup(1,0,1,1,EVEN,0), 'interface', '## 3.', '## 4.', state_column=2, env={'c': EVEN})
add_family('A', tup(1,0,1,1,1,EVEN,0), 'interface', '### 4.1', '### 4.2', state_column=2, env={'c': EVEN})
add_family('B', tup(1,1,1,0,1,EVEN,0), 'interface', '### 4.2', '### 4.3', state_column=2, env={'c': EVEN})
add_family('C', tup(1,1,2,1,EVEN,0), 'interface', '### 4.3', '## 5.', state_column=2, env={'c': EVEN})
add_family('E', tup(1,1,1,1,1,EVEN,1), 'interface', '## 5.', '## 6.', state_column=2, env={'c': EVEN})

# Positive contracts are separately admitted from the actual old statements,
# or from the new named family certificates checked below. No rejecting DFA
# state is entered into this registry with an exact positive value.
CONTRACTS = {
    'row4': (lambda p: tup(1,1,1,1,p), 1, 1, 1, 'four'),
    'old_vstar': (lambda p: tup(2,0,1,1,p,0), 3, 1, 1, 'vstar'),
    'old_H': (lambda p: tup(3,1,1,p,0), 3, 1, 1, 'first_merge'),
    'old_U': (lambda p: tup(2,1,1,0,p), 3, 1, 2, 'odd_u'),
    'old_even_B': (lambda p: tup(1,1,0,1,p), 2, 0, 1, 'four'),
    'old_even_short': (lambda p: tup(2,1,p,0), 2, 0, 1, 'four'),
    'old_even_prefix': (lambda p: tup(2,1,1,1,p,0), 2, 0, 1, 'first_merge'),
    'S5': (lambda p: tup(1,1,1,1,1), None, None, 1, 'four'),
    'K': (lambda p: tup(2,1,1,1,1,1), None, None, 1, 'base'),
}
for name, data in FAMILIES.items():
    baseline = ODD if name in {'W3','W5','R','Ustar','Z'} else EVEN
    template = data['parent']
    def builder(p, template=template, baseline=baseline):
        return tuple(p + x.const - baseline.const if x.slope else x for x in template)
    minimum = 1 if name == 'Z' else baseline.const
    CONTRACTS[name] = (builder, minimum, baseline.const % 2, 1, name)

REPLIES = {
    ('R','D1'): ('D1','W3',ODD), ('R','D2'): ('D1','W3',ODD),
    ('R','M12'): ('M12','W5',ODD), ('R','M23'): ('M12','W5',ODD),
    ('Z','D1'): ('drop','row4',ODD), ('Z','D3'): ('M12','old_vstar',ODD),
    ('Z','D5'): ('M12','Ustar',ODD), ('Z','D6'): ('D6','Z',ODD-2),
    ('Z','M23'): ('M12','old_H',ODD), ('Z','M45'): ('M34','R',ODD),
    ('Theta','M12'): ('M12','old_even_short',EVEN),
    ('A','D1'): ('M12','old_even_short',EVEN), ('A','D3'): ('M12','Theta',EVEN),
    ('B','D1'): ('drop','old_even_B',EVEN), ('B','D3'): ('M12','H1',EVEN),
    ('B','D5'): ('M12','H2',EVEN), ('B','M23'): ('M12','H3',EVEN),
    ('C','D1'): ('D1','old_even_short',EVEN), ('C','M23'): ('M12','H4',EVEN),
    ('E','D1'): ('M56','row4',EVEN+1), ('E','D2'): ('D7','A',EVEN),
    ('E','D4'): ('D7','B',EVEN), ('E','D6'): ('D7','Z',EVEN-1),
    ('E','D7'): ('M12','old_even_prefix',EVEN), ('E','M12'): ('D6','old_even_prefix',EVEN),
    ('E','M34'): ('D6','C',EVEN), ('E','drop'): ('drop','S5',None),
}
EXACT_OTHER = {('Ustar','M56'): ('old_U', ODD)}
DEPENDENCIES = {name: set() for name in FAMILIES}

def contract(name, parameter, actual, needed_value):
    builder, minimum, parity, value, source = CONTRACTS[name]
    expected = builder(parameter)
    require(actual == expected, 'Reply target differs from cited theorem', contract=name, actual=show(actual), expected=show(expected))
    require(value == needed_value, 'Wrong exact value in contract')
    if minimum is not None:
        require(parameter is not None and parameter.slope >= 0 and parameter.const >= minimum
                and parameter.slope % 2 == 0 and parameter.const % 2 == parity,
                'Contract used outside entire parameter domain', contract=name, parameter=parameter.text(), minimum=minimum, parity=parity)
    return {'contract': name, 'source': source, 'parameter': None if parameter is None else parameter.text(),
            'minimum_allowed': minimum, 'parity': parity, 'exact_value_from_proof': value, 'target': show(actual)}

def compact(s):
    return re.sub(r'\s+', ' ', s)

def source_contract(source, title, required_tokens):
    data = compact(texts[source])
    for token in required_tokens:
        require(compact(token) in data, 'Source theorem token absent', source=source, title=title, token=token)
    emit('source_contract', source=source, title=title, required_tokens=required_tokens, result='literal statement/domain present; accepted proof not rerun')

source_contract('composition', 'all three move types, only leading-zero trimming', [
    'trim all leading zero increments', 'a newly created zero increment remains in the sequence',
    'Merge any adjacent pair', 'Delete the last increment.'])
source_contract('old', 'protected ends and S2 P preservation', [
    'begins with EE and ends with NN', 'if and only if its length is even',
    'Thus an OAE prefix preserves the P/N status of every canonical suffix beginning with EE.',
    'conjugation, which reverses the word and swaps E and N.'])
source_contract('two', 'specific S2 prefix reply/all-P lift; no domain-5 restriction', [
    'If $G(W)=G(W^{+2})=j$, every prefix-move child',
    'The interface merge of the last prefix 1 with the first suffix increment',
    'Suppose every option of W is P and still starts with EE, and the same is true of $W^{+2}$.'])
source_contract('four', 'four-left row, S5, even B and short helper', [
    'For every positive c, put A_c=(1,1,1,1,c).',
    r'G(A_c)=1\quad(c\text{ odd})', r'\boxed{G(S_5)=1.}',
    r'G(Z_c)=1\quad(c\ge2\text{ even})', 'Z_c=(1,1,0,1,c).',
    'Finally (2,1,c_even,0) has value 1: all its distinct children'])
source_contract('odd_u', 'odd U exact two at d>=3', [
    'For odd d>=3 define', 'U_d=(2,1,1,0,d).', r'G(U_d)=2\qquad(d\ge3\text{ odd})',
    'The fixed even-U proof also has no dependency on (1)'])
source_contract('base', 'independent fixed K value one', [
    r'G(K)=1,\qquad K=(2,1,1,1,1,1).',
    'No exact value of S7, X2(6,0), X4(6,0), or X5(6,0) is assumed or concluded'])
source_contract('vstar', 'old V-star odd d>=3 is positive theorem, not failed target', [
    'For every odd d>=3 define', 'V^*_d=(2,0,1,1,d,0)', r'G(V^*_d)=1,\qquad G(\Delta_d)\ne1.',
    'No new central-child reduction or other proof from this continuation is needed.'])
source_contract('first_merge', 'old positive H and even prefix sources', [
    'For every even c>=2 we prove', r'G(2,1,1,1,c,0)=1',
    'H_d=(3,1,1,d,0), and H_d has value 1 for odd d>=3.',
    'This conditional argument is not a proof of the premise I_d=1.'])
source_contract('four_base', 'old four-left two-right theorem including d=3', [
    r'G(X_d(4,2))=2\quad(d\ge3\text{ odd}).',
    'combines the new d=3 endpoint with the old d>=5 theorem'])
source_contract('r2', 'old central equivalence not candidate', [
    'conditional reduction for every even c>=4:', r'G(X_c(6,2))=1\quad\Longleftrightarrow\quad G(X_c(5,2))\ne1.',
    'No value for (2), or for X_c(5,2), is assumed in the proof of (1).'])
source_contract('old', 'odd-spike P input', [
    r'$X_d(a,b)$ is P when $d\ge3$ is odd and $a+b$ is odd.'])

for name, data in FAMILIES.items():
    operations = immediate_operations(data['parent'])
    rows = data['rows']
    expected_labels = [label for row in rows for label in row['labels']]
    require(len(expected_labels) == len(set(expected_labels)), 'Manuscript repeats a move label', family=name)
    require(set(expected_labels) == set(operations), 'Incomplete or extra manuscript operation', family=name,
            missing=sorted(set(operations)-set(expected_labels)), extra=sorted(set(expected_labels)-set(operations)))
    groups = {label: index for index, row in enumerate(rows) for label in row['labels']}
    for row in rows:
        for label in row['labels']:
            require(operations[label] == row['child'], 'Incorrect table child', family=name, label=label,
                    calculated=show(operations[label]), manuscript=show(row['child']))
    collision_pairs = []
    for left, right in combinations(operations, 2):
        result = collision_domain(operations[left], operations[right])
        expected_identical = groups[left] == groups[right]
        require((result['kind'] == 'all') == expected_identical and result['kind'] != 'isolated',
                'Undisclosed or incorrectly claimed collision', family=name, left=left, right=right, result=result)
        collision_pairs.append({'left': left, 'right': right, **result})
    emit('complete_symbolic_operation_table', family=name, parent=show(data['parent']),
         raw_count=len(operations), distinct_count=len(rows),
         operations={key:show(value) for key,value in operations.items()},
         manuscript_rows=[row['source_line'] for row in rows], collision_pairs=collision_pairs)
    zero_count = 0
    reply_count = 0
    exact_other_count = 0
    for row in rows:
        label = row['labels'][0]
        child = row['child']
        orbit = finite_dfa_orbit(child)
        finals = orbit['final_states']
        require(len(finals) == 1, 'Claimed uniform terminal DFA state not proved', family=name, label=label, orbit=orbit)
        is_p = finals[0] in P_STATES
        if row['expected_state'] is not None:
            require(finals[0] == row['expected_state'], 'Manuscript DFA state is false', family=name, label=label, orbit=orbit, stated=row['expected_state'])
        if name.startswith('H'):
            require(finals == [2], 'Protected helper claimed state 2 mismatch', family=name, label=label)
        key = (name,label)
        if key in REPLIES:
            move, dependency, parameter = REPLIES[key]
            target = literal_move(child, move)
            claim = contract(dependency, parameter, target, 1)
            DEPENDENCIES[name].add(claim['source'])
            if name == 'Z' and dependency == 'Z':
                require(parameter == ODD-2 and parameter.const == 1, 'Odd induction has wrong step/base')
                require(sum(x.const for x in data['parent'])+len(data['parent'])
                        == sum(x.const for x in target)+len(target)+2, 'Induction does not decrease word length by two')
            certificate = {'kind':'literal_one_reply', 'local_move':move, **claim}
            reply_count += 1
        elif key in EXACT_OTHER:
            dependency, parameter = EXACT_OTHER[key]
            claim = contract(dependency, parameter, child, 2)
            DEPENDENCIES[name].add(claim['source'])
            certificate = {'kind':'accepted_exact_two', **claim}
            exact_other_count += 1
        else:
            require(is_p, 'Uncertified row: not P and no admitted reply', family=name, label=label, orbit=orbit)
            certificate = {'kind':'P_only', 'exact_value':0}
            zero_count += 1
        require(not (is_p and certificate['kind']=='accepted_exact_two'), 'DFA/source inconsistency')
        emit('row_certificate', family=name, labels=row['labels'], child=show(child),
             dfa=orbit, P_or_N='P' if is_p else 'N', no_one_certificate=certificate,
             manuscript_line=row['source_line'])
    require(zero_count > 0, 'Value-one proof has no displayed zero option', family=name)
    require(zero_count + reply_count + exact_other_count == len(rows), 'Uncovered distinct child', family=name)
    emit('one_value_proof_obligations', family=name, complete_option_set=True,
         zero_certificates=zero_count, actual_one_reply_certificates=reply_count,
         accepted_exact_two_certificates=exact_other_count, conclusion='zero present; one absent; abstract mex rule implies SG 1')

# The source-independent odd induction base is a literal boundary conjugation.
Z1 = tup(1,1,1,1,1,1,0)
K = tup(2,1,1,1,1,1)
def constant_word(position):
    require(all(x.slope == 0 for x in position), 'Conjugation here is for fixed base only')
    return ''.join('E'*x.const+'N' for x in position)
zword = constant_word(Z1)
conjugate = zword[::-1].translate(str.maketrans('EN','NE'))
require(conjugate == constant_word(K), 'Z1 conjugation is not fixed K')
contract('K',None,K,1)
emit('odd_induction', base=show(Z1), base_word=zword, reverse_swap_word=conjugate,
     accepted_base_target=show(K), domain='d=3+2*k, k>=0',
     reply_parameter='d-2=1+2*k', boundary='d=3 reaches precisely Z1',
     step='strictly smaller odd parameter by two; canonical length decreases by two',
     trailing_zero_retained=True, assumes_even_Z_value=False)

# Additional new literal edges. No complete expansion of these sources.
C_short = tup(1,1,1,2,ODD,0)
short_target = literal_move(C_short,'M34')
contract('R', ODD, short_target, 1)
I_odd = tup(1,1,1,1,1,ODD,1)
odd_target = literal_move(I_odd,'D7')
contract('Z',ODD,odd_target,1)
emit('single_edge_exclusions', rows=[
    {'source':show(C_short),'local_move':'M34','target':show(short_target),'conclusion':'source != 1'},
    {'source':show(I_odd),'local_move':'D7','target':show(odd_target),'conclusion':'I_odd != 1'}])

# Cross-check the explicit six Z P-state identities in the manuscript.
declared_Z_states = {'D2':2,'D4':2,'M12':2,'M34':2,'M56':2,'M67':14}
for label, expected in declared_Z_states.items():
    row = next(row for row in FAMILIES['Z']['rows'] if label in row['labels'])
    orbit = finite_dfa_orbit(row['child'])
    require(orbit['final_states'] == [expected] and len(orbit['EE_orbit']) == 1,
            'Explicit Z fixed-point table fails', label=label, orbit=orbit)
emit('Z_displayed_fixed_points', states=declared_Z_states, all_EE_orbits_are_singletons=True)

# Acylcity of new certificates; the sole self-edge is the independently
# based, decreasing odd induction. This is a graph of named proofs, no game.
remaining = set(FAMILIES)
order = []
while remaining:
    available = sorted(n for n in remaining if not ((DEPENDENCIES[n] - {n}) & remaining))
    require(available, 'Circular mathematical dependency', remaining=sorted(remaining))
    order.extend(available)
    remaining.difference_update(available)
require(all(n != 'Z' or 'Z' in DEPENDENCIES[n] for n in ['Z']), 'Missing explicit Z induction dependency')
require(all(n == 'Z' or n not in DEPENDENCIES[n] for n in FAMILIES), 'Unexpected self-dependency')
require('E' not in DEPENDENCIES['Z'], 'Odd Z depends on even interface')
emit('proof_dependency_graph', dependencies={name:sorted(deps) for name,deps in DEPENDENCIES.items()},
     topological_order_ignoring_only_Z_decreasing_self_edge=order,
     I_equals_one_is_never_a_contract=True, old_proofs_are_fixed_leaves=True)

# Assembly: exactly the new three witness edges, domain substitutions, R2
# contract application, the single original-parent D7 edge, and ledger sets.
A_parent = tup(1,1,1,1,1,EVEN,1,1)
witness_zero = literal_move(A_parent, 'D6')
witness_one = literal_move(A_parent, 'drop')
witness_two = literal_move(A_parent, 'M56')
require(witness_zero == tup(1,1,1,1,1,EVEN-1,1,1), 'Wrong zero witness')
require((EVEN-1).const >= 3 and (EVEN-1).const % 2 == 1 and (5+2)%2==1, 'Odd-spike P domain invalid')
contract('E',EVEN,witness_one,1)
require(witness_two == tup(1,1,1,1,EVEN+1,1,1), 'Wrong exact-two witness')
require((EVEN+1).const >= 3 and (EVEN+1).const % 2 == 1, 'Four-left exact-two domain invalid')
for left,right in combinations([witness_zero,witness_one,witness_two],2):
    require(collision_domain(left,right)['kind']=='none','Assembly witnesses collide')
emit('assembly_witnesses', source=show(A_parent), witnesses=[
    {'move':'D6','target':show(witness_zero),'value':0,'source':'Old odd-spike/odd outer total; t=c-1>=3'},
    {'move':'drop','target':show(witness_one),'value':1,'source':'new even E; c>=4'},
    {'move':'M56','target':show(witness_two),'value':2,'source':'accepted FourBase; t=c+1>=5'}],
    conclusion='all three distinct values 0,1,2 occur, so SG(A_parent)>=3; no claim SG=3',
    R2_application='even c>=4; SG(X_c(5,2))!=1 implies SG(X_c(6,2))=1')

ODD_PARENT = Aff(2,5)
odd_parent = tup(1,1,1,1,1,1,ODD_PARENT,1,1)
central_child = literal_move(odd_parent,'D7')
require(central_child == tup(1,1,1,1,1,1,ODD_PARENT-1,1,1), 'Original D7 substitution mismatch')
require((ODD_PARENT-1).const == 4 and (ODD_PARENT-1).const%2==0, 'D7 even domain mismatch')
parent_table = section('parent', '## 2.', '## 3.')
parent_rows = []
for line in parent_table.splitlines():
    if not line.startswith('|'):
        continue
    cells = [x.strip() for x in line.split('|')[1:-1]]
    label = re.search(r'\bD\d+\b|\bM\d\d\b', cells[0])
    if label:
        parent_rows.append((label.group(0), 'Not closed' in cells[2]))
    elif cells[0] == 'Delete final 1':
        parent_rows.append(('drop', False))
old_open = {label for label, opened in parent_rows if opened}
old_closed = {label for label, opened in parent_rows if not opened}
require(len(parent_rows)==18 and len(old_closed)==8 and len(old_open)==10, 'Accepted ledger set extraction inconsistent')
require(old_open=={'D3','D4','D5','D6','D7','D8','M12','M23','M34','M45'},'Wrong old open set')
new_closed=old_closed|{'D7'}
new_open=old_open-{'D7'}
require(new_open=={'D3','D4','D5','D6','D8','M12','M23','M34','M45'},'Wrong new remaining set')
emit('parent_D7_and_ledger', original_parent=show(odd_parent), move='D7', child=show(central_child),
     substitution='c=d-1>=4 even for odd d>=5', child_value_from_new_theorem=1,
     original_closed=sorted(old_closed), original_open=sorted(old_open),
     new_closed=sorted(new_closed), new_open=sorted(new_open),
     original_table_read_only=True, old_eighteen_child_math_not_reexecuted=True,
     d_equals_3_excluded_from_new_D7_closure=True,
     selected_parent_exact_value_remains_open=True)

# Guard against inadvertently computing values from a rejection: every N
# row is only N, with an independently specified reply or old exact contract.
emit('SUMMARY', status='PASS', frozen_new_manuscripts=4, fixed_old_sources=len(OLD),
     new_named_families=len(FAMILIES), new_raw_operations=sum(len(immediate_operations(x['parent'])) for x in FAMILIES.values()),
     new_distinct_children=sum(len(x['rows']) for x in FAMILIES.values()),
     checked_literal_reply_rows=len(REPLIES),
     whole_domain='all k>=0 by affine equality/domain reasoning and exact finite DFA orbit',
     no_SG_evaluation=True, no_recursive_successor_expansion=True, no_parameter_sampling=True,
     old_scripts_tests_certificates_CI_not_run=True, mathematical_verdict='No P0 or P1 found on the four frozen scopes')

#!/usr/bin/env python3
"""Independent symbolic review of the frozen local O-D6 obstruction note.

No author code is read or executed. No SG evaluator, recursion, parameter
sweep, old checker, imported repository module, or CI appears here. Only
literal AST data, exact affine one-layer moves, DFA finite transition
identities, exact collision equations, and named one-step proof edges.
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

ROOT = Path('/workspace/scratch/41e6a1a96562')
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, default=ROOT / 'open-math-research')
parser.add_argument('--manuscript', type=Path, default=ROOT / 'draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md')
parser.add_argument('--output-dir', type=Path, default=ROOT / 'reviewer_od6')
args = parser.parse_args()
REPO = args.repo
OUT = args.output_dir
COMMIT = '72d33fcc7e748547fafff40c010b604be76cd7a2'
DRAFT = args.manuscript
DRAFT_HASH = '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c'
HASHES = {
    'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md': '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'research/CRIM4_Q_D4_U1_OBSTRUCTION.md': '144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
    'research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md': 'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd',
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.run(['git', *args], cwd=REPO, check=True, capture_output=True).stdout

assert git('rev-parse', 'HEAD').decode().strip() == COMMIT
draft_bytes = DRAFT.read_bytes()
assert sha(draft_bytes) == DRAFT_HASH
draft_text = draft_bytes.decode()
source_hash_records = []
for path, required in HASHES.items():
    local_bytes = (REPO / path).read_bytes()
    pinned_bytes = git('show', f'{COMMIT}:{path}')
    assert local_bytes == pinned_bytes
    assert sha(local_bytes) == required
    source_hash_records.append({'path': path, 'sha256': sha(local_bytes), 'pinned_bytes_equal': True})

# AST literal extraction, with no import or execution of any repository code.
tree = ast.parse((REPO / 'research/crim4_family_automaton_check.py').read_text())
literal_nodes = {}
for node in tree.body:
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name):
                literal_nodes[target.id] = node.value
transitions = ast.literal_eval(literal_nodes['TRANSITIONS'])
acc_node = literal_nodes['ACCEPTING']
assert isinstance(acc_node, ast.Call) and isinstance(acc_node.func, ast.Name)
assert acc_node.func.id == 'frozenset' and len(acc_node.args) == 1
accepting = frozenset(ast.literal_eval(acc_node.args[0]))
assert len(transitions) == 17
assert accepting == {0, 1, 2, 4, 10, 14, 16}

def delta(state, word):
    for letter in word:
        assert letter in 'EN'
        state = transitions[state][{'E': 0, 'N': 1}[letter]]
    return state

# Affine coordinates are exact integer pairs (coefficient of d, constant).
ZERO = (0, 0)
ONE = (0, 1)

def aff(text):
    text = text.strip()
    if 'd' not in text:
        return (0, int(text))
    match = re.fullmatch(r'd([+-]\d+)?', text)
    assert match, text
    return (1, int(match[1] or '0'))

def tup(text):
    return tuple(aff(x) for x in text.strip().strip('()').split(','))

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])

def minimum(x, lower=3):
    assert x[0] >= 0
    return x[0] * lower + x[1]

def fmt(x):
    a, b = x
    if not a:
        return str(b)
    lead = 'd' if a == 1 else '-d' if a == -1 else str(a) + '*d'
    return lead + ('+' + str(b) if b > 0 else str(b) if b < 0 else '')

def show(position):
    return '(' + ','.join(map(fmt, position)) + ')'

def trim(position):
    position = tuple(position)
    while position and position[0] == ZERO:
        position = position[1:]
    return position

def one_layer(position, lower=3):
    """Direct translation of the three legal rules, no descendant traversal."""
    assert position and minimum(position[0], lower) > 0
    assert all(minimum(x, lower) >= 0 for x in position)
    raw = {}
    for index, coordinate in enumerate(position):
        if coordinate == ZERO:
            continue
        assert minimum(coordinate, lower) > 0, 'domain requires a split'
        q = list(position)
        q[index] = sub(coordinate, ONE)
        raw[f'D{index + 1}'] = trim(q)
    for index in range(len(position) - 1):
        raw[f'M{index + 1}{index + 2}'] = position[:index] + (add(position[index], position[index + 1]),) + position[index + 2:]
    raw['drop'] = position[:-1]
    return raw

def collision(left, right):
    """Solve all affine coordinate equalities over rationals, then intersect odd d>=3."""
    record = {'left': show(left), 'right': show(right)}
    if len(left) != len(right):
        return {**record, 'reason': 'different lengths', 'domain_intersection_empty': True}
    equations = [sub(x, y) for x, y in zip(left, right)]
    record['equations_equal_zero'] = [fmt(x) for x in equations]
    for a, b in equations:
        if a == 0 and b != 0:
            return {**record, 'reason': f'contradiction {b}=0', 'domain_intersection_empty': True}
    variable = [(a, b) for a, b in equations if a]
    if not variable:
        return {**record, 'reason': 'identical affine tuples', 'domain_intersection_empty': False}
    candidate = -Fraction(variable[0][1], variable[0][0])
    record['candidate_d'] = str(candidate)
    if any(a * candidate + b != 0 for a, b in equations):
        return {**record, 'reason': 'inconsistent simultaneous equations', 'domain_intersection_empty': True}
    in_domain = candidate.denominator == 1 and candidate >= 3 and candidate.numerator % 2 == 1
    return {**record, 'reason': 'exact candidate in domain' if in_domain else 'exact candidate outside odd d>=3', 'domain_intersection_empty': not in_domain}

def finite_word(position):
    assert all(a == 0 and b >= 0 for a, b in position)
    return ''.join('E' * b + 'N' for a, b in position)

def profile(position):
    indices = [i for i, (a, b) in enumerate(position) if a]
    if not indices:
        word = finite_word(position)
        return {'constant_word': word, 'state': delta(0, word)}
    assert len(indices) == 1
    i = indices[0]
    a, b = position[i]
    assert a == 1
    u = finite_word(position[:i])
    v = 'N' + finite_word(position[i + 1:])
    seed_length = 3 + b
    assert seed_length >= 0
    q = delta(0, u)
    r = delta(q, 'E' * seed_length)
    ee = delta(r, 'EE')
    assert ee == r, (show(position), r, ee)
    return {'u': u, 'b': b, 'q': q, 'seed_length': seed_length, 'r': r, 'ee_state': ee, 'v': v, 'state': delta(r, v), 'proof_domain': 'd=3+2k, integer k>=0'}

SOURCES = {
    'A': tup('2,0,0,0,d+1'),
    'E': tup('3,0,0,0,d-1,0'),
    'B': tup('3,0,0,0,d,1'),
    'M': tup('1,2,0,0,0,d,1'),
    'K': tup('1,1,1,0,0,0,d,1'),
    'U': tup('1,1,1,0,0,0,d,1,1'),
}
EXPECTED_COUNTS = {'A': (7, 4, 6), 'E': (8, 4, 6), 'B': (9, 6, 15), 'M': (11, 8, 28), 'K': (13, 10, 45), 'U': (15, 12, 66)}

sections = {}
current = None
for line in draft_text.splitlines():
    match = re.match(r'## (\d+)\.', line)
    if match:
        current = int(match[1])
        sections[current] = []
    elif current is not None:
        sections[current].append(line)

def labels(cell):
    return re.findall(r'D\d+|M\d+|drop', cell)

claimed_tables = {}
for number, family in zip(range(2, 8), SOURCES):
    rows = []
    for line in sections[number]:
        if not line.startswith('| '):
            continue
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        child = re.search(r'\(([^()]*)\)', cells[1]) if len(cells) >= 3 else None
        if child and re.fullmatch(r'[0123d+,\-\s]+', child[1]):
            rows.append({'operations': labels(cells[0]), 'child': tup(child[1]), 'claimed_state': int(cells[2]), 'claim_text': cells[3]})
    claimed_tables[family] = rows

claimed_profiles = {}
current_family = None
for line in sections[8]:
    match = re.match(r'### (\w+) profiles', line)
    if match:
        current_family = match[1]
        claimed_profiles[current_family] = []
    elif current_family and line.startswith('| '):
        cells = [cell.strip().strip('`') for cell in line.strip('|').split('|')]
        if not labels(cells[0]):
            continue
        if cells[1].startswith('constant'):
            word = re.search(r'([EN]+)', cells[1])[1]
            claimed_profiles[current_family].append({'operations': labels(cells[0]), 'constant_word': word, 'state': int(cells[6])})
        else:
            claimed_profiles[current_family].append({'operations': labels(cells[0]), 'u': cells[1], 'q': int(cells[2]), 'seed_length': int(cells[3]), 'r': int(cells[4]), 'v': cells[5], 'state': int(cells[6])})

table_records = {}
all_raw = {}
variable_count = constant_count = pair_count = raw_count = distinct_count = 0
for family, source in SOURCES.items():
    raw = one_layer(source)
    all_raw[family] = raw
    groups = defaultdict(list)
    for operation, child in raw.items():
        groups[child].append(operation)
    rows = claimed_tables[family]
    assert len(rows) == len(groups)
    claimed_operations = [op for row in rows for op in row['operations']]
    assert len(claimed_operations) == len(set(claimed_operations))
    assert set(claimed_operations) == set(raw)
    row_records = []
    assert len(claimed_profiles[family]) == len(rows)
    for row, stated_profile in zip(rows, claimed_profiles[family]):
        child = row['child']
        assert set(row['operations']) == set(groups[child])
        assert all(raw[op] == child for op in row['operations'])
        observed = profile(child)
        assert observed['state'] == row['claimed_state']
        assert stated_profile['operations'] == row['operations']
        for key, stated in stated_profile.items():
            if key != 'operations':
                assert observed[key] == stated, (family, row, key, observed[key], stated)
        variable_count += int('u' in observed)
        constant_count += int('constant_word' in observed)
        row_records.append({'operations': row['operations'], 'child': show(child), 'dfa_profile': observed, 'accepting': observed['state'] in accepting, 'claim_text': row['claim_text']})
    comparisons = [collision(x['child'], y['child']) for x, y in itertools.combinations(rows, 2)]
    assert all(record['domain_intersection_empty'] for record in comparisons)
    assert (len(raw), len(rows), len(comparisons)) == EXPECTED_COUNTS[family]
    raw_count += len(raw)
    distinct_count += len(rows)
    pair_count += len(comparisons)
    table_records[family] = {'source': show(source), 'source_profile': profile(source), 'raw_count': len(raw), 'distinct_count': len(rows), 'pair_count': len(comparisons), 'rows': row_records, 'affine_collision_equations': comparisons}
assert (raw_count, distinct_count, pair_count, variable_count, constant_count) == (63, 44, 166, 43, 1)

# Literal proof replies: all operations are applied afresh by the independent
# rule implementation. Names identify proof contracts, not computed SG data.
edge_specs = [
    ('B.D5', all_raw['B']['D5'], 'D6', SOURCES['E'], 'E=1; even d-1>=2'),
    ('B.drop', all_raw['B']['drop'], 'D1', tup('2,0,0,0,d'), 'Jold=1; positive odd d>=3'),
    ('M.D2', all_raw['M']['D2'], 'D1', tup('1,0,0,0,d,1'), 'F3=2; positive odd d>=3'),
    ('M.D6', all_raw['M']['D6'], 'D6', tup('1,2,0,0,0,d-2,1'), 'M(d-2)=2 by lower-rank induction; odd d-2>=1'),
    ('M.D7', all_raw['M']['D7'], 'D1', tup('2,0,0,0,d,0'), 'Kold=2; odd d>=3'),
    ('M.zero_merges', all_raw['M']['M23'], 'D1', tup('2,0,0,d,1'), 'Dold=2; odd d>=3'),
    ('M.M67', all_raw['M']['M67'], 'D1', SOURCES['A'], 'A=2; even d+1>=4'),
    ('K.D1', all_raw['K']['D1'], 'D1', tup('1,0,0,0,d,1'), 'F3=2; positive odd d>=3'),
    ('K.drop', all_raw['K']['drop'], 'D1', tup('1,1,0,0,0,d'), 'Lold=2; positive odd d>=3'),
    ('K decisive edge', SOURCES['K'], 'M23', SOURCES['M'], 'M=2; odd d>=3'),
    ('U terminal edge', SOURCES['U'], 'drop', SOURCES['K'], 'K avoids two; does not transfer M=2 through two edges'),
    ('O local D6 identification', tup('1,1,1,0,0,1,d,1,1'), 'D6', SOURCES['U'], 'literal source identification'),
]
edge_records = []
for label, source, operation, target, contract in edge_specs:
    actual = one_layer(source)[operation]
    assert actual == target
    edge_records.append({'label': label, 'source': show(source), 'operation': operation, 'target': show(target), 'contract_and_domain': contract, 'legal_for_all_odd_d_ge_3': True})

# Actual base: two independent constructions of partition conjugation.
m1 = tup('1,2,0,0,0,1,1')
base_target = tup('1,1,4,0,1')
word = finite_word(m1)
target_word = finite_word(base_target)
conjugate_word = word[::-1].translate(str.maketrans('EN', 'NE'))
assert word == 'ENEENNNNENEN'
assert target_word == 'ENENEEEENNEN'
assert conjugate_word == target_word

def bottom_rows(position):
    out = []
    total = 0
    for a, b in position:
        assert a == 0
        total += b
        out.append(total)
    return out

rows = bottom_rows(m1)
columns_desc = [sum(length >= i for length in rows) for i in range(1, max(rows) + 1)]
conjugate_bottom_rows = columns_desc[::-1]
assert conjugate_bottom_rows == bottom_rows(base_target)
conjugation = {'source': show(m1), 'word': word, 'reverse_exchange_word': conjugate_word, 'target': show(base_target), 'target_word': target_word, 'source_bottom_rows': rows, 'source_column_heights': columns_desc, 'conjugate_bottom_rows': conjugate_bottom_rows, 'accepted_base_contract': 'S2 (3.1): even c>=4 and q>=0; here c=4,q=0'}

# Formal domain and rank algebra, no parameter enumeration.
# Set d=2n+1. d>=3 means n>=1; d-2=2(n-1)+1 and n-1>=0.
rank_check = {'rank': '(d-1)/2', 'step_domain': 'd=2n+1, integer n>=1', 'reply_parameter': 'd-2=2(n-1)+1', 'rank_drop': 1, 'base': 'n=0,d=1', 'boundary_reply': '(1,2,0,0,0,2,1) --D6--> (1,2,0,0,0,1,1)', 'all_imported_odd_calls': 'd>=3', 'A_parameter': 'd+1 even >=4', 'E_parameter': 'd-1 even >=2'}
assert one_layer(tup('1,2,0,0,0,2,1'))['D6'] == m1
assert one_layer(tup('1,1,1,0,0,0,1,1'), lower=1)['M23'] == m1

# Verify the exact finite logical proof obligations; no value function or
# mex algorithm is implemented. DFA supplies zero only; positive values
# enter solely through accepted contracts or the stated symbolic proof.
def row_state(family, op):
    return profile(all_raw[family][op])['state']

assert all(row_state('A', op) in accepting for op in ('D1', 'M12', 'drop'))
assert all(row['dfa_profile']['state'] in accepting for row in table_records['E']['rows'])
assert all(row_state('B', op) in accepting for op in ('D1', 'D6', 'M12', 'M56'))
assert all(row_state('M', op) in accepting for op in ('D1', 'drop'))
proof_ledger = {
    'A': {'zero_rows': ['D1', 'M12/M23/M34/M45', 'drop'], 'one_witness': 'D5=Jold(d)', 'all_options_exactly_in': [0, 1], 'deduced_value': 2},
    'E': {'all_four_distinct_rows_zero': True, 'zero_witness': 'D1', 'deduced_value': 1},
    'B': {'zero_rows': ['D1', 'D6', 'M12/M23/M34/M45', 'M56'], 'nonzero_rows_avoid_one_by_one_step': {'D5': 'E(d)=1', 'drop': 'Jold(d)=1'}, 'deduced_value': 1},
    'M': {'zero_rows': ['D1', 'drop'], 'one_witness': 'M12=B(d)', 'remaining_five_rows_avoid_two_by_one_step': {'D2': 'F3(d)', 'D6': 'M(d-2)', 'D7': 'Kold(d)', 'M23/M34/M45/M56': 'Dold(d)', 'M67': 'A(d)'}, 'actual_base': 'conjugate of S2(c=4,q=0)', 'deduced_value': 2, 'domain': 'all odd d>=1'},
    'K': {'decisive_move': 'M23 -> M(d)=2', 'deduced_statement': 'G(K(d)) != 2'},
}
u_p = []
u_unknown = []
for row in table_records['U']['rows']:
    if row['accepting']:
        u_p.append(row['operations'])
    elif row['operations'] != ['drop']:
        u_unknown.append(row['operations'])
assert u_p == [['D7'], ['D9'], ['M23'], ['M34', 'M45', 'M56', 'M67'], ['M89']]
assert u_unknown == [['D1'], ['D2'], ['D3'], ['D8'], ['M12'], ['M78']]
scope = {'U_zero_groups': u_p, 'U_exact_positive_values_unassigned': u_unknown, 'U_drop_excludes_two': True, 'U_SG_one_witness_established_here': False, 'U_avoids_two_proved': False, 'O_avoids_two_obligations_removed': 0}

observations = {
    'review_basis': {'commit': COMMIT, 'draft_sha256': DRAFT_HASH, 'author_checker_read': False, 'author_checker_executed': False, 'old_checker_executed': False, 'parameter_sampling': False, 'SG_evaluation': False, 'recursive_tree_expansion': False},
    'sources': source_hash_records,
    'dfa': {'transitions': transitions, 'accepting': sorted(accepting)},
    'counts': {'raw_operations': raw_count, 'distinct_rows': distinct_count, 'pairwise_affine_equation_checks': pair_count, 'variable_EE_profiles': variable_count, 'constant_words': constant_count, 'literal_proof_edges_and_identifications': len(edge_records)},
    'tables': table_records,
    'literal_edges': edge_records,
    'actual_base_conjugation': conjugation,
    'induction_rank': rank_check,
    'proof_obligation_ledger': proof_ledger,
    'scope': scope,
    'result': 'All independently reconstructed obligations agree with the frozen manuscript; the U-D6 exclusion remains open.',
}
OUT.mkdir(parents=True, exist_ok=True)
output = OUT / 'independent_observations.json'
output.write_text(json.dumps(observations, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'counts': observations['counts'], 'per_family': {k: {f: v[f] for f in ('raw_count', 'distinct_count', 'pair_count')} for k, v in table_records.items()}, 'U_unassigned': u_unknown, 'result': observations['result'], 'observations_sha256': sha(output.read_bytes())}, ensure_ascii=False, indent=2))

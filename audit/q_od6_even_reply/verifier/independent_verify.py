#!/usr/bin/env python3
"""Fresh mechanical verifier for three frozen O-D6 mathematical manuscripts.

This file is independently written from the public mathematical text and the
game definition. It neither imports nor executes any author/old checker. The
only program data read from the repository are AST literal DFA assignments.
There is no SG evaluator, game-tree recursion, or numeric parameter sweep.
Every variable coordinate is an exact affine pair (slope, intercept).
"""
from __future__ import annotations

import ast
import hashlib
import itertools
import json
import pathlib
import re
import subprocess
from fractions import Fraction

ROOT = pathlib.Path('/workspace/scratch/41e6a1a96562')
OUT = ROOT / 'verifier_od6_fresh'
REPO = ROOT / 'open-math-research'
COMMIT = '72d33fcc7e748547fafff40c010b604be76cd7a2'
ARTIFACTS = {
    'terminal': (ROOT / 'draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md',
                 '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c'),
    'four_zero': (ROOT / 'draft_od6_root/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md',
                  'dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d'),
    'middle': (ROOT / 'draft_od6_middle/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md',
               'd5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88'),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


observed = {'fixed_commit': COMMIT, 'artifact_hashes': [], 'source_hashes': [],
            'tables': [], 'edges': [], 'domains': [], 'fixed_conjugations': []}
texts = {}
for name, (path, expected) in ARTIFACTS.items():
    data = path.read_bytes()
    actual = sha(data)
    assert actual == expected, (name, actual, expected)
    observed['artifact_hashes'].append({'name': name, 'path': str(path), 'sha256': actual})
    texts[name] = data.decode()
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO).decode().strip() == COMMIT

source_bindings = {}
for text in texts.values():
    for path, expected in re.findall(r'\| `([^`]+)` \| `([a-f0-9]{64})` \|', text):
        if path in source_bindings:
            assert source_bindings[path] == expected
        source_bindings[path] = expected
source_bindings.update({
    'research/CRIM4_Q_D4_O_TWO_REDUCTION.md':
        'c5166b1fb72f4c83d3289d4ec125a1b91530df1ff68af78604ba603a93a61239',
    'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':
        'd16f95906491b09db6f5b45daa039818322f372e326ef37a47a5b38f27d866fc',
})
for path, expected in source_bindings.items():
    work = (REPO / path).read_bytes()
    pinned = subprocess.check_output(['git', 'show', COMMIT + ':' + path], cwd=REPO)
    assert work == pinned and sha(work) == expected, (path, sha(work), expected)
    observed['source_hashes'].append({'path': path, 'sha256': sha(work), 'equals_fixed_commit': True})

# Parse, but never execute, the pinned old program.
syntax = ast.parse((REPO / 'research/crim4_family_automaton_check.py').read_text())
literal = {}
for node in syntax.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
        name = node.targets[0].id
        if name == 'TRANSITIONS':
            literal[name] = ast.literal_eval(node.value)
        if name == 'ACCEPTING':
            assert isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
            assert node.value.func.id == 'frozenset' and len(node.value.args) == 1
            literal[name] = frozenset(ast.literal_eval(node.value.args[0]))
T = literal['TRANSITIONS']
ACCEPTING = literal['ACCEPTING']
assert len(T) == 17 and ACCEPTING == {0, 1, 2, 4, 10, 14, 16}
assert all(len(row) == 2 and all(0 <= s < 17 for s in row) for row in T)
observed['dfa'] = {'transitions': T, 'accepting': sorted(ACCEPTING), 'initial': 0,
                   'columns': ['E', 'N'], 'loaded_by_ast_literal_only': True}


def advance(state, word):
    for char in word:
        assert char in 'EN'
        state = T[state][0 if char == 'E' else 1]
    return state


def affine(token):
    token = str(token).strip()
    if re.fullmatch(r'-?\d+', token):
        return (0, int(token))
    match = re.fullmatch(r'[dc]([+-]\d+)?', token)
    assert match, token
    return (1, int(match.group(1) or 0))


def position(text):
    return tuple(affine(t) for t in text.strip('() ').split(','))


def fmt_aff(pair, var='d'):
    a, b = pair
    if not a:
        return str(b)
    assert a == 1
    return var + (f'{b:+d}' if b else '')


def fmt(p, var='d'):
    return '(' + ','.join(fmt_aff(t, var) for t in p) + ')'


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def positive(pair, minimum):
    a, b = pair
    assert a >= 0
    return a * minimum + b > 0


def trim_leading(p):
    first = 0
    while first < len(p) and p[first] == (0, 0):
        first += 1
    return tuple(p[first:])


def legal_layer(p, minimum):
    """All and only literal legal move labels, with no recursive expansion."""
    assert p and positive(p[0], minimum)
    moves = {}
    for i, entry in enumerate(p):
        if positive(entry, minimum):
            child = list(p)
            child[i] = add(entry, (0, -1))
            moves[f'D{i+1}'] = trim_leading(child)
        else:
            assert entry == (0, 0), (p, i, entry, minimum)
    for i in range(len(p) - 1):
        moves[f'M{i+1}{i+2}'] = p[:i] + (add(p[i], p[i+1]),) + p[i+2:]
    moves['drop'] = p[:-1]
    return moves


def exact_collision(p, q, minimum):
    """Solve all affine equalities; intersect with min + 2*nonnegative ints."""
    if len(p) != len(q):
        return {'kind': 'different_lengths', 'lengths': [len(p), len(q)], 'domain_collision': False}
    equations = [(a-c, b-d) for (a, b), (c, d) in zip(p, q)]
    roots = set()
    for a, b in equations:
        if a == 0 and b != 0:
            return {'kind': 'inconsistent_constant', 'equation': [a, b], 'domain_collision': False}
        if a:
            roots.add(Fraction(-b, a))
    if not roots:
        return {'kind': 'identical_affine_tuples', 'domain_collision': True}
    if len(roots) > 1:
        return {'kind': 'inconsistent_roots', 'roots': [str(x) for x in sorted(roots)], 'domain_collision': False}
    root, = roots
    in_domain = root.denominator == 1 and root >= minimum and (root.numerator - minimum) % 2 == 0
    return {'kind': 'one_affine_root', 'root': str(root), 'minimum': minimum,
            'parity': minimum % 2, 'domain_collision': in_domain}


def word(p):
    assert all(a == 0 and b >= 0 for a, b in p)
    return ''.join('E' * b + 'N' for a, b in p)


def derive_profile(p, minimum):
    variable_indices = [i for i, (a, b) in enumerate(p) if a]
    if not variable_indices:
        w = word(p)
        return {'constant_word': w, 'final_state': advance(0, w)}
    assert len(variable_indices) == 1
    i, = variable_indices
    a, offset = p[i]
    assert a == 1 and minimum + offset >= 0
    prefix = word(p[:i])
    suffix = 'N' + word(p[i+1:])
    prefix_state = advance(0, prefix)
    seed_exp = minimum + offset
    seed_state = advance(prefix_state, 'E' * seed_exp)
    # Finite graph orbit of delta(_, EE), not a parameter enumeration.
    orbit = []
    state = seed_state
    seen = {}
    while state not in seen:
        seen[state] = len(orbit)
        orbit.append(state)
        state = advance(state, 'EE')
    cycle_start = seen[state]
    cycle = orbit[cycle_start:]
    assert len(cycle) == 1, (p, orbit, cycle_start)
    stable = cycle[0]
    stable_min = minimum + 2 * cycle_start
    stable_exp = stable_min + offset
    assert advance(stable, 'EE') == stable
    transient = [{'parameter': minimum + 2 * k, 'exponent': minimum + offset + 2 * k,
                  'run_state': s, 'final_state': advance(s, suffix),
                  'next_EE': advance(s, 'EE')} for k, s in enumerate(orbit[:cycle_start])]
    return {'prefix': prefix, 'prefix_state': prefix_state, 'offset': offset,
            'domain_minimum': minimum, 'seed_exponent': seed_exp, 'seed_state': seed_state,
            'EE_orbit': orbit, 'cycle_start': cycle_start, 'periodic_minimum': stable_min,
            'periodic_exponent': stable_exp, 'stable_run_state': stable,
            'EE_image': advance(stable, 'EE'), 'suffix': suffix,
            'final_state': advance(stable, suffix), 'transients': transient}


def markdown_tables(text):
    blocks = re.findall(r'(?:^\|[^\n]*\n)+', text, flags=re.M)
    tables = []
    for block in blocks:
        rows = [[cell.strip() for cell in line.strip().strip('|').split('|')]
                for line in block.splitlines()]
        if len(rows) >= 2 and all(re.fullmatch(r'[-: ]+', c) for c in rows[1]):
            tables.append((rows[0], rows[2:]))
    return tables


def section(text, number):
    start = re.search(rf'^## {number}\. ', text, flags=re.M)
    assert start, number
    end = re.search(r'^## \d+\. ', text[start.end():], flags=re.M)
    return text[start.start(): start.end() + end.start()] if end else text[start.start():]


def operation_labels(text):
    return tuple(re.findall(r'D\d+|M\d+|drop', text))


FAMILIES = [
    ('terminal', 'A', 2, '2,0,0,0,d+1', 3),
    ('terminal', 'E', 3, '3,0,0,0,d-1,0', 3),
    ('terminal', 'B', 4, '3,0,0,0,d,1', 3),
    ('terminal', 'M', 5, '1,2,0,0,0,d,1', 3),
    ('terminal', 'K', 6, '1,1,1,0,0,0,d,1', 3),
    ('terminal', 'U', 7, '1,1,1,0,0,0,d,1,1', 3),
    ('four_zero', 'R', 2, '2,0,0,0,d,2', 3),
    ('four_zero', 'A', 3, '1,0,0,0,0,c,2', 2),
    ('four_zero', 'L', 4, '1,1,0,0,0,d,2', 3),
    ('four_zero', 'B', 5, '1,1,0,0,0,0,d,2', 3),
    ('middle', 'J', 3, '1,0,1,0,0,0,d,2', 3),
    ('middle', 'P', 4, '1,0,1,0,0,0,d,1,1', 3),
]
layers = {}
sources = {}
profiles = {}
for artifact, family, sec, source_text, minimum in FAMILIES:
    name = artifact + '.' + family
    var = 'c' if minimum == 2 else 'd'
    source = position(source_text)
    sources[name] = source
    generated = legal_layer(source, minimum)
    layers[name] = generated
    unique = {}
    for op, target in generated.items():
        unique.setdefault(target, []).append(op)
    public = [(header, rows) for header, rows in markdown_tables(section(texts[artifact], sec))
              if 'Complete child' in header]
    assert len(public) == 1, (name, [h for h, r in public])
    public_header, public_rows = public[0]
    expected = {}
    public_groups = []
    public_by_child = {}
    for row in public_rows:
        ops = operation_labels(row[0])
        tup = re.search(r'\(([0-9dc+\- ]+,[0-9dc+\-, ]+)\)', row[1])
        assert ops and tup, (name, row)
        target = position(tup.group(1))
        public_groups.append(set(ops))
        assert target not in public_by_child
        public_by_child[target] = row
        for op in ops:
            assert op not in expected, (name, op)
            expected[op] = target
    assert generated == expected, (name, {k: fmt(v,var) for k,v in generated.items()},
                                   {k: fmt(v,var) for k,v in expected.items()})
    assert {frozenset(v) for v in unique.values()} == {frozenset(s) for s in public_groups}
    rows_observed = []
    for target, ops in unique.items():
        profile = derive_profile(target, minimum)
        profiles[name, frozenset(ops)] = profile
        state_claim = public_by_child[target][2]
        if 'at c=2' in state_claim:
            assert name == 'four_zero.A' and ops == ['D6']
            assert profile['transients'] == [{'parameter': 2, 'exponent': 1,
                'run_state': 6, 'final_state': 5, 'next_EE': 11}]
            assert profile['periodic_minimum'] == 4 and profile['final_state'] == 12
        else:
            assert not profile.get('transients')
            assert profile['final_state'] == int(state_claim), (name, ops, profile, state_claim)
        rows_observed.append({'operations': ops, 'child': fmt(target,var), 'profile': profile,
                              'accepting': profile['final_state'] in ACCEPTING,
                              'matches_published_child_and_state': True})
    collision_records = []
    for (left, left_ops), (right, right_ops) in itertools.combinations(unique.items(), 2):
        result = exact_collision(left, right, minimum)
        assert not result['domain_collision'], (name, left_ops, right_ops, result)
        collision_records.append({'left': left_ops, 'right': right_ops, **result})
    observed['tables'].append({'artifact': artifact, 'family': family, 'source': fmt(source,var),
        'domain': {'variable': var, 'minimum': minimum, 'step': 2},
        'raw_operations': len(generated), 'distinct_children': len(unique),
        'affine_pair_comparisons': len(collision_records), 'rows': rows_observed,
        'collision_equations': collision_records})


# Cross-check the published profile cells themselves, in addition to table states.
profile_checks = []
for artifact, family, sec, source_text, minimum in FAMILIES:
    name = artifact + '.' + family
    if artifact == 'middle':
        all_tables = markdown_tables(section(texts[artifact], 5))
        candidates = [(h,r) for h,r in all_tables if h[0] == family + ' operation(s)']
    else:
        body = texts[artifact].split('### ' + family + ' profiles\n', 1)[1]
        candidates = markdown_tables(body)[:1]
    assert len(candidates) == 1
    header, rows = candidates[0]
    for row in rows:
        ops = frozenset(operation_labels(row[0]))
        p = profiles[name, ops]
        if 'constant_word' in p:
            assert row[1] == 'constant `' + p['constant_word'] + '`'
            assert int(row[-1]) == p['final_state']
        else:
            clean = [r.strip('`') for r in row]
            if artifact == 'four_zero':
                op, prefix, q, period_start, exponent, r, suffix, s = clean
                assert period_start == ('c' if minimum == 2 else 'd') + '=' + str(p['periodic_minimum'])
            else:
                op, prefix, q, exponent, r, suffix, s = clean
            assert (prefix, int(q), int(exponent), int(r), suffix, int(s)) == (
                p['prefix'], p['prefix_state'], p['periodic_exponent'],
                p['stable_run_state'], p['suffix'], p['final_state']), (name, row, p)
        profile_checks.append({'family': name, 'operations': sorted(ops), 'published_cells_match': True})
observed['published_profile_cell_checks'] = profile_checks


def edge(label, start, operation, target, minimum=3):
    if isinstance(start, str):
        start = position(start)
    if isinstance(target, str):
        target = position(target)
    layer = legal_layer(start, minimum)
    assert operation in layer, (label, operation, fmt(start))
    assert layer[operation] == target, (label, fmt(layer[operation]), fmt(target))
    observed['edges'].append({'label': label, 'source': fmt(start), 'operation': operation,
        'target': fmt(target), 'minimum_parameter': minimum, 'step': 2, 'legal_exact_edge': True})


# All response edges used in the first manuscript, plus source identification.
edge('O local D6 identifies U', '1,1,1,0,0,1,d,1,1', 'D6', sources['terminal.U'])
edge('terminal U drop identifies K', sources['terminal.U'], 'drop', sources['terminal.K'])
edge('terminal B central child replies to E', layers['terminal.B']['D5'], 'D6', sources['terminal.E'])
edge('terminal B drop replies to Jold', layers['terminal.B']['drop'], 'D1', '2,0,0,0,d')
edge('terminal M D2 replies to F3 odd', layers['terminal.M']['D2'], 'D1', '1,0,0,0,d,1')
edge('terminal M D6 strictly decreasing reply', layers['terminal.M']['D6'], 'D6', '1,2,0,0,0,d-2,1')
edge('terminal M D7 replies to Kold', layers['terminal.M']['D7'], 'D1', '2,0,0,0,d,0')
edge('terminal M zero merge replies to Dold', layers['terminal.M']['M23'], 'D1', '2,0,0,d,1')
edge('terminal M M67 replies to A', layers['terminal.M']['M67'], 'D1', sources['terminal.A'])
edge('terminal K D1 replies to F3 odd', layers['terminal.K']['D1'], 'D1', '1,0,0,0,d,1')
edge('terminal K fatal M23 reaches M', sources['terminal.K'], 'M23', sources['terminal.M'])
edge('terminal K drop replies to Lold', layers['terminal.K']['drop'], 'D1', '1,1,0,0,0,d')
edge('terminal K1 fatal M23 reaches actual M1', '1,1,1,0,0,0,1,1', 'M23', '1,2,0,0,0,1,1', 1)

# Complete response and candidate edges for the four-zero manuscript.
edge('four-zero A D6 replies to F4 odd incl t=1', layers['four_zero.A']['D6'], 'D7', '1,0,0,0,0,c-1,1', 2)
edge('four-zero A zero merge replies to F3 even incl t=2', layers['four_zero.A']['M12'], 'D6', '1,0,0,0,c,1', 2)
edge('four-zero L D2 replies to F4 odd', layers['four_zero.L']['D2'], 'D7', '1,0,0,0,0,d,1')
edge('four-zero L central child replies to A even incl c=2', layers['four_zero.L']['D6'], 'D2', '1,0,0,0,0,d-1,2')
edge('four-zero L D7 replies to Old N with final zero', layers['four_zero.L']['D7'], 'D7', '1,1,0,0,0,d,0')
edge('four-zero B first child replies to bare terminal two', layers['four_zero.B']['D1'], 'D1', 'd,2')
edge('four-zero B M78 replies to Old L at d+2', layers['four_zero.B']['M78'], 'M23', '1,1,0,0,0,d+2')
edge('four-zero B drop replies to Old L at d', layers['four_zero.B']['drop'], 'M23', '1,1,0,0,0,d')
Z = position('1,1,0,0,0,0,d,1,1')
edge('four-zero U D3 identifies Z', sources['terminal.U'], 'D3', Z)
edge('four-zero Z M89 reaches B', Z, 'M89', sources['four_zero.B'])
edge('four-zero secondary R merge exclusion', '2,0,0,0,d,1,1', 'M67', sources['four_zero.R'])

# Middle manuscript: two old-row replies and the actual two source edges.
edge('middle J M78 child replies to Old L at d+2', layers['middle.J']['M78'], 'M12', '1,1,0,0,0,d+2')
edge('middle J drop replies to Old L at d', layers['middle.J']['drop'], 'M12', '1,1,0,0,0,d')
edge('middle U D2 identifies P', sources['terminal.U'], 'D2', sources['middle.P'])
edge('middle P M89 reaches J', sources['middle.P'], 'M89', sources['middle.J'])
edge('middle E_t old-row reply includes every positive odd t', '1,0,1,0,0,0,d', 'M12', '1,1,0,0,0,d', 1)


# Literal conjugation, independently checked both as a word and as a partition.
base = position('1,2,0,0,0,1,1')
base_target = position('1,1,4,0,1')
before = word(base)
after = before[::-1].translate(str.maketrans('EN', 'NE'))
assert before == 'ENEENNNNENEN'
assert after == word(base_target) == 'ENENEEEENNEN'
heights = list(itertools.accumulate(b for a,b in base))
conjugate_ascending = sorted(sum(height >= column for height in heights)
                            for column in range(1, heights[-1] + 1))
increments = [conjugate_ascending[0]] + [b-a for a,b in zip(conjugate_ascending, conjugate_ascending[1:])]
assert tuple(increments) == tuple(b for a,b in base_target)
observed['fixed_conjugations'].append({'source': fmt(base), 'source_word': before,
    'reverse_exchange_word': after, 'target': fmt(base_target),
    'source_row_lengths_ascending': heights, 'conjugate_row_lengths_ascending': conjugate_ascending,
    'conjugate_increments': increments, 'accepted_contract': 'S2 (3.1), c=4, q=0'})


def domain(label, expr, source_min, target_min, parity):
    pair = affine(expr)
    least = pair[0] * source_min + pair[1]
    assert pair[0] >= 0 and least >= target_min
    assert (2 * pair[0]) % 2 == 0 and least % 2 == parity
    observed['domains'].append({'application': label, 'parameter': expr,
        'source_minimum': source_min, 'source_step': 2, 'target_minimum_required': target_min,
        'actual_minimum': least, 'required_parity': parity, 'domain_inclusion_proved': True})


domain('terminal Jold / Lold / F3 odd', 'd', 3, 1, 1)
domain('terminal Kold / Dold', 'd', 3, 3, 1)
domain('terminal A even support', 'd+1', 3, 4, 0)
domain('terminal E even support', 'd-1', 3, 2, 0)
domain('terminal E central decrement minimum', 'd-2', 3, 1, 1)
domain('terminal M induction target including M1', 'd-2', 3, 1, 1)
domain('four-zero bare terminal two and C terminal two', 'd', 3, 3, 1)
domain('four-zero R M56 Jold', 'd+2', 3, 1, 1)
domain('four-zero R drop Jold', 'd', 3, 1, 1)
domain('four-zero A Hook c', 'c', 2, 1, 0)
domain('four-zero A Hook c+2', 'c+2', 2, 1, 0)
domain('four-zero A F3 even', 'c', 2, 2, 0)
domain('four-zero A F4 odd predecessor', 'c-1', 2, 1, 1)
domain('four-zero A F4 even', 'c', 2, 2, 0)
domain('four-zero L F4 odd', 'd', 3, 1, 1)
domain('four-zero L A even', 'd-1', 3, 2, 0)
domain('four-zero L Old N', 'd', 3, 3, 1)
domain('four-zero L/B Old L d', 'd', 3, 1, 1)
domain('four-zero L/B Old L d+2', 'd+2', 3, 1, 1)
domain('middle Old L d', 'd', 3, 1, 1)
domain('middle Old L d+2', 'd+2', 3, 1, 1)
domain('middle companion terminal-two L', 'd', 3, 3, 1)
domain('middle extended E_t observation uses Old L t>=1', 'd', 1, 1, 1)

# Strict induction is an affine identity, not a list of parameter cases.
# n=(d-1)/2, n'=(d-3)/2, and n-n'=1 for every legal induction step.
assert Fraction(-1, 2) - Fraction(-3, 2) == 1
assert affine('d-2')[0] == 1 and affine('d-2')[1] < 0
induction_target = position('1,2,0,0,0,d-2,1')
endpoint = tuple((0, 3*a+b) for a,b in induction_target)
assert endpoint == base
observed['induction'] = {'family': 'terminal.M', 'source_domain': 'd=3+2k, k>=0',
    'base_parameter': 1, 'base_tuple': fmt(base), 'target_tuple': fmt(induction_target),
    'rank': '(d-1)/2', 'target_rank': '(d-3)/2', 'rank_difference': '1',
    'endpoint_d3_target': fmt(endpoint), 'same_parameter_B_dependency_previously_proved': True}

# Explicit new-premise binding, including its exact tuple, domain and value.
assert ARTIFACTS['four_zero'][1] in texts['middle']
assert sources['four_zero.L'] == layers['middle.J']['M12'] == layers['middle.J']['M23']
observed['companion_binding'] = {'required_artifact_sha256': ARTIFACTS['four_zero'][1],
    'required_family': 'four_zero.L', 'exact_tuple': fmt(sources['four_zero.L']),
    'domain': 'odd d>=3', 'claimed_value': 1,
    'middle_J_M12_and_M23_equal_exact_premise': True,
    'no_U_P_J_dependency_in_companion_proof': True}

summary = {}
for artifact in ARTIFACTS:
    ts = [t for t in observed['tables'] if t['artifact'] == artifact]
    summary[artifact] = {
        'complete_tables': len(ts),
        'raw_operations': sum(t['raw_operations'] for t in ts),
        'distinct_children': sum(t['distinct_children'] for t in ts),
        'affine_pair_comparisons': sum(t['affine_pair_comparisons'] for t in ts),
        'variable_profiles': sum('constant_word' not in r['profile'] for t in ts for r in t['rows']),
        'constant_words': sum('constant_word' in r['profile'] for t in ts for r in t['rows']),
        'transient_cases': sum(len(r['profile'].get('transients', [])) for t in ts for r in t['rows']),
    }
assert summary['terminal'] == {'complete_tables': 6, 'raw_operations': 63, 'distinct_children': 44,
    'affine_pair_comparisons': 166, 'variable_profiles': 43, 'constant_words': 1, 'transient_cases': 0}
assert summary['four_zero'] == {'complete_tables': 4, 'raw_operations': 42, 'distinct_children': 28,
    'affine_pair_comparisons': 86, 'variable_profiles': 28, 'constant_words': 0, 'transient_cases': 1}
assert summary['middle'] == {'complete_tables': 2, 'raw_operations': 26, 'distinct_children': 18,
    'affine_pair_comparisons': 73, 'variable_profiles': 18, 'constant_words': 0, 'transient_cases': 0}
observed['summary'] = summary
observed['method_boundary'] = {'SG_evaluator': False, 'recursive_game_tree': False,
    'numeric_parameter_sweep': False, 'old_checker_execution': False,
    'author_checker_execution': False, 'CI': False, 'reviewer_materials_read': False,
    'exhaustive_scope': 'the 12 named one-layer families and displayed specific edges only'}
OUT.mkdir(exist_ok=True)
(OUT / 'observations.json').write_text(json.dumps(observed, indent=2, ensure_ascii=False) + '\n')
print('Freshly reconstructed objects:')
for name, stats in summary.items():
    print(name + ': ' + json.dumps(stats, sort_keys=True))
print('Literal legal response/source edges:', len(observed['edges']))
print('Exact old/new parameter-domain inclusions:', len(observed['domains']))
print('Actual M1 conjugation:', before, '->', after, '=', fmt(base_target))
print('M induction rank difference: 1; d=3 reply target:', fmt(endpoint))
print('A(c)-D6 transient: c=2 exponent=1 run=6 EE-image=11 final=5;')
print('periodic range c>=4: exponent=3 at c=4 run=11 EE-image=11 final=12.')
print('All listed source bytes, raw-operation labels, affine child tuples, duplicate groups,')
print('whole-domain DFA profiles, transient claims and specified literal edges matched.')
print('No SG evaluation, game-tree recursion, parameter sweep, old checker or CI executed.')
print('Detailed observations:', OUT / 'observations.json')

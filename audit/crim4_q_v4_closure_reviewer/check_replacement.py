#!/usr/bin/env python3
"""Independent bounded-syntax review: affine moves and fixed DFA only.

No SG evaluator, game-tree recursion, parameter sweep, or old test import.
All parameter families below mean arbitrary integer h >= 0.
"""
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import itertools
import json
import subprocess

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
OUT = Path(__file__).parent
HEAD = '064d7b7d2f1e389a07e329b8e4357ba1e5895bed'
DRAFT = ROOT / 'q_r_replacement_draft.md'
EXPECTED = '95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668'
draft_bytes = DRAFT.read_bytes()
actual_hash = sha256(draft_bytes).hexdigest()
assert actual_hash == EXPECTED, actual_hash
(OUT / 'frozen_replacement_draft.md').write_bytes(draft_bytes)

@dataclass(frozen=True, order=True)
class Aff:
    a: int
    b: int

    def __add__(self, other):
        other = aff(other)
        return Aff(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        other = aff(other)
        return Aff(self.a - other.a, self.b - other.b)

    def __str__(self):
        return str(self.b) if self.a == 0 else f'{self.a}h{self.b:+d}'

def aff(value):
    return value if isinstance(value, Aff) else Aff(0, value)

def pos(*values):
    return tuple(aff(v) for v in values)

def show(p):
    return '(' + ','.join(map(str, p)) + ')'

def canonical(p):
    p = tuple(p)
    while p and p[0] == aff(0):
        p = p[1:]
    return p

def move(p, kind, index=None):
    p = list(p)
    if kind == 'dec':
        assert p[index].a >= 0 and p[index].b > 0
        p[index] = p[index] - 1
    elif kind == 'merge':
        assert 0 <= index < len(p) - 1
        p[index:index+2] = [p[index] + p[index+1]]
    elif kind == 'drop':
        assert p
        p.pop()
    else:
        raise AssertionError(kind)
    return canonical(p)

def moves(p):
    result = {}
    for i, x in enumerate(p):
        assert x.a >= 0 and x.b >= 0
        # Zero or uniformly positive: no unsplit h=0 boundary is allowed.
        assert x.b > 0 or x.a == 0
        if x.b > 0:
            result[f'dec:{i}'] = move(p, 'dec', i)
    for i in range(len(p) - 1):
        result[f'merge:{i}'] = move(p, 'merge', i)
    result['drop'] = move(p, 'drop')
    return result

def equality_parameter(p, q):
    """Find a nonnegative integer h collision exactly, never sample h."""
    if len(p) != len(q):
        return None
    candidate = None
    for x, y in zip(p, q):
        z = x - y
        if z.a == 0:
            if z.b != 0:
                return None
        else:
            h = Fraction(-z.b, z.a)
            if candidate is not None and candidate != h:
                return None
            candidate = h
    if candidate is None:
        return 'identical'
    return candidate if candidate.denominator == 1 and candidate >= 0 else None

observed = {
    'draft_sha256': actual_hash,
    'fixed_commit': HEAD,
    'method': 'affine h>=0 one-step operators; exact finite-state identities; no SG evaluation',
    'sources': {}, 'completeness': {}, 'dfa': {}, 'replies': [], 'domains': [],
}
for source in ['CRIM4_COMPOSITION_GAME.md',
               'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
               'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
               'CRIM4_Q_TERMINAL_TWO_SUPPORT.md']:
    data = subprocess.check_output(['git', 'show', f'{HEAD}:research/{source}'], cwd=REPO)
    observed['sources'][source] = sha256(data).hexdigest()

def complete(name, source, expected):
    raw = moves(source)
    actual = set(raw.values())
    assert actual == set(expected), (name, actual - set(expected), set(expected) - actual)
    collisions = []
    for x, y in itertools.combinations(actual, 2):
        h = equality_parameter(x, y)
        assert h is None, (name, show(x), show(y), h)
    groups = {}
    for operation, child in raw.items():
        groups.setdefault(show(child), []).append(operation)
    observed['completeness'][name] = {
        'source': show(source), 'raw_operations': len(raw),
        'distinct_children': len(actual), 'children_with_operations': groups,
        'nonnegative_integer_parameter_collisions': collisions,
    }

c = Aff(2, 2)
d = Aff(2, 3)
V = pos(3, 0, c, 2)
V_children = [pos(2, 0, c, 2), pos(3, 0, c-1, 2), pos(3, 0, c, 1),
              pos(3, c, 2), pos(3, 0, c+2), pos(3, 0, c)]
complete('V_even_c_ge2', V, V_children)
T = pos(3, 0, 0, 2)
L = pos(3, 0, 3)
B = pos(3, 0, 0, 3)
complete('T', T, [pos(2, 0, 0, 2), pos(3, 0, 0, 1), pos(3, 0, 2), pos(3, 0, 0)])
complete('L', L, [pos(2, 0, 3), pos(3, 0, 2), pos(3, 3), pos(3, 0)])
complete('B', B, [pos(2, 0, 0, 3), T, L, pos(3, 0, 0)])
K = pos(3, 0, c, 3)
complete('K_even_c_ge2', K, [pos(2, 0, c, 3), pos(3, 0, c-1, 3), V,
                           pos(3, c, 3), pos(3, 0, c+3), pos(3, 0, c)])
H = pos(3, 0, d, 2, 1)
H_children = [pos(2, 0, d, 2, 1), pos(3, 0, d-1, 2, 1), pos(3, 0, d, 1, 1),
              pos(3, 0, d, 2, 0), pos(3, d, 2, 1), pos(3, 0, d+2, 1),
              pos(3, 0, d, 3), pos(3, 0, d, 2)]
complete('H_odd_d_ge3', H, H_children)
N = pos(3, 0, d, 2, 0)
complete('NN_one_witness', N, [pos(2, 0, d, 2, 0), pos(3, 0, d-1, 2, 0),
                             pos(3, 0, d, 1, 0), pos(3, d, 2, 0),
                             pos(3, 0, d+2, 0), pos(3, 0, d, 2)])

# This is the existing Old Lemma 1 fragment, not draft-supplied code.
DFA = {2: {'E': 4, 'N': 5}, 4: {'E': 2, 'N': 8},
       5: {'E': 8, 'N': 2}, 8: {'E': 5, 'N': 5}}
assert all(DFA[DFA[s]['E']]['E'] == s for s in DFA)
assert all(DFA[s][a] in DFA for s in DFA for a in 'EN')
observed['dfa']['EE_fixed_states'] = sorted(DFA)

def e_run(state, count):
    assert count.a >= 0 and count.b >= 0 and count.a % 2 == 0
    return state if count.b % 2 == 0 else DFA[state]['E']

def final_state(p):
    assert p[0].b >= 2
    state = 2  # Fixed old seed delta(initial, EE) = 2.
    for i, count in enumerate(p):
        state = e_run(state, count - 2 if i == 0 else count)
        state = DFA[state]['N']
    return state

for name, p in [(f'V_P_row_{i+1}', x) for i, x in enumerate(V_children) if i != 2] + [
    ('T_zero_merge', pos(3, 0, 2)), ('T_B_final_drop', pos(3, 0, 0)),
    ('L_two_row_child', pos(3, 3)), ('H_zero_witness', pos(3, 0, d, 2)),
]:
    state = final_state(p)
    assert state == 2, (name, show(p), state)
    observed['dfa'][name] = {'word_composition': show(p), 'final_state': state}

nn_children = moves(N)
exception = pos(3, 0, d, 2)
assert nn_children['merge:3'] == nn_children['drop'] == exception
nn_records = {}
for child in set(nn_children.values()):
    state = final_state(child)
    assert state == 2, (show(child), state)
    length = sum(child, aff(len(child)))
    if child != exception:
        assert child[0].b >= 2 and child[-1] == aff(0)
        assert length.a % 2 == 0 and length.b % 2 == 0
    nn_records[show(child)] = {'final_state': state, 'length': str(length),
                             'exceptional_terminal_N': child == exception}
observed['NN_witness'] = {'source_length': str(sum(N, aff(len(N)))),
                          'all_six_distinct_children': nn_records,
                          'terminal_N_operations': ['merge:3', 'drop']}

def reply(label, source_child, kind, index, target):
    actual = move(source_child, kind, index)
    assert actual == target, (label, show(actual), show(target))
    observed['replies'].append({'label': label, 'from': show(source_child),
                                'operation': f'{kind}:{index}', 'to': show(actual)})

reply('K_first_decrement', pos(2, 0, c, 3), 'drop', None, pos(2, 0, c))
reply('K_base_c2_middle_decrement', pos(3, 0, 1, 3), 'dec', 2, B)
cs = Aff(2, 4)
reply('K_step_c_ge4_middle_decrement', pos(3, 0, cs-1, 3), 'dec', 2, pos(3, 0, cs-2, 3))
assert (cs - (cs-2)) == aff(2)
reply('K_zero_removal', pos(3, c, 3), 'drop', None, pos(3, c))
reply('K_last_merge', pos(3, 0, c+3), 'drop', None, pos(3, 0))
reply('H_first_decrement', H_children[0], 'drop', None, pos(2, 0, d, 2))
reply('H_central_decrement', H_children[1], 'merge', 2, pos(3, 0, d+1, 1))
reply('H_penultimate_decrement', H_children[2], 'dec', 3, pos(3, 0, d, 0, 1))
reply('H_zero_removal_to_bare_E', H_children[4], 'merge', 0, pos(d+3, 2, 1))
reply('H_d_plus_2_merge', H_children[5], 'dec', 2, pos(3, 0, d+1, 1))
reply('H_terminal_merge', H_children[6], 'dec', 2, pos(3, 0, d-1, 3))

def domain(label, value, minimum, parity, source):
    assert value.a >= 0 and value.a % 2 == 0
    assert value.b >= minimum and value.b % 2 == parity
    observed['domains'].append({'target': label, 'parameter': str(value),
                                'minimum_required': minimum, 'parity_required': parity,
                                'source': source})

domain('K_even_D_row', c, 2, 0, 'Four I.2')
domain('K_two_row_3_even', c, 2, 0, 'Four I.3')
domain('K_induction', cs-2, 2, 0, 'strictly smaller K by 2')
domain('H_D_terminal_two', d, 3, 1, 'Support 4')
domain('H_U', d+1, 2, 0, 'Four I.4.1')
domain('H_W', d, 3, 1, 'Four I.4.3')
domain('H_bare_E', d+3, 4, 0, 'Old Lemma 6.2; empty prefix')
domain('H_K', d-1, 2, 0, 'new K, earlier in same note')
assert 3 >= 3 and 2 >= 1 and 0 >= 0 and (3+2) % 2 == 1
observed['F_base_domain'] = {'d': 3, 'k': 2, 'q': 0, 'd_plus_k': 5}

# Record only finite, explicitly cited fact sets; this is not an SG evaluator.
observed['fixed_option_value_sets'] = {
    'V': [0, 2], 'T': [0, 2], 'L': [0, 1, 2], 'B': [0, 1, 3], 'NN_witness': [0],
}
observed['scope'] = {
    'new_claims': ['K_c=2 for all even c>=2', 'H_d=2 for all odd d>=3'],
    'induction_rank': 'K central parameter decreases by exactly 2; base c=2 uses B',
    'bare_E_is_not_R_E': True,
    'external_positive_results_reproved': False,
    'SG_evaluator_or_sweep_used': False,
}
(OUT / 'replacement_observations.json').write_text(json.dumps(observed, indent=2) + '\n')
print(json.dumps({'draft_sha256': actual_hash,
                  'distinct_counts': {k:v['distinct_children'] for k,v in observed['completeness'].items()},
                  'EE_fixed_states': observed['dfa']['EE_fixed_states'],
                  'affine_reply_checks': len(observed['replies']),
                  'source_domain_checks': len(observed['domains']),
                  'NN_distinct_children_final_states': sorted({v['final_state'] for v in nn_records.values()}),
                  'observations_path': str(OUT / 'replacement_observations.json')}, indent=2))

"""Author-only explicit one-layer bookkeeping for R2 and V_odd.

No SG evaluator, game-tree recursion, parameter sweep, or imported old program.
The old automaton contributes inert literal data only. Positive values are
proved in the accompanying manuscript, not calculated by this script.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

import affine_tools as a

ROOT = Path(__file__).resolve().parent
REPO = Path('/workspace/scratch/41e6a1a96562/open-math-research')
OLD_HASHES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md': '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
}


def bound_sources():
    bindings = {}
    for name, expected in OLD_HASHES.items():
        path = 'research/' + name
        raw = subprocess.check_output(['git', 'show', a.PIN + ':' + path], cwd=REPO)
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == expected, (path, digest, expected)
        bindings[path] = digest
    assert len(sys.argv) == 3, 'Supply frozen R_even manuscript path and its SHA-256'
    companion = Path(sys.argv[1])
    digest = hashlib.sha256(companion.read_bytes()).hexdigest()
    assert digest == sys.argv[2]
    return bindings, {'path': str(companion), 'sha256': digest}


def fixed_conjugacy(name, source, target, value, contract):
    source_word = a.word(a.position(source))
    target_word = a.word(a.position(target))
    actual = source_word[::-1].translate(str.maketrans('EN', 'NE'))
    assert actual == target_word
    return {'name': name, 'source': source, 'target': target,
            'source_word': source_word, 'target_word': target_word,
            'reverse_swap_result': actual, 'imported_value': value,
            'exact_old_contract': contract}


bindings, companion = bound_sources()
a.configure(REPO)
x = a.X
R2 = (2,0,0,0,2,0,1)
V = (3,0,0,0,x,0,1)
r_table = a.table('R2_fixed', R2, 0)
v_table = a.table('V_odd', V, 3)
expected_r = [
    (['D1'], (1,0,0,0,2,0,1), 5),
    (['D5'], (2,0,0,0,1,0,1), 5),
    (['D7'], (2,0,0,0,2,0,0), 5),
    (['M12','M23','M34','M45'], (2,0,0,2,0,1), 5),
    (['M56','M67'], (2,0,0,0,2,1), 5),
    (['drop'], (2,0,0,0,2,0), 2),
]
expected_v = [
    (['D1'], (2,0,0,0,x,0,1), 5),
    (['D5'], (3,0,0,0,(1,-1),0,1), 5),
    (['D7'], (3,0,0,0,x,0,0), 5),
    (['M12','M23','M34','M45'], (3,0,0,x,0,1), 5),
    (['M56','M67'], (3,0,0,0,x,1), 5),
    (['drop'], (3,0,0,0,x,0), 2),
]
for t, expected in [(r_table, expected_r), (v_table, expected_v)]:
    assert (t['raw_operations'], t['distinct_rows'], len(t['pairs'])) == (10,6,15)
    for observed, (ops, child, state) in zip(t['rows'], expected, strict=True):
        assert observed['ops'] == ops
        assert observed['tuple'] == a.fmt(a.position(child))
        assert observed['profile']['states'] == [state]

conjugacies = [
    fixed_conjugacy('K1', (2,0,0,0,1,0), (2,4,0), 2,
                    'Four Part I Section 4.2: (2,c,0)=2, even c>=2, at c=4'),
    fixed_conjugacy('A2', (2,0,0,0,2), (1,0,4,0), 2,
                    'Four Part III Section 2: (1,0,c,0)=2, positive even c, at c=4'),
    fixed_conjugacy('S2', (2,0,0,0,2,0,0), (3,0,4,0), 1,
                    'Four Part I Section 4.1: (3,0,c,0)=1, even c>=2, at c=4'),
]

edges = [
    a.edge('R2_D1_reply', (1,0,0,0,2,0,1), 'drop', (1,0,0,0,2,0), 0),
    a.edge('R2_D5_reply', (2,0,0,0,1,0,1), 'drop', (2,0,0,0,1,0), 0),
    a.edge('R2_zero_merge_reply', (2,0,0,2,0,1), 'M12', (2,0,2,0,1), 0),
    a.edge('R2_terminal_merge_reply', (2,0,0,0,2,1), 'drop', (2,0,0,0,2), 0),
    a.edge('V_D1_reply', (2,0,0,0,x,0,1), 'drop', (2,0,0,0,x,0), 3),
    a.edge('V_D5_reply', (3,0,0,0,(1,-1),0,1), 'D1', (2,0,0,0,(1,-1),0,1), 3),
    a.edge('V_zero_merge_reply', (3,0,0,x,0,1), 'M23', (3,0,x,0,1), 3),
    a.edge('E_D5_to_V', (2,1,0,0,0,x,0,1), 'M12', V, 3),
    a.edge('E_M12_to_V', (3,0,0,1,x,0,1), 'D4', V, 3),
]

# The fixed endpoint and the higher-parameter family have disjoint domains.
central_at_3 = tuple(coef * 3 + const for coef, const in
                     a.position((2,0,0,0,(1,-1),0,1)))
assert central_at_3 == R2
domain_checks = {
    'V_parameter': 'd=3+2n, n>=0',
    'central_endpoint_at_d3': central_at_3,
    'central_remaining_domain': 'd>=5 odd implies c=d-1>=4 even',
    'Kold_and_W_calls': 'd>=3 odd exactly',
    'three_fixed_conjugate_contract_calls': 'c=4 inside every stated old domain',
}

protected = {
    'tuple': a.fmt(a.position((3,0,0,0,x,0,0))),
    'canonical_word': 'EEENNNN E^d NNN',
    'length': 'd+10',
    'initial_three_letters': 'EEE',
    'final_three_letters': 'NNN',
    'parity': 'odd for every odd d>=3',
    'exact_old_contract': 'Positive Auxiliary Lemmas Corollary 1.1',
}
assert a.profile((3,0,0,0,x,0,0),3)['u'] == 'EEENNNN'
assert a.profile((3,0,0,0,x,0,0),3)['v'] == 'NNN'

variable_profiles = [r['profile'] for r in v_table['rows']]
for p in variable_profiles:
    assert len(p['run_states']) == 1
    assert p['run_states'] == p['EE_images']
    assert p['minimum_exponent'] >= 2
assert all('word' in r['profile'] for r in r_table['rows'])

summary = {
    'author_only': True,
    'nimbers_computed': False,
    'complete_tables': 2,
    'raw_operations': 20,
    'distinct_rows_summed_within_tables': 12,
    'fixed_row_pairs': 15,
    'affine_row_pairs': 15,
    'fixed_child_DFA_words': 6,
    'variable_child_DFA_seed_EE_suffix_profiles': 6,
    'actual_fixed_conjugacies': 3,
    'literal_reply_edges': 9,
}
output = {'pin': a.PIN, 'old_source_hashes': bindings,
          'frozen_R_even_companion': companion, 'summary': summary,
          'tables': [r_table,v_table], 'conjugacies': conjugacies,
          'edges': edges, 'domain_checks': domain_checks,
          'protected_terminal_one_contract': protected}
destination = ROOT / 'v_boundary_observations.json'
destination.write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))

"""Independent complete symbolic review of the frozen M34 auxiliary proof.

Constructs exactly four named one-step tables. Replies and the three
application edges are individually prescribed, never searched for.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import re
from review_symbolic_core import (
    parse_tuple, pretty, apply, complete_one_step, exact_collision,
    read_dfa_literals, variable_profile, fixed_partition, fixed_word,
)

ROOT = Path('/workspace/scratch/ed9e1de5dec9/m34_review')
DRAFT = ROOT / 'frozen/CRIM4_Q_M34_TERMINAL_SUPPORTS.md'
EXPECTED = '4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_statement_tables(text):
    result = {}
    family = None
    for line in text.splitlines():
        match = re.match(r'### \d+\.\d+ Complete ([RZUV]) table: `([^`]+)`', line)
        if match:
            family = match[1]
            result[family] = {'parent': parse_tuple(match[2]), 'rows': []}
            continue
        if line.startswith('## '):
            family = None
        if family is None or not re.match(r'\| (?:D\d+|M\d+|drop)', line):
            continue
        columns = [x.strip() for x in line.strip('|').split('|')]
        assert len(columns) == 4, line
        operations = tuple(x.strip() for x in columns[0].split(','))
        state, profile = re.fullmatch(r'(\d+) / (p\d+)', columns[2]).groups()
        row = {'operations': operations, 'child': parse_tuple(columns[1]),
               'state': int(state), 'profile': profile, 'claim': columns[3]}
        result[family]['rows'].append(row)
    assert set(result) == {'R', 'Z', 'U', 'V'}
    return result


def read_profiles(text):
    profiles = {}
    for line in text.splitlines():
        if not re.match(r'\| p\d+ \|', line):
            continue
        fields = [x.strip().strip('`') for x in line.strip('|').split('|')]
        assert len(fields) == 7
        name, q, seed, r, ee, tail, final = fields
        profiles[name] = {'q': int(q), 'seed_exponent': int(seed), 'r': int(r),
                          'ee': int(ee), 'tail': tail, 'final': int(final)}
    assert len(profiles) == 17
    return profiles


def contracts(text):
    rows = []
    for match in re.finditer(r'\| `(research/[^`]+)` \| `([a-f0-9]{64})` \|', text):
        rel, expected = match.groups()
        path = ROOT / 'accepted' / rel
        assert sha(path.read_bytes()) == expected, rel
        rows.append({'path': rel, 'sha256': expected})
    assert len(rows) == 5
    first = (ROOT / 'accepted/research/CRIM4_Q_FIRST_LEFT_MERGE.md').read_text()
    old = (ROOT / 'accepted/research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md').read_text()
    six = (ROOT / 'accepted/research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md').read_text()
    assert 'B_2=(2,2)' in first and 'Y_d=(d,1,0)' in first
    assert 'For odd d>=3' in first and 'G(B_i\\diamond Y_d)=1' in first
    assert 'H_d=(3,1,1,d,0)' in six and 'H_d has value 1 for odd d>=3' in six
    assert '**Theorem 3.**' in old and '**Corollary 1.1.**' in old
    assert 'd\\ge3\\text{ odd}' in old and 'n\\ge1\\text{ odd}' in old

    prefix = [1, 1, 1, 1]
    r, c = fixed_partition(prefix)
    assert r == c == [4, 3, 2, 1]
    assert all(value % 2 == 0 for value in r[::2] + c[::2])
    word = fixed_word(tuple((0, x) for x in prefix))
    assert word == 'ENENENEN'
    old_s4 = parse_tuple('(1,1,1,1,d,1,0)')
    assert old_s4 == tuple((0, x) for x in prefix) + parse_tuple('(d,1,0)')
    old_cor = parse_tuple('(4,1,1,d,0,0)')
    length = (sum(x[0] for x in old_cor), sum(x[1] for x in old_cor) + len(old_cor))
    assert length == (1, 12)
    assert old_cor[0] == (0, 4) and old_cor[-2:] == ((0, 0), (0, 0))
    # d is odd >=3: d+12 is odd, first four E's remain present,
    # and the final two zeros supply three final N's.
    return {'source_hashes': rows,
            'OldB2': {'tuple': '(2,2,d,1,0)', 'domain': 'odd d>=3', 'location': 'FirstLeftMerge 2 (3)'},
            'OldH': {'tuple': '(3,1,1,d,0)', 'domain': 'odd d>=3', 'location': 'SixLeftFirstMerge 7.2'},
            'OldS4': {'tuple': pretty(old_s4), 'prefix_word': word, 'rows': r, 'columns': c,
                      'domain': 'Old Theorem 3; n=1; unchanged odd d>=3'},
            'OldCor': {'tuple': pretty(old_cor), 'word_length': 'd+12', 'domain': 'odd d>=3',
                       'initial_E_count': 4, 'final_N_count': 3}}


def main():
    assert sha(DRAFT.read_bytes()) == EXPECTED
    text = DRAFT.read_text()
    assert BASE in text
    statements = read_statement_tables(text)
    profiles = read_profiles(text)
    source_contracts = contracts(text)
    table, accepting = read_dfa_literals(ROOT / 'accepted/research/crim4_family_automaton_check.py')

    # Independent named parent inventory, transcribed from the theorem.
    parents = {
        'R': parse_tuple('(4,2,d,1,0)'),
        'Z': parse_tuple('(1,1,2,2,d,1,0)'),
        'U': parse_tuple('(1,3,1,1,d,0,1)'),
        'V': parse_tuple('(1,0,2,1,1,d,1,0)'),
    }
    targets = {
        'OldB2': parse_tuple('(2,2,d,1,0)'),
        'OldS4': parse_tuple('(1,1,1,1,d,1,0)'),
        'OldH': parse_tuple('(3,1,1,d,0)'),
        'OldCor': parse_tuple('(4,1,1,d,0,0)'),
        'R': parents['R'],
    }
    # Every allowed N-row edge is stated explicitly; no child search.
    prescribed = {
        ('Z', ('D1',)): ('D1', 'OldB2'),
        ('Z', ('D3',)): ('D4', 'OldS4'),
        ('Z', ('M23',)): ('M12', 'R'),
        ('U', ('D1',)): ('drop', 'OldH'),
        ('U', ('D7',)): ('M12', 'OldCor'),
        ('U', ('M12',)): ('D6', 'OldCor'),
        ('U', ('drop',)): ('D1', 'OldH'),
        ('V', ('M12', 'M23')): ('D2', 'OldS4'),
    }
    observations = {'draft_sha256': EXPECTED, 'fixed_source_commit': BASE,
                    'contracts': source_contracts, 'families': [], 'collision_pairs': []}
    seen_edges = set()
    accepted_new = set()
    totals = {'families': 0, 'raw_operations': 0, 'distinct_children': 0,
              'P_children': 0, 'literal_N_replies': 0, 'affine_pair_checks': 0}
    for family, parent in parents.items():
        statement = statements[family]
        assert statement['parent'] == parent
        raw, generated = complete_one_step(parent)
        listed = {}
        for row in statement['rows']:
            assert row['child'] not in listed
            listed[row['child']] = row
        assert set(listed) == set(generated), family
        assert len(raw) == sum(len(x) for x in generated.values())
        record = {'name': family, 'parent': pretty(parent), 'raw_operations': len(raw),
                  'distinct_children': len(generated), 'rows': []}
        p_count = n_count = 0
        for child, operations in generated.items():
            row = listed[child]
            assert tuple(operations) == row['operations'], (family, pretty(child))
            actual = variable_profile(child, table)
            stated_profile = profiles[row['profile']]
            assert {k: actual[k] for k in stated_profile} == stated_profile, (family, row['operations'])
            assert actual['final'] == row['state']
            entry = {'operations': operations, 'child': pretty(child), 'affine_child': child,
                     'profile': actual, 'stated_profile': row['profile']}
            key = (family, tuple(operations))
            if actual['final'] in accepting:
                assert row['claim'] == 'P, hence SG 0'
                assert key not in prescribed
                entry['classification'] = 'P'; p_count += 1
            else:
                assert key in prescribed, (family, operations)
                op, target_name = prescribed[key]
                if target_name in parents:
                    assert target_name in accepted_new
                reply = re.fullmatch(r'(D\d+|M\d+|drop) to `([^`]+)` = 1 \((.*)\)', row['claim'])
                assert reply, row['claim']
                assert reply[1] == op
                target = targets[target_name]
                assert parse_tuple(reply[2]) == target
                assert target_name in reply[3]
                assert apply(child, op) == target
                entry.update(classification='N', reply=op, target=pretty(target), source=target_name)
                n_count += 1; seen_edges.add(key)
            record['rows'].append(entry)
        assert p_count > 0
        record.update(P_children=p_count, literal_N_replies=n_count)
        pairs = list(combinations(generated, 2))
        for left, right in pairs:
            solved = exact_collision(left, right)
            assert not solved['possible'], (family, pretty(left), pretty(right), solved)
            observations['collision_pairs'].append({'family': family, 'left': pretty(left), 'right': pretty(right), **solved})
        # All P rows have value zero; all other rows have a legal earlier
        # value-one target. This finite dependency order supports the
        # written mex proof; the program does not calculate any SG value.
        accepted_new.add(family)
        observations['families'].append(record)
        totals['families'] += 1
        totals['raw_operations'] += len(raw)
        totals['distinct_children'] += len(generated)
        totals['P_children'] += p_count
        totals['literal_N_replies'] += n_count
        totals['affine_pair_checks'] += len(pairs)
        print(f'{family}: operations={len(raw)}, distinct={len(generated)}, P={p_count}, prescribed_N_replies={n_count}, collision_pairs={len(pairs)}')
    assert seen_edges == set(prescribed)
    assert totals == {'families': 4, 'raw_operations': 49, 'distinct_children': 44,
                      'P_children': 36, 'literal_N_replies': 8, 'affine_pair_checks': 226}
    observations['totals'] = totals

    T = parse_tuple('(1,2,2,d,1,0)')
    assert apply(T, 'D1') == targets['OldB2']
    observations['T_exclusion'] = {'source': pretty(T), 'move': 'D1', 'target': pretty(targets['OldB2']),
                                   'scope': 'target value one excludes source value one; no exact source value asserted'}
    L = parse_tuple('(1,1,2,1,1,d,1,1)')
    application = [('D2', '(1,0,2,1,1,d,1,1)', 'D8', 'V'),
                   ('M23', '(1,3,1,1,d,1,1)', 'D6', 'U'),
                   ('M45', '(1,1,2,2,d,1,1)', 'D7', 'Z')]
    observations['applications'] = []
    for initial_op, child_text, reply, target_name in application:
        child = parse_tuple(child_text)
        assert apply(L, initial_op) == child
        assert apply(child, reply) == parents[target_name]
        pattern = f'| {initial_op} | `{child_text}` | {reply},'
        assert pattern in text
        observations['applications'].append({'L_operation': initial_op, 'child': child_text,
                                              'reply': reply, 'target': pretty(parents[target_name])})
    # This application audit performs only the displayed literal edges.
    # It constructs no L successor table and assigns L no value.
    (ROOT / 'auxiliary.observations.json').write_text(json.dumps(observations, indent=2) + '\n')
    print(json.dumps(totals, sort_keys=True))
    print('T exclusion: one prescribed leading decrement to OldB2; no exact T value.')
    print('Applications: three prescribed L edges and three prescribed replies; no L value asserted.')
    print('Execution scope: four named one-step tables, exact affine equations and seed/EE identities only.')


if __name__ == '__main__':
    main()

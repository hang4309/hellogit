"""Independent review of one frozen original-M34 mathematical manuscript.

Exactly nine named one-step tables, individually prescribed replies,
literal fixed bases, exact affine collisions and finite DFA identities.
No SG computation, recursion, search, parameter sampling or old-code run.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import re
from review_main_core import (
    position, show, domain, op, one_step, collision, replace, match_contract,
    literals, profile, word, partition, minimum,
)

ROOT = Path('/workspace/scratch/ed9e1de5dec9/m34_review')
MAIN = ROOT / 'frozen/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md'
MAIN_HASH = '97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8'
BASE = '9b1535a18da79a7b65d1c0bd6d3033e035957f87'
AUX_SEAL_HASH = '7491255be5698c4cfea0f6ba547e323347a578fecdb0b9739e9f305eb161efe1'
ODD1 = domain(1, 1); ODD3 = domain(3, 1)
EVEN0 = domain(0, 0); EVEN2 = domain(2, 0); EVEN4 = domain(4, 0)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def clean(text):
    return text.strip().replace('$', '').replace('`', '').replace('\\ge', '>=')


def labels(cell):
    values = tuple(x.strip() for x in re.split(r'[,=]', clean(cell)))
    assert all(re.fullmatch(r'D\d+|M\d+|drop', v) for v in values), cell
    return values


def first_table(text, marker):
    rest = text[text.index(marker):].splitlines()
    start = next(i for i, line in enumerate(rest) if line.startswith('|'))
    rows = []
    for line in rest[start + 2:]:
        if not line.startswith('|'):
            break
        rows.append([part.strip() for part in line.strip('|').split('|')])
    assert rows, marker
    return rows


DEFINITIONS = {
    'H': ('### 3.1 The all-P H support', '(4,1,c,0)', EVEN2, 'c', 2, None),
    'J0': ('### 3.2 The actual J0 base', '(1,3,1,0,1)', None, 'c', 2, 3),
    'J': ('### 3.3 Complete even induction for J', '(1,3,1,c,1)', EVEN2, 'c', 2, 3),
    'Eshort': ('## 4. A short even reply', '(3,1,1,c)', EVEN2, 'c', None, 2),
    'B': ('### 5.1 The six-child direct mex', '(2,2,d)', ODD1, 'd', None, 2),
    'F': ('### 5.2 The actual four-child base', '(5,0,1)', None, 'd', None, 2),
    'P': ('### 5.3 Complete odd induction for P_d', '(3,2,d,1)', ODD1, 'd', None, 2),
    'A': ('## 6. Complete proof of the shorter interface', '(1,2,1,1,d,1)', ODD3, 'd', 2, 3),
    'L': ('## 8. Complete original-M34 mex', '(1,1,2,1,1,d,1,1)', ODD3, 'd', 2, 3),
}


def statement_tables(text):
    parsed = {}
    for name, (marker, parent, dom, symbol, state_column, claim_column) in DEFINITIONS.items():
        rows = []
        for cells in first_table(text, marker):
            rows.append({'labels': labels(cells[0]), 'child': position(cells[1]),
                         'state': int(cells[state_column]) if state_column is not None else None,
                         'claim': clean(cells[claim_column]) if claim_column is not None else 'P'})
        parsed[name] = rows
    return parsed


def stated_profiles(text):
    result = {}
    for cells in first_table(text, '| Family/child |'):
        family, lab = cells[0].split(' ', 1)
        q, exponent, r, ee = map(int, cells[1:5])
        result[(family, labels(lab))] = {'q': q, 'seed_exponent': exponent, 'r': r,
                                        'ee': ee, 'tail': clean(cells[5]), 'final': int(cells[6])}
    for cells in first_table(text, '| Family row |'):
        family, lab = cells[0].split(' ', 1)
        q, offset, r = map(int, cells[1:4])
        result[(family, labels(lab))] = {'q': q, 'offset': offset, 'seed_exponent': 1 + offset,
                                        'r': r, 'ee': r, 'tail': clean(cells[4]), 'final': int(cells[5])}
    for family in ('A', 'L'):
        for cells in first_table(text, '### ' + family + ' profiles'):
            q, exponent, r, ee = map(int, cells[1:5])
            result[(family, labels(cells[0]))] = {'q': q, 'seed_exponent': exponent, 'r': r,
                                                'ee': ee, 'tail': clean(cells[5]), 'final': int(cells[6])}
    for cells in first_table(text, 'The fixed J0 children have literal canonical words:'):
        result[('J0', labels(cells[0]))] = {'fixed_word': clean(cells[1]), 'final': int(cells[2])}
    # These six exact Eshort identities are stated in Section 4's prose.
    for lab in ('D1', 'D2', 'D3', 'M12', 'M23'):
        result[('Eshort', (lab,))] = {'q': 5, 'seed_exponent': 2, 'r': 5, 'ee': 5, 'tail': 'N', 'final': 2}
    result[('Eshort', ('D4',))] = {'q': 8, 'seed_exponent': 1, 'r': 5, 'ee': 5, 'tail': 'N', 'final': 2}
    result[('B', ('drop',))] = {'final': 2}
    for labs, state in [(('D1',), 8), (('D3',), 2), (('M12', 'M23'), 2), (('drop',), 5)]:
        result[('F', labs)] = {'final': state}
    return result


# Exact old statements were independently read in the fixed source texts.
# A pattern has at most one parameter; each use below solves its actual
# parameter and proves the whole caller domain lies in the source domain.
CONTRACTS = {
    'OldY3': ('(3,1,0)', None, 1, 'Old Lemma 2; a=3,n=1'),
    'OldY5': ('(5,1,0)', None, 1, 'Old Lemma 2; a=5,n=1'),
    'OldF40': ('(4,0,1)', None, 2, 'Old Theorem 4; a=4,k=1,q=0'),
    'OldF41': ('(4,1,0,1)', None, 2, 'Old Theorem 4; a=4,k=1,q=1'),
    'FourV1': ('(1,3,1,0)', None, 3, 'Four III.3 V formula; t=1 positive odd'),
    'Four3Even': ('(3,1,c)', EVEN2, 1, 'Four III.4; even c>=2'),
    'FourYOdd': ('(1,2,d)', ODD1, 2, 'Four III.3 (3.1); positive odd t'),
    'FourYEven': ('(1,2,c)', EVEN0, 1, 'Four III.3 (3.1), including explicit Y0 base'),
    'Four4Odd': ('(4,d)', ODD1, 3, 'Four I.3, positive odd parameter'),
    'S2ROdd': ('(1,1,d)', ODD1, 1, 'S2 2.2, positive odd parameter'),
    'S2TwoOdd': ('(2,d)', ODD1, 3, 'S2 2.2, positive odd parameter'),
    'S2BarOdd': ('(d,1)', ODD1, 0, 'S2 2.1, positive odd parameter'),
    'S2RectOdd': ('(d,0)', ODD1, 2, 'S2 2.1 rectangle formula, positive odd parameter'),
    'Bare3': ('(3,d,0)', ODD3, 1, 'FiveLeftZeroM45 Section 2 (3), unchanged odd d>=3'),
    'Bare5': ('(5,d,0)', ODD3, 1, 'FiveLeftZeroM45 Section 2 (3), unchanged odd d>=3'),
    'Three': ('(1,1,1,d,1)', ODD1, 1, 'ThreeLeftInterface (1), positive odd d'),
    'FourS4': ('(1,1,1,1,d)', ODD1, 1, 'Four II, positive odd d'),
    'OldH': ('(3,1,1,d,0)', ODD3, 1, 'SixLeftV2FirstMerge 7.2, odd d>=3'),
    'OldP3': ('(2,2,1,1,d,1,0)', ODD3, 1, 'SixLeftV2FirstMerge 2 (3), exact P3 prefix'),
    'D6Wp': ('(3,1,0,d,1)', ODD3, 1, 'D6 main 4.3, odd d>=3'),
    'D6T4': ('(1,1,2,1,0,d,1,0)', ODD3, 1, 'D6 terminal 10, odd d>=3'),
    'D8U': ('(1,1,2,1,1,d,0,0)', ODD3, 1, 'D8 support 5, own domain odd d>=3'),
    'FiveEven': ('(1,1,1,1,1,c,1)', EVEN4, 1, 'FiveLeftEven (1), even c>=4'),
    'OAE': ('(1,1,3,1,d,1,0)', ODD3, 1, 'Old Theorem 3; checked prefix (1,1,3,1), n=1'),
    'H0': ('(4,1,0,0)', None, 1, 'Old Corollary 1.1; literal EEE/NNN and odd length'),
    'AuxZ': ('(1,1,2,2,d,1,0)', ODD3, 1, 'sealed independently accepted auxiliary Z'),
    'AuxU': ('(1,3,1,1,d,0,1)', ODD3, 1, 'sealed independently accepted auxiliary U'),
    'AuxV': ('(1,0,2,1,1,d,1,0)', ODD3, 1, 'sealed independently accepted auxiliary V'),
}
for _name, (_marker, _parent, _dom, _symbol, _state, _claim) in DEFINITIONS.items():
    CONTRACTS[_name] = (_parent, EVEN0 if _name == 'J' else _dom, 1, 'new ' + _name)


def source_binding(text):
    rows = []
    for m in re.finditer(r'\| `(research/[^`]+)` \| `([a-f0-9]{64})` \|', text):
        rel, expected = m.groups()
        assert sha((ROOT / 'accepted' / rel).read_bytes()) == expected, rel
        rows.append({'path': rel, 'sha256': expected})
    assert len(rows) == 13
    seal_path = ROOT / 'AUXILIARY_REVIEW_SEAL.json'
    assert sha(seal_path.read_bytes()) == AUX_SEAL_HASH
    seal = json.loads(seal_path.read_text())
    assert seal['verdict'] == 'ACCEPT AUXILIARY SCOPE ONLY'
    for artifact in seal['artifacts']:
        # Byte binding only, not semantic reading or execution of auxiliary evidence.
        assert sha((ROOT / artifact['path']).read_bytes()) == artifact['sha256']
    assert BASE in text
    assert '4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25' in text
    return {'fixed_source_commit': BASE, 'source_hashes': rows,
            'auxiliary_review_seal_sha256': AUX_SEAL_HASH,
            'auxiliary_mathematics_rerun': False}


def geometric_contracts():
    rows, columns = partition([1, 1, 3, 1])
    assert rows == [6, 5, 2, 1] and columns == [4, 3, 2, 2, 2, 1]
    assert all(n % 2 == 0 for n in rows[::2] + columns[::2])
    prefix_word = word(position('(1,1,3,1)'))
    assert prefix_word == 'ENEN' + 'EE' + 'ENEN'
    assert position('(1,1,3,1,d,1,0)') == position('(1,1,3,1)') + position('(d,1,0)')
    h0_word = word(position('(4,1,0,0)'))
    assert len(h0_word) == 9 and h0_word.startswith('EEE') and h0_word.endswith('NNN')
    assert 4 >= 3 and 1 >= 1 and (4 + 1) % 2 == 1
    old_f_calls = []
    for q in (0, 1):
        target = ((0, 4),) + ((0, 1),) * q + ((0, 0), (0, 1))
        assert target == position('(4,0,1)' if q == 0 else '(4,1,0,1)')
        old_f_calls.append({'a': 4, 'k': 1, 'q': q, 'target': show(target)})
    return {'OAE': {'prefix': '(1,1,3,1)', 'rows': rows, 'columns': columns,
                    'word': prefix_word, 'suffix': '(d,1,0)', 'suffix_tail_n': 1},
            'H0': {'tuple': '(4,1,0,0)', 'word': h0_word, 'length': 9},
            'OldF_calls': old_f_calls}


def contract_use(name, target, caller_domain, proved):
    pattern, target_domain, value, source = CONTRACTS[name]
    if source.startswith('new '):
        assert name in proved, (name, sorted(proved))
    bounds = match_contract(target, position(pattern), caller_domain, target_domain)
    return {'name': name, 'target': show(target), 'source': source,
            'source_value': value, 'range_check': bounds}


def reply(action, source, expected_target, claim_tokens=()):
    return {'kind': 'reply', 'operation': action, 'source': source,
            'target': position(expected_target), 'claim_tokens': claim_tokens}


def exact(source, claim_tokens=()):
    return {'kind': 'exact', 'source': source, 'claim_tokens': claim_tokens}


ACTIONS = {
    ('J0', ('D1',)): reply('drop', 'OldY3', '(3,1,0)', ('Y_3(1)', 'Old Lemma 2')),
    ('J0', ('D5',)): reply('M12', 'H0', '(4,1,0,0)', ('H_0=(4,1,0,0)',)),
    ('J0', ('M12',)): exact('OldF41', ('Exactly 2', 'Old Theorem 4')),
    ('J0', ('drop',)): exact('FourV1', ('Exactly 3', 'odd parameter 1')),
    ('J', ('D1',)): reply('drop', 'Four3Even', '(3,1,c)', ('Four Part III.4', 'c>=2')),
    ('J', ('D4',)): {'kind': 'J_induction'},
    ('J', ('D5',)): reply('M12', 'H', '(4,1,c,0)', ('H_c=1',)),
    ('J', ('M12',)): reply('D4', 'H', '(4,1,c,0)', ('H_c=1',)),
    ('J', ('drop',)): reply('D1', 'Four3Even', '(3,1,c)', ('leading-zero trim',)),
    ('Eshort', ('M34',)): reply('D3', 'Four3Even', '(3,1,c)', ('even c>=2',)),
    ('Eshort', ('drop',)): reply('D3', 'OldY3', '(3,1,0)', ('Y_3(1)',)),
    ('B', ('D1',)): exact('FourYOdd', ('SG 2', 'Four III.3')),
    ('B', ('D2',)): reply('D1', 'S2ROdd', '(1,1,d)', ('S2 2.2',)),
    ('B', ('D3',)): reply('D1', 'FourYEven', '(1,2,d-1)', ('Four III.3', 'd-1=0')),
    ('B', ('M12',)): exact('Four4Odd', ('SG 3', 'Four I.3')),
    ('B', ('M23',)): exact('S2TwoOdd', ('SG 3', 'S2 2.2')),
    ('F', ('D1',)): exact('OldF40', ('2 by Old Theorem 4',)),
    ('F', ('drop',)): exact('S2RectOdd', ('2 by the S2 2.1 rectangle',)),
    ('P', ('D3',)): {'kind': 'P_induction'},
    ('P', ('M12',)): {'kind': 'P_five_endpoint'},
    ('P', ('M23',)): reply('D3', 'Bare3', '(3,d+2,0)', ('Bare', 'd+2',)),
    ('P', ('drop',)): reply('D1', 'B', '(2,2,d)', ('B_d=1',)),
    ('A', ('D1',)): reply('D1', 'Three', '(1,1,1,d,1)', ('three-left interface',)),
    ('A', ('D4',)): reply('M12', 'D6Wp', '(3,1,0,d,1)', ('D6 Wp=',)),
    ('A', ('D6',)): reply('M12', 'OldH', '(3,1,1,d,0)', ('old (3,1,1,d,0)',)),
    ('A', ('M12',)): reply('D5', 'OldH', '(3,1,1,d,0)', ('final 1',)),
    ('A', ('M23',)): reply('D4', 'J', '(1,3,1,d-1,1)', ('J_(d-1)=1', 'd-1>=2')),
    ('A', ('M34',)): reply('M12', 'P', '(3,2,d,1)', ('P_d=(3,2,d,1)',)),
    ('A', ('M56',)): reply('M12', 'Eshort', '(3,1,1,d+1)', ('E_(d+1)^short',)),
    ('A', ('drop',)): reply('D2', 'FourS4', '(1,1,1,1,d)', ('(1^4,d)',)),
    ('L', ('D1',)): reply('drop', 'A', '(1,2,1,1,d,1)', ('A_d=1',)),
    ('L', ('D2',)): reply('D8', 'AuxV', '(1,0,2,1,1,d,1,0)', ('new V_d=1',)),
    ('L', ('D5',)): reply('D8', 'D6T4', '(1,1,2,1,0,d,1,0)', ('accepted D6 T4=',)),
    ('L', ('D7',)): reply('D8', 'D8U', '(1,1,2,1,1,d,0,0)', ('accepted D8 U=',)),
    ('L', ('M12',)): reply('D7', 'OldP3', '(2,2,1,1,d,1,0)', ('fixed-prefix',)),
    ('L', ('M23',)): reply('D6', 'AuxU', '(1,3,1,1,d,0,1)', ('penultimate 1',)),
    ('L', ('M34',)): reply('D7', 'OAE', '(1,1,3,1,d,1,0)', ('OAE call (5)',)),
    ('L', ('M45',)): reply('D7', 'AuxZ', '(1,1,2,2,d,1,0)', ('new Z_d=1',)),
    ('L', ('M67',)): reply('D3', 'FiveEven', '(1,1,1,1,1,d+1,1)', ('d+1>=4',)),
    ('L', ('drop',)): reply('D1', 'A', '(1,2,1,1,d,1)', ('leading-zero trim', 'A_d=1')),
}


def check_action(family, labs, child, dom, claim, proved):
    action = ACTIONS[(family, labs)]
    kind = action['kind']
    for token in action.get('claim_tokens', ()):
        assert token in claim, (family, labs, token, claim)
    if kind == 'reply':
        move = action['operation']
        assert claim.startswith(move), (family, labs, claim)
        target = op(child, move, dom)
        assert target == action['target'], (family, labs, show(target), show(action['target']))
        call = contract_use(action['source'], target, dom, proved)
        assert call['source_value'] == 1
        return {'kind': kind, 'operation': move, 'contract': call}
    if kind == 'exact':
        call = contract_use(action['source'], child, dom, proved)
        assert call['source_value'] in {2, 3}
        return {'kind': kind, 'contract': call}
    if kind == 'J_induction':
        assert family == 'J' and dom == EVEN2 and 'J0' in proved
        assert claim.startswith('D4 reaches J_(c-2)=1')
        target = op(child, 'D4', dom)
        pattern = position('(1,3,1,c,1)')
        assert target == replace(pattern, (1, -2))
        bounds = match_contract(target, pattern, dom, EVEN0)
        assert bounds['parameter_affine'] == (1, -2)
        actual_child_at_two = replace(child, (0, 2))
        actual_base = op(actual_child_at_two, 'D4', None)
        assert actual_base == position('(1,3,1,0,1)')
        base_call = contract_use('J0', actual_base, None, proved)
        assert base_call['source_value'] == 1
        return {'kind': kind, 'operation': 'D4', 'target': show(target, 'c'),
                'range_check': bounds, 'parameter_drop': 2,
                'rank': 'c/2', 'rank_drop': 1,
                'actual_c2_child': show(actual_child_at_two), 'actual_base_call': base_call}
    if kind == 'P_induction':
        assert family == 'P' and dom == ODD1 and 'F' in proved
        assert 'At d=1, M12 reaches F' in claim and 'D3 reaches P_{d-2}' in claim
        base_child = replace(child, (0, 1))
        assert base_child == position('(3,2,0,1)')
        base_target = op(base_child, 'M12', None)
        base_call = contract_use('F', base_target, None, proved)
        assert base_call['source_value'] == 1
        step_target = op(child, 'D3', ODD3)
        pattern = position('(3,2,d,1)')
        assert step_target == replace(pattern, (1, -2))
        bounds = match_contract(step_target, pattern, ODD3, ODD1)
        assert bounds['parameter_affine'] == (1, -2)
        return {'kind': kind,
                'base_branch': {'parameter': 1, 'child': show(base_child), 'operation': 'M12', 'contract': base_call},
                'step_branch': {'domain': ODD3, 'operation': 'D3', 'target': show(step_target),
                                'range_check': bounds, 'parameter_drop': 2,
                                'rank': '(d-1)/2', 'rank_drop': 1},
                'domain_partition': 'odd d>=1 is exactly d=1 or odd d>=3'}
    if kind == 'P_five_endpoint':
        assert family == 'P' and dom == ODD1
        assert claim.startswith('D3 reaches (5,d,0)=1')
        assert 'Old at d=1' in claim and 'Bare at odd d>=3' in claim
        target = op(child, 'D3', dom)
        assert target == position('(5,d,0)')
        base_call = contract_use('OldY5', replace(target, (0, 1)), None, proved)
        step_call = contract_use('Bare5', target, ODD3, proved)
        assert base_call['source_value'] == step_call['source_value'] == 1
        return {'kind': kind, 'operation': 'D3', 'target': show(target),
                'base_branch': {'parameter': 1, 'contract': base_call},
                'step_branch': {'domain': ODD3, 'contract': step_call},
                'domain_partition': 'odd d>=1 is exactly d=1 or odd d>=3'}
    raise AssertionError(kind)


def actual_p1_record(parent, generated, prior_record, proved):
    """Materialize the required induction base, not a parameter sample.

    No new successor generator is called: verify the eight already complete
    universal operation rows as literal P1 moves, with the exact base replies.
    """
    p1 = replace(parent, (0, 1))
    assert p1 == position('(3,2,1,1)')
    records = {tuple(r['operations']): r for r in prior_record['rows']}
    result = {'parent': show(p1), 'purpose': 'required actual base of the odd two-step induction', 'rows': []}
    targets = {'D3': ('M12', 'F', '(5,0,1)'),
               'M12': ('D3', 'OldY5', '(5,1,0)'),
               'M23': ('D3', 'Bare3', '(3,3,0)'),
               'drop': ('D1', 'B', '(2,2,1)')}
    literal_children = set()
    labels_seen = set()
    for child, labs in generated.items():
        assert len(labs) == 1
        lab = labs[0]
        labels_seen.add(lab)
        literal_child = replace(child, (0, 1))
        assert op(p1, lab, None) == literal_child
        assert literal_child not in literal_children
        literal_children.add(literal_child)
        rec = records[tuple(labs)]
        row = {'operation': lab, 'child': show(literal_child),
               'final_state': rec['profile']['final'], 'state_certificate': 'universal seed-1/EE identity above'}
        if rec['classification'] == 'P':
            assert lab not in targets
            row['classification'] = 'P'
        else:
            action, name, target_text = targets[lab]
            target = op(literal_child, action, None)
            assert target == position(target_text)
            call = contract_use(name, target, None, proved)
            assert call['source_value'] == 1
            row.update(classification='has SG-1 reply', reply=action, contract=call)
        result['rows'].append(row)
    assert labels_seen == {'D1', 'D2', 'D3', 'D4', 'M12', 'M23', 'M34', 'drop'}
    assert len(literal_children) == 8
    assert sum(r['classification'] == 'P' for r in result['rows']) == 4
    result['scope'] = 'eight universal rows specialized as the necessary actual base; no extra family table or SG evaluation'
    return result


def main():
    assert sha(MAIN.read_bytes()) == MAIN_HASH
    text = MAIN.read_text()
    binding = source_binding(text)
    geometry = geometric_contracts()
    statements = statement_tables(text)
    claimed_profiles = stated_profiles(text)
    dfa, accepting = literals(ROOT / 'accepted/research/crim4_family_automaton_check.py')
    observations = {'main_sha256': MAIN_HASH, 'binding': binding,
                    'geometry_and_fixed_contracts': geometry,
                    'families': [], 'collision_pairs': []}
    proved = set()
    actions_seen = set(); profiles_seen = set()
    totals = {'tables': 0, 'raw_operations': 0, 'distinct_successors': 0,
              'P_successors': 0, 'other_successors': 0, 'affine_pairs': 0,
              'reply_rows': 0, 'exact_old_value_rows': 0}
    for family, (_marker, parent_text, dom, symbol, _state, _claim) in DEFINITIONS.items():
        parent = position(parent_text)
        raw, generated = one_step(parent, dom)
        listed = {}
        for row in statements[family]:
            assert row['child'] not in listed, family
            listed[row['child']] = row
        assert set(listed) == set(generated), (family, 'complete exact child sets differ')
        record = {'name': family, 'parent': show(parent, symbol), 'domain': dom,
                  'raw_operations': len(raw), 'distinct_successors': len(generated), 'rows': []}
        p_count = n_count = reply_count = exact_count = 0
        for child, labs in generated.items():
            row = listed[child]
            assert tuple(labs) == row['labels'], (family, labs, row['labels'])
            actual = profile(child, dom, dfa)
            if row['state'] is not None:
                assert row['state'] == actual['final'], (family, labs, row['state'], actual)
            key = (family, tuple(labs))
            if key in claimed_profiles:
                claimed = claimed_profiles[key]
                assert {k: actual[k] for k in claimed} == claimed, (family, labs, claimed, actual)
                profiles_seen.add(key)
            else:
                assert key in {('Eshort', ('M34',)), ('Eshort', ('drop',))}
            entry = {'operations': labs, 'child': show(child, symbol), 'affine_child': child,
                     'profile': actual, 'manuscript_claim': row['claim']}
            if actual['final'] in accepting:
                assert key not in ACTIONS, (family, labs)
                assert row['claim'].startswith('P') or (family == 'F' and row['claim'].startswith('0 by'))
                entry['classification'] = 'P'; p_count += 1
                if family == 'F' and tuple(labs) == ('M12', 'M23'):
                    entry['also_source_call'] = contract_use('S2BarOdd', child, dom, proved)
                    assert entry['also_source_call']['source_value'] == 0
                if family == 'F' and labs == ['D3']:
                    w = word(child)
                    assert len(w) == 8 and w.startswith('EE') and w.endswith('NN')
                    entry['also_protected_end_call'] = {'source': 'Old Lemma 1', 'word': w, 'length': 8}
            else:
                assert key in ACTIONS, (family, labs, actual)
                checked = check_action(family, tuple(labs), child, dom, row['claim'], proved)
                entry.update(classification='N', exclusion=checked)
                actions_seen.add(key); n_count += 1
                if checked['kind'] == 'exact':
                    exact_count += 1
                else:
                    reply_count += 1
            record['rows'].append(entry)
        assert p_count >= 1
        pairs = list(combinations(generated, 2))
        for left, right in pairs:
            solution = collision(left, right, dom)
            assert not solution['possible'], (family, show(left, symbol), show(right, symbol), solution)
            observations['collision_pairs'].append({'family': family, 'domain': dom,
                'left': show(left, symbol), 'right': show(right, symbol), **solution})
        record.update(P_successors=p_count, other_successors=n_count,
                      reply_rows=reply_count, exact_old_value_rows=exact_count,
                      collision_pairs=len(pairs))
        if family == 'P':
            observations['actual_P1_base'] = actual_p1_record(parent, generated, record, proved)
        observations['families'].append(record)
        proved.add(family)
        for target_key, amount in [('tables', 1), ('raw_operations', len(raw)), ('distinct_successors', len(generated)),
                                  ('P_successors', p_count), ('other_successors', n_count), ('affine_pairs', len(pairs)),
                                  ('reply_rows', reply_count), ('exact_old_value_rows', exact_count)]:
            totals[target_key] += amount
        print(f'{family}: operations={len(raw)}, distinct={len(generated)}, P={p_count}, other={n_count}, reply_rows={reply_count}, exact_old_value_rows={exact_count}, collision_pairs={len(pairs)}')
    assert actions_seen == set(ACTIONS)
    assert profiles_seen == set(claimed_profiles)
    assert proved == set(DEFINITIONS)
    observations['totals'] = totals
    observations['profiles_matched'] = len(profiles_seen)
    observations['scope_boundary'] = 'Only new support values, A=1 and original M34 L=1; no parent equality or another original-parent row'
    # The original parent is used for this single prescribed edge only.
    original_parent = position('(1,1,1,1,1,1,d,1,1)')
    assert op(original_parent, 'M34', ODD3) == position('(1,1,2,1,1,d,1,1)')
    observations['original_parent_edge'] = {'parent': show(original_parent), 'operation': 'M34',
        'child': '(1,1,2,1,1,d,1,1)', 'claimed_child_value': 1,
        'consequence': 'this child differs from two; no original-parent value evaluated'}
    (ROOT / 'main.observations.json').write_text(json.dumps(observations, indent=2) + '\n')
    print(json.dumps(totals, sort_keys=True))
    print('Actual P1 base: eight literal rows, four P and four prescribed value-one replies, including the zero-containing D3 child.')
    print('Inductions: J has c -> c-2 >=0 with actual J0; P has d -> d-2 >=1 with actual P1. Each rank drops by one.')
    print(f'Stated DFA certificates matched: {len(profiles_seen)}; all remaining Eshort rows have prescribed replies.')
    print('Auxiliary package: sealed bytes and contracts reused, no mathematical rerun.')
    print('Execution scope: nine named one-step tables; literal replies and required induction base; exact equations and finite transition identities only.')


if __name__ == '__main__':
    main()

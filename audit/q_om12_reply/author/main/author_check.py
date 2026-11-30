"""Author bookkeeping for the single complete O-M12 table, never an independent grade."""
from pathlib import Path
from fractions import Fraction
import argparse
import hashlib
import itertools
import json
import re
import subprocess
import symbolic as s

PIN = '30f25b37b1f39a9080e8f2e5ce915bb01853c821'
PROOFS = {
    'CRIM4_Q_O_M12_VALUE_ONE.md': 'f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c',
    'CRIM4_Q_O_M12_LEFT_SUPPORT.md': '5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c',
    'CRIM4_Q_O_M12_RIGHT_SUPPORT.md': '2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
}
SOURCES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md': '1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
    'CRIM4_Q_D4_O_TWO_REDUCTION.md': '55e4c50257f9207a2e55a88b04bd3267098439d2cb88cabc4208a9be5fdb2ce8',
    'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '211440b84b4be42336a7360ccadd6919f4d75b6151dff1b61e5c15fc4491003a',
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def t(*coordinates):
    return tuple(map(s.A, coordinates))

def move(source, operation):
    if operation == 'drop':
        return source[:-1]
    if operation.startswith('D'):
        i = int(operation[1:]) - 1
        a, b = source[i]
        assert a >= 0 and 3*a+b > 0
        child = list(source)
        child[i] = (a, b-1)
        while child and child[0] == (0, 0):
            child.pop(0)
        return tuple(child)
    i, j = int(operation[1])-1, int(operation[2])-1
    assert j == i+1
    a, b = source[i]
    c, d = source[j]
    return source[:i] + ((a+c, b+d),) + source[j+1:]

def pairs(rows):
    records = []
    for i, j in itertools.combinations(range(len(rows)), 2):
        a, b = rows[i], rows[j]
        record = {'row_indices': [i, j], 'source_rows': [s.fmt(a), s.fmt(b)]}
        if len(a) != len(b):
            record['result'] = 'inconsistent lengths'
        else:
            equations = [[x-z, w-y] for (x, y), (z, w) in zip(a, b)]
            value = None
            impossible = False
            for coefficient, constant in equations:
                if not coefficient:
                    impossible |= bool(constant)
                else:
                    candidate = Fraction(constant, coefficient)
                    if value is not None and value != candidate:
                        impossible = True
                    value = candidate
            record['coordinate_equations_coefficient_d_equals_constant'] = equations
            if impossible:
                record['result'] = 'inconsistent equations'
            else:
                assert value is not None, 'Ungrouped identical rows'
                allowed = value.denominator == 1 and value >= 3 and int(value) % 2 == 1
                assert not allowed, record
                record['result'] = 'only solution outside odd d>=3'
                record['rational_solution'] = str(value)
        records.append(record)
    return records

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--proof-dir', required=True, type=Path)
    ap.add_argument('--output-dir', required=True, type=Path)
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    texts = {}
    for name, h in PROOFS.items():
        data = (args.proof_dir / name).read_bytes()
        assert digest(data) == h, name
        texts[name] = data.decode()
    sources = {}
    for name, h in SOURCES.items():
        data = subprocess.check_output(['git', '-C', str(args.repo), 'show', PIN + ':research/' + name])
        assert digest(data) == h, name
        sources[name] = data.decode()
    assert 'G(C_d)=1' in sources['CRIM4_Q_D4_CGAP_OBSTRUCTION.md']
    assert 'd\\ge3\\text{ odd}' in sources['CRIM4_Q_D4_CGAP_OBSTRUCTION.md']
    assert '### 4.2 Wj:' in sources['CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md']
    assert 'Domain: odd d>=3.' in sources['CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md']
    s.configure(args.repo)
    d = s.C
    V = t(2,1,0,0,1,d,1,1)
    table = s.table('V12', V, 3)
    assert table['raw_operations'] == 14 and table['distinct_rows'] == 12
    assert not table['domain_collisions']
    main_text = texts['CRIM4_Q_O_M12_VALUE_ONE.md']
    printed_section = main_text.split('## 2.')[1].split('## 3.')[0]
    printed = {}
    for line in printed_section.splitlines():
        if not line.startswith('| ') or not re.match(r'\| (D\d+|M\d+|drop)', line):
            continue
        columns = [x.strip() for x in line.strip('|').split('|')]
        printed[columns[0]] = (re.findall(r'\([^()]*,[^()]*\)', columns[1])[-1], int(columns[2]))
    assert len(printed) == 12
    by_operation = {}
    affine_rows = []
    for row in table['rows']:
        key = ','.join(row['operations'])
        assert printed[key] == (row['tuple'], row['dfa']['state']), key
        profile = row['dfa']
        assert profile['r'] == profile['EE_r'] and 'tail_after_one_pair' not in profile
        rendered = '| ' + key + ' | ' + profile['u'] + ' | ' + str(profile['q']) + ' | ' + str(profile['minimum_exponent']) + ' | ' + str(profile['r']) + ' | ' + str(profile['EE_r']) + ' | ' + profile['v'] + ' | ' + str(profile['state']) + ' |'
        assert rendered in main_text, key
        for op in row['operations']:
            by_operation[op] = row['affine']
        affine_rows.append(row['affine'])
    exact_pairs = pairs(affine_rows)
    assert len(exact_pairs) == 66
    zero_keys = {','.join(row['operations']) for row in table['rows'] if row['dfa']['P']}
    assert zero_keys == {'D1','D2','D6','D8','M12','M23,M34,M45','M56','M78'}
    specifications = [
        ('D5','D8',t(2,1,0,0,0,d,1,0),'new left Z',3,1),
        ('D7','D8',t(2,1,0,0,1,d,0,0),'new right U',3,1),
        ('M67','M56',t(2,1,0,0,(1,2),1),'old Wj at d+2',5,1),
        ('drop','D1',t(1,1,0,0,1,d,1),'old Cgap at d',3,1),
    ]
    replies = []
    for parent_op, reply_op, target, contract, least, parity in specifications:
        source = by_operation[parent_op]
        assert move(source, reply_op) == target
        assert least >= 3 and parity == 1
        replies.append({'V12_operation':parent_op,'source':s.fmt(source),'reply_operation':reply_op,
                        'target':s.fmt(target),'value':1,'contract':contract,
                        'parameter_minimum':least,'parameter_parity':parity})
    O = t(1,1,1,0,0,1,d,1,1)
    assert move(O, 'M12') == V
    old_residual = ['D2','D8','M12','M89']
    new_residual = [x for x in old_residual if x != 'M12']
    assert new_residual == ['D2','D8','M89']
    q33 = re.split(r'^## 33\.', sources['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'], flags=re.MULTILINE)[1]
    q33 = re.split(r'^## 34\.', q33, flags=re.MULTILINE)[0]
    residual_section = re.split(r'^### 33\.3 ', q33, flags=re.MULTILINE)[1]
    residual_section = re.split(r'^### 33\.4 ', residual_section, flags=re.MULTILINE)[0]
    recorded_residual = re.findall(r'^\| (D\d+|M\d+) \| ([^|]+) \|$', residual_section, flags=re.MULTILINE)
    assert [name for name, child in recorded_residual] == old_residual
    assert [child.strip() for name, child in recorded_residual] == [
        '(1,0,1,0,0,1,d,1,1)', '(1,1,1,0,0,1,d,0,1)',
        '(2,1,0,0,1,d,1,1)', '(1,1,1,0,0,1,d,2)']
    observation = {'role':'author bookkeeping only; independent acceptance is separate',
        'accepted_input':PIN,'frozen_manuscript_hashes':PROOFS,'source_hashes':SOURCES,
        'table':table,'all_exact_pairs':exact_pairs,'zero_rows':sorted(zero_keys),'reply_edges':replies,
        'original_O_edge':{'source':s.fmt(O),'operation':'M12','target':s.fmt(V)},
        'mex_certificate':{'zero_present':True,'each_option_avoids_one':True,'exact_value':1},
        'scope':{'closed_O_row':'M12','old_noncentral':old_residual,'new_noncentral':new_residual,
                 'general_pointwise_conditions':4,'d3_pointwise_conditions':3,
                 'central_requires_actual_smaller_O_value':True,'original_parent_odd_ge5':'13/18','original_parent_d3':'12/18'}}
    (args.output_dir / 'observations.json').write_text(json.dumps(observation,indent=2)+'\n')
    (args.output_dir / 'source_hashes.json').write_text(json.dumps(SOURCES,indent=2)+'\n')
    print(json.dumps({'role':observation['role'],'complete_tables':1,'raw_operations':14,
                      'distinct_rows':12,'pair_equations':66,'profiles':12,'zero_rows':8,
                      'one_excluding_replies':replies,'O_edge':observation['original_O_edge'],
                      'mex_certificate':observation['mex_certificate'],'scope':observation['scope']},indent=2))

if __name__ == '__main__':
    main()

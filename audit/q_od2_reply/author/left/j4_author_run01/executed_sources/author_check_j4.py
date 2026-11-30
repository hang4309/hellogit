"""Author bookkeeping for the frozen J4 obstruction; no independent verdict."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import affine_author as a

MANUSCRIPT_SHA = '559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391'
PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
SOURCE_HASHES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md': '8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
    'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md': 'dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d',
    'CRIM4_Q_D4_U2_OBSTRUCTION.md': '20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tup(t):
    return tuple(map(a.cv, t))


def one_move(source, operation):
    if operation == 'drop':
        return source[:-1]
    if operation.startswith('D'):
        i = int(operation[1:]) - 1
        aa, bb = source[i]
        assert aa * 3 + bb > 0
        result = list(source)
        result[i] = (aa, bb - 1)
        while result and result[0] == (0, 0):
            result.pop(0)
        return tuple(result)
    assert operation.startswith('M') and len(operation) == 3
    i, j = int(operation[1]) - 1, int(operation[2]) - 1
    assert j == i + 1
    aa, bb = source[i]
    cc, dd = source[j]
    return source[:i] + ((aa + cc, bb + dd),) + source[j + 1:]


def checked_table(name, source, claims, raw_count, pairs):
    actual = a.table(name, source, 3)
    assert actual['raw_count'] == raw_count
    assert actual['distinct_rows'] == len(claims)
    assert len(actual['pair_equations']) == pairs
    for row, (ops, target, p, value) in zip(actual['rows'], claims, strict=True):
        assert row['ops'] == ops and tuple(row['affine']) == tup(target)
        u, q, exponent, seed, suffix, final = p
        wanted = {'u': u, 'q': q, 'minimum_exponent': exponent, 'states': [seed],
                  'repeat_index': 0, 'EE_images': [seed], 'v': suffix,
                  'final': [final], 'P': final in a.ACCEPTING}
        assert row['profile'] == wanted
        row['manuscript_value_certificate'] = value
    return actual


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, required=True)
    ap.add_argument('--manuscript', type=Path, required=True)
    ap.add_argument('--output-dir', type=Path, required=True)
    args = ap.parse_args()
    assert a.PIN == PIN
    assert sha(args.manuscript.read_bytes()) == MANUSCRIPT_SHA
    sources, texts = {}, {}
    for name, expected in SOURCE_HASHES.items():
        argv = ['git', 'show', PIN + ':research/' + name]
        data = subprocess.check_output(argv, cwd=args.repo)
        assert sha(data) == expected, name
        sources[name] = {'actual_argv': argv, 'bytes': len(data), 'sha256': expected}
        texts[name] = data.decode()
    assert 'For odd c>=3, the bare position $(c,2)$ has SG 2:' in texts['CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md']
    assert r'G(A_c)=1\quad(c\ge2\text{ even}).}\tag{3}' in texts['CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md']
    assert r'G(E(c))=2\ (c\text{ odd})' in texts['CRIM4_Q_D4_U2_OBSTRUCTION.md']
    assert r'E(c)=(1,0,0,0,1,c)' in texts['CRIM4_Q_D4_U2_OBSTRUCTION.md']
    a.init(args.repo)
    d = a.D
    j_claims = [
        (['D1'], (1,d,2), ('EN',3,3,11,'NEEN',12), 'not 2: D1 to BareTwo'),
        (['D6'], (1,0,0,0,0,0,d,2), ('ENNNNNN',7,3,8,'NEEN',2), 0),
        (['D7'], (1,0,0,0,0,1,(1,-1),2), ('ENNNNNEN',10,2,2,'NEEN',2), 0),
        (['D8'], (1,0,0,0,0,1,d,1), ('ENNNNNEN',10,3,4,'NEN',2), 0),
        (['M12','M23','M34','M45','M56'], (1,0,0,0,1,d,2), ('ENNNNEN',5,3,8,'NEEN',2), 0),
        (['M67'], (1,0,0,0,0,(1,1),2), ('ENNNNN',3,4,9,'NEEN',9), 1),
        (['M78'], (1,0,0,0,0,1,(1,2)), ('ENNNNNEN',10,5,4,'N',8), 'not 2: M12 to OldE(d+2)'),
        (['drop'], (1,0,0,0,0,1,d), ('ENNNNNEN',10,3,4,'N',8), 'not 2: M12 to OldE(d)'),
    ]
    c_claims = [
        (['D1'], (1,d,1,1), ('EN',3,3,11,'NENEN',14), 0),
        (['D6'], (1,0,0,0,0,0,d,1,1), ('ENNNNNN',7,3,8,'NENEN',5), 'unassigned positive'),
        (['D7'], (1,0,0,0,0,1,(1,-1),1,1), ('ENNNNNEN',10,2,2,'NENEN',5), 'unassigned positive'),
        (['D8'], (1,0,0,0,0,1,d,0,1), ('ENNNNNEN',10,3,4,'NNEN',5), 'unassigned positive'),
        (['D9'], (1,0,0,0,0,1,d,1,0), ('ENNNNNEN',10,3,4,'NENN',5), 'unassigned positive'),
        (['M12','M23','M34','M45','M56'], (1,0,0,0,1,d,1,1), ('ENNNNEN',5,3,8,'NENEN',5), 'unassigned positive'),
        (['M67'], (1,0,0,0,0,(1,1),1,1), ('ENNNNN',3,4,9,'NENEN',12), 'unassigned positive'),
        (['M78'], (1,0,0,0,0,1,(1,1),1), ('ENNNNNEN',10,4,2,'NEN',5), 'unassigned positive'),
        (['M89'], (1,0,0,0,0,1,d,2), ('ENNNNNEN',10,3,4,'NEEN',5), 2),
        (['drop'], (1,0,0,0,0,1,d,1), ('ENNNNNEN',10,3,4,'NEN',2), 0),
    ]
    j = checked_table('J4 proof', (1,0,0,0,0,1,d,2), j_claims, 12, 28)
    c = checked_table('C=A-D3 candidate inventory', (1,0,0,0,0,1,d,1,1), c_claims, 14, 45)
    edge_claims = [
        ((1,d,2), 'D1', (d,2), 'J proof: BareTwo(d)=2'),
        ((1,0,0,0,0,1,(1,2)), 'M12', (1,0,0,0,1,(1,2)), 'J proof: OldE(d+2)=2'),
        ((1,0,0,0,0,1,d), 'M12', (1,0,0,0,1,d), 'J proof: OldE(d)=2'),
        ((1,0,1,0,0,1,d,1,1), 'D3', (1,0,0,0,0,1,d,1,1), 'A-D3 source identification'),
        ((1,0,0,0,0,1,d,1,1), 'M89', (1,0,0,0,0,1,d,2), 'C exclusion by new J=2'),
    ]
    edges = []
    for source, operation, target, use in edge_claims:
        st, tt = tup(source), tup(target)
        assert one_move(st, operation) == tt
        edges.append({'source': a.fmt(st), 'operation': operation,
                      'target': a.fmt(tt), 'use': use})
    domains = []
    for contract, offset, minimum, parity in [
        ('BareTwo',0,3,1), ('EvenA',1,2,0), ('OldE',0,1,1), ('OldE',2,1,1),
    ]:
        actual_minimum = 3 + offset
        assert actual_minimum >= minimum and actual_minimum % 2 == parity
        domains.append({'contract': contract, 'source_domain': 'd=3+2n, n>=0',
                        'parameter_offset': offset, 'actual_minimum': actual_minimum,
                        'required_minimum': minimum, 'parity': parity, 'step': 2})
    assert tuple(j['rows'][5]['affine']) == tup((1,0,0,0,0,(1,1),2))
    assert tuple(c['rows'][8]['affine']) == tuple(j['affine_source'])
    result = {
        'role': 'author bookkeeping; not independent acceptance',
        'pin': PIN, 'manuscript_sha256': MANUSCRIPT_SHA, 'sources': sources,
        'tables': [j,c], 'literal_edges': edges, 'old_contract_substitutions': domains,
        'counts': {'complete_tables': 2, 'raw_operations': 26, 'within_table_rows': 18,
                   'affine_pairs': 73, 'child_EE_profiles': 18, 'actual_edges': 5,
                   'distinct_old_positive_contracts': 3, 'old_positive_contract_uses': 4,
                   'complete_mex_arguments': 1},
        'proof_core_counts': {'tables': 1, 'raw': 12, 'rows': 8, 'pairs': 28, 'profiles': 8},
        'candidate_inventory_counts': {'tables': 1, 'raw': 14, 'rows': 10, 'pairs': 45, 'profiles': 10},
        'mex_certificate': {'source': j['source'], 'zero_rows': ['D6','D7','D8','M12=M23=M34=M45=M56'],
                            'one_row': 'M67 by old EvenA(d+1)', 'remaining_rows_exclude_two': True, 'mex': 2},
        'derived_claim': 'C=(1,0,0,0,0,1,d,1,1)!=2 for odd d>=3',
        'scope': 'No exact C/A/O value, no new O row closure, no c=2 extrapolation or J1 assertion.',
        'old_B_inventory_counted': False,
        'T_even_and_Z_exploration_counted': False,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'role': result['role'], 'manuscript_sha256': MANUSCRIPT_SHA,
                      'counts': result['counts'], 'proof_core_counts': result['proof_core_counts'],
                      'candidate_inventory_counts': result['candidate_inventory_counts'],
                      'J_final_states': [r['profile']['final'][0] for r in j['rows']],
                      'C_final_states': [r['profile']['final'][0] for r in c['rows']],
                      'literal_edges': edges, 'mex_certificate': result['mex_certificate'],
                      'derived_claim': result['derived_claim']}, indent=2))


if __name__ == '__main__':
    main()

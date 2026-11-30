"""Author bookkeeping for frozen even T; explicit one-layer objects only."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import affine_author as a

PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
MANUSCRIPT_SHA = '4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be'
SOURCE_HASHES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_O_M67_EVEN_REPLY.md': '11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
    'CRIM4_Q_O_D8_THREE_ZERO_REPLY.md': '742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd',
    'CRIM4_Q_D4_U1_OBSTRUCTION.md': '144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    'CRIM4_Q_O_EVEN_GAP_REPLY.md': 'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md': '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
    'CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md': '2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tup(t):
    return tuple(map(a.cv, t))


def fmt(t, variable):
    return a.fmt(t).replace('d', variable)


def one_move(source, operation, minimum):
    if operation == 'drop':
        assert source
        return source[:-1]
    if operation.startswith('D'):
        i = int(operation[1:]) - 1
        aa, bb = source[i]
        assert aa * minimum + bb > 0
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


def check_variable_table(name, source, claims, raw, pairs):
    actual = a.table(name, source, 2)
    actual['source'] = fmt(actual['affine_source'], 'c')
    actual['domain'] = 'c=2+2n, n>=0'
    assert actual['raw_count'] == raw and actual['distinct_rows'] == len(claims)
    assert len(actual['pair_equations']) == pairs
    for row, (ops, target, p, certificate) in zip(actual['rows'], claims, strict=True):
        assert row['ops'] == ops and tuple(row['affine']) == tup(target)
        u, q, exponent, seed, suffix, final = p
        assert row['profile'] == {
            'u': u, 'q': q, 'minimum_exponent': exponent, 'states': [seed],
            'repeat_index': 0, 'EE_images': [seed], 'v': suffix,
            'final': [final], 'P': final in a.ACCEPTING,
        }
        row['tuple'] = fmt(row['affine'], 'c')
        row['manuscript_certificate'] = certificate
    return actual


def fixed_word(t):
    assert all(isinstance(x, int) and x >= 0 for x in t) and t[0] > 0
    return ''.join('E' * x + 'N' for x in t)


def word_tuple(word):
    result, count = [], 0
    for letter in word:
        if letter == 'E':
            count += 1
        else:
            assert letter == 'N'
            result.append(count)
            count = 0
    assert count == 0 and result and result[0] > 0
    return tuple(result)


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
    guards = [
        ('CRIM4_Q_O_M67_EVEN_REPLY.md', r'G(S_c)=1\quad(c\ge4\text{ even}).}\tag{2}'),
        ('CRIM4_Q_O_D8_THREE_ZERO_REPLY.md', '| S2 | (2,0,0,0,2,0,0)'),
        ('CRIM4_Q_D4_U1_OBSTRUCTION.md', r'G(R_3(c))=2\ (c\text{ even}),\quad c\ge1.}\tag{2}'),
        ('CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md', r'G(F_{d,k}(q))=2'),
        ('CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md', '### 3.6 The K base: $(1,1,0,0,2,0,1)$'),
        ('CRIM4_Q_O_EVEN_GAP_REPLY.md', 'Every new parameter below is even c>=4.'),
        ('CRIM4_Q_O_EVEN_GAP_REPLY.md', r'G(E_c)=2.}\tag{3}'),
        ('CRIM4_Q_D4_CGAP_OBSTRUCTION.md', r'G(L_d)=2\quad(d\ge1\text{ odd}).}\tag{6}'),
        ('CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md', r'G(R_c)=2,\qquad G(L_c)=1\qquad(c\ge2\text{ even}).'),
        ('CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md', 'G(2,0,c)=1 for odd c, and 2 for even c>=2.'),
        ('CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md', '### 3.1 G(2,c,2)=2 for even c>=2'),
    ]
    for name, fragment in guards:
        assert fragment in texts[name], (name, fragment)
    a.init(args.repo)
    c = a.D
    z_claims = [
        (['D1'], (1,0,0,0,c,0,0), ('ENNNN',7,2,5,'NNN',2), 0),
        (['D3'], (1,0,0,0,0,0,c,0,0), ('ENNNNNN',7,2,5,'NNN',2), 0),
        (['D7'], (1,0,1,0,0,0,(1,-1),0,0), ('ENNENNNN',2,1,4,'NNN',2), 0),
        (['M12','M23'], (1,1,0,0,0,c,0,0), ('ENENNNN',13,2,12,'NNN',9), 'not 1 by M12 to old S or actual S2'),
        (['M34','M45','M56','M67'], (1,0,1,0,0,c,0,0), ('ENNENNN',5,2,5,'NNN',2), 0),
        (['M78','M89','drop'], (1,0,1,0,0,0,c,0), ('ENNENNNN',2,2,2,'NN',2), 0),
    ]
    t_claims = [
        (['D1'], (1,0,0,0,c,0,1), ('ENNNN',7,2,5,'NNEN',5), 'not 2 by drop to old R3(c)'),
        (['D3'], (1,0,0,0,0,0,c,0,1), ('ENNNNNN',7,2,5,'NNEN',5), 'not 2: actual H1 at c2, BareF at c>=4'),
        (['D7'], (1,0,1,0,0,0,(1,-1),0,1), ('ENNENNNN',2,1,4,'NNEN',5), 'not 2: actual H2 at c2, T(c-2) by strict induction at c>=4'),
        (['D9'], (1,0,1,0,0,0,c,0,0), ('ENNENNNN',2,2,2,'NNN',5), 1),
        (['M12','M23'], (1,1,0,0,0,c,0,1), ('ENENNNN',13,2,12,'NNEN',12), 'not 2 by M23 to CF: actual CF2 or ordinary c>=4'),
        (['M34','M45','M56','M67'], (1,0,1,0,0,c,0,1), ('ENNENNN',5,2,5,'NNEN',5), 'not 2 by M12 to CF: actual CF2 or ordinary c>=4'),
        (['M78','M89'], (1,0,1,0,0,0,c,1), ('ENNENNNN',2,2,2,'NEN',5), 'not 2 by drop: actual E2 or old E-even c>=4'),
        (['drop'], (1,0,1,0,0,0,c,0), ('ENNENNNN',2,2,2,'NN',2), 0),
    ]
    z = check_variable_table('Z_even', (1,0,1,0,0,0,c,0,0), z_claims, 12, 15)
    t = check_variable_table('T_even', (1,0,1,0,0,0,c,0,1), t_claims, 13, 28)
    e = a.table('actual_E2_fixed', (1,0,1,0,0,0,2), 0)
    e_claims = [
        (['D1'], (1,0,0,0,2), 'ENNNNEEN', 2, 0),
        (['D3'], (1,0,0,0,0,0,2), 'ENNNNNNEEN', 2, 0),
        (['D7'], (1,0,1,0,0,0,1), 'ENNENNNNEN', 8, 'not 2 by M12 to old actual L1'),
        (['M12','M23'], (1,1,0,0,0,2), 'ENENNNNEEN', 9, 1),
        (['M34','M45','M56','M67'], (1,0,1,0,0,2), 'ENNENNNEEN', 2, 0),
        (['drop'], (1,0,1,0,0,0), 'ENNENNNN', 2, 0),
    ]
    assert e['raw_count'] == 10 and e['distinct_rows'] == 6 and len(e['pair_equations']) == 15
    for row, (ops, target, word, final, certificate) in zip(e['rows'], e_claims, strict=True):
        assert row['ops'] == ops and tuple(row['affine']) == tup(target)
        assert fixed_word(target) == word
        assert row['profile'] == {'word': word, 'final': [final], 'P': final in a.ACCEPTING}
        row['manuscript_certificate'] = certificate

    conjugacies = []
    conj_claims = [
        ('H1',(1,0,0,0,0,0,2,0),'ENNNNNNEENN',(2,0,6),'EENNEEEEEEN',2,'new fixed application; old D-row at6'),
        ('H2',(1,0,1,0,0,0,1,0),'ENNENNNNENN',(2,4,2),'EENEEEENEEN',2,'new fixed application; old Two-terminal-two at4'),
        ('old_S2',(2,0,0,0,2,0,0),'EENNNNEENNN',(3,0,4,0),'EEENNEEEENN',1,'old accepted fixed boundary, not a new result'),
    ]
    for name, source, word, target, target_word, value, role in conj_claims:
        assert fixed_word(source) == word and fixed_word(target) == target_word
        actual_word = ''.join('N' if s == 'E' else 'E' for s in reversed(word))
        assert actual_word == target_word and word_tuple(actual_word) == target
        conjugacies.append({'name': name, 'source': source, 'word': word, 'conjugate': target,
                            'conjugate_word': actual_word, 'old_value': value, 'role': role})

    # Every tuple below is manually named. No reply search or descendant expansion.
    edge_claims = [
        ('Z_reply',(1,1,0,0,0,c,0,0),'M12',(2,0,0,0,c,0,0),2,'c','c even>=2; target old S>=4 or actual S2'),
        ('E2_reply',(1,0,1,0,0,0,1),'M12',(1,1,0,0,0,1),0,'c','fixed; old L1=2'),
        ('T_D1',(1,0,0,0,c,0,1),'drop',(1,0,0,0,c,0),2,'c','old R3(c)=2, even>=2'),
        ('T_D3_ge4',(1,0,0,0,0,0,c,0,1),'D1',(c,0,1),4,'c','BareF, even>=4'),
        ('T_D3_at2',(1,0,0,0,0,0,2,0,1),'drop',(1,0,0,0,0,0,2,0),0,'c','fixed H1=2'),
        ('T_D7_at2',(1,0,1,0,0,0,1,0,1),'drop',(1,0,1,0,0,0,1,0),0,'c','fixed H2=2'),
        ('T_D7_ge4',(1,0,1,0,0,0,(1,-1),0,1),'D7',(1,0,1,0,0,0,(1,-2),0,1),4,'c','T(c-2) by strictly smaller even rank'),
        ('T_M12',(1,1,0,0,0,c,0,1),'M23',(1,1,0,0,c,0,1),2,'c','CF>=4 or actual CF2'),
        ('T_M34',(1,0,1,0,0,c,0,1),'M12',(1,1,0,0,c,0,1),2,'c','CF>=4 or actual CF2'),
        ('T_M78',(1,0,1,0,0,0,c,1),'drop',(1,0,1,0,0,0,c),2,'c','old E-even>=4 or new actual E2'),
        ('C_D6_identification',(1,0,1,0,0,1,c,0,1),'D6',(1,0,1,0,0,0,c,0,1),3,'d','odd d>=3'),
        ('C_D7_identification',(1,0,1,0,0,1,c,0,1),'D7',(1,0,1,0,0,1,(1,-1),0,1),3,'d','odd d>=3'),
        ('C_D6_reply',(1,0,1,0,0,0,c,0,1),'D7',(1,0,1,0,0,0,(1,-1),0,1),3,'d','T(d-1)=2, even>=2'),
        ('C_D7_reply',(1,0,1,0,0,1,(1,-1),0,1),'D6',(1,0,1,0,0,0,(1,-1),0,1),3,'d','T(d-1)=2, even>=2'),
    ]
    edges = []
    for name, source, op, target, minimum, variable, domain in edge_claims:
        st, tt = tup(source), tup(target)
        assert one_move(st,op,minimum) == tt, name
        edges.append({'name': name, 'source': fmt(st,variable), 'operation': op,
                      'target': fmt(tt,variable), 'domain_and_use': domain})
    assert len(edges) == 14

    ordinary_domains = [
        ('R3',2,1,0), ('Bare F leading c',4,3,0), ('CF',4,4,0),
        ('Old E-even',4,4,0), ('S-even',4,4,0),
    ]
    domain_records = []
    for name, used_min, required_min, parity in ordinary_domains:
        assert used_min >= required_min and used_min % 2 == parity
        domain_records.append({'contract': name, 'used_minimum': used_min,
                               'required_minimum': required_min, 'parity': parity, 'step': 2})
    assert (4 + 1) % 2 == 1  # Bare F uses q=0,k=1 and c+1 odd.
    fixed_domains = [('CF2',2,2,0), ('S2',2,2,0), ('L-odd',1,1,1),
                     ('L-even',2,2,0), ('D-row',6,2,0), ('Two-terminal-two',4,2,0)]
    for name, used, minimum, parity in fixed_domains:
        assert used >= minimum and used % 2 == parity
        domain_records.append({'contract': name, 'actual_fixed_parameter': used,
                               'required_minimum': minimum, 'parity': parity})
    assert len(domain_records) == 11

    # Record only the one actual boundary specialization, not a second table.
    boundary = []
    t2_certificates = ['R3(2)=2 reply','H1=2 reply','H2=2 reply','Z2=1',
                       'actual CF2=2 reply','actual CF2=2 reply','actual E2=2 reply','DFA zero']
    for row, cert in zip(t['rows'],t2_certificates,strict=True):
        position = tuple(aa * 2 + bb for aa,bb in row['affine'])
        boundary.append({'operations': row['ops'], 'actual_tuple': position, 'certificate': cert})
    assert boundary[2]['actual_tuple'] == (1,0,1,0,0,0,1,0,1)
    assert boundary[3]['actual_tuple'] == (1,0,1,0,0,0,2,0,0)
    # Affine rank numerators divided by two: c-2 versus c-4.
    source_rank_numerator, target_rank_numerator = (1,-2), (1,-4)
    difference = tuple(x-y for x,y in zip(source_rank_numerator,target_rank_numerator))
    assert difference == (0,2) and 4-2 >= 2
    assert 3-1 >= 2 and (3-1) % 2 == 0
    rank = {'source_domain':'c=4+2n, n>=0', 'source_rank':'(c-2)/2',
            'target_rank':'(c-4)/2', 'rank_difference':1,
            'target_parameter':'c-2', 'target_minimum':2,
            'base':'actual T2 from the same complete table; no T0 or odd T premise'}

    result = {
        'role':'author bookkeeping; not independent acceptance', 'pin':PIN,
        'manuscript_sha256':MANUSCRIPT_SHA, 'sources':sources,
        'tables':[z,e,t], 'fixed_conjugacies':conjugacies, 'literal_edges':edges,
        'old_contract_domains':domain_records, 'actual_T2_specialization':boundary,
        'T2_counted_as_an_extra_table':False, 'strict_induction':rank,
        'counts':{'complete_tables':3, 'raw_operations':35, 'within_table_rows':20,
                  'affine_pairs':43, 'fixed_pairs':15, 'child_EE_profiles':14,
                  'fixed_child_words':6, 'new_fixed_conjugacy_applications':2,
                  'old_fixed_conjugacy_imports':1, 'specified_edges':14,
                  'support_reply_edges':10, 'C_identification_edges':2, 'C_application_edges':2,
                  'distinct_old_positive_contracts':11, 'complete_mex_proofs':3},
        'mex_certificates':[
            {'source':'Z_even>=2', 'zero_present':True, 'one_excluded_from_all_rows':True, 'mex':1},
            {'source':'actual E2', 'zero_present':True, 'one_present':True, 'two_excluded_from_all_rows':True, 'mex':2},
            {'source':'T_even>=2', 'actual_T2_base_closed_by_listed_prior_inputs':True,
             'step_two_excluded_by_strict_rank_and_other_certificates':True,
             'zero_row':'drop', 'one_row':'D9=Z', 'mex':2},
        ],
        'scope':'T_even2, Z_even1, actual E2=2 and two C-child exclusions only; no exact C/A/O or parent claim.',
        'other_B_C_J4_and_exploratory_conjugates_counted':False,
    }
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'role':result['role'],'manuscript_sha256':MANUSCRIPT_SHA,
                      'counts':result['counts'],
                      'Z_final_states':[r['profile']['final'][0] for r in z['rows']],
                      'E2_final_states':[r['profile']['final'][0] for r in e['rows']],
                      'T_final_states':[r['profile']['final'][0] for r in t['rows']],
                      'actual_T2_specialization':boundary,'fixed_conjugacies':conjugacies,
                      'strict_induction':rank,'mex_certificates':result['mex_certificates']},indent=2))


if __name__ == '__main__':
    main()

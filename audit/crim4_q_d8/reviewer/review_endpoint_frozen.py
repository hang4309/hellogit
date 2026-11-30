#!/usr/bin/env python3
"""Independent fixed-endpoint checks; only explicitly named one-step claims.

This checks literal moves, DFA P statements, conjugation and source domains.
It contains no SG evaluator, recursive solver or parameter enumeration.
"""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

from review_k_ledger import TRANSITIONS, ACCEPTING, canonical, one_step, display
from review_odd_frozen import apply_move, run_word, fixed_word, parse_tuple

ROOT = Path(__file__).parent
REPO = ROOT.parent/'open-math-research'
COMMIT = 'b0d32b10887aee19d98c3dde1443591f208e63d5'
ENDPOINT = ROOT/'frozen/CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md'
ENDPOINT_HASH = '5533bd729bd95ab99fbf0ab51463e54c0d11ab828ae9c7eef45157040ae0c4a4'
ODD = ROOT/'frozen/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md'
ODD_HASH = '222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1'


def finite(text):
    assert text.startswith('(') and text.endswith(')'), text
    result = []
    for token in text[1:-1].split(','):
        token = token.strip()
        if re.fullmatch(r'\d+',token):
            result.append((0,int(token)))
        else:
            match = re.fullmatch(r'(\d+)\^(\d+)',token)
            assert match,token
            result.extend([(0,int(match[1]))]*int(match[2]))
    return canonical(tuple(result))


def word_to_tuple(word):
    result = []
    count = 0
    for letter in word:
        if letter=='E':
            count += 1
        else:
            result.append((0,count))
            count = 0
    assert count==0
    return canonical(tuple(result))


def transpose(xs):
    word = fixed_word(xs)
    transposed = ''.join('N' if x=='E' else 'E' for x in reversed(word))
    return word_to_tuple(transposed)


def block_trace(xs):
    state = 0
    trace = []
    for a,b in xs:
        assert a==0
        state = run_word('E'*b+'N',state)
        trace.append(state)
    return trace


def protect(xs):
    word = fixed_word(xs)
    assert word.startswith('EEE') and word.endswith('NNN') and len(word)%2==1
    return {'word':word,'length':len(word),'source':'Old Corollary 1.1'}


def main():
    data = ENDPOINT.read_bytes()
    assert hashlib.sha256(data).hexdigest()==ENDPOINT_HASH
    manuscript = data.decode()
    odd_data = ODD.read_bytes()
    assert hashlib.sha256(odd_data).hexdigest()==ODD_HASH
    odd = odd_data.decode()

    sources = {}
    for path,claimed in re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$',manuscript,re.M):
        path='research/'+path
        source = subprocess.check_output(['git','show',COMMIT+':'+path],cwd=REPO)
        actual = hashlib.sha256(source).hexdigest()
        assert actual==claimed,(path,actual,claimed)
        sources[path]=actual
        if path.endswith('crim4_family_automaton_check.py'):
            node=next(node for node in ast.parse(source.decode()).body
                      if isinstance(node,ast.Assign)
                      and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets))
            assert ast.literal_eval(node.value)==TRANSITIONS
    assert len(sources)==6

    observations = {'frozen_endpoint':ENDPOINT_HASH,'frozen_odd':ODD_HASH,
                    'fixed_sources':sources,'named_families':[], 'explicit_replies':[]}
    # Exact accepted finite sources; their texts/domains were read separately.
    known = {
        'T_2':finite('(3,0,1,1)'),
        'T_R':finite('(3,0,3,1)'),
        'T_4':finite('(3,0,1^4)'),
        'Y_3(5)':finite('(3,1^5,0)'),
    }
    total_raw=total_distinct=0
    h_rows=re.findall(r'^\| (H[1-6]) \| `(\([^`]+\))` \| `(\([^`]+\))` \| `([\d,]+)` \|$',manuscript,re.M)
    assert len(h_rows)==6
    expected_counts={'H1':(9,8),'H2':(8,6),'H3':(9,6),'H4':(10,8),'H5':(9,8),'H6':(8,6)}
    for name,parent_text,target_text,trace_text in h_rows:
        parent,target=finite(parent_text),finite(target_text)
        word=fixed_word(parent)
        assert len(word)==13 and word.startswith('EEE') and word.endswith('NN') and not word.endswith('NNN')
        assert block_trace(target)==list(map(int,trace_text.split(',')))
        assert run_word(fixed_word(target)) in ACCEPTING
        moves=one_step(parent)
        assert moves['drop']==target
        n=len(parent)
        assert moves[f'M{n-1}{n}']==target
        # Directly check the named H one-step claims, and the protected-end
        # proof classification for all non-final-N operations.
        for operation,child in moves.items():
            assert run_word(fixed_word(child)) in ACCEPTING,(name,operation)
            if operation not in ('drop',f'M{n-1}{n}'):
                child_word=fixed_word(child)
                assert child_word.startswith('EE') and child_word.endswith('NN') and len(child_word)==12
        counts=(len(moves),len(set(moves.values())))
        assert counts==expected_counts[name]
        total_raw+=counts[0];total_distinct+=counts[1]
        known[name]=parent
        observations['named_families'].append({'name':name,'parent':display(parent),
            'raw':counts[0],'distinct':counts[1],'all_P':True,'final_N_trace':block_trace(target),
            'children':{op:display(ch) for op,ch in moves.items()}})

    PL=finite('(3,0,0,0,1,1,1,1)')
    PM=finite('(3,0,1,1,0,0,1,1)')
    PR=finite('(3,0,1,1,1,1,0,0)')
    assert transpose(PL)==finite('(1^4,4,0,0)')
    # CentralR2 is used at its actual c=4 lower endpoint and S4 is OAE.
    assert fixed_word(finite('(1^4)'))=='ENEN'*2
    W=finite('(3,1,2,0,0)')
    Wplus2=finite('(5,1,2,0,0)')
    assert transpose(PM)==finite('(1,1,3,1,2,0,0)')
    assert transpose(PM)==finite('(1,1)')+W
    assert Wplus2==((0,W[0][1]+2),)+W[1:]
    W_claim=protect(W);Wplus_claim=protect(Wplus2)
    assert (W_claim['length'],Wplus_claim['length'])==(11,13)
    PR_claim=protect(PR);assert PR_claim['length']==15
    protected_A=finite('(3,0,3,1,0,0)')
    protected_A_claim=protect(protected_A);assert protected_A_claim['length']==13
    known.update({'PL':PL,'PM':PM,'PR':PR,'protected_A':protected_A})
    observations['special_targets']={
        'PL':{'target':display(PL),'transpose':display(transpose(PL)),
              'source':'CentralR2 §2.1 at even c=4, OAE S4'},
        'PM':{'target':display(PM),'transpose':display(transpose(PM)),
              'source':'S2 all-P suffix lift; both W and W+2 meet Cor.1.1',
              'W':W_claim,'Wplus2':Wplus_claim},
        'PR':PR_claim,'protected_A':protected_A_claim,
    }

    blocks = {
        'A':(finite('(3,0,3,1,1,1)'),manuscript.split('### 3.1 A=')[1].split('### 3.2 B=')[0],11,10,5),
        'B':(finite('(3,0,1,1,3,1)'),manuscript.split('### 3.2 B=')[1].split('## 4.')[0],11,10,5),
        'T6':(finite('(3,0,1^6)'),manuscript.split('## 5. Complete endpoint mex at T6')[1].split('## 6.')[0],15,14,7),
    }
    reply_total=0
    for name,(parent,block,raw,distinct,expected_replies) in blocks.items():
        generated=one_step(parent)
        stated={}
        children=[]
        p_count=nonp_count=0
        for line in block.splitlines():
            if not re.match(r'^\| (D\d|M\d|drop)',line):
                continue
            cells=[x.strip() for x in line.strip('|').split('|')]
            assert len(cells)==4
            operations=cells[0].split(' or ')
            child=finite(cells[1].strip('`'))
            state=int(cells[2])
            assert state==run_word(fixed_word(child)),(name,operations,state)
            for operation in operations:
                assert operation not in stated
                stated[operation]=child
                assert generated[operation]==child,(name,operation)
            children.append(child)
            if state in ACCEPTING:
                assert cells[3]=='P'
                p_count+=1
            else:
                move,target_text=cells[3].split(' -> ',1)
                target_text=target_text.strip('`')
                if target_text in known:
                    support=target_text;target=known[support]
                elif '=' in target_text:
                    support,target_formula=target_text.split('=',1)
                    target=finite(target_formula)
                    assert support in known and known[support]==target
                else:
                    target=finite(target_text)
                    candidates=[key for key,value in known.items() if value==target]
                    assert len(candidates)==1,(name,target_text,candidates)
                    support=candidates[0]
                assert apply_move(child,move)==target,(name,operations,move,target_text)
                nonp_count+=1;reply_total+=1
                observations['explicit_replies'].append({'parent':name,'operation_group':operations,
                    'child':display(child),'reply_move':move,'target':display(target),'support':support})
        assert stated==generated
        assert (len(generated),len(set(children)),len(children))==(raw,distinct,distinct)
        assert nonp_count==expected_replies and p_count>0
        duplicate_groups={}
        for op,ch in generated.items():
            duplicate_groups.setdefault(ch,[]).append(op)
        assert [v for v in duplicate_groups.values() if len(v)>1]==[['M12','M23']]
        known[name]=parent
        total_raw+=raw;total_distinct+=distinct
        observations['named_families'].append({'name':name,'parent':display(parent),
            'raw':raw,'distinct':distinct,'P':p_count,'nonP_replies':nonp_count})
    assert (total_raw,total_distinct,reply_total)==(90,76,17)

    J=finite('(1^6,2,0,0)')
    C=finite('(1^6,2,0,1)')
    assert transpose(J)==known['T6']
    assert transpose(known['T6'])==J
    J_moves=one_step(J)
    assert len(J_moves)==16 and len(set(J_moves.values()))==14
    assert J_moves['M78']==J_moves['M89']==J_moves['drop']
    assert {transpose(ch) for ch in J_moves.values()}==set(one_step(known['T6']).values())
    assert apply_move(C,'D9')==J
    observations['J_conjugation']={'J':display(J),'T6':display(known['T6']),
                                   'J_raw':16,'distinct_boards':14,'C_to_J':'D9'}

    # Concrete d=3 assembly: eight other replies use the separately proved
    # odd support domains; the central reply uses exactly this fixed J.
    support_shapes={m[1]:tuple((0,b) for a,b in parse_tuple(m[2],3))
                    for m in re.finditer(r'^### (\w+): `(\([^`]+\))`\n',odd,re.M)}
    support_shapes.update({'Z':finite('(1^5,3,0)'),
                           'J4':finite('(2,1,1,1,1,3,0,0)'), 'E':J})
    K3=finite('(1^6,3,0,1)')
    K_moves=one_step(K3)
    K_block=odd.split('### K:')[1].split('## 7.')[0]
    stated_K={}; K_rows=[]
    p_K=n_K=0
    for line in K_block.splitlines():
        if not re.match(r'^\| (D\d|M\d|drop)',line):
            continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        operations=cells[0].split(', ')
        child=tuple((0,b) for a,b in parse_tuple(cells[1].strip('`'),3))
        state=int(cells[2].split(' / ')[0])
        assert run_word(fixed_word(child))==state
        for operation in operations:
            assert operation not in stated_K
            stated_K[operation]=child
            assert K_moves[operation]==child
        if state in ACCEPTING:
            assert cells[3]=='P, hence SG 0'
            p_K+=1
        else:
            match=re.fullmatch(r'(drop|D\d+|M\d\d) to `(\([^`]+\))` = 1 \(([^)]+)\)',cells[3])
            assert match
            move,target_formula,source=match.groups()
            target=tuple((0,b) for a,b in parse_tuple(target_formula,3))
            assert source in support_shapes and support_shapes[source]==target
            assert apply_move(child,move)==target
            if source=='E':
                assert child==C and target==J and operations==['D7']
            n_K+=1
        K_rows.append({'operations':operations,'child':display(child),'state':state})
    assert stated_K==K_moves
    assert (len(K_moves),len(set(K_moves.values())),p_K,n_K)==(17,16,7,9)
    observations['K3_assembly']={'raw':17,'distinct':16,'P':7,'nonP_replies':9,
                                'central_support':'independent J, not c>=4 at c=2','rows':K_rows}
    (ROOT/'endpoint_frozen_observations.json').write_text(json.dumps(observations,indent=2)+'\n')
    print('PASS: exact endpoint and odd frozen hashes, plus six endpoint source hashes matched.')
    print('PASS: six H all-P supports and A/B/T6 complete tables: 90 operations / 76 children; 17 literal replies.')
    print('PASS: PL/PM/PR domains, exact S2 lift hypotheses, all conjugations and J option-board bijection checked.')
    print('PASS: fixed K3 assembles 7 P / 9 SG-1 replies using separate J; no c>=4 theorem applied at c=2.')
    print('No original-parent D7 conclusion; no SG evaluator, recursion, tree expansion or parameter sweep.')


if __name__=='__main__':
    main()

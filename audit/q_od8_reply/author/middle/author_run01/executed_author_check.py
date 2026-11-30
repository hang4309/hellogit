#!/usr/bin/env python3
"""Author-only check of the frozen odd-middle manuscript and explicit contracts."""
import argparse
from hashlib import sha256
from pathlib import Path
import json
import re
import symbolic_author as sym

PROOF_SHA = 'c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405'
SOURCE_SHA = {
    'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':'1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
}


def shifted(pos, index, offset):
    p=list(pos);p[index]=(1,offset);return tuple(p)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--manuscript',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    raw=args.manuscript.read_bytes()
    assert sha256(raw).hexdigest()==PROOF_SHA
    text=raw.decode()
    data,transitions,accepting=sym.inputs(args.repo)
    for name,content in data.items():
        assert sha256(content).hexdigest()==SOURCE_SHA[name],name
        assert '| '+name+' | '+SOURCE_SHA[name]+' |' in text
    four=data['CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'].decode()
    closure=data['CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md'].decode()
    cgap=data['CRIM4_Q_D4_CGAP_OBSTRUCTION.md'].decode()
    d6=data['CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md'].decode()
    for needle in ['C=(1,1,0,0)', 'W_e=(3,0,e,0,1)', 'G(W_e)=2 for every odd e>=3.',
                   'G(C meld (e,0))=2 for odd e>=3.',
                   '### 7. C-prefix F', 'even c>=4,k=1']:
        assert needle in four,needle
    assert '### 3.6 The K base: $(1,1,0,0,2,0,1)$' in closure
    base_section=re.search(r'^### 3\.6 .*?(?=^## 4\.)',closure,re.M|re.S).group()
    assert 'There is a zero option, a one option, and no two option.' in base_section
    assert 'K_d=(2,0,0,0,d,0)' in cgap
    assert r'G(K_d)=2\quad(d\ge3\text{ odd})' in cgap
    assert '### 4.2 Wj:' in d6 and '(2,1,0,0,d,1)' in d6
    assert r'G(Wv_d)=G(Wj_d)=G(Wp_d)=1\quad(d\ge3\text{ odd})' in d6
    result=sym.build(args.repo)
    t,f=result['tables']
    assert t['counts']=={'raw':10,'rows':6,'pairs':15,'profiles':6}
    assert f['counts']=={'raw':11,'rows':8,'pairs':28,'profiles':8}
    assert all(row['profile']['zero'] for row in t['rows'])
    assert [row['labels'] for row in f['rows'] if row['profile']['zero']]==[['drop']]
    for table in [t,f]:
        print('TABLE',table['name'],table['counts'])
        for row in table['rows']:
            p=row['profile'];labels=','.join(row['labels'])
            assert '| '+labels+' | '+row['tuple']+' | '+str(p['final'])+' |' in text
            line='| '+' | '.join(map(str,[labels,p['u'],p['q'],p['minimum_exponent'],p['r'],p['EE'],p['v'],p['final']]))+' |'
            assert line in text,line
            print('PROFILE',table['name'],labels,row['tuple'],json.dumps(p,sort_keys=True))
    rows={label:tuple(map(tuple,row['affine_tuple'])) for row in f['rows'] for label in row['labels']}
    edges=[]
    def edge(source,label,target,contract,domain):
        observed=dict(sym.moves(source))[label]
        assert observed==target,(sym.fmt(source),label,sym.fmt(observed),sym.fmt(target))
        record={'source':sym.fmt(source),'operation':label,'target':sym.fmt(target),
                'contract':contract,'domain':domain}
        edges.append(record);print('REPLY',json.dumps(record))
    edge(rows['D1'],'drop',sym.tup(1,1,0,0,'d',0),'Crect=2','d odd >=3')
    edge(rows['D2'],'drop',sym.tup(2,0,0,0,'d',0),'Kold=2','d odd >=3')
    edge(rows['D5'],'D1',shifted(sym.tup(1,1,0,0,'d',0,1),4,-1),'CF=2',
         'd=3 -> exact CF2; odd d>=5 -> even d-1>=4')
    edge(rows['M12'],'M23',sym.tup(3,0,'d',0,1),'W=2','d odd >=3')
    edge(rows['M23'],'M12',sym.tup(3,0,'d',0,1),'W=2','d odd >=3')
    e_central=shifted(sym.tup(2,1,0,0,1,'d',0,1),5,-1)
    edge(e_central,'M56',sym.tup(2,1,0,0,'d',0,1),'new F=2','d odd >=3')
    even_f=shifted(sym.tup(2,1,0,0,'d',0,1),4,1)
    edge(even_f,'D1',shifted(sym.tup(1,1,0,0,'d',0,1),4,1),'CF=2','even d+1 >=4')
    assert rows['D7']==sym.tup(2,1,0,0,'d',0,0)
    assert rows['M56']==sym.tup(2,1,0,0,'d',1)
    certificates={label:'avoids2_by_reply' for label in ['D1','D2','D5','M12','M23']}
    certificates.update({'D7':'exact1_new_T','M56':'exact1_old_Wj','drop':'exact0_DFA'})
    assert set(certificates)=={row['labels'][0] for row in f['rows']}
    assert len(edges)==7
    result.update({'proof_sha256':PROOF_SHA,'reply_edges':edges,
        'mex':{'T':{'complete_rows':6,'all_values':[0],'conclusion':1},
               'F':{'complete_rows':8,'certificates':certificates,'zero_witness':'drop',
                    'one_witnesses':['D7','M56'],'all_rows_avoid_two':True,'conclusion':2}},
        'SG_evaluations':0,'recursive_expansions':0,'parameter_samples':0})
    args.output_dir.mkdir(parents=True,exist_ok=False)
    (args.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print('MEX T=1 F=2; 2 complete tables, 21 raw, 14 rows, 43 pairs, 14 EE profiles, 7 actual replies.')
    print('Author check only. Independent review and fresh verification remain separate.')


if __name__=='__main__':
    main()

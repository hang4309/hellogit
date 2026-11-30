#!/usr/bin/env python3
"""Independent checks of only the frozen odd-middle and even-left manuscripts."""
import argparse
import json
from pathlib import Path
from review_core import *
from contracts import use, fixed, ledger

ODD_NAME='CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md'
EVEN_NAME='CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md'
ODD_HASH='c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405'
EVEN_HASH='a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4'

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True)
    p.add_argument('--proof-dir',required=True)
    p.add_argument('--odd-manuscript')
    p.add_argument('--even-manuscript')
    p.add_argument('--output-dir',required=True)
    args=p.parse_args()
    proof=Path(args.proof_dir)
    odd,odd_id=verify_manuscript(args.odd_manuscript or proof/ODD_NAME,ODD_HASH)
    even,even_id=verify_manuscript(args.even_manuscript or proof/EVEN_NAME,EVEN_HASH)
    sources,source_ids=verify_sources(args.repo,list(SOURCE_HASHES))
    tr,accept=dfa_literals(sources['crim4_family_automaton_check.py'])
    out=Path(args.output_dir)
    T=position('(2,1,0,0,d,0,0)')
    F=position('(2,1,0,0,d,0,1)')
    R=position('(2,0,0,0,c,0,1)')
    t,tm,trows,tp=check_table('T odd',T,3,odd,'## 2. The terminal support has value one',tr,(10,6,15))
    f,fm,frows,fp=check_table('F odd',F,3,odd,'## 3. The complete F table has mex two',tr,(11,8,28))
    r,rm,rrows,rp=check_table('R even',R,4,even,'## 2. Complete one-layer table',tr,(10,6,15))
    check_profile_table(odd,'### T children',t)
    check_profile_table(odd,'### F children',f)
    check_profile_table(even,'## 3. Exact word identities',r)
    assert all(profile['final']==2 and profile['final'] in accept for profile in tp)
    t['mex']=mex_certificate(trows,[exact(0,'own DFA profile') for _ in trows],1)
    assert [x['final'] for x in fp]==[5,5,5,5,5,5,5,2]
    assert [x['final'] for x in rp]==[5,5,5,5,5,2]
    contracts=[]; replies=[]; orientations=[]
    def old_reply(moves,op,reply,target_text,contract,arg,minimum,value=2):
        target=position(target_text)
        replies.append(edge(moves[op],reply,target,minimum))
        contracts.append(use(contract,target,scalar(arg),minimum,value))
    old_reply(fm,'D1','drop','(1,1,0,0,d,0)','Crect','d',3)
    old_reply(fm,'D2','drop','(2,0,0,0,d,0)','Kold','d',3)
    cf_predecessor=position('(1,1,0,0,d-1,0,1)')
    replies.append(edge(fm['D5'],'D1',cf_predecessor,3))
    contracts.append(use('CF',cf_predecessor,scalar('d-1'),5,2))
    cf2=concrete(cf_predecessor,3)
    boundary_edge=edge(concrete(fm['D5'],3),'D1',cf2,None)
    contracts.append(fixed('CF2',cf2,2))
    assert fm['D7']==T
    old_reply(fm,'M12','M23','(3,0,d,0,1)','Wold','d',3)
    old_reply(fm,'M23','M12','(3,0,d,0,1)','Wold','d',3)
    contracts.append(use('Wj',fm['M56'],scalar('d'),3,1))
    f['mex']=mex_certificate(frows,[excludes(2,'drop to Crect'),excludes(2,'drop to Kold'),
        excludes(2,'D1 to CF_(d-1), split d3 fixed CF2 and d>=5'),exact(1,'T complete mex'),
        excludes(2,'M23 to Wold'),excludes(2,'M12 to Wold'),exact(1,'Wj'),exact(0,'own DFA')],2)
    E=position('(2,1,0,0,1,d,0,1)')
    central=position('(2,1,0,0,1,d-1,0,1)')
    merged=position('(2,1,0,0,d+1,0,1)')
    orientations += [edge(E,'D6',central,3),edge(E,'M56',merged,3)]
    replies.append(edge(central,'M56',F,3))
    cf_successor=position('(1,1,0,0,d+1,0,1)')
    replies.append(edge(merged,'D1',cf_successor,3))
    contracts.append(use('CF',cf_successor,scalar('d+1'),3,2))
    odd_reply_count=len(replies)
    assert odd_reply_count==7
    old_reply(rm,'D1','D1','(c,0,1)','BareF','c',4)
    old_reply(rm,'D5','drop','(2,0,0,0,c-1,0)','Kold','c-1',4)
    contracts.append(use('OldS',rm['D7'],scalar('c'),4,1))
    old_reply(rm,'M12','drop','(2,0,0,c,0)','OldF','c',4)
    old_reply(rm,'M56','drop','(2,0,0,0,c)','OldA','c-1',4)
    r['mex']=mex_certificate(rrows,[excludes(2,'D1 with exact leading-zero trim to BareF'),
        excludes(2,'drop to Kold_(c-1)'),exact(1,'OldS'),excludes(2,'drop to OldF'),
        excludes(2,'drop to OldA_(c-1)'),exact(0,'own DFA')],2)
    B=position('(2,0,0,0,1,d,0,1)')
    orientations += [edge(E,'D2',B,3),edge(B,'M56',subst(R,scalar('d+1')),3)]
    r_domain=domain(scalar('d+1'),3,4,0)
    assert len(replies)-odd_reply_count==4
    observations={'verdict':'ACCEPT both exact manuscripts','pin':PIN,'manuscripts':[odd_id,even_id],
        'source_identities':source_ids,'tables':[t,f,r],'old_contract_uses':contracts,
        'proof_replies':replies,'orientation_edges':orientations,'CF2_actual_boundary_reply':boundary_edge,
        'R_in_E_domain':r_domain,'counts':{'tables':3,'raw_operations':31,'within_table_rows':20,
            'full_domain_pairs':58,'EE_profiles':20,'fixed_words':0,'odd_proof_replies':7,'even_proof_replies':4,
            'supplemental_orientation_edges':4},
        'constraints':{'no_SG_evaluator':True,'no_recursive_tree':True,'no_parameter_sweep':True,
                       'no_old_module_execution':True,'no_author_code_or_output_read':True},
        'scope':'T=1 F=2 odd>=3; R=2 even>=4; only explicitly identified E-child exclusions, no E or O closure.'}
    save(out/'observations.json',observations)
    save(out/'accepted_source_contracts.json',ledger())
    print(json.dumps({'verdict':observations['verdict'],'counts':observations['counts'],
                      'observation_path':str(out/'observations.json')},indent=2))

if __name__=='__main__':
    main()

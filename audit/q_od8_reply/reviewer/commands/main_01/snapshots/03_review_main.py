#!/usr/bin/env python3
"""Independent complete E mex and exact O-local scope review."""
import argparse
import json
from pathlib import Path
from review_core import *
from contracts import use

NAME='CRIM4_Q_O_D8_REPLY_TWO.md'
HASH='07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db'
COMPANIONS={
 'F':('CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md','c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405','(2,1,0,0,x,0,1)',3,1),
 'R':('CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md','a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4','(2,0,0,0,x,0,1)',4,0),
 'V':('CRIM4_Q_O_D8_THREE_ZERO_REPLY.md','742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd','(3,0,0,0,x,0,1)',3,1),
}
EXTRA_SOURCES={
 'CRIM4_Q_O_M12_RIGHT_SUPPORT.md':'2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b',
 'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md':'75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
 'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'a5feb8fb8bda0430d16691b55c647acb8cfed3d672ab5167230314cf0469df48',
 'CRIM4_Q_D4_O_TWO_REDUCTION.md':'22529a8fb9a068e00abbfc627f1a94ecb937ccc71ad8cf4b076b770ac32c9836',
}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',required=True)
    parser.add_argument('--proof-dir',required=True)
    parser.add_argument('--manuscript')
    parser.add_argument('--output-dir',required=True)
    args=parser.parse_args()
    proof=Path(args.proof_dir)
    text,identity=verify_manuscript(args.manuscript or proof/NAME,HASH)
    companions={}
    for name,(filename,digest,template,least,parity) in COMPANIONS.items():
        companion,record=verify_manuscript(proof/filename,digest)
        companions[name]=record
    # Additional hashes are local to this process; the shared helper bytes remain unchanged.
    SOURCE_HASHES.update(EXTRA_SOURCES)
    names=['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
           'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',*EXTRA_SOURCES]
    sources,source_ids=verify_sources(args.repo,names)
    tr,accept=dfa_literals(sources['crim4_family_automaton_check.py'])
    E=position('(2,1,0,0,1,d,0,1)')
    e,em,erows,ep=check_table('E odd',E,3,text,'## 2. Complete legal successors of E',tr,(13,10,45))
    check_profile_table(text,'## 3. Exact word identities and all-domain row separation',e)
    assert [p['final'] for p in ep]==[12,5,5,5,5,5,5,5,5,2]
    contracts=[]; new_uses=[]; replies=[]
    def reply(op,operation,target_text):
        target=position(target_text)
        replies.append(edge(em[op],operation,target,3))
        return target
    def companion_use(name,target,argument):
        filename,digest,template,least,parity=COMPANIONS[name]
        arg=scalar(argument)
        assert subst(position(template),arg)==target
        new_uses.append({'name':name,'manuscript':filename,'sha256':digest,'value':2,
                        'actual_target':fmt(target),**domain(arg,3,least,parity)})
    cf=reply('D1','M56','(1,1,0,0,d+1,0,1)')
    contracts.append(use('CF',cf,scalar('d+1'),3,2))
    rc=reply('D2','M56','(2,0,0,0,d+1,0,1)')
    companion_use('R',rc,'d+1')
    vd=reply('D5','M12','(3,0,0,0,d,0,1)')
    companion_use('V',vd,'d')
    fd=reply('D6','M56','(2,1,0,0,d,0,1)')
    companion_use('F',fd,'d')
    U=position('(2,1,0,0,1,d,0,0)')
    assert em['D8']==U
    contracts.append({'contract':'OldU','tuple':fmt(U),'value':1,
       'source':'CRIM4_Q_O_M12_RIGHT_SUPPORT.md','location':'Section 3 equation (6)',
       **domain(scalar('d'),3,3,1)})
    assert 'G(2,1,0,0,1,d,0,0)=1' in sources['CRIM4_Q_O_M12_RIGHT_SUPPORT.md']
    vd2=reply('M12','D4','(3,0,0,0,d,0,1)')
    companion_use('V',vd2,'d')
    fd2=reply('M23','D4','(2,1,0,0,d,0,1)')
    companion_use('F',fd2,'d')
    cf2=reply('M56','D1','(1,1,0,0,d+1,0,1)')
    contracts.append(use('CF',cf2,scalar('d+1'),3,2))
    B=reply('M67','drop','(2,1,0,0,1,d)')
    contracts.append({'contract':'OldB','tuple':fmt(B),'value':2,
       'source':'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','location':'equation (1), complete proof Section 4',
       **domain(scalar('d'),3,3,1)})
    assert 'B_d=(2,1,0,0,1,d)' in sources['CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md']
    assert len(replies)==8
    e['mex']=mex_certificate(erows,[excludes(2,'M56 to CF_(d+1)'),excludes(2,'M56 to R_(d+1)'),
       excludes(2,'M12 to V_d'),excludes(2,'M56 to F_d'),exact(1,'OldU precise contract'),
       excludes(2,'D4 to V_d'),excludes(2,'D4 to F_d'),excludes(2,'D1 to CF_(d+1)'),
       excludes(2,'drop to OldB_d'),exact(0,'whole-domain DFA profile')],2)
    O=position('(1,1,1,0,0,1,d,1,1)')
    S=position('(1,1,1,0,0,1,d,0,1)')
    orientations=[edge(O,'D8',S,3),edge(S,'M12',E,3)]

    # Independent reconstruction of accepted scope; not counted as a new proof-package table.
    old_o=sources['CRIM4_Q_D4_O_TWO_REDUCTION.md']
    assert '| D1 and leading trim |' in old_o
    normalized=old_o.replace('| D1 and leading trim |','| D1 |')
    normalized=re.sub(r'\b(?:U\d+|V\d+)\(d\)=','',normalized)
    old_table,om,orows,op=check_table('accepted O context',O,3,normalized,
       '## 2. Complete one-step O table',tr,(16,14,91))
    check_profile_table(old_o,'## 7. Full-domain DFA identities and exact collisions',old_table,compact=True)
    assert [p['final'] for p in op]==[14,5,12,5,5,5,5,5,12,5,12,5,5,2]
    assert om['D8']==S
    q=sources['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md']
    current_section='### 34.3 Three noncentral residuals, with the central condition retained'
    current_rows=markdown_rows(section(q,current_section))
    current={row[0]:position(row[1]) for row in current_rows}
    assert set(current)=={'D2','D8','M89'}
    assert all(current[name]==om[name] for name in current)
    assert 'D2,D8,M89.' in old_o[:old_o.index('**Current update (shared even replies):**')]
    residual={name:p for name,p in current.items() if name!='D8'}
    new_rows=markdown_rows(section(text,'## 5. Exact remaining O criterion'))
    asserted={row[0]:position(row[1]) for row in new_rows}
    assert asserted==residual
    C=position('(1,1,1,0,0,1,d-1,1,1)')
    assert om['D7']==C
    lower_O=subst(O,scalar('d-2'))
    central_reply=edge(C,'D7',lower_O,3)
    O1=concrete(O,1)
    base_target=position('(1,1,1,1,3,1,1)')
    old_base=conjugacy(O1,base_target)
    assert old_base['source_word'] in old_o and old_base['conjugate_word'] in old_o
    assert 'G(O_1)=2' in old_o
    actual_c3_reply=edge(concrete(C,3),'D7',O1,None)
    # n=(d-3)/2 is nonnegative for targets; d=3 uses the separately established O1.
    rank_drop=Fraction(2,2)
    assert rank_drop==1 and at(scalar('d-2'),5)==3
    global_reduction={'pointwise_conditions':['central C_d',*residual],
       'pointwise_count':1+len(residual),'d3_count':len(residual),
       'central_general_value_premise':'G(O_(d-2))=2',
       'rank':'(d-3)/2 on d>=3, actual O1 is the external initial base',
       'rank_decrease':str(rank_drop),
       'all_odd_equivalence':'O=2 for all odd d>=3 iff both residual noncentral inequalities hold universally',
       'neither_side_asserted':True}
    # Only literal original-parent operations and unchanged accepted scope are checked.
    X=position('(1,1,1,1,1,1,d,1,1)')
    xm=one_layer(X,3);xgroups=grouped(xm)
    assert len(xm)==18 and len(xgroups)==18
    xpairs=[]
    for left,right in combinations(list(xgroups),2):
        record=equality_analysis(left,right,3)
        assert not record['collision']
        xpairs.append({'left':fmt(left),'right':fmt(right),**record})
    assert len(xpairs)==153
    old_open={'D3','D4','D5','M23','M45'}
    assert old_open.issubset(xm) and len(xm)-len(old_open)==13
    assert len(xm)-len(old_open|{'D7'})==12
    assert '13/18' in section(q,current_section) and '12/18' in section(q,current_section)
    assert 'D3,D4,D5,M23,M45 open' in section(q,current_section)
    H=position('(1,1,1,0,1,1,d,1,1)')
    ancestor_edges=[edge(X,'D4',H,3),edge(H,'D5',O,3)]
    observations={'verdict':'ACCEPT with independently accepted three companions',
       'pin':PIN,'manuscript':identity,'companion_identities':companions,'source_identities':source_ids,
       'table':e,'old_contract_uses':contracts,'new_companion_uses':new_uses,
       'eight_child_replies':replies,'two_O_S_edges':orientations,
       'new_counts':{'complete_tables':1,'raw_operations':13,'within_table_rows':10,
                     'full_domain_pairs':45,'EE_profiles':10,'proof_replies':8,'orientation_edges':2},
       'scope_check':{'accepted_O_table':old_table,'old_noncentral_rows':{k:fmt(v) for k,v in current.items()},
          'new_noncentral_rows':{k:fmt(v) for k,v in residual.items()},'central_reply':central_reply,
          'actual_c3_reply':actual_c3_reply,'accepted_O1_actual_conjugacy':old_base,
          'global_reduction':global_reduction,'original_parent_raw':{k:fmt(v) for k,v in xm.items()},
          'original_parent_pairs':xpairs,'original_parent_closed_d_at_least_5':13,
          'original_parent_closed_d3':12,'original_parent_open_d_at_least_5':sorted(old_open),
          'original_parent_open_d3':sorted(old_open|{'D7'}),'ancestor_edges':ancestor_edges,
          'supplementary_counts_not_new_proof_objects':{'O_context_raw':16,'O_context_rows':14,
              'O_context_pairs':91,'O_context_profiles':14,'accepted_O1_conjugacy':1,
              'original_parent_raw_and_rows':18,'original_parent_pairs':153}},
       'constraints':{'no_SG_evaluator':True,'no_recursive_tree':True,'no_parameter_sweep':True,
                      'no_old_module_execution':True,'no_author_code_or_output_read':True},
       'scope':'Only O-local D8 newly closed; O D2/M89 plus conditional central remain. No global O or original parent equality.'}
    out=Path(args.output_dir)
    save(out/'observations.json',observations)
    print(json.dumps({'verdict':observations['verdict'],'counts':observations['new_counts'],
                     'remaining_noncentral':['D2','M89'],'pointwise_conditions':3,'d3_conditions':2,
                     'original_parent_closed':[13,12],'observation_path':str(out/'observations.json')},indent=2))

if __name__=='__main__':
    main()

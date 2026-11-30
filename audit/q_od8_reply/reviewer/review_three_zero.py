#!/usr/bin/env python3
"""Independent fixed R2 and parameterized V proof-object review."""
import argparse
import json
from pathlib import Path
from review_core import *
from contracts import use, fixed

NAME='CRIM4_Q_O_D8_THREE_ZERO_REPLY.md'
HASH='742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd'
COMPANION='CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md'
COMPANION_HASH='a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4'

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True)
    p.add_argument('--proof-dir',required=True)
    p.add_argument('--manuscript')
    p.add_argument('--companion')
    p.add_argument('--output-dir',required=True)
    args=p.parse_args()
    proof=Path(args.proof_dir)
    text,identity=verify_manuscript(args.manuscript or proof/NAME,HASH)
    companion,companion_id=verify_manuscript(args.companion or proof/COMPANION,COMPANION_HASH)
    names=['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py',
           'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md',
           'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
           'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md']
    sources,source_ids=verify_sources(args.repo,names)
    tr,accept=dfa_literals(sources['crim4_family_automaton_check.py'])
    R2=position('(2,0,0,0,2,0,1)')
    V=position('(3,0,0,0,d,0,1)')
    r2,r2m,r2rows,r2p=check_table('fixed R2',R2,None,text,'## 3. Complete fixed proof that R2 equals two',tr,(10,6,15))
    v,vm,vrows,vp=check_table('V odd',V,3,text,'## 4. Complete V proof on every odd d>=3',tr,(10,6,15))
    check_profile_table(text,'These are all six literal child-word calculations.',r2,fixed=True)
    check_profile_table(text,'## 5. Whole-domain word identities and collision checks',v,compact=True)
    assert all(x['kind']=='fixed_word' for x in r2p)
    assert all(x['kind']=='EE_profile' for x in vp)
    assert [x['final'] for x in r2p]==[5,5,5,5,5,2]
    assert [x['final'] for x in vp]==[5,5,5,5,5,2]
    contracts=[]; conjugates=[]; replies=[]; orientations=[]
    expected_conjugates={
       'K1':('(2,0,0,0,1,0)','(2,4,0)','RectangleHelper',2),
       'A2':('(2,0,0,0,2)','(1,0,4,0)','ZeroGapHelper',2),
       'S2':('(2,0,0,0,2,0,0)','(3,0,4,0)','TerminalZeroHelper',1),
    }
    displayed={}
    for line in section(text,'## 2. Three actual conjugates supply fixed boundary inputs').splitlines():
        if line.startswith('|'):
            cells=[x.strip().replace('`','') for x in line.strip().strip('|').split('|')]
            if cells[0] in expected_conjugates:
                displayed[cells[0]]=cells
    assert set(displayed)==set(expected_conjugates)
    for name,(source_text,target_text,contract,value) in expected_conjugates.items():
        source,target=position(source_text),position(target_text)
        record=conjugacy(source,target)
        cells=displayed[name]
        assert position(cells[1])==source and position(cells[3])==target
        assert cells[2]==record['source_word'] and cells[4]==record['conjugate_word']
        conjugates.append({'name':name,**record})
        contracts.append(use(contract,target,scalar('4'),None,value))
    gap=position('(1,0,0,0,2,0)')
    replies.append(edge(r2m['D1'],'drop',gap,None))
    contracts.append(fixed('ActualGapBase',gap,2))
    K1=position(expected_conjugates['K1'][0])
    A2=position(expected_conjugates['A2'][0])
    S2=position(expected_conjugates['S2'][0])
    replies.append(edge(r2m['D5'],'drop',K1,None))
    assert r2m['D7']==S2
    dprefix=position('(2,0,2,0,1)')
    replies.append(edge(r2m['M12'],'M12',dprefix,None))
    contracts.append(fixed('ActualDPrefixBase',dprefix,2))
    replies.append(edge(r2m['M56'],'drop',A2,None))
    assert r2p[-1]['final'] in accept
    r2['mex']=mex_certificate(r2rows,[excludes(2,'drop to ActualGapBase'),excludes(2,'drop to actual conjugate K1'),
       exact(1,'actual conjugate S2'),excludes(2,'M12 to actual D-prefix base'),
       excludes(2,'drop to actual conjugate A2'),exact(0,'fixed DFA word')],2)
    oldK=position('(2,0,0,0,d,0)')
    replies.append(edge(vm['D1'],'drop',oldK,3))
    contracts.append(use('Kold',oldK,scalar('d'),3,2))
    Rpre=position('(2,0,0,0,d-1,0,1)')
    replies.append(edge(vm['D5'],'D1',Rpre,3))
    assert concrete(Rpre,3)==R2
    boundary=edge(concrete(vm['D5'],3),'D1',R2,None)
    parameter_domain=domain(scalar('d-1'),5,4,0)
    # Explicit old corollary hypotheses, rather than a positive-value DFA inference.
    protected=vm['D7']
    protected_profile=word_profile(protected,3,tr)
    coefficient=sum(a for a,b in protected)
    constant=sum(b for a,b in protected)+len(protected)
    assert (coefficient,constant)==(1,10)
    assert protected_profile['u'].startswith('EEE') and protected_profile['v'].endswith('NNN')
    assert (coefficient*3+constant)%2==1 and (coefficient*2)%2==0
    protected_contract={'source':'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','location':'Corollary 1.1',
        'tuple':fmt(protected),'word_prefix':protected_profile['u'],'word_suffix':protected_profile['v'],
        'length_ax_plus_b':[coefficient,constant],'least_length':13,'all_lengths_odd':True,
        'starts_EEE':True,'ends_NNN':True,'value':1}
    W=position('(3,0,d,0,1)')
    replies.append(edge(vm['M12'],'M23',W,3))
    contracts.append(use('Wold',W,scalar('d'),3,2))
    contracts.append(use('Bold',vm['M56'],scalar('d'),3,1))
    assert vp[-1]['final'] in accept
    v['mex']=mex_certificate(vrows,[excludes(2,'drop to Kold'),
        excludes(2,'D1 to R_(d-1), actual R2 at d3 and accepted companion at d>=5'),
        exact(1,'checked Protected Corollary 1.1 hypotheses'),excludes(2,'M23 to Wold'),
        exact(1,'Bold old contract'),exact(0,'whole-domain DFA profile')],2)
    E=position('(2,1,0,0,1,d,0,1)')
    e_d5=position('(2,1,0,0,0,d,0,1)')
    e_m12=position('(3,0,0,1,d,0,1)')
    orientations += [edge(E,'D5',e_d5,3),edge(E,'M12',e_m12,3)]
    replies += [edge(e_d5,'M12',V,3),edge(e_m12,'D4',V,3)]
    assert len(replies)==9
    roots=[p['candidate'] for p in v['pairwise_equalities'] if p['kind']=='single_candidate']
    assert roots==['0'],('manuscript collision-root statement',roots)
    observations={'verdict':'ACCEPT conditional only on independently accepted even-left companion',
       'pin':PIN,'manuscript':identity,'companion':companion_id,'source_identities':source_ids,
       'tables':[r2,v],'fixed_conjugacies':conjugates,'old_contract_uses':contracts,
       'protected_terminal_contract':protected_contract,'proof_or_application_replies':replies,
       'supplemental_orientation_edges':orientations,'actual_d3_reply':boundary,
       'd_at_least_5_companion_domain':parameter_domain,
       'counts':{'tables':2,'raw_operations':20,'within_table_rows':12,'fixed_pairs':15,
                 'full_domain_pairs':15,'fixed_child_words':6,'EE_profiles':6,'fixed_conjugacies':3,
                 'proof_or_application_replies':9,'supplemental_orientation_edges':2},
       'scope':'R2=2 and V=2 odd>=3; no V induction, no E/O equality or closure from this manuscript alone.',
       'constraints':{'no_SG_evaluator':True,'no_recursive_tree':True,'no_parameter_sweep':True,
                      'no_old_module_execution':True,'no_author_code_or_output_read':True}}
    out=Path(args.output_dir)
    save(out/'observations.json',observations)
    print(json.dumps({'verdict':observations['verdict'],'counts':observations['counts'],
                     'observation_path':str(out/'observations.json')},indent=2))

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Fixed d=3 endpoint: one-step list, two new replies and source contracts.

This is not an SG evaluator. It creates only the immediate options of
the one requested endpoint and performs the stated single replies.
The two corollary maps are checked as symbolic affine tuple identities.
"""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sympy as s

ROOT=Path('/workspace/scratch/261f044369bd')
REPO=ROOT/'open-math-research'
DRAFT=ROOT/'q_v4_endpoint_draft.md'
EXPECTED='a81dfe6d67fb6b764cd582eb06b3e5ae118537277e77fb9b8e317c9a799505ec'
HEAD='ab45922aec042178ac06f29c9feb0e1c6838ca04'
evidence=[]

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def verify(name,condition,observed):
    assert bool(condition),(name,observed)
    evidence.append({'check':name,'observed':observed})

def canon(position):
    result=list(position)
    while result and result[0] == 0:
        result.pop(0)
    return tuple(result)

def dec(position,index):
    result=list(position)
    assert result[index] > 0
    result[index]-=1
    return canon(result)

def merge(position,index):
    assert 0 <= index < len(position)-1
    return tuple(position[:index])+(position[index]+position[index+1],)+tuple(position[index+2:])

def drop(position):
    assert position
    return canon(position[:-1])

verify('draft hash before content use',digest(DRAFT)==EXPECTED,digest(DRAFT))
actual_head=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()
verify('fixed repository HEAD',actual_head==HEAD,actual_head)

parent=(1,1,1,1,3,1,1)
ops=[('decrement',i,dec(parent,i)) for i,x in enumerate(parent) if x>0]
ops += [('merge',i,merge(parent,i)) for i in range(len(parent)-1)]
ops += [('delete-final',None,drop(parent))]
expected=[
 (1,1,1,3,1,1),
 (1,0,1,1,3,1,1),
 (1,1,0,1,3,1,1),
 (1,1,1,0,3,1,1),
 (1,1,1,1,2,1,1),
 (1,1,1,1,3,0,1),
 (1,1,1,1,3,1,0),
 (2,1,1,3,1,1),
 (1,2,1,3,1,1),
 (1,1,2,3,1,1),
 (1,1,1,4,1,1),
 (1,1,1,1,4,1),
 (1,1,1,1,3,2),
 (1,1,1,1,3,1),
]
verify('complete fixed endpoint immediate move count',len(ops)==14,
       {'decrements':7,'merges':6,'final_deletions':1})
verify('all 14 children remain distinct at d=3',len({x[2] for x in ops})==14,
       {'distinct_children':len({x[2] for x in ops})})
for row,((kind,index,actual),claimed) in enumerate(zip(ops,expected),1):
    verify('old row '+str(row)+' specialized at d=3',actual==claimed,
           {'move':kind,'zero_based_index':index,'child':actual})

Cstar=(1,1,1,1,2,0,1)
for row,index in ((5,5),(6,4)):
    reply=dec(expected[row-1],index)
    verify('new endpoint row '+str(row)+' single reply',reply==Cstar,
           {'child':expected[row-1],'decrement_index':index,'reply':reply,
            'input_contract':'Closure Section 5 fixed C_* has G=2'})

# Positive values are contracts read from the fixed source statements.
# This code checks parameter inclusion and tuple identity; it does not
# recompute any of those old values.
contracts={
 1: ('Old adopted odd-spike P theorem',3,3,'odd','G=0; outer total 3+2=5'),
 2: ('FIRST_ZERO_LAST_REPLY statement (2)',3,3,'odd','G!=2'),
 3: ('SECOND_ZERO_LAST_REPLY statement (1)',3,3,'odd','G!=2'),
 4: ('LEFT_ZERO_C_REPLY statement (2)',3,3,'odd','G!=2'),
 7: ('Old Theorem 3 with OAE S4 and n=1',3,3,'odd','G=1'),
 8: ('FIRST_LEFT_MERGE theorem (1)',3,3,'odd','G=1'),
 9: ('FOUR_LEFT_ONES_TERMINAL_TWO statement',3,3,'odd','reply (1,2,1,d,2) has G=2'),
 10: ('LAST_LEFT_MERGE_AND_BASE statement (1)',3,3,'odd','reply (1,1,2,d,1) has G=2'),
 11: ('THREE_LEFT_ONES_INTERFACE statement (2)',4,2,'even','X_4(3,2) != 2'),
 12: ('Closure Section 7.3',4,4,'even','X_4(4,1) != 2'),
 13: ('FOUR_LEFT_ONES_TERMINAL_TWO statement',3,3,'odd','reply (1,2,1,d,2) has G=2'),
 14: ('Old adopted odd-spike P theorem',3,3,'odd','G=0; outer total 4+1=5'),
}
verify('exact twelve unchanged row contracts',set(contracts)==set(range(1,15))-{5,6},
       {'rows':list(contracts)})
for row,(source,parameter,lower,parity,result) in contracts.items():
    correct_parity=parameter%2==(1 if parity=='odd' else 0)
    verify('row '+str(row)+' lies in actual imported domain',parameter>=lower and correct_parity,
           {'source':source,'actual_parameter':parameter,'minimum':lower,'parity':parity,
            'permitted_conclusion':result})
verify('row 1 odd outer total',(3+2)%2==1,5)
verify('row 14 odd outer total',(4+1)%2==1,5)
verify('row 7 terminal suffix meets n odd positive',1>=1 and 1%2==1,
       {'suffix':(3,1,0),'d':3,'n':1,'OAE_prefix_word':'ENEN ENEN'})
verify('row 11 right-hand count',expected[10]==(1,1,1,4,1,1),{'a':3,'b':2,'c':4})
verify('row 12 right-hand count',expected[11]==(1,1,1,1,4,1),{'a':4,'b':1,'c':4})

# Match the old single-reply rows by actual operations at the new endpoint.
replies={
 2:(drop(expected[1]),(1,0,1,1,3,1)),
 3:(drop(expected[2]),(1,1,0,1,3,1)),
 4:(dec(expected[3],5),(1,1,1,0,3,0,1)),
 9:(merge(expected[8],4),(1,2,1,3,2)),
 10:(drop(expected[9]),(1,1,2,3,1)),
 13:(merge(expected[12],1),(1,2,1,3,2)),
}
for row,(actual,target) in replies.items():
    verify('imported reply tuple at endpoint row '+str(row),actual==target,
           {'actual_reply':actual,'target':target})
verify('mex witness coverage after two replacements',
       all(i in contracts for i in (1,14,7,8)) and len(set(contracts)|{5,6})==14,
       {'zero_rows':[1,14],'one_rows':[7,8],'all_rows_have_no_two_contract':True})

# The new corollaries use genuinely symbolic parameters, not a sweep.
h=s.Symbol('h',integer=True,nonnegative=True)
c=2*h+2
odd=2*h+3
symbolic_parent=(1,1,1,1,1,c,1,1)
symbolic_reply=merge(symbolic_parent,4)
symbolic_target=(1,1,1,1,odd,1,1)
verify('even c>=2 corollary symbolic single merge',symbolic_reply==symbolic_target,
       {'source':str(symbolic_parent),'reply':str(symbolic_reply),'c+1':str(odd),
        'target_d_minimum':3,'target_oddness':1})
other_parent=(1,1,1,1,odd,2,1)
other_reply=dec(other_parent,5)
verify('odd d>=3 2-spike corollary symbolic decrement',other_reply==symbolic_target,
       {'source':str(other_parent),'reply':str(other_reply),'input':'new full odd-d>=3 base'})
verify('unusable drop target is a base option',
       merge(symbolic_target,5)==(1,1,1,1,odd,2),
       {'source':str(symbolic_target),'option':str(merge(symbolic_target,5))})

paths=[
 'research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
 'research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md',
 'research/CRIM4_Q_SECOND_ZERO_LAST_REPLY.md',
 'research/CRIM4_Q_LEFT_ZERO_C_REPLY.md',
 'research/CRIM4_Q_FIRST_LEFT_MERGE.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md',
 'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md',
]
result={'head':actual_head,'draft_sha256':digest(DRAFT),
        'audit_kind':'one fixed endpoint one-step table plus symbolic corollaries',
        'not_used':['SG computation','game-tree recursion','parameter sweep','old test execution'],
        'source_hashes':{x:digest(REPO/x) for x in paths},
        'observation_count':len(evidence),'observations':evidence}
out=ROOT/'scratchreview'/'v4_endpoint_evidence.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'all endpoint one-step and domain checks verified',
                  'observations':len(evidence),'distinct_endpoint_children':14,
                  'evidence':str(out),'evidence_sha256':digest(out)},ensure_ascii=False))

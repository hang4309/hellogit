#!/usr/bin/env python3
"""Fresh-context verification of the original M34 mathematical manuscript.

This program does no SG evaluation, game-tree recursion or parameter scan.
It generates the complete one-step tables only for the nine named main
families and the specifically required actual P1 base. All additional moves
are literal manuscript replies. Variable-state proofs are finite seed/EE
identities; collisions are exact linear equations over the full domain.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import hashlib
import json
import re

ROOT=Path('/workspace/scratch/ed9e1de5dec9/m34_fresh_verification/main')
OUTER=ROOT.parent
MAIN_SHA='97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8'
SUPPORT_SHA='35322647d39d08267d662fa5de92ebb3c6b2efcfeee40b464db76d16f09be53f'
SUPPORT_SEAL='70782a5fcdb6b50b3535602c7d1a159523ce9c8028231b3f43413a3ddbd5d6b9'
CONSTANTS_SHA='a0e23e1d9d6d0a5cbf9fbe2bd1733de6fd9dc65e13369b2f9683ccfd70052108'
PARENT_SHA='dfde2f687fef59ee8d46a16c017f90eafa68ec2dc4bd887b4b2a378d69935faf'

def verified(path,expected):
    data=path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==expected,str(path)
    return data

draft=verified(ROOT/'frozen'/'main_manuscript.md',MAIN_SHA).decode()
verified(OUTER/'SUPPORT_VERIFIER_REPORT.md',SUPPORT_SHA)
verified(OUTER/'SUPPORT_SHA256SUMS',SUPPORT_SEAL)
const=json.loads(verified(OUTER/'accepted'/'dfa_constants.json',CONSTANTS_SHA))
assert const['accepted_source_sha256']=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
DELTA=const['constants']['TRANSITIONS']
ACCEPTING=set(const['constants']['ACCEPTING'])
assert len(DELTA)==17 and ACCEPTING=={0,1,2,4,10,14,16}
parent_note=verified(ROOT/'accepted'/'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md',PARENT_SHA).decode()
assert '$$\\boxed{D3,D4,D5,M23,M34,M45.}$$' in parent_note
assert 'At d=3, eleven exclusions are closed and seven remain: add' in parent_note

# A coordinate (a,b) is exactly a*t+b; no parameter values are scanned.
def C(n):return (0,n)
T=(1,0)
def tup(*values):return tuple(x if isinstance(x,tuple) else C(x) for x in values)
def shift(n):return (1,n)
def substitute(position,arg):
    x,y=arg
    return tuple((a*x,a*y+b) for a,b in position)

# A domain (least,parity) is the complete arithmetic progression least+2k.
# None denotes a fixed, parameter-free tuple.
EVEN2=(2,0)
EVEN0=(0,0)
ODD1=(1,1)
ODD3=(3,1)
FAMILIES={
    'H':{'tuple':tup(4,1,T,0),'domain':EVEN2,'symbol':'c'},
    'J0':{'tuple':tup(1,3,1,0,1),'domain':None,'symbol':'c'},
    'J':{'tuple':tup(1,3,1,T,1),'domain':EVEN2,'symbol':'c'},
    'E':{'tuple':tup(3,1,1,T),'domain':EVEN2,'symbol':'c'},
    'B':{'tuple':tup(2,2,T),'domain':ODD1,'symbol':'d'},
    'F':{'tuple':tup(5,0,1),'domain':None,'symbol':'d'},
    'P':{'tuple':tup(3,2,T,1),'domain':ODD1,'symbol':'d'},
    'A':{'tuple':tup(1,2,1,1,T,1),'domain':ODD3,'symbol':'d'},
    'L':{'tuple':tup(1,1,2,1,1,T,1,1),'domain':ODD3,'symbol':'d'},
}

def text_affine(value,symbol='t'):
    a,b=value
    if a==0:return str(b)
    assert a==1
    return symbol if b==0 else symbol+('+' if b>0 else '')+str(b)
def text_tuple(position,symbol='t'):
    return '('+','.join(text_affine(x,symbol) for x in position)+')'
def min_coordinate(value,domain):
    a,b=value
    assert a>=0
    if domain is None:
        assert a==0
        return b
    return a*domain[0]+b
def canonical(position,domain):
    assert position and min_coordinate(position[0],domain)>0
    assert all(min_coordinate(x,domain)>=0 for x in position)

def move(position,label,domain):
    """One literal move; never explores a child or computes a nimber."""
    canonical(position,domain)
    if label=='drop':result=position[:-1]
    elif label.startswith('D'):
        i=int(label[1:])-1
        assert 0<=i<len(position) and min_coordinate(position[i],domain)>0,(position,label,domain)
        a,b=position[i]
        result=position[:i]+((a,b-1),)+position[i+1:]
        if i==0:
            while result and result[0]==C(0):result=result[1:]
    else:
        match=re.fullmatch(r'M([1-9])([1-9])',label)
        assert match
        i,j=int(match[1])-1,int(match[2])-1
        assert j==i+1 and 0<=i and j<len(position)
        combined=(position[i][0]+position[j][0],position[i][1]+position[j][1])
        result=position[:i]+(combined,)+position[j+1:]
    if result:canonical(result,domain)
    return result

def one_step(position,domain):
    canonical(position,domain)
    labels=['D'+str(i+1) for i,x in enumerate(position) if min_coordinate(x,domain)>0]
    labels+=['M'+str(i+1)+str(i+2) for i in range(len(position)-1)]
    labels+=['drop']
    raw=[(label,move(position,label,domain)) for label in labels]
    groups={}
    for label,child in raw:groups.setdefault(child,[]).append(label)
    return raw,groups

def solve_collision(left,right,domain):
    if len(left)!=len(right):return {'kind':'none','reason':'different lengths'}
    root=None
    equations=[]
    for (a,b),(u,v) in zip(left,right):
        slope,intercept=a-u,b-v
        equations.append([slope,intercept])
        if not slope:
            if intercept:return {'kind':'none','reason':'inconsistent constant','equations_seen':equations}
        else:
            candidate=Fraction(-intercept,slope)
            if root is not None and root!=candidate:
                return {'kind':'none','reason':'inconsistent roots','equations_seen':equations}
            root=candidate
    if root is None:return {'kind':'all','reason':'identical affine tuple'}
    assert domain is not None
    inside=root.denominator==1 and root.numerator>=domain[0] and root.numerator%2==domain[1]
    return {'kind':'point' if inside else 'none','root':str(root),'reason':'inside domain' if inside else 'outside domain','equations':equations}

def read_word(state,word):
    for ch in word:
        assert ch in 'EN'
        state=DELTA[state][0 if ch=='E' else 1]
    return state

def trace(position,domain):
    indices=[i for i,(a,b) in enumerate(position) if a]
    if not indices:
        word=''.join('E'*b+'N' for a,b in position)
        state=read_word(0,word)
        return {'kind':'fixed','word':word,'final':state,'P':state in ACCEPTING}
    assert len(indices)==1 and domain is not None
    j=indices[0]
    assert position[j][0]==1
    before=''.join('E'*b+'N' for a,b in position[:j])
    after='N'+''.join('E'*b+'N' for a,b in position[j+1:])
    assert all(a==0 for a,b in position[:j]+position[j+1:])
    exponent=domain[0]+position[j][1]
    assert exponent>=0
    q=read_word(0,before)
    r=read_word(q,'E'*exponent)
    loop=read_word(r,'EE')
    assert loop==r,(position,domain,q,r,loop)
    state=read_word(r,after)
    return {'kind':'affine','prefix':before,'q':q,'seed_exponent':exponent,'r':r,'EE':loop,'tail':after,'final':state,'P':state in ACCEPTING}

def parse_tuple(value):
    value=value.strip().strip('$`')
    assert value.startswith('(') and value.endswith(')'),value
    result=[]
    for part in value[1:-1].split(','):
        part=part.strip()
        if part.startswith(('c','d')):
            suffix=part[1:]
            assert not suffix or re.fullmatch(r'[+-]\d+',suffix)
            result.append((1,int(suffix) if suffix else 0))
        else:
            assert re.fullmatch(r'\d+',part),part
            result.append(C(int(part)))
    return tuple(result)

heading_map={
    '### 3.1 ':'H','### 3.2 ':'J0','### 3.3 ':'J',
    '## 4. ':'E','### 5.1 ':'B','### 5.2 ':'F','### 5.3 ':'P',
    '## 6. ':'A','## 8. ':'L',
}
claimed={key:[] for key in FAMILIES}
claimed_profiles={}
fixed_J0={}
context=None
profile_context=None
fixed_words=False
for line in draft.splitlines():
    if line.startswith('#'):
        context=next((value for heading,value in heading_map.items() if line.startswith(heading)),None)
        profile_context='A' if line=='### A profiles' else 'L' if line=='### L profiles' else None
        fixed_words=False
    if line.startswith('The fixed J0 children have literal canonical words:'):
        fixed_words=True
    if not line.startswith('|'):continue
    cells=[part.strip().strip('$') for part in line.strip().strip('|').split('|')]
    if re.fullmatch(r'(?:D\d+|M\d+|drop)(?:, (?:D\d+|M\d+|drop))*',cells[0]):
        labels=cells[0].split(', ')
        if context:
            position=parse_tuple(cells[1])
            state=int(cells[2]) if context in {'H','J0','J','A','L'} else None
            claimed[context].append({'labels':labels,'tuple':position,'state':state,'text':cells[-1]})
        if profile_context:
            name,q,seed,r,ee,tail,state=cells
            claimed_profiles[(profile_context,name)]={'q':int(q),'seed_exponent':int(seed),'r':int(r),'EE':int(ee),'tail':tail.strip('`'),'final':int(state)}
    if fixed_words and re.fullmatch(r'(?:D\d+|M\d+|drop)(?:=(?:D\d+|M\d+|drop))*',cells[0]):
        fixed_J0[cells[0].split('=')[0]]={'word':cells[1],'final':int(cells[2])}
    profile_row=re.fullmatch(r'(H|J|B|P) ((?:D\d+|M\d+|drop)(?:=(?:D\d+|M\d+|drop))*)',cells[0])
    if profile_row:
        family,label=profile_row[1],profile_row[2].split('=')[0]
        if family in {'H','J'}:
            name,q,seed,r,ee,tail,state=cells
            value={'q':int(q),'seed_exponent':int(seed),'r':int(r),'EE':int(ee),'tail':tail,'final':int(state)}
        else:
            name,q,b,r,tail,state=cells
            value={'q':int(q),'seed_exponent':1+int(b),'r':int(r),'EE':int(r),'tail':tail,'final':int(state)}
        assert (family,label) not in claimed_profiles
        claimed_profiles[(family,label)]=value
assert len(fixed_J0)==8

# Contracts are explicit tuple templates with exact domains and source names.
# New contracts become usable only after their table/base has been checked.
contracts={}
def add_contract(name,position,domain,value,source,status='accepted'):
    contracts[name]={'tuple':position,'domain':domain,'value':value,'source':source,'status':status}
add_contract('Y3',tup(3,1,0),None,1,'Old Lemma 2: a=3,n=1')
add_contract('Y5',tup(5,1,0),None,1,'Old Lemma 2: a=5,n=1')
add_contract('F4q0',tup(4,0,1),None,2,'Old Theorem 4: a=4,k=1,q=0')
add_contract('F4q1',tup(4,1,0,1),None,2,'Old Theorem 4: a=4,k=1,q=1')
add_contract('FourVodd',tup(1,3,T,0),ODD1,3,'Four III.3, V formula, including t=1')
add_contract('Four31even',tup(3,1,T),EVEN2,1,'Four III.4, even c>=2')
add_contract('FourYodd',tup(1,2,T),ODD1,2,'Four III.3 equation (3.1), positive odd t')
add_contract('FourYeven',tup(1,2,T),EVEN0,1,'Four III.3 equation (3.1), explicit Y0 and positive even t')
add_contract('S2row1',tup(1,1,T),ODD1,1,'S2 section 2.2')
add_contract('Four4row',tup(4,T),ODD1,3,'Four I.3 elementary two-row assertion')
add_contract('S2row3',tup(2,T),ODD1,3,'S2 section 2.2')
add_contract('S2oddPair',tup(T,1),ODD1,0,'S2 section 2.1')
add_contract('S2oddRect',tup(T,0),ODD1,2,'S2 section 2.1 rectangle formula')
add_contract('Bare3',tup(3,T,0),ODD3,1,'Five-left zero M45 support section 2 equation (3)')
add_contract('Bare5',tup(5,T,0),ODD3,1,'Five-left zero M45 support section 2 equation (3)')
add_contract('ThreeInterface',tup(1,1,1,T,1),ODD1,1,'Three-left interface equation (1)')
add_contract('D6Wp',tup(3,1,0,T,1),ODD3,1,'D6 odd support section 4.3 Wp')
add_contract('OldH',tup(3,1,1,T,0),ODD3,1,'Six-left first merge section 7.2')
add_contract('FourS4row',tup(1,1,1,1,T),ODD1,1,'Four Part II exact row formula')
add_contract('D6T4',tup(1,1,2,1,0,T,1,0),ODD3,1,'D6 terminal supports section 10 T4')
add_contract('D8U',tup(1,1,2,1,1,T,0,0),ODD3,1,'D8 support section 5 U, explicit all-odd support domain')
add_contract('FirstMergeP3',tup(2,2,1,1,T,1,0),ODD3,1,'Six-left first merge section 2 equation (3), fixed P3')
add_contract('Even5',tup(1,1,1,1,1,T,1),(4,0),1,'Five-left even interface equation (1), even c>=4')
add_contract('supportZ',tup(1,1,2,2,T,1,0),ODD3,1,'Previously sealed independent support judgment',status='prior_independent')
add_contract('supportU',tup(1,3,1,1,T,0,1),ODD3,1,'Previously sealed independent support judgment',status='prior_independent')
add_contract('supportV',tup(1,0,2,1,1,T,1,0),ODD3,1,'Previously sealed independent support judgment',status='prior_independent')

ledger={'domain_method':'exact progressions least+2k; no numerical parameter scan','inputs':{'main_sha256':MAIN_SHA,'support_report_sha256':SUPPORT_SHA,'support_manifest_sha256':SUPPORT_SEAL,'dfa_constants_sha256':CONSTANTS_SHA,'fixed_parent_ledger_sha256':PARENT_SHA},'families':{},'collisions':[],'calls':[],'induction_edges':[],'fixed_checks':[]}

def validate_parameter(argument,source_domain,target_domain):
    a,b=argument
    assert a>=0
    if source_domain is None:assert a==0
    if target_domain is None:
        assert a==0 and b==0
        return
    least=a*source_domain[0]+b if source_domain is not None else b
    parity=(a*source_domain[1]+b)%2 if source_domain is not None else b%2
    assert least>=target_domain[0] and parity==target_domain[1],(argument,source_domain,target_domain)

def call(name,argument,actual,source_domain,caller,operation=None,child=None):
    assert name in contracts,(caller,name)
    contract=contracts[name]
    validate_parameter(argument,source_domain,contract['domain'])
    expected=substitute(contract['tuple'],argument)
    assert actual==expected,(caller,name,actual,expected)
    record={'caller':caller,'operation':operation,'contract':name,'contract_source':contract['source'],'contract_domain':contract['domain'],'source_domain':source_domain,'argument':argument,'actual_target':text_tuple(actual),'value':contract['value']}
    if child is not None:record['child']=text_tuple(child)
    ledger['calls'].append(record)
    return contract['value']

def reply(child,operation,name,argument,domain,caller):
    target=move(child,operation,domain)
    value=call(name,argument,target,domain,caller,operation,child)
    assert value==1
    return {'kind':'literal_reply','operation':operation,'target':text_tuple(target),'contract':name,'contract_parameter':argument,'target_value':1}

def exact(child,name,argument,domain,caller):
    value=call(name,argument,child,domain,caller)
    assert value!=1
    return {'kind':'exact_accepted','contract':name,'parameter':argument,'value':value}

def protected_one(position,source):
    assert all(a==0 for a,b in position)
    length=sum(b for a,b in position)+len(position)
    assert position[0][1]>=3 and position[-2:]==(C(0),C(0)) and length%2==1
    ledger['fixed_checks'].append({'check':'Old Corollary 1.1','tuple':text_tuple(position),'length':length,'initial_E':position[0][1],'terminal_N_at_least':3,'source':source})

H0=tup(4,1,0,0)
protected_one(H0,'main Section 3.1 H0')
add_contract('H0',H0,None,1,'Old Corollary 1.1, exact odd length 9 and EEEE/NNN')

# OAE checked from actual rows and columns, not from its name.
prefix=(1,1,3,1)
partial=[]
s=0
for coordinate in prefix:
    s+=coordinate
    partial.append(s)
rows=list(reversed(partial))
columns=[sum(length>=j for length in rows) for j in range(1,rows[0]+1)]
assert rows==[6,5,2,1] and columns==[4,3,2,2,2,1]
assert all(value%2==0 for value in rows[::2]+columns[::2])
word=''.join('E'*x+'N' for x in prefix)
assert word=='ENEN'+'EE'+'ENEN'
ledger['fixed_checks'].append({'check':'exact OAE prefix for Old Theorem 3','increments':prefix,'rows':rows,'columns':columns,'word':word,'suffix':'Y_d(1)=(d,1,0)','domain':'odd d>=3, n=1'})
add_contract('OAE1131',tup(1,1,3,1,T,1,0),ODD3,1,'Old Theorem 3 with independently checked mu=(1,1,3,1), n=1')

# Literal reply plans are independently transcribed obligations, not code
# received from an author. Every plan must cover exactly the N rows found.
PLANS={
    ('J0','D1'):('reply','drop','Y3',C(0)),
    ('J0','D5'):('reply','M12','H0',C(0)),
    ('J0','M12'):('exact',None,'F4q1',C(0)),
    ('J0','drop'):('exact',None,'FourVodd',C(1)),
    ('J','D1'):('reply','drop','Four31even',T),
    ('J','D5'):('reply','M12','H',T),
    ('J','M12'):('reply','D4','H',T),
    ('J','drop'):('reply','D1','Four31even',T),
    ('E','M34'):('reply','D3','Four31even',T),
    ('E','drop'):('reply','D3','Y3',C(0)),
    ('B','D1'):('exact',None,'FourYodd',T),
    ('B','D2'):('reply','D1','S2row1',T),
    ('B','D3'):('reply','D1','FourYeven',shift(-1)),
    ('B','M12'):('exact',None,'Four4row',T),
    ('B','M23'):('exact',None,'S2row3',shift(2)),
    ('F','D1'):('exact',None,'F4q0',C(0)),
    ('F','drop'):('exact',None,'S2oddRect',C(5)),
    ('P','M23'):('reply','D3','Bare3',shift(2)),
    ('P','drop'):('reply','D1','B',T),
    ('A','D1'):('reply','D1','ThreeInterface',T),
    ('A','D4'):('reply','M12','D6Wp',T),
    ('A','D6'):('reply','M12','OldH',T),
    ('A','M12'):('reply','D5','OldH',T),
    ('A','M23'):('reply','D4','J',shift(-1)),
    ('A','M34'):('reply','M12','P',T),
    ('A','M56'):('reply','M12','E',shift(1)),
    ('A','drop'):('reply','D2','FourS4row',T),
    ('L','D1'):('reply','drop','A',T),
    ('L','D2'):('reply','D8','supportV',T),
    ('L','D5'):('reply','D8','D6T4',T),
    ('L','D7'):('reply','D8','D8U',T),
    ('L','M12'):('reply','D7','FirstMergeP3',T),
    ('L','M23'):('reply','D6','supportU',T),
    ('L','M34'):('reply','D7','OAE1131',T),
    ('L','M45'):('reply','D7','supportZ',T),
    ('L','M67'):('reply','D3','Even5',shift(1)),
    ('L','drop'):('reply','D1','A',T),
}
used_plans=set()
used_profiles=set()

def induction_J(child):
    target=move(child,'D4',EVEN2)
    assert target==substitute(FAMILIES['J']['tuple'],shift(-2))
    validate_parameter(shift(-2),EVEN2,EVEN0)
    endpoint=substitute(target,C(2))
    assert endpoint==FAMILIES['J0']['tuple']
    call('J0',C(0),endpoint,None,'J induction actual endpoint')
    # The rank is c/2. Replacing c by c-2 changes it by exactly -1.
    rank=(Fraction(1,2),Fraction(0))
    target_rank=(rank[0],rank[1]-1)
    assert target_rank[0]==rank[0] and target_rank[1]==rank[1]-1
    edge={'family':'J','source_domain':EVEN2,'reply':'D4','target':text_tuple(target,'c'),'target_domain':EVEN0,'source_rank':'c/2','target_rank':'c/2-1','actual_endpoint':'J2 child D4 then D4 -> J0','base_contract':'J0'}
    ledger['induction_edges'].append(edge)
    return {'kind':'strict_induction','edge':edge}

def induction_P(child):
    assert 'P1' in contracts
    target=move(child,'D3',ODD3)
    assert target==substitute(FAMILIES['P']['tuple'],shift(-2))
    validate_parameter(shift(-2),ODD3,ODD1)
    endpoint=substitute(target,C(3))
    assert endpoint==substitute(FAMILIES['P']['tuple'],C(1))
    call('P1',C(0),endpoint,None,'P induction actual endpoint')
    edge={'family':'P','source_domain':ODD3,'reply':'D3','target':text_tuple(target,'d'),'target_domain':ODD1,'source_rank':'(d-1)/2','target_rank':'(d-1)/2-1','actual_endpoint':'P3 child D3 then D3 -> P1','base_contract':'P1'}
    ledger['induction_edges'].append(edge)
    return {'kind':'strict_induction','edge':edge}

def collision_ledger(name,groups,domain,symbol):
    start=len(ledger['collisions'])
    for (left,ll),(right,rl) in combinations(groups.items(),2):
        decision=solve_collision(left,right,domain)
        assert decision['kind']=='none',(name,ll,rl,decision)
        ledger['collisions'].append({'family':name,'left_operations':ll,'right_operations':rl,'left':text_tuple(left,symbol),'right':text_tuple(right,symbol),'decision':decision})
    return len(ledger['collisions'])-start

def prove_actual_P1():
    parent=substitute(FAMILIES['P']['tuple'],C(1))
    raw,groups=one_step(parent,None)
    records=[]
    n=0
    for child,labels in groups.items():
        state=trace(child,None)
        row={'operations':labels,'child':text_tuple(child),'trace':state}
        if state['P']:row['certificate']={'kind':'DFA_zero'}
        else:
            n+=1
            label=labels[0]
            if label=='D3':certificate=reply(child,'M12','F',C(0),None,'P1 D3')
            elif label=='M12':certificate=reply(child,'D3','Y5',C(0),None,'P1 M12')
            elif label=='M23':certificate=reply(child,'D3','Bare3',C(3),None,'P1 M23')
            elif label=='drop':certificate=reply(child,'D1','B',C(1),None,'P1 drop')
            else:raise AssertionError(('unexpected P1 N row',label))
            row['certificate']=certificate
        records.append(row)
    assert len(raw)==8 and len(groups)==8 and n==4
    pairs=collision_ledger('P1_actual',groups,None,'d')
    add_contract('P1',parent,None,1,'Independently checked actual P1 complete table',status='new_proved')
    ledger['families']['P1_actual']={'parent':text_tuple(parent),'domain':None,'raw_operations':len(raw),'distinct_children':len(groups),'P':len(groups)-n,'N':n,'pair_obligations':pairs,'rows':records,'mex':'0 occurs; 1 absent; mex=1'}

for family,definition in FAMILIES.items():
    if family=='P':prove_actual_P1()
    parent,domain,symbol=definition['tuple'],definition['domain'],definition['symbol']
    raw,groups=one_step(parent,domain)
    claim_rows=claimed[family]
    assert len(claim_rows)==len(groups),(family,len(claim_rows),len(groups))
    claimed_by_tuple={row['tuple']:row for row in claim_rows}
    assert len(claimed_by_tuple)==len(claim_rows) and set(claimed_by_tuple)==set(groups)
    all_labels=[label for row in claim_rows for label in row['labels']]
    assert len(set(all_labels))==len(all_labels) and set(all_labels)=={label for label,child in raw}
    records=[]
    zero=0
    nonzero=0
    for child,labels in groups.items():
        row=claimed_by_tuple[child]
        assert row['labels']==labels,(family,row,labels)
        state=trace(child,domain)
        if row['state'] is not None:assert state['final']==row['state'],(family,labels,state,row)
        key=(family,labels[0])
        if key in claimed_profiles:
            desired=claimed_profiles[key]
            assert all(state[k]==v for k,v in desired.items()),(key,state,desired)
            used_profiles.add(key)
        if family=='J0':
            assert state['word']==fixed_J0[labels[0]]['word'] and state['final']==fixed_J0[labels[0]]['final']
        record={'operations':labels,'child':text_tuple(child,symbol),'trace':state}
        if state['P']:
            zero+=1
            assert key not in PLANS
            certificate={'kind':'DFA_zero','value':0}
            if family=='F' and labels[0]=='M12':
                assert call('S2oddPair',C(5),child,None,'F merge exact old zero')==0
            if family=='F' and labels[0]=='D3':
                length=sum(b for a,b in child)+len(child)
                assert length==8 and child[0][1]>=2 and child[-1]==C(0)
        else:
            nonzero+=1
            if key==('J','D4'):
                certificate=induction_J(child)
            elif key==('P','D3'):
                base_child=substitute(child,C(1))
                base_cert=reply(base_child,'M12','F',C(0),None,'P D3 actual d=1 branch')
                certificate={'kind':'base_plus_strict_induction','base':base_cert,'step':induction_P(child)}
            elif key==('P','M12'):
                base_child=substitute(child,C(1))
                base_cert=reply(base_child,'D3','Y5',C(0),None,'P M12 actual d=1 branch')
                step_cert=reply(child,'D3','Bare5',T,ODD3,'P M12 odd d>=3 branch')
                certificate={'kind':'exhaustive_domain_split','base':base_cert,'step':step_cert,'coverage':'odd d>=1 is d=1 or odd d>=3'}
            else:
                assert key in PLANS,('missing N certificate',key,state)
                used_plans.add(key)
                kind,operation,name,arg=PLANS[key]
                certificate=reply(child,operation,name,arg,domain,family+' '+labels[0]) if kind=='reply' else exact(child,name,arg,domain,family+' '+labels[0])
        record['certificate']=certificate
        records.append(record)
    assert zero>0 and zero+nonzero==len(groups)
    pairs=collision_ledger(family,groups,domain,symbol)
    ledger['families'][family]={'parent':text_tuple(parent,symbol),'domain':domain,'raw_operations':len(raw),'distinct_children':len(groups),'P':zero,'N':nonzero,'pair_obligations':pairs,'rows':records,'mex':'0 occurs; 1 absent from complete option set; mex=1'}
    contract_domain=EVEN0 if family=='J' else domain
    add_contract(family,parent,contract_domain,1,'This independent complete-table proof of '+family,status='new_proved')
assert used_plans==set(PLANS)
assert used_profiles==set(claimed_profiles),(set(claimed_profiles)-used_profiles)

# Match the prose-only Eshort DFA claims and the F exact values.
for row in ledger['families']['E']['rows']:
    label=row['operations'][0]
    tr=row['trace']
    if label in {'D1','D2','D3','M12','M23'}:
        assert tr['q']==5 and tr['seed_exponent']==2 and tr['r']==5 and tr['EE']==5 and tr['tail']=='N' and tr['final']==2
    if label=='D4':
        assert tr['q']==8 and tr['seed_exponent']==1 and tr['r']==5 and tr['EE']==5 and tr['tail']=='N' and tr['final']==2
assert ledger['families']['F']['P']==2 and ledger['families']['F']['N']==2
assert len(ledger['induction_edges'])==2

# Original-parent application is one named move only, not a parent tree.
original=tup(1,1,1,1,1,1,T,1,1)
assert move(original,'M34',ODD3)==FAMILIES['L']['tuple']
before=['D3','D4','D5','M23','M34','M45']
after=[operation for operation in before if operation!='M34']
assert after==['D3','D4','D5','M23','M45']
ledger['parent_scope']={'original_parent':text_tuple(original,'d'),'single_move':'M34','child':text_tuple(FAMILIES['L']['tuple'],'d'),'child_SG':1,'consequence':'this original child is not SG2','odd_d_at_least_5_open_before':before,'odd_d_at_least_5_open_after':after,'d3_open_before':before+['D7'],'d3_open_after':after+['D7'],'no_parent_equality_claim':True}
ledger['dependency_order']=['accepted contracts and independently sealed terminal supports','H0 and H','actual J0','strict J induction','Eshort','B and F','actual P1','strict P induction','A','L','original M34 exclusion only']
ledger['contract_catalog']={name:{**entry,'tuple':text_tuple(entry['tuple'])} for name,entry in contracts.items()}

out=ROOT/'main_ledger_v1.json'
assert not out.exists()
out.write_text(json.dumps(ledger,indent=2,sort_keys=True)+'\n')
summary={name:{key:data[key] for key in ['raw_operations','distinct_children','P','N','pair_obligations']} for name,data in ledger['families'].items()}
print(json.dumps({'tables':summary,'all_pair_obligations_including_actual_P1':len(ledger['collisions']),'exact_contract_calls':len(ledger['calls']),'claimed_profiles_checked':len(used_profiles),'fixed_J0_words_checked':len(fixed_J0),'strict_inductions':ledger['induction_edges'],'parent_scope':ledger['parent_scope']},indent=2))
for name,data in ledger['families'].items():
    print('\n'+name+' '+data['parent']+' domain='+str(data['domain']))
    for row in data['rows']:
        print(','.join(row['operations'])+' '+row['child']+' state='+str(row['trace']['final'])+' '+json.dumps(row['certificate'],sort_keys=True))
    print(data['mex'])
print('\nAll specified rows, finite DFA identities, actual bases, legal replies, contract domains and strictly decreasing induction edges are recorded in main_ledger_v1.json.')

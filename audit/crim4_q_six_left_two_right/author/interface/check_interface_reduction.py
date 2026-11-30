"""New named one-step/affine/DFA checks only; never calculates a Grundy value."""
import ast
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path('/workspace/scratch/261f044369bd/open-math-research')
OUT=Path('/workspace/scratch/261f044369bd/six2_interface_author')
NOTE=OUT/'CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md'
source_bindings={}
for line in NOTE.read_text().splitlines():
    if line.startswith('| `research/'):
        parts=line.split('`')
        source_bindings[parts[1]]=parts[3]
for path,expected in source_bindings.items():
    assert sha256((ROOT/path).read_bytes()).hexdigest()==expected,path
literal={}
for node in ast.parse((ROOT/'research/crim4_q_child_automaton_check.py').read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name) and target.id in {'DELTA','ACCEPTING'}:
                literal[target.id]=ast.literal_eval(node.value)
T=literal['DELTA']; P=literal['ACCEPTING']
assert len(T)==17 and P=={0,1,2,4,10,14,16}

def A(n): return (0,n)
D=(1,0)
def tup(*xs):return tuple(A(x) if isinstance(x,int) else x for x in xs)
def trim(s):
    while s and s[0]==A(0):s=s[1:]
    return s

def dec(s,i):
    s=list(s);k,b=s[i-1];assert k==1 or b>0
    s[i-1]=(k,b-1);return trim(tuple(s))
def merge(s,i):
    k,b=s[i-1];j,c=s[i]
    return s[:i-1]+((k+j,b+c),)+s[i+1:]
def moves(s):
    result={}
    for i,(k,b) in enumerate(s,1):
        if k==1 or b>0:result['D'+str(i)]=dec(s,i)
    for i in range(1,len(s)):result['M'+str(i)+str(i+1)]=merge(s,i)
    result['Drop']=s[:-1];return result

L=tup(1,1,1,2,1,D,1)
expected={
'D1':tup(1,1,2,1,D,1), 'D2':tup(1,0,1,2,1,D,1),
'D3':tup(1,1,0,2,1,D,1), 'D4':tup(1,1,1,1,1,D,1),
'D5':tup(1,1,1,2,0,D,1), 'D6':tup(1,1,1,2,1,(1,-1),1),
'D7':tup(1,1,1,2,1,D,0), 'M12':tup(2,1,2,1,D,1),
'M23':tup(1,2,2,1,D,1), 'M34':tup(1,1,3,1,D,1),
'M45':tup(1,1,1,3,D,1), 'M56':tup(1,1,1,2,(1,1),1),
'M67':tup(1,1,1,2,1,(1,1)), 'Drop':tup(1,1,1,2,1,D)}
assert moves(L)==expected

def collision_odd_ge3(s,t):
    if len(s)!=len(t):return False
    candidate=None
    for (k,b),(j,c) in zip(s,t):
        coef=k-j; rhs=c-b
        if not coef:
            if rhs:return False
        else:
            q=Fraction(rhs,coef)
            if candidate is not None and candidate!=q:return False
            candidate=q
    if candidate is None:return True
    return candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1
entries=list(expected.items());pair_count=0
for i,(_,s) in enumerate(entries):
    for _,t in entries[i+1:]:
        assert not collision_odd_ge3(s,t)
        pair_count+=1
assert pair_count==91

def run(q,w):
    for letter in w:q=T[q][letter=='N']
    return q

def symbolic_state(s):
    q=0;cert=None
    for k,b in s:
        if k:
            assert k==1 and 3+b>=1
            seed=run(q,'E'*(3+b))
            assert run(seed,'EE')==seed
            cert={'prefix_state':q,'offset':b,'seed_state':seed,'seed_E_count':3+b}
            q=seed
        else:q=run(q,'E'*b)
        q=T[q][1]
    return q,cert
final_states=[5,8,14,9,9,14,9,8,14,2,14,14,9,12]
certs={}
for ((label,s),expected_state) in zip(entries,final_states):
    state,cert=symbolic_state(s)
    assert state==expected_state
    certs[label]={'final_state':state,'is_P':state in P,**cert}
assert {label for label,c in certs.items() if c['is_P']}=={'D3','D6','M23','M34','M45','M56'}

E2=tup(1,1,1,2,1)
assert expected['Drop'][:-1]==E2
assert expected['M67'][:-1]==E2
assert dec(expected['M67'],1)==tup(1,1,2,1,(1,1))
assert merge(expected['M67'],3)==tup(1,1,3,1,(1,1))
assert symbolic_state(dec(expected['M67'],1))[0] in P
assert (3+1)>=4 and (3+1)%2==0 # c=d+1 has even parity/minimum 4

Parent=tup(1,1,1,1,1,1,D,1,1)
V=tup(1,1,1,1,2,D,1,1)
U=tup(1,1,1,2,1,D,1,1)
assert merge(Parent,5)==V and merge(V,5)==tup(1,1,1,1,(1,2),1,1)
assert merge(Parent,4)==U and U[:-1]==L
assert (3+2)>=5 and (3+2)%2==1 # shifted odd parameter d+2

W=tup(1,2,1,D,2)
H=tup(1,1)+W
Wplus=tup(3,2,1,D,2)
assert merge(U,7)==H
state,cert=symbolic_state(Wplus)
assert state==2 and cert['prefix_state']==5 and cert['seed_state']==8

result={
'note_sha256':sha256(NOTE.read_bytes()).hexdigest(),
'input_commit':'5275716774783ba7434176e07e4f6d64d6062fac',
'source_bindings':source_bindings,
'checks':{'raw_operations':14,'distinct_children':14,'affine_pairs_disjoint':pair_count,
'P_children':6,'additional_no_two_rows':['M67','Drop'],'open_no_two_rows':['D1','D2','D4','D5','D7','M12'],
'one_witness':'unproved','parent_M56':'direct old SG-2 reply','parent_M45':'unproved',
'failed_S2_lift':'raised-first-increment suffix is P'},
'static_DFA_certificates':certs,
'boundary_policy':'odd d>=3 represented by E^(3+b)(EE)^k with exact fixed points; no parameter sweep',
'not_performed':['SG calculation','game-tree expansion','old script execution','old test or certificate rerun']}
print(json.dumps(result,indent=2))

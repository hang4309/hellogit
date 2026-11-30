#!/usr/bin/env python3
"""Only O's one-step inventory, exact identities, named edges, and fixed bases.

No SG evaluator, recursive tree, parameter sweep, B/W/K inventory, old script
execution, or author-program invocation is present.
"""
import ast
from collections import OrderedDict
from fractions import Fraction
import hashlib,itertools,json,pathlib,re
ROOT=pathlib.Path(__file__).resolve().parent;INPUT=ROOT/'inputs'
DOC=INPUT/'CRIM4_Q_D4_O_TWO_REDUCTION.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(DOC)=='7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe'
for item in json.loads((ROOT/'input_provenance.json').read_text()):assert sha(pathlib.Path(item['local']))==item['sha256']
def coordinate(s):
    s=s.strip()
    if re.fullmatch(r'\d+',s):return(0,int(s))
    m=re.fullmatch(r'd([+-]\d+)?',s);assert m,s
    return(1,int(m.group(1) or 0))
def tup(s):
    matches=[x for x in re.findall(r'\(([^()]*)\)',s) if ',' in x];assert matches,s
    return tuple(coordinate(x) for x in matches[-1].split(','))
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
def positive(x):
    if x==(0,0):return False
    assert x[0]>=0 and 3*x[0]+x[1]>0,('nonuniform sign',x)
    return True
def fmtc(x):
    a,b=x
    return str(b) if not a else ('d' if a==1 else str(a)+'d')+('+'+str(b) if b>0 else str(b) if b<0 else '')
def fmtt(t):return '('+','.join(map(fmtc,t))+')'
def fixed_at(t,d):return tuple((0,a*d+b) for a,b in t)
def shifted(t,offset):return tuple((a,b+a*offset) for a,b in t)
def move(t,op):
    t=list(t)
    if op=='drop':return tuple(t[:-1])
    if op.startswith('D'):
        i=int(op[1:])-1;assert 0<=i<len(t) and positive(t[i])
        t[i]=sub(t[i],(0,1));positive(t[i])
        while t and t[0]==(0,0):t.pop(0)
        return tuple(t)
    m=re.fullmatch(r'M([1-9])([1-9])',op);assert m,op
    i,j=int(m.group(1))-1,int(m.group(2))-1;assert j==i+1 and 0<=i<j<len(t)
    return tuple(t[:i]+[add(t[i],t[j])]+t[j+1:])
def equality(x,y):
    if len(x)!=len(y):return{'solution':'none','reason':'length mismatch'}
    equations=[sub(a,b) for a,b in zip(x,y)];out={'equations':[fmtc(e)+'=0' for e in equations]}
    if any(a==0 and b!=0 for a,b in equations):return dict(out,solution='none',reason='nonzero constant equation')
    roots={Fraction(-b,a) for a,b in equations if a}
    if not roots:return dict(out,solution='all odd d>=3')
    if len(roots)>1:return dict(out,solution='none',reason='inconsistent rational roots',roots=sorted(map(str,roots)))
    r=next(iter(roots));inside=r.denominator==1 and r>=3 and r.numerator%2==1
    return dict(out,solution=str(r) if inside else 'none',reason='intersection with odd d>=3',root=str(r),inside_domain=inside)

literal={};tree=ast.parse((INPUT/'crim4_family_automaton_check.py').read_text())
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        name=node.targets[0].id
        if name=='TRANSITIONS':literal[name]=ast.literal_eval(node.value)
        if name=='ACCEPTING':
            call=node.value;assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id=='frozenset' and len(call.args)==1 and not call.keywords
            literal[name]=frozenset(ast.literal_eval(call.args[0]))
TRANS=literal['TRANSITIONS'];ACCEPT=literal['ACCEPTING']
assert len(TRANS)==17 and all(len(row)==2 and all(isinstance(i,int) and 0<=i<17 for i in row) for row in TRANS)
assert ACCEPT=={0,1,2,4,10,14,16}
def follow(q,w):
    assert set(w)<=set('EN')
    for x in w:q=TRANS[q][0 if x=='E' else 1]
    return q
def fixed_word(t):
    assert all(a==0 and b>=0 for a,b in t)
    return ''.join('E'*b+'N' for a,b in t)
def profile(t):
    indices=[i for i,(a,b) in enumerate(t) if a];assert len(indices)==1
    i=indices[0];assert t[i][0]==1
    u=fixed_word(t[:i]);v='N'+fixed_word(t[i+1:]);power=3+t[i][1];assert power>=0
    q=follow(0,u);r=follow(q,'E'*power);ee=follow(r,'EE');s=follow(r,v);assert ee==r
    return {'u':u,'q':q,'seed_exponent':power,'r':r,'EE_r':ee,'v':v,'s':s,'P':s in ACCEPT}

O=tup('(1,1,1,0,0,1,d,1,1)');T=tup('(1,1,1,0,0,1,d,1,0)')
# Sole complete inventory.
inventory=OrderedDict()
for i,x in enumerate(O,1):
    if positive(x):inventory['D'+str(i)]=move(O,'D'+str(i))
for i in range(1,len(O)):
    op='M'+str(i)+str(i+1);inventory[op]=move(O,op)
inventory['drop']=move(O,'drop')
grouped=OrderedDict()
for op,child in inventory.items():grouped.setdefault(child,[]).append(op)
assert len(inventory)==16 and len(grouped)==14
assert [ops for ops in grouped.values() if len(ops)>1]==[['M34','M45','M56']]

text=DOC.read_text();claims=[];profiles=[];active=None
for line in text.splitlines():
    if line.startswith('## ') or line.startswith('### '):
        active='table' if line.startswith('## 2. Complete one-step') else 'profiles' if line.startswith('## 7. Full-domain') else None
    if not line.startswith('|'):continue
    fields=[x.strip().strip('`') for x in line.strip('|').split('|')]
    if active=='table' and len(fields)==4 and fields[0].startswith(('D','M','drop')):
        claims.append({'ops':re.findall(r'D\d+|M\d\d|drop',fields[0]),'child':tup(fields[1]),'s':int(fields[2])})
    if active=='profiles' and len(fields)==7 and fields[2].isdigit():
        profiles.append({'ops':re.findall(r'D\d+|M\d\d|drop',fields[0]),'u':fields[1],'q':int(fields[2]),'seed_exponent':int(fields[3]),'r':int(fields[4]),'v':fields[5],'s':int(fields[6])})
assert len(claims)==len(profiles)==14
assert {op:row['child'] for row in claims for op in row['ops']}==dict(inventory)
rows=[]
for (child,ops),claim,pclaim in zip(grouped.items(),claims,profiles):
    assert ops==claim['ops']==pclaim['ops'] and child==claim['child']
    p=profile(child);assert p['s']==claim['s']
    for key in ('u','q','seed_exponent','r','v','s'):assert p[key]==pclaim[key],(ops,key)
    rows.append({'ops':ops,'child':fmtt(child),'affine_child':child,'profile':p})
    print('ROW',','.join(ops),fmtt(child),'state',p['s'])
pairs=[]
for x,y in itertools.combinations(grouped,2):
    solved=equality(x,y);assert solved['solution']=='none',(fmtt(x),fmtt(y),solved)
    pairs.append({'left':fmtt(x),'right':fmtt(y),**solved})
assert len(pairs)==91

J=tup('(1,1,1,0,1,d,1,1)');X=tup('(1,1,1,1,d,1,1)')
assert inventory['M34']==J and move(J,'M34')==X
assert inventory['D9']==T
C=inventory['D7'];assert C==tup('(1,1,1,0,0,1,d-1,1,1)')
assert move(C,'D7')==shifted(O,-2)
H=tup('(1,1,1,0,1,1,d,1,1)');assert move(H,'D5')==O
core_edges=[{'from':fmtt(O),'operation':'D9','to':fmtt(T),'target_value':1,'domain':'odd d>=3; accepted terminal theorem'},
 {'from':fmtt(J),'operation':'M34','to':fmtt(X),'target_value':2,'domain':'odd d>=3, including endpoint3'},
 {'from':fmtt(C),'operation':'D7','to':fmtt(shifted(O,-2)),'target_value':'conditional O_(d-2)=2; unconditional only for d3 via O1'},
 {'from':fmtt(H),'operation':'D5','to':fmtt(O),'target_value':'O2 unproved for every d>=3; consequence is conditional'}]
for edge in core_edges:print('CORE_EDGE',json.dumps(edge))

def conjugate_fixed(t):
    word=fixed_word(t);assert word.startswith('E') and word.endswith('N')
    changed=word[::-1].translate(str.maketrans('EN','NE'))
    assert changed.startswith('E') and changed.endswith('N')
    runs=changed[:-1].split('N');assert all(set(run)<=set('E') for run in runs)
    by_word=tuple((0,len(run)) for run in runs)
    # Independent fixed row/column transposition confirms the same composition.
    bottom=[];s=0
    for a,b in t:s+=b;bottom.append(s)
    rows=list(reversed(bottom));columns=[sum(width>=j for width in rows) for j in range(1,max(rows)+1)]
    transposed_bottom=list(reversed(columns));prior=0;increments=[]
    for width in transposed_bottom:increments.append((0,width-prior));prior=width
    assert tuple(increments)==by_word
    return by_word,{'original':fmtt(t),'original_word':word,'conjugate':fmtt(by_word),'conjugate_word':changed,'rows':rows,'columns':columns}

O1=fixed_at(O,1);O1conj,obase=conjugate_fixed(O1)
assert O1conj==tup('(1,1,1,1,3,1,1)')==fixed_at(X,3)
assert obase['original_word']=='ENENENNNENENENEN'
assert obase['conjugate_word']=='ENENENENEEENENEN'
assert move(fixed_at(C,3),'D7')==O1
obase.update({'accepted_target':'X_3(4,2)=2 from FourLeftBaseD3 equation1','deduction':'O1=2, then C3!=2','rank':'d=2n+1, n>=1; predecessor d-2=2(n-1)+1; base n=0 at d1'})
print('ACTUAL_O1_BASE',json.dumps(obase))

K=tup('(1,1,1,0,0,1,d)');K1=fixed_at(K,1);K1conj,kbase=conjugate_fixed(K1)
assert K1conj==tup('(1,1,3,1,1)')
assert kbase['original_word']=='ENENENNNENEN' and kbase['conjugate_word']=='ENENEEENENEN'
K1target=move(K1conj,'M45');assert K1target==tup('(1,1,3,2)')
assert move(inventory['M89'],'drop')==K
assert move(inventory['M78'],'M78')==shifted(K,2)
kbase.update({'conjugate_reply':'M45','reply_target':fmtt(K1target),'accepted_target_value':2,'accepted_domain':'S2 Section2.4 odd c>=3, used at c3','deduction':'K1!=2 only; no exact K1 value and no conclusion on K_d=2 for odd d>=3'})
candidate_edges=[{'from':fmtt(inventory['M89']),'operation':'drop','to':fmtt(K),'status':'conditional on unproved G(K_d)=2'}, {'from':fmtt(inventory['M78']),'operation':'M78','to':fmtt(shifted(K,2)),'status':'conditional on unproved G(K_(d+2))=2'}]
print('K1_OBSTRUCTION',json.dumps(kbase))
for edge in candidate_edges:print('K_CONDITIONAL_EDGE',json.dumps(edge))

zero={child for child in grouped if profile(child)['P']}
assert zero=={inventory['D1'],inventory['drop']}
established=zero|{T,J}
remaining=set(grouped)-established
nine_ops=['D2','D3','D6','D8','M12','M23','M67','M78','M89']
nine={inventory[op] for op in nine_ops}
assert len(nine)==9 and remaining==nine|{C} and C not in nine
logic={'O_lower_bound':'D1/drop are zero; D9 is accepted T=1; hence O>=2 on odd d>=3','pointwise':'O_d=2 iff C_d!=2 and all nine noncentral children avoid2; ten conditions at an arbitrary fixed d','at_d3':'O1=2 proves C3!=2, leaving exactly nine unresolved noncentral conditions for O3=2','central_step':'Only O_(d-2)=2 implies C_d!=2; it is not an unconditional larger-d exclusion','global_equivalence':'[all odd d>=3 O_d=2] iff [all odd d>=3 all nine noncentral children avoid2]','forward':'Every named noncentral child is an actual O option and cannot share its parent value','reverse':'Assume all nine conditions over the full domain. Induct from actual O1 on n=(d-1)/2; one central reply invokes only n-1. Complete local mex then gives the next O value2. No SG recursion is performed by the verifier.','pointwise_caution':'Nine conditions at one d>=5 alone do not supply the predecessor premise','H_scope':'If O_d=2 is proved, H D5 -> O gives H_d!=2. No O_d=2 is proved here for any d>=3.','K_scope':'K1 is not2; two K candidate edges remain conditional and neither K family value is assigned.','excluded_exploration':'No B/W/K family inventory or coauthor diagnostic was read or executed.'}
evidence={'target_revision1_sha256':sha(DOC),'dfa':{'transitions':TRANS,'accepting':sorted(ACCEPT),'start':0},'table_counts':{'raw':16,'distinct':14,'P':2,'nonP':12,'pairs':91},'rows':rows,'pair_systems':pairs,'core_edges':core_edges,'actual_O1_conjugation':obase,'K1_conjugation_and_obstruction':kbase,'two_K_candidate_edges':candidate_edges,'nine_noncentral':{op:fmtt(inventory[op]) for op in nine_ops},'logic':logic}
out=ROOT/'o2_independent_evidence.json';out.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print('LOGIC',json.dumps(logic,indent=2))
print('TOTAL 16 operations; 14 distinct rows; 91 exact pair systems; 14 full-domain DFA identities; actual O1 and K1 fixed conjugations checked without SG evaluation.')
print('EVIDENCE_SHA256',sha(out))

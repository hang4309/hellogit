#!/usr/bin/env python3
"""One I inventory, exact affine equalities, literal DFA identities, seven edges.

No SG evaluator, recursion, parameter sweep, old code execution, or expansion
of the residual positions occurs in this independent verification source.
"""
import ast
from collections import OrderedDict
from fractions import Fraction
import hashlib
import itertools
import json
import pathlib
import re
ROOT=pathlib.Path(__file__).resolve().parent
INPUT=ROOT/'inputs'
DOC=INPUT/'CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(DOC)=='0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9'
for entry in json.loads((ROOT/'input_provenance.json').read_text()):assert sha(pathlib.Path(entry['local']))==entry['sha256']
def coord(s):
    s=s.strip()
    if re.fullmatch(r'\d+',s):return (0,int(s))
    m=re.fullmatch(r'd([+-]\d+)?',s);assert m,s
    return (1,int(m.group(1) or 0))
def tup(s):
    m=re.search(r'\(([^()]*)\)',s);assert m,s
    return tuple(coord(x) for x in m.group(1).split(','))
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def positive(x):
    if x==(0,0):return False
    assert x[0]>=0 and 3*x[0]+x[1]>0,('nonuniform sign',x)
    return True
def fmtc(x):
    a,b=x
    if not a:return str(b)
    return ('d' if a==1 else str(a)+'d')+('+'+str(b) if b>0 else str(b) if b<0 else '')
def fmtt(t):return '('+','.join(map(fmtc,t))+')'
def move(t,op):
    t=list(t)
    if op=='drop':return tuple(t[:-1])
    if op.startswith('D'):
        i=int(op[1:])-1;assert 0<=i<len(t) and positive(t[i])
        t[i]=sub(t[i],(0,1));positive(t[i])
        while t and t[0]==(0,0):t.pop(0)
        return tuple(t)
    m=re.fullmatch(r'M([1-9])([1-9])',op);assert m,op
    i,j=int(m.group(1))-1,int(m.group(2))-1
    assert j==i+1 and 0<=i<j<len(t)
    return tuple(t[:i]+[add(t[i],t[j])]+t[j+1:])
def equality(x,y):
    if len(x)!=len(y):return {'solution':'none','reason':'length mismatch'}
    eqs=[sub(a,b) for a,b in zip(x,y)]
    obj={'equations':[fmtc(e)+'=0' for e in eqs]}
    if any(a==0 and b!=0 for a,b in eqs):return dict(obj,solution='none',reason='nonzero constant')
    roots={Fraction(-b,a) for a,b in eqs if a}
    if not roots:return dict(obj,solution='all odd d>=3')
    if len(roots)>1:return dict(obj,solution='none',reason='inconsistent exact roots',roots=sorted(map(str,roots)))
    root=next(iter(roots));inside=root.denominator==1 and root>=3 and root.numerator%2==1
    return dict(obj,solution=str(root) if inside else 'none',reason='domain intersection',rational_root=str(root),inside_domain=inside)

literal={}
tree=ast.parse((INPUT/'crim4_family_automaton_check.py').read_text())
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        name=node.targets[0].id
        if name=='TRANSITIONS':literal[name]=ast.literal_eval(node.value)
        if name=='ACCEPTING':
            call=node.value
            assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id=='frozenset' and len(call.args)==1 and not call.keywords
            literal[name]=frozenset(ast.literal_eval(call.args[0]))
trans=literal['TRANSITIONS'];accept=literal['ACCEPTING']
assert len(trans)==17 and all(len(r)==2 and all(isinstance(i,int) and 0<=i<17 for i in r) for r in trans)
assert accept=={0,1,2,4,10,14,16}
def follow(q,w):
    assert set(w)<=set('EN')
    for x in w:q=trans[q][0 if x=='E' else 1]
    return q
def profile(t):
    places=[i for i,(a,b) in enumerate(t) if a];assert len(places)==1
    i=places[0];assert t[i][0]==1
    def word(xs):
        assert all(a==0 and b>=0 for a,b in xs)
        return ''.join('E'*b+'N' for a,b in xs)
    u=word(t[:i]);v='N'+word(t[i+1:]);power=3+t[i][1];assert power>=0
    q=follow(0,u);r=follow(q,'E'*power);ee=follow(r,'EE');s=follow(r,v)
    assert r==ee,(fmtt(t),r,ee)
    return {'u':u,'q':q,'seed_exponent':power,'r':r,'EE_r':ee,'v':v,'s':s,'P':s in accept}

I=tup('(1,1,1,1,1,d,1)')
# The sole complete successor enumeration in this program.
inventory=OrderedDict()
for i,x in enumerate(I,1):
    if positive(x):inventory['D'+str(i)]=move(I,'D'+str(i))
for i in range(1,len(I)):
    op='M'+str(i)+str(i+1);inventory[op]=move(I,op)
inventory['drop']=move(I,'drop')
assert len(inventory)==14 and len(set(inventory.values()))==14

claims=[];profiles=[];active=None
text=DOC.read_text()
for line in text.splitlines():
    if line.startswith('## ') or line.startswith('### '):
        active='table' if line.startswith('## 2. All fourteen') else 'profiles' if line.startswith('## 5. Uniform DFA') else None
    if not line.startswith('|'):continue
    c=[x.strip().strip('`') for x in line.strip('|').split('|')]
    if active=='table' and len(c)==4 and c[0].startswith(('D','M','drop')):
        op=re.search(r'D\d+|M\d\d|drop',c[0]).group()
        claims.append({'op':op,'child':tup(c[1]),'s':int(c[2])})
    if active=='profiles' and len(c)==7 and c[2].isdigit():
        profiles.append({'op':c[0],'u':c[1],'q':int(c[2]),'seed_exponent':int(c[3]),'r':int(c[4]),'v':c[5],'s':int(c[6])})
assert len(claims)==len(profiles)==14
assert {c['op']:c['child'] for c in claims}==dict(inventory)
rows=[]
for (op,child),claim,pclaim in zip(inventory.items(),claims,profiles):
    assert op==claim['op']==pclaim['op']
    p=profile(child);assert p['s']==claim['s']
    for key in ('u','q','seed_exponent','r','v','s'):assert p[key]==pclaim[key],(op,key,p[key],pclaim[key])
    rows.append({'op':op,'child':fmtt(child),'affine_child':child,'profile':p})
    print('ROW',op,fmtt(child),'state',p['s'])
pairs=[]
for (op1,x),(op2,y) in itertools.combinations(inventory.items(),2):
    solved=equality(x,y);assert solved['solution']=='none',(op1,op2,solved)
    pairs.append({'left_operation':op1,'right_operation':op2,'left':fmtt(x),'right':fmtt(y),**solved})
assert len(pairs)==91

two_targets={'SecondZero':tup('(1,1,0,1,d,1)'),'LastLeftMerge':tup('(1,1,2,d,1)'),'FourEvenRow':tup('(1,1,1,1,d+1)')}
reply_specs=[('D4','D1','SecondZero'),('M45','D1','LastLeftMerge'),('M56','drop','FourEvenRow'),('M67','D1','FourEvenRow')]
replies=[]
for origin,op,targetname in reply_specs:
    child=inventory[origin];result=move(child,op);assert result==two_targets[targetname]
    rec={'origin':origin,'child':fmtt(child),'reply':op,'target':fmtt(result),'contract':targetname,'target_value':2,'domain':'positive even c=d+1>=4' if targetname=='FourEvenRow' else 'same odd d>=3'}
    replies.append(rec);print('NO_TWO_REPLY',json.dumps(rec))

L=tup('(1,1,1,2,1,d,1)');R=tup('(1,1,1,0,1,1,d,1)')
incoming=[]
for name,parent,op in [('L',L,'D4'),('R',R,'M34'),('R',R,'M45')]:
    result=move(parent,op);assert result==I
    rec={'parent_name':name,'parent':fmtt(parent),'operation':op,'target':fmtt(result),'meaning':'If I=2 at this parameter, this parent is not 2. No I=2 assumption is promoted.'}
    incoming.append(rec);print('INCOMING',json.dumps(rec))

zero_ops={op for op,child in inventory.items() if profile(child)['P']}
assert zero_ops=={'D1','drop'}
assert inventory['D7']==tup('(1,1,1,1,1,d,0)')
one_always={'D5':tup('(1,1,1,1,0,d,1)'),'D7':tup('(1,1,1,1,1,d,0)'),'M23':tup('(1,2,1,1,d,1)')}
for op,expected in one_always.items():assert inventory[op]==expected
assert inventory['D3']==tup('(1,1,0,1,1,d,1)')
one_ge5={'D6'}
no_two_replies={x[0] for x in reply_specs}
excluded_all=zero_ops|set(one_always)|{'D3'}|no_two_replies
residual_ge3=set(inventory)-excluded_all
residual_ge5=residual_ge3-one_ge5
assert residual_ge3=={'D2','D6','M12','M34'}
assert residual_ge5=={'D2','M12','M34'}
expected_residual={'D2':tup('(1,0,1,1,1,d,1)'),'M12':tup('(2,1,1,1,d,1)'),'M34':tup('(1,1,2,1,d,1)')}
for op,expected in expected_residual.items():assert inventory[op]==expected

# Exact domain algebra: d=5+2k -> d-1=4+2k; at d=3 -> c=2.
assert (5-1,2)==(4,2)
Kstar=tuple((0,3*a+b) for a,b in inventory['D6'])
assert Kstar==tup('(1,1,1,1,1,2,1)')
S7=tup('(1,1,1,1,1,1,1)')
assert Kstar!=S7 and move(Kstar,'D6')==S7
boundary={'at_d3':fmtt(Kstar),'distinct_from_I1_S7':True,'its_D6_is_S7':True,'accepted_S7_information':'S7!=1 only; no exact value imported','positive_FiveEven_call_at_c2':False}

blocks=re.findall(r'\$\$(.*?)\$\$',text,re.S)
tags={}
for block in blocks:
    tag=re.search(r'\\tag\{([^}]+)\}',block)
    if tag:tags[tag.group(1)]=block
assert set(re.findall(r'G\(([^)]+)\)\\ne2',tags['2']))=={'U_d','V_d','W_d'}
assert set(re.findall(r'G\(([^)]+)\)\\ne2',tags['3']))=={'U_3','V_3','W_3','K_*'}
assert 'd\\ge5\\text{ odd}' in tags['2']
assert 'G(I_d)\\ge2' in tags['1']
logic={'lower_bound':'I has D1=0 and D7=1 options for every odd d>=3, hence I>=2','I2_odd_ge5':'U!=2 and V!=2 and W!=2','I3_eq2':'U3!=2 and V3!=2 and W3!=2 and Kstar!=2','negative_forms':'I!=2 iff at least one retained residual has value 2, because 0 and 1 are already options','if_residual_two':'Then options include 0,1,2, so I>=3. No residual value is assigned.','incoming_scope':'Only conditional I=2 -> L!=2 and R!=2; no converse or exact L/R value','dependency':'fixed accepted source contracts -> one I table -> 0/1 lower bound and complete conditional no-two reduction; no new family or external finite value used'}
out=ROOT/'i_independent_evidence.json'
evidence={'target_sha256':sha(DOC),'domain':'all odd d>=3; separate positive-theorem substitution for d>=5','dfa':{'transitions':trans,'accepting':sorted(accept),'start':0},'I':fmtt(I),'rows':rows,'pair_systems':pairs,'four_no_two_replies':replies,'three_incoming_edges':incoming,'zero_options':sorted(zero_ops),'always_one_options':sorted(one_always),'excluded_two_all_domain':sorted(excluded_all),'residual_ops_d3':sorted(residual_ge3),'residual_ops_odd_ge5':sorted(residual_ge5),'boundary':boundary,'logic':logic}
out.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print('BOUNDARY',json.dumps(boundary))
print('LOGIC',json.dumps(logic,indent=2))
print('TOTAL 14 operations, 14 distinct rows, 91 exact pair systems, 14 exact DFA identities, four no-two replies, three L/R-to-I edges.')
print('EVIDENCE_SHA256',sha(out))

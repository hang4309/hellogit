#!/usr/bin/env python3
"""Independent symbolic one-step audit of the six expressly named families.

This program has no SG evaluator, no recursion, no parameter sweep, and never
executes imported mathematics. The old Python file is read only as literal AST
data. Only explicitly listed replies are applied beyond the six parent tables.
"""
import ast
from collections import OrderedDict
from fractions import Fraction
import hashlib
import itertools
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
INPUT = ROOT / 'inputs'
DOC = INPUT / 'CRIM4_Q_D4_O_TERMINAL_REPLY.md'
assert hashlib.sha256(DOC.read_bytes()).hexdigest() == '50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
DFA = INPUT / 'crim4_family_automaton_check.py'
assert hashlib.sha256(DFA.read_bytes()).hexdigest() == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'

def affine(s):
    s = s.strip()
    if re.fullmatch(r'-?\d+', s): return (0, int(s))
    match = re.fullmatch(r'd([+-]\d+)?', s)
    assert match, ('unrecognized affine token', s)
    return (1, int(match.group(1) or '0'))

def composition(s):
    s = s.strip().strip('`').strip()
    assert s.startswith('(') and s.endswith(')'), s
    return tuple(affine(x) for x in s[1:-1].split(','))

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def at_seed(x): return 3*x[0]+x[1]

def stable_status(x):
    if x == (0,0): return 'zero'
    assert x[0] >= 0 and at_seed(x) > 0, ('coordinate not strictly positive on odd d>=3',x)
    return 'positive'

def trim_leading_zeros(t):
    t = list(t)
    while t and t[0] == (0,0): t.pop(0)
    if t: assert stable_status(t[0]) == 'positive'
    return tuple(t)

def apply_one_operation(t, op):
    # Exactly one operation; this routine does not enumerate followers.
    t = list(t)
    if op == 'drop':
        assert t
        return tuple(t[:-1])
    if op.startswith('D'):
        j = int(op[1:])-1
        assert 0 <= j < len(t) and stable_status(t[j]) == 'positive', (t,op)
        t[j] = sub(t[j],(0,1))
        stable_status(t[j])
        return trim_leading_zeros(t)
    match = re.fullmatch(r'M([1-9])([1-9])',op)
    assert match, op
    j,k = int(match.group(1))-1,int(match.group(2))-1
    assert k == j+1 and 0 <= j < k < len(t), (t,op)
    return tuple(t[:j]+[add(t[j],t[k])]+t[k+1:])

def one_step_inventory(t):
    # Called only for the six named root families below.
    out = OrderedDict()
    for i,c in enumerate(t,1):
        if stable_status(c) == 'positive':
            out['D'+str(i)] = apply_one_operation(t,'D'+str(i))
    for i in range(1,len(t)):
        op = 'M'+str(i)+str(i+1)
        out[op] = apply_one_operation(t,op)
    out['drop'] = apply_one_operation(t,'drop')
    return out

def coordinate_text(c):
    a,b = c
    if not a: return str(b)
    return ('d' if a==1 else str(a)+'d') + (('+'+str(b)) if b>0 else (str(b) if b<0 else ''))

def tuple_text(t): return '('+','.join(map(coordinate_text,t))+')'

def collision_solution(x,y):
    if len(x)!=len(y):
        return {'solution':'none','reason':'different tuple lengths','lengths':[len(x),len(y)]}
    equations = [sub(a,b) for a,b in zip(x,y)]
    result = {'equations':[coordinate_text(e)+'=0' for e in equations]}
    roots = []
    for a,b in equations:
        if a==0 and b!=0:
            return dict(result,solution='none',reason='nonzero constant equation')
        if a: roots.append(Fraction(-b,a))
    if not roots:
        return dict(result,solution='all odd d>=3',reason='identical affine tuples')
    if len(set(roots))!=1:
        return dict(result,solution='none',reason='incompatible exact rational roots',roots=[str(r) for r in roots])
    r=roots[0]
    valid = r.denominator==1 and r.numerator>=3 and r.numerator%2==1
    return dict(result,solution=str(r) if valid else 'none',reason='domain intersection',rational_root=str(r),in_odd_d_ge3=valid)

# Literal data only. No importing or executing the old module.
tree = ast.parse(DFA.read_text(), filename=str(DFA))
bindings={}
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        name=node.targets[0].id
        if name=='TRANSITIONS': bindings[name]=ast.literal_eval(node.value)
        if name=='ACCEPTING':
            call=node.value
            assert isinstance(call,ast.Call) and isinstance(call.func,ast.Name) and call.func.id=='frozenset' and len(call.args)==1 and not call.keywords
            bindings[name]=frozenset(ast.literal_eval(call.args[0]))
trans=bindings['TRANSITIONS']
accept=bindings['ACCEPTING']
assert len(trans)==17 and all(len(row)==2 and all(isinstance(i,int) and 0<=i<17 for i in row) for row in trans)
assert accept==frozenset({0,1,2,4,10,14,16})
initial=0

def follow(q,word):
    assert set(word)<=set('EN')
    for letter in word: q=trans[q][0 if letter=='E' else 1]
    return q

def full_domain_profile(t):
    variable=[i for i,c in enumerate(t) if c[0]]
    assert len(variable)==1
    i=variable[0]
    assert t[i][0]==1
    def fixed_word(cs):
        assert all(a==0 and b>=0 for a,b in cs)
        return ''.join('E'*b+'N' for a,b in cs)
    u=fixed_word(t[:i])
    v='N'+fixed_word(t[i+1:])
    exponent=3+t[i][1]
    assert exponent>=0
    q=follow(initial,u)
    r=follow(q,'E'*exponent)
    fixed=follow(r,'EE')
    assert fixed==r, ('EE identity fails',tuple_text(t),q,exponent,r,fixed)
    s=follow(r,v)
    return {'u':u,'q':q,'seed_exponent':exponent,'r':r,'EE_r':fixed,'v':v,'s':s,'P':s in accept}

parents=OrderedDict((name,composition(text)) for name,text in [
 ('Z0','(2,0,0,0,1,d,0)'),
 ('Z1','(3,0,0,1,d,0)'),
 ('F0','(2,0,0,0,1,d,1,0)'),
 ('F1','(3,0,0,1,d,1,0)'),
 ('E','(2,1,0,0,d+1,1,0)'),
 ('T','(1,1,1,0,0,1,d,1,0)'),
])

# Parse the frozen manuscript only as claims to compare to rebuilt objects.
claims={name:[] for name in parents}
profile_claims={name:[] for name in parents}
active=None
profile_section=None
for line in DOC.read_text().splitlines():
    if line.startswith('## ') or line.startswith('### '):
        active=None
        if line.startswith('### 2.1 '): active='Z0'
        elif line.startswith('### 2.2 '): active='Z1'
        elif line.startswith('## 3. '): active='F0'
        elif line.startswith('## 4. '): active='F1'
        elif line.startswith('## 5. '): active='E'
        elif line.startswith('## 6. '): active='T'
        if line.startswith('### 7.1 '): profile_section='Z'
        elif line.startswith('### 7.2 '): profile_section='F'
        elif line.startswith('### 7.3 '): profile_section='E'
        elif line.startswith('### 7.4 '): profile_section='T'
        else: profile_section=None
    if not line.startswith('|'): continue
    fields=[x.strip().strip('`') for x in line.strip().strip('|').split('|')]
    if active and fields[0].startswith(('D','M','drop')) and len(fields)>=4 and fields[1].startswith('('):
        ops=fields[0].replace(' ','').split(',')
        claims[active].append({'ops':ops,'child':composition(fields[1]),'s':int(fields[2]),'reason':fields[3]})
    if profile_section and len(fields)==7 and fields[2].isdigit():
        label=fields[0]
        if profile_section in ('Z','F'): name,label=label.split(' ',1)
        else: name=profile_section
        profile_claims[name].append({'label':label,'u':fields[1],'q':int(fields[2]),'seed_exponent':int(fields[3]),'r':int(fields[4]),'v':fields[5],'s':int(fields[6])})

inventories={}
groups={}
evidence={'domain':'d=3+2k, every integer k>=0','dfa':{'transitions':trans,'accepting':sorted(accept),'initial':initial},'tables':{}}
totals={'raw':0,'distinct':0,'P':0,'nonP':0,'pairs':0}
expected_counts={'Z0':(10,6,6,15),'Z1':(9,6,6,15),'F0':(12,8,7,28),'F1':(11,8,7,28),'E':(11,8,7,28),'T':(15,12,8,66)}

for name,parent in parents.items():
    inventory=one_step_inventory(parent)
    inventories[name]=inventory
    grouped=OrderedDict()
    for op,child in inventory.items(): grouped.setdefault(child,[]).append(op)
    groups[name]=grouped
    assert len(claims[name])==len(grouped), ('row count mismatch',name)
    asserted_ops={}
    for row in claims[name]:
        assert row['child'] in grouped,(name,'claimed child not legal',row)
        assert row['ops']==grouped[row['child']],(name,'duplicate group mismatch',row,grouped[row['child']])
        for op in row['ops']:
            assert op not in asserted_ops,(name,'repeated operation',op)
            asserted_ops[op]=row['child']
        assert full_domain_profile(row['child'])['s']==row['s'],(name,'wrong state',row)
    assert dict(inventory)==asserted_ops,(name,'incomplete operation set')
    rows=[]
    assert len(profile_claims[name])==len(grouped)
    for (child,ops),claim in zip(grouped.items(),profile_claims[name]):
        profile=full_domain_profile(child)
        for key in ('u','q','seed_exponent','r','v','s'):
            assert profile[key]==claim[key],(name,ops,key,profile[key],claim[key])
        if claim['label']=='zero merges':
            assert len(ops)>1 and all(op.startswith('M') for op in ops)
        else:
            assert claim['label'].replace(' ','').split(',')==ops,(name,'profile label mismatch',claim['label'],ops)
        rows.append({'ops':ops,'child':tuple_text(child),'affine_child':child,'profile':profile})
    pairs=[]
    for x,y in itertools.combinations(grouped,2):
        solved=collision_solution(x,y)
        assert solved['solution']=='none',(name,'extra full-domain collision',tuple_text(x),tuple_text(y),solved)
        pairs.append({'left':tuple_text(x),'right':tuple_text(y),**solved})
    count={'raw':len(inventory),'distinct':len(grouped),'P':sum(r['profile']['P'] for r in rows),'nonP':sum(not r['profile']['P'] for r in rows),'pairs':len(pairs)}
    assert (count['raw'],count['distinct'],count['P'],count['pairs'])==expected_counts[name],(name,count)
    parent_profile=full_domain_profile(parent)
    assert not parent_profile['P'],(name,'claimed SG1 parent is P')
    evidence['tables'][name]={'parent':tuple_text(parent),'parent_profile':parent_profile,'counts':count,'rows':rows,'distinct_pair_equations':pairs,'manuscript_table_and_profile_exact_match':True}
    for key in totals: totals[key]+=count[key]
    print(name,tuple_text(parent),json.dumps(count,sort_keys=True))
    for row in rows:
        print('  '+','.join(row['ops'])+' -> '+row['child']+' ; state '+str(row['profile']['s'])+' ; '+('P' if row['profile']['P'] else 'non-P'))

# Only these seven explicitly claimed support edges are applied.
accepted={'Cgap':composition('(1,1,0,0,1,d,1)'),'Wj':composition('(2,1,0,0,d,1)')}
reply_specs=[
 ('F0','M78','D7','Z0'),
 ('F1','M67','D6','Z1'),
 ('E','M67','D5','Wj'),
 ('T','D1','drop','Cgap'),
 ('T','D3','M12','F0'),
 ('T','M23','M12','F1'),
 ('T','M67','M12','E'),
]
def area(t):
    a=b=0
    for i,(ca,cb) in enumerate(t):
        weight=len(t)-i
        a+=weight*ca
        b+=weight*cb
    return a,b

replies=[]
replied=set()
available=set(accepted)
positive_order=[]
for name in parents:
    for owner,origin,reply,target in reply_specs:
        if owner!=name: continue
        child=inventories[owner][origin]
        assert not full_domain_profile(child)['P']
        assert target in available,(owner,'forward/circular positive dependency',target)
        expected=accepted[target] if target in accepted else parents[target]
        actual=apply_one_operation(child,reply)
        assert actual==expected,(owner,origin,reply,target,tuple_text(actual),tuple_text(expected))
        decrease=sub(area(child),area(actual))
        assert stable_status(decrease)=='positive',('reply does not decrease area',owner,origin)
        replied.add((owner,child))
        record={'owner':owner,'origin_operations':groups[owner][child],'child':tuple_text(child),'reply':reply,'target_name':target,'target':tuple_text(actual),'area_decrease':coordinate_text(decrease),'parameter_call':'same d, odd d>=3'}
        replies.append(record)
        print('REPLY',json.dumps(record,ensure_ascii=False))
    nonp={child for child in groups[name] if not full_domain_profile(child)['P']}
    covered={child for owner,child in replied if owner==name}
    assert nonp==covered,('unreplied non-P child',name,nonp-covered,covered-nonp)
    assert any(full_domain_profile(child)['P'] for child in groups[name]),('no zero witness',name)
    # A logical local proof certificate: zero occurs and every remaining option
    # has an already proved SG-1 move. No game value is evaluated recursively.
    available.add(name)
    positive_order.append(name)

O=composition('(1,1,1,0,0,1,d,1,1)')
H=composition('(1,1,1,0,1,1,d,1,1)')
S=composition('(1,1,0,1,1,d,1,1)')
R=composition('(1,1,1,0,1,1,d,1)')
assert apply_one_operation(O,'D9')==parents['T']
assert apply_one_operation(H,'D5')==O
assert apply_one_operation(H,'D1')==S
assert apply_one_operation(H,'drop')==R
assert all(stable_status(sub(area(left),area(right)))=='positive' for left,right in [(O,parents['T']),(H,O),(H,S),(H,R)])

evidence.update({'totals':totals,'reply_edges':replies,'positive_topological_order':positive_order,'source_calls':{'Cgap':{'tuple':tuple_text(accepted['Cgap']),'value':1,'domain':'odd d>=3','call':'unchanged d'},'Wj':{'tuple':tuple_text(accepted['Wj']),'value':1,'domain':'odd d>=3','call':'unchanged d'}},'O_edge':{'from':tuple_text(O),'operation':'D9','to':tuple_text(parents['T']),'deduction':'G(O_d)!=1 from G(T_d)=1; no exact G(O_d)'},'H_edges':{'D1':tuple_text(S),'D5':tuple_text(O),'drop':tuple_text(R)},'residual_substitution':'[H=1 iff S!=1 and O!=1 and R!=1] plus O!=1 gives [H=1 iff S!=1 and R!=1]','scope':'no H value, R value, S value, original-D4 closure, wider Q claim, or parent SG value is assigned'})
assert totals=={'raw':68,'distinct':48,'P':41,'nonP':7,'pairs':180}
out=ROOT/'independent_local_evidence.json'
out.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print('TOTALS',json.dumps(totals,sort_keys=True))
print('COMPLETE DOMAIN: all symbolic one-step inventories, 180 affine pair systems, 48 prefix/seed/EE/tail identities, seven listed replies, and O/H literal edges agree.')
print('IMPORTED POSITIVE DOMAINS: Cgap and Wj both called at unchanged odd d>=3; E central entry d+1 is even >=4.')
print('DEDUCTIONS: six local mex-one conclusions in stated order; O!=1; H equivalence reduces to the S/R conditions only.')
print('EVIDENCE_SHA256',hashlib.sha256(out.read_bytes()).hexdigest())

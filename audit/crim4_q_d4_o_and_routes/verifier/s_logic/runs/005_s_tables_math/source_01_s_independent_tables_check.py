#!/usr/bin/env python3
"""Fresh S/P one-step, affine, literal-DFA, fixed-OAE, and reply checks.

Only S and P are enumerated. No SG evaluator or recursive game exploration is
present. The old DFA file is read as literal AST data and never executed.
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
DOC=INPUT/'CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(DOC)=='b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5'
for entry in json.loads((ROOT/'s_input_provenance.json').read_text()):
    assert sha(pathlib.Path(entry['local']))==entry['sha256']

def coord(s):
    s=s.strip()
    if re.fullmatch(r'\d+',s): return (0,int(s))
    match=re.fullmatch(r'd([+-]\d+)?',s)
    assert match,s
    return (1,int(match.group(1) or 0))
def tup(s):
    match=re.search(r'\(([^()]*)\)',s)
    assert match,s
    return tuple(coord(x) for x in match.group(1).split(','))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def sign(x):
    if x==(0,0): return 0
    assert x[0]>=0 and 3*x[0]+x[1]>0,('not uniformly positive',x)
    return 1
def fmtc(x):
    a,b=x
    if not a: return str(b)
    return ('d' if a==1 else str(a)+'d')+('+'+str(b) if b>0 else str(b) if b<0 else '')
def fmtt(t): return '('+','.join(map(fmtc,t))+')'
def one_move(t,op):
    t=list(t)
    if op=='drop': return tuple(t[:-1])
    if op.startswith('D'):
        j=int(op[1:])-1
        assert 0<=j<len(t) and sign(t[j])==1
        t[j]=sub(t[j],(0,1))
        sign(t[j])
        while t and t[0]==(0,0): t.pop(0)
        if t: assert sign(t[0])==1
        return tuple(t)
    m=re.fullmatch(r'M([1-9])([1-9])',op)
    assert m,op
    j,k=int(m.group(1))-1,int(m.group(2))-1
    assert k==j+1 and 0<=j<k<len(t)
    return tuple(t[:j]+[add(t[j],t[k])]+t[k+1:])
def inventory(t):
    out=OrderedDict()
    for i,x in enumerate(t,1):
        if sign(x): out['D'+str(i)]=one_move(t,'D'+str(i))
    for i in range(1,len(t)):
        op='M'+str(i)+str(i+1)
        out[op]=one_move(t,op)
    out['drop']=one_move(t,'drop')
    return out
def collisions(x,y):
    if len(x)!=len(y): return {'solution':'none','reason':'length mismatch'}
    equations=[sub(a,b) for a,b in zip(x,y)]
    result={'equations':[fmtc(e)+'=0' for e in equations]}
    if any(a==0 and b!=0 for a,b in equations): return dict(result,solution='none',reason='nonzero constant equation')
    roots={Fraction(-b,a) for a,b in equations if a}
    if not roots: return dict(result,solution='all odd d>=3',reason='identical tuple')
    if len(roots)>1: return dict(result,solution='none',reason='inconsistent rational roots',roots=sorted(map(str,roots)))
    r=next(iter(roots))
    inside=r.denominator==1 and r>=3 and r.numerator%2==1
    return dict(result,solution=str(r) if inside else 'none',reason='intersection with exact domain',root=str(r),in_domain=inside)

tree=ast.parse((INPUT/'crim4_family_automaton_check.py').read_text())
data={}
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        key=node.targets[0].id
        if key=='TRANSITIONS': data[key]=ast.literal_eval(node.value)
        if key=='ACCEPTING':
            value=node.value
            assert isinstance(value,ast.Call) and isinstance(value.func,ast.Name) and value.func.id=='frozenset' and len(value.args)==1 and not value.keywords
            data[key]=frozenset(ast.literal_eval(value.args[0]))
TRANS=data['TRANSITIONS']
ACC=data['ACCEPTING']
assert len(TRANS)==17 and all(len(r)==2 and all(isinstance(i,int) and 0<=i<17 for i in r) for r in TRANS)
assert ACC=={0,1,2,4,10,14,16}
def follow(q,w):
    assert set(w)<=set('EN')
    for x in w: q=TRANS[q][0 if x=='E' else 1]
    return q
def profile(t):
    places=[i for i,(a,b) in enumerate(t) if a]
    assert len(places)==1
    j=places[0]
    assert t[j][0]==1
    def fixed(xs):
        assert all(a==0 and b>=0 for a,b in xs)
        return ''.join('E'*b+'N' for a,b in xs)
    u=fixed(t[:j]); v='N'+fixed(t[j+1:]); exponent=3+t[j][1]
    assert exponent>=0
    q=follow(0,u); r=follow(q,'E'*exponent); ee=follow(r,'EE'); s=follow(r,v)
    assert ee==r,(fmtt(t),r,ee)
    return {'u':u,'q':q,'seed_exponent':exponent,'r':r,'EE_r':ee,'v':v,'s':s,'P':s in ACC}

parents=OrderedDict([('S',tup('(1,1,0,1,1,d,1,1)')),('P',tup('(1,0,1,1,d,1,1)'))])
claimed={name:[] for name in parents}
claimed_profiles={name:[] for name in parents}
active=None; prof=None
for line in DOC.read_text().splitlines():
    if line.startswith('## ') or line.startswith('### '):
        active=None; prof=None
        if line.startswith('## 2. Complete S_end'): active='S'
        elif line.startswith('## 3. Complete table'): active='P'
        elif line=='### S profiles': prof='S'
        elif line=='### P profiles': prof='P'
    if not line.startswith('|'): continue
    cols=[x.strip().strip('`') for x in line.strip('|').split('|')]
    if active and len(cols)==4 and cols[0].startswith(('D','M','drop')) and '(' in cols[1]:
        ops=re.findall(r'D\d+|M\d\d|drop',cols[0])
        claimed[active].append({'ops':ops,'child':tup(cols[1]),'s':int(cols[2])})
    if prof and len(cols)==7 and cols[2].isdigit():
        claimed_profiles[prof].append({'ops':re.findall(r'D\d+|M\d\d|drop',cols[0]),'u':cols[1],'q':int(cols[2]),'seed_exponent':int(cols[3]),'r':int(cols[4]),'v':cols[5],'s':int(cols[6])})

evidence={'domain':'arbitrary odd d>=3, equivalently d=3+2k for all k>=0','tables':{},'dfa':{'transitions':TRANS,'accepting':sorted(ACC),'start':0}}
inventories={}; grouped={}
expected={'S':(15,14,6,91),'P':(13,12,5,66)}
for name,parent in parents.items():
    ops=inventory(parent)
    inventories[name]=ops
    groups=OrderedDict()
    for op,child in ops.items(): groups.setdefault(child,[]).append(op)
    grouped[name]=groups
    assert len(claimed[name])==len(groups)==len(claimed_profiles[name])
    manuscript_ops={}
    for claim in claimed[name]:
        child=claim['child']
        assert child in groups and claim['ops']==groups[child],(name,claim)
        assert profile(child)['s']==claim['s']
        for op in claim['ops']:
            assert op not in manuscript_ops
            manuscript_ops[op]=child
    assert dict(ops)==manuscript_ops,(name,'missing or extra operation')
    rows=[]
    for (child,labels),given in zip(groups.items(),claimed_profiles[name]):
        p=profile(child)
        assert labels==given['ops']
        for key in ('u','q','seed_exponent','r','v','s'): assert p[key]==given[key],(name,labels,key,p[key],given[key])
        rows.append({'ops':labels,'child':fmtt(child),'affine_child':child,'profile':p})
    pairs=[]
    for x,y in itertools.combinations(groups,2):
        solved=collisions(x,y)
        assert solved['solution']=='none',(name,fmtt(x),fmtt(y),solved)
        pairs.append({'left':fmtt(x),'right':fmtt(y),**solved})
    count={'raw':len(ops),'distinct':len(groups),'P':sum(row['profile']['P'] for row in rows),'nonP':sum(not row['profile']['P'] for row in rows),'pairs':len(pairs)}
    assert (count['raw'],count['distinct'],count['P'],count['pairs'])==expected[name]
    evidence['tables'][name]={'parent':fmtt(parent),'counts':count,'rows':rows,'pair_equations':pairs,'manuscript_table_profiles_match':True}
    print('TABLE',name,json.dumps(count,sort_keys=True))
    for row in rows: print(' ',','.join(row['ops']),'->',row['child'],'state',row['profile']['s'])

# Direct OAE definition on exactly three finite prefixes.
prefixes={'D':(2,0,1,1),'F':(1,1,1,1),'T':(1,1)}
prefix_claims={'D':((4,3,2,2),(4,4,2,1)),'F':((4,3,2,1),(4,3,2,1)),'T':((2,1),(2,1))}
targets={}
oae=[]
suffix=((1,0),(0,1),(0,0))
for name,mu in prefixes.items():
    bottom=[]; cumulative=0
    for increment in mu:
        cumulative+=increment
        bottom.append(cumulative)
    rows=tuple(reversed(bottom))
    cols=tuple(sum(width>=j for width in rows) for j in range(1,max(rows)+1))
    assert (rows,cols)==prefix_claims[name]
    assert all(n%2==0 for n in rows[::2]) and all(n%2==0 for n in cols[::2])
    # Meld is canonical-word concatenation, giving literal tuple concatenation
    # for these canonical prefixes and the exact Y_d(1) suffix.
    targets[name]=tuple((0,x) for x in mu)+suffix
    rec={'name':name,'prefix':mu,'top_to_bottom_rows':rows,'left_to_right_columns':cols,'odd_indexed_rows_even':True,'odd_indexed_columns_even':True,'target':fmtt(targets[name]),'suffix':'Y_d(1)=(d,1,0)','theorem_domain':'same odd d>=3; n=1 odd'}
    oae.append(rec)
    print('OAE',json.dumps(rec))

targets.update({'D6V':tup('(1,0,1,0,d,1,0)'),'D4V2':tup('(1,0,2,d,1,0)'),'Theta':tup('(1,0,1,1,d+1,0)')})
specs=[('S','D8','M12','D'),('S','M12','D7','D'),('S','M23','D7','F'),('P','D1','D5','T'),('P','D4','D7','D6V'),('P','M34','D6','D4V2'),('P','M56','D6','Theta')]
replies=[]
replied={name:set() for name in parents}
def area(t):
    a=b=0
    for i,(u,v) in enumerate(t):
        a+=(len(t)-i)*u; b+=(len(t)-i)*v
    return (a,b)
for owner,origin,reply,targetname in specs:
    child=inventories[owner][origin]
    actual=one_move(child,reply)
    assert actual==targets[targetname],(owner,origin,reply,targetname,fmtt(actual))
    assert not profile(child)['P']
    decrease=sub(area(child),area(actual)); assert sign(decrease)
    replied[owner].add(child)
    rec={'owner':owner,'origin_ops':grouped[owner][child],'child':fmtt(child),'reply':reply,'target_name':targetname,'target':fmtt(actual),'area_decrease':fmtc(decrease),'domain':'c=d+1=4+2k, even c>=4' if targetname=='Theta' else 'unchanged odd d>=3'}
    replies.append(rec)
    print('REPLY',json.dumps(rec))

known_exclusions={'S':{inventories['S']['drop']:'accepted A>=3'},'P':{inventories['P']['drop']:'accepted FirstZero=2'}}
assert inventories['S']['drop']==tup('(1,1,0,1,1,d,1)')
assert inventories['P']['drop']==tup('(1,0,1,1,d,1)')
unknown={'S':{'P':tup('(1,0,1,1,d,1,1)'),'Cs':tup('(1,1,0,1,1,d-1,1,1)'),'Es':tup('(1,1,0,1,d+1,1,1)'),'Zs':tup('(1,1,0,1,1,d,2)')},'P':{'Q':tup('(1,0,0,1,d,1,1)'),'J':tup('(1,0,1,1,d,0,1)')}}
for name in parents:
    zero={child for child in grouped[name] if profile(child)['P']}
    nonzero=set(grouped[name])-zero
    handled=replied[name]|set(known_exclusions[name])
    assert replied[name].isdisjoint(known_exclusions[name])
    assert nonzero-handled==set(unknown[name].values()),(name,'residual mismatch')
    assert zero and handled.isdisjoint(unknown[name].values())
    print('RESIDUAL',name,','.join(unknown[name]),'zero_rows',len(zero),'already_excluded_nonzero_rows',len(handled))

# Formula substitution only. It establishes no value for a residual variable.
assert unknown['S']['P']==parents['P']
logic={
 'S_eq1':'P!=1 and Cs!=1 and Es!=1 and Zs!=1',
 'S_ne1':'P=1 or Cs=1 or Es=1 or Zs=1',
 'P_eq1':'Q!=1 and J!=1',
 'expanded_S_ne1':'(Q!=1 and J!=1) or Cs=1 or Es=1 or Zs=1',
 'conditional_P_lower_bound':'If Q=1 or J=1, P has options 0,1,2 and hence P>=3. No such witness is asserted.',
 'accepted_J_boundary':'FirstZero source equation (3) gives J!=2, not J!=1; no new J child table is built.',
 'd3':'S central d-1=2 remains a candidate; P central d-1=2 is P by its own seed; Theta is called at c=4 only.',
 'dependency':'old Game/DFA and explicitly scoped positive inputs -> S/P complete tables -> conditional formulas; no O/R manuscript used',
 'scope':'No exact value of S, P, Q, J, Cs, Es, Zs, H, R, or original parent is assigned.'}
assert sum(evidence['tables'][n]['counts']['raw'] for n in parents)==28
assert sum(evidence['tables'][n]['counts']['distinct'] for n in parents)==26
assert sum(evidence['tables'][n]['counts']['pairs'] for n in parents)==157
assert len(replies)==7 and len(oae)==3
evidence.update({'fixed_OAE_prefixes':oae,'seven_replies':replies,'known_exact_exclusions':{name:{fmtt(k):v for k,v in mapping.items()} for name,mapping in known_exclusions.items()},'residuals':{name:{label:fmtt(t) for label,t in mapping.items()} for name,mapping in unknown.items()},'logic':logic})
out=ROOT/'s_independent_evidence.json'
out.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print('LOGIC',json.dumps(logic,ensure_ascii=False,indent=2))
print('TOTAL: 28 operations, 26 distinct rows, 11 P rows, 157 pair systems, 26 exact DFA identities, 7 exact replies, 3 direct OAE checks.')
print('EVIDENCE_SHA256',sha(out))

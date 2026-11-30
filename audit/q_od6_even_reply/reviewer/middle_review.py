#!/usr/bin/env python3
"""Independent one-layer symbolic review of the middle O-D6 obstruction.
No author code/data, SG evaluator, recursive game tree, parameter sweep,
old mathematical checker, or repository import is used.
"""
import argparse
import ast
from collections import defaultdict
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

ROOT=Path('/workspace/scratch/41e6a1a96562')
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo',type=Path,default=ROOT/'open-math-research')
parser.add_argument('--manuscript',type=Path,default=ROOT/'draft_od6_middle/CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md')
parser.add_argument('--companion',type=Path,default=ROOT/'draft_od6_root/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md')
parser.add_argument('--companion-review',type=Path,default=ROOT/'reviewer_od6/historical_before_portable/REVIEW_FOUR_ZERO.md')
parser.add_argument('--output-dir',type=Path,default=ROOT/'reviewer_od6')
args=parser.parse_args()
REPO=args.repo
OUT=args.output_dir
PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
MANUSCRIPT=args.manuscript
EXPECTED='d5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88'
COMPANION=args.companion
COMPANION_HASH='dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d'
ACCEPTANCE=args.companion_review
ACCEPTANCE_HASH='2af39a977e1e9a4e6e64053967eba95f3b1c400012327d0a15d0ab66b00f1134'
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*args): return subprocess.run(['git',*args],cwd=REPO,check=True,capture_output=True).stdout
assert git('rev-parse','HEAD').decode().strip()==PIN
assert sha(MANUSCRIPT.read_bytes())==EXPECTED
assert sha(COMPANION.read_bytes())==COMPANION_HASH
assert sha(ACCEPTANCE.read_bytes())==ACCEPTANCE_HASH
manuscript=MANUSCRIPT.read_text()
assert COMPANION_HASH in manuscript
source_records=[]
for name in ['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py','CRIM4_Q_D4_CGAP_OBSTRUCTION.md']:
    path='research/'+name; b=(REPO/path).read_bytes()
    assert b==git('show',f'{PIN}:{path}')
    source_records.append({'path':path,'sha256':sha(b),'pinned_bytes_equal':True})
nodes={}
for node in ast.parse((REPO/'research/crim4_family_automaton_check.py').read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name): nodes[target.id]=node.value
T=ast.literal_eval(nodes['TRANSITIONS']); n=nodes['ACCEPTING']
assert isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='frozenset'
Pset=frozenset(ast.literal_eval(n.args[0])); assert Pset=={0,1,2,4,10,14,16}
def delta(q,w):
    for letter in w:
        assert letter in 'EN'
        q=T[q][0 if letter=='E' else 1]
    return q
def coord(s):
    s=s.strip()
    if re.fullmatch(r'-?\d+',s): return (0,int(s))
    m=re.fullmatch(r'[dt]([+-]\d+)?',s); assert m
    return (1,int(m[1] or 0))
def tup(s): return tuple(coord(x) for x in s.strip('()').split(','))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def fmt(a,var='d'):
    k,b=a
    if k==0: return str(b)
    head=var if k==1 else '-'+var if k==-1 else str(k)+'*'+var
    return head+('+'+str(b) if b>0 else str(b) if b<0 else '')
def show(p,var='d'): return '('+','.join(fmt(a,var) for a in p)+')'
def minimum(a,lower):
    assert a[0]>=0
    return a[0]*lower+a[1]
def trim(p):
    p=tuple(p)
    while p and p[0]==(0,0): p=p[1:]
    return p
def layer(p,lower=3):
    assert p and minimum(p[0],lower)>0 and all(minimum(a,lower)>=0 for a in p)
    ans={}
    for i,a in enumerate(p):
        if a==(0,0): continue
        assert minimum(a,lower)>0
        q=list(p);q[i]=sub(a,(0,1));ans[f'D{i+1}']=trim(q)
    for i in range(len(p)-1): ans[f'M{i+1}{i+2}']=p[:i]+(add(p[i],p[i+1]),)+p[i+2:]
    ans['drop']=p[:-1]
    return ans
def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)
def profile(p):
    indices=[i for i,(a,b) in enumerate(p) if a];assert len(indices)==1
    i=indices[0];a,b=p[i];assert a==1 and 3+b>=0
    u=word(p[:i]);v='N'+word(p[i+1:]);q=delta(0,u);r=delta(q,'E'*(3+b))
    assert delta(r,'EE')==r
    return {'u':u,'q':q,'exponent':3+b,'r':r,'EE_state':delta(r,'EE'),'v':v,'s':delta(r,v),'domain':'d=3+2k, k integer >=0'}
def collision(a,b):
    out={'left':show(a),'right':show(b)}
    if len(a)!=len(b): return {**out,'reason':'different lengths','empty':True}
    equations=[sub(x,y) for x,y in zip(a,b)];out['equations_equal_zero']=[fmt(x) for x in equations]
    for k,v in equations:
        if k==0 and v: return {**out,'reason':f'contradiction {v}=0','empty':True}
    active=[(k,v) for k,v in equations if k]
    if not active:return {**out,'reason':'identical tuples','empty':False}
    d=-Fraction(active[0][1],active[0][0]);out['candidate']=str(d)
    if any(k*d+v for k,v in equations):return {**out,'reason':'inconsistent equations','empty':True}
    inside=d.denominator==1 and d>=3 and d.numerator%2==1
    return {**out,'reason':'candidate inside domain' if inside else 'candidate outside domain','empty':not inside}
def labels(s):return re.findall(r'D\d+|M\d+|drop',s)

sections={};section=None
for line in manuscript.splitlines():
    m=re.match(r'## (\d+)\.',line)
    if m:section=int(m[1]);sections[section]=[]
    elif section is not None:sections[section].append(line)
tables={}
for num,fam in [(3,'J'),(4,'P')]:
    rows=[]
    for line in sections[num]:
        if not line.startswith('| '):continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        # Require a comma: E_(d+2) is an alias parameter, not a tuple.
        m=re.search(r'\(([^()]*,[^()]*)\)',cells[1]) if len(cells)>=3 else None
        if m and re.fullmatch(r'[012d+,\-\s]+',m[1]):
            rows.append({'ops':labels(cells[0]),'child':tup(m[1]),'s':int(cells[2])})
    tables[fam]=rows
claims={};fam=None
for line in sections[5]:
    m=re.match(r'\| ([JP]) operation',line)
    if m:fam=m[1];claims[fam]=[]
    elif fam and line.startswith('| '):
        c=[x.strip().strip('`') for x in line.strip('|').split('|')]
        if not labels(c[0]):continue
        claims[fam].append({'ops':labels(c[0]),'u':c[1],'q':int(c[2]),'exponent':int(c[3]),'r':int(c[4]),'v':c[5],'s':int(c[6])})
sources={'J':tup('1,0,1,0,0,0,d,2'),'P':tup('1,0,1,0,0,0,d,1,1')}
expected={'J':(12,8,28),'P':(14,10,45)};observed={};raw={};totals=[0,0,0]
for fam,p in sources.items():
    moves=layer(p);raw[fam]=moves;groups=defaultdict(list)
    for op,q in moves.items():groups[q].append(op)
    listed=[op for row in tables[fam] for op in row['ops']]
    assert len(listed)==len(set(listed)) and set(listed)==set(moves)
    assert len(tables[fam])==len(groups)==len(claims[fam])
    rows=[]
    for row,claim in zip(tables[fam],claims[fam]):
        assert set(groups[row['child']])==set(row['ops']),(fam,row,groups[row['child']])
        assert all(moves[op]==row['child'] for op in row['ops'])
        pr=profile(row['child']);assert pr['s']==row['s']
        for key,value in claim.items():assert (row['ops'] if key=='ops' else pr[key])==value
        rows.append({'operations':row['ops'],'child':show(row['child']),'profile':pr,'P':pr['s'] in Pset})
    pairs=[collision(a['child'],b['child']) for a,b in itertools.combinations(tables[fam],2)]
    assert all(x['empty'] for x in pairs)
    counts=(len(moves),len(rows),len(pairs));assert counts==expected[fam]
    totals=[x+y for x,y in zip(totals,counts)]
    observed[fam]={'source':show(p),'raw_count':counts[0],'distinct_count':counts[1],'pair_count':counts[2],'rows':rows,'collisions':pairs}
assert totals==[26,18,73]

U=tup('1,1,1,0,0,0,d,1,1');O=tup('1,1,1,0,0,1,d,1,1')
edge_specs=[
    ('J M78 old-row reply',raw['J']['M78'],'M12',tup('1,1,0,0,0,d+2'),3,'d','Old row L(d+2)=2'),
    ('J drop old-row reply',raw['J']['drop'],'M12',tup('1,1,0,0,0,d'),3,'d','Old row L(d)=2'),
    ('U to P',U,'D2',sources['P'],3,'d','source identification only'),
    ('P to J',sources['P'],'M89',sources['J'],3,'d','new J(d)=2'),
    ('O to U',O,'D6',U,3,'d','source identification only'),
    ('E(t) for all positive odd t',tup('1,0,1,0,0,0,t'),'M12',tup('1,1,0,0,0,t'),1,'t','Old row L(t)=2, including t=1'),
]
edges=[]
for name,p,op,target,lower,var,reason in edge_specs:
    assert layer(p,lower)[op]==target
    edges.append({'name':name,'source':show(p,var),'operation':op,'target':show(target,var),'minimum_parameter':lower,'parity':'odd','contract':reason})

# Exact proof coverage; values are source-contract statements, not evaluations.
zero_ops=['D1','D3','D7','D8','M34']
assert all(profile(raw['J'][op])['s'] in Pset for op in zero_ops)
assert raw['J']['M12']==tup('1,1,0,0,0,d,2')
assert raw['J']['M23']==raw['J']['M12']
assert len({raw['J'][op] for op in zero_ops+['M12','M78','drop']})==8
assert profile(raw['P']['drop'])['s'] in Pset
assert [r['operations'] for r in observed['P']['rows'] if r['P']]==[['drop']]
domain_checks=[{'contract':'Old row L','parameter':'d','minimum':3,'required_minimum':1,'odd':True},{'contract':'Old row L','parameter':'d+2','minimum':5,'required_minimum':1,'odd':True},{'contract':'Old row L','parameter':'t','minimum':1,'required_minimum':1,'odd':True},{'contract':'New terminal-two L','parameter':'d','minimum':3,'required_minimum':3,'odd':True}]
for d in domain_checks:assert d['minimum']>=d['required_minimum'] and d['minimum']%2==1
result={
    'basis':{'manuscript_sha256':EXPECTED,'commit':PIN,'companion_sha256':COMPANION_HASH,'independent_companion_acceptance_sha256':ACCEPTANCE_HASH,'companion_acceptance_established_before_this_review':True,'author_checker_read':False,'author_observations_read':False,'SG_evaluator':False,'recursive_game_tree':False,'parameter_sweep':False,'old_checker_execution':False},
    'sources':source_records,'dfa':{'transitions':T,'accepting':sorted(Pset)},
    'counts':{'raw_operations':26,'distinct_rows':18,'exact_affine_comparisons':73,'uniform_EE_profiles':18,'literal_edges':6,'domain_checks':4},
    'tables':observed,'edges':edges,'domain_checks':domain_checks,
    'J_proof':{'zero_groups':zero_ops,'one_witness':'M12/M23 -> independently accepted new terminal-two L=1','two_exclusions':['M78 ->M12 Old row L(d+2)=2','drop ->M12 Old row L(d)=2'],'all_eight_distinct_rows_covered':True,'direct_complete_mex_conclusion':2,'no_induction':True},
    'scope':{'J_equals_two':True,'P_avoids_two':True,'P_exact_value_assigned':False,'U_avoids_two_proved':False,'O_obligations_removed':0,'P_only_P_option':'drop'},
    'verdict':'Approve the frozen J=2 and P!=2 proof using the now independently accepted companion L=1; no larger conclusion follows.'
}
OUT.mkdir(parents=True,exist_ok=True)
out=OUT/'middle_review.json';out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'counts':result['counts'],'J_proof':result['J_proof'],'scope':result['scope'],'observations_sha256':sha(out.read_bytes())},ensure_ascii=False,indent=2))

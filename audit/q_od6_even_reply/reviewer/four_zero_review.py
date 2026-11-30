#!/usr/bin/env python3
"""Independent exact review of four-zero terminal-two obstruction.

No author code or author observations are read. No repository module is
executed. The program examines one affine move layer and the 17-state DFA.
The single transient is discovered from the finite EE-state map, not from
sampling parameter values. No SG function or recursive game tree exists.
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
parser.add_argument('--manuscript',type=Path,default=ROOT/'draft_od6_root/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md')
parser.add_argument('--output-dir',type=Path,default=ROOT/'reviewer_od6')
args=parser.parse_args()
REPO=args.repo
OUT=args.output_dir
DRAFT=args.manuscript
SHA='dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d'
PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'

def digest(b): return hashlib.sha256(b).hexdigest()
def git(*args): return subprocess.run(['git',*args],cwd=REPO,check=True,capture_output=True).stdout
assert git('rev-parse','HEAD').decode().strip()==PIN
assert digest(DRAFT.read_bytes())==SHA
text=DRAFT.read_text()
source_records=[]
for path,expected in re.findall(r'\| `(research/[^`]+)` \| `([0-9a-f]{64})` \|',text):
    local=(REPO/path).read_bytes()
    assert local==git('show',f'{PIN}:{path}')
    assert digest(local)==expected
    source_records.append({'path':path,'sha256':expected,'pinned_bytes_equal':True})
assert len(source_records)==7

nodes={}
for node in ast.parse((REPO/'research/crim4_family_automaton_check.py').read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name): nodes[target.id]=node.value
T=ast.literal_eval(nodes['TRANSITIONS'])
accept_node=nodes['ACCEPTING']
assert isinstance(accept_node,ast.Call) and isinstance(accept_node.func,ast.Name)
assert accept_node.func.id=='frozenset' and len(accept_node.args)==1
P=frozenset(ast.literal_eval(accept_node.args[0]))
assert len(T)==17 and P=={0,1,2,4,10,14,16}

def delta(q,w):
    for a in w:
        assert a in 'EN'
        q=T[q][0 if a=='E' else 1]
    return q

def coordinate(s):
    s=s.strip()
    if re.fullmatch(r'-?\d+',s): return (0,int(s))
    m=re.fullmatch(r'[cdx]([+-]\d+)?',s)
    assert m,s
    return (1,int(m[1] or 0))
def tup(s): return tuple(coordinate(x) for x in s.strip('()').split(','))
def plus(a,b): return (a[0]+b[0],a[1]+b[1])
def minus(a,b): return (a[0]-b[0],a[1]-b[1])
def minimum(a,lower):
    assert a[0]>=0
    return a[0]*lower+a[1]
def expr(a,var='x'):
    k,b=a
    if k==0: return str(b)
    base=var if k==1 else '-'+var if k==-1 else str(k)+'*'+var
    return base+('+'+str(b) if b>0 else str(b) if b<0 else '')
def show(p,var='x'): return '('+','.join(expr(a,var) for a in p)+')'
def trim(p):
    p=tuple(p)
    while p and p[0]==(0,0): p=p[1:]
    return p
def layer(p,lower):
    assert p and minimum(p[0],lower)>0
    assert all(minimum(a,lower)>=0 for a in p)
    moves={}
    for i,a in enumerate(p):
        if a==(0,0): continue
        assert minimum(a,lower)>0
        q=list(p); q[i]=minus(a,(0,1)); moves[f'D{i+1}']=trim(q)
    for i in range(len(p)-1):
        moves[f'M{i+1}{i+2}']=p[:i]+(plus(p[i],p[i+1]),)+p[i+2:]
    moves['drop']=p[:-1]
    return moves
def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)

def profile(p,lower,var):
    where=[i for i,(a,b) in enumerate(p) if a]
    assert len(where)==1
    i=where[0]; a,b=p[i]; assert a==1
    u=word(p[:i]); v='N'+word(p[i+1:]); q=delta(0,u)
    start=delta(q,'E'*(lower+b))
    orbit=[]; r=start
    # A finite state-map traversal. This does not enumerate game parameters.
    while r not in orbit:
        orbit.append(r)
        r=delta(r,'EE')
        assert len(orbit)<=17
    mu=orbit.index(r); period=len(orbit)-mu
    assert period==1
    periodic_start=lower+2*mu
    exceptions=[{'parameter':lower+2*j,'exponent':lower+2*j+b,'run_state':a,'final_state':delta(a,v)} for j,a in enumerate(orbit[:mu])]
    return {'u':u,'b':b,'q':q,'periodic_start':periodic_start,'parameter':var,'exponent':periodic_start+b,'r':r,'ee_state':delta(r,'EE'),'v':v,'state':delta(r,v),'exceptions':exceptions,'EE_state_orbit':orbit,'proof_domain':f'{var}={lower}+2k, k integer >=0'}

def collision(a,b,lower,parity,var):
    out={'left':show(a,var),'right':show(b,var)}
    if len(a)!=len(b): return {**out,'reason':'different lengths','empty':True}
    eq=[minus(x,y) for x,y in zip(a,b)]
    out['equations_equal_zero']=[expr(x,var) for x in eq]
    for k,v in eq:
        if k==0 and v: return {**out,'reason':f'contradiction {v}=0','empty':True}
    active=[(k,v) for k,v in eq if k]
    if not active: return {**out,'reason':'identical affine tuples','empty':False}
    value=-Fraction(active[0][1],active[0][0]); out['candidate']=str(value)
    if any(k*value+v for k,v in eq): return {**out,'reason':'inconsistent equations','empty':True}
    inside=value.denominator==1 and value>=lower and value.numerator%2==parity
    return {**out,'reason':'candidate in domain' if inside else 'candidate outside domain','empty':not inside}

sources={'R':tup('2,0,0,0,d,2'),'A':tup('1,0,0,0,0,c,2'),'L':tup('1,1,0,0,0,d,2'),'B':tup('1,1,0,0,0,0,d,2')}
domains={'R':(3,1,'d'),'A':(2,0,'c'),'L':(3,1,'d'),'B':(3,1,'d')}
expected={'R':(9,6,15),'A':(10,6,15),'L':(11,8,28),'B':(12,8,28)}
sections={}; current=None
for line in text.splitlines():
    m=re.match(r'## (\d+)\.',line)
    if m: current=int(m[1]); sections[current]=[]
    elif current is not None: sections[current].append(line)
def labels(cell): return re.findall(r'D\d+|M\d+|drop',cell)
tables={}
for num,name in zip(range(2,6),sources):
    rows=[]
    for line in sections[num]:
        if not line.startswith('| '): continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        child=re.search(r'\(([^()]*)\)',cells[1]) if len(cells)>2 else None
        if child and re.fullmatch(r'[0123cd+,\-\s]+',child[1]):
            rows.append({'ops':labels(cells[0]),'child':tup(child[1]),'state_text':cells[2],'proof_text':cells[3]})
    tables[name]=rows
claimed_profiles={}; family=None
for line in sections[6]:
    m=re.match(r'### (\w+) profiles',line)
    if m: family=m[1]; claimed_profiles[family]=[]
    elif line.startswith('### '): family=None
    elif family and line.startswith('| '):
        cells=[x.strip().strip('`') for x in line.strip('|').split('|')]
        if not labels(cells[0]): continue
        m=re.fullmatch(r'([cd])=(\d+)',cells[3]); assert m
        claimed_profiles[family].append({'ops':labels(cells[0]),'u':cells[1],'q':int(cells[2]),'periodic_start':int(m[2]),'parameter':m[1],'exponent':int(cells[4]),'r':int(cells[5]),'v':cells[6],'state':int(cells[7])})

observed={}; raw={}; total=[0,0,0]; transient_records=[]
for family,p in sources.items():
    lower,parity,var=domains[family]
    moves=layer(p,lower); raw[family]=moves
    groups=defaultdict(list)
    for op,q in moves.items(): groups[q].append(op)
    rows=tables[family]
    listed=[op for row in rows for op in row['ops']]
    assert len(listed)==len(set(listed)) and set(listed)==set(moves)
    assert len(rows)==len(groups)==len(claimed_profiles[family])
    records=[]
    for row,claim in zip(rows,claimed_profiles[family]):
        q=row['child']; assert set(groups[q])==set(row['ops'])
        assert all(moves[op]==q for op in row['ops'])
        pr=profile(q,lower,var)
        for key,value in claim.items():
            assert (row['ops'] if key=='ops' else pr[key])==value,(family,key,pr,value)
        if pr['exceptions']:
            m=re.fullmatch(r'(\d+) at c=(\d+); (\d+) at c>=(\d+)',row['state_text']); assert m
            assert len(pr['exceptions'])==1
            ex=pr['exceptions'][0]
            assert (ex['final_state'],ex['parameter'],pr['state'],pr['periodic_start'])==tuple(map(int,m.groups()))
            transient_records.append({'family':family,'ops':row['ops'],'profile':pr})
        else: assert pr['state']==int(row['state_text'])
        records.append({'operations':row['ops'],'child':show(q,var),'profile':pr,'P':pr['state'] in P and all(z['final_state'] in P for z in pr['exceptions']),'proof_text':row['proof_text']})
    comparisons=[collision(a['child'],b['child'],lower,parity,var) for a,b in itertools.combinations(rows,2)]
    assert all(c['empty'] for c in comparisons)
    counts=(len(moves),len(rows),len(comparisons)); assert counts==expected[family]
    total=[a+b for a,b in zip(total,counts)]
    observed[family]={'source':show(p,var),'domain':{'lower':lower,'parity':parity,'parameter':var},'raw_count':counts[0],'distinct_count':counts[1],'pair_count':counts[2],'rows':records,'collisions':comparisons}
assert total==[42,28,86]
assert len(transient_records)==1
ex=transient_records[0]
assert ex['family']=='A' and ex['ops']==['D6']
assert ex['profile']['EE_state_orbit']==[6,11]
assert ex['profile']['exceptions']==[{'parameter':2,'exponent':1,'run_state':6,'final_state':5}]

def domain_check(label,parameter,source_lower,source_parity,target_lower,target_parity):
    min_value=minimum(parameter,source_lower)
    parity=(parameter[0]*source_parity+parameter[1])%2
    assert min_value>=target_lower and parity==target_parity
    return {'label':label,'parameter':expr(parameter),'minimum':min_value,'parity':parity,'required_minimum':target_lower,'required_parity':target_parity}
domain_records=[
    domain_check('R M56: Old J(d+2)',(1,2),3,1,1,1),
    domain_check('R drop: Old J(d)',(1,0),3,1,1,1),
    domain_check('A D6 reply: F4(c-1)',(1,-1),2,0,1,1),
    domain_check('A D7: F4(c)',(1,0),2,0,1,0),
    domain_check('A zero merge reply: F3(c)',(1,0),2,0,1,0),
    domain_check('A M67: hook k=4,t=c+2',(1,2),2,0,1,0),
    domain_check('A drop: hook k=4,t=c',(1,0),2,0,1,0),
    domain_check('L D2 reply: F4(d)',(1,0),3,1,1,1),
    domain_check('L D6 reply: new A(d-1)',(1,-1),3,1,2,0),
    domain_check('L D7 reply: Old N(d)',(1,0),3,1,3,1),
    domain_check('L zero merges: C terminal two(d)',(1,0),3,1,3,1),
    domain_check('L M67 and B M78 reply: Old L(d+2)',(1,2),3,1,1,1),
    domain_check('L drop and B drop reply: Old L(d)',(1,0),3,1,1,1),
    domain_check('B D1 reply: bare(d,2)',(1,0),3,1,3,1),
]

U=tup('1,1,1,0,0,0,d,1,1'); Z=tup('1,1,0,0,0,0,d,1,1')
edge_specs=[
    ('A D6 reply',raw['A']['D6'],'D7',tup('1,0,0,0,0,c-1,1'),2,'c','F4(c-1)=1'),
    ('A zero merge reply',raw['A']['M12'],'D6',tup('1,0,0,0,c,1'),2,'c','F3(c)=1'),
    ('L D2 reply',raw['L']['D2'],'D7',tup('1,0,0,0,0,d,1'),3,'d','F4(d)=1'),
    ('L D6 reply',raw['L']['D6'],'D2',tup('1,0,0,0,0,d-1,2'),3,'d','A(d-1)=1'),
    ('L D7 reply',raw['L']['D7'],'D7',tup('1,1,0,0,0,d,0'),3,'d','Old N(d)=1'),
    ('B D1 reply',raw['B']['D1'],'D1',tup('d,2'),3,'d','bare(d,2)=2'),
    ('B M78 reply',raw['B']['M78'],'M23',tup('1,1,0,0,0,d+2'),3,'d','Old L(d+2)=2'),
    ('B drop reply',raw['B']['drop'],'M23',tup('1,1,0,0,0,d'),3,'d','Old L(d)=2'),
    ('R secondary consequence',tup('2,0,0,0,d,1,1'),'M67',sources['R'],3,'d','R(d)=2'),
    ('Z decisive edge',Z,'M89',sources['B'],3,'d','B(d)=2'),
    ('U local D3 source',U,'D3',Z,3,'d','only identifies the child Z'),
    ('O local D6 source',tup('1,1,1,0,0,1,d,1,1'),'D6',U,3,'d','only identifies the child U'),
]
edges=[]
for label,start,op,target,lower,var,contract in edge_specs:
    assert layer(start,lower)[op]==target
    edges.append({'label':label,'source':show(start,var),'operation':op,'target':show(target,var),'contract':contract,'whole_domain_legal':True})
assert layer(tup('1,0,0,0,0,1,2'),2)['D7']==tup('1,0,0,0,0,1,1')

# A coverage checker for the stated proof, not an SG-value algorithm.
# Each raw operation belongs to one distinct row. Every row receives
# a proved exact contract or a single-step exclusion above.
coverage={
    'R': [('D1',0,None),('D5',0,None),('D6',0,None),('M12',0,None),('M56',1,'Old J(d+2)'),('drop',1,'Old J(d)')],
    'A': [('D1',0,None),('D6','not 1','A D6 reply'),('D7',2,'F4(c)'),('M12','not 1','A zero merge reply'),('M67',3,'Hook(k=4,c+2)'),('drop',3,'Hook(k=4,c)')],
    'L': [('D1',0,None),('D2','not 1','L D2 reply'),('D6','not 1','L D6 reply'),('D7','not 1','L D7 reply'),('M12',2,'new R(d)'),('M23',2,'C terminal two(d)'),('M67',2,'Old L(d+2)'),('drop',2,'Old L(d)')],
    'B': [('D1','not 2','B D1 reply'),('D2',0,None),('D7',0,None),('D8',0,None),('M12',0,None),('M23',1,'new L(d)'),('M78','not 2','B M78 reply'),('drop','not 2','B drop reply')],
}
deductions={'R':2,'A':1,'L':1,'B':2}
for family,items in coverage.items():
    assert len(items)==len(tables[family])
    assert {raw[family][op] for op,value,proof in items}=={r['child'] for r in tables[family]}
    target=deductions[family]
    for op,value,proof in items:
        if value==0:
            lower,parity,var=domains[family]
            pr=profile(raw[family][op],lower,var)
            assert pr['state'] in P and all(e['final_state'] in P for e in pr['exceptions'])
        else: assert proof
        assert value!=target
    for required in range(target):
        assert any(value==required for op,value,proof in items)

result={
    'basis':{'draft_sha256':SHA,'commit':PIN,'author_code_read':False,'author_observations_read':False,'SG_evaluator':False,'recursive_game_tree':False,'parameter_sweep':False,'old_checker_execution':False},
    'source_records':source_records,
    'dfa':{'transitions':T,'accepting':sorted(P)},
    'counts':{'raw_operations':42,'distinct_rows':28,'pairwise_affine_equation_checks':86,'periodic_profiles':28,'transient_exception_records':1,'literal_reply_and_identification_edges':12,'explicit_domain_checks':len(domain_records)},
    'tables':observed,'transient':transient_records,
    'domain_checks':domain_records,'edges':edges,
    'complete_proof_coverage':coverage,'deduced_values':deductions,
    'scope':{'Z_avoids_two':True,'secondary_R_source_avoids_two':True,'U_avoids_two_proved':False,'O_remaining_obligations_removed':0,'no_new_induction':True},
    'verdict':'All reconstructed obligations agree with the frozen four-zero manuscript; only the stated four families and two source exclusions are accepted.'
}
OUT.mkdir(parents=True,exist_ok=True)
out=OUT/'four_zero_review.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'counts':result['counts'],'transient':transient_records,'deduced_values':deductions,'scope':result['scope'],'observations_sha256':digest(out.read_bytes())},ensure_ascii=False,indent=2))

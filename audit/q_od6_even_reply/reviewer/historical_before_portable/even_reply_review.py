#!/usr/bin/env python3
"""Independent exact review of the even K family and two O exclusions.
Only affine one-layer moves, finite DFA identities, exact equations,
literal 0/1/2 witnesses and proof-contract coverage are checked.
No author code, SG evaluator, recursive game tree, parameter sweep,
old checker/certificate, repository import or CI is used.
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

DEFAULT=Path('/workspace/scratch/41e6a1a96562')
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo',type=Path,default=DEFAULT/'open-math-research')
parser.add_argument('--manuscript',type=Path,default=DEFAULT/'draft_od6_even/CRIM4_Q_O_EVEN_GAP_REPLY.md')
parser.add_argument('--companion',type=Path,default=DEFAULT/'draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md')
parser.add_argument('--output-dir',type=Path,default=DEFAULT/'reviewer_od6')
args=parser.parse_args()
REPO=args.repo;DRAFT=args.manuscript;COMPANION=args.companion;OUT=args.output_dir
PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
EXPECTED='c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15'
COMPANION_HASH='55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.run(['git',*a],cwd=REPO,check=True,capture_output=True).stdout
assert git('rev-parse','HEAD').decode().strip()==PIN
assert sha(DRAFT.read_bytes())==EXPECTED
assert sha(COMPANION.read_bytes())==COMPANION_HASH
text=DRAFT.read_text();assert COMPANION_HASH in text
source_records=[]
for path,expected in re.findall(r'\| `(research/[^`]+)` \| `([0-9a-f]{64})` \|',text):
    b=(REPO/path).read_bytes();assert b==git('show',f'{PIN}:{path}') and sha(b)==expected
    source_records.append({'path':path,'sha256':expected,'pinned_bytes_equal':True})
assert len(source_records)==9
frontier_sources=[]
for path in ['research/CRIM4_Q_D4_O_D3_REPLY.md','research/CRIM4_Q_D4_O_TWO_REDUCTION.md','audit/CRIM4_Q_O_D3_RECOVERY_REVIEW.md']:
    b=(REPO/path).read_bytes();assert b==git('show',f'{PIN}:{path}')
    frontier_sources.append({'path':path,'sha256':sha(b),'pinned_bytes_equal':True})
acceptance=(REPO/'audit/CRIM4_Q_O_D3_RECOVERY_REVIEW.md').read_text()
assert 'The positive supports and actual fixed endpoints stated inside the' in acceptance
assert 'manuscripts are included in acceptance, on their exact stated domains.' in acceptance

nodes={}
for node in ast.parse((REPO/'research/crim4_family_automaton_check.py').read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name):nodes[target.id]=node.value
T=ast.literal_eval(nodes['TRANSITIONS']);n=nodes['ACCEPTING']
assert isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='frozenset'
Pset=frozenset(ast.literal_eval(n.args[0]));assert Pset=={0,1,2,4,10,14,16}
def delta(q,w):
    for ch in w:
        assert ch in 'EN';q=T[q][0 if ch=='E' else 1]
    return q
def co(s):
    s=re.sub(r'\s+','',s)
    if re.fullmatch(r'-?\d+',s):return (0,int(s))
    m=re.fullmatch(r'[cd]([+-]\d+)?',s);assert m,s
    return (1,int(m[1] or 0))
def tup(s):return tuple(co(x) for x in s.strip('()').split(','))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def fmt(a,var='c'):
    k,b=a
    if not k:return str(b)
    h=var if k==1 else '-'+var if k==-1 else str(k)+'*'+var
    return h+('+'+str(b) if b>0 else str(b) if b<0 else '')
def show(p,var='c'):return '('+','.join(fmt(x,var) for x in p)+')'
def minimum(a,lower=4):
    assert a[0]>=0;return a[0]*lower+a[1]
def trim(p):
    p=tuple(p)
    while p and p[0]==(0,0):p=p[1:]
    return p
def layer(p,lower=4):
    assert p and minimum(p[0],lower)>0 and all(minimum(a,lower)>=0 for a in p)
    out={}
    for i,a in enumerate(p):
        if a==(0,0):continue
        assert minimum(a,lower)>0
        q=list(p);q[i]=sub(a,(0,1));out[f'D{i+1}']=trim(q)
    for i in range(len(p)-1):out[f'M{i+1}{i+2}']=p[:i]+(add(p[i],p[i+1]),)+p[i+2:]
    out['drop']=p[:-1];return out
def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)
def profile(p):
    idx=[i for i,(a,b) in enumerate(p) if a]
    if not idx:
        w=word(p);return {'constant_word':w,'s':delta(0,w)}
    assert len(idx)==1;i=idx[0];a,b=p[i];assert a==1 and 4+b>=3
    u=word(p[:i]);v='N'+word(p[i+1:]);q=delta(0,u);r=delta(q,'E'*(4+b))
    assert delta(r,'EE')==r
    return {'u':u,'q':q,'exponent':4+b,'r':r,'EE_state':delta(r,'EE'),'v':v,'s':delta(r,v),'domain':'c=4+2n, n integer>=0'}
def collision(a,b):
    out={'left':show(a),'right':show(b)}
    if len(a)!=len(b):return {**out,'reason':'different lengths','empty':True}
    eq=[sub(x,y) for x,y in zip(a,b)];out['equations_equal_zero']=[fmt(x) for x in eq]
    for k,v in eq:
        if k==0 and v:return {**out,'reason':f'contradiction {v}=0','empty':True}
    active=[(k,v) for k,v in eq if k]
    if not active:return {**out,'reason':'identical affine tuples','empty':False}
    c=-Fraction(active[0][1],active[0][0]);out['candidate_c']=str(c)
    if any(k*c+v for k,v in eq):return {**out,'reason':'inconsistent equations','empty':True}
    inside=c.denominator==1 and c>=4 and c.numerator%2==0
    return {**out,'reason':'candidate in domain' if inside else 'candidate outside domain','empty':not inside}
def labels(s):return re.findall(r'D\d+|M\d+|drop',s,re.I)
def parse_child(s):
    m=re.search(r'\(([^()]*,[^()]*)\)',s);assert m,s
    return tup(m[1])
sources={'E':tup('1,0,1,0,0,0,c'),'T':tup('2,1,0,c'),'F':tup('2,0,0,c,0'),'J':tup('2,1,0,0,c,1'),'N':tup('1,2,0,0,0,c,0'),'M':tup('1,2,0,0,0,c,1'),'K':tup('1,1,1,0,0,0,c,1')}
expected={'E':(10,6,15),'T':(7,6,15),'F':(7,4,6),'J':(10,8,28),'N':(10,6,15),'M':(11,8,28),'K':(13,10,45)}
tables={};family=None;main_section=None
for line in text.splitlines():
    m=re.match(r'## (\d+)\.',line)
    if m:
        main_section=int(m[1]);family={'4':'J','6':'K'}.get(m[1])
        if family:tables[family]=[]
    m=re.match(r'### (2\.1|2\.2|2\.3|5\.1|5\.2) ',line)
    if m:family={'2.1':'E','2.2':'T','2.3':'F','5.1':'N','5.2':'M'}[m[1]];tables[family]=[]
    if family and main_section in (2,4,5,6) and line.startswith('| '):
        cells=[x.strip() for x in line.strip('|').split('|')]
        if labels(cells[0]) and re.search(r'\([^()]*,[^()]*\)',cells[1]):
            ops=[x.lower() if x.lower()=='drop' else x.upper() for x in labels(cells[0])]
            tables[family].append({'ops':ops,'child':parse_child(cells[1]),'reason':cells[2]})
claims={};family=None;inside=False;zero_claims=[]
for line in text.splitlines():
    if line.startswith('## 8.'):inside=True
    if not inside:continue
    m=re.match(r'### ([ETFJNMK]) profiles',line)
    if m:family=m[1];claims[family]=[]
    elif line.startswith('### Zero witnesses'):family='zero'
    elif line.startswith('### '):family=None
    elif family and line.startswith('| '):
        c=[x.strip().strip('`') for x in line.strip('|').split('|')]
        if family=='zero':
            if len(c)==8 and re.search(r'\([^()]*,[^()]*\)',c[1]):
                zero_claims.append({'name':c[0],'child':parse_child(c[1]),'u':c[2],'q':int(c[3]),'exponent':int(c[4]),'r':int(c[5]),'v':c[6],'s':int(c[7])})
        elif labels(c[0]):
            if '(fixed)' in c[1]:
                claims[family].append({'ops':labels(c[0]),'constant_word':re.search('[EN]+',c[1])[0],'s':int(c[6])})
            else:claims[family].append({'ops':labels(c[0]),'u':c[1],'q':int(c[2]),'exponent':int(c[3]),'r':int(c[4]),'v':c[5],'s':int(c[6])})
observed={};raw={};totals=[0,0,0];variable=constant=0
for family,source in sources.items():
    moves=layer(source);raw[family]=moves;groups=defaultdict(list)
    for op,p in moves.items():groups[p].append(op)
    rows=tables[family];ops=[op for r in rows for op in r['ops']]
    assert len(ops)==len(set(ops)) and set(ops)==set(moves)
    assert len(rows)==len(groups)==len(claims[family])
    records=[]
    for row,claim in zip(rows,claims[family]):
        p=row['child'];assert set(groups[p])==set(row['ops']) and all(moves[op]==p for op in row['ops'])
        pr=profile(p)
        for key,value in claim.items():assert (row['ops'] if key=='ops' else pr[key])==value,(family,key,pr,value)
        variable+=int('u' in pr);constant+=int('constant_word' in pr)
        records.append({'operations':row['ops'],'child':show(p),'profile':pr,'P':pr['s'] in Pset,'reason':row['reason']})
    pairs=[collision(a['child'],b['child']) for a,b in itertools.combinations(rows,2)]
    assert all(p['empty'] for p in pairs)
    count=(len(moves),len(rows),len(pairs));assert count==expected[family]
    totals=[a+b for a,b in zip(totals,count)]
    observed[family]={'source':show(source),'raw_count':count[0],'distinct_count':count[1],'pair_count':count[2],'rows':records,'collisions':pairs}
assert totals==[68,48,152] and (variable,constant)==(46,2)

# Four lower bounds: 12 actual single moves to exact 0/1/2 contracts.
bound_specs=[
    ('AJ',tup('2,1,0,0,c+1'),[('D5',tup('2,1,0,0,c'),0,'DFA'),('D1',tup('1,1,0,0,c+1'),1,'C-row odd'),('M12',tup('3,0,0,c+1'),2,'Three-two-zero row odd')]),
    ('AN',tup('1,1,0,0,0,c,0'),[('M12',tup('2,0,0,0,c,0'),0,'DFA'),('D2',tup('1,0,0,0,0,c,0'),1,'R4 even'),('D1',tup('1,0,0,0,c,0'),2,'R3 even')]),
    ('BN',tup('1,2,0,0,0,c'),[('D6',tup('1,2,0,0,0,c-1'),0,'DFA'),('D2',tup('1,1,0,0,0,c'),1,'Even short L'),('D1',tup('2,0,0,0,c'),2,'Even short R')]),
    ('AK',tup('1,1,1,0,0,0,c+1'),[('D7',tup('1,1,1,0,0,0,c'),0,'DFA'),('M12',tup('2,1,0,0,0,c+1'),1,'Short V odd'),('D1',tup('1,1,0,0,0,c+1'),2,'Old L odd')]),
]
bounds=[];zero_profiles=[]
assert len(zero_claims)==4
for (name,source,witnesses),claim in zip(bound_specs,zero_claims):
    records=[]
    for op,target,value,contract in witnesses:
        assert layer(source)[op]==target
        if value==0:
            pr=profile(target);assert pr['s'] in Pset and claim['child']==target
            for key in ['u','q','exponent','r','v','s']:assert pr[key]==claim[key]
            zero_profiles.append({'bound':name,'target':show(target),'profile':pr})
        records.append({'operation':op,'target':show(target),'exact_value':value,'contract':contract})
    assert {x['exact_value'] for x in records}=={0,1,2}
    bounds.append({'name':name,'source':show(source),'witnesses':records,'conclusion':'G>=3, hence G!=2'})
assert bound_specs[0][1]==raw['J']['M56']
assert bound_specs[1][1]==raw['N']['D2']
assert bound_specs[2][1]==raw['N']['M67']
assert bound_specs[3][1]==raw['K']['M78']

reply_specs=[
    ('E D7',raw['E']['D7'],'M12',tup('1,1,0,0,0,c-1'),2,'Old L odd c-1>=3'),
    ('J D1',raw['J']['D1'],'drop',tup('1,1,0,0,c'),2,'C-row even'),
    ('J D2',raw['J']['D2'],'drop',tup('2,0,0,0,c'),2,'Even short R'),
    ('J M12',raw['J']['M12'],'M45',tup('3,0,0,c+1'),2,'Three-two-zero row odd c+1>=5'),
    ('J zero merges',raw['J']['M23'],'drop',sources['T'],2,'new T'),
    ('N D6',raw['N']['D6'],'D1',tup('2,0,0,0,c-1,0'),2,'Old rectangle K odd c-1>=3'),
    ('N zero merges',raw['N']['M23'],'D1',sources['F'],2,'new F'),
    ('M D1',raw['M']['D1'],'D1',tup('1,0,0,0,c,1'),1,'F3 even'),
    ('M M12',raw['M']['M12'],'D6',tup('3,0,0,0,c,0'),1,'C1 even'),
    ('M zero merges',raw['M']['M23'],'D1',tup('2,0,0,c,1'),1,'EvenL, even c>=4 exactly'),
    ('M drop',raw['M']['drop'],'D2',tup('1,1,0,0,0,c'),1,'Even short L'),
    ('K D2',raw['K']['D2'],'drop',sources['E'],2,'new E'),
    ('K D3',raw['K']['D3'],'D1',tup('1,0,0,0,0,c,1'),2,'F4 even'),
    ('K D7',raw['K']['D7'],'M23',tup('1,2,0,0,0,c-1,1'),2,'C2 odd c-1>=3'),
    ('K D8',raw['K']['D8'],'M23',sources['N'],2,'new N'),
    ('K M12',raw['K']['M12'],'drop',tup('2,1,0,0,0,c'),2,'Short V even c>=2'),
    ('K zero merges',raw['K']['M34'],'M12',sources['J'],2,'new J'),
]
replies=[]
for label,source,op,target,value,contract in reply_specs:
    assert layer(source)[op]==target
    replies.append({'label':label,'source':show(source),'operation':op,'target':show(target),'target_value':value,'contract':contract,'whole_even_c_ge4_domain':True})
assert len(replies)==17

# Check completeness of the mathematical coverage using contract values
# or one-step exclusions; do not compute a game value function.
coverage={
    'E':[('D1',0),('D3',0),('D7','not 2'),('M12',1),('M34',0),('drop',0)],
    'T':[('D1',1),('D2',0),('D4',1),('M12',0),('M23',0),('drop',0)],
    'F':[('D1',1),('D4',0),('M12',0),('M45',0)],
    'J':[('D1','not 2'),('D2','not 2'),('D5',1),('D6',1),('M12','not 2'),('M23','not 2'),('M56','>=3'),('drop',0)],
    'N':[('D1',0),('D2','>=3'),('D6','not 2'),('M12',1),('M23','not 2'),('M67','>=3')],
    'M':[('D1','not 1'),('D2',0),('D6',2),('D7',2),('M12','not 1'),('M23','not 1'),('M67',0),('drop','not 1')],
    'K':[('D1',0),('D2','not 2'),('D3','not 2'),('D7','not 2'),('D8','not 2'),('M12','not 2'),('M23',1),('M34','not 2'),('M78','>=3'),('drop',0)],
}
targets={'E':2,'T':2,'F':2,'J':2,'N':2,'M':1,'K':2}
for name,rows in coverage.items():
    assert len(rows)==len(tables[name])
    assert {raw[name][op] for op,value in rows}=={r['child'] for r in tables[name]}
    for op,value in rows:
        assert value!=targets[name]
        if value==0:assert profile(raw[name][op])['s'] in Pset
    assert set(range(targets[name])).issubset({value for op,value in rows if isinstance(value,int)})

def domain(label,shift,required_lower,parity):
    minimum_parameter=4+shift;assert minimum_parameter>=required_lower and minimum_parameter%2==parity
    return {'contract':label,'parameter':fmt((1,shift)),'minimum':minimum_parameter,'required_lower':required_lower,'parity':'odd' if parity else 'even'}
domains=[
    domain('Hooks k=3,5',0,1,0),domain('N/M/C rows even',0,1,0),domain('C-row odd',1,1,1),domain('R2',0,1,0),
    domain('Old T',-1,3,1),domain('F3/F4/R3/R4',0,1,0),domain('Old L',-1,1,1),domain('Old L',1,1,1),
    domain('Old rectangle K',-1,3,1),domain('Even short R/L',0,2,0),domain('Short V even',0,2,0),domain('Short V odd',1,3,1),
    domain('Wj',-1,3,1),domain('Ej',0,2,0),domain('Three-two-zero row',1,1,1),domain('EvenL',0,4,0),
    domain('C1 even',0,2,0),domain('C1 original parameter d=c+1',1,3,1),domain('C2 odd',-1,1,1),
]

# Four source/reply identifications use a distinct odd parameter d.
O=tup('1,1,1,0,0,1,d,1,1');U=tup('1,1,1,0,0,0,d,1,1');V=tup('1,1,1,0,0,1,d+1,1');Kdp1=tup('1,1,1,0,0,0,d+1,1')
frontier_edges=[]
for label,source,op,target in [('O local D6',O,'D6',U),('U reply',U,'M78',Kdp1),('O local M78',O,'M78',V),('V78 reply',V,'D6',Kdp1)]:
    assert layer(source,lower=3)[op]==target
    frontier_edges.append({'label':label,'source':show(source,'d'),'operation':op,'target':show(target,'d'),'domain':'odd d>=3','target_even_parameter_when_K':'d+1>=4'})
assert tuple((a,a+b) for a,b in sources['K'])==Kdp1
# The minimum endpoint is a literal symbolic substitution, not a sweep.
def at(p,x):return tuple((0,a*x+b) for a,b in p)
assert layer(at(U,3))['M78']==at(sources['K'],4)
assert layer(at(V,3))['D6']==at(sources['K'],4)
before=['D2','D6','D8','M12','M23','M67','M78','M89'];closed=['D6','M78'];after=[x for x in before if x not in closed]
assert after==['D2','D8','M12','M23','M67','M89']
old_frontier=(REPO/'research/CRIM4_Q_D4_O_D3_REPLY.md').read_text()
assert '**D2, D6, D8, M12, M23, M67, M78, M89.**' in old_frontier
assert 'thirteen of eighteen exclusions for odd' in old_frontier and 'twelve of eighteen at d=3' in old_frontier
central=tup('1,1,1,0,0,1,d-1,1,1');previous=tup('1,1,1,0,0,1,d-2,1,1')
assert layer(central,lower=3)['D7']==previous
frontier={'before_noncentral':before,'newly_closed':closed,'after_noncentral':after,'arbitrary_d_pointwise_central_condition_remains':True,'d3_central_target':'actual accepted O1=2','larger_d_central_reply':'requires already proved O_(d-2)=2','original_parent_closed_rows_odd_ge5':'13/18 unchanged','original_parent_closed_rows_d3':'12/18 unchanged','O_equals_two_proved':False,'original_D4_proved':False,'general_Q_proved':False}

result={'basis':{'commit':PIN,'manuscript_sha256':EXPECTED,'companion_sha256':COMPANION_HASH,'companion_prior_independent_review':'REVIEW.md for frozen 55cd... manuscript','other_new_obstruction_manuscripts_used':False,'author_code_read':False,'author_observations_read':False,'SG_evaluator':False,'recursive_game_tree':False,'parameter_sweep':False,'old_checker_execution':False},'sources':source_records,'frontier_source_records':frontier_sources,'counts':{'complete_tables':7,'raw_operations':68,'distinct_rows':48,'affine_pair_comparisons':152,'table_variable_EE_profiles':46,'table_fixed_words':2,'lower_bound_zero_profiles':4,'lower_bound_witness_edges':12,'ordinary_reply_edges':17,'frontier_edges':4,'explicit_domain_checks':len(domains)},'dfa':{'transitions':T,'accepting':sorted(Pset)},'tables':observed,'lower_bounds':bounds,'lower_bound_zero_profiles':zero_profiles,'literal_replies':replies,'complete_proof_coverage':coverage,'deduced_exact_values':targets,'domains':domains,'frontier_edges':frontier_edges,'frontier':frontier,'verdict':'Approve even K(c)=2 for c>=4 and the two genuine local O exclusions D6 and M78; six noncentral O exclusions and the separately qualified central condition remain.'}
OUT.mkdir(parents=True,exist_ok=True)
out=OUT/'even_reply_review.json';out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'counts':result['counts'],'deduced_exact_values':targets,'frontier':frontier,'observations_sha256':sha(out.read_bytes())},ensure_ascii=False,indent=2))

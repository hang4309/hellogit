#!/usr/bin/env python3
"""Independent symbolic audit of the T/Y first-decrement obstruction.

One-layer affine rules, finite DFA identities, exact collisions, fixed and
symbolic conjugation, OAE definitions, domains, and proof coverage only.
No author code/data, SG solver, recursive game tree, parameter sweep,
repository code execution, old checker, or CI is used.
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
parser.add_argument('--manuscript',type=Path,default=ROOT/'draft_od6_second/CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md')
parser.add_argument('--output-dir',type=Path,default=ROOT/'reviewer_od6')
args=parser.parse_args()
REPO=args.repo
OUT=args.output_dir
PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
DRAFT=args.manuscript
EXPECTED='c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.run(['git',*args],cwd=REPO,check=True,capture_output=True).stdout
assert git('rev-parse','HEAD').decode().strip()==PIN
assert sha(DRAFT.read_bytes())==EXPECTED
text=DRAFT.read_text();source_records=[]
for path,expected in re.findall(r'\| `(research/[^`]+)` \| `([0-9a-f]{64})` \|',text):
    b=(REPO/path).read_bytes();assert b==git('show',f'{PIN}:{path}') and sha(b)==expected
    source_records.append({'path':path,'sha256':expected,'pinned_bytes_equal':True})
assert len(source_records)==7
nodes={}
for node in ast.parse((REPO/'research/crim4_family_automaton_check.py').read_text()).body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name):nodes[target.id]=node.value
T=ast.literal_eval(nodes['TRANSITIONS']);a=nodes['ACCEPTING']
assert isinstance(a,ast.Call) and isinstance(a.func,ast.Name) and a.func.id=='frozenset'
Pset=frozenset(ast.literal_eval(a.args[0]));assert Pset=={0,1,2,4,10,14,16}
def delta(q,w):
    for ch in w:
        assert ch in 'EN';q=T[q][0 if ch=='E' else 1]
    return q
def co(s):
    s=s.strip()
    if re.fullmatch(r'-?\d+',s):return (0,int(s))
    m=re.fullmatch(r'[dc]([+-]\d+)?',s);assert m
    return (1,int(m[1] or 0))
def tup(s):return tuple(co(x) for x in s.strip('()').split(','))
Z=(0,0);ONE=(0,1)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def fmt(a):
    k,b=a
    if not k:return str(b)
    h='d' if k==1 else '-d' if k==-1 else str(k)+'*d'
    return h+('+'+str(b) if b>0 else str(b) if b<0 else '')
def show(p):return '('+','.join(fmt(x) for x in p)+')'
def minimum(a,lower=3):
    assert a[0]>=0;return a[0]*lower+a[1]
def trim(p):
    p=tuple(p)
    while p and p[0]==Z:p=p[1:]
    return p
def layer(p,lower=3):
    assert p and minimum(p[0],lower)>0 and all(minimum(a,lower)>=0 for a in p)
    out={}
    for i,a in enumerate(p):
        if a==Z:continue
        assert minimum(a,lower)>0
        q=list(p);q[i]=sub(a,ONE);out[f'D{i+1}']=trim(q)
    for i in range(len(p)-1):out[f'M{i+1}{i+2}']=p[:i]+(add(p[i],p[i+1]),)+p[i+2:]
    out['drop']=p[:-1];return out
def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)
def profile(p):
    idx=[i for i,(a,b) in enumerate(p) if a]
    if not idx:
        w=word(p);return {'constant_word':w,'s':delta(0,w)}
    assert len(idx)==1;i=idx[0];a,b=p[i];assert a==1 and 3+b>=0
    u=word(p[:i]);v='N'+word(p[i+1:]);q=delta(0,u);r=delta(q,'E'*(3+b))
    assert delta(r,'EE')==r,(show(p),r,delta(r,'EE'))
    return {'u':u,'q':q,'exponent':3+b,'r':r,'EE_state':delta(r,'EE'),'v':v,'s':delta(r,v),'domain':'d=3+2m, m integer>=0'}
def collision(a,b):
    out={'left':show(a),'right':show(b)}
    if len(a)!=len(b):return {**out,'reason':'different lengths','empty':True}
    eq=[sub(x,y) for x,y in zip(a,b)];out['equations_equal_zero']=[fmt(x) for x in eq]
    for k,v in eq:
        if k==0 and v:return {**out,'reason':f'contradiction {v}=0','empty':True}
    active=[(k,v) for k,v in eq if k]
    if not active:return {**out,'reason':'identical affine tuples','empty':False}
    d=-Fraction(active[0][1],active[0][0]);out['candidate_d']=str(d)
    if any(k*d+v for k,v in eq):return {**out,'reason':'inconsistent equations','empty':True}
    inside=d.denominator==1 and d>=3 and d.numerator%2==1
    return {**out,'reason':'candidate in domain' if inside else 'candidate outside domain','empty':not inside}
def D(k,c):
    assert k in (0,1,2,3,4)
    return (ONE,)+(Z,)*k+(c,Z,Z)
def R(k,c):
    assert k in (1,2,3,4)
    return (ONE,)+(Z,)*k+(c,Z)
def expected_D_rows(k,c):
    assert k in (1,2,3,4)
    return [(['D1'],(c,Z,Z)),([f'D{k+2}'],D(k,sub(c,ONE))),([f'M{i}{i+1}' for i in range(1,k+2)],D(k-1,c)),([f'M{k+2}{k+3}',f'M{k+3}{k+4}','drop'],R(k,c))]
d=(1,0); dp1=(1,1);dm1=(1,-1);two=(0,2)
specs={
    'H_even_ge4':((dp1,Z,Z),[(['D1'],(d,Z,Z)),(['M12','M23','drop'],(dp1,Z))]),
    'D1_odd':(D(1,d),expected_D_rows(1,d)),
    'D2_actual2':(D(2,two),expected_D_rows(2,two)),
    'D2_odd':(D(2,d),expected_D_rows(2,d)),
    'D2_even_ge4':(D(2,dp1),expected_D_rows(2,dp1)),
    'D3_odd':(D(3,d),expected_D_rows(3,d)),
    'D4_actual2':(D(4,two),expected_D_rows(4,two)),
    'D4_odd':(D(4,d),expected_D_rows(4,d)),
    'D4_even_ge4':(D(4,dp1),expected_D_rows(4,dp1)),
    'A3_even_ge2':(tup('1,0,0,0,d-1,1,0'),[
        (['D1'],tup('d-1,1,0')),(['D5'],tup('1,0,0,0,d-2,1,0')),
        (['D6'],D(3,dm1)),(['M12','M23','M34','M45'],tup('1,0,0,d-1,1,0')),
        (['M56'],R(3,d)),(['M67','drop'],tup('1,0,0,0,d-1,1'))]),
    'T_odd':(tup('1,1,0,0,0,d,1,0'),[
        (['D1'],tup('1,0,0,0,d,1,0')),(['D2'],tup('1,0,0,0,0,d,1,0')),
        (['D6'],tup('1,1,0,0,0,d-1,1,0')),(['D7'],tup('1,1,0,0,0,d,0,0')),
        (['M12'],tup('2,0,0,0,d,1,0')),(['M23','M34','M45','M56'],tup('1,1,0,0,d,1,0')),
        (['M67'],tup('1,1,0,0,0,d+1,0')),(['M78','drop'],tup('1,1,0,0,0,d,1'))]),
}
sections={};current=None
for line in text.splitlines():
    m=re.match(r'## (\d+)\.',line)
    if m:current=int(m[1]);sections[current]=[]
    elif current is not None:sections[current].append(line)
claims={};family=None
def labels(s):return re.findall(r'D\d+|M\d+|drop',s)
for line in sections[8]:
    m=re.match(r'### (\w+) profiles',line)
    if m:family=m[1];claims[family]=[]
    elif line.startswith('### '):family=None
    elif family and line.startswith('| '):
        c=[x.strip().strip('`') for x in line.strip('|').split('|')]
        if not labels(c[0]):continue
        if c[1].startswith('constant'):
            claims[family].append({'ops':labels(c[0]),'constant_word':re.search('[EN]+',c[1])[0],'s':int(c[6])})
        else:
            claims[family].append({'ops':labels(c[0]),'u':'' if c[1]=='empty' else c[1],'q':int(c[2]),'exponent':int(c[3]),'r':int(c[4]),'v':c[5],'s':int(c[6])})
assert set(claims)==set(specs)
observed={};raw={};totals=[0,0,0];variable_profiles=constant_profiles=0
for name,(source,rows) in specs.items():
    moves=layer(source);raw[name]=moves;groups=defaultdict(list)
    for op,p in moves.items():groups[p].append(op)
    ops=[op for group,p in rows for op in group]
    assert len(ops)==len(set(ops)) and set(ops)==set(moves)
    assert len(rows)==len(groups)==len(claims[name])
    records=[]
    for (group,p),claim in zip(rows,claims[name]):
        assert set(groups[p])==set(group) and all(moves[op]==p for op in group)
        pr=profile(p)
        for key,value in claim.items():assert (group if key=='ops' else pr[key])==value,(name,key,pr,value)
        variable_profiles+=int('u' in pr);constant_profiles+=int('constant_word' in pr)
        records.append({'operations':group,'child':show(p),'profile':pr,'P':pr['s'] in Pset})
    pairs=[collision(x[1],y[1]) for x,y in itertools.combinations(rows,2)]
    assert all(p['empty'] for p in pairs)
    count=(len(moves),len(rows),len(pairs));totals=[x+y for x,y in zip(totals,count)]
    observed[name]={'source':show(source),'raw_count':count[0],'distinct_count':count[1],'pair_count':count[2],'rows':records,'collisions':pairs}
assert totals==[96,48,92] and (variable_profiles,constant_profiles)==(40,8)

# Check the manuscript's explicit concrete A3 and T tuples, in addition to
# the independently specified symbolic tables above. Map c=d-1 for A3.
def substitute_c(cell):
    m=re.search(r'\(([^()]*,[^()]*)\)',cell);assert m
    p=tup(m[1])
    return tuple((a,b-a) for a,b in p)
for number,name,var in [(4,'A3_even_ge2','c'),(6,'T_odd','d')]:
    literal=[]
    for line in sections[number]:
        if not line.startswith('| '):continue
        c=[x.strip() for x in line.strip('|').split('|')]
        if not labels(c[0]) or len(c)<4:continue
        m=re.search(r'\(([^()]*,[^()]*)\)',c[1])
        if not m:continue
        p=substitute_c(c[1]) if var=='c' else tup(m[1])
        literal.append((labels(c[0]),p,int(c[2])))
    assert len(literal)==len(specs[name][1])
    for (ops,p,state),(group,target) in zip(literal,specs[name][1]):
        assert ops==group and p==target and profile(p)['s']==state

# Verify the generic k=1..4 move-label table as printed; this fixed family
# inventory is not an assertion over all k.
generic=[]
for line in sections[3]:
    m=re.match(r'\| D([1-4])\(c\)=',line)
    if m:
        c=[x.strip() for x in line.strip('|').split('|')];k=int(m[1]);expected=expected_D_rows(k,co('c'))
        assert labels(c[1])==expected[1][0]
        assert labels(c[2])==expected[2][0]
        assert labels(c[3])==expected[3][0]
        assert c[4]==f'{k+6} / 4'
        generic.append(k)
assert generic==[1,2,3,4]

def bottom_rows(p):
    s=0;rows=[]
    for a,b in p:
        assert a==0;s+=b;rows.append(s)
    return rows
fixed_specs=[('H2',tup('2,0,0'),tup('3,0'),'EENNN','EEENN'),('D2 actual1',D(2,ONE),tup('3,3'),'ENNNENNN','EEENEEEN'),('D4 actual1',D(4,ONE),tup('3,5'),'ENNNNNENNN','EEENEEEEEN'),('A4 diagnostic1',tup('1,0,0,0,0,1,1,0'),tup('2,1,5'),'ENNNNNENENN','EENENEEEEEN')]
fixed=[]
for name,source,target,w1,w2 in fixed_specs:
    assert word(source)==w1 and word(target)==w2 and w1[::-1].translate(str.maketrans('EN','NE'))==w2
    rows=bottom_rows(source);columns=[sum(r>=j for r in rows) for j in range(1,max(rows)+1)]
    assert columns[::-1]==bottom_rows(target)
    fixed.append({'name':name,'source':show(source),'target':show(target),'source_word':w1,'conjugate_word':w2,'source_bottom_rows':rows,'source_column_heights':columns,'source_DFA_state':delta(0,w1)})
assert fixed[1]['source_DFA_state']==fixed[2]['source_DFA_state']==10

# Symbolic run algebra for unbounded D0(d), without instantiating d.
def normalize_runs(runs):
    out=[]
    for letter,power in runs:
        if power==Z:continue
        if out and out[-1][0]==letter:out[-1]=(letter,add(out[-1][1],power))
        else:out.append((letter,power))
    return out
source_runs=[('E',ONE),('N',ONE),('E',d),('N',(0,3))]
conjugated=normalize_runs([('N' if letter=='E' else 'E',power) for letter,power in source_runs[::-1]])
target_runs=normalize_runs([('E',(0,3)),('N',ONE),('N',dm1),('E',ONE),('N',ONE)])
assert conjugated==target_runs==[('E',(0,3)),('N',d),('E',ONE),('N',ONE)]
symbolic_conjugation={'source_tuple':'(1,d,0,0)','source_runs':[(a,fmt(b)) for a,b in source_runs],'target_tuple':'(3,0^(d-1),1)','conjugated_runs':[(a,fmt(b)) for a,b in conjugated],'target_runs':[(a,fmt(b)) for a,b in target_runs],'Bare_F_parameters':{'a':3,'q':0,'k':'d-1','minimum_k':2,'a_plus_k':'d+2 odd'}}

# Whole-domain direct-zero premises beyond the listed table profiles.
direct_zero_specs={'H odd>=3':(d,Z,Z),'D1 even>=2':D(1,dm1),'D3 even>=2':D(3,dm1)}
direct_zeros={name:profile(p) for name,p in direct_zero_specs.items()}
assert all(pr['s'] in Pset for pr in direct_zeros.values())

# Exact OAE definition on the two fixed prefixes, independently of a
# converse to the tile lemma. Meld is literal prefix/suffix concatenation.
suffix=tup('d,1,0');oae=[]
for prefix,tiles,op in [(tup('2,0,0,0'),['EE','NN','NN'],'M12'),(tup('1,1,0,0'),['ENEN','NN'],'M23')]:
    rows=bottom_rows(prefix)[::-1];columns=[sum(r>=j for r in rows) for j in range(1,max(rows)+1)]
    assert all(x%2==0 for x in rows[::2]) and all(x%2==0 for x in columns[::2])
    assert ''.join(tiles)==word(prefix)
    assert prefix+suffix==raw['T_odd'][op]
    oae.append({'prefix':show(prefix),'word':word(prefix),'tiles':tiles,'top_down_rows':rows,'left_to_right_column_heights':columns,'odd_index_rows':rows[::2],'odd_index_columns':columns[::2],'meld_target':show(prefix+suffix),'exact_suffix':'(d,1,0)','theorem':'Old Theorem 3','parameters':'odd d>=3, n=1 odd'})

Tpos=specs['T_odd'][0];Y=tup('1,1,0,0,0,d,1,1');U=tup('1,1,1,0,0,0,d,1,1')
edge_specs=[
    ('A3 zero-merge exclusion',raw['A3_even_ge2']['M12'],'drop',tup('1,0,0,d-1,1'),'F2(d-1)=2 for even d-1>=2'),
    ('A4 exclusion / T D2',raw['T_odd']['D2'],'D7',D(4,d),'B(d)=2 for odd d>=3'),
    ('T central child',raw['T_odd']['D6'],'D1',specs['A3_even_ge2'][0],'A3(d-1)=2 for even d-1>=2'),
    ('T D7 child',raw['T_odd']['D7'],'D2',D(4,d),'B(d)=2 for odd d>=3'),
    ('T M67 child',raw['T_odd']['M67'],'D1',R(3,dp1),'R3(d+1)=2 for even d+1>=4'),
    ('T M78/drop child',raw['T_odd']['M78'],'D1',tup('1,0,0,0,d,1'),'F3(d)=2 for positive odd d'),
    ('Y decisive edge',Y,'D8',Tpos,'T(d)=2'),
    ('U first-decrement identification',U,'D1',Y,'source identification only'),
    ('O local D6 identification',tup('1,1,1,0,0,1,d,1,1'),'D6',U,'source identification only'),
]
edges=[]
for label,source,op,target,contract in edge_specs:
    assert layer(source)[op]==target
    edges.append({'label':label,'source':show(source),'operation':op,'target':show(target),'contract':contract,'whole_domain_legal':True})

# Strict recurrence and true boundary checks; each evaluates only the
# displayed symbolic or fixed one-step operation, never a descendant tree.
recurrences=[]
for k in (2,4):
    c=(1,0)
    assert layer(D(k,c),lower=2)[f'D{k+2}']==D(k,(1,-1))
    assert layer(D(k,(0,3)))[f'D{k+2}']==D(k,two)
    assert layer(D(k,two))[f'D{k+2}']==D(k,ONE)
    recurrences.append({'k':k,'actual_c1_value':0,'actual_c1_source_state':10,'actual_c2_child_values':[2,0,0,1],'actual_c2_value':3,'rank':'c-2','reply_parameter':'c-1','rank_difference':1,'odd_step_minimum_c':3,'odd_step_predecessor_minimum':2,'even_step_minimum_c':4,'even_step_predecessor_minimum':3,'odd_step_child_values':[0,3,1,3],'even_step_child_values':[1,2,0,1]})

# Coverage of the complete symbolic proofs, not an SG computation.
exact_vectors={
    'H even>=4':([0,0],1),
    'D1 odd>=3':([0,0,2,0],1),
    'D2 actual2':([2,0,0,1],3),
    'D2 odd>=3':([0,3,1,3],2),
    'D2 even>=4':([1,2,0,1],3),
    'D3 odd>=3':([0,0,2,0],1),
    'D4 actual2':([2,0,0,1],3),
    'D4 odd>=3':([0,3,1,3],2),
    'D4 even>=4':([1,2,0,1],3),
}
for vector,target in exact_vectors.values():
    assert target not in vector and set(range(target)).issubset(set(vector))
assert all(profile(raw['A3_even_ge2'][op])['s'] in Pset for op in ['D1','D5','D6','M56'])
assert raw['A3_even_ge2']['M67']==tup('1,0,0,0,d-1,1')
assert profile(raw['T_odd']['D1'])['s'] in Pset
coverage={'exact_option_vectors':{name:{'known_values':v,'deduced_target':n} for name,(v,n) in exact_vectors.items()},'A3':{'P_groups':['D1','D5','D6','M56'],'one_witness':'M67/drop=F3(even)>=1 exactly 1','remaining_group':'zero merges have drop to F2(even)=2','target':2},'T':{'P_groups':['D1'],'one_groups':['M12','M23/M34/M45/M56'],'two_exclusion_groups':['D2','D6','D7','M67','M78/drop'],'target':2}}

domains=[
    {'contract':'Rectangle','parameter':'3','domain':'positive odd','value':2},
    {'contract':'Bare F','parameters':'a=3,q=0,k=d-1','minimums':'a=3,k>=2,q=0','parity':'a+k=d+2 odd','value':2},
    {'contract':'OAE Y','parameters':'two exact OAE prefixes, odd d>=3,n=1','value':1},
    {'contract':'R1','domain':'every positive c','uses':'odd d>=3','value':0},
    {'contract':'R2','domain':'every positive c','uses':'odd c>=3 gives 3, even c>=2 gives 1'},
    {'contract':'R3','domain':'every positive c','uses':'odd d>=3 gives 0; even d+1>=4 gives 2'},
    {'contract':'R4','domain':'every positive c','uses':'odd c>=3 gives 3, even c>=2 gives 1'},
    {'contract':'F3','domain':'every positive c','uses':'even c>=2 gives 1; odd d>=3 gives 2'},
    {'contract':'F2','domain':'every positive c','uses':'even c>=2','value':2},
    {'contract':'Diagnostic G(2,1,t)','domain':'odd t>=3','use':'t=5','value':2},
]
result={'basis':{'draft_sha256':EXPECTED,'commit':PIN,'author_code_read':False,'author_observations_read':False,'SG_evaluator':False,'recursive_game_tree':False,'parameter_sweep':False,'old_checker_executed':False},'sources':source_records,'dfa':{'transitions':T,'accepting':sorted(Pset)},'counts':{'full_tables':11,'raw_operations':96,'distinct_rows':48,'affine_pair_comparisons':92,'variable_EE_profiles':40,'constant_row_words':8,'additional_direct_zero_profiles':3,'fixed_conjugations':4,'symbolic_conjugations':1,'OAE_prefix_checks':2,'literal_reply_and_identification_edges':9,'strict_recurrence_families':2},'tables':observed,'generic_fixed_k_inventory':generic,'direct_zero_profiles':direct_zeros,'fixed_conjugations':fixed,'symbolic_D0_conjugation':symbolic_conjugation,'OAE':oae,'edges':edges,'strict_recurrences':recurrences,'positive_contract_domains':domains,'complete_proof_coverage':coverage,'scope':{'T_equals_two_odd_ge3':True,'Y_avoids_two_odd_ge3':True,'A4_avoids_two_odd_ge3':True,'A4_actual1_equals_two':True,'U_avoids_two_proved':False,'O_noncentral_obligations_removed':0,'unbounded_k_formula_claimed':False},'verdict':'All independently reconstructed obligations agree; accept the stated support formulas, T=2 and Y!=2 only, with all boundaries and scope retained.'}
OUT.mkdir(parents=True,exist_ok=True)
out=OUT/'first_decrement_review.json';out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'counts':result['counts'],'strict_recurrences':recurrences,'OAE':oae,'scope':result['scope'],'observations_sha256':sha(out.read_bytes())},ensure_ascii=False,indent=2))

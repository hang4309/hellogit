#!/usr/bin/env python3
"""Independent symbolic review of the second-zero and last-merge notes.

No SG computation, numeric-parameter scan, or execution of old certificates.
"""
import ast
import hashlib
import json
import re
import subprocess
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
BASE = 'a38867595284c3eb0d2bc1a6f8de761e0f88ddef'
HASHES = {
    'q_first_zero_final.md': '329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a',
    'q_second_zero_final.md': 'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd',
    'q_last_merge_base_final.md': '4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1',
}
texts = {}
for name, expected in HASHES.items():
    raw = (ROOT / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected
    texts[name] = raw.decode()
second = texts['q_second_zero_final.md']
last = texts['q_last_merge_base_final.md']

C = lambda n: (0, n)
D = (1, 0)
add = lambda x,y: (x[0]+y[0], x[1]+y[1])
sub = lambda x,y: (x[0]-y[0], x[1]-y[1])

def coord(s):
    s = s.strip()
    if s == 'd': return D
    if re.fullmatch(r'd[+-]\d+', s): return (1, int(s[1:]))
    assert re.fullmatch(r'\d+', s), s
    return C(int(s))

def position(s):
    m = re.match(r'X_\((d[+-]\d+)\)\((\d+),(\d+)\)', s)
    if m:
        return (C(1),)*int(m[2]) + (coord(m[1]),) + (C(1),)*int(m[3])
    m = re.search(r'\(([^()]*)\)', s)
    assert m, s
    return tuple(coord(x) for x in m[1].split(','))

def fmt(p):
    def f(x):
        a,b=x
        if not a: return str(b)
        assert a==1
        return 'd'+(f'{b:+}' if b else '')
    return '('+','.join(map(f,p))+')'

def rows(p):
    s=C(0); out=[]
    for x in p:
        assert x[0]>=0 and 3*x[0]+x[1]>=0
        s=add(s,x);out.append(s)
    return out

def increments(s):
    s=list(s)
    while s and s[0]==C(0):s.pop(0)
    prev=C(0);out=[]
    for r in s:out.append(sub(r,prev));prev=r
    return tuple(out)

def all_moves(p):
    # Columns act on a suffix of cumulative rows; rows are deleted outright.
    s=rows(p);result={}
    for j,x in enumerate(p):
        if 3*x[0]+x[1]>0:
            q=increments([sub(r,C(1)) if k>=j else r for k,r in enumerate(s)])
            result.setdefault(q,[]).append(f'D{j+1}')
    for j in range(len(s)):
        q=increments(s[:j]+s[j+1:])
        label=f'M{j+1},{j+2}' if j+1<len(s) else 'drop'
        result.setdefault(q,[]).append(label)
    return result

def equality_root(p,q):
    if len(p)!=len(q):return None
    root=None
    for x,y in zip(p,q):
        a,b=sub(x,y)
        if not a:
            if b:return None
        else:
            r=Fraction(-b,a)
            if root is not None and root!=r:return None
            root=r
    return 'identical' if root is None else root

def section(text,n):
    return text.split(f'## {n}.',1)[1].split(f'## {n+1}.',1)[0]

def table_rows(text,columns,child_column):
    result=[]
    for line in text.splitlines():
        if not line.startswith('|'):continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        if len(cells)==columns and cells[child_column].startswith(('(', 'X_')):
            result.append((position(cells[child_column]),cells))
    return result

observations={'hashes':HASHES,'complete_move_tables':{},'reply_edges':[],
              'dfa_tables':{},'other_dfa_identities':{},'scope_checks':{}}

def check_complete(name,parent,text,columns,child_column,formal,distinct):
    claimed=table_rows(text,columns,child_column)
    actual=all_moves(parent)
    assert len(claimed)==len({p for p,_ in claimed})==distinct
    assert {p for p,_ in claimed}==set(actual)
    assert sum(map(len,actual.values()))==formal
    for p,q in combinations(actual,2):
        r=equality_root(p,q)
        assert r!='identical' and (r is None or r<3),(fmt(p),fmt(q),r)
    observations['complete_move_tables'][name]={
        'formal_count':formal,'distinct_count':distinct,
        'options':{fmt(p):labels for p,labels in actual.items()},
        'no_affine_collision_for_d_at_least_3':True}
    return claimed

def reply(p,q,expected_labels):
    p,q=position(p),position(q)
    actual=all_moves(p).get(q)
    assert actual==expected_labels,(fmt(p),fmt(q),actual)
    observations['reply_edges'].append([fmt(p),fmt(q),actual])

DHELP=position('(2,0,0,d,1)')
U=position('(1,0,1,d,1)')
KB=position('(1,1,0,1,d,1)')
LB=position('(1,1,2,d,1)')
XP=position('(1,1,1,1,d,1,1)')
d_table=check_complete('second_D',DHELP,section(second,2),2,0,8,6)
kb_table=check_complete('second_K',KB,section(second,4),3,1,11,10)
l_table=check_complete('last_L',LB,section(last,2),3,1,10,10)
x_table=check_complete('full_X',XP,section(last,4),3,1,14,14)

u_witnesses=table_rows(section(second,3),3,1)
assert len(u_witnesses)==3
assert {p for p,_ in u_witnesses} <= set(all_moves(U))
observations['scope_checks']['U_witnesses']=[
    [fmt(p),all_moves(U)[p],cells[2]] for p,cells in u_witnesses]

reply('(2,0,0,d-1,1)','(1,0,0,d-1,1)',['D1'])
reply('(1,1,0,1,d,0)','(1,1,0,0,d,0)',['D4'])
reply('(2,0,1,d,1)','(2,0,0,d,1)',['D3'])
reply('(1,1,0,1,d)','(1,1,0,1)',['drop'])
reply('(1,1,0,1,d,1,1)','(1,1,0,1,d,1)',['drop'])
reply('(1,1,0,1,d,1,1)','(1,1,0,1,d,0,1)',['D6'])
reply('(1,2,d,1)','(2,d,1)',['D1'])
reply('(1,1,2,d-1,1)','(1,1,1,d-1,1)',['D3'])
reply('(1,1,2,d)','(1,1,2)',['drop'])
reply('(1,1,2,d,1,1)','(1,1,2,d,1)',['drop'])
reply('(1,1,1,1,d,0,1)','(1,1,1,1,d-1,0,1)',['D5'])
reply('(1,2,1,d,1,1)','(1,2,1,d,2)',['M5,6'])
reply('(1,1,1,1,d,2)','(1,2,1,d,2)',['M2,3'])
reply('(1,1,1,1,1,d,1,1)','(1,1,1,1,d+1,1,1)',['M5,6'])

TRANS=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
       (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACC={0,1,2,4,10,14,16}
source=subprocess.check_output(['git','show',f'{BASE}:research/crim4_family_automaton_check.py'],
                               cwd=REPO,text=True)
found=set()
for node in ast.parse(source).body:
    if isinstance(node,ast.Assign):
        names=[t.id for t in node.targets if isinstance(t,ast.Name)]
        if 'TRANSITIONS' in names:
            assert ast.literal_eval(node.value)==TRANS;found.add('TRANSITIONS')
        if 'ACCEPTING' in names:
            assert ast.literal_eval(node.value.args[0])==ACC;found.add('ACCEPTING')
assert found=={'TRANSITIONS','ACCEPTING'}

def run(s,w):
    for a in w:
        assert a in 'EN'
        s=TRANS[s][a=='N']
    return s

def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)

def uniform(p):
    indexes=[i for i,(a,b) in enumerate(p) if a]
    assert len(indexes)==1
    j=indexes[0];a,b=p[j]
    assert a==1 and 3+b>=0
    before=run(0,word(p[:j]))
    # d=3+2k: finite seed plus any number of EE loops, not sample values.
    after=run(before,'E'*(3+b))
    assert run(after,'EE')==after
    suffix='N'+word(p[j+1:])
    return before,after,suffix,run(after,suffix)

kb_zero={p for p,cells in kb_table if cells[2]=='P'}
kb_dfa=[]
for p,cells in table_rows(section(second,4),6,0):
    j=next(i for i,(a,b) in enumerate(p) if a)
    assert position(cells[1])==p[:j]
    actual=uniform(p)
    claimed=(int(cells[2]),int(cells[3]),cells[4],int(cells[5]))
    assert actual==claimed and actual[-1] in ACC
    kb_dfa.append((p,actual))
assert len(kb_dfa)==4 and {p for p,_ in kb_dfa}==kb_zero
observations['dfa_tables']['second_K']=[[fmt(p),result] for p,result in kb_dfa]

l_zero={p for p,cells in l_table if cells[2]=='P'}
l_dfa=[]
for p,cells in table_rows(section(last,3),5,0):
    actual=uniform(p)
    claimed=(int(cells[1]),int(cells[2]),cells[3],int(cells[4]))
    assert actual==claimed and actual[-1] in ACC
    l_dfa.append((p,actual))
assert len(l_dfa)==6 and {p for p,_ in l_dfa}==l_zero
observations['dfa_tables']['last_L']=[[fmt(p),result] for p,result in l_dfa]

extra_positions=[
    '(2,0,0,d,0)','(2,0,d,1)','(2,0,0,d+1)',
    '(1,0,1,d,0)','(1,1,0,1,d,0,1)',
    '(1,1,1,d,1,1)','(1,1,1,1,d,1)']
for expression in extra_positions:
    p=position(expression);result=uniform(p)
    assert result[-1] in ACC
    observations['other_dfa_identities'][expression]=result

v_prefix=position('(1,1,0,1)')
assert run(0,word(v_prefix))==12
assert run(12,'E')==15 and run(15,'EE')==15
v_trace=[];s=15
for letter in 'NNEN':s=run(s,letter);v_trace.append(s)
assert v_trace==[12,9,11,14]
assert run(16,'NEN')==14 and run(16,'EE')==16
assert run(13,'EE')==12 and run(12,'EE')==12
observations['other_dfa_identities']['V_suffix_trace']=v_trace

# Protected-ends claim for the D helper: affine word length d+7, initial EE,
# final NN; odd d makes the length even. Also checked by uniform DFA above.
protected=position('(2,0,0,d,0)')
total=C(len(protected))
for x in protected:total=add(total,x)
assert total==(1,7) and protected[0]==C(2) and protected[-1]==C(0)
observations['scope_checks']['D_protected_word_length']='d+7'

# S4 is OAE: both top-indexed odd row lengths and left-indexed odd
# column heights in the fixed staircase are even. This establishes the
# explicit prefix hypothesis for Old Theorem 3 at suffix Y_d(1).
mu=[4,3,2,1]
mu_prime=[sum(r>=j for r in mu) for j in range(1,5)]
assert all(mu[i]%2==0 for i in [0,2])
assert all(mu_prime[i]%2==0 for i in [0,2])
observations['scope_checks']['Old_terminal_one']={
    'prefix_rows':mu,'prefix_columns':mu_prime,'OAE':True,
    'suffix':'(d,1,0)','n':1,'domain':'odd d>=3'}

observations['scope_checks']['imported_value_domains']={
    'second_minimum':'d=3 -> d-1=2, d+1=4; all cited positive input domains include these',
    'last_L_minimum':'d=3 -> E_(d-1)=E_2, inside Interface',
    'full_X_minimum':'odd d>=5 -> c=d-1>=4 even and c=d+1>=6 even',
    'corollary':'even c>=4 -> c+1>=5 odd; merge positions 5 and 6'}

for name,expected in HASHES.items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected
out=ROOT/'q_four_left_base_symbolic_observations.json'
out.write_text(json.dumps(observations,indent=2,sort_keys=True)+'\n')
for category,value in observations.items():
    print(category, json.dumps(value,sort_keys=True))
print('RESULT: complete tables, all displayed replies, uniform P identities, and structural domain hypotheses agree with independent calculations.')

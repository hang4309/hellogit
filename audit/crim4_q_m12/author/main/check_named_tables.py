"""Author transcription checks only: explicitly named symbolic one-step tables.
No SG evaluator, recursive exploration, parameter samples or old program imports.
"""
from pathlib import Path
from itertools import combinations
import hashlib,json
import sympy as sp

T=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),(11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPT={0,1,2,4,10,14,16}
x=sp.Symbol('x',integer=True)
ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research/research')
SOURCES={
'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'CRIM4_Q_SIX_LEFT_EVEN_BASE.md':'ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26',
'CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
'CRIM4_Q_SIX_LEFT_G_RESPONSE.md':'682f2cbb7454956a2b92b4fff56297f7535d0f51586f5c87ba4fa8797e54d6de',
'CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md':'78b71ee220b1d25ed030a037b73f5781382ca632e3ece026574ea12bacbfc37c',
'CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md':'73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74',
'CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':'42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec',
}
def emit(kind,**kw):print(json.dumps({'kind':kind,**kw},ensure_ascii=False))
def fmt(t):return [str(z) for z in t]
def norm(t):
    t=tuple(t)
    while t and t[0]==0:t=t[1:]
    return t

def dec(t,i):
    assert t[i]!=0
    return norm(t[:i]+(t[i]-1,)+t[i+1:])
def merge(t,i):return t[:i]+(t[i]+t[i+1],)+t[i+2:]
def options(t):
    out={}
    for i,z in enumerate(t):
        if z!=0:out[f'D{i+1}']=dec(t,i)
    for i in range(len(t)-1):out[f'M{i+1}{i+2}']=merge(t,i)
    out['drop']=t[:-1]
    return out

def E(q,n):
    assert n>=0
    for _ in range(n):q=T[q][0]
    return q

def symbolic_state(t,minimum):
    q=0;orbits=[]
    for z in t:
        z=sp.sympify(z)
        if z.has(x):
            assert sp.expand(z).coeff(x)==1
            b=int(z.subs(x,minimum));r=E(q,b)
            assert E(r,2)==r
            orbits.append({'prefix_state':q,'minimum_exponent':b,'after_minimum':r,'after_EE':E(r,2)})
            q=r
        else:q=E(q,int(z))
        q=T[q][1]
    return q,orbits

def no_collisions(children,minimum,parity):
    distinct=list(dict.fromkeys(children))
    for a,b in combinations(distinct,2):
        if len(a)!=len(b):continue
        eq=[sp.expand(u-v) for u,v in zip(a,b)]
        if any(not v.has(x) and v!=0 for v in eq):continue
        var=next((v for v in eq if v.has(x)),None)
        assert var is not None
        root=-var.subs(x,0)/var.coeff(x)
        if any(sp.simplify(v.subs(x,root))!=0 for v in eq):continue
        assert not (root.is_integer and root>=minimum and int(root)%2==parity),(a,b,root)
    return len(distinct)

for file,want in SOURCES.items():
    got=hashlib.sha256((ROOT/file).read_bytes()).hexdigest()
    assert got==want,(file,want,got)
    emit('source_hash',file=file,sha256=got)

A=(2,1,0,1,1,x)
A_expected={
'D1':(1,1,0,1,1,x),'D2':(2,0,0,1,1,x),'D4':(2,1,0,0,1,x),
'D5':(2,1,0,1,0,x),'D6':(2,1,0,1,1,x-1),'M12':(3,0,1,1,x),
'M23':(2,1,1,1,x),'M34':(2,1,1,1,x),'M45':(2,1,0,2,x),
'M56':(2,1,0,1,x+1),'drop':(2,1,0,1,1)}
W=(2,1,1,1,1,x)
W_expected={
'D1':(1,1,1,1,1,x),'D2':(2,0,1,1,1,x),'D3':(2,1,0,1,1,x),
'D4':(2,1,1,0,1,x),'D5':(2,1,1,1,0,x),'D6':(2,1,1,1,1,x-1),
'M12':(3,1,1,1,x),'M23':(2,2,1,1,x),'M34':(2,1,2,1,x),
'M45':(2,1,1,2,x),'M56':(2,1,1,1,x+1),'drop':(2,1,1,1,1)}
for name,t,expected,minimum,parity,expected_states in [
 ('A_even',A,A_expected,2,0,{'D1':9,'D6':8}),
 ('W_odd',W,W_expected,3,1,{'D1':14,'D3':8,'D5':8,'M12':8,'M23':8,'M45':8,'drop':5})]:
    actual=options(t);assert actual==expected
    distinct=no_collisions(actual.values(),minimum,parity)
    assert distinct==(10 if name=='A_even' else 12)
    emit('complete_named_table',name=name,raw_operations=len(actual),distinct_children=distinct,domain_minimum=minimum,parity=parity)
    for label,ch in actual.items():
        q,orbits=symbolic_state(ch,minimum)
        assert q==expected_states.get(label,2),(name,label,q)
        emit('DFA_identity',name=name,operation=label,child=fmt(ch),orbit=orbits,terminal_state=q,accepting=q in ACCEPT)

replies=[
 ('A D1',merge(A_expected['D1'],0),(2,0,1,1,x),'fixed V_even'),
 ('A D6',dec(A_expected['D6'],5),(2,1,0,1,1,x-2),'smaller even A'),
 ('W D3',dec(W_expected['D3'],5),(2,1,0,1,1,x-1),'new A_even'),
 ('W D5',dec(W_expected['D5'],5),(2,1,1,1,0,x-1),'fixed Gcal_even'),
 ('W M12',dec(W_expected['M12'],4),(3,1,1,1,x-1),'fixed R_even'),
 ('W M23',dec(W_expected['M23'],3),(2,2,1,0,x),'fixed Ycal_odd'),
 ('W M45',dec(W_expected['M45'],4),(2,1,1,2,x-1),'separate new C_even'),
]
for name,actual,expected,source in replies:
    assert actual==expected
    emit('literal_single_reply',name=name,target=fmt(actual),positive_value_input=source)
Tpos=(2,1,1,1,1,x,1)
Lpos=(2,1,1,1,1,x,1,1)
Parent=(1,1,1,1,1,1,x,1,1)
assert Tpos[:-1]==W
assert Lpos[:-1]==Tpos
assert merge(Parent,0)==Lpos
emit('application_edges',T_drop_W=fmt(Tpos[:-1]),L_drop_T=fmt(Lpos[:-1]),parent_M12=fmt(merge(Parent,0)))
emit('scope',message='Only author symbolic transcription checks; positive theorem dependencies and mex proof require independent review. No SG evaluation.')

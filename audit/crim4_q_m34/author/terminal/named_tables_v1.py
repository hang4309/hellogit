"""Author aid: only complete one-step affine tables for explicitly named parents.
No SG values, recursion, parameter samples, old executable imports or searches.
"""
from pathlib import Path
from fractions import Fraction
import ast,json,subprocess

ROOT=Path('/workspace/scratch/ed9e1de5dec9')
REPO=ROOT/'open-math-research'
BASE='9b1535a18da79a7b65d1c0bd6d3033e035957f87'
source=subprocess.check_output(['git','show',BASE+':research/crim4_family_automaton_check.py'],cwd=REPO,text=True)
nodes=ast.parse(source).body
T=P=None
for node in nodes:
    if isinstance(node,ast.Assign):
        names=[x.id for x in node.targets if isinstance(x,ast.Name)]
        if 'TRANSITIONS' in names:T=ast.literal_eval(node.value)
        if 'ACCEPTING' in names:P=set(ast.literal_eval(node.value.args[0]))
assert T is not None and P is not None

def term(x):
    if isinstance(x,int):return (0,x)
    assert x.startswith('d')
    return (1,int(x[1:] or '0'))
def val(x):return 3*x[0]+x[1]
def shape(items):return tuple(term(x) for x in items)
def fmt(x):
    return '('+','.join(str(b) if a==0 else 'd'+('+'+str(b) if b>0 else str(b) if b else '') for a,b in x)+')'
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def trim(x):
    while x and x[0]==(0,0):x=x[1:]
    return x
def moves(x):
    out=[]
    for i,(a,b) in enumerate(x):
        if (a,b)==(0,0):continue
        assert a in (0,1) and val((a,b))>0
        y=x[:i]+((a,b-1),)+x[i+1:]
        out.append((f'D{i+1}',trim(y) if i==0 else y))
    for i in range(len(x)-1):out.append((f'M{i+1}{i+2}',x[:i]+(add(x[i],x[i+1]),)+x[i+2:]))
    out.append(('drop',x[:-1]))
    return out
def transition(q,w):
    for ch in w:q=T[q][0 if ch=='E' else 1]
    return q
def word(x):
    assert all(a==0 and b>=0 for a,b in x)
    return ''.join('E'*b+'N' for a,b in x)
def profile(x):
    ids=[i for i,v in enumerate(x) if v[0]]
    if not ids:
        w=word(x);return {'word':w,'state':transition(0,w)}
    assert len(ids)==1
    i=ids[0];a,b=x[i];assert a==1 and 3+b>=0
    u=word(x[:i]);v='N'+word(x[i+1:]);q=transition(0,u)
    r=transition(q,'E'*(3+b));s=transition(r,v)
    assert transition(r,'EE')==r,(fmt(x),q,r,b)
    return {'u':u,'q':q,'seed_exponent':3+b,'r':r,'EE':r,'v':v,'state':s}
def collision(x,y):
    if len(x)!=len(y):return None
    candidate=None
    for (a,b),(c,e) in zip(x,y):
        if a==c:
            if b!=e:return None
        else:
            z=Fraction(e-b,a-c)
            if candidate is not None and candidate!=z:return None
            candidate=z
    if candidate is None:raise AssertionError('identical rows not grouped')
    return int(candidate) if candidate.denominator==1 and candidate>=3 and int(candidate)%2 else None

FAMILIES={
 'T':shape([1,2,2,'d',1,0]),
 'Z':shape([1,1,2,2,'d',1,0]),
 'U':shape([1,3,1,1,'d',0,1]),
 'V':shape([1,0,2,1,1,'d',1,0]),
}
all_tables={}
for name,parent in FAMILIES.items():
    raw=moves(parent);groups={}
    for op,x in raw:groups.setdefault(x,[]).append(op)
    xs=list(groups)
    for i,x in enumerate(xs):
        for y in xs[i+1:]:assert collision(x,y) is None,(name,fmt(x),fmt(y))
    rows=[]
    print(name,fmt(parent),'raw',len(raw),'distinct',len(groups))
    for x,ops in groups.items():
        pr=profile(x);is_p=pr['state'] in P
        row={'ops':ops,'child':x,'tuple':fmt(x),'profile':pr,'is_P':is_p};rows.append(row)
        print(','.join(ops),fmt(x),pr['state'],'P' if is_p else 'N')
    all_tables[name]={'parent':parent,'raw':len(raw),'rows':rows}
Path(__file__).with_suffix('.json').write_text(json.dumps(all_tables,indent=2)+'\n')

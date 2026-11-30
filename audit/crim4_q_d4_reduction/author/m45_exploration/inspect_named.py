"""One step only for three explicitly named candidate families; no SG evaluation."""
from pathlib import Path
import ast,json,hashlib
src=Path('/workspace/scratch/ed9e1de5dec9/open-math-research/research/crim4_family_automaton_check.py')
t=ast.parse(src.read_text())
vals={}
for n in t.body:
    if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('TRANSITIONS','ACCEPTING'):
        v=n.value
        if isinstance(v,ast.Call):
            assert isinstance(v.func,ast.Name) and v.func.id=='frozenset' and len(v.args)==1
            v=v.args[0]
        vals[n.targets[0].id]=ast.literal_eval(v)
T=vals['TRANSITIONS']; P=vals['ACCEPTING']
def pair(x):return (1,0) if x=='d' else (0,x)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def tr(a):
    a=list(a)
    while a and a[0]==(0,0):a.pop(0)
    return tuple(a)
def moves(a):
    out=[]
    for i,x in enumerate(a):
        if 3*x[0]+x[1]>0:
            b=list(a);b[i]=add(x,(0,-1));out.append((f'D{i+1}',tr(b)))
    for i in range(len(a)-1):out.append((f'M{i+1}{i+2}',tr(a[:i]+(add(a[i],a[i+1]),)+a[i+2:])))
    out.append(('drop',tr(a[:-1])))
    return out
def run(q,w):
    for l in w:q=T[q][l=='N']
    return q
def word(a):return ''.join('E'*x[1]+'N' for x in a)
def profile(a):
    ix=[i for i,x in enumerate(a) if x[0]]
    if not ix:return {'word':word(a),'state':run(0,word(a))}
    assert len(ix)==1
    i=ix[0];x=a[i];assert x[0]==1
    u=word(a[:i]);v='N'+word(a[i+1:]);q=run(0,u);r=run(q,'E'*(3+x[1]));rr=run(r,'EE');assert rr==r
    return {'prefix':u,'q':q,'min_run':3+x[1],'r':r,'EE':rr,'tail':v,'state':run(r,v)}
def pretty(a):return '('+','.join(str(x[1]) if not x[0] else 'd'+(f'{x[1]:+d}' if x[1] else '') for x in a)+')'
tables={
 'M45':(1,1,1,2,1,'d',1,1),
 'L':(1,1,1,2,1,'d',1),
 'C':(1,1,2,1,'d',1),
}
out={'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'tables':{}}
for name,parent in tables.items():
    a=tuple(map(pair,parent));rows=[]
    for move,b in moves(a):
        p=profile(b);rows.append({'move':move,'child':pretty(b),'affine':b,'profile':p,'P':p['state'] in P})
    out['tables'][name]={'parent':pretty(a),'rows':rows}
    print(name,pretty(a))
    for row in rows:print(row['move'],row['child'],row['profile']['state'],'P' if row['P'] else 'N')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')

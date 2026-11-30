"""New named one-step affine inventory only; no SG evaluation or recursion."""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import ast
import hashlib
import json
import subprocess

REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
WORK = Path('/workspace/scratch/e844b1884790/q30_r_author')
BASE = '629f24039300527772a9952a8ee9517f85623701'
SOURCE = 'research/crim4_family_automaton_check.py'
raw = subprocess.check_output(['git', 'show', BASE + ':' + SOURCE], cwd=REPO)
assert raw == (REPO / SOURCE).read_bytes()
assert hashlib.sha256(raw).hexdigest() == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
(WORK / 'inputs').mkdir(exist_ok=True)
(WORK / 'inputs/crim4_family_automaton_check.py').write_bytes(raw)
nodes = {n.targets[0].id: n.value for n in ast.parse(raw).body
         if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
TRANS = ast.literal_eval(nodes['TRANSITIONS'])
acc = nodes['ACCEPTING']
assert isinstance(acc, ast.Call) and isinstance(acc.func, ast.Name) and acc.func.id == 'frozenset'
ACCEPT = frozenset(ast.literal_eval(acc.args[0]))

def const(x):
    return (0, x)

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def trim(a):
    a = list(a)
    while a and a[0] == (0, 0):
        a.pop(0)
    return tuple(a)

def display(a):
    def item(x):
        k,b=x
        if not k:
            return str(b)
        assert k == 1
        return 'd' + (('+' if b>0 else '') + str(b) if b else '')
    return '(' + ','.join(map(item,a)) + ')'

def advance(state, word):
    for ch in word:
        state = TRANS[state][0 if ch == 'E' else 1]
    return state

def profile(a, minimum=3):
    variable = [i for i,x in enumerate(a) if x[0]]
    def word(parts):
        assert all(k==0 and b>=0 for k,b in parts)
        return ''.join('E'*b+'N' for k,b in parts)
    if not variable:
        w=word(a);s=advance(0,w)
        return {'word':w,'state':s,'P':s in ACCEPT,'fixed':True}
    assert len(variable)==1
    i=variable[0];k,b=a[i];assert k==1 and minimum+b>=0
    u=word(a[:i]);v='N'+word(a[i+1:]);q=advance(0,u)
    seed=minimum+b;r=advance(q,'E'*seed);ee=advance(r,'EE');s=advance(r,v)
    return {'u':u,'q':q,'seed_exponent':seed,'r':r,'EE_r':ee,'EE_fixed':r==ee,
            'v':v,'state_at_seed':s,'P_for_all_domain':(s in ACCEPT) if r==ee else None,
            'domain':'d odd >= '+str(minimum)}

def raw_moves(a, minimum=3):
    out=[]
    for i,(k,b) in enumerate(a):
        if k==0 and b==0:
            continue
        assert k>=0 and k*minimum+b>0, ('nonuniform positive domain', a, i)
        child=list(a);child[i]=(k,b-1)
        out.append(('D'+str(i+1),trim(child)))
    for i in range(len(a)-1):
        child=a[:i]+(add(a[i],a[i+1]),)+a[i+2:]
        out.append(('M'+str(i+1)+str(i+2),trim(child)))
    out.append(('drop',trim(a[:-1])))
    return out

def collision(a,b,minimum=3):
    if len(a)!=len(b):
        return {'reason':'different lengths','possible':False}
    roots=[]
    for x,y in zip(a,b):
        k=x[0]-y[0];v=x[1]-y[1]
        if k==0 and v!=0:
            return {'reason':'inconsistent constant equation','possible':False}
        if k:
            roots.append(Fraction(-v,k))
    if not roots:
        return {'reason':'identical affine tuples','possible':True}
    if len(set(roots))!=1:
        return {'reason':'incompatible affine roots','roots':list(map(str,roots)),'possible':False}
    x=roots[0];valid=x.denominator==1 and x>=minimum and x.numerator%2==1
    return {'reason':'single affine root intersected with odd domain','root':str(x),'possible':valid}

def inventory(name,a,minimum=3):
    grouped={}
    raw=raw_moves(a,minimum)
    for label,child in raw:
        grouped.setdefault(child,[]).append(label)
    rows=[{'moves':labels,'tuple':display(child),'affine':child,'profile':profile(child,minimum)}
          for child,labels in grouped.items()]
    pairs=[]
    for x,y in combinations(range(len(rows)),2):
        c=collision(tuple(map(tuple,rows[x]['affine'])),tuple(map(tuple,rows[y]['affine'])),minimum)
        pairs.append({'rows':[x+1,y+1],**c})
    return {'name':name,'tuple':display(a),'profile':profile(a,minimum),
            'raw_operations':len(raw),'distinct_affine_rows':len(rows),
            'rows':rows,'pairwise_collisions':pairs,
            'unexpected_collisions':[p for p in pairs if p['possible']]}

def main():
    d=(1,0)
    t=tuple(map(const,(1,1,1,0,1,1)))+(d,)
    result=inventory('T_d',t)
    (WORK/'T_inventory.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='pairwise_collisions'},indent=2))

if __name__=='__main__':
    main()

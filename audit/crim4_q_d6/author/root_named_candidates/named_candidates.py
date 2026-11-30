"""Root drafting aid: P/N only for four explicitly named D6 supports.

One-step symbolic ledgers and exact EE fixed points, no SG function,
recursion, game-tree expansion or parameter sampling. Candidates are
not accepted positive values by this program.
"""
import ast
import json
import subprocess
from pathlib import Path

REPO = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
BASE = '6eacee8f915d56d170e84354bb65e81f395f6e90'
source = subprocess.check_output(['git', 'show', BASE + ':research/crim4_family_automaton_check.py'], cwd=REPO, text=True)
tree = ast.parse(source)
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in node.targets):
        transitions = ast.literal_eval(node.value)

P = {0,1,2,4,10,14,16}
D = (1,0)
def aff(x):
    return x if isinstance(x,tuple) else (0,x)
def add(x,y):
    a,b=aff(x);c,e=aff(y)
    return a+c,b+e
def clean(xs):
    while xs and xs[0]==(0,0):
        xs=xs[1:]
    return xs
def one_step(xs):
    ans={}
    for i,(a,b) in enumerate(xs):
        if 3*a+b>0:
            ans[f'D{i+1}']=clean(xs[:i]+((a,b-1),)+xs[i+1:])
    for i in range(len(xs)-1):
        ans[f'M{i+1}{i+2}']=xs[:i]+(add(xs[i],xs[i+1]),)+xs[i+2:]
    ans['drop']=xs[:-1]
    return ans
def run(word,q=0):
    for ch in word:
        q=transitions[q][ch=='N']
    return q
def fixed_word(xs):
    assert all(a==0 and b>=0 for a,b in xs)
    return ''.join('E'*b+'N' for a,b in xs)
def profile(xs):
    positions=[i for i,(a,b) in enumerate(xs) if a]
    assert len(positions)==1
    i=positions[0];a,b=xs[i]
    assert a==1 and 3+b>=0
    q=run(fixed_word(xs[:i]))
    r=run('E'*(3+b),q)
    assert run('EE',r)==r
    tail='N'+fixed_word(xs[i+1:])
    end=run(tail,r)
    return {'q':q,'seed_exponent':3+b,'r':r,'tail':tail,'state':end,'P':end in P}
def fmt(xs):
    return '('+','.join(str(b) if not a else ('d' if b==0 else f'd{b:+d}') for a,b in xs)+')'

families={
 'B_root':(2,0,1,D,0),
 'R':(1,1,0,1,0,D,0),
 'S':(1,1,1,0,0,D,0),
 'U':(1,2,1,0,D,0),
}
result={}
for name,raw in families.items():
    xs=tuple(map(aff,raw));groups={}
    for label,child in one_step(xs).items():
        groups.setdefault(child,[]).append(label)
    rows=[]
    for child,labels in groups.items():
        rows.append({'operations':labels,'child':fmt(child),'profile':profile(child)})
    result[name]={'parent':fmt(xs),'domain':'odd d>=3; exact seed plus EE identity','rows':rows}
print(json.dumps(result,indent=2))

"""New named one-step symbolic tables only; no SG evaluation or game trees."""
import ast
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT = Path(__file__).parent
tree = ast.parse((ROOT / 'research/crim4_family_automaton_check.py').read_text())
TRANSITIONS = None
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in node.targets):
        TRANSITIONS = ast.literal_eval(node.value)
assert TRANSITIONS is not None
ACCEPT = {0, 1, 2, 4, 10, 14, 16}

def C(n):
    return (0, n)

D = (1, 0)

def named(*parts):
    return tuple(D if x == 'd' else C(x) for x in parts)

FAMILIES = {
    'V': named(1, 0, 1, 0, 'd', 1, 0),
    'J': named(2, 1, 0, 'd', 1, 0),
    'P3': named(3, 0, 1, 0, 'd', 1, 0),
    'P4': named(4, 1, 0, 'd', 1, 0),
    'T1': named(1, 0, 1, 1, 1, 0, 'd', 1, 0),
    'T2': named(1, 1, 1, 0, 1, 0, 'd', 1, 0),
    'T3': named(2, 1, 1, 1, 0, 'd', 1, 0),
    'T4': named(1, 1, 2, 1, 0, 'd', 1, 0),
}

def fmt(x):
    if x[0] == 0:
        return str(x[1])
    assert x[0] == 1
    return 'd' + (('+' + str(x[1])) if x[1] > 0 else str(x[1]) if x[1] < 0 else '')

def word(x):
    return '(' + ','.join(map(fmt, x)) + ')'

def trim(x):
    while x and x[0] == C(0):
        x = x[1:]
    return x

def one_step(parent):
    result = []
    for i, (a, b) in enumerate(parent):
        if 3*a+b > 0:
            result.append((f'D{i+1}', trim(parent[:i]+((a,b-1),)+parent[i+1:])))
    for i in range(len(parent)-1):
        x, y = parent[i:i+2]
        result.append((f'M{i+1}{i+2}', parent[:i]+((x[0]+y[0],x[1]+y[1]),)+parent[i+2:]))
    result.append(('drop', parent[:-1]))
    return result

def delta(q, letters):
    for ch in letters:
        q = TRANSITIONS[q][0 if ch == 'E' else 1]
    return q

def profile(x):
    var = [i for i,(a,b) in enumerate(x) if a]
    assert len(var) == 1
    i = var[0]
    assert x[i][0] == 1
    prefix = ''.join('E'*b+'N' for a,b in x[:i])
    suffix = 'N' + ''.join('E'*b+'N' for a,b in x[i+1:])
    q = delta(0,prefix)
    e = 3+x[i][1]
    assert e >= 0
    r = delta(q,'E'*e)
    ee = delta(r,'EE')
    assert ee == r, (word(x), q,e,r,ee)
    s = delta(r,suffix)
    return dict(prefix=prefix,q=q,seed=e,r=r,ee=ee,tail=suffix,state=s,status='P' if s in ACCEPT else 'N')

def exceptional_collision(x,y):
    if len(x) != len(y):
        return None
    required = None
    for (a,b),(c,e) in zip(x,y):
        da,db=a-c,b-e
        if da == 0:
            if db != 0:
                return None
        else:
            value=Fraction(-db,da)
            if required is not None and required != value:
                return None
            required=value
    if required is None:
        return 'all'
    if required.denominator == 1 and required >= 3 and required.numerator % 2:
        return required.numerator
    return None

ledger = {}
for name,parent in FAMILIES.items():
    raw = one_step(parent)
    groups = {}
    for op,child in raw:
        groups.setdefault(child,[]).append(op)
    children=list(groups)
    for i,x in enumerate(children):
        for y in children[i+1:]:
            assert exceptional_collision(x,y) is None, (name,word(x),word(y))
    rows=[]
    print(name,word(parent),'raw',len(raw),'distinct',len(groups))
    for child,ops in groups.items():
        p=profile(child)
        rows.append(dict(ops=ops,child=child,profile=p))
        print(','.join(ops),word(child),p['status'],p['state'],f"profile q={p['q']}; seed={p['seed']}; r={p['r']}; tail={p['tail']}")
    ledger[name]=dict(parent=parent,raw_count=len(raw),rows=rows)
(OUT/'support_tables_v2.json').write_text(json.dumps(ledger,indent=2)+'\n')
print('Provenance only: exact named one-step tables, affine collision equations, DFA seed+EE identities. No positive nimber is evaluated.')

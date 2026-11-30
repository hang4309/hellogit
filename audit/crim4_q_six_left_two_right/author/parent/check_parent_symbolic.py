#!/usr/bin/env python3
"""New X_d(6,2) one-step table only; no SG evaluator or tree expansion.

Affines are (coefficient of d, constant), d ranges over odd integers >=3.
Finite DFA orbits certify the parameter domain, without parameter sampling.
"""
from pathlib import Path
from fractions import Fraction
import ast
import hashlib
import json

REPO = Path('/workspace/scratch/261f044369bd/open-math-research')
DFA = REPO / 'research/crim4_family_automaton_check.py'
assert hashlib.sha256(DFA.read_bytes()).hexdigest() == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
tree = ast.parse(DFA.read_text())
T = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'TRANSITIONS' for t in n.targets))
P = {0,1,2,4,10,14,16}
z, one, d = (0,0), (0,1), (1,0)
parent = (one,)*6 + (d,one,one)

def add(a,b): return (a[0]+b[0], a[1]+b[1])
def dec(a): return (a[0], a[1]-1)
def trim(seq):
    while seq and seq[0] == z: seq = seq[1:]
    return tuple(seq)

# Exactly the authorized named parent, one layer. No recursion over positions.
children = {}
for i in range(9):
    children[f'D{i+1}'] = trim(parent[:i] + (dec(parent[i]),) + parent[i+1:])
for i in range(8):
    children[f'M{i+1}{i+2}'] = parent[:i] + (add(parent[i],parent[i+1]),) + parent[i+2:]
children['drop'] = parent[:-1]

def same_at_odd_domain(a,b):
    if len(a) != len(b): return False
    solution = None
    for x,y in zip(a,b):
        slope, intercept = x[0]-y[0], x[1]-y[1]
        if slope == 0:
            if intercept != 0: return False
        else:
            now = Fraction(-intercept,slope)
            if solution is not None and solution != now: return False
            solution = now
    if solution is None: return True
    return solution.denominator == 1 and solution >= 3 and int(solution) % 2 == 1

labels = list(children)
collisions = [(a,b) for i,a in enumerate(labels) for b in labels[i+1:] if same_at_odd_domain(children[a],children[b])]
assert not collisions
assert len(children) == 18

def step(state,letter): return T[state][0 if letter == 'E' else 1]
def repeat(state,letter,n):
    for _ in range(n): state = step(state,letter)
    return state

def symbolic_state(comp):
    states = {0}
    traces = []
    for a,b in comp:
        if a == 0:
            states = {repeat(s,'E',b) for s in states}
        else:
            assert a == 1 and len(states) == 1
            start = repeat(next(iter(states)),'E',3+b)
            orbit = []
            s = start
            while s not in orbit:
                orbit.append(s)
                s = repeat(s,'E',2)
            traces.append({'base_exponent':3+b,'EE_orbit':orbit,'returns_to':s})
            states = set(orbit)
        states = {step(s,'N') for s in states}
    return {'states':sorted(states), 'P':states <= P, 'N':not bool(states & P), 'parameter_orbits':traces}

def show(comp):
    def atom(x):
        a,b=x
        return str(b) if a==0 else 'd' + (f'+{b}' if b>0 else str(b) if b<0 else '')
    return '('+','.join(map(atom,comp))+')'

# These are individually specified replies, not a generated next layer.
replies = {
    'D2': trim(children['D2'][1:]),
    'M56': children['M56'][:4] + (add(children['M56'][4],children['M56'][5]),) + children['M56'][6:],
    'M67': children['M67'][:4] + (add(children['M67'][4],children['M67'][5]),) + children['M67'][6:],
    'M78': children['M78'][:6] + (add(children['M78'][6],children['M78'][7]),),
    'M89': children['M89'][:-1],
}
assert replies['D2'] == (one,)*4+(d,one,one)
assert replies['M56'] == replies['M67'] == (one,)*4+((1,2),one,one)
assert replies['M78'] == (one,)*6+((1,2),)
assert replies['M89'] == (one,)*6+(d,)

out = {
    'scope':'one named symbolic parent, 18 distinct children, five specified reply identities; no SG evaluation',
    'domain':'odd d>=3',
    'dfa_sha256':hashlib.sha256(DFA.read_bytes()).hexdigest(),
    'operation_count':len(children), 'collision_pairs':collisions,
    'rows':[{ 'label':k, 'child':show(v), **symbolic_state(v), 'fixed_reply':show(replies[k]) if k in replies else None} for k,v in children.items()],
}
print(json.dumps(out,ensure_ascii=False,indent=2))

#!/usr/bin/env python3
"""Three exact A edges and one all-odd DFA identity; no SG computation."""
import ast
import hashlib
from pathlib import Path

base = Path(__file__).parent
raw = (base/'sources'/'crim4_family_automaton_check.py').read_bytes()
assert hashlib.sha256(raw).hexdigest() == '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
for node in ast.parse(raw).body:
    if isinstance(node, ast.Assign) and any(isinstance(t,ast.Name) and t.id == 'TRANSITIONS' for t in node.targets):
        trans = ast.literal_eval(node.value)

def run(q,word):
    for letter in word:
        q = trans[q][0 if letter == 'E' else 1]
    return q

def C(n):
    return (0,n)

p = (1,0)
A = tuple(C(n) for n in (1,1,0,1,1)) + (p,C(1))
D2 = A[:1] + (C(0),) + A[2:]
M23 = A[:1] + ((A[1][0]+A[2][0], A[1][1]+A[2][1]),) + A[3:]
drop = A[:-1]
assert D2 == tuple(C(n) for n in (1,0,0,1,1)) + (p,C(1))
assert M23 == tuple(C(1) for _ in range(4)) + (p,C(1))
assert drop == tuple(C(n) for n in (1,1,0,1,1)) + (p,)
print('A_D2',D2)
print('A_M23',M23)
print('A_drop',drop)
q = run(0,'EN'*4)
r = run(q,'EEE')
s = run(r,'NEN')
assert (q,r,run(r,'EE'),s) == (10,4,4,2)
print('A_M23_ZERO_IDENTITY', {'u':'ENENENEN','q':q,'seed_exponent':3,'r':r,'EE_r':run(r,'EE'),'v':'NEN','final_state':s})
print('Three literal edges and the all-odd DFA identity completed.')

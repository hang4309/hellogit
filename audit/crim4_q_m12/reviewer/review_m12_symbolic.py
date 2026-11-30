"""Independent narrow symbolic review of the two frozen M12 manuscripts.

No SG evaluator, parameter sampling, recursive game expansion, imported old
checker, or CI. The only generated children are four named one-step tables
and one fixed base table; replies are individually specified moves.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('--repo', type=Path, required=True)
parser.add_argument('--main-proof', type=Path, required=True)
parser.add_argument('--aux-proof', type=Path, required=True)
args = parser.parse_args()
HEAD = 'e3bf7bd655826ed87601ad3cf81e2b456bc33f2b'
expected_hashes = {
    'main': '888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7',
    'aux': '6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3',
}

def record(label, **fields):
    print(json.dumps({'check': label, **fields}, ensure_ascii=False), flush=True)

for name, path in [('main', args.main_proof), ('aux', args.aux_proof)]:
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    record('frozen manuscript', name=name, path=str(path), actual=actual,
           expected=expected_hashes[name])
    assert actual == expected_hashes[name]

def source(path):
    return subprocess.check_output(['git', 'show', f'{HEAD}:{path}'], cwd=args.repo)

source_hashes = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_SIX_LEFT_EVEN_BASE.md': 'ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26',
    'CRIM4_Q_SIX_LEFT_EVEN_ROW.md': '6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
    'CRIM4_Q_SIX_LEFT_G_RESPONSE.md': '682f2cbb7454956a2b92b4fff56297f7535d0f51586f5c87ba4fa8797e54d6de',
    'CRIM4_Q_SIX_LEFT_MIDDLE_ONE_SUPPORT.md': '78b71ee220b1d25ed030a037b73f5781382ca632e3ece026574ea12bacbfc37c',
    'CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md': '73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74',
    'CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md': '42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec',
}
for name, expected in source_hashes.items():
    actual = hashlib.sha256(source('research/' + name)).hexdigest()
    record('fixed source identity', path='research/' + name, actual=actual,
           expected=expected, matches=actual == expected)
    assert actual == expected

# Literal data only: match an independently transcribed table to the fixed
# source AST. No part of the old module is imported or executed.
DELTA = (
    (1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
    (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9),
)
ACCEPT = {0,1,2,4,10,14,16}
tree = ast.parse(source('research/crim4_family_automaton_check.py'))
assignments = {n.targets[0].id: n.value for n in tree.body
               if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
assert ast.literal_eval(assignments['TRANSITIONS']) == DELTA
assert ast.literal_eval(assignments['ACCEPTING'].args[0]) == ACCEPT
record('DFA literal identity', states=len(DELTA), accepting=sorted(ACCEPT))

# Affine coordinate a*h+b, integer h>=0. All symbolic families here have
# exactly one varying coordinate, coefficient 2.
def f(n):
    return n if isinstance(n, tuple) else (0,n)

def pos(*xs):
    return tuple(f(x) for x in xs)

def add(a,b):
    return (a[0]+b[0], a[1]+b[1])

def dec(a):
    assert a[0]>=0 and a[1]>0
    return (a[0],a[1]-1)

def norm(p):
    while p and p[0] == (0,0):
        p = p[1:]
    return p

def one_move(p,label):
    if label == 'drop':
        return norm(p[:-1])
    if label.startswith('D'):
        i = int(label[1:])-1
        return norm(p[:i]+(dec(p[i]),)+p[i+1:])
    i,j = int(label[1])-1,int(label[2])-1
    assert j == i+1
    return norm(p[:i]+(add(p[i],p[j]),)+p[j+1:])

def complete_one_step(p):
    # No recursive call. Exactly the three composition-operation types.
    result = {}
    for i,x in enumerate(p):
        assert x[0]>=0 and x[1]>=0
        if x != (0,0):
            assert x[1]>0, 'parent positivity must hold at every h>=0'
            label = 'D'+str(i+1)
            result[label] = one_move(p,label)
    for i in range(len(p)-1):
        label = 'M'+str(i+1)+str(i+2)
        result[label] = one_move(p,label)
    result['drop'] = one_move(p,'drop')
    return result

def collision_domain(p,q):
    if len(p)!=len(q):
        return 'empty'
    h = None
    for (a,b),(c,d) in zip(p,q):
        if a==c:
            if b!=d:
                return 'empty'
        else:
            candidate = Fraction(d-b,a-c)
            if h is not None and candidate!=h:
                return 'empty'
            h = candidate
    if h is None:
        return 'all h>=0'
    return str(h) if h>=0 and h.denominator==1 else 'empty'

def advance(state,letter,count=1):
    for _ in range(count):
        state = DELTA[state][0 if letter=='E' else 1]
    return state

def exact_state(p):
    state = 0
    identity = None
    for i,(a,b) in enumerate(p):
        assert b>=0
        before = state
        state = advance(state,'E',b)
        if a:
            assert a==2 and identity is None
            after_pair = advance(state,'E',2)
            identity = {'prefix_state': before, 'minimum_exponent': b,
                        'state_after_minimum': state, 'state_after_EE': after_pair}
            assert after_pair == state
        state = advance(state,'N')
    return state,identity

E=(2,2)   # c=2+2h
E1=(2,1)
E3=(2,3)
E4=(2,4)
O=(2,3)   # d=3+2h

tables = {
 'M0': (pos(2,1,2,0), {
  'D1':pos(1,1,2,0),'D2':pos(2,0,2,0),'D3':pos(2,1,1,0),
  'M12':pos(3,2,0),'M23':pos(2,3,0),'M34':pos(2,1,2),'drop':pos(2,1,2)},
  {k:2 for k in ['D1','D2','D3','M12','M23','M34','drop']}, {('M34','drop')}),
 'M_even': (pos(2,1,2,E), {
  'D1':pos(1,1,2,E),'D2':pos(2,0,2,E),'D3':pos(2,1,1,E),'D4':pos(2,1,2,E1),
  'M12':pos(3,2,E),'M23':pos(2,3,E),'M34':pos(2,1,E4),'drop':pos(2,1,2)},
  {'D1':2,'D2':2,'D3':2,'D4':8,'M12':2,'M23':2,'M34':2,'drop':2}, set()),
 'C_even': (pos(2,1,1,2,E), {
  'D1':pos(1,1,1,2,E),'D2':pos(2,0,1,2,E),'D3':pos(2,1,0,2,E),
  'D4':pos(2,1,1,1,E),'D5':pos(2,1,1,2,E1),
  'M12':pos(3,1,2,E),'M23':pos(2,2,2,E),'M34':pos(2,1,3,E),
  'M45':pos(2,1,1,E4),'drop':pos(2,1,1,2)},
  {'D1':9,'D2':2,'D3':2,'D4':2,'D5':8,'M12':2,'M23':2,'M34':2,'M45':2,'drop':2},set()),
 'A_even': (pos(2,1,0,1,1,E), {
  'D1':pos(1,1,0,1,1,E),'D2':pos(2,0,0,1,1,E),
  'D4':pos(2,1,0,0,1,E),'D5':pos(2,1,0,1,0,E),'D6':pos(2,1,0,1,1,E1),
  'M12':pos(3,0,1,1,E),'M23':pos(2,1,1,1,E),'M34':pos(2,1,1,1,E),
  'M45':pos(2,1,0,2,E),'M56':pos(2,1,0,1,E3),'drop':pos(2,1,0,1,1)},
  {'D1':9,'D2':2,'D4':2,'D5':2,'D6':8,'M12':2,'M23':2,'M34':2,'M45':2,'M56':2,'drop':2},
  {('M23','M34')}),
 'W_odd': (pos(2,1,1,1,1,O), {
  'D1':pos(1,1,1,1,1,O),'D2':pos(2,0,1,1,1,O),
  'D3':pos(2,1,0,1,1,O),'D4':pos(2,1,1,0,1,O),
  'D5':pos(2,1,1,1,0,O),'D6':pos(2,1,1,1,1,E),
  'M12':pos(3,1,1,1,O),'M23':pos(2,2,1,1,O),
  'M34':pos(2,1,2,1,O),'M45':pos(2,1,1,2,O),
  'M56':pos(2,1,1,1,E4),'drop':pos(2,1,1,1,1)},
  {'D1':14,'D2':2,'D3':8,'D4':2,'D5':8,'D6':2,'M12':8,'M23':8,'M34':2,'M45':8,'M56':2,'drop':5},
  set()),
}
for name,(parent,expected,states,duplicates) in tables.items():
    actual=complete_one_step(parent)
    record('operation table', family=name, raw_operations=len(actual),
           distinct_children=len(set(actual.values())), matches=actual==expected)
    assert actual==expected
    found=set()
    for a,b in itertools.combinations(actual,2):
        domain=collision_domain(actual[a],actual[b])
        if domain!='empty':
            record('collision',family=name,left=a,right=b,domain=domain)
            assert domain=='all h>=0'
            found.add((a,b))
    assert found==duplicates
    for label,child in actual.items():
        state,identity=exact_state(child)
        record('uniform DFA row',family=name,row=label,tuple_affine=child,
               final_state=state,expected_state=states[label],
               accepting=state in ACCEPT,exponent_identity=identity)
        assert state==states[label]

def reply(family,label,operation,target,source_name):
    start=tables[family][1][label]
    observed=one_move(start,operation)
    record('literal reply',family=family,row=label,operation=operation,
           observed=observed,expected=target,target_source=source_name)
    assert observed==target

reply('M_even','D4','D4',pos(2,1,2,(2,0)),'strict M even induction; M0 at h=0')
reply('C_even','D1','M12',pos(2,1,2,E),'proved M_even')
reply('C_even','D5','D5',pos(2,1,1,2,(2,0)),'strict C even induction; accepted C0 at h=0')
reply('A_even','D1','M12',pos(2,0,1,1,E),'fixed V_even, even c>=2')
reply('A_even','D6','D6',pos(2,1,0,1,1,(2,0)),'strict A even induction; accepted A0 at h=0')
reply('W_odd','D3','D6',pos(2,1,0,1,1,E),'new A_even at d-1>=2')
reply('W_odd','D5','D6',pos(2,1,1,1,0,E),'fixed G_even at d-1>=2')
reply('W_odd','M12','D5',pos(3,1,1,1,E),'fixed R_even at d-1>=2')
reply('W_odd','M23','D4',pos(2,2,1,0,O),'fixed Y_odd at unchanged d>=3')
reply('W_odd','M45','D5',pos(2,1,1,2,E),'new C_even at d-1>=2')

T=pos(2,1,1,1,1,O,1)
L=pos(2,1,1,1,1,O,1,1)
parent=pos(1,1,1,1,1,1,O,1,1)
assert one_move(T,'drop')==tables['W_odd'][0]
assert one_move(parent,'M12')==L
record('application edges', T_drop='W_odd', parent_M12='L',
       domain='all odd d>=3', uses_fixed_iff=True)

old_eight={'D1','D2','D9','M56','M67','M78','M89','drop'}
all_labels={f'D{i}' for i in range(1,10)}|{f'M{i}{i+1}' for i in range(1,9)}|{'drop'}
odd5_closed=old_eight|{'D7','M12'}
odd3_closed=old_eight|{'M12'}
assert all_labels-odd5_closed=={'D3','D4','D5','D6','D8','M23','M34','M45'}
assert all_labels-odd3_closed=={'D3','D4','D5','D6','D7','D8','M23','M34','M45'}
record('scope ledger',odd_at_least_5_open=sorted(all_labels-odd5_closed),
       d3_open=sorted(all_labels-odd3_closed))
record('scope', SG_evaluations=0,parameter_samples=0,recursive_expansions=0,
       old_checker_executions=0,CI_runs=0,
       note='Only named affine one-step tables, specified moves, exact finite-state identities and hashes.')

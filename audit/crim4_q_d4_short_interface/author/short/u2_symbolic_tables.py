#!/usr/bin/env python3
"""Finite named one-step tables only. No SG values, recursion, or parameter sweeps."""
import ast
import hashlib
import itertools
import json
import pathlib
import subprocess

ROOT = pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT = pathlib.Path(__file__).parent
FIXED = 'b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
SOURCE_NAMES = [
    'CRIM4_COMPOSITION_GAME.md',
    'crim4_family_automaton_check.py',
    'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
    'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
    'CRIM4_Q_TERMINAL_TWO_SUPPORT.md',
    'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md',
    'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md',
    'CRIM4_Q_SIX_LEFT_D4_ODD_B.md',
]

def source(name):
    command = ['git', 'show', f'{FIXED}:research/{name}']
    p = subprocess.run(command, cwd=ROOT, capture_output=True)
    evidence = OUT / 'sources'
    evidence.mkdir(exist_ok=True)
    (evidence / name).write_bytes(p.stdout)
    (evidence / (name + '.stderr')).write_bytes(p.stderr)
    (evidence / (name + '.command.json')).write_text(json.dumps(command) + '\n')
    (evidence / (name + '.exit')).write_text(str(p.returncode) + '\n')
    if p.returncode:
        raise RuntimeError((command, p.returncode, p.stderr.decode()))
    return p.stdout

sources = {name: source(name) for name in SOURCE_NAMES}
for name, raw in sources.items():
    print('SOURCE', name, hashlib.sha256(raw).hexdigest())

# Read two data literals from the accepted source; never import or execute it.
tree = ast.parse(sources['crim4_family_automaton_check.py'])
for node in tree.body:
    if isinstance(node, ast.Assign):
        names = [x.id for x in node.targets if isinstance(x, ast.Name)]
        if 'TRANSITIONS' in names:
            transitions = ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            assert isinstance(node.value, ast.Call)
            assert isinstance(node.value.func, ast.Name) and node.value.func.id == 'frozenset'
            accepting = frozenset(ast.literal_eval(node.value.args[0]))

def delta(state, word):
    for letter in word:
        state = transitions[state][0 if letter == 'E' else 1]
    return state

def C(n):
    return (0, n)

p = (1, 0)

def A(*entries):
    return tuple(C(x) if isinstance(x, int) else x for x in entries)

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def string(entries):
    parts = []
    for a,b in entries:
        if a == 0:
            parts.append(str(b))
        elif a == 1:
            parts.append('p' + (f'+{b}' if b > 0 else str(b) if b < 0 else ''))
        else:
            parts.append(f'{a}p{b:+d}')
    return '(' + ','.join(parts) + ')'

def one_step(entries, lower):
    # These affine coordinates are nondecreasing; their least value decides positivity.
    raw = []
    for i,(a,b) in enumerate(entries):
        if a*lower+b > 0:
            child = list(entries)
            child[i] = (a,b-1)
            while child and child[0] == C(0):
                child.pop(0)
            raw.append((f'D{i+1}', tuple(child)))
    for i in range(len(entries)-1):
        raw.append((f'M{i+1}{i+2}', entries[:i] + (add(entries[i],entries[i+1]),) + entries[i+2:]))
    raw.append(('drop', entries[:-1]))
    grouped = {}
    for label, child in raw:
        grouped.setdefault(child, []).append(label)
    return raw, grouped

def collision(x, y, lower, parity):
    if len(x) != len(y):
        return None
    candidate = None
    for (a,b),(c,d) in zip(x,y):
        if a == c:
            if b != d:
                return None
        else:
            num, den = d-b, a-c
            if num % den:
                return None
            v = num // den
            if candidate is not None and candidate != v:
                return None
            candidate = v
    if candidate is None:
        return 'identical'
    if candidate >= lower and (parity is None or candidate % 2 == parity):
        return candidate
    return None

def profile(entries, seed):
    variable = [i for i,(a,b) in enumerate(entries) if a]
    assert len(variable) <= 1
    if not variable:
        word = ''.join('E'*b+'N' for a,b in entries)
        return {'word':word,'state':delta(0,word)}
    i = variable[0]
    a,b = entries[i]
    assert a == 1 and seed+b >= 0
    prefix = ''.join('E'*v+'N' for c,v in entries[:i])
    tail = 'N' + ''.join('E'*v+'N' for c,v in entries[i+1:])
    q = delta(0,prefix)
    r = delta(q,'E'*(seed+b))
    fixed = delta(r,'EE') == r
    s = delta(r,tail)
    return {'u':prefix,'q':q,'seed_exp':seed+b,'r':r,'EE_fixed':fixed,'v':tail,'state':s,'P':s in accepting}

# Exactly two further named tables, with no recursive child expansion.
tables = [
    ('E3_positive', A(1,0,0,0,1,p),1,None,False),
    ('V_even', A(1,0,0,0,1,p,1),2,0,True),
]
for name, entries, lower, parity, use_profile in tables:
    raw, grouped = one_step(entries,lower)
    print('\nTABLE',name,string(entries),'lower',lower,'parity',parity)
    print('raw_operations',len(raw),'distinct_children',len(grouped))
    for child,labels in grouped.items():
        prof=profile(child,lower) if use_profile else None
        if prof is not None:
            assert prof.get('EE_fixed',True), (name,labels,prof)
        print(','.join(labels),string(child),json.dumps(prof,sort_keys=True) if use_profile else '')
    pairs=list(itertools.combinations(grouped,2))
    for x,y in pairs:
        result=collision(x,y,lower,parity)
        assert result is None,(name,string(x),string(y),result)
    print('affine_distinct_row_comparisons',len(pairs),'additional_collisions',0)

literal_edges=[
    ('U2_D4', A(1,0,0,1,1,p,1),'D4',A(1,0,0,0,1,p,1),2),
    ('V_D6_child_D1', A(1,0,0,0,1,(1,-1),1),'D1',A(1,(1,-1),1),2),
    ('V_D7_child_D1', A(1,0,0,0,1,p,0),'D1',A(1,p,0),2),
    ('V_merged_child_D4', A(1,0,0,1,p,1),'D4',A(1,0,0,0,p,1),2),
]
for name,start,operation,target,lower in literal_edges:
    raw,grouped=one_step(start,lower)
    options=dict(raw)
    assert operation in options and options[operation] == target,(name,options)
    print('LITERAL_EDGE',name,string(start),operation,string(target))
print('\nCompleted two new named one-step tables and four literal reply identities.')
print('No positive SG value is assigned by this script.')

#!/usr/bin/env python3
"""Exact one-layer affine bookkeeping, not a Grundy evaluator."""
import argparse
import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--repo', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
tree = ast.parse((args.repo / 'research/crim4_family_automaton_check.py').read_text())
trans = next(ast.literal_eval(n.value) for n in tree.body
             if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name)
             and t.id == 'TRANSITIONS' for t in n.targets))
accept = {0, 1, 2, 4, 10, 14, 16}
x = (1, 0)


def pos(*xs):
    return tuple(t if isinstance(t, tuple) else (0, t) for t in xs)


def txt(p):
    def term(t):
        a, b = t
        return str(b) if not a else 't' + (f'+{b}' if b > 0 else str(b) if b else '')
    return '(' + ','.join(map(term, p)) + ')'


def steps(p, low):
    out = {}
    for i, (a, b) in enumerate(p):
        if a * low + b > 0:
            q = p[:i] + ((a, b-1),) + p[i+1:]
            while q and q[0] == (0, 0):
                q = q[1:]
            out[f'D{i+1}'] = q
    for i in range(len(p)-1):
        u, v = p[i:i+2]
        out[f'M{i+1}{i+2}'] = p[:i] + ((u[0]+v[0], u[1]+v[1]),) + p[i+2:]
    out['drop'] = p[:-1]
    return out


def collision(p, q, low):
    if len(p) != len(q):
        return None
    fixed = None
    for (a, b), (c, d) in zip(p, q):
        if a == c:
            if b != d:
                return None
        else:
            value = Fraction(d-b, a-c)
            if fixed is not None and fixed != value:
                return None
            fixed = value
    if fixed is None:
        return 'all'
    return str(fixed) if fixed.denominator == 1 and fixed >= low and (fixed-low) % 2 == 0 else None


def run(word, state=0):
    for ch in word:
        state = trans[state][ch == 'N']
    return state


def profile(p, low):
    inds = [i for i, t in enumerate(p) if t[0]]
    if not inds:
        w = ''.join('E'*t[1]+'N' for t in p)
        return {'word': w, 'state': run(w)}
    assert len(inds) == 1
    i = inds[0]
    assert p[i][0] == 1
    u = ''.join('E'*t[1]+'N' for t in p[:i])
    v = 'N' + ''.join('E'*t[1]+'N' for t in p[i+1:])
    seed = low + p[i][1]
    assert seed >= 0
    q = run(u)
    r = run('E'*seed, q)
    orbit = []
    state = r
    while state not in orbit:
        orbit.append(state)
        state = run('EE', state)
    return {'u':u, 'q':q, 'seed':seed, 'orbit':orbit, 'repeat_index':orbit.index(state),
            'v':v, 'states': [run(v, s) for s in orbit]}


R = pos(2,0,0,0,x)
L = pos(1,1,0,0,0,x)
V = pos(2,1,0,0,0,x)
B = pos(2,1,0,0,1,x)
cases = {'R_even':(R,2,7,4), 'L_even':(L,2,9,6),
         'V_even':(V,2,9,6), 'V_odd':(V,3,9,6), 'B_odd':(B,3,10,8)}
tables = {}
pair_count = 0
for name, (p, low, raw, distinct) in cases.items():
    st = steps(p, low)
    grouped = {}
    for label, child in st.items():
        grouped.setdefault(child, []).append(label)
    assert len(st) == raw and len(grouped) == distinct, name
    rows = list(grouped)
    for i, a in enumerate(rows):
        for b in rows[i+1:]:
            pair_count += 1
            assert collision(a,b,low) is None, (name,txt(a),txt(b))
    tables[name] = [{'ops':ls,'tuple':txt(p),'profile':profile(p,low)} for p,ls in grouped.items()]

zero_rows = [('R_even','drop'),('V_even','D2'),('V_even','M12'),('V_even','M23'),
             ('V_even','drop'),('V_odd','drop'),('B_odd','D1'),('B_odd','D2'),
             ('B_odd','D6'),('B_odd','M12'),('B_odd','M23'),('B_odd','M56')]
profiles = []
for name, label in zero_rows:
    p, low, _, _ = cases[name]
    pr = profile(steps(p,low)[label], low)
    assert all(s in accept for s in pr.get('states',[pr.get('state')]))
    profiles.append({'table':name,'op':label,**pr})

replies = [
    ('A_odd to R',pos(2,0,0,0,0,x),'M12',R,3),
    ('C_odd to R',pos(3,0,0,0,x),'D1',R,3),
    ('E_odd to Crow',pos(2,1,0,0,x),'D1',pos(1,1,0,0,x),3),
    ('K to B',pos(1,1,1,0,0,1,x),'M12',B,3),
    ('V89 to K',pos(1,1,1,0,0,1,x,2),'drop',pos(1,1,1,0,0,1,x),3),
    ('V78 to shifted K',pos(1,1,1,0,0,1,(1,1),1),'M78',pos(1,1,1,0,0,1,(1,2)),3),
]
for name,p,label,q,low in replies:
    assert steps(p,low)[label] == q, name


def word(p):
    return ''.join('E'*t+'N' for t in p)


conjugates = [((1,1,0,0,0),(4,1)),((2,1,0,0,0,0),(5,1,0)),
              ((2,1,0,0,1),(1,3,1,0))]
for p, q in conjugates:
    assert word(p)[::-1].translate(str.maketrans('EN','NE')) == word(q)

sources = ['CRIM4_COMPOSITION_GAME.md','CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
           'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
           'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','crim4_family_automaton_check.py']
hashes = {name:hashlib.sha256((args.repo/'research'/name).read_bytes()).hexdigest() for name in sources}
result = {'scope':'exact affine one-step tables, DFA orbits, specified edges and conjugations; no SG evaluation',
          'source_sha256':hashes,'tables':tables,'raw_operations':44,'distinct_rows':30,
          'affine_pairs':pair_count,'zero_profiles':profiles,'legal_edges':[r[0] for r in replies],
          'fixed_conjugations':conjugates}
args.output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['scope','raw_operations','distinct_rows','affine_pairs']},indent=2))
print('| Row | u | q | seed | r with EE fixed | v | s |')
print('|---|---|---:|---:|---:|---|---:|')
for p in profiles:
    if 'u' in p:
        assert len(p['orbit']) == 1, p
        print(f"| {p['table']} {p['op']} | `{p['u']}` | {p['q']} | {p['seed']} | {p['orbit'][0]} | `{p['v']}` | {p['states'][0]} |")

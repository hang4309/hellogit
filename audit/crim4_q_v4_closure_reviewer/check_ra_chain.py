#!/usr/bin/env python3
"""Independent finite-syntax audit of the frozen R/A chain.

Inputs are arbitrary affine parameters, never enumerated values. This script
does not evaluate Grundy values, recurse on games, import old tests, or generate
the accepted old eighteen-child v4 ledger. Positive theorem statements are
accepted only on their independently reviewed fixed-source domains.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import itertools
import json
import re
import subprocess

ap = argparse.ArgumentParser()
ap.add_argument('--repo', type=Path, required=True)
ap.add_argument('--hk-proof', type=Path, required=True)
ap.add_argument('--r-proof', type=Path, required=True)
ap.add_argument('--a-proof', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
args = ap.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
HEAD = '064d7b7d2f1e389a07e329b8e4357ba1e5895bed'
EXPECTED = {
    'HK': '95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668',
    'R': '1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67',
    'A': 'f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43',
}
observed = {'fixed_commit': HEAD, 'proof_hashes': {}, 'source_manifests': {},
            'complete_children': {}, 'replies': [], 'dfa': {}, 'domains': [],
            'method': 'exact affine h>=0 syntax and finite DFA transformations',
            'prohibited_computations_used': []}
drafts = {}
for name, path in [('HK', args.hk_proof), ('R', args.r_proof), ('A', args.a_proof)]:
    data = path.read_bytes()
    digest = sha256(data).hexdigest()
    assert digest == EXPECTED[name], (name, digest)
    observed['proof_hashes'][name] = digest
    drafts[name] = data.decode()
    if name != 'HK':
        (args.out / f'frozen_{name}_draft.md').write_bytes(data)

# Hash only the immutable fixed commit, so later repository status edits do
# not silently substitute a different theorem document.
for name in ['R', 'A']:
    manifest = re.findall(r'\|\s*`?(research/[^`|\s]+\.md)`?\s*\|\s*`?([0-9a-f]{64})`?\s*\|', drafts[name])
    assert len(manifest) == 9, (name, len(manifest))
    observed['source_manifests'][name] = {}
    for path, expected in manifest:
        data = subprocess.check_output(['git', 'show', f'{HEAD}:{path}'], cwd=args.repo)
        actual = sha256(data).hexdigest()
        assert actual == expected, (name, path, actual, expected)
        observed['source_manifests'][name][path] = actual

@dataclass(frozen=True, order=True)
class Aff:
    a: int
    b: int
    def __add__(self, other):
        other = af(other)
        return Aff(self.a + other.a, self.b + other.b)
    def __sub__(self, other):
        other = af(other)
        return Aff(self.a - other.a, self.b - other.b)
    def __str__(self):
        return str(self.b) if self.a == 0 else f'{self.a}h{self.b:+d}'

def af(x):
    return x if isinstance(x, Aff) else Aff(0, x)
def p(*xs):
    return tuple(af(x) for x in xs)
def show(xs):
    return '(' + ','.join(map(str, xs)) + ')'
def canon(xs):
    xs = tuple(xs)
    while xs and xs[0] == af(0):
        xs = xs[1:]
    return xs
def op(xs, kind, i=None):
    xs = list(xs)
    if kind == 'D':
        assert xs[i].a >= 0 and xs[i].b > 0
        xs[i] = xs[i] - 1
    elif kind == 'M':
        assert 0 <= i < len(xs)-1
        xs[i:i+2] = [xs[i] + xs[i+1]]
    elif kind == 'F':
        assert xs
        xs.pop()
    else:
        raise AssertionError(kind)
    return canon(xs)
def all_moves(xs):
    result = {}
    for i, x in enumerate(xs):
        assert x.a >= 0 and x.b >= 0 and (x.b > 0 or x.a == 0)
        if x.b > 0:
            result[f'D{i+1}'] = op(xs, 'D', i)
    for i in range(len(xs)-1):
        result[f'M{i+1},{i+2}'] = op(xs, 'M', i)
    result['F'] = op(xs, 'F')
    return result
def collision(x, y):
    if len(x) != len(y):
        return None
    candidate = None
    for a, b in zip(x, y):
        delta = a-b
        if delta.a == 0:
            if delta.b:
                return None
        else:
            h = Fraction(-delta.b, delta.a)
            if candidate is not None and candidate != h:
                return None
            candidate = h
    if candidate is None:
        return 'identical'
    return candidate if candidate >= 0 and candidate.denominator == 1 else None
def complete(name, source, expected):
    raw = all_moves(source)
    actual = set(raw.values())
    assert actual == set(expected), (name, actual-set(expected), set(expected)-actual)
    for x, y in itertools.combinations(actual, 2):
        assert collision(x, y) is None, (name, show(x), show(y), collision(x, y))
    groups = {}
    for move, child in raw.items():
        groups.setdefault(show(child), []).append(move)
    observed['complete_children'][name] = {
        'source': show(source), 'raw_operations': len(raw), 'distinct': len(actual),
        'children_and_aliases': groups, 'parameter_collisions': [],
    }
    return actual
def reply(label, child, kind, i, target, theorem):
    actual = op(child, kind, i)
    assert actual == target, (label, show(actual), show(target))
    observed['replies'].append({'label': label, 'child': show(child),
                               'operation': f'{kind}:{i}', 'target': show(target),
                               'value_source': theorem})
def domain(name, x, minimum, parity, theorem):
    assert x.a >= 0 and x.a % 2 == 0 and x.b >= minimum and x.b % 2 == parity
    observed['domains'].append({'name': name, 'expression': str(x),
                               'minimum': minimum, 'parity': parity, 'theorem': theorem})
def length(xs):
    return sum(xs, af(len(xs)))

S=p(1,1); D=p(2,0); R=p(3,1); C=p(1,1,0,0); A=p(1,1,1,1)
c=Aff(2,4); d=Aff(2,5)
def rp(*xs): return R+p(*xs)
def aprefix(*xs): return A+p(*xs)

# Fixed Old Lemma 1 fragment; the only initial-state fact used is EE -> 2.
delta={2:{'E':4,'N':5},4:{'E':2,'N':8},5:{'E':8,'N':2},8:{'E':5,'N':5}}
assert all(delta[delta[s]['E']]['E'] == s for s in delta)
assert all(delta[s][a] in delta for s in delta for a in 'EN')
def erun(state, x):
    assert x.a >= 0 and x.b >= 0 and x.a % 2 == 0
    return state if x.b % 2 == 0 else delta[state]['E']
def dfa(xs):
    assert xs[0].b >= 2
    state=2
    for i, x in enumerate(xs):
        state=erun(state, x-2 if i == 0 else x)
        state=delta[state]['N']
    return state
def pcheck(label, xs):
    state=dfa(xs)
    assert state == 2, (label, show(xs), state)
    observed['dfa'][label]={'composition':show(xs),'final_state':state}
def protected(label, xs, start, terminal_zero_count, parity):
    assert xs[0].b >= start
    assert xs[-terminal_zero_count:] == p(*([0]*terminal_zero_count))
    n=length(xs)
    assert n.a % 2 == 0 and n.b % 2 == parity
    observed.setdefault('protected_ends',{})[label]={'composition':show(xs), 'length':str(n),
        'initial_E_minimum':start, 'terminal_zero_count':terminal_zero_count,'length_parity':parity}

# R-prefix children for arbitrary suffix, independently specified in the draft.
def r_prefix(suffix):
    a,*tail=suffix
    return [p(2,1,a)+tuple(tail),p(3,0,a)+tuple(tail),p(4,a)+tuple(tail),p(3,a+1)+tuple(tail)]
def r_prefix_replies(label, suffix, fact):
    ch=r_prefix(suffix)
    a,*tail=suffix
    for k,(kind,i,target) in enumerate([('D',0,S+suffix),('D',0,D+suffix),
             ('M',0,p(a+4)+tuple(tail)),('M',0,p(a+4)+tuple(tail))]):
        reply(f'{label}_prefix_{k+1}',ch[k],kind,i,target,fact)

# R terminal-two t=1 and t=2: complete immediate sets, not a game tree.
T1suffix=[p(d-1,1,2),p(d,0,2),p(d,1,1),p(d+1,2),p(d,3),p(d,1)]
T2suffix=[p(d-1,1,1,2),p(d,0,1,2),p(d,1,0,2),p(d,1,1,1),
          p(d+1,1,2),p(d,2,2),p(d,1,3),p(d,1,1)]
complete('R_T1',rp(d,1,2),r_prefix(p(d,1,2))+[R+x for x in T1suffix])
complete('R_T2',rp(d,1,1,2),r_prefix(p(d,1,1,2))+[R+x for x in T2suffix])
for i,x in enumerate(T1suffix):
    if i != 2: pcheck(f'R_T1_suffix_{i+1}',R+x)
for i,x in enumerate(T2suffix[:6]): pcheck(f'R_T2_suffix_{i+1}',R+x)
for label,suffix in [('T1',p(d,1,2)),('T2',p(d,1,1,2))]:
    for i,x in enumerate(r_prefix(suffix)): pcheck(f'R_{label}_prefix_{i+1}',x)
prefix_states=[dfa(p(2,1)),dfa(p(3,0)),dfa(p(4))]
assert prefix_states == [5,5,5]
assert delta[erun(5,d)]['N'] == 5
assert delta[erun(8,d+1)]['N'] == 5
assert delta[delta[5]['E']]['N'] == 5  # (EN)^t fixes 5 for every t>=0.
assert delta[erun(5,af(2))]['N'] == 2
observed['uniform_T_prefix_identity']={'three_prefix_states':prefix_states,
    'fourth_prefix_state':dfa(p(3)), 'after_odd_or_even_spike':5,
    'EN_fixed_state':5, 'terminal_EEN_state':2, 't_domain':'all integers t>=0'}
pcheck('R_L_lower_bound_zero',rp(d,1))
reply('R_L_lower_bound_one',rp(d,1,1),'D',4,rp(d,1,0),'Old Theorem 3; n=1')
reply('R_T2_seventh_child_not_one',rp(d,1,3),'D',4,rp(d,1,2),'new R T1=1')

# R NN witness, also used as the first stage of A's restricted lift.
RW=rp(c,2,0)
RW_suffix=[p(c-1,2,0),p(c,1,0),p(c+2,0),p(c,2)]
rw_children=complete('R_NN_W',RW,r_prefix(p(c,2,0))+[R+x for x in RW_suffix])
for i,x in enumerate(sorted(rw_children)): pcheck(f'R_NN_child_{i+1}',x)
assert all_moves(RW)['M4,5'] == all_moves(RW)['F'] == rp(c,2)
assert length(RW) == c+11
r_prefix_replies('R_W',p(c,2,0),'fixed bare/S/D W=1')
for i,x in enumerate(RW_suffix):
    pcheck(f'bare_W_suffix_{i+1}',x)
    if i < 3:
        protected(f'bare_W_protected_{i+1}',x,2,1,0)
        assert length(x)==c+4

# Short R E, complete ten-child set and each no-two reply.
RE_suffix=[p(c-1,2,1),p(c,1,1),p(c,2,0),p(c+2,1),p(c,3),p(c,2)]
complete('R_E',rp(c,2,1),r_prefix(p(c,2,1))+[R+x for x in RE_suffix])
r_prefix_replies('R_E',p(c,2,1),'fixed bare/S/D E=2')
reply('R_E_central_decrement',R+RE_suffix[0],'D',1,p(3,0,c-1,2,1),'approved H_(c-1)=2')
reply('R_E_two_decrement',R+RE_suffix[1],'D',3,rp(c,0,1),'fixed R F_(c,1)(0)=2')
reply('R_E_c_plus_two_merge',R+RE_suffix[3],'D',1,p(3,0,c+2,1),'fixed U_(c+2)=2')
reply('R_E_terminal_merge',R+RE_suffix[4],'D',1,p(3,0,c,3),'approved K_c=2')
pcheck('R_E_zero',rp(c,2))

# Short R J, complete ten distinct children (eleven raw operations).
RJ_suffix=[p(d-1,2,0,1),p(d,1,0,1),p(d,2,0,0),p(d+2,0,1),p(d,2,1),p(d,2,0)]
complete('R_J',rp(d,2,0,1),r_prefix(p(d,2,0,1))+[R+x for x in RJ_suffix])
r_prefix_replies('R_J',p(d,2,0,1),'fixed bare/S/D J=2')
reply('R_J_central_decrement',R+RJ_suffix[0],'M',2,rp(d+1,0,1),'fixed R F_(d+1,1)(0)=2')
reply('R_J_two_decrement',R+RJ_suffix[1],'D',3,rp(d,0,0,1),'fixed R F_(d,2)(0)=2')
reply('R_J_central_merge',R+RJ_suffix[3],'D',2,rp(d+1,0,1),'fixed R F_(d+1,1)(0)=2')
reply('R_J_zero_removal',R+RJ_suffix[4],'D',1,p(3,0,d,2,1),'approved H_d=2')
protected('R_J_one',rp(d,2,0,0),3,2,1)
protected('R_J_zero',rp(d,2,0),2,1,0)
assert length(rp(d,2,0,1))==d+13
assert length(rp(d,2,0,0))==d+12 and length(rp(d,2,0))==d+11

# Fourteen distinct R target children, each stated explicitly.
RX_children=[p(2,1,d,1,1,1,1),p(3,0,d,1,1,1,1),rp(d-1,1,1,1,1),
             rp(d,0,1,1,1),rp(d,1,0,1,1),rp(d,1,1,0,1),rp(d,1,1,1,0),
             p(4,d,1,1,1,1),p(3,d+1,1,1,1,1),rp(d+1,1,1,1),
             rp(d,2,1,1),rp(d,1,2,1),rp(d,1,1,2),rp(d,1,1,1)]
complete('R_X4',rp(d,1,1,1,1),RX_children)
rx_ops=[('D',0,S+p(d,1,1,1,1),'fixed S strip n=4'),
        ('D',0,D+p(d,1,1,1,1),'fixed D strip n=4'),
        ('D',5,rp(d-1,1,1,0,1),'fixed R F_(d-1,1)(2)'),
        ('D',5,rp(d,0,1,0,1),'fixed R Z_d(0,1)'),
        ('D',5,rp(d,1,0,0,1),'fixed R F_(d,2)(1)'),
        ('D',2,rp(d-1,1,1,0,1),'fixed R F_(d-1,1)(2)'),
        None,
        ('M',0,p(d+4,1,1,1,1),'fixed bare strip n=4'),
        ('M',0,p(d+4,1,1,1,1),'fixed bare strip n=4'),
        ('D',4,rp(d+1,1,0,1),'fixed R F_(d+1,1)(1)'),
        ('D',4,rp(d,2,0,1),'new R J_d'),
        ('M',2,rp(d+1,2,1),'new R E_(d+1)'),None,None]
for i,item in enumerate(rx_ops):
    if item is not None:
        kind,index,target,theorem=item
        reply(f'R_X4_row_{i+1}',RX_children[i],kind,index,target,theorem+'=2')
pcheck('R_X4_zero',RX_children[13])
observed['R_X4_exact_one_rows']={'D7':'Old Theorem 3 with n=3','M6,7':'new R T2=1'}

# A's eight prefix types, including interface, and their literal one-step repairs.
def a_prefix(suffix):
    a,*tail=suffix
    return [p(1,1,1)+suffix,p(1,0,1,1)+suffix,p(1,1,0,1)+suffix,p(1,1,1,0)+suffix,
            p(2,1,1)+suffix,p(1,2,1)+suffix,p(1,1,2)+suffix,p(1,1,1,a+1)+tuple(tail)]
def a_prefix_replies(label,suffix,value):
    a,*tail=suffix
    targets=[S+suffix,S+suffix,C+suffix,C+suffix,R+suffix,R+suffix,
             S+p(a+2)+tuple(tail),S+p(a+2)+tuple(tail)]
    operations=[('D',0),('D',0),('D',3),('D',2),('M',0),('M',0),('M',2),('M',2)]
    for i,(child,target,operation) in enumerate(zip(a_prefix(suffix),targets,operations)):
        reply(f'{label}_prefix_{i+1}',child,*operation,target,value)

# Restricted A NN lift: four P suffix types, eight paired-prefix exclusions.
complete('A_NN_W',aprefix(c,2,0),a_prefix(p(c,2,0))+[A+x for x in RW_suffix])
a_prefix_replies('A_W',p(c,2,0),'fixed S/C W=1 or earlier R W=1')
assert all_moves(aprefix(c,2,0))['M6,7']==all_moves(aprefix(c,2,0))['F']==aprefix(c,2)
observed['A_W_suffix_P_preservation']={'bare_children':[show(x) for x in RW_suffix],
    'rule':'fixed Old Lemma 3.1, OAE A and EE-initial P suffix',
    'positive_preservation_assumed':False}

# Complete fourteen-operation A E table; no X(4,4) conclusion is used here.
AE_suffix=[p(c-1,2,1),p(c,1,1),p(c,2,0),p(c+2,1),p(c,3),p(c,2)]
complete('A_E',aprefix(c,2,1),a_prefix(p(c,2,1))+[A+x for x in AE_suffix])
a_prefix_replies('A_E',p(c,2,1),'fixed S/C E=2 or earlier new R E=2')
reply('A_E_central_decrement',A+AE_suffix[0],'D',5,aprefix(c-1,1,1),
      'fixed X_(c-1)(4,2); Endpoint when c=4, Base when c>=6')
reply('A_E_two_decrement',A+AE_suffix[1],'D',5,aprefix(c,0,1),'fixed Closure F_(c,1)(0)=2')
reply('A_E_central_merge',A+AE_suffix[3],'F',None,aprefix(c+2),'fixed Four II even row=2')
reply('A_E_terminal_merge',A+AE_suffix[4],'F',None,aprefix(c),'fixed Four II even row=2')
pcheck('A_E_bare_zero_suffix',p(c,2))
observed['A_E_witnesses']={'zero':'fixed OAE preservation of bare (c,2) P',
                          'one':'restricted new A W_c=1'}

# Only the three previously open child replies are checked. The old
# eighteen-child parent list is intentionally neither generated nor checked.
reply('v4_M1,2',p(2,1,1,d,1,1,1,1),'M',0,rp(d,1,1,1,1),'new R X4=2')
reply('v4_M2,3',p(1,2,1,d,1,1,1,1),'M',0,rp(d,1,1,1,1),'new R X4=2')
reply('v4_M7,8',aprefix(d,1,2,1),'M',4,aprefix(d+1,2,1),'new A E_(d+1)=2')
reply('new_Xc_5_4_corollary',p(1,1,1,1,1,c,1,1,1,1),'M',4,aprefix(c+1,1,1,1,1),
      'assembled new X_(c+1)(4,4)=2')

for name,x,minimum,parity,theorem in [
    ('R_E_H',c-1,3,1,'approved H'),('R_E_K',c,2,0,'approved K'),
    ('R_E_U',c+2,2,0,'Four I.4.1 U'),('R_E_F',c,4,0,'Four I.5 R F even'),
    ('R_E_contracted',c,4,0,'old bare/S/D E'),('R_E_bare_spill',c+4,4,0,'old bare E'),
    ('R_J_H',d,3,1,'approved H'),('R_J_F_even',d+1,4,0,'Four I.5 R F even'),
    ('R_J_F_odd',d,5,1,'Four I.5 R F odd'),('R_J_contracted',d,5,1,'old bare/S/D J'),
    ('R_J_bare_spill',d+4,5,1,'old bare J'),('R_X_F_minus',d-1,4,0,'Four I.5'),
    ('R_X_F_plus',d+1,4,0,'Four I.5'),('R_X_Z',d,5,1,'TwoGap'),
    ('R_X_S_D',d,5,1,'old S/D strips n=4'),('R_X_bare_shift',d+4,5,1,'Old Theorem 8 n=4'),
    ('R_X_short_E',d+1,4,0,'new R E'),('R_X_short_J',d,5,1,'new R J'),
    ('NN_fixed_W',c,4,0,'fixed bare/S/D/C W'),('NN_S_spill',c+2,4,0,'fixed S W'),
    ('NN_bare_spill',c+4,4,0,'fixed bare W'),('A_E_S_C_R',c,4,0,'fixed S/C and new R E'),
    ('A_E_S_spill',c+2,4,0,'fixed S E'),('A_E_Closure',c,4,0,'Closure q=0'),
    ('A_E_row',c,2,0,'Four II positive even row'),('A_E_row_shift',c+2,2,0,'Four II'),
    ('A_E_old_base_nonendpoint',Aff(2,6)-1,5,1,'fixed Base'),
    ('v4_A_E',d+1,4,0,'new A E'),('Xc_5_4_corollary',c+1,5,1,'new X(4,4)'),
]: domain(name,x,minimum,parity,theorem)
assert 4-1 == 3
observed['endpoint_substitution']={'A_E_c':4,'central_reply_parameter':3,
    'target':'X_3(4,2)','fixed_source':'CRIM4_Q_FOUR_LEFT_BASE_D3.md Section 2'}
observed['fixed_run_parameters']={'F_q_values':[0,1,2], 'Z_pq':[0,1],
    'strip_n':4,'Old_terminal_zero_n':[1,3]}

# Independent syntactic dependency ordering. K's already reviewed descending
# induction is an accepted dependency here, not unfolded again.
deps={'HK':['fixed'],'R_T':['fixed'],'R_W':['fixed'],'R_J':['fixed','HK'],
      'R_E':['fixed','HK','R_W'],'R_X4':['fixed','R_T','R_J','R_E'],
      'A_W':['fixed','R_W'],'A_E':['fixed','R_E','A_W'],
      'v4_three_replies':['R_X4','A_E'],'X44':['fixed','v4_three_replies'],
      'corollary':['X44']}
available={'fixed'}
for node,parents in deps.items():
    assert set(parents) <= available, (node,parents,available)
    available.add(node)
observed['dependency_order']=deps
observed['accepted_old_v4_ledger']={'regenerated':False,'retested':False,
    'input':'fifteen exclusions plus zero/one witnesses and three-exclusion criterion at fixed HEAD'}
out_path=args.out/'ra_observations.json'
out_path.write_text(json.dumps(observed,indent=2)+'\n')
summary={'proof_hashes':observed['proof_hashes'],
    'source_manifest_entries':sum(map(len,observed['source_manifests'].values())),
    'distinct_child_counts':{k:v['distinct'] for k,v in observed['complete_children'].items()},
    'one_step_reply_checks':len(observed['replies']), 'domain_checks':len(observed['domains']),
    'P_certificates':len(observed['dfa']), 'uniform_T_prefix_EN_fixed_state':5,
    'A_E_c4_endpoint_parameter':3, 'old_v4_ledger_regenerated':False,
    'observations':str(out_path)}
print(json.dumps(summary,indent=2))

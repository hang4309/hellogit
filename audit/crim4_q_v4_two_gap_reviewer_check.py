#!/usr/bin/env python3
"""Independent symbolic audit of the fixed two-gap draft.

No Grundy function, option recursion, or numeric parameter instantiation.
Every lower-case symbol is an arbitrary nonnegative integer.  Variable
positions inside one-runs are exposed by a+1+b or a+2+b, then both game
moves are executed on the exposed atoms and compared in a run monoid.
Prefix checks use an opaque nonempty canonical suffix, not a sample suffix.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sympy as s

ROOT = Path('/workspace/scratch/261f044369bd')
REPO = ROOT / 'open-math-research'
DRAFT = ROOT / 'q_v4_suffix_draft.md'
EXPECTED_HEAD = 'ab45922aec042178ac06f29c9feb0e1c6838ca04'
EXPECTED_DRAFT = 'a5c4c360e2573be0544bcc82fa0403466b859d9e97e53ef78ded2adda26f54a4'
h, p, q, a, b, r = s.symbols('h p q a b r', integer=True, nonnegative=True)
d = 2*h+5
observations = []


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check(name, condition, details):
    assert bool(condition), (name, details)
    observations.append({'check': name, 'observed': details})


def eq(a, b):
    return s.expand(s.sympify(a)-s.sympify(b)) == 0


def nonnegative(expr):
    """Exact sufficient test on affine forms over arbitrary N-valued vars."""
    poly = s.Poly(s.expand(expr), h, p, q, a, b, r)
    return poly.total_degree() <= 1 and all(v >= 0 for v in poly.coeffs())


@dataclass(frozen=True)
class Atom:
    value: object
    label: str = ''


@dataclass(frozen=True)
class Run:
    length: object


def atom(value, label=''):
    return Atom(s.expand(value), label)


def ones(length):
    assert nonnegative(length), length
    return Run(s.expand(length))


def normal(parts):
    """Canonicalize adjacent one runs; zero coordinates remain atoms."""
    result = []
    for part in parts:
        if isinstance(part, Atom) and eq(part.value, 1):
            part = Run(s.Integer(1))
        if isinstance(part, Run) and eq(part.length, 0):
            continue
        if isinstance(part, Run) and result and isinstance(result[-1], Run):
            result[-1] = Run(s.expand(result[-1].length + part.length))
        elif isinstance(part, Atom):
            result.append(Atom(s.expand(part.value)))
        else:
            result.append(part)
    return tuple(result)


def show(parts):
    return '[' + ', '.join('1^('+str(x.length)+')' if isinstance(x, Run)
                           else str(x.value) for x in normal(parts)) + ']'


def locate(parts, label):
    hits = [i for i,x in enumerate(parts) if isinstance(x, Atom) and x.label == label]
    assert len(hits) == 1, (label, parts)
    return hits[0]


def dec(parts, label, newlabel='edited'):
    out = list(parts)
    i = locate(out, label)
    assert nonnegative(out[i].value-1), (label, out[i])
    out[i] = atom(out[i].value-1, newlabel)
    # All suffix sources have a leading d or d-1 >= 4; no trimming applies.
    assert isinstance(out[0], Atom) and nonnegative(out[0].value-1)
    return out


def merge(parts, left, right, newlabel='merged'):
    out = list(parts)
    i, j = locate(out, left), locate(out, right)
    assert j == i+1, ('not adjacent exposed coordinates', left, right, out)
    out[i:j+1] = [atom(out[i].value+out[j].value, newlabel)]
    return out


def drop(parts, label):
    out = list(parts)
    assert locate(out, label) == len(out)-1
    return out[:-1]


def Z(p_, q_):
    return [atom(d), ones(p_), atom(0), ones(q_), atom(0), atom(1)]


def F(c_, t_):
    return [atom(c_), ones(t_), atom(0), atom(1)]


def proof_case(name, source, p_, q_, first, second, target, target_name,
               recursive_sum=None, conditions=''):
    check(name+' / source', normal(source) == normal(Z(p_, q_)),
          {'symbolic_source':show(source), 'p':str(p_), 'q':str(q_),
           'conditions':conditions})
    child = first(source)
    reply = second(child)
    check(name+' / two legal single moves', normal(reply) == normal(target),
          {'child':show(child), 'reply':show(reply), 'target':target_name,
           'normal_forms_equal': normal(reply) == normal(target)})
    if recursive_sum is not None:
        check(name+' / induction descent', eq(p_+q_-recursive_sum, 1),
              {'source_L':str(s.expand(p_+q_)), 'reply_L':str(s.expand(recursive_sum)),
               'difference':str(s.expand(p_+q_-recursive_sum))})


check('fixed draft hash', digest(DRAFT) == EXPECTED_DRAFT, digest(DRAFT))
head = subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'], text=True).strip()
check('fixed input commit', head == EXPECTED_HEAD, head)
check('no repository modifications before audit',
      subprocess.check_output(['git','-C',str(REPO),'status','--porcelain'],text=True) == '',
      'clean')

# The finite prefix grammar is completely enumerated; suffix U is opaque.
prefixes = {'': '', 'S':'ENEN', 'D':'EENN', 'R':'EEENEN', 'C':'ENENNN', 'A':'ENENENEN'}
rank = {'':0,'S':0,'D':1,'R':2,'C':2,'A':3}
claimed = {
    'D': {('E',0):('',0), ('N',0):('',2)},
    'R': {('E',0):('S',0), ('E',1):('D',0), ('N',0):('',4)},
    'C': {('E',0):('',0), ('N',0):('D',0), ('N',1):('S',0)},
    'A': {('E',0):('S',0), ('E',1):('C',0), ('N',0):('R',0), ('N',1):('S',2)},
}
prefix_rows=[]
def trim_tagged(word):
    # U represents arbitrary E...N, so no trailing E can be trimmed.
    while word and word[0][0] == 'N':
        word = word[1:]
    return word


for pname in ('D','R','C','A'):
    letters = [(ch, f'{ch}{sum(x==ch for x in prefixes[pname][:i+1])}')
               for i,ch in enumerate(prefixes[pname])]
    for ch in ('E','N'):
        tags = [tag for letter,tag in letters if letter == ch]
        for i, first in enumerate(tags):
            paired = tags[i^1]
            after1 = trim_tagged([x for x in letters+[('U','U')] if x[1] != first])
            survives = any(tag == paired for _,tag in after1)
            check(f'prefix {pname}: {first} then {paired} / survival', survives,
                  {'opaque_suffix':'U=arbitrary canonical E...N',
                   'after_first':''.join(x[0] for x in after1), 'partner':paired})
            after2 = trim_tagged([x for x in after1 if x[1] != paired])
            tname,spill = claimed[pname][(ch,i//2)]
            actual=''.join(x[0] for x in after2)
            expected=prefixes[tname]+'E'*spill+'U'
            check(f'prefix {pname}: {first} then {paired} / contraction', actual == expected,
                  {'actual':actual, 'expected':expected,'target_prefix':tname or 'empty','spill':spill})
            check(f'prefix {pname}: {first} then {paired} / DAG', rank[tname] < rank[pname],
                  {'source_rank':rank[pname], 'target_rank':rank[tname]})
            check(f'prefix {pname}: {first} then {paired} / parameter domain',
                  spill % 2 == 0 and nonnegative(d+spill-5),
                  {'new_d':str(d+spill),'oddness':1,'p_unchanged':True,'q_unchanged':True})
            prefix_rows.append({'prefix':pname,'first':first,'reply':paired,
                                'target_prefix':tname or 'empty','spill':spill})

# The OAE decomposition is a check of the finite prefixes, not a new OAE lemma.
tile_decompositions={'S':['ENEN'],'D':['EE','NN'],'R':['EE','ENEN'],
                     'C':['ENEN','NN'],'A':['ENEN','ENEN']}
for name,tiles in tile_decompositions.items():
    check('OAE tiles '+name, ''.join(tiles)==prefixes[name], tiles)

# The structural positions below are derived from the grammar
# d | 1^p | 0a | 1^q | 0b | final1, not from a bounded move list.
# Positive-coordinate types: d, p-run member, q-run member, final1.
# Adjacent-coordinate types: d/p, d/0a, p/p, p/0a, 0a/q,
# 0a/0b, q/q, q/0b, 0b/final1.

proof_case('decrement d, p positive',
 [atom(d,'d'),atom(1,'next'),ones(p),atom(0),ones(q),atom(0),atom(1)],p+1,q,
 lambda z:dec(z,'d','x'),lambda z:merge(z,'x','next'),Z(p,q),'Z_d(p,q)',p+q)
proof_case('decrement d, p zero',
 [atom(d,'d'),atom(0,'next'),ones(q),atom(0),atom(1)],0,q,
 lambda z:dec(z,'d','x'),lambda z:merge(z,'x','next'),F(d-1,q),'F_(d-1),1(q)')
check('external F domain',nonnegative((d-1)-4) and eq(d-1,2*h+4),
      {'c':str(d-1),'c_even':True,'c_at_least_4':True,'q':str(q)})

for run in ('p','q'):
    for has_successor_one in (True,False):
        if has_successor_one:
            middle=[ones(a),atom(1,'v'),atom(1,'next'),ones(b),atom(0)]
            count=a+b+2
        else:
            middle=[ones(a),atom(1,'v'),atom(0,'next')]
            count=a+1
        if run=='p':
            source=[atom(d)]+middle+[ones(q),atom(0),atom(1)]
            pp,qq=count,q; target=Z(count-1,q)
        else:
            source=[atom(d),ones(p),atom(0)]+middle+[atom(1)]
            pp,qq=p,count; target=Z(p,count-1)
        proof_case(f'decrement arbitrary {run}-run member; successor '+('1' if has_successor_one else '0'),
          source,pp,qq,lambda z:dec(z,'v','x'),lambda z:merge(z,'x','next'),
          target,'Z with selected run shorter by one',pp+qq-1)

for run in ('p','q'):
    middle=[ones(a),atom(1,'left'),atom(1,'right'),ones(b),atom(0)]
    if run=='p':
        source=[atom(d)]+middle+[ones(q),atom(0),atom(1)]
        pp,qq=a+b+2,q; target=Z(a+b+1,q)
    else:
        source=[atom(d),ones(p),atom(0)]+middle+[atom(1)]
        pp,qq=p,a+b+2; target=Z(p,a+b+1)
    proof_case(f'merge arbitrary adjacent pair inside {run}-run',source,pp,qq,
       lambda z:merge(z,'left','right','x'),lambda z:dec(z,'x'),target,
       'Z with selected run shorter by one',pp+qq-1)

proof_case('merge d with first p-run 1',
 [atom(d,'left'),atom(1,'right'),ones(p),atom(0),ones(q),atom(0),atom(1)],p+1,q,
 lambda z:merge(z,'left','right','x'),lambda z:dec(z,'x'),Z(p,q),'Z_d(p,q)',p+q)

# All edges incident with old zeros, split so the stated reply atom exists.
# These are structural cases over free variables, not instances p=0,1,... .
def zero_edge_case(name, source, pp, qq, left, right, reply_label, target, newL):
    proof_case(name,source,pp,qq,lambda z:merge(z,left,right),
               lambda z:dec(z,reply_label),target,'Z after old-zero removal repair',newL)

zero_edge_case('edge d/zero1, q positive',
 [atom(d,'l'),atom(0,'r'),ones(q),atom(1,'fix'),atom(0),atom(1)],
 0,q+1,'l','r','fix',Z(q,0),q)
zero_edge_case('edge p/zero1, q positive',
 [atom(d),ones(p),atom(1,'l'),atom(0,'r'),ones(q),atom(1,'fix'),atom(0),atom(1)],
 p+1,q+1,'l','r','fix',Z(p+q+1,0),p+q+1)
proof_case('edge p/zero1, q zero',
 [atom(d),ones(p),atom(1,'l'),atom(0,'r'),atom(0),atom(1)],p+1,0,
 lambda z:merge(z,'l','r','fix'),lambda z:dec(z,'fix'),Z(p,0),'Z_d(p,0)',p)

# The 0a/q edge may remove q's only 1 from the explicit list; retain label.
proof_case('edge zero1/q, q one',
 [atom(d),ones(p),atom(0,'l'),atom(1,'r'),atom(0),atom(1)],p,1,
 lambda z:merge(z,'l','r','fix'),lambda z:dec(z,'fix'),Z(p,0),'Z_d(p,0)',p)
zero_edge_case('edge zero1/q, q at least two',
 [atom(d),ones(p),atom(0,'l'),atom(1,'r'),ones(q),atom(1,'fix'),atom(0),atom(1)],
 p,q+2,'l','r','fix',Z(p+q+1,0),p+q+1)
zero_edge_case('edge zero1/zero2, p positive',
 [atom(d),ones(p),atom(1,'fix'),atom(0,'l'),atom(0,'r'),atom(1)],
 p+1,0,'l','r','fix',Z(p,0),p)
proof_case('edge q/zero2, q positive',
 [atom(d),ones(p),atom(0),ones(q),atom(1,'l'),atom(0,'r'),atom(1)],p,q+1,
 lambda z:merge(z,'l','r','fix'),lambda z:dec(z,'fix'),Z(p,q),'Z_d(p,q)',p+q)
zero_edge_case('edge zero2/final1, q positive',
 [atom(d),ones(p),atom(0),ones(q),atom(1,'fix'),atom(0,'l'),atom(1,'r')],
 p,q+1,'l','r','fix',Z(p,q),p+q)
zero_edge_case('edge zero2/final1, q zero and p positive',
 [atom(d),ones(p),atom(1,'fix'),atom(0),atom(0,'l'),atom(1,'r')],
 p+1,0,'l','r','fix',Z(p,0),p)

# Witnesses are produced by actual atom operations. Word length is affine.
source=[atom(d),ones(p),atom(0),ones(q),atom(0),atom(1,'final')]
zero=drop(source,'final')
one=dec(source,'final')
def word_length(parts):
    return s.expand(sum(2*x.length if isinstance(x,Run) else x.value+1 for x in parts))
check('zero witness exact length',eq(word_length(zero),d+2*p+2*q+3),str(word_length(zero)))
check('zero witness even parity',eq(word_length(zero),2*(h+p+q+4)),str(word_length(zero)))
check('one witness exact length',eq(word_length(one),d+2*p+2*q+4),str(word_length(one)))
check('one witness odd parity',eq(word_length(one),2*(h+p+q+4)+1),str(word_length(one)))
check('witness protected starts',nonnegative(d-3),{'initial_E_run':str(d),'at_least':3})
check('zero witness protected end',isinstance(zero[-1],Atom) and eq(zero[-1].value,0),
      'last zero contributes final N; its predecessor supplies another N at q=0 or after a one-run')
check('one witness protected end',all(isinstance(x,Atom) and eq(x.value,0) for x in one[-2:]),
      'last two zero coordinates plus previous coordinate supply at least NNN, including q=0')

# Consequence on all internal right decrements: r=1 or r>=2, no parity assumption.
y1=[atom(d,'center'),ones(p),atom(0),atom(1)]
y1reply=dec(y1,'center')
check('internal right zero r=1 one-step reply',normal(y1reply)==normal(F(d-1,p)),
      {'source':show(y1),'reply':show(y1reply),'target':'F_(d-1),1(p)'})
y2=[atom(d),ones(p),atom(0),ones(r),atom(1,'penultimate'),atom(1)]
y2reply=dec(y2,'penultimate')
check('internal right zero r>=2 one-step reply',normal(y2reply)==normal(Z(p,r)),
      {'tail_length':'r+2','source':show(y2),'reply':show(y2reply),'target':'Z_d(p,r)'})

source_paths=[
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md',
 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md',
 'research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md',
]
result={
 'audit_kind':'symbolic one-step identities and finite opaque-suffix prefix contractions',
 'scope':'two-gap draft only',
 'head':head,'draft_sha256':digest(DRAFT),
 'arbitrary_parameter_convention':'h,p,q,a,b,r range over all nonnegative integers; d=2h+5',
 'not_used':['SG evaluation','recursive options','finite-parameter sweep','old test execution'],
 'source_hashes':{name:digest(REPO/name) for name in source_paths},
 'prefix_first_deletions_checked':len(prefix_rows),
 'prefix_rows':prefix_rows,
 'suffix_completeness':{
   'positive_coordinate_classes':['d','p-run arbitrary member','q-run arbitrary member','final1'],
   'adjacency_classes':['d/p','d/zero1','p/p','p/zero1','zero1/q','zero1/zero2',
                        'q/q','q/zero2','zero2/final1'],
   'terminal_class':['delete final increment'],
   'excluded_branch':'p=q=0 imported exact F base for each prefix',
   'zero_decrements':'illegal; not in the move grammar'},
 'observation_count':len(observations),'observations':observations}
out=ROOT/'scratchreview'/'v4_suffix_evidence.json'
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'all asserted symbolic identities verified',
                  'observations':len(observations),'prefix_first_deletions':len(prefix_rows),
                  'evidence':str(out),'evidence_sha256':digest(out)},ensure_ascii=False))

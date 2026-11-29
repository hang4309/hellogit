#!/usr/bin/env python3
"""Finite symbolic transcription checks for the interface/support/terminal notes.

No SG evaluator, recursive game traversal, parameter sweep, or proof-kernel
claim is present. Affine letters c and d remain symbolic. The DFA checks
verify a fixed entry and an EE self-loop, not sampled parameter values.

Run from the repository root, or pass --repo PATH. Optional --output PATH
writes detailed observations; without it this script writes no file.
"""

from dataclasses import dataclass
from pathlib import Path
from hashlib import sha256
import argparse
import json


EXPECTED = {
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':
        '39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md':
        '63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f',
    'research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md':
        '2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f',
}

# Accepted R07 table transcription, as already used in the old Q inputs.
DELTA = (
    (1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
    (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9),
)
ACCEPTING = {0,1,2,4,10,14,16}


@dataclass(frozen=True)
class Affine:
    name: str
    offset: int = 0

    def __add__(self, other):
        assert isinstance(other, int), 'Only one symbolic increment is needed.'
        return Affine(self.name, self.offset + other)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __str__(self):
        return self.name if not self.offset else f'{self.name}{self.offset:+d}'


c, d = Affine('c'), Affine('d')
LOWER_BOUNDS = {'c': 2, 'd': 3}


def positive(x):
    if isinstance(x, Affine):
        assert LOWER_BOUNDS[x.name] + x.offset > 0, (x, 'boundary needs separation')
        return True
    return x > 0


def normalize(p):
    p = tuple(p)
    while p and p[0] == 0:
        p = p[1:]
    return p


def moves(p):
    """One-step symbolic moves only; never calls itself."""
    p = tuple(p)
    out = []
    for i, value in enumerate(p):
        if positive(value):
            out.append(('decrement', i, normalize(p[:i] + (value-1,) + p[i+1:])))
    for i in range(len(p)-1):
        out.append(('merge', i, p[:i] + (p[i]+p[i+1],) + p[i+2:]))
    if p:
        out.append(('delete_final', len(p)-1, p[:-1]))
    return out


def options(p):
    return {child for _, _, child in moves(p)}


def display(p):
    return '(' + ','.join(map(str, p)) + ')'


def word(p):
    assert all(isinstance(x,int) for x in p)
    return ''.join('E'*x+'N' for x in p)


def from_word(w):
    w=w.lstrip('N').rstrip('E')
    out=[]
    n=0
    for x in w:
        if x=='E':
            n+=1
        else:
            out.append(n)
            n=0
    assert n==0
    return tuple(out)


def conjugate(p):
    return from_word(word(p)[::-1].translate(str.maketrans('EN','NE')))


def dfa(w, state=0):
    for letter in w:
        state=DELTA[state][0 if letter=='E' else 1]
    return state


OPTION_SETS = [
    ('Interface 2 A_c', (2,c,1), [(1,c,1),(2,c-1,1),(2,c,0),(c+2,1),(2,c+1),(2,c)]),
    ('Interface 2 A_1', (2,1,1), [(1,1,1),(2,0,1),(2,1,0),(3,1),(2,2),(2,1)]),
    ('Interface 3 Q_c', (1,1,c,1), [(1,c,1),(1,0,c,1),(2,c,1),(1,c+1,1),(1,1,c-1,1),(1,1,c,0),(1,1,c+1),(1,1,c)]),
    ('Interface 6 E_c', (1,1,1,c,1), [(1,1,c,1),(1,0,1,c,1),(1,1,0,c,1),(1,1,1,c-1,1),(1,1,1,c,0),(2,1,c,1),(1,2,c,1),(1,1,c+1,1),(1,1,1,c+1),(1,1,1,c)]),
    ('Support 2 U_c', (1,0,c,1), [(c,1),(1,0,c-1,1),(1,0,c,0),(1,c,1),(1,0,c+1),(1,0,c)]),
    ('Support 2 V_c', (1,0,0,c,1), [(c,1),(1,0,0,c-1,1),(1,0,0,c,0),(1,0,c,1),(1,0,0,c+1),(1,0,0,c)]),
    ('Support 4 D suffix', (2,0,d,2), [(1,0,d,2),(2,d,2),(2,0,d-1,2),(2,0,d,1),(2,0,d+2),(2,0,d)]),
    ('Support 5 N_d', (1,1,0,d,2), [(1,0,d,2),(1,0,0,d,2),(1,1,0,d-1,2),(1,1,0,d,1),(2,0,d,2),(1,1,d,2),(1,1,0,d+2),(1,1,0,d)]),
    ('Terminal 2 J_c', (1,c,2), [(c,2),(1,c-1,2),(1,c,1),(c+1,2),(1,c+2),(1,c)]),
    ('Terminal 3.1', (2,c,2), [(1,c,2),(2,c-1,2),(2,c,1),(c+2,2),(2,c+2),(2,c)]),
    ('Terminal 3.2', (3,d,2), [(2,d,2),(3,d-1,2),(3,d,1),(d+3,2),(3,d+2),(3,d)]),
    ('Terminal 3.3', (4,c,2), [(3,c,2),(4,c-1,2),(4,c,1),(c+4,2),(4,c+2),(4,c)]),
    ('Terminal 4.2 fixed base', (1,3,0,2), [(3,0,2),(1,2,0,2),(1,3,0,1),(4,0,2),(1,3,2),(1,3,0)]),
    ('Terminal 5 K_c', (1,3,c,2), [(3,c,2),(1,2,c,2),(1,3,c-1,2),(1,3,c,1),(4,c,2),(1,c+3,2),(1,3,c+2),(1,3,c)]),
    ('Terminal 6.1', (2,1,c,2), [(1,1,c,2),(2,0,c,2),(2,1,c-1,2),(2,1,c,1),(3,c,2),(2,c+1,2),(2,1,c+2),(2,1,c)]),
    ('Terminal 6.2', (3,1,d,2), [(2,1,d,2),(3,0,d,2),(3,1,d-1,2),(3,1,d,1),(4,d,2),(3,d+1,2),(3,1,d+2),(3,1,d)]),
    ('Terminal 7 H_d', (1,2,1,d,2), [(2,1,d,2),(1,1,1,d,2),(1,2,0,d,2),(1,2,1,d-1,2),(1,2,1,d,1),(3,1,d,2),(1,3,d,2),(1,2,d+1,2),(1,2,1,d+2),(1,2,1,d)]),
]

# The labels name the purported value/witness role; no value is evaluated.
REPLIES = [
    ('I3 prefix E1',(1,c,1),(c,1)),
    ('I3 prefix E2',(1,0,c,1),(c,1)),
    ('I3 prefix N1',(2,c,1),(c+2,1)),
    ('I3 prefix N2',(1,c+1,1),(c+2,1)),
    ('I4.1 zero',(1,1,1,c),(1,1,1,c-1)),
    ('I4.1 one',(1,1,1,c),(1,1,1)),
    ('I4.1 two',(1,1,1,c),(1,1,c)),
    ('I4.2 zero',(1,1,1,c,0),(1,1,c,0)),
    ('I4.2 one',(1,1,1,c,0),(2,1,c,0)),
    ('I4.2 two',(1,1,1,c,0),(1,1,c+1,0)),
    ('I4.3 zero',(2,1,c,1),(2,1,c)),
    ('I4.3 one',(2,1,c,1),(2,1,c,0)),
    ('I4.3 two',(2,1,c,1),(2,c+1,1)),
    ('I6 even exclusion',(1,0,1,c,1),(1,c,1)),
    ('I6 odd exclusion a',(1,0,1,d,1),(1,d,1)),
    ('I6 odd exclusion b',(1,1,0,d,1),(1,1,0,d,0)),
    ('I6 odd exclusion c',(2,1,d,1),(2,d+1,1)),
    ('I6 odd exclusion d',(1,2,d,1),(1,d+2,1)),
    ('I6 odd alternative',(1,1,1,d+1),(1,1,1)),
    ('I7 goal',(1,1,1,c,1,1),(1,1,1,c,1)),
    ('I8 failed alternate',(1,1,c+1,1,1),(1,1,c+1,2)),
    ('S3 zero',(1,0,0,d,2),(1,0,0,d)),
    ('S3 one',(1,0,0,d,2),(1,0,0,d,1)),
    ('S3 two',(1,0,0,d,2),(d,2)),
    ('S4 E reply',(1,0,d,2),(d,2)),
    ('S4 N reply',(2,d,2),(d+2,2)),
    ('S5 even predecessor',(1,1,0,d-1,2),(1,1,0,d-1)),
    ('S5 final-one child',(1,1,0,d,1),(1,1,0,d,0)),
    ('S6 zero',(1,2,0,d,2),(3,0,d,2)),
    ('S6 one',(1,2,0,d,2),(1,1,0,d,2)),
    ('S6 two',(1,2,0,d,2),(2,0,d,2)),
    ('T3.2 zero',(3,d,1),(3,d)),
    ('T3.2 one',(3,d,1),(3,d,0)),
    ('T3.2 two',(3,d,1),(2,d,1)),
    ('T3.2 three',(3,d,1),(d+3,1)),
    ('T3.2 d1 zero',(3,1,1),(3,1)),
    ('T3.2 d1 one',(3,1,1),(3,1,0)),
    ('T3.2 d1 two',(3,1,1),(2,1,1)),
    ('T3.2 d1 three',(3,1,1),(4,1)),
    ('T3.3 exclusion',(4,c,1),(4,c,0)),
    ('T4.1 odd zero',(1,2,d,2),(2,d,2)),
    ('T4.1 odd one',(1,2,d,2),(3,d,2)),
    ('T4.1 odd two',(1,2,d,2),(1,1,d,2)),
    ('T4.1 even zero',(1,2,c,2),(1,1,c,2)),
    ('T4.1 even one',(1,2,c,2),(1,2,c)),
    ('T4.1 even two',(1,2,c,2),(2,c,2)),
    ('T4.1 c1 zero',(1,2,1,2),(2,1,2)),
    ('T4.1 c1 one',(1,2,1,2),(3,1,2)),
    ('T4.1 c1 two',(1,2,1,2),(1,2,1)),
    ('T4.2 child zero',(1,2,0,2),(3,0,2)),
    ('T4.2 child one',(1,2,0,2),(1,2,2)),
    ('T4.2 child two',(1,2,0,2),(2,0,2)),
    ('T4.2 exclusion',(1,3,0,1),(4,0,1)),
    ('T5 K1 zero',(1,3,1,2),(1,3,1,1)),
    ('T5 K1 one',(1,3,1,2),(1,3,1)),
    ('T5 K1 two',(1,3,1,2),(1,3,0,2)),
    ('T5 even exclusion',(1,3,c,1),(1,3,c,0)),
    ('T5 odd zero',(1,3,d,2),(1,3,d,1)),
    ('T5 odd one',(1,3,d,2),(1,3,d)),
    ('T5 odd two',(1,3,d,2),(1,3,d-1,2)),
    ('T6.3 zero',(1,1,1,d,2),(2,1,d,2)),
    ('T6.3 one',(1,1,1,d,2),(1,1,1,d,1)),
    ('T6.3 two',(1,1,1,d,2),(1,1,d,2)),
    ('T7 even zero',(1,2,1,c,2),(3,1,c,2)),
    ('T7 even one',(1,2,1,c,2),(2,1,c,2)),
    ('T7 even two',(1,2,1,c,2),(1,3,c,2)),
    ('T7 final-one child',(1,2,1,d,1),(1,2,1,d,0)),
    ('T7 terminal exclusion',(1,1,1,1,d,2),(1,2,1,d,2)),
    ('T7 internal exclusion',(1,2,1,d,1,1),(1,2,1,d,2)),
]

# Each row verifies prefix, initial E run, EE self-loop, and final suffix.
# Thus it checks the asserted parity transition as a symbolic identity.
UNIFORM_DFA = [
    ('Interface 5 first','ENENN',2,'NEN',14),
    ('Interface 5 second','ENEEN',2,'NEN',14),
    ('Support 5 first child','ENN',1,'NEEN',2),
    ('Support 6 zero witness','EEENN',1,'NEEN',2),
    ('Terminal 1 even c,2','',2,'NEEN',2),
    ('Terminal 1 2,odd d,2','EEN',1,'NEEN',2),
    ('Terminal 1 3,even c,2','EEEN',2,'NEEN',2),
    ('Terminal 1 4,odd d,2','EEEEN',1,'NEEN',2),
    ('Terminal 1 2,1,odd d,2','EENEN',1,'NEEN',2),
    ('Terminal 1 3,0,odd d,2','EEENN',1,'NEEN',2),
    ('Terminal 1 1,3,odd d,1','ENEEEN',1,'NEN',14),
    ('Referenced odd-spike a2 b1','ENEN',3,'NEN',2),
    ('Referenced odd-spike a3 b0','ENENEN',3,'N',14),
    ('Referenced 2,1,positive even c','EENEN',2,'N',2),
    ('Referenced 3,positive odd d','EEEN',1,'N',2),
    ('Referenced 4,positive even c','EEEEN',2,'N',2),
]


def run(repo):
    result={'hashes':[], 'option_sets':[], 'one_step_replies':[],
            'conjugations':[], 'uniform_dfa':[], 'fixed_dfa':[],
            'merge_multiplicity':[]}
    for name, expected in EXPECTED.items():
        actual=sha256((repo/name).read_bytes()).hexdigest()
        assert actual==expected, (name,actual,expected)
        result['hashes'].append({'path':name,'sha256':actual})
    for label,parent,listed in OPTION_SETS:
        actual=options(parent)
        assert actual==set(listed), (label,actual-set(listed),set(listed)-actual)
        result['option_sets'].append({'label':label,'parent':display(parent),
                                     'children':sorted(display(x) for x in actual)})
    for label,parent,child in REPLIES:
        evidence=[(kind,index) for kind,index,target in moves(parent) if target==child]
        assert evidence, (label,parent,child)
        result['one_step_replies'].append({'label':label,'parent':display(parent),
                                          'child':display(child),'moves':evidence})
    for label,left,right in [('Support U1',(1,0,1,1),(1,1,2)),
                             ('Support V1',(1,0,0,1,1),(1,1,3))]:
        assert conjugate(left)==right and conjugate(right)==left
        result['conjugations'].append({'label':label,'left':left,'right':right})
    for label,prefix,first,suffix,expected in UNIFORM_DFA:
        before=dfa(prefix)
        entry=dfa('E'*first,before)
        loop=dfa('EE',entry)
        after=dfa(suffix,entry)
        assert entry==loop, (label,'EE is not a loop',entry,loop)
        assert after==expected and after in ACCEPTING, (label,after,expected)
        result['uniform_dfa'].append({'label':label,'prefix':prefix,'prefix_state':before,
                                      'run_length':f'{first}+2m, m>=0','loop_state':entry,
                                      'suffix':suffix,'final_state':after})
    for label,p,expected in [('Interface c2 S4',(1,1,1,1),10),
                             ('Terminal 4.2 P',(3,0,2),2),
                             ('Terminal c1 witness',(2,1,2),2),
                             ('Terminal K1 zero',(1,3,1,1),14)]:
        actual=dfa(word(p))
        assert actual==expected and actual in ACCEPTING, (label,actual)
        result['fixed_dfa'].append({'label':label,'position':p,'state':actual})
    source=(1,0,0,c,1)
    target=(1,0,c,1)
    edges=[index for kind,index,child in moves(source) if kind=='merge' and child==target]
    assert edges==[0,1,2]
    result['merge_multiplicity'].append({'source':display(source),'target':display(target),
                                        'zero_block_merge_edges_0_based':edges,'count':len(edges),
                                        'note':'Three raw merges, one distinct child. Published wording is corrected.'})
    result['counts']={key:len(value) for key,value in result.items()}
    result['scope']='One-step symbolic transcription, fixed conjugation and finite DFA identities only; no SG evaluator, recursion or parameter sweep.'
    result['symbol_bounds']={'c':'>=2','d':'>=3','parity':'Applied in the mathematical proof; no parameter values are sampled.'}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,default=Path.cwd(),help='Repository root (default: current directory).')
    parser.add_argument('--output',type=Path,help='Optional destination for detailed JSON observations.')
    args=parser.parse_args()
    result=run(args.repo.resolve())
    if args.output:
        args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'result':'All listed symbolic checks matched.','counts':result['counts'],
                      'scope':result['scope']},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()

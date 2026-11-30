#!/usr/bin/env python3
"""Independent one-step/source verifier for the two even-six Q proof objects.

No SG evaluator, recursive move search, parameter sample, or old program is
executed. Fixed P/N transitions and fixed theorem statements are inputs.
All complete move sets below belong to named proof positions/families only.
"""
from __future__ import annotations
import argparse
import ast
import hashlib
import json
import subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

COMMIT = '9061df7a0679e423c644145caa33c061f113dff5'
BASE_SHA = '37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725'
ROW_SHA = '0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba'
SOURCE_HASHES = {
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':'39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
 'research/CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md':'73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74',
 'research/CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md':'92746a4f12545bc73e780761a5f2df007bc5e02aee47566c5e37f8c633b062ea',
 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'5e418237d37a1f1d899cff9fe8df60951827fa96d5fac6da18dcab459793638f',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'research/CRIM4_Q_SIX_LEFT_B6_REDUCTION.md':'adbb79d1a85e9b8f75732b2770ff14184aadc0f066a7ad3a4b6121c57d387d55',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
T = ((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
P_STATES = {0,1,2,4,10,14,16}
CHECKS = []
OBS = {}

def require(ok, label, detail=None):
    CHECKS.append({'label':label,'ok':bool(ok)})
    if not ok:
        raise AssertionError(f'{label}: {detail!r}')

def digest(b):
    return hashlib.sha256(b).hexdigest()

def bind_file(path, expected, label):
    b = Path(path).read_bytes()
    require(digest(b)==expected, label+' hash-before-read', digest(b))
    return b.decode('utf-8')

def word(x):
    return ''.join('E'*v+'N' for v in x)

def canonical(w):
    return w.lstrip('N').rstrip('E')

def composition(w):
    w=canonical(w)
    return tuple(len(e) for e in w.split('N')[:-1]) if w else ()

def trim(x):
    x=tuple(x)
    while x and x[0]==0:
        x=x[1:]
    return x

def operations(x):
    """Exactly one named position's immediate composition operations."""
    out={}
    for i,v in enumerate(x):
        if v>0:
            out[f'D{i+1}']=trim(x[:i]+(v-1,)+x[i+1:])
    for i in range(len(x)-1):
        out[f'M{i+1}{i+2}']=x[:i]+(x[i]+x[i+1],)+x[i+2:]
    out['drop']=x[:-1]
    return out

def letter_children(x):
    w=word(x)
    return [composition(w[:i]+w[i+1:]) for i in range(len(w))]

def step(state, letter):
    return T[state][0 if letter=='E' else 1]

def run(w, state=0):
    for letter in w:
        state=step(state,letter)
    return state

def state(x):
    return run(word(x))

def conjugate_word(x):
    return composition(word(x)[::-1].translate(str.maketrans('EN','NE')))

def conjugate_partition(x):
    rows=[]; total=0
    for c in x:
        total+=c; rows.append(total)
    if not rows: return ()
    columns=[sum(r>=j for r in rows) for j in range(1,rows[-1]+1)]
    bottom=list(reversed(columns))
    return tuple(v-(bottom[i-1] if i else 0) for i,v in enumerate(bottom))

def exact_edge(source, label, target):
    require(operations(source)[label]==target,'literal edge '+label, {'source':source,'target':target})

def finite_table(name, parent, expected, expected_states=None):
    got=operations(parent)
    require(got==expected,name+' complete operation map',got)
    require(set(got.values())==set(letter_children(parent)),name+' independent boundary deletion set')
    if expected_states is not None:
        actual={k:state(v) for k,v in got.items()}
        require(actual==expected_states,name+' exact DFA states',actual)
    OBS.setdefault('finite_tables',{})[name]={'parent':parent,'raw_operations':len(got),
        'distinct_children':len(set(got.values())), 'children':got,
        'states':{k:state(v) for k,v in got.items()}}
    return got

def check_base():
    helpers={
      'E':((2,0,1,1,0),(1,0,1,1,0),(2,0,1,1)),
      'C':((2,2,1,1,0),(1,2,1,1,0),(2,2,1,1)),
      'D':((2,1,1,2,0),(1,1,1,2,0),(2,1,1,2)),
      'A':((2,1,0,1,1,0),(1,1,0,1,1,0),(2,1,0,1,1)),
    }
    records={}
    for name,(x,initial,terminal) in helpers.items():
        w=word(x)
        require(w.startswith('EEN') and w.endswith('ENN') and len(w)%2==1,
                name+' exact protected-end shape')
        classes={'initial':[],'terminal':[],'protected':[]}
        for i in range(len(w)):
            raw=w[:i]+w[i+1:]; child=composition(raw)
            if i<2:
                require(child==initial,name+' initial-E exception')
                classes['initial'].append(i)
            elif i>=len(w)-2:
                require(child==terminal,name+' final-N exception')
                classes['terminal'].append(i)
            else:
                require(raw==canonical(raw) and raw.startswith('EE') and raw.endswith('NN')
                        and len(raw)%2==0,name+' protected residual word')
                require(run(raw) in P_STATES,name+' protected child P')
                classes['protected'].append(i)
        require(state(terminal)==2,name+' final-N exception P')
        require(set(operations(x).values())==set(letter_children(x)),name+' composition/letter completeness')
        records[name]={'position':x,'length':len(w),'initial_exception':initial,
                      'terminal_exception':terminal,'classes':classes,
                      'immediate_children':sorted(set(operations(x).values()))}
    require(state(helpers['E'][1])==2,'E initial exception P')
    exact_edge(helpers['A'][1],'M12',helpers['E'][0])
    OBS['base_helpers']=records
    OBS['base_fixed_domains']={
      'C_initial':'Endpoint (1): H=(1,2,1,1,0) has SG 2',
      'D_initial':'Interface 4.2: c=2 is even and >=2, so (1,1,1,2,0)>=3',
      'A_initial':'Z has the checked legal merge to earlier E of SG 1',
      'terminal_zero':'Old Lemma 2 used at odd d=3 and odd n=3',
      'K_drop':'Endpoint Section 4: P0=(2,1,1,1,1)>=3',
    }
    k=(2,1,1,1,1,1)
    expected={
      'D1':(1,1,1,1,1,1),'D2':(2,0,1,1,1,1),'D3':(2,1,0,1,1,1),
      'D4':(2,1,1,0,1,1),'D5':(2,1,1,1,0,1),'D6':(2,1,1,1,1,0),
      'M12':(3,1,1,1,1),'M23':(2,2,1,1,1),'M34':(2,1,2,1,1),
      'M45':(2,1,1,2,1),'M56':(2,1,1,1,2),'drop':(2,1,1,1,1),
    }
    states=dict(zip(expected,[10,2,8,2,8,2,8,8,2,8,2,5]))
    table=finite_table('K',k,expected,states)
    require(len(set(table.values()))==12,'K twelve distinct children')
    p_rows={key for key,value in table.items() if state(value) in P_STATES}
    require(p_rows=={'D1','D2','D4','D6','M34','M56'},'K exact six P rows')
    replies={'D3':helpers['A'][0],'D5':(2,1,1,1,0,0),'M12':(3,1,1,1,0),
             'M23':helpers['C'][0],'M45':helpers['D'][0]}
    for label,target in replies.items():
        src=table[label]
        exact_edge(src,'D'+str(len(src)),target)
    x=(2,1,1,1,0,0); y=(3,1,1,1,0)
    require(conjugate_word(x)==conjugate_partition(x)==y,'K D5 reply conjugation in two encodings')
    require(set(table)==p_rows|set(replies)|{'drop'},'K complete no-one cover')
    exact_edge((1,1,1,1,1,1,2),'D7',(1,1,1,1,1,1,1))
    exact_edge((1,1,1,1,1,1,1),'M12',k)
    OBS['K_cover']={'P':sorted(p_rows),'one_replies':replies,
                    'fixed_lower_bound':['drop'],'conclusion':'zero present; every child avoids 1'}

@dataclass(frozen=True)
class Linear:
    """An integer coordinate a*h+b, uniformly for the integer h>=0."""
    a: int = 0
    b: int = 0
    def __add__(self, other):
        other=lin(other)
        return Linear(self.a+other.a,self.b+other.b)
    __radd__=__add__
    def __sub__(self, other):
        other=lin(other)
        return Linear(self.a-other.a,self.b-other.b)
    def at(self,h): return self.a*h+self.b
    def data(self): return [self.a,self.b]

def lin(v): return v if isinstance(v,Linear) else Linear(0,v)
def vector(*xs): return tuple(lin(v) for v in xs)
def linear_trim(xs):
    xs=tuple(xs)
    while xs and xs[0]==Linear(): xs=xs[1:]
    if xs:
        require(xs[0].a>=0 and xs[0].b>0,'leading coordinate uniformly positive')
    return xs

def linear_operations(xs):
    """All immediate coordinate operations for a non-branching affine domain."""
    out={}
    for i,v in enumerate(xs):
        require(v.a>=0 and v.b>=0,'coordinate uniformly nonnegative')
        if v==Linear(): continue
        require(v.b>0,'positive/zero boundary must be split explicitly')
        out[f'D{i+1}']=linear_trim(xs[:i]+(v-1,)+xs[i+1:])
    for i in range(len(xs)-1):
        out[f'M{i+1}{i+2}']=xs[:i]+(xs[i]+xs[i+1],)+xs[i+2:]
    out['drop']=xs[:-1]
    return out

def uniform_distinct(left,right):
    """Exclude exact collision for every integer h>=0, by linear equations."""
    if len(left)!=len(right): return True
    root=None
    for x,y in zip(left,right):
        d=x-y
        if d.a==0:
            if d.b!=0: return True
        else:
            r=Fraction(-d.b,d.a)
            if root is not None and r!=root: return True
            root=r
    return root is not None and (root<0 or root.denominator!=1)

def e_power(st,n):
    for _ in range(n): st=step(st,'E')
    return st

def check_even_power_identity():
    # Equality of transformations on ALL states proves arbitrary repetitions,
    # without parameter sampling or executing the old DFA test harness.
    require(all(e_power(st,2)==e_power(st,4) for st in range(len(T))),
            'global transformation identity E^2=E^4 on all 17 states')

def linear_state(xs,domain):
    """One exact DFA state on h=0 or h>=1 using the global E^2 identity."""
    st=0
    for x in xs:
        if x.a==0:
            power=x.b
        else:
            require(x.a>0 and x.a%2==0,'affine E exponent increases by an even amount')
            if domain=='h=0': power=x.b
            elif domain=='h>=1':
                power=x.a+x.b
                require(power>=2,'positive-domain E exponent reaches periodic threshold')
            else: raise ValueError(domain)
        require(power>=0,'DFA exponent nonnegative')
        st=step(e_power(st,power),'N')
    return st

def linear_record(xs): return [v.data() for v in xs]

def linear_table(name,parent,expected,expected_p,expected_state_pairs=None,duplicate_groups=()):
    actual=linear_operations(parent)
    require(actual==expected,name+' complete affine move map')
    classes={}
    for label,value in actual.items(): classes.setdefault(value,[]).append(label)
    duplicates={frozenset(labels) for labels in classes.values() if len(labels)>1}
    require(duplicates=={frozenset(group) for group in duplicate_groups},
            name+' exact symbolic duplicate groups')
    unique=list(classes)
    require(all(uniform_distinct(x,y) for i,x in enumerate(unique)
                for j,y in enumerate(unique) if i<j),
            name+' no additional collision for any integer h>=0')
    pairs={key:(linear_state(value,'h=0'),linear_state(value,'h>=1'))
           for key,value in actual.items()}
    for key,pair in pairs.items():
        require(all((st in P_STATES)==(key in expected_p) for st in pair),
                name+' exact all-domain P/N '+key,pair)
    if expected_state_pairs is not None:
        require(pairs==expected_state_pairs,name+' declared DFA state pairs',pairs)
    OBS.setdefault('linear_tables',{})[name]={
       'parameter':'integer h>=0; each coordinate is [h coefficient, constant]',
       'parent':linear_record(parent),'raw_operations':len(actual),
       'distinct_children':len(unique),'duplicates':[sorted(g) for g in duplicates],
       'P_raw_rows':sorted(expected_p),
       'children':{key:linear_record(value) for key,value in actual.items()},
       'DFA_states_h0_hpos':pairs}
    return actual

def linear_edge(source,label,target):
    require(linear_operations(source)[label]==target,'literal affine edge '+label,
            {'source':linear_record(source),'target':linear_record(target)})

def check_row():
    check_even_power_identity()
    c=Linear(2,2)  # c=2+2h, integer h>=0, covers all positive even c.
    V=lambda v:vector(2,0,1,1,v)
    U=lambda v:vector(2,1,1,0,v)
    R=lambda v:vector(3,1,1,1,v)
    W=lambda v:vector(5,1,v)
    S=lambda v:vector(1,1,3,1,v)
    Trow=lambda v:vector(2,0,1,1,1,v)
    J=lambda v:vector(2,1,1,0,1,v)
    X=lambda v:vector(1,1,1,1,1,1,v)
    defs={'V':V,'U':U,'R':R,'W':W,'S':S,'T':Trow,'J':J,'X':X}

    # Exact c=0 helper inputs, with no family induction at c<0.
    require(V(0)==vector(2,0,1,1,0),'V0 is separately proved E')
    u0=(2,1,1,0,0); u0_conj=(3,1,1,0)
    require(conjugate_word(u0)==conjugate_partition(u0)==u0_conj,
            'U0 conjugate has exact Four III.4 d=1 form')
    require(R(0)==vector(3,1,1,1,0),'R0 is old Y3(3)')
    require(W(0)==vector(5,1,0),'W0 is old Y5(1)')
    require(word((1,1))=='ENEN' and S(0)==vector(1,1,3,1,0),
            'S0 has exact OAE ENEN prefix and old Y3(1) suffix')
    OBS['row_base_domains']={
      'V0':'new base E; checked separately, no row-family use',
      'U0':'conjugate (3,1,d,0) at positive odd d=1; Four III.4 includes endpoint',
      'R0':'Old Lemma 2, odd d=3 and odd n=3',
      'W0':'Old Lemma 2, odd d=5 and odd n=1',
      'S0':'Old section 3.3 Theorem 3, OAE ENEN and odd d=3,n=1',
    }

    v_expected={
      'D1':vector(1,0,1,1,c),'D3':vector(2,0,0,1,c),
      'D4':vector(2,0,1,0,c),'D5':V(c-1),
      'M12':vector(2,1,1,c),'M23':vector(2,1,1,c),
      'M34':vector(2,0,2,c),'M45':vector(2,0,1,c+1),
      'drop':vector(2,0,1,1),
    }
    u_expected={
      'D1':vector(1,1,1,0,c),'D2':vector(2,0,1,0,c),
      'D3':vector(2,1,0,0,c),'D5':U(c-1),
      'M12':vector(3,1,0,c),'M23':vector(2,2,0,c),
      'M34':vector(2,1,1,c),'M45':vector(2,1,1,c),
      'drop':vector(2,1,1,0),
    }
    r_expected={
      'D1':vector(2,1,1,1,c),'D2':vector(3,0,1,1,c),
      'D3':vector(3,1,0,1,c),'D4':vector(3,1,1,0,c),'D5':R(c-1),
      'M12':vector(4,1,1,c),'M23':vector(3,2,1,c),
      'M34':vector(3,1,2,c),'M45':vector(3,1,1,c+1),'drop':vector(3,1,1,1),
    }
    w_expected={
      'D1':vector(4,1,c),'D2':vector(5,0,c),'D3':W(c-1),
      'M12':vector(6,c),'M23':vector(5,c+1),'drop':vector(5,1),
    }
    even_rows={
      'V':(v_expected,'D5',(('M12','M23'),),8),
      'U':(u_expected,'D5',(('M34','M45'),),8),
      'R':(r_expected,'D5',(),10),
      'W':(w_expected,'D3',(),6),
    }
    for name,(expected,central,dups,count) in even_rows.items():
        p=set(expected)-{central}
        table=linear_table(name,defs[name](c),expected,p,duplicate_groups=dups)
        require(len(set(table.values()))==count,name+' declared distinct count')
        require(all(linear_state(table[key],domain)==2 for key in p
                    for domain in ('h=0','h>=1')),name+' every noncentral child in DFA state 2')
        linear_edge(table[central],central,defs[name](c-2))
        require((c-2).a>=0 and (c-2).b==0,name+' induction first target is c=0')
        require((c-(c-2))==Linear(0,2),name+' induction decreases c strictly by two')
        OBS.setdefault('reply_domains',{})[name]={
          'from':'same family at c-1','to':'same family at c-2',
          'c':'>=2 even','target':'>=0 even','base':'c=0'}

    s_expected={
      'D1':vector(1,3,1,c),'D2':vector(1,0,3,1,c),
      'D3':vector(1,1,2,1,c),'D4':vector(1,1,3,0,c),'D5':S(c-1),
      'M12':vector(2,3,1,c),'M23':vector(1,4,1,c),
      'M34':vector(1,1,4,c),'M45':vector(1,1,3,c+1),'drop':vector(1,1,3,1),
    }
    s_states=dict(zip(s_expected,[(12,12),(2,2),(2,2),(2,2),(8,8),
                                  (2,2),(9,9),(2,2),(2,2),(2,2)]))
    s_p=set(s_expected)-{'D1','D5','M23'}
    s_table=linear_table('S',S(c),s_expected,s_p,s_states)
    linear_edge(s_table['D1'],'D1',vector(3,1,c))
    linear_edge(s_table['M23'],'M12',W(c))
    linear_edge(s_table['D5'],'D5',S(c-2))
    require(set(s_table)==s_p|{'D1','M23','D5'},'S every non-P row has a proved one reply')

    t_expected={
      'D1':vector(1,0,1,1,1,c),'D3':vector(2,0,0,1,1,c),
      'D4':vector(2,0,1,0,1,c),'D5':vector(2,0,1,1,0,c),
      'D6':vector(2,0,1,1,1,c-1),
      'M12':vector(2,1,1,1,c),'M23':vector(2,1,1,1,c),
      'M34':vector(2,0,2,1,c),'M45':vector(2,0,1,2,c),
      'M56':V(c+1),'drop':vector(2,0,1,1,1),
    }
    j_expected={
      'D1':vector(1,1,1,0,1,c),'D2':vector(2,0,1,0,1,c),
      'D3':vector(2,1,0,0,1,c),'D5':vector(2,1,1,0,0,c),
      'D6':vector(2,1,1,0,1,c-1),
      'M12':vector(3,1,0,1,c),'M23':vector(2,2,0,1,c),
      'M34':vector(2,1,1,1,c),'M45':vector(2,1,1,1,c),
      'M56':U(c+1),'drop':vector(2,1,1,0,1),
    }
    for name,expected,dups,reply in (
      ('T',t_expected,(('M12','M23'),),V(c)),
      ('J',j_expected,(('M34','M45'),),U(c))):
        p=set(expected)-{'M56','drop'}
        states={key:((2,2) if key in p else (8,8)) for key in expected}
        table=linear_table(name,defs[name](c),expected,p,states,dups)
        require(len(set(table.values()))==10 and len(table)==11,name+' 11 raw / 10 distinct')
        require(len({table[key] for key in p})==8,name+' exactly eight distinct P children')
        linear_edge(table['M56'],'D5',reply)
        require(set(table)==p|{'M56','drop'},name+' complete no-one cover')
    for source,target,label in (
      ((2,0,1,1,1),(1,1,1,2,0),'T drop conjugate Interface c=2'),
      ((2,1,1,0,1),(1,2,1,1,0),'J drop conjugate Endpoint H')):
        require(conjugate_word(source)==conjugate_partition(source)==target,label)

    # Rejected candidate remains rejected; no positive inheritance is inferred.
    l2=(1,1,0,0,1,1,2); lchild=(1,1,0,0,1,1,1)
    exact_edge(l2,'D7',lchild)
    require(conjugate_word(lchild)==conjugate_partition(lchild)==(1,1,1,3,1),
            'L2 counterexample uses exact Interface odd c=3 conjugate')

    x_expected={
      'D1':vector(1,1,1,1,1,c),'D2':vector(1,0,1,1,1,1,c),
      'D3':vector(1,1,0,1,1,1,c),'D4':vector(1,1,1,0,1,1,c),
      'D5':vector(1,1,1,1,0,1,c),'D6':vector(1,1,1,1,1,0,c),
      'D7':X(c-1),
      'M12':vector(2,1,1,1,1,c),'M23':vector(1,2,1,1,1,c),
      'M34':vector(1,1,2,1,1,c),'M45':vector(1,1,1,2,1,c),
      'M56':vector(1,1,1,1,2,c),'M67':vector(1,1,1,1,1,c+1),
      'drop':vector(1,1,1,1,1,1),
    }
    x_states=dict(zip(x_expected,[(12,12),(2,2),(9,9),(2,2),(9,9),(2,2),
                       (3,8),(2,2),(9,9),(2,2),(9,9),(2,2),(14,14),(10,10)]))
    x_p={'D2','D4','D6','M12','M34','M56','M67','drop'}
    x_table=linear_table('X',X(c),x_expected,x_p,x_states)
    linear_edge(x_table['D1'],'drop',vector(1,1,1,1,1))
    linear_edge(x_table['D3'],'M12',Trow(c))
    linear_edge(x_table['D5'],'M12',J(c))
    linear_edge(x_table['M23'],'M12',R(c))
    linear_edge(x_table['M45'],'M34',S(c))
    positive_domain=Linear(2,4)  # c=4+2h, exact inductive branch.
    linear_edge(X(positive_domain-1),'D7',X(positive_domain-2))
    require((positive_domain-2).b==2 and positive_domain-(positive_domain-2)==Linear(0,2),
            'main induction stays within c>=2 and strictly decreases c')
    require(set(x_table)==x_p|{'D1','D3','D5','D7','M23','M45'},'X complete no-one cover')
    # The c=2 central reply was checked literally in check_base().
    require(tuple(v.at(0) for v in x_table['D7'])==(1,1,1,1,1,1,1),
            'c=2 central child is exactly S7')

    # New uses of fixed ledgers, without recomputing their old proofs.
    exact_edge((1,1,1,1,1,1,5),'D7',(1,1,1,1,1,1,4))
    exact_edge((1,1,1,1,1,1,5),'drop',(1,1,1,1,1,1))
    d=Linear(2,3)
    linear_edge(X(d),'D7',X(d-1))
    linear_edge(X(d),'drop',vector(1,1,1,1,1,1))
    require((d-1).b==2 and (d-1).a==2,'all odd d>=3 new one-witness is in even c>=2 domain')
    old_open={'D4','D5','D6','D7','M12','M23','M34'}
    remaining=old_open-{'D7'}
    require(remaining=={'D4','D5','D6','M12','M23','M34'},'exact six remaining parent no-two obligations')
    require(V(6)==vector(2,0,1,1,6),'new V6 exactly matches B6 conditional premise')
    OBS['consequences']={
      'X5_one_witness':'D7 -> X4=1',
      'X5_remaining_no_two':sorted(remaining),
      'odd_rows':'only >=2 for odd d>=3, via zero and one options',
      'B6':'V6=1 satisfies fixed B6 supplement premise; therefore B6>=3',
      'limits':'no exact odd row, X5=2, general Q or staircase conclusion'}

    # Fixed old nodes precede all new layers. Induction is internal to a node,
    # with the explicit c-2 decrease checked above, not a forward theorem call.
    order=['old','E','C','D','A','K','V','U','R','W','S','T','J','X']
    dependencies={
      'E':['old'],'C':['old'],'D':['old'],'A':['old','E'],
      'K':['old','A','C','D'],'V':['E'],'U':['old'],'R':['old'],
      'W':['old'],'S':['old','W'],'T':['old','V'],
      'J':['old','U'],'X':['old','K','R','S','T','J']}
    require(all(order.index(dep)<order.index(node) for node,deps in dependencies.items()
                for dep in deps),'entire positive dependency graph is acyclic')
    OBS['positive_dependency_order']={'order':order,'dependencies':dependencies,
      'internal_inductions':['V:c-2 from c=0','U:c-2 from c=0','R:c-2 from c=0',
                             'W:c-2 from c=0','S:c-2 from c=0','X:c-2 from c=2']}
    OBS['minor_citation_correction']='Old lifting result is section 3.3, Theorem 3; not Theorem 3.3.'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--base-proof',type=Path,required=True)
    parser.add_argument('--row-proof',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    if ROW_SHA is None: raise RuntimeError('Row draft not yet handed off; no execution permitted')
    texts={
      'base':bind_file(args.base_proof,BASE_SHA,'base original'),
      'row':bind_file(args.row_proof,ROW_SHA,'row original'),
    }
    source_texts={}
    source_records={}
    for path,expected in SOURCE_HASHES.items():
        b=subprocess.check_output(['git','show',COMMIT+':'+path],cwd=args.repo)
        require(digest(b)==expected,'fixed source hash '+path)
        source_texts[path]=b.decode()
        source_records[path]={'sha256':digest(b),'bytes':len(b)}
    dfa=ast.parse(source_texts['research/crim4_family_automaton_check.py'])
    assigns={n.targets[0].id:n.value for n in dfa.body if isinstance(n,ast.Assign)
             and isinstance(n.targets[0],ast.Name)}
    require(ast.literal_eval(assigns['TRANSITIONS'])==T,'static DFA transitions match accepted source')
    accepting=assigns['ACCEPTING']
    require(isinstance(accepting,ast.Call) and isinstance(accepting.func,ast.Name)
            and accepting.func.id=='frozenset' and ast.literal_eval(accepting.args[0])==P_STATES,
            'static acceptance set; no old executable import')
    check_base()
    check_row()
    args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported within stated scopes, relative to accepted fixed source theorems',
            'source_commit':COMMIT,'original_hashes':{'base':BASE_SHA,'row':ROW_SHA},
            'checks':CHECKS,'observations':OBS,
            'limits':['no SG evaluator/recursion','no game-tree expansion','no parameter sweep',
                      'no old test/certificate/CI execution','positive imports read, not reproved']}
    (args.out/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'source_commit':COMMIT,'sources':source_records},indent=2)+'\n')
    print(json.dumps({'assertions':len(CHECKS),'all_checks_true':all(x['ok'] for x in CHECKS),
                      'math_checker_reruns_for_publication':0,'output':str(args.out/'observations.json')}))

if __name__=='__main__': main()

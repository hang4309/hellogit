#!/usr/bin/env python3
"""Independent symbolic checker for the frozen odd-B / D4 proof only.

No SG evaluator, recursive game search, parameter sampling, or old program
execution. The sole finite iteration below closes fixed DFA state orbits.
"""
from __future__ import annotations
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess

COMMIT='f03275461ca53370cce7fc7686566c8dbeb6a59d'
PROOF_SHA='754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8'
SOURCES={
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
DFA=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
P={0,1,2,4,10,14,16}
CHECKS=[]
OBS={}

def require(condition,label):
    CHECKS.append({'claim':label,'passed':bool(condition)})
    if not condition: raise AssertionError(label)

def sha(raw): return hashlib.sha256(raw).hexdigest()

@dataclass(frozen=True)
class Affine:
    """a*h+b for arbitrary integer h>=0."""
    a:int=0
    b:int=0
    def __add__(self,v):
        v=aff(v); return Affine(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __sub__(self,v):
        v=aff(v); return Affine(self.a-v.a,self.b-v.b)
    def data(self): return [self.a,self.b]

def aff(v): return v if isinstance(v,Affine) else Affine(0,v)
def vec(*xs): return tuple(aff(x) for x in xs)
def encode(xs): return [x.data() for x in xs]
def trim(xs):
    xs=tuple(xs)
    while xs and xs[0]==Affine(): xs=xs[1:]
    if xs: assert xs[0].b>0 and xs[0].a>=0
    return xs

def move(xs,kind,index=None):
    if kind=='drop': return xs[:-1]
    i=index-1
    if kind=='D':
        assert xs[i].b>0 and xs[i].a>=0
        return trim(xs[:i]+(xs[i]-1,)+xs[i+1:])
    if kind=='M':
        assert 0<=i<len(xs)-1
        return xs[:i]+(xs[i]+xs[i+1],)+xs[i+2:]
    raise ValueError(kind)

def immediate(xs):
    assert xs and xs[0].b>0
    out={}
    for i,v in enumerate(xs,1):
        assert v.a>=0 and v.b>=0
        if v==Affine(): continue
        assert v.b>0, 'split a positive/zero parameter boundary explicitly'
        out['D'+str(i)]=move(xs,'D',i)
    for i in range(1,len(xs)):
        out[f'M{i}{i+1}']=move(xs,'M',i)
    out['drop']=move(xs,'drop')
    return out

def disjoint_for_all_h(x,y):
    if len(x)!=len(y): return True
    root=None
    for p,q in zip(x,y):
        z=p-q
        if z.a==0:
            if z.b!=0: return True
        else:
            r=Fraction(-z.b,z.a)
            if root is not None and root!=r: return True
            root=r
    return root is not None and (root<0 or root.denominator!=1)

def read_word(w,start=0):
    q=start
    for letter in w: q=DFA[q][letter=='N']
    return q

def fixed_word(xs):
    assert all(x.a==0 and x.b>=0 for x in xs)
    return ''.join('E'*x.b+'N' for x in xs)

def exact_orbit(xs):
    """All states for h>=0, closing the deterministic finite EE orbit."""
    if all(x.a==0 for x in xs):
        return {'constant':True,'final_states':[read_word(fixed_word(xs))]}
    assert all(x.a==0 for x in xs[:-1]) and xs[-1].a==2 and xs[-1].b>=0
    prefix=fixed_word(xs[:-1]); base=xs[-1].b
    q=read_word('E'*base,read_word(prefix))
    seen={}; orbit=[]
    while q not in seen:
        seen[q]=len(orbit); orbit.append(q)
        q=read_word('EE',q)
    return {'constant':False,'base_exponent':base,'prefix':prefix,
            'pre_N_orbit':orbit,'cycle_start':seen[q],
            'final_states':[read_word('N',s) for s in orbit]}

def check_table(name,parent,expected,duplicates,expected_states,expected_preN):
    actual=immediate(parent)
    require(actual==expected,name+': complete immediate operation map')
    classes={}
    for label,child in actual.items(): classes.setdefault(child,[]).append(label)
    found={frozenset(labels) for labels in classes.values() if len(labels)>1}
    require(found=={frozenset(x) for x in duplicates},name+': exact duplicate groups')
    keys=list(classes)
    require(all(disjoint_for_all_h(x,y) for i,x in enumerate(keys) for y in keys[i+1:]),
            name+': no additional collision for any integer h>=0')
    orbits={}
    for label,child in actual.items():
        record=exact_orbit(child); orbits[label]=record
        require(set(record['final_states'])=={expected_states[label]},name+': all-parameter DFA '+label)
        if label in expected_preN:
            base,q=expected_preN[label]
            require(record['base_exponent']==base and record['pre_N_orbit']==[q]
                    and record['cycle_start']==0,name+': exact declared EE-fixed state '+label)
    OBS[name]={'parent':encode(parent),'parameter':'integer h>=0; coordinate format [a,b] = a*h+b',
               'raw_count':len(actual),'distinct_count':len(classes),
               'duplicates':[sorted(g) for g in found],
               'children':{k:encode(v) for k,v in actual.items()},'orbits':orbits}
    return actual

def edge(label,source,kind,index,target):
    require(move(source,kind,index)==target,'literal reply: '+label)
    OBS.setdefault('replies',{})[label]={'source':encode(source),'operation':kind,
                                         'local_index':index,'target':encode(target)}

def check_new_claims():
    c=Affine(2,2); d=Affine(2,3)
    lam=lambda n:vec(2,0,1,n)
    b=lambda n:vec(1,1,0,1,1,n)
    L={
      'D1':vec(1,0,1,c),'D3':vec(2,0,0,c),'D4':lam(c-1),
      'M12':vec(2,1,c),'M23':vec(2,1,c),'M34':vec(2,0,c+1),'drop':vec(2,0,1)}
    L_states={k:(8 if k in {'M34','drop'} else 2) for k in L}
    L_pre={'D1':(2,5),'D3':(2,5),'D4':(1,5),'M12':(2,5),'M23':(2,5),'M34':(3,4)}
    L_table=check_table('Lambda_even',lam(c),L,[('M12','M23')],L_states,L_pre)
    L_zero={'D1','D3','D4','M12','M23'}; L_one={'M34','drop'}
    require(len(set(L_table.values()))==6 and len(L_table)==7,'Lambda: seven operations / six distinct children')
    require(all(L_states[k] in P for k in L_zero),'Lambda: every zero claim is accepted by DFA')
    require(set(L_table)==L_zero|L_one and not L_zero&L_one,'Lambda: full exact zero/one cover')
    require((c+1).a==2 and (c+1).b==3,'Lambda M34: positive odd D-row domain c+1>=3')
    require(L_table['drop']==vec(2,0,1),'Lambda drop: exact fixed SG-1 short input')
    require((c-1).b==1 and L_pre['D4']==(1,5),'Lambda c=2 predecessor covered by same exact DFA identity')

    B={
      'D1':vec(1,0,1,1,d),'D2':vec(1,0,0,1,1,d),
      'D4':vec(1,1,0,0,1,d),'D5':vec(1,1,0,1,0,d),'D6':b(d-1),
      'M12':vec(2,0,1,1,d),'M23':vec(1,1,1,1,d),'M34':vec(1,1,1,1,d),
      'M45':vec(1,1,0,2,d),'M56':vec(1,1,0,1,d+1),'drop':vec(1,1,0,1,1)}
    B_states=dict(zip(B,[5,14,14,14,9,8,8,8,14,9,12]))
    B_pre={'D1':(3,8),'D2':(3,11),'D4':(3,11),'D5':(3,11),'D6':(2,12),
           'M12':(3,4),'M23':(3,4),'M34':(3,4),'M45':(3,11),'M56':(4,12)}
    B_table=check_table('B_odd',b(d),B,[('M23','M34')],B_states,B_pre)
    require(len(B_table)==11 and len(set(B_table.values()))==10,'B: eleven operations / ten distinct children')
    zero={'D2','D4','D5','M45'}; one={'M23','M34','M56'}; no_two={'D1','D6','M12','drop'}
    require(all(B_states[k] in P for k in zero),'B: four exact zero children')
    require(len({B_table[k] for k in one})==2,'B: two distinct fixed SG-1 children')
    require(set(B_table)==zero|one|no_two and not(zero&one or zero&no_two or one&no_two),
            'B: complete zero/one/no-two cover')
    edge('B D1 -> P1',B_table['D1'],'drop',None,vec(1,0,1,1))
    edge('B D6 -> A_(d-1)',B_table['D6'],'M',2,vec(1,1,1,1,d-1))
    edge('B M12 -> Lambda_(d+1)',B_table['M12'],'M',4,lam(d+1))
    edge('B drop -> B-star',B_table['drop'],'drop',None,vec(1,1,0,1))
    require((d-1)==Affine(2,2),'d=3 endpoint: A_(d-1) starts at even parameter 2')
    require((d+1)==Affine(2,4),'d=3 endpoint: Lambda/Z_(d+1) start at even parameter 4')
    require(d==Affine(2,3),'A_d uses positive odd parameter, minimum 3')

    parent=vec(1,1,1,1,1,1,d)
    d4=vec(1,1,1,0,1,1,d)
    edge('X_d D4 identified',parent,'D',4,d4)
    edge('D4 first decrement and leading-zero trim',d4,'D',1,b(d))
    old={'D4','D5','D6','M12','M23','M34'}
    require(old-{'D4'}=={'D5','D6','M12','M23','M34'},'only D4 removed from accepted six-obligation ledger')
    OBS['source_domain_reading']={
      'D_row':'Four I.2 / II (0.1): positive odd argument gives 1; c+1>=3',
      'short_Lambda_drop':'Four II.1: (2,0,1)=1',
      'P1':'Four II.2 P_c odd-positive formula includes c=1; hence (1,0,1,1)=2',
      'B_star':'Four II.2 explicit fixed short proof gives (1,1,0,1)=2',
      'A_d':'Four II statement positive odd d>=3 gives 1',
      'A_d_minus_1':'Four II statement even d-1>=2 gives 2',
      'Z_d_plus_1':'Four II.2 (2.1), even d+1>=4 lies inside c>=2',
      'old_J_limit':'Four II.2 only used J_c!=1; exact Lambda_even=2 is newly proved here',
      'dependencies':'fixed inputs -> Lambda_even -> B_odd -> D4 exclusion; no induction or positive odd-Lambda/B-even premise'}
    OBS['mathematical_scope']={'new':'Lambda_even=2, B_odd=2, D4(d)!=2 for odd d>=3',
                               'remaining_parent_no_two':['D5','D6','M12','M23','M34'],
                               'not_proved':['the other five exclusions','X5(6,0)=2','general Q','staircase conclusion']}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--proof',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    raw=args.proof.read_bytes()
    require(sha(raw)==PROOF_SHA and len(raw)==9810,'proof SHA/length checked before decode')
    proof_text=raw.decode()
    records={}; source_text={}
    for path,expected in SOURCES.items():
        raw=subprocess.check_output(['git','show',COMMIT+':'+path],cwd=args.repo)
        require(sha(raw)==expected,'fixed source blob: '+path)
        records[path]={'sha256':sha(raw),'bytes':len(raw)};source_text[path]=raw.decode()
    tree=ast.parse(source_text['research/crim4_family_automaton_check.py'])
    assigns={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign)
             and isinstance(n.targets[0],ast.Name)}
    require(ast.literal_eval(assigns['TRANSITIONS'])==DFA,'static transition literal agrees with accepted source')
    accepting=assigns['ACCEPTING']
    require(isinstance(accepting,ast.Call) and isinstance(accepting.func,ast.Name)
            and accepting.func.id=='frozenset' and ast.literal_eval(accepting.args[0])==P,
            'static accepting-set literal agrees; no old executable import')
    check_new_claims()
    args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported, relative to accepted fixed positive theorem inputs',
            'proof_sha256':PROOF_SHA,'source_commit':COMMIT,'checks':CHECKS,'observations':OBS,
            'limits':['no SG computation or recursion','no game-tree expansion','no parameter sweep',
                      'no old program/test/certificate/CI execution','positive theorem meaning/domains manually read']}
    (args.out/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'fixed_source_commit':COMMIT,'sources':records},indent=2)+'\n')
    print(json.dumps({'exit_status':'all stated checks completed','checks':len(CHECKS),
                      'tables':{'Lambda':'7 raw / 6 distinct','B':'11 raw / 10 distinct'},
                      'remaining_parent_no_two':['D5','D6','M12','M23','M34']}))

if __name__=='__main__': main()

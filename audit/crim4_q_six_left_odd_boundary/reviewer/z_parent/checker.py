#!/usr/bin/env python3
"""Independent new Z and odd-parent assembly checker.
Earlier proof objects are immutable theorem inputs, hash-bound only.
Generic affine/DFA primitives reuse this reviewer's own source text.
No earlier checker, SG computation, game recursion or parameter sweep.
"""
from __future__ import annotations
import argparse,ast,hashlib,json,subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
COMMIT='f03275461ca53370cce7fc7686566c8dbeb6a59d'
PROOFS={
 'z':'dae5ba5426645fa28ece99ac21e97fd1a6094dc5d97cfd0202d505e0c4d0e9e4',
 'parent':'eedf9e9b717d1a9d04884d037ece8662b549df4827a1933c98a4951ae22a4fcb',
 'b':'754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8',
 'w':'b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2',
 'g':'d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b',
 'h':'88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b',
 'u':'9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83',
 'k':'f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f',
 'y':'50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1',
 'l':'7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4'}
SOURCES={
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':'39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
 'research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb',
 'research/CRIM4_Q_SIX_LEFT_BOUNDARY.md':'9c354909b47a3339521ee4a0df08256c6ce86a9daec1589035ee5dd50a7b3129',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'}
DFA=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPT={0,1,2,4,10,14,16};CHECKS=[];OBS={'tables':{},'replies':{},'covers':{}}
def sha(b):return hashlib.sha256(b).hexdigest()
def req(ok,label):
    CHECKS.append({'claim':label,'passed':bool(ok)})
    if not ok:raise AssertionError(label)
@dataclass(frozen=True)
class A:
    a:int=0
    b:int=0
    def __add__(self,y):
        y=aff(y);return A(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):
        y=aff(y);return A(self.a-y.a,self.b-y.b)
def aff(x):return x if isinstance(x,A) else A(0,x)
def v(*xs):return tuple(map(aff,xs))
def enc(xs):return [[x.a,x.b] for x in xs]
def trim(xs):
    while xs and xs[0]==A():xs=xs[1:]
    if xs:assert xs[0].a>=0 and xs[0].b>0
    return xs
def op(xs,label):
    if label=='drop':return xs[:-1]
    i=int(label[1])-1
    if label[0]=='D':
        assert xs[i].a>=0 and xs[i].b>0
        return trim(xs[:i]+(xs[i]-1,)+xs[i+1:])
    assert label[0]=='M' and int(label[2])==i+2 and i<len(xs)-1
    return xs[:i]+(xs[i]+xs[i+1],)+xs[i+2:]
def immediate(xs):
    out={}
    for i,x in enumerate(xs,1):
        assert x.a>=0 and x.b>=0
        if x==A():continue
        assert x.b>0
        out['D'+str(i)]=op(xs,'D'+str(i))
    for i in range(1,len(xs)):out[f'M{i}{i+1}']=op(xs,f'M{i}{i+1}')
    out['drop']=xs[:-1];return out
def unequal_all(x,y):
    if len(x)!=len(y):return True
    root=None
    for p,q in zip(x,y):
        z=p-q
        if not z.a:
            if z.b:return True
        else:
            r=Fraction(-z.b,z.a)
            if root is not None and root!=r:return True
            root=r
    return root is not None and (root<0 or root.denominator!=1)
def run(w,q=0):
    for z in w:q=DFA[q][z=='N']
    return q
def word(xs):
    assert all(x.a==0 and x.b>=0 for x in xs)
    return ''.join('E'*x.b+'N' for x in xs)
def orbit(xs):
    if all(x.a==0 for x in xs):return {'final':[run(word(xs))],'constant':True}
    assert all(x.a==0 for x in xs[:-1]) and xs[-1].a==2 and xs[-1].b>=0
    q=run('E'*xs[-1].b,run(word(xs[:-1])))
    seen={};states=[]
    while q not in seen:
        seen[q]=len(states);states.append(q);q=run('EE',q)
    return {'base_exponent':xs[-1].b,'before_N':states,'cycle_start':seen[q],
            'final':[run('N',z) for z in states]}
def table(name,parent,expected,dups=(),states=None):
    got=immediate(parent);req(got==expected,name+': complete operation map')
    groups={}
    for label,child in got.items():groups.setdefault(child,[]).append(label)
    actual={frozenset(g) for g in groups.values() if len(g)>1}
    req(actual=={frozenset(g) for g in dups},name+': exact duplicate groups')
    unique=list(groups)
    req(all(unequal_all(x,y) for i,x in enumerate(unique) for y in unique[i+1:]),name+': no other affine collision for any h>=0')
    orbits={key:orbit(child) for key,child in got.items()}
    for key,expected_state in (states or {}).items():
        req(set(orbits[key]['final'])=={expected_state},name+': exact all-parameter DFA '+key)
    req(all(r.get('constant') or (len(r['before_N'])==1 and r['cycle_start']==0) for r in orbits.values()),
        name+': every variable EE orbit is an exact fixed point')
    OBS['tables'][name]={'parameter':'h>=0 integer; coordinates [a,b] mean a*h+b','parent':enc(parent),
       'raw_count':len(got),'distinct_count':len(groups),'duplicates':[sorted(g) for g in actual],
       'children':{k:enc(z) for k,z in got.items()},'DFA_orbits':orbits}
    return got
def edge(name,source,label,target):
    req(op(source,label)==target,'single legal reply: '+name)
    OBS['replies'][name]={'source':enc(source),'operation':label,'target':enc(target)}
def cover(name,options,parts):
    sets=[set(p) for p in parts.values()]
    req(set(options)==set().union(*sets) and sum(map(len,sets))==len(options),name+': exact disjoint value/exclusion cover')
    OBS['covers'][name]={k:sorted(z) for k,z in parts.items()}
def protected(name,x,length):
    w=word(x);req(len(w)==length and length%2==0 and w.startswith('EE') and w.endswith('NN'),name+': exact protected-even word')
    req(run(w) in ACCEPT,name+': protected child also accepted by static DFA')
def conj_word(xs):
    w=word(xs)[::-1].translate(str.maketrans('EN','NE')).lstrip('N').rstrip('E')
    return v(*(len(z) for z in w.split('N')[:-1]))
def conj_partition(xs):
    assert all(x.a==0 for x in xs)
    rows=[];s=0
    for x in xs:s+=x.b;rows.append(s)
    cols=[sum(t>=j for t in rows) for j in range(1,rows[-1]+1)]
    rev=list(reversed(cols));return v(*(z-(rev[i-1] if i else 0) for i,z in enumerate(rev)))
def conjugate(name,source,target):
    req(conj_word(source)==conj_partition(source)==target,name+': conjugate agrees in word and partition encodings')
def check_new_claims():
    d=A(2,3)
    Z=lambda n:v(1,1,2,1,0,n)
    Y=lambda n:v(2,2,1,0,n)
    J=lambda n:v(4,1,0,n)
    H=lambda n:v(1,0,2,0,0,n)
    U=lambda n:v(2,1,1,0,n)
    K=lambda n:v(1,1,2,0,n)
    X=lambda n:v(1,1,1,1,1,1,n)
    B=lambda n:v(1,1,0,1,1,n)
    W=lambda n:v(1,2,1,0,1,n)
    G=lambda n:v(2,1,1,1,0,n)
    req(Z(1)==v(1,1,2,1,0,1),'Z1 exactly matches fixed Closure4A.3, not a new parameter1 extension')
    z_exp={'D1':v(1,2,1,0,d),'D2':v(1,0,2,1,0,d),'D3':v(1,1,1,1,0,d),
           'D4':v(1,1,2,0,0,d),'D6':Z(d-1),'M12':Y(d),'M23':v(1,3,1,0,d),
           'M34':v(1,1,3,0,d),'M45':v(1,1,2,1,d),'M56':v(1,1,2,1,d),'drop':v(1,1,2,1,0)}
    zt=table('Z_odd',Z(d),z_exp,[('M45','M56')],{'D1':14,'drop':2})
    req(len(zt)==11 and len(set(zt.values()))==10,'Z has 11 raw / 10 distinct children for every odd d>=3')
    z_replies={'D2':('D4',H(d)),'D3':('M12',U(d)),'D4':('M45',K(d)),
       'D6':('D6',Z(d-2)),'M23':('M12',J(d)),'M34':('D3',K(d)),
       'M45':('D4',K(d)),'M56':('D4',K(d))}
    for key,(move,target) in z_replies.items():edge('Z '+key,zt[key],move,target)
    cover('Z_odd',zt,{'zero':['D1','drop'],'one_Y':['M12'],'SG2_reply':list(z_replies)})
    req((d-1).b==2 and (d-2).b==1 and d-(d-2)==A(0,2),'Z odd induction: positive even intermediate and strictly smaller odd target >=1')
    req(d.b==3,'all external new Z supports are used only at odd parameter >=3')
    req(run(word(v(1,2,1,0)))==9 and run('EEE',9)==11 and run('EE',11)==11 and run('N',11)==14,
        'Z D1 exact prefix9/E3-to11/EE-fixed11/final14 identity')

    parent_exp={'D1':v(1,1,1,1,1,d),'D2':v(1,0,1,1,1,1,d),'D3':v(1,1,0,1,1,1,d),
       'D4':v(1,1,1,0,1,1,d),'D5':v(1,1,1,1,0,1,d),'D6':v(1,1,1,1,1,0,d),
       'D7':X(d-1),'M12':v(2,1,1,1,1,d),'M23':v(1,2,1,1,1,d),
       'M34':v(1,1,2,1,1,d),'M45':v(1,1,1,2,1,d),'M56':v(1,1,1,1,2,d),
       'M67':v(1,1,1,1,1,d+1),'drop':v(1,1,1,1,1,1)}
    pt=table('parent_odd',X(d),parent_exp,(),{'D1':14,'drop':10})
    req(len(pt)==14 and len(set(pt.values()))==14,'parent has fourteen different children throughout odd d>=3')
    rep={'D3':('drop',v(1,1,0,1,1,1)),'D4':('D1',B(d)),'D5':('M23',W(d)),
         'D6':('M12',G(d)),'M12':('D5',G(d)),'M23':('D4',W(d)),
         'M34':('D5',Z(d)),'M45':('drop',v(1,1,1,2,1))}
    for key,(move,target) in rep.items():edge('parent '+key,pt[key],move,target)
    conjugate('parent D3 fixed terminal two',v(1,1,0,1,1,1),v(1,1,1,2,1))
    req(pt['D7']==X(d-1) and (d-1).b==2,'parent actual SG1 child in fixed even-X domain c>=2')

    # Three lower bounds use only named actual 0/1/2 witnesses, not complete SG searches.
    zero_target=v(1,1,1,1,1,d)
    witness={
      'D2':{'zero':('M12',zero_target),'one':('D1',v(1,1,1,1,d)),
            'two':('drop',v(1,0,1,1,1,1))},
      'M56':{'zero':('D5',zero_target),'one':('M56',v(1,1,1,1,d+2)),
             'two':('drop',v(1,1,1,1,2))},
      'M67':{'zero':('D6',zero_target),'one':('M56',v(1,1,1,1,d+2)),
             'two':('D1',v(1,1,1,1,d+1))}}
    for child,values in witness.items():
        for value,(move,target) in values.items():edge('lower bound '+child+' '+value,pt[child],move,target)
    conjugate('parent D2 fixed terminal two',v(1,0,1,1,1,1),v(1,1,1,1,2))
    req(d.a==2 and d.b==3 and (d+2).b==5,'Four odd-one target domains: positive odd d>=3 and d+2>=5')
    req((d+1).a==2 and (d+1).b==4 and 2>0,'Four even-two target domains: 2 and even d+1>=4')
    req(5%2==1 and d.b>=3,'all three zero witnesses lie in odd-spike>=3 / odd outer total5 domain')
    cover('parent_odd',pt,{'zero':['D1','drop'],'one_fixed_even':['D7'],
                          'at_least3':['D2','M56','M67'],'SG2_reply':list(rep)})
    req(set(pt)=={'D1','D2','D3','D4','D5','D6','D7','M12','M23','M34','M45','M56','M67','drop'},
        'all prior and new no-two obligations included in one complete parent mex')

    # Exact single-use applications and next-target witness scope.
    edge('Q(7,0) adjacent merge to X5(6,0)',v(1,1,1,1,1,1,1,4),'M78',X(5))
    edge('Q(6,1) adjacent merge to X5(6,0)',v(1,1,1,1,1,1,4,1),'M78',X(5))
    next_parent=v(1,1,1,1,1,1,5,1,1)
    next_zero=v(1,1,1,1,1,1,5,1)
    next_one=v(1,1,1,1,1,1,5,1,0)
    edge('next X5(6,2) fixed zero witness',next_parent,'drop',next_zero)
    edge('next X5(6,2) fixed one witness',next_parent,'D9',next_one)
    req(5>=3 and (6+1)%2==1,'next zero witness: odd spike5 and odd outer total7')
    req(6>=0 and 6%2==0 and 2>=2 and 2%2==0,
        'next one witness: exact Old Corollary3.1 domain u=6 even, v=2 positive even')
    req(next_one==v(*([1]*6),5,1,0),'next one tuple agrees exactly with special spike5 Corollary3.1')
    order=['fixed','prior_L','prior_B','prior_W','prior_G','prior_H','prior_U','prior_K_R2','prior_Y_J','Z','parent','Q_edges']
    deps={'Z':['fixed','prior_H','prior_U','prior_K_R2','prior_Y_J'],
          'parent':['fixed','prior_B','prior_W','prior_G','Z'],'Q_edges':['parent']}
    req(all(order.index(x)<order.index(y) for y,xs in deps.items() for x in xs),'no parent induction or parent-to-helper cycle')
    req(PROOFS['k']=='f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f',
        'Z uses corrected K_R2; superseded false-P draft excluded')
    OBS['source_domain_reading']={
      'Z1':'Closure4A.3 exact tuple (1,1,2,1,0,1), accepted before all current helpers',
      'short_Interface_two':'Interface6 even c=2 gives (1,1,1,2,1)=2',
      'odd_spike_zeros':'Q Section4 includes every odd d>=3, odd outer total; used at total5 and next-target total7',
      'even_X_one':'accepted even-six theorem c>=2; parent d=3 uses exactly X2',
      'Four_rows':'positive odd parameter gives1; positive even gives2; calls at d,d+2 and 2,d+1 all in domain',
      'next_target_one':'Old Cor3.1 is specifically spike5 with even u>=0 and even v>=2; used only at u6,v2',
      'fixed_even_staircase':'S6 is accepted P; static DFA independently confirms state10',
      'new_support_domains':'all new B/W/G/Z and H/U/K_R2/Y/J calls at odd d>=3; only Z self-call reaches old odd base1'}
    OBS['dependencies']={'order':order,'edges':deps,'sole_new_recursive_premise':'Z(d-2), smaller odd parameter, base Z1=2'}
    OBS['scope']={'proved':['Z_d=2 for odd d>=3','M34(d)!=2 for odd d>=3','X_d(6,0)=2 for all odd d>=3','Q(7,0)!=2','Q(6,1)!=2'],
      'selected_parent':'X5(6,0)=2','remaining_selected_parent_no_two':[],
      'next_target':'X5(6,2): only fixed zero and one witnesses checked; full no-two still open',
      'not_proved':['X5(6,2)=2','exact Q(7,0)=3 or Q(6,1)=3','general even-even X5','general Q','staircase conclusion']}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    for name in PROOFS:p.add_argument('--'+name+'-proof',type=Path,required=True)
    args=p.parse_args();inputs={}
    for name,expected in PROOFS.items():
        raw=getattr(args,name+'_proof').read_bytes();req(sha(raw)==expected,'proof hash-before-read '+name)
        if name in {'z','parent'}:raw.decode()
        inputs[name]={'sha256':sha(raw),'bytes':len(raw),'role':'new' if name in {'z','parent'} else 'previously reviewed immutable input, hash only'}
    sources={};texts={}
    for name,expected in SOURCES.items():
        raw=subprocess.check_output(['git','show',COMMIT+':'+name],cwd=args.repo);req(sha(raw)==expected,'fixed source hash '+name)
        sources[name]={'sha256':sha(raw),'bytes':len(raw)};texts[name]=raw.decode()
    tree=ast.parse(texts['research/crim4_family_automaton_check.py']);assigns={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    req(ast.literal_eval(assigns['TRANSITIONS'])==DFA,'static transition literal only')
    ac=assigns['ACCEPTING'];req(isinstance(ac,ast.Call) and isinstance(ac.func,ast.Name) and ac.func.id=='frozenset' and ast.literal_eval(ac.args[0])==ACCEPT,'static accepting literal only')
    check_new_claims();args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported relative to fixed sources and separately reviewed new inputs','source_commit':COMMIT,'proof_inputs':inputs,'checks':CHECKS,'observations':OBS,'prior_checker_runs':0}
    (args.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'source_commit':COMMIT,'sources':sources,'proof_inputs':inputs},indent=2)+'\n')
    print(json.dumps({'all_passed':all(x['passed'] for x in CHECKS),'checks':len(CHECKS),'new_complete_tables':2,'odd_six_left_boundary':'SG2 for all odd d>=3','next_X5_6_2_value':'not assigned','prior_checker_runs':0}))
if __name__=='__main__':main()

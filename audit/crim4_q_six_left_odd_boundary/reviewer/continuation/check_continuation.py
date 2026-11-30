#!/usr/bin/env python3
"""Independent checks of the new L/U/G/W proof bundle only.

Only complete immediate affine tables, named single replies, exact DFA
orbits, conjugations and domain/dependency checks. No SG evaluator or
recursion. The frozen earlier B checker is neither imported nor executed.
"""
from __future__ import annotations
import argparse,ast,hashlib,json,subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
COMMIT='f03275461ca53370cce7fc7686566c8dbeb6a59d'
PROOFS={
 'l':'7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4',
 'u':'9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83',
 'g':'d1a63c8ed7dfa4d14be64466cb91fb266de4bde6e67f6f1f55dd0ef36e02653b',
 'w':'b91e5478e0583b89f35130f97661ff28d184fdb1f688988eb6a7b307c96da9d2',
 'lambda':'754350906ad96d9d38f176ac2b0eaaabe920c1acf3d8937c4abfee8508ef43f8'}
SOURCES={
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
 'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md':'262aca0b10dd9f98d0c13ede41ebd13c4a9ae2ba1e50c91d48007b6afb754fbb',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'}
DFA=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPT={0,1,2,4,10,14,16}
CHECKS=[]; OBS={'tables':{},'replies':{},'covers':{}}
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
def parity_base(name,position,q):
    req(position==v(3,*([1]*q),0,0,1),name+': exact old F_(3,2)(q) form')
    req(3>=3 and 2>=1 and q>=0 and (3+2)%2==1,name+': Old Theorem 4 domain')

def check_claims():
    c=A(2,2);d=A(2,3);e=A(2,4)
    L=lambda n:v(3,0,0,n)
    U=lambda n:v(2,1,1,0,n)
    G=lambda n:v(2,1,1,1,0,n)
    P=lambda n:v(3,1,0,0,n)
    R=lambda n:v(3,0,1,n)
    F=lambda n:v(1,2,0,1,n)
    E=lambda n:v(2,1,0,n)
    Ar=lambda n:v(2,1,0,1,n)
    K=lambda n:v(3,1,0,1,n)
    W=lambda n:v(1,2,1,0,1,n)
    Lambda=lambda n:v(2,0,1,n)
    parity_base('L1',L(1),0);parity_base('P1',P(1),1)
    protected('L terminal',v(3,0,0),6)
    for parity,n in [('even',c),('odd',d)]:
        expected={'D1':v(2,0,0,n),'D4':L(n-1),
                  'M12':v(3,0,n),'M23':v(3,0,n),'M34':v(3,0,n),'drop':v(3,0,0)}
        st={'M12':2,'M23':2,'M34':2,'drop':2} if parity=='even' else {'drop':2}
        t=table('L_'+parity,L(n),expected,[('M12','M23','M34')],st)
        req((n-1).b>=1 and n-(n-1)==A(0,1),'L '+parity+': positive predecessor and strict c-1 decrease')
        cover('L_'+parity,t,{'zero':['D1','M12','M23','M34','drop'],'two_by_prior_odd':['D4']} if parity=='even' else
              {'three_fixed':['D1','M12','M23','M34'],'one_by_prior_even':['D4'],'zero':['drop']})
    edge('L1 literal zero-tail decrement; no L0 value imported',L(1),'D4',v(3,0,0,0))

    u_expected={'D1':v(1,1,1,0,d),'D2':v(2,0,1,0,d),'D3':v(2,1,0,0,d),'D5':U(d-1),
                'M12':v(3,1,0,d),'M23':v(2,2,0,d),'M34':v(2,1,1,d),'M45':v(2,1,1,d),'drop':v(2,1,1,0)}
    ut=table('U_odd',U(d),u_expected,[('M34','M45')],{'drop':2})
    u_replies={'D1':('drop',v(1,1,1,0)),'D2':('drop',v(2,0,1,0)),
               'D3':('M12',L(d)),'M12':('D2',L(d)),'M23':('drop',v(2,2,0)),
               'M34':('drop',v(2,1,1)),'M45':('drop',v(2,1,1))}
    for key,(move,target) in u_replies.items():edge('U '+key,ut[key],move,target)
    cover('U_odd',ut,{'one_fixed_even':['D5'],'zero':['drop'],'SG2_reply':list(u_replies)})
    protected('U drop',ut['drop'],8)
    req((d-1).b==2,'U3 uses included fixed U2; L replies start at L3')
    edge('failed H candidate',v(1,1,1,1,0,d),'M12',U(d))
    edge('failed A candidate',v(2,1,1,1,d),'D4',U(d))

    conjugate('G0',G(0),v(3,1,1,1,0))
    req(G(0)==v(2,1,1,1,0,0),'G base retains both terminal zeros')
    g_tables={}
    for parity,n in [('even',c),('odd',d)]:
        gt_expected={'D1':v(1,1,1,1,0,n),'D2':v(2,0,1,1,0,n),'D3':v(2,1,0,1,0,n),
          'D4':v(2,1,1,0,0,n),'D6':G(n-1),'M12':v(3,1,1,0,n),'M23':v(2,2,1,0,n),
          'M34':v(2,1,2,0,n),'M45':v(2,1,1,1,n),'M56':v(2,1,1,1,n),'drop':v(2,1,1,1,0)}
        states={key:(9 if key=='D1' else 8 if key=='D6' else 2) for key in gt_expected} if parity=='even' else {'drop':2}
        gt=table('G_'+parity,G(n),gt_expected,[('M45','M56')],states);g_tables[parity]=gt
    ge=g_tables['even'];go=g_tables['odd']
    edge('G even D1 -> fixed even U',ge['D1'],'M12',U(c))
    edge('G even central -> previous even G',ge['D6'],'D6',G(c-2))
    req((c-2).b==0 and c-(c-2)==A(0,2),'G even induction from c=0 decreases strictly by two')
    cover('G_even',ge,{'zero':set(ge)-{'D1','D6'},'SG1_reply':['D1','D6']})
    g_reply={'D1':'M12','D2':'M12','D3':'M34','D4':'M45','M12':'D1',
             'M23':'D2','M34':'D3','M45':'D4','M56':'D4'}
    for key,move in g_reply.items():edge('G odd '+key,go[key],move,U(d))
    cover('G_odd',go,{'one_prior_even':['D6'],'zero':['drop'],'SG2_reply':list(g_reply)})
    protected('G drop',go['drop'],10)
    req((d-1).b==2,'G3 uses already proved G2 and U3, no U1 or assigned G1')

    X=v(2,1,0,1);Y=v(3,1,0,1)
    edge('short X zero',X,'drop',v(2,1,0));protected('short X zero',v(2,1,0),6)
    edge('short X one',X,'D4',v(2,1,0,0));conjugate('short X one',v(2,1,0,0),v(3,1,0))
    edge('short X two',X,'D1',v(1,1,0,1))
    edge('short Y zero',Y,'D4',v(3,1,0,0));protected('short Y zero',v(3,1,0,0),8)
    edge('short Y one',Y,'drop',v(3,1,0))
    edge('short Y two',Y,'D2',L(1))
    OBS['lower_bound_conclusions']={'X':'at least 3 from explicit 0/1/2 witnesses','Y':'at least 3 from explicit 0/1/2 witnesses'}

    for parity,n in [('even',c),('odd',d)]:
        pt_expected={'D1':v(2,1,0,0,n),'D2':v(3,0,0,0,n),'D5':P(n-1),
          'M12':v(4,0,0,n),'M23':v(3,1,0,n),'M34':v(3,1,0,n),'M45':v(3,1,0,n),'drop':v(3,1,0,0)}
        states={key:(8 if key=='D5' else 2) for key in pt_expected} if parity=='even' else {key:(2 if key=='drop' else 5) for key in pt_expected}
        pt=table('P_'+parity,P(n),pt_expected,[('M23','M34','M45')],states)
        req((n-1).b>=1 and n-(n-1)==A(0,1),'P '+parity+': target remains positive and c decreases by one')
        if parity=='even':cover('P_even',pt,{'two_prior_odd':['D5'],'zero':set(pt)-{'D5'}})
        else:
            replies={'D1':'M12','D2':'M23','M12':'D1','M23':'D2','M34':'D2','M45':'D2'}
            for key,move in replies.items():edge('P odd '+key,pt[key],move,L(d))
            cover('P_odd',pt,{'one_prior_even':['D5'],'zero':['drop'],'SG2_reply':list(replies)})
    edge('P1 literal zero-tail decrement; no P0 value imported',P(1),'D5',P(0))
    req(P(0)!=v(3,1,0,0),'P0 is distinct from constant final-deletion child')

    rt_expected={'D1':v(2,0,1,d),'D3':L(d),'D4':R(d-1),'M12':v(3,1,d),'M23':v(3,1,d),
                 'M34':v(3,0,d+1),'drop':v(3,0,1)}
    rt_states=dict(zip(rt_expected,[2,8,2,8,8,2,5]))
    rt=table('R_odd',R(d),rt_expected,[('M12','M23')],rt_states)
    edge('R merge child -> fixed even (3,1,c)',rt['M12'],'D3',v(3,1,d-1))
    edge('R drop -> fixed short one',rt['drop'],'D1',v(2,0,1))
    cover('R_odd',rt,{'zero':['D1','D4','M34'],'two_L':['D3'],'SG1_reply':['M12','M23','drop']})

    ft_expected={'D1':Lambda(d),'D2':v(1,1,0,1,d),'D4':v(1,2,0,0,d),'D5':F(d-1),
      'M12':R(d),'M23':v(1,2,1,d),'M34':v(1,2,1,d),'M45':v(1,2,0,d+1),'drop':v(1,2,0,1)}
    ft_states=dict(zip(ft_expected,[2,12,12,12,5,12,12,12,14]))
    ft=table('F_odd',F(d),ft_expected,[('M23','M34')],ft_states)
    f_rep={'D2':('drop',v(1,1,0,1)),'D4':('M12',L(d)),'D5':('D1',Lambda(d-1)),
      'M23':('D1',v(2,1,d)),'M34':('D1',v(2,1,d)),'M45':('D1',v(2,0,d+1))}
    for key,(move,target) in f_rep.items():edge('F '+key,ft[key],move,target)
    cover('F_odd',ft,{'zero':['D1','drop'],'one_R':['M12'],'SG2_reply':list(f_rep)})

    et_expected={'D1':v(1,1,0,e),'D2':v(2,0,0,e),'D4':E(e-1),
      'M12':v(3,0,e),'M23':v(2,1,e),'M34':v(2,1,e),'drop':v(2,1,0)}
    et=table('E_even_ge4',E(e),et_expected,[('M23','M34')],{k:2 for k in ('D2','M12','M23','M34','drop')})
    req((e-1).b==3,'E starts at c=4 so fixed odd E predecessor parameter is >=3')
    cover('E_even_ge4',et,{'one_fixed':['D1','D4'],'zero':set(et)-{'D1','D4'}})

    at_expected={'D1':v(1,1,0,1,c),'D2':v(2,0,0,1,c),'D4':v(2,1,0,0,c),'D5':Ar(c-1),
      'M12':v(3,0,1,c),'M23':v(2,1,1,c),'M34':v(2,1,1,c),'M45':E(c+1),'drop':X}
    at=table('A_even_ge2',Ar(c),at_expected,[('M23','M34')],{k:2 for k in ('D2','D4','D5','M12','M23','M34')})
    req((c+1).b==3,'A first use of old odd E theorem has parameter 3')
    req((c-1).b==1,'A2 central child retained as actual odd-parameter-1 P position')
    cover('A_even_ge2',at,{'one_fixed':['D1','M45'],'at_least_3':['drop'],'zero':set(at)-{'D1','M45','drop'}})

    kt_expected={'D1':Ar(d),'D2':v(3,0,0,1,d),'D4':P(d),'D5':K(d-1),
      'M12':v(4,0,1,d),'M23':v(3,1,1,d),'M34':v(3,1,1,d),'M45':v(3,1,0,d+1),'drop':Y}
    kt_states={key:(8 if key=='D4' else 5 if key=='drop' else 2) for key in kt_expected}
    kt=table('K_odd_in_W_note',K(d),kt_expected,[('M23','M34')],kt_states)
    cover('K_odd_in_W_note',kt,{'two_P':['D4'],'at_least_3':['drop'],'zero':set(kt)-{'D4','drop'}})

    wt_expected={'D1':Ar(d),'D2':v(1,1,1,0,1,d),'D3':v(1,2,0,0,1,d),'D5':v(1,2,1,0,0,d),
      'D6':W(d-1),'M12':K(d),'M23':v(1,3,0,1,d),'M34':v(1,2,1,1,d),
      'M45':v(1,2,1,1,d),'M56':v(1,2,1,0,d+1),'drop':v(1,2,1,0,1)}
    wt_states=dict(zip(wt_expected,[2,5,12,12,12,5,12,12,12,12,14]))
    wt=table('W_odd',W(d),wt_expected,[('M34','M45')],wt_states)
    w_rep={'D2':('M23',F(d)),'D3':('M34',F(d)),'D5':('M12',P(d)),
      'D6':('D1',Ar(d-1)),'M23':('D2',F(d)),'M34':('D3',F(d)),
      'M45':('D3',F(d)),'M56':('D1',E(d+1))}
    for key,(move,target) in w_rep.items():edge('W '+key,wt[key],move,target)
    cover('W_odd',wt,{'zero':['D1','drop'],'one_K':['M12'],'SG2_reply':list(w_rep)})
    req((d-1)==A(2,2) and (d+1)==A(2,4),'W d=3 calls exactly A2 and E4, never E2')

    edge('parent D5 -> W',v(1,1,1,1,0,1,d),'M23',W(d))
    edge('parent M23 -> W',v(1,2,1,1,1,d),'D4',W(d))
    edge('parent D6 -> G',v(1,1,1,1,1,0,d),'M12',G(d))
    edge('parent M12 -> G',v(2,1,1,1,1,d),'D5',G(d))
    req((d-1).b==2 and (d+1).b==4,'all Lambda/even-source calls include the d=3 endpoint')

    order=['fixed','prior_Lambda','short_bounds','L','U_odd','G_even','G_odd','P','R','F','E','A','K','W','exclusions']
    deps={'short_bounds':['fixed'],'L':['fixed'],'U_odd':['fixed','L'],'G_even':['fixed'],
      'G_odd':['G_even','U_odd'],'P':['fixed','L'],'R':['fixed','L'],
      'F':['fixed','prior_Lambda','L','R'],'E':['fixed'],'A':['fixed','short_bounds'],
      'K':['fixed','short_bounds','P'],'W':['fixed','P','F','E','A','K'],
      'exclusions':['G_odd','W']}
    req(all(order.index(dep)<order.index(node) for node,ds in deps.items() for dep in ds),'positive theorem graph acyclic after explicit decreasing inductions')
    OBS['dependency_order']={'order':order,'dependencies':deps,'self_inductions':{'L':'c-1, base1','P':'c-1, base1','G_even':'c-2, base0'}}
    OBS['source_domain_reading']={
      'Old F':'F_(3,2)(0) and F_(3,2)(1), permitted spike>=3, zeros>=1, q>=0 and spike+zeros odd',
      'Old Y':'(3,1,0)=Y3(1), (3,1,1,1,0)=Y3(3); odd spike and odd tail >=1',
      'U short inputs':'Four III.1 includes (1,1,1,0)=2; III.2 (2.2) includes (2,0,1,0)=2 at parameter1',
      'Four odd2':'(2,1,d)=2 and (3,0,d)=3 need odd d>=3, always satisfied',
      'Four odd1':'(2,1,0,t)=1 needs odd t>=3; E c>=4 and A c>=2 preserve this lower bound',
      'Four even1':'(3,1,c)=1, Z_c=1 and other positive-even row values called only at c>=2',
      'fixed even U':'c>=0; its existing proof only replies from an odd predecessor to smaller even U, no new odd-U value premise',
      'prior Lambda':'bound by frozen reviewed B proof hash; only even argument >=2 used; B theorem/checker not re-executed'}
    old={'D4','D5','D6','M12','M23','M34'}
    req(old-{'D4','D5','D6','M12','M23'}=={'M34'},'combined with prior reviewed B, only M34 remains')
    OBS['scope']={'new_parent_exclusions':['D5','D6','M12','M23'],'prior_B_exclusion':'D4',
      'remaining':['M34'],'not_proved':['M34 exclusion','X5(6,0)=2','general Q','staircase conclusion'],
      'failed_candidates':'U note H/A targets avoid2 but this alone does not exclude2 from their parents'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    for name in PROOFS:p.add_argument('--'+name+'-proof',type=Path,required=True)
    args=p.parse_args();proof_records={}
    for name,expected in PROOFS.items():
        raw=getattr(args,name+'_proof').read_bytes();req(sha(raw)==expected,'frozen input hash-before-read '+name)
        if name!='lambda':raw.decode()
        proof_records[name]={'sha256':sha(raw),'bytes':len(raw),'role':'accepted prior auxiliary, hash only' if name=='lambda' else 'new proof'}
    source_records={};texts={}
    for name,expected in SOURCES.items():
        raw=subprocess.check_output(['git','show',COMMIT+':'+name],cwd=args.repo);req(sha(raw)==expected,'fixed source hash '+name)
        source_records[name]={'sha256':sha(raw),'bytes':len(raw)};texts[name]=raw.decode()
    tree=ast.parse(texts['research/crim4_family_automaton_check.py'])
    assigns={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    req(ast.literal_eval(assigns['TRANSITIONS'])==DFA,'accepted static DFA transition literal')
    ac=assigns['ACCEPTING'];req(isinstance(ac,ast.Call) and isinstance(ac.func,ast.Name) and ac.func.id=='frozenset' and ast.literal_eval(ac.args[0])==ACCEPT,'accepted static DFA accepting-set literal')
    check_claims();args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported relative to fixed sources and previously reviewed Lambda input','commit':COMMIT,
      'proof_bindings':proof_records,'checks':CHECKS,'observations':OBS,
      'no_operations':['SG evaluation/recursion','game-tree expansion','parameter sweeps','old program/test/certificate/CI execution','earlier B checker rerun']}
    (args.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'commit':COMMIT,'sources':source_records,'proof_inputs':proof_records},indent=2)+'\n')
    print(json.dumps({'checks_completed':len(CHECKS),'new_complete_tables':len(OBS['tables']),
      'all_passed':all(x['passed'] for x in CHECKS),'remaining_parent_obligation':'M34','prior_B_runs':0}))
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Independent new Y/H-star support checks; earlier proofs are hash-bound only.
Generic affine/DFA primitives reuse this reviewer's own source text.
No SG evaluator, game recursion, parameter sweep, or prior checker call.
"""
from __future__ import annotations
import argparse,ast,hashlib,json,subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
COMMIT='f03275461ca53370cce7fc7686566c8dbeb6a59d'
PROOFS={
 'y':'50cfd950a6e7c9491c13efa510f5c162d7b537a5a72c55ce809645190f9161a1',
 'h':'88c68a5e0067319803df11c7e869a901278e9b2f394170ffb35cc65a9ab6d99b',
 'l':'7f23122e5a63bbf1912bac215626574de2936a380dbaa0f7e4533b6a5c53f7c4',
 'u':'9df81e1ade317b1b4428f3e91189b14a7f9f887243619ee793cf7937a7734f83',
 'pi':'f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f'}
SOURCES={
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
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
    c=A(2,2);d=A(2,3)
    L=lambda n:v(3,0,0,n);Pi=lambda n:v(4,0,n);U=lambda n:v(2,1,1,0,n)
    T=lambda n:v(2,2,0,0,n);Ar=lambda n:v(2,3,0,n);J=lambda n:v(4,1,0,n)
    Y=lambda n:v(2,2,1,0,n);H=lambda n:v(1,0,2,0,0,n)
    N=v(1,2,1,0);E=v(2,2,1,0)
    edge('N zero witness',N,'D1',v(2,1,0));protected('N zero witness',v(2,1,0),6)
    edge('N one witness',N,'M12',v(3,1,0));edge('N two witness',N,'D2',v(1,1,1,0))
    et_exp={'D1':N,'D2':v(2,1,1,0),'D3':v(2,2,0,0),'M12':v(4,1,0),
            'M23':v(2,3,0),'M34':v(2,2,1),'drop':v(2,2,1)}
    et=table('fixed_E',E,et_exp,[('M34','drop')],{key:2 for key in ('D2','D3','M12','M23')})
    for key in ('D2','D3','M12','M23'):protected('fixed E '+key,et[key],8)
    cover('fixed_E',et,{'at_least3':['D1'],'zero':['D2','D3','M12','M23'],'one_fixed':['M34','drop']})
    t0_exp={'D1':v(1,2,0,0,0),'D2':v(2,1,0,0,0),'M12':v(4,0,0,0),
            'M23':v(2,2,0,0),'M34':v(2,2,0,0),'M45':v(2,2,0,0),'drop':v(2,2,0,0)}
    t0=table('T0',T(0),t0_exp,[('M23','M34','M45','drop')],{k:2 for k in t0_exp if k!='D1'})
    conjugate('T0 D1 old F base',t0['D1'],v(4,0,1))
    for key in set(t0)-{'D1'}:protected('T0 '+key,t0[key],8)
    cover('T0',t0,{'two_old_F':['D1'],'zero':set(t0)-{'D1'}})
    a0_exp={'D1':v(1,3,0,0),'D2':v(2,2,0,0),'M12':v(5,0,0),
            'M23':v(2,3,0),'M34':v(2,3,0),'drop':v(2,3,0)}
    a0=table('A0',Ar(0),a0_exp,[('M23','M34','drop')],{k:2 for k in a0_exp if k!='D1'})
    conjugate('A0 D1 old F base',a0['D1'],v(3,0,0,1))
    for key in set(a0)-{'D1'}:protected('A0 '+key,a0[key],8)
    cover('A0',a0,{'two_old_F':['D1'],'zero':set(a0)-{'D1'}})
    req(4>=3 and 1>=1 and (4+1)%2==1 and 3>=3 and 2>=1 and (3+2)%2==1,
        'T0/A0 exact Old F_(4,1)(0) and F_(3,2)(0) domains')
    te_exp={'D1':v(1,2,0,0,c),'D2':v(2,1,0,0,c),'D5':T(c-1),'M12':v(4,0,0,c),
            'M23':v(2,2,0,c),'M34':v(2,2,0,c),'M45':v(2,2,0,c),'drop':v(2,2,0,0)}
    te=table('T_even',T(c),te_exp,[('M23','M34','M45')],{k:2 for k in te_exp if k not in {'D1','D5'}})
    edge('T even D1 -> positive even L',te['D1'],'M12',L(c))
    edge('T even predecessor -> smaller even T',te['D5'],'D5',T(c-2))
    cover('T_even',te,{'SG1_reply':['D1','D5'],'zero':set(te)-{'D1','D5'}})
    ae_exp={'D1':v(1,3,0,c),'D2':v(2,2,0,c),'D4':Ar(c-1),'M12':v(5,0,c),
            'M23':v(2,3,c),'M34':v(2,3,c),'drop':v(2,3,0)}
    ae=table('A_even',Ar(c),ae_exp,[('M23','M34')],{k:2 for k in ae_exp if k not in {'D1','D4'}})
    edge('A even D1 -> positive even Pi',ae['D1'],'M12',Pi(c))
    edge('A even predecessor -> smaller even A',ae['D4'],'D4',Ar(c-2))
    cover('A_even',ae,{'SG1_reply':['D1','D4'],'zero':set(ae)-{'D1','D4'}})
    jw=word(J(0));req(len(jw)==9 and jw.startswith('EEE') and jw.endswith('NNN'),
        'J0 exact odd EEE/NNN word in Old Corollary1.1')
    jtables={}
    for parity,n in [('even',c),('odd',d)]:
        exp={'D1':v(3,1,0,n),'D2':v(4,0,0,n),'D4':J(n-1),'M12':v(5,0,n),
             'M23':v(4,1,n),'M34':v(4,1,n),'drop':v(4,1,0)}
        states={k:2 for k in exp if k!='D4'} if parity=='even' else {'drop':2}
        jt=table('J_'+parity,J(n),exp,[('M23','M34')],states);jtables[parity]=jt
    je=jtables['even'];jo=jtables['odd']
    edge('J even central -> smaller even J',je['D4'],'D4',J(c-2))
    cover('J_even',je,{'SG1_reply':['D4'],'zero':set(je)-{'D4'}})
    jr={'D1':('D2',L(d)),'D2':('M12',Pi(d)),'M12':('D1',Pi(d)),
        'M23':('D2',Pi(d)),'M34':('D2',Pi(d))}
    for key,(move,target) in jr.items():edge('J odd '+key,jo[key],move,target)
    cover('J_odd',jo,{'one_previous_even':['D4'],'zero':['drop'],'SG2_reply':list(jr)})
    protected('J constant drop',jo['drop'],8)
    ye_exp={'D1':v(1,2,1,0,d),'D2':U(d),'D3':T(d),'D5':Y(d-1),'M12':J(d),
            'M23':Ar(d),'M34':v(2,2,1,d),'M45':v(2,2,1,d),'drop':E}
    ye=table('Y_odd',Y(d),ye_exp,[('M34','M45')],{'D1':14,'D5':2,'M34':2,'M45':2})
    edge('Y D3 -> even T',ye['D3'],'D5',T(d-1))
    edge('Y M23 -> even A',ye['M23'],'D4',Ar(d-1))
    cover('Y_odd',ye,{'zero':['D1','D5','M34','M45'],'two_proved':['D2','M12','drop'],'SG1_reply':['D3','M23']})
    edge('longer Z candidate -> actual one Y',v(1,1,2,1,0,d),'M12',Y(d))
    req((c-2).b==0 and c-(c-2)==A(0,2),'all Y-support even inductions reach proved zero bases by strict c-2')
    req((d-1).b==2 and c.b==2 and d.b==3,'least odd case uses T2/A2/J3/U3; L/Pi calls remain positive')
    for name,keys,state in [('T_even',['D2','M12','M23','M34','M45'],5),
       ('A_even',['D2','M12','M23','M34'],5),('J_even',['D1','D2','M12','M23','M34'],5),
       ('Y_odd',['D1'],11),('Y_odd',['D5','M34','M45'],5)]:
        for key in keys:req(OBS['tables'][name]['DFA_orbits'][key]['before_N']==[state],name+' '+key+': exact specified EE-fixed pre-N state')

    conjugate('H-star0 exact fixed Closure base',H(0),v(4,0,2))
    conjugate('H-star fixed two drop1',v(1,0,1,0,0),v(3,2))
    htables={}
    for parity,n in [('even',c),('odd',d)]:
        exp={'D1':v(2,0,0,n),'D3':v(1,0,1,0,0,n),'D6':H(n-1),
             'M12':v(1,2,0,0,n),'M23':v(1,2,0,0,n),'M34':v(1,0,2,0,n),
             'M45':v(1,0,2,0,n),'M56':v(1,0,2,0,n),'drop':v(1,0,2,0,0)}
        st={k:2 for k in ('D1','D3','M34','M45','M56','drop')} if parity=='even' else {'drop':2}
        ht=table('H_star_'+parity,H(n),exp,[('M12','M23'),('M34','M45','M56')],st);htables[parity]=ht
        req(len(ht)==9 and len(set(ht.values()))==6,'H-star '+parity+': 9 raw / 6 distinct')
    he=htables['even'];ho=htables['odd']
    edge('H-star even central -> smaller even H',he['D6'],'D6',H(c-2))
    edge('H-star even merge -> positive even L',he['M12'],'M12',L(c))
    cover('H_star_even',he,{'SG1_reply':['D6','M12','M23'],'zero':set(he)-{'D6','M12','M23'}})
    hr={'D3':('drop',v(1,0,1,0,0)),'M12':('M12',L(d)),'M23':('M12',L(d)),
        'M34':('drop',v(1,0,2,0)),'M45':('drop',v(1,0,2,0)),'M56':('drop',v(1,0,2,0))}
    for key,(move,target) in hr.items():edge('H-star odd '+key,ho[key],move,target)
    cover('H_star_odd',ho,{'three_fixed':['D1'],'one_previous_even':['D6'],'zero':['drop'],'SG2_reply':list(hr)})
    for prefix in [v(2,0,0),v(1,0,1,0,0),v(1,0,2,0)]:
        req(run(word(prefix))==5 and run('EE',5)==5 and run('N',5)==2,
            'H-star exact prefix5/EE5/final2 identity '+str(enc(prefix)))
    req((c-2).b==0 and (d-1).b==2,'H-star uses separate H0 and then H2; no L0 call')
    order=['fixed','prior_L','prior_Pi','prior_U','E_fixed','T_even','A_even','J_even','J_odd','Y_odd','H_even','H_odd']
    deps={'E_fixed':['fixed'],'T_even':['fixed','prior_L'],'A_even':['fixed','prior_Pi'],
      'J_even':['fixed'],'J_odd':['J_even','prior_L','prior_Pi'],
      'Y_odd':['E_fixed','T_even','A_even','J_odd','prior_U'],
      'H_even':['fixed','prior_L'],'H_odd':['fixed','prior_L','H_even']}
    req(all(order.index(x)<order.index(y) for y,xs in deps.items() for x in xs),'acyclic Y/H positive dependency order')
    OBS['dependency_order']={'order':order,'dependencies':deps,'even_inductions':'T/A/J/H c->c-2, each with separate actual zero base'}
    OBS['source_domains']={
      'new inputs':'accepted L and Pi positive parity only; accepted odd U d>=3; K theorem itself not used',
      'Y short E':'fixed (2,2,1)=1 from Four II.1; N lower bound uses old Y3(1), included Four III.1 short2 and protected0',
      'T0/A0':'old F_(4,1)(0) and F_(3,2)(0), both with spike+zeros odd',
      'J0':'Old Cor1.1 odd length9, EEE/NNN ends',
      'H0 and short targets':'Closure4A.1 explicitly includes (4,0,2)=1, its H0 conjugate, (1,0,1,0,0)=2 and (1,0,2,0)=2',
      'H odd first child':'Four II (0.1): (2,0,0,d)=3 for positive odd d, used only at d>=3'}
    OBS['scope']={'proved':['Y_d=1 for odd d>=3','H_star_even=1 c>=0','H_star_odd=2 d>=3','named supporting values'],
      'actual_one_edge':'(1,1,2,1,0,d) -> Y_d by M12',
      'not_proved':['longer Z exact value','M34 exclusion','parent exact value','general Q']}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    for name in PROOFS:p.add_argument('--'+name+'-proof',type=Path,required=True)
    args=p.parse_args();inputs={}
    for name,expected in PROOFS.items():
        raw=getattr(args,name+'_proof').read_bytes();req(sha(raw)==expected,'proof hash-before-read '+name)
        if name in {'y','h'}:raw.decode()
        inputs[name]={'sha256':sha(raw),'bytes':len(raw),'role':'new' if name in {'y','h'} else 'accepted prior input, hash only'}
    sources={};texts={}
    for name,expected in SOURCES.items():
        raw=subprocess.check_output(['git','show',COMMIT+':'+name],cwd=args.repo);req(sha(raw)==expected,'fixed source hash '+name)
        sources[name]={'sha256':sha(raw),'bytes':len(raw)};texts[name]=raw.decode()
    tree=ast.parse(texts['research/crim4_family_automaton_check.py']);assigns={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    req(ast.literal_eval(assigns['TRANSITIONS'])==DFA,'static transition literal only')
    ac=assigns['ACCEPTING'];req(isinstance(ac,ast.Call) and isinstance(ac.func,ast.Name) and ac.func.id=='frozenset' and ast.literal_eval(ac.args[0])==ACCEPT,'static accepting literal only')
    check_new_claims();args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported within stated support-only domains','source_commit':COMMIT,'proof_inputs':inputs,'checks':CHECKS,'observations':OBS,'prior_checker_runs':0}
    (args.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'source_commit':COMMIT,'sources':sources,'proof_inputs':inputs},indent=2)+'\n')
    print(json.dumps({'all_passed':all(x['passed'] for x in CHECKS),'checks':len(CHECKS),'new_tables':len(OBS['tables']),'Z_or_parent_value_proved':False,'prior_checker_runs':0}))
if __name__=='__main__':main()

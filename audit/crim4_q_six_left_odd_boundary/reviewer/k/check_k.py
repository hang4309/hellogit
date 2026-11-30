#!/usr/bin/env python3
"""New independent K-support checks; no earlier mathematical checker is run.

Reuses this reviewer's generic affine/DFA primitives as source text only.
Only the newly frozen Pi/K claims below are executed.
"""
from __future__ import annotations
import argparse,ast,hashlib,json,subprocess
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
COMMIT='f03275461ca53370cce7fc7686566c8dbeb6a59d'
PROOF_SHA='f55a00b1796099e14fa909e9a14e240146f5648e5e3d71927ee5d4166be8041f'
SOURCES={
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md':'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'}
DFA=((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),(5,5),
     (11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
ACCEPT={0,1,2,4,10,14,16}
CHECKS=[];OBS={'tables':{},'replies':{},'covers':{}}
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
    Pi=lambda n:v(4,0,n)
    K=lambda n:v(1,1,2,0,n)
    req(Pi(1)==v(4,0,1) and 4>=3 and 1>=1 and 0>=0 and (4+1)%2==1,
        'Pi1 is exactly Old F_(4,1)(0) inside its domain')
    for parity,n in [('even',c),('odd',d)]:
        expected={'D1':v(3,0,n),'D3':Pi(n-1),'M12':v(4,n),'M23':v(4,n),'drop':v(4,0)}
        states={'D1':2,'M12':2,'M23':2,'drop':2} if parity=='even' else {'drop':2}
        t=table('Pi_'+parity,Pi(n),expected,[('M12','M23')],states)
        req(len(t)==5 and len(set(t.values()))==4,'Pi '+parity+': five raw operations / four distinct')
        req((n-1).b>=1 and n-(n-1)==A(0,1),'Pi '+parity+': strict predecessor remains positive')
        cover('Pi_'+parity,t,{'zero':['D1','M12','M23','drop'],'two_previous_odd':['D3']} if parity=='even' else
          {'three_fixed':['D1','M12','M23'],'one_previous_even':['D3'],'zero':['drop']})
    edge('Pi1 zero-parameter child is literal, not imported as base',Pi(1),'D3',Pi(0))
    req(K(0)==v(1,1,2,0,0),'K0 is exact accepted Closure equation (2.1)')
    conjugate('K0 source conjugate',K(0),v(3,0,1,1))
    tables={}
    for parity,n in [('even',c),('odd',d)]:
        expected={'D1':v(1,2,0,n),'D2':v(1,0,2,0,n),'D3':v(1,1,1,0,n),'D5':K(n-1),
          'M12':v(2,2,0,n),'M23':v(1,3,0,n),'M34':v(1,1,2,n),'M45':v(1,1,2,n),'drop':v(1,1,2,0)}
        states={key:2 for key in ('D2','D3','M12','M34','M45','drop')} if parity=='even' else {'D1':14,'M23':12,'drop':2}
        t=table('K_'+parity,K(n),expected,[('M34','M45')],states);tables[parity]=t
        req(len(t)==9 and len(set(t.values()))==8,'K '+parity+': nine raw operations / eight distinct')
    ke=tables['even'];ko=tables['odd']
    edge('K even D1 -> old L2',ke['D1'],'drop',v(1,2,0))
    edge('K even M23 -> new Pi_even',ke['M23'],'M12',Pi(c))
    edge('K even central -> smaller even K',ke['D5'],'D5',K(c-2))
    req((c-2).b==0 and c-(c-2)==A(0,2),'K even induction reaches actual K0 at c=2')
    cover('K_even',ke,{'SG1_reply':['D1','D5','M23'],'zero':set(ke)-{'D1','D5','M23'}})
    replies={'D2':v(1,0,2,0),'D3':v(1,1,1,0),'M12':v(2,2,0),'M34':v(1,1,2),'M45':v(1,1,2)}
    for key,target in replies.items():edge('K odd '+key,ko[key],'drop',target)
    req((d-1).b==2,'K3 calls completed K2, no odd-K premise in even proof')
    edge('K odd M23 corrected SG2 reply',ko['M23'],'M12',Pi(d))
    cover('K_odd',ko,{'zero':['D1','drop'],'one_previous_even':['D5'],'SG2_reply':list(replies)+['M23']})
    for name,keys,state_before in [('Pi_even',['D1','M12','M23'],5),
       ('K_even',['D2','D3','M12','M34','M45'],5),('K_odd',['D1'],11),('K_odd',['M23'],15)]:
        for key in keys:
            r=OBS['tables'][name]['DFA_orbits'][key]
            req(r['before_N']==[state_before] and r['cycle_start']==0,
                name+' '+key+': exact declared pre-N EE-fixed state')
    edge('H failed SG2 target -> K_d',v(1,1,1,1,0,d),'M34',K(d))
    order=['fixed','Pi','K_even','K_odd'];deps={'Pi':['fixed'],'K_even':['fixed','Pi'],'K_odd':['fixed','Pi','K_even']}
    req(all(order.index(x)<order.index(y) for y,xs in deps.items() for x in xs),
        'acyclic old -> Pi -> even K -> odd K order')
    OBS['R1_finding_resolution']={'original_sha256':'709b9a4a2b361413ee918c92fffc6199d3080127bf1721f5f3eda922557f088e','false_claim':'odd M23 P/state14','actual':'pre-N15, EE-fixed15, final12; child N','repair_checked':'single merge M12 to already proved Pi_d=2','R1_checker_exit':1}
    OBS['source_domains']={
      'Pi1':'Old F_(4,1)(0), 4+1 odd',
      'Pi odd noncentral':'Four II.4 (3,0,d)=3 for odd d>=3; Four I.3 (4,d)=3 for every positive odd d',
      'K0':'Closure Section2.1 exact conjugate (1,1,2,0,0)=1',
      'K even fixed one':'Four dependency table L_2=(1,2,0)=1',
      'K odd two targets':'Four III.2 at even2; Four III.1 includes odd1 rectangle endpoint; Four II.1 short (2,2,0); R-star row at even2',
      'no_new_external_premise':'no L/U/G/W/B result used'}
    OBS['dependency_order']={'order':order,'dependencies':deps,'induction_bases':{'Pi':1,'K_even':0}}
    OBS['scope']={'proved':'Pi parity for positive parameter; K_even=1 for c>=0, K_odd=2 for odd d>=3',
      'support_only':True,'not_proved':['M34 exclusion','longer M34 reply candidate SG1 witness','X5(6,0)=2','general Q']}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--proof',type=Path,required=True);p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    raw=args.proof.read_bytes();req(sha(raw)==PROOF_SHA and len(raw)==8844,'K draft hash-before-read');raw.decode()
    sources={};texts={}
    for name,expected in SOURCES.items():
        raw=subprocess.check_output(['git','show',COMMIT+':'+name],cwd=args.repo);req(sha(raw)==expected,'fixed source hash '+name)
        sources[name]={'sha256':sha(raw),'bytes':len(raw)};texts[name]=raw.decode()
    tree=ast.parse(texts['research/crim4_family_automaton_check.py']);assigns={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    req(ast.literal_eval(assigns['TRANSITIONS'])==DFA,'static transition literal only')
    ac=assigns['ACCEPTING'];req(isinstance(ac,ast.Call) and isinstance(ac.func,ast.Name) and ac.func.id=='frozenset' and ast.literal_eval(ac.args[0])==ACCEPT,'static accepting literal only')
    check_new_claims();args.out.mkdir(parents=True,exist_ok=True)
    result={'verdict':'supported within support-only scope relative to fixed accepted inputs','source_commit':COMMIT,'proof_sha256':PROOF_SHA,'checks':CHECKS,'observations':OBS,'earlier_checkers_executed':0}
    (args.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    (args.out/'source_manifest.json').write_text(json.dumps({'source_commit':COMMIT,'sources':sources},indent=2)+'\n')
    print(json.dumps({'all_checks_passed':all(x['passed'] for x in CHECKS),'checks':len(CHECKS),'table_types':3,'parity_domain_instances':4,'M34_proved':False,'earlier_checker_runs':0}))
if __name__=='__main__':main()

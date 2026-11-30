#!/usr/bin/env python3
"""Author-only transcription check for nine expressly named one-step tables.

No SG evaluation, recursive successor expansion, parameter sampling, or old
program execution occurs. The only old Python object read is the literal DFA
transition tuple, extracted by AST. Positive values are theorem labels supplied
by the manuscript, not values calculated by this program.
"""
import ast
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

ROOT=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT=Path(__file__).resolve().parent
SRC=ROOT/'research/crim4_family_automaton_check.py'
tree=ast.parse(SRC.read_text())
TR=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
assert hashlib.sha256(SRC.read_bytes()).hexdigest()=='74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66'
ACC={0,1,2,4,10,14,16}

def term(x):
    if isinstance(x,int):return (0,x)
    assert x.startswith('d')
    return (1,int(x[1:]) if x[1:] else 0)
def tup(xs):return tuple(term(x) for x in xs)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def trim(xs):
    while xs and xs[0]==(0,0):xs=xs[1:]
    return tuple(xs)
def apply(xs,label):
    if label=='drop':return xs[:-1]
    if label.startswith('D'):
        i=int(label[1:])-1
        assert 0<=i<len(xs) and (xs[i][0]*3+xs[i][1])>0
        ys=list(xs);ys[i]=add(ys[i],(0,-1));return trim(ys)
    assert len(label)==3 and label[0]=='M'
    i=int(label[1])-1;j=int(label[2])-1
    assert j==i+1 and 0<=i<j<len(xs)
    return xs[:i]+(add(xs[i],xs[j]),)+xs[j+1:]
def moves(xs):
    labels=[f'D{i+1}' for i,x in enumerate(xs) if x[0] or x[1]>0]
    labels += [f'M{i+1}{i+2}' for i in range(len(xs)-1)]+['drop']
    return [(label,apply(xs,label)) for label in labels]
def show(xs):
    def one(x):
        a,b=x
        if not a:return str(b)
        assert a==1
        return 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '')
    return '('+','.join(map(one,xs))+')'
def read(q,w):
    for c in w:q=TR[q][c=='N']
    return q
def word(xs):
    assert all(a==0 and b>=0 for a,b in xs)
    return ''.join('E'*b+'N' for a,b in xs)
def profile(xs):
    vv=[i for i,(a,b) in enumerate(xs) if a]
    assert len(vv)==1
    i=vv[0];a,b=xs[i];assert a==1 and 3+b>=0
    u=word(xs[:i]);v='N'+word(xs[i+1:])
    q=read(0,u);r=read(q,'E'*(3+b));ee=read(r,'EE');s=read(r,v)
    assert ee==r,(show(xs),u,q,b,r,ee,v,s)
    return dict(u=u,q=q,seed_E_exponent=3+b,r=r,EE=ee,v=v,s=s,P=s in ACC)

def collision(a,b):
    """Solve all coordinate equations exactly, then intersect odd d>=3."""
    if len(a)!=len(b):return {'result':'none','reason':'length'}
    candidate=None
    for x,y in zip(a,b):
        aa=x[0]-y[0];bb=x[1]-y[1]
        if aa==0:
            if bb:return {'result':'none','reason':'constant coordinate'}
        else:
            z=Fraction(-bb,aa)
            if candidate is not None and candidate!=z:
                return {'result':'none','reason':'inconsistent affine equations'}
            candidate=z
    if candidate is None:return {'result':'all'}
    valid=candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1
    return {'result':'point' if valid else 'none','candidate':str(candidate),'reason':'domain intersection'}

F={
 'B':tup([2,0,1,'d',0]),
 'Ev':tup([2,0,1,0,'d-1',0]),
 'Ej':tup([2,1,0,0,'d-1',0]),
 'Ep':tup([3,1,0,'d-1',0]),
 'Wv':tup([2,0,1,0,'d',1]),
 'Wj':tup([2,1,0,0,'d',1]),
 'Wp':tup([3,1,0,'d',1]),
 'A':tup([1,1,1,1,0,'d',1]),
 'H':tup([1,1,1,1,1,0,'d',1,1]),
}
EXPECT={
 'B':(8,6,6),'Ev':(9,6,6),'Ej':(9,6,6),'Ep':(8,6,6),
 'Wv':(10,8,5),'Wj':(10,8,6),'Wp':(9,8,6),
 'A':(13,12,5),'H':(17,16,7),
}
# The displayed complete child table is independently entered here; a group
# lists exactly the raw move labels claimed to have one identical outcome.
TABLES={
 'B':[
  ('D1',[1,0,1,'d',0]),('D3',[2,0,0,'d',0]),('D4',[2,0,1,'d-1',0]),
  ('M12 M23',[2,1,'d',0]),('M34',[2,0,'d+1',0]),('M45 drop',[2,0,1,'d'])],
 'Ev':[
  ('D1',[1,0,1,0,'d-1',0]),('D3',[2,0,0,0,'d-1',0]),('D5',[2,0,1,0,'d-2',0]),
  ('M12 M23',[2,1,0,'d-1',0]),('M34 M45',[2,0,1,'d-1',0]),('M56 drop',[2,0,1,0,'d-1'])],
 'Ej':[
  ('D1',[1,1,0,0,'d-1',0]),('D2',[2,0,0,0,'d-1',0]),('D5',[2,1,0,0,'d-2',0]),
  ('M12',[3,0,0,'d-1',0]),('M23 M34 M45',[2,1,0,'d-1',0]),('M56 drop',[2,1,0,0,'d-1'])],
 'Ep':[
  ('D1',[2,1,0,'d-1',0]),('D2',[3,0,0,'d-1',0]),('D4',[3,1,0,'d-2',0]),
  ('M12',[4,0,'d-1',0]),('M23 M34',[3,1,'d-1',0]),('M45 drop',[3,1,0,'d-1'])],
 'Wv':[
  ('D1',[1,0,1,0,'d',1]),('D3',[2,0,0,0,'d',1]),('D5',[2,0,1,0,'d-1',1]),
  ('D6',[2,0,1,0,'d',0]),('M12 M23',[2,1,0,'d',1]),
  ('M34 M45',[2,0,1,'d',1]),('M56',[2,0,1,0,'d+1']),('drop',[2,0,1,0,'d'])],
 'Wj':[
  ('D1',[1,1,0,0,'d',1]),('D2',[2,0,0,0,'d',1]),('D5',[2,1,0,0,'d-1',1]),
  ('D6',[2,1,0,0,'d',0]),('M12',[3,0,0,'d',1]),
  ('M23 M34 M45',[2,1,0,'d',1]),('M56',[2,1,0,0,'d+1']),('drop',[2,1,0,0,'d'])],
 'Wp':[
  ('D1',[2,1,0,'d',1]),('D2',[3,0,0,'d',1]),('D4',[3,1,0,'d-1',1]),
  ('D5',[3,1,0,'d',0]),('M12',[4,0,'d',1]),('M23 M34',[3,1,'d',1]),
  ('M45',[3,1,0,'d+1']),('drop',[3,1,0,'d'])],
 'A':[
  ('D1',[1,1,1,0,'d',1]),('D2',[1,0,1,1,0,'d',1]),('D3',[1,1,0,1,0,'d',1]),
  ('D4',[1,1,1,0,0,'d',1]),('D6',[1,1,1,1,0,'d-1',1]),('D7',[1,1,1,1,0,'d',0]),
  ('M12',[2,1,1,0,'d',1]),('M23',[1,2,1,0,'d',1]),('M34',[1,1,2,0,'d',1]),
  ('M45 M56',[1,1,1,1,'d',1]),('M67',[1,1,1,1,0,'d+1']),('drop',[1,1,1,1,0,'d'])],
 'H':[
  ('D1',[1,1,1,1,0,'d',1,1]),('D2',[1,0,1,1,1,0,'d',1,1]),
  ('D3',[1,1,0,1,1,0,'d',1,1]),('D4',[1,1,1,0,1,0,'d',1,1]),
  ('D5',[1,1,1,1,0,0,'d',1,1]),('D7',[1,1,1,1,1,0,'d-1',1,1]),
  ('D8',[1,1,1,1,1,0,'d',0,1]),('D9',[1,1,1,1,1,0,'d',1,0]),
  ('M12',[2,1,1,1,0,'d',1,1]),('M23',[1,2,1,1,0,'d',1,1]),
  ('M34',[1,1,2,1,0,'d',1,1]),('M45',[1,1,1,2,0,'d',1,1]),
  ('M56 M67',[1,1,1,1,1,'d',1,1]),('M78',[1,1,1,1,1,0,'d+1',1]),
  ('M89',[1,1,1,1,1,0,'d',2]),('drop',[1,1,1,1,1,0,'d',1])],
}
OLD={
 'OldT':tup([2,1,0,'d']),
 'OldCRow':tup([1,1,0,0,'d']),
 'ThreeOddInterface':tup([1,1,1,'d',1]),
 'Ustar':tup([2,1,1,0,'d',0]),
 'EvenU':tup([2,1,1,0,'d+1']),
 'FourOddRow':tup([1,1,1,1,'d']),
 'AuxT1':tup([1,0,1,1,1,0,'d',1,0]),
 'AuxT2':tup([1,1,1,0,1,0,'d',1,0]),
 'AuxT3':tup([2,1,1,1,0,'d',1,0]),
 'AuxT4':tup([1,1,2,1,0,'d',1,0]),
 'OAE5':tup([1,1,1,1,0,0,'d',1,0]),
 'D8C':tup([1,1,1,1,1,0,'d',0,0]),
 'FiveEven':tup([1,1,1,1,1,'d+1',1]),
}
REPLIES={
 'Wv':{'D5':('D6','Ev'),'M34 M45':('D5','B'),'drop':('M12','OldT')},
 'Wj':{'D5':('D6','Ej'),'drop':('D1','OldCRow')},
 'Wp':{'D4':('D5','Ep'),'drop':('D1','OldT')},
 'A':{'D1':('M34','ThreeOddInterface'),'D3':('M12','Wv'),'D4':('M12','Wj'),
       'D7':('M12','Ustar'),'M23':('M12','Wp'),'M67':('M12','EvenU'),'drop':('M45','FourOddRow')},
 'H':{'D1':('drop','A'),'D2':('D9','AuxT1'),'D4':('D9','AuxT2'),
       'D5':('D9','OAE5'),'D8':('D9','D8C'),'M12':('D8','AuxT3'),
       'M34':('D8','AuxT4'),'M78':('M56','FiveEven'),'drop':('D1','A')},
}

data={};totals=dict(families=0,raw_operations=0,distinct_children=0,P_children=0,literal_N_replies=0,affine_pair_checks=0)
order=list(F)
for name,parent in F.items():
    generated=moves(parent)
    seenlabels=[];rows=[]
    for labels,child_list in TABLES[name]:
        child=tup(child_list);group=labels.split()
        for label in group:
            assert apply(parent,label)==child,(name,label,show(child))
        seenlabels+=group
        pr=profile(child)
        row={'operations':group,'tuple':show(child),'affine_tuple':child,'profile':pr}
        reply=REPLIES.get(name,{}).get(labels)
        if not pr['P']:
            assert reply,(name,labels,'non-P row without prescribed reply')
            move,target_name=reply
            target=F.get(target_name,OLD.get(target_name))
            assert target is not None
            assert apply(child,move)==target,(name,labels,move,target_name,show(apply(child,move)),show(target))
            if target_name in F:assert order.index(target_name)<order.index(name)
            row['reply']={'operation':move,'target_name':target_name,'tuple':show(target)}
            totals['literal_N_replies']+=1
        else:assert reply is None,(name,labels,'unexpected reply on P row')
        rows.append(row)
    assert sorted(seenlabels)==sorted(label for label,_ in generated)
    assert len(seenlabels)==len(set(seenlabels))
    collisions=[]
    for aa,bb in itertools.combinations(rows,2):
        result=collision(aa['affine_tuple'],bb['affine_tuple'])
        assert result['result']=='none',(name,aa['operations'],bb['operations'],result)
        collisions.append({'a':aa['operations'],'b':bb['operations'],**result})
    raw=len(generated);distinct=len(rows);pcount=sum(r['profile']['P'] for r in rows)
    assert (raw,distinct,pcount)==EXPECT[name],(name,raw,distinct,pcount)
    data[name]={'parent':show(parent),'raw':raw,'distinct':distinct,'P':pcount,'N':distinct-pcount,'rows':rows,'collision_equations':collisions}
    for key,value in [('families',1),('raw_operations',raw),('distinct_children',distinct),('P_children',pcount),('affine_pair_checks',len(collisions))]:totals[key]+=value
    print(f'{name}: {raw} raw; {distinct} distinct; {pcount} P; {distinct-pcount} literal N replies')

# Independent exact check of the one OAE prefix used directly in this manuscript.
prefix=tup([1,1,1,1,0,0])
assert word(prefix)=='ENEN'+'ENEN'+'NN'
# All old calls at d=3: odd d itself>=3; d+1 even>=4. The new even
# helpers use d-1>=2 and their central-decrement children retain d-2>=1.
assert term('d-1')[0]*3+term('d-1')[1]==2
assert term('d+1')[0]*3+term('d+1')[1]==4
assert term('d-2')[0]*3+term('d-2')[1]==1

result={'scope':'exact symbolic one-step tables only; no SG evaluation','domain':'d=3+2k, k>=0','totals':totals,'tables':data}
(OUT/'d6_symbolic_tables.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(totals,sort_keys=True))
print('Author transcription checks completed; independent acceptance is not claimed.')

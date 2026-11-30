#!/usr/bin/env python3
"""Author bookkeeping only: exact one-layer affine tables; no SG evaluator."""
import argparse
import ast
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import subprocess

PIN='72d33fcc7e748547fafff40c010b604be76cd7a2'
COMPANION_SHA='dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md',
         'research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
         'research/crim4_family_automaton_check.py']

def C(x): return (0,x)
D=(1,0)
def pos(*xs): return tuple(x if isinstance(x,tuple) else C(x) for x in xs)
def show(c):
    return ['d'+('+'+str(b) if b>0 else str(b) if b<0 else '') if a else b for a,b in c]
def val(x,d): return x[0]*d+x[1]
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def trim(c):
    while c and c[0]==C(0): c=c[1:]
    return c
def children(c):
    out={}
    for i,x in enumerate(c):
        if x!=C(0):
            assert val(x,3)>0 and x[0]>=0
            b=list(c);b[i]=add(x,C(-1));b=trim(tuple(b))
            out.setdefault(b,[]).append('D'+str(i+1))
    for i in range(len(c)-1):
        b=c[:i]+(add(c[i],c[i+1]),)+c[i+2:]
        out.setdefault(b,[]).append('M'+str(i+1)+str(i+2))
    out.setdefault(c[:-1],[]).append('drop')
    return out
def collision(a,b):
    if len(a)!=len(b): return {'kind':'different_lengths'}
    roots=[]
    for x,y in zip(a,b):
        aa=x[0]-y[0];bb=x[1]-y[1]
        if aa==0 and bb!=0:return {'kind':'inconsistent_constant'}
        if aa: roots.append(Fraction(-bb,aa))
    if not roots: raise AssertionError('identical grouped rows')
    if len(set(roots))!=1:return {'kind':'inconsistent_roots','roots':[str(x) for x in roots]}
    r=roots[0];allowed=r.denominator==1 and r>=3 and r.numerator%2==1
    assert not allowed,(show(a),show(b),r)
    return {'kind':'single_root_outside_domain','root':str(r)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--companion',type=Path,required=True)
    args=ap.parse_args();sources={};data={}
    for p in SOURCES:
        raw=subprocess.check_output(['git','show',PIN+':'+p],cwd=args.repo)
        assert raw==(args.repo/p).read_bytes()
        sources[p]=hashlib.sha256(raw).hexdigest()
        if p.endswith('.py'):
            for node in ast.parse(raw).body:
                if isinstance(node,ast.Assign):
                    for target in node.targets:
                        if isinstance(target,ast.Name) and target.id in ('TRANSITIONS','ACCEPTING'):
                            expr=node.value
                            if isinstance(expr,ast.Call):
                                assert isinstance(expr.func,ast.Name) and expr.func.id=='frozenset'
                                expr=expr.args[0]
                            data[target.id]=ast.literal_eval(expr)
    companion_hash=hashlib.sha256(args.companion.read_bytes()).hexdigest()
    assert companion_hash==COMPANION_SHA
    trans=data['TRANSITIONS'];accept=set(data['ACCEPTING'])
    def walk(q,w):
        for x in w:q=trans[q][int(x=='N')]
        return q
    def profile(c):
        ix=[i for i,(a,b) in enumerate(c) if a]
        assert len(ix)==1
        i=ix[0];a,b=c[i];assert a==1 and 3+b>=1
        u=''.join('E'*x[1]+'N' for x in c[:i]);v='N'+''.join('E'*x[1]+'N' for x in c[i+1:])
        q=walk(0,u);r=walk(q,'E'*(3+b));rr=walk(r,'EE');s=walk(r,v)
        assert rr==r
        return {'prefix':u,'q':q,'seed_exponent':3+b,'r':r,'EE_r':rr,'suffix':v,'state':s,'P':s in accept}
    P=pos(1,0,1,0,0,0,D,1,1);J=pos(1,0,1,0,0,0,D,2)
    expected={
      'P':[
       (['D1'],pos(1,0,0,0,D,1,1),5),
       (['D3'],pos(1,0,0,0,0,0,D,1,1),5),
       (['D7'],pos(1,0,1,0,0,0,(1,-1),1,1),5),
       (['D8'],pos(1,0,1,0,0,0,D,0,1),5),
       (['D9'],pos(1,0,1,0,0,0,D,1,0),5),
       (['M12','M23'],pos(1,1,0,0,0,D,1,1),12),
       (['M34','M45','M56','M67'],pos(1,0,1,0,0,D,1,1),5),
       (['M78'],pos(1,0,1,0,0,0,(1,1),1),5),
       (['M89'],J,5),
       (['drop'],pos(1,0,1,0,0,0,D,1),2)],
      'J':[
       (['D1'],pos(1,0,0,0,D,2),2),
       (['D3'],pos(1,0,0,0,0,0,D,2),2),
       (['D7'],pos(1,0,1,0,0,0,(1,-1),2),2),
       (['D8'],pos(1,0,1,0,0,0,D,1),2),
       (['M12','M23'],pos(1,1,0,0,0,D,2),9),
       (['M34','M45','M56','M67'],pos(1,0,1,0,0,D,2),2),
       (['M78'],pos(1,0,1,0,0,0,(1,2)),8),
       (['drop'],pos(1,0,1,0,0,0,D),8)]}
    result={'pin':PIN,'source_sha256':sources,'companion_sha256':companion_hash,'scope':'one-layer affine bookkeeping only; no SG search','tables':{},'edges':[]}
    for name,c in [('P',P),('J',J)]:
        rows=children(c);want={child:ops for ops,child,s in expected[name]};assert rows==want
        profiles=[]
        for ops,child,state in expected[name]:
            pr=profile(child);assert pr['state']==state
            profiles.append({'operations':ops,'child':show(child),**pr})
        collisions=[{'a':show(a),'b':show(b),**collision(a,b)} for a,b in itertools.combinations(rows,2)]
        result['tables'][name]={'source':show(c),'raw_operations':sum(map(len,rows.values())),
           'distinct_children':len(rows),'profiles':profiles,'collision_pairs':collisions}
    def edge(label,source,operation,target):
        assert operation in children(source)[target]
        result['edges'].append({'label':label,'source':show(source),'operation':operation,'target':show(target)})
    edge('U D2 identification',pos(1,1,1,0,0,0,D,1,1),'D2',P)
    edge('P terminal merge',P,'M89',J)
    edge('J drop reply',pos(1,0,1,0,0,0,D),'M12',pos(1,1,0,0,0,D))
    edge('J terminal merge reply',pos(1,0,1,0,0,0,(1,2)),'M12',pos(1,1,0,0,0,(1,2)))
    result['counts']={'raw_operations':sum(t['raw_operations'] for t in result['tables'].values()),
      'distinct_children':sum(t['distinct_children'] for t in result['tables'].values()),
      'collision_pairs':sum(len(t['collision_pairs']) for t in result['tables'].values()),
      'DFA_profiles':sum(len(t['profiles']) for t in result['tables'].values()),'legal_edges':len(result['edges'])}
    result['positive_value_boundary']='J=2 additionally requires separately accepted G(1,1,0,0,0,d,2)=1, odd d>=3; this script does not certify positive values.'
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'counts':result['counts'],'source_sha256':sources,'positive_value_boundary':result['positive_value_boundary']},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

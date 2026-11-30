#!/usr/bin/env python3
"""One named K table, pinned-source reads and literal identities; no SG engine."""
import ast
from fractions import Fraction
import hashlib
from itertools import combinations
import json
import pathlib
import subprocess

root=pathlib.Path('/workspace/scratch/e844b1884790/q30_o_two_author/right_coauthor')
repo=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
revision='629f24039300527772a9952a8ee9517f85623701'
sources=['CRIM4_COMPOSITION_GAME.md','crim4_family_automaton_check.py','CRIM4_Q_D4_U2_OBSTRUCTION.md','CRIM4_Q_D4_CGAP_OBSTRUCTION.md','CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md','CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md','CRIM4_Q_TERMINAL_TWO_SUPPORT.md','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md']
accepted=root/'accepted';accepted.mkdir(exist_ok=False)
bindings=[]
for name in sources:
    command=['git','show',revision+':research/'+name]
    result=subprocess.run(command,cwd=repo,capture_output=True)
    (accepted/name).write_bytes(result.stdout)
    (accepted/(name+'.command.json')).write_text(json.dumps(command)+'\n')
    (accepted/(name+'.status.json')).write_text(json.dumps({'returncode':result.returncode})+'\n')
    (accepted/(name+'.stderr.txt')).write_bytes(result.stderr)
    assert result.returncode==0,(name,result.returncode)
    assert result.stdout==(repo/'research'/name).read_bytes(),name
    bindings.append({'path':'research/'+name,'revision':revision,'sha256':hashlib.sha256(result.stdout).hexdigest(),'working_equals_pinned':True})
(accepted/'manifest.json').write_text(json.dumps(bindings,indent=2)+'\n')
tree=ast.parse((accepted/'crim4_family_automaton_check.py').read_text())
for node in tree.body:
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name) and target.id=='TRANSITIONS':TRANSITIONS=ast.literal_eval(node.value)
            if isinstance(target,ast.Name) and target.id=='ACCEPTING':ACCEPTING=frozenset(ast.literal_eval(node.value.args[0]))
def C(n):return (0,n)
def T(*coords):return tuple((1,0) if x=='d' else x if isinstance(x,tuple) else C(x) for x in coords)
def fmt(coords):
    def f(x):
        a,b=x
        if not a:return str(b)
        assert a==1
        return 'd' if not b else 'd'+('+' if b>0 else '')+str(b)
    return '('+','.join(map(f,coords))+')'
def step(q,w):
    for x in w:q=TRANSITIONS[q][0 if x=='E' else 1]
    return q
def apply_one(p,op):
    if op=='drop':return p[:-1]
    if op[0]=='D':
        i=int(op[1:])-1;a,b=p[i];assert 3*a+b>0
        out=list(p);out[i]=(a,b-1)
        while out and out[0]==C(0):out.pop(0)
        return tuple(out)
    i=int(op[1])-1;j=int(op[2])-1;assert j==i+1
    a,b=p[i];aa,bb=p[j]
    return p[:i]+((a+aa,b+bb),)+p[j+1:]
def profile(p):
    indices=[i for i,(a,b) in enumerate(p) if a]
    if not indices:
        w=''.join('E'*b+'N' for a,b in p);q=step(0,w)
        return {'word':w,'state':q,'P':q in ACCEPTING}
    assert len(indices)==1
    i=indices[0];a,b=p[i];assert a==1
    u=''.join('E'*bb+'N' for aa,bb in p[:i]);v='N'+''.join('E'*bb+'N' for aa,bb in p[i+1:])
    q=step(0,u);r=step(q,'E'*(3+b));ee=step(r,'EE');assert r==ee
    s=step(r,v)
    return {'prefix':u,'q':q,'seed':3+b,'r':r,'EE':ee,'tail':v,'state':s,'P':s in ACCEPTING}
def obstruction(a,b):
    if len(a)!=len(b):return {'reason':'length'}
    candidate=None
    for i,((m,n),(mm,nn)) in enumerate(zip(a,b)):
        v=m-mm;w=n-nn
        if not v:
            if w:return {'reason':'constant','coordinate':i+1,'difference':w}
            continue
        root=Fraction(-w,v)
        if candidate is not None and candidate!=root:return {'reason':'inconsistent','first':str(candidate),'second':str(root)}
        candidate=root
    assert candidate is not None
    inside=candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1
    assert not inside
    return {'reason':'unique_root','root':str(candidate),'inside_domain':inside}

K=T(1,1,1,0,0,1,'d')
ops=[f'D{i+1}' for i,x in enumerate(K) if x!=C(0)]+[f'M{i+1}{i+2}' for i in range(len(K)-1)]+['drop']
groups={}
for op in ops:groups.setdefault(apply_one(K,op),[]).append(op)
rows=[{'operations':labels,'child':fmt(p),'affine':p,**profile(p)} for p,labels in groups.items()]
pairs=[]
for (i,a),(j,b) in combinations(enumerate(groups),2):pairs.append({'i':i,'j':j,**obstruction(a,b)})
replies=[
 ('K D3 child',T(1,1,0,0,0,1,'d'),'D1',T(1,0,0,0,1,'d')),
 ('K D6 child',T(1,1,1,0,0,0,'d'),'D1',T(1,1,0,0,0,'d')),
 ('K M23 child',T(1,2,0,0,1,'d'),'M34',T(1,2,0,1,'d')),
 ('K M67 child',T(1,1,1,0,0,(1,1)),'D1',T(1,1,0,0,(1,1))),
 ('O M78 child',T(1,1,1,0,0,1,(1,1),1),'M78',T(1,1,1,0,0,1,(1,2))),
 ('O M89 child',T(1,1,1,0,0,1,'d',2),'drop',K),
]
for _,p,op,q in replies:assert apply_one(p,op)==q
source=(1,1,1,0,0,1,1)
w=''.join('E'*n+'N' for n in source)
reflected=''.join('N' if x=='E' else 'E' for x in w[::-1])
target=(1,1,3,1,1)
assert reflected==''.join('E'*n+'N' for n in target)
print(json.dumps({'bindings':bindings,'K':{'raw':len(ops),'distinct':len(rows),'P':sum(row['P'] for row in rows),'rows':rows,'pairs':pairs},'replies':[{'name':name,'source':fmt(p),'move':op,'target':fmt(q)} for name,p,op,q in replies],'K1_conjugation':{'source':source,'word':w,'reflected':reflected,'target':target}},indent=2))

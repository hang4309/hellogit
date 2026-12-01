#!/usr/bin/env python3
"""Independent reviewer checks: named one-layer affine tables, literal DFA,
precise old contracts, legal single replies, mex and scope. No SG evaluator.
"""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import re
import subprocess

PIN = '714b1451054e5e84dd2c3aa5712091d54ca929b8'
ENDPOINT = 'CRIM4_Q_O_M89_FIXED_ENDPOINTS.md'
EVEN = 'CRIM4_Q_O_M89_EVEN_SUPPORT.md'
MAIN = 'CRIM4_Q_O_M89_REPLY_TWO.md'
PROOF_IDENTITIES = {
    ENDPOINT: ('/workspace/scratch/bd9537b63cd9/om89_fixed_endpoints/' + ENDPOINT,
        'e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b'),
    EVEN: ('/workspace/scratch/bd9537b63cd9/om89_draft/m23_candidate/' + EVEN,
        'c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0'),
    MAIN: ('/workspace/scratch/bd9537b63cd9/om89_draft/' + MAIN,
        'e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c'),
}
SOURCE_IDENTITIES = {
    'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md': 'e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e',
    'CRIM4_Q_O_M23_M67_SHARED_REPLY.md': 'aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md': 'dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d',
    'CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md': 'b701958f85d7bbf4980d3ef35658f7e1e9bedf7ec72fb4bf3d88021795ea53da',
    'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md': '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
    'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md': '75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a',
    'CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md': 'c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440',
    'CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md': '3c63d9276a74f053d163947fcc8d65c0947c6c1414685396b6ac4750c5995048',
    'CRIM4_Q_D4_O_TERMINAL_REPLY.md': 'ed14a885ddf22fa95110ae30090cef35efcd51c7f27f572bf36b67375d7f85be',
    'CRIM4_Q_D4_O_D3_REPLY.md': 'cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806',
    'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md': 'ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3',
    'CRIM4_Q_D4_O_TWO_REDUCTION.md': '677b7b115756bb0030b0b85274245712b0b8a8e4fa3093a42daf6afe7e41723f',
    'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md': '9aa3e389dd27f6f5a28d270a2f99e4c7bd8d3c42d37be908f1ee88e628a82f50',
}

def sha(data): return hashlib.sha256(data).hexdigest()
def require(test, *message):
    if not test: raise AssertionError(message)
def compact(text): return re.sub(r'\s+', ' ', text).strip()

@dataclass(frozen=True)
class Scalar:
    a: int
    b: int
    def at(self, n): return self.a*n+self.b
    def __add__(self, q):
        q=scalar(q);return Scalar(self.a+q.a,self.b+q.b)
    def __sub__(self, q):
        q=scalar(q);return Scalar(self.a-q.a,self.b-q.b)
    def substitute(self,q):
        q=scalar(q);return Scalar(self.a*q.a,self.a*q.b+self.b)
    def __str__(self):
        if self.a==0:return str(self.b)
        return ('x' if self.a==1 else str(self.a)+'x')+('+'+str(self.b) if self.b>0 else str(self.b) if self.b<0 else '')

def scalar(q):
    if isinstance(q,Scalar):return q
    if isinstance(q,int):return Scalar(0,q)
    q=re.sub('[cdt]','x',str(q).strip())
    if re.fullmatch(r'-?\d+',q):return Scalar(0,int(q))
    m=re.fullmatch(r'x([+-]\d+)?',q)
    require(m is not None,'unrecognized scalar',q)
    return Scalar(1,int(m.group(1) or 0))

def position(s):
    if isinstance(s,tuple):return s
    return tuple(scalar(x) for x in s.strip().strip('()').replace(',',' ').split())
def display(p):return '('+','.join(str(x) for x in p)+')'
def replace(p,q):return tuple(v.substitute(q) for v in p)

@dataclass(frozen=True)
class Domain:
    minimum: int
    parity: int
    fixed: bool=False
    def low(self,a):
        require(self.fixed or a.a>=0,'negative unbounded expression',str(a))
        return a.at(self.minimum)
    def admits(self,x):
        return x.denominator==1 and (x==self.minimum if self.fixed else x>=self.minimum and int(x)%2==self.parity)
    def __str__(self):return 'fixed:'+str(self.minimum) if self.fixed else 'x>='+str(self.minimum)+', parity='+str(self.parity)

FIXED=Domain(0,0,True)
ODD1=Domain(1,1);ODD3=Domain(3,1);EVEN2=Domain(2,0);EVEN4=Domain(4,0)

def equal(p,q,domain):
    return len(p)==len(q) and (all(a.at(domain.minimum)==b.at(domain.minimum) for a,b in zip(p,q)) if domain.fixed else p==q)

def apply_move(p,label,domain):
    q=list(p)
    if label=='drop':require(bool(q),'empty drop');return tuple(q[:-1])
    if label.startswith('D'):
        i=int(label[1:])-1
        require(0<=i<len(q) and domain.low(q[i])>=1,'illegal decrement',display(p),label,str(domain))
        q[i]=q[i]-1
        while q and q[0]==scalar(0):q.pop(0)
        return tuple(q)
    m=re.fullmatch(r'M(\d)(\d)',label)
    require(m is not None,'merge label',label)
    i,j=map(int,m.groups());require(j==i+1 and 1<=i<j<=len(q),'illegal merge',label)
    q[i-1:j]=[q[i-1]+q[j-1]]
    return tuple(q)

def all_moves(p,domain):
    require(p and domain.low(p[0])>=1,'invalid first coordinate',display(p))
    require(all(domain.low(x)>=0 for x in p),'negative coordinate',display(p))
    require(all(domain.low(x)>0 or x==scalar(0) for x in p),'operation domain needs endpoint split',display(p))
    labels=['D'+str(i+1) for i,x in enumerate(p) if domain.low(x)>0]
    labels+=['M'+str(i)+str(i+1) for i in range(1,len(p))]+['drop']
    return {k:apply_move(p,k,domain) for k in labels}

def noncollision(p,q,domain):
    if len(p)!=len(q):return {'different_lengths':[len(p),len(q)]}
    if domain.fixed:
        require(not equal(p,q,domain),'unlisted fixed collision',display(p),display(q))
        return {'fixed_separating_coordinate':next(i+1 for i,(a,b) in enumerate(zip(p,q)) if a.at(domain.minimum)!=b.at(domain.minimum))}
    roots=[]
    for i,(a,b) in enumerate(zip(p,q)):
        diff=a-b
        if diff.a==0 and diff.b:return {'constant_contradiction_at':i+1}
        if diff.a:roots.append(Fraction(-diff.b,diff.a))
    require(roots,'identical ungrouped rows',display(p),display(q))
    if len(set(roots))>1:return {'inconsistent_roots':[str(x) for x in roots]}
    require(not domain.admits(roots[0]),'in-domain collision',display(p),display(q),str(roots[0]))
    return {'only_root_outside_domain':str(roots[0]),'domain':str(domain)}

def word_fixed(p):
    require(all(x.a==0 and x.b>=0 for x in p),'fixed word requested on affine position')
    return ''.join('E'*x.b+'N' for x in p)

def table_blocks(text):
    blocks=[];current=[]
    for line in text.splitlines()+['']:
        if line.startswith('|'):current.append([x.strip().replace('`','') for x in line.strip('|').split('|')])
        elif current:
            if len(current)>=3:blocks.append((current[0],current[2:]))
            current=[]
    return blocks

def named_section(text,start,end=None):
    i=text.index(start);j=text.index(end,i+len(start)) if end else len(text)
    return text[i:j]

parser=argparse.ArgumentParser();parser.add_argument('--repo',required=True);parser.add_argument('--output',required=True)
args=parser.parse_args();output=Path(args.output);require(not output.exists(),'refuse output overwrite',str(output))
PROOFS={};proof_bindings={}
for name,(path,expected) in PROOF_IDENTITIES.items():
    raw=Path(path).read_bytes();require(sha(raw)==expected,'frozen proof mismatch',name,expected,sha(raw))
    PROOFS[name]=raw.decode();proof_bindings[name]={'path':path,'sha256':sha(raw),'bytes':len(raw)}
SOURCES={};source_bindings={}
for name,expected in SOURCE_IDENTITIES.items():
    argv=['git','-C',args.repo,'show',PIN+':research/'+name]
    result=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    require(result.returncode==0 and sha(result.stdout)==expected,'pinned source mismatch',name,result.returncode,sha(result.stdout))
    SOURCES[name]=result.stdout.decode();source_bindings[name]={'sha256':sha(result.stdout),'bytes':len(result.stdout),'argv':argv}
transition=accepting=None
for n in ast.parse(SOURCES['crim4_family_automaton_check.py']).body:
    if not isinstance(n,ast.Assign):continue
    names=[t.id for t in n.targets if isinstance(t,ast.Name)]
    if 'TRANSITIONS' in names:transition=ast.literal_eval(n.value)
    if 'ACCEPTING' in names:
        require(isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='frozenset','nonliteral accepting syntax')
        accepting=frozenset(ast.literal_eval(n.value.args[0]))
require(len(transition)==17 and accepting=={0,1,2,4,10,14,16},'DFA identity')

def delta(q,w):
    for ch in w:
        require(ch in 'EN','bad word letter');q=transition[q][int(ch=='N')]
    return q

def profile(p,domain):
    varying=[i for i,x in enumerate(p) if x.a]
    if not varying:
        w=word_fixed(p);state=delta(0,w)
        return {'word':w,'state':state,'zero':state in accepting}
    require(len(varying)==1 and not domain.fixed,'unexpected profile shape',display(p))
    i=varying[0];require(p[i].a==1,'nonunit parameter coefficient')
    u=word_fixed(p[:i]);v='N'+word_fixed(p[i+1:]);exponent=domain.low(p[i]);require(exponent>=0,'negative seed exponent')
    seed=delta(delta(0,u),'E'*exponent);states=[];q=seed
    while q not in states:
        states.append(q);q=delta(q,'EE')
    finals=[delta(t,v) for t in states]
    return {'u':u,'q':delta(0,u),'minimum_exponent':exponent,'seed':seed,'EE_orbit':states,'cycle_start':states.index(q),'v':v,'finals':finals,'zero':all(t in accepting for t in finals)}

TABLES={};CLAIMS={};CONTRACTS={};USES=[];EDGES=[];MEX={};ASSEMBLIES={};DEPENDENCIES=set()

def build(name,doc,parent,domain,start,end,counts):
    block=named_section(PROOFS[doc],start,end)
    choices=[(h,r) for h,r in table_blocks(block) if len(h)>1 and ('child' in h[1].lower() or 'target' in h[1].lower())]
    require(len(choices)==1,'table selection',name,len(choices));header,rawrows=choices[0]
    p=position(parent);actual=all_moves(p,domain);seen=[];rows=[]
    for cells in rawrows:
        labels=re.findall(r'D\d+|M\d\d|drop',cells[0],re.I);labels=['drop' if x.lower()=='drop' else x.upper() for x in labels]
        literals=re.findall(r'\(([\dcdtx,+\-\s]+)\)',cells[1]);require(len(literals)==1,'full tuple parsing',name,cells[1])
        child=position(literals[0]);require(labels,'missing move labels',name)
        for label in labels:require(label in actual and equal(actual[label],child,domain),'wrong full child',name,label,display(child),display(actual.get(label,())))
        seen+=labels;pr=profile(child,domain)
        if 'Canonical word' in header:require(cells[header.index('Canonical word')]==pr['word'],'fixed word mismatch',name,labels)
        if 'DFA state' in header:
            cell=cells[header.index('DFA state')]
            require(cell.isdecimal() and set(pr.get('finals',[pr.get('state')]))=={int(cell)},'declared DFA state mismatch',name,labels,cell,pr)
        rows.append({'labels':labels,'child':child,'profile':pr,'cells':cells})
    require(len(seen)==len(set(seen)) and set(seen)==set(actual),'incomplete/nonpartition moves',name,seen,list(actual))
    pairs=[{'rows':[i+1,j+1],**noncollision(rows[i]['child'],rows[j]['child'],domain)} for i,j in itertools.combinations(range(len(rows)),2)]
    require((len(actual),len(rows))==counts,'wrong declared counts',name,len(actual),len(rows),counts)
    TABLES[name]={'doc':doc,'parent':p,'domain':domain,'rows':rows,'pairs':pairs,'raw':len(actual)}
    print('TABLE',name,'raw',len(actual),'rows',len(rows),'fixed_pairs' if domain.fixed else 'affine_pairs',len(pairs))

def verify_profiles(name,doc,start,end):
    table=TABLES[name];blocks=[(h,r) for h,r in table_blocks(named_section(PROOFS[doc],start,end)) if len(h)>1 and h[1]=='u']
    require(len(blocks)==1,'profile selector',name,len(blocks));header,rows=blocks[0]
    require(len(rows)==len(table['rows']),'profile count',name)
    for row,cells in zip(table['rows'],rows):
        labels=re.findall(r'D\d+|M\d\d|drop',cells[0])
        pr=row['profile'];require(labels==row['labels'],'profile label mismatch',name,cells[0])
        require(pr['EE_orbit']==[pr['seed']],'declared fixed seed is not EE-fixed',name,labels,pr)
        expected=[pr['u'],str(pr['q']),str(pr['minimum_exponent']),str(pr['seed']),str(pr['seed']),pr['v'],str(pr['finals'][0])]
        require(cells[1:]==expected,'literal profile mismatch',name,labels,cells[1:],expected)
    print('PROFILES',name,len(rows),'minimum-seed/EE/suffix identities')

def old(name,p,val,domain,file,section,anchor):
    require(compact(anchor) in compact(SOURCES[file]),'source contract text absent',name,file,anchor)
    CLAIMS[name]=(position(p),val,domain)
    CONTRACTS[name]={'tuple':p,'value':val,'domain':str(domain),'source':file,'section':section,'anchor':anchor}

def use(name,param,target,source_domain,consumer):
    p,value,domain=CLAIMS[name];param=scalar(param)
    if any(x.a for x in p):
        require(source_domain.low(param)>=domain.minimum and param.at(source_domain.minimum)%2==domain.parity,'out-of-domain contract',name,str(param),str(source_domain),str(domain))
    require(equal(replace(p,param),target,source_domain),'wrong contract tuple',consumer,name,display(target),display(replace(p,param)))
    USES.append({'consumer':consumer,'contract':name,'parameter':str(param),'minimum_call':source_domain.low(param),'source_domain':str(source_domain),'target':display(target),'value':value})
    if name not in CONTRACTS:DEPENDENCIES.add((consumer,name))
    return value

def edge(consumer,p,move,claim,param,domain):
    target=apply_move(p,move,domain);value=use(claim,param,target,domain,consumer)
    EDGES.append({'consumer':consumer,'source':display(p),'operation':move,'target':display(target),'domain':str(domain),'claim':claim,'value':value})
    return value

def prove(name,value,certs):
    table=TABLES[name];require(len(certs)==len(table['rows']),'certificate coverage',name)
    witness=set();records=[]
    for row,cert in zip(table['rows'],certs):
        kind=cert[0];p=row['child'];domain=table['domain']
        if kind=='zero':require(row['profile']['zero'],'nonzero used as zero',name,row['labels']);v=0;witness.add(v)
        elif kind=='exact':v=use(cert[1],cert[2],p,domain,name);witness.add(v)
        elif kind=='reply':
            v=edge(name,p,cert[1],cert[2],cert[3],domain)
            require(v==value,'reply excludes wrong value',name,row['labels'],v,value);v=None
        else:raise AssertionError(('unknown certificate',cert))
        require(v!=value,'forbidden target among options',name,row['labels'],v)
        records.append({'operations':row['labels'],'tuple':display(p),'certificate':cert,'exact':v})
    require(set(range(value))<=witness,'missing smaller-value option',name,sorted(witness),value)
    CLAIMS[name]=(table['parent'],value,table['domain']);MEX[name]={'value':value,'domain':str(table['domain']),'witnesses':sorted(witness),'rows':records}
    print('MEX',name,value,'exact_witnesses',sorted(witness))

def join_endpoint(name,old_name,base_name,domain):
    p,v,old_domain=CLAIMS[old_name];bp,bv,bd=CLAIMS[base_name]
    require(not old_domain.fixed and bd.fixed and bv==v and old_domain.minimum==domain.minimum+2 and old_domain.parity==domain.parity,'invalid domain assembly',name)
    require(replace(p,domain.minimum)==bp,'wrong endpoint assembly',name)
    CLAIMS[name]=(p,v,domain);ASSEMBLIES[name]={'old':old_name,'base':base_name,'new_domain':str(domain),'value':v}
    DEPENDENCIES.add((name,base_name))

print('IDENTITY',PIN,'frozen_proofs',len(PROOFS),'pinned_sources',len(SOURCES))
old('T2even','1 0 0 x 2',1,EVEN2,'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md','Section 2 (2)',r'G(T_{2,c})=1\quad(c\ge2\text{ even})')
old('L2','2 0 0 2 1',1,FIXED,'CRIM4_Q_O_M23_M67_SHARED_REPLY.md','Section 2 (4)',r'G(L_2)=1.')
old('Jodd','2 0 0 0 x',1,ODD1,'CRIM4_Q_D4_CGAP_OBSTRUCTION.md','Section 2 (5)',r'G(J_d)=1\quad(d\ge1\text{ odd})')
old('Qeven4','2 0 0 x 2',2,EVEN4,'CRIM4_Q_O_M23_M67_SHARED_REPLY.md','Section 6.2 (12)',r'G(Q_c)=2\quad(c\ge4\text{ even})')
old('Rodd3','2 0 0 0 x 2',2,ODD3,'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md','Section 2 (2)',r'G(R_d)=2\quad(d\ge3\text{ odd})')
build('Q2',ENDPOINT,'2 0 0 2 2',FIXED,'## 2.','## 3.',(8,6))
build('R1',ENDPOINT,'2 0 0 0 1 2',FIXED,'## 3.','## 4.',(9,6))
prove('Q2',2,[('exact','T2even',2),('zero',),('exact','L2',0),('zero',),('zero',),('zero',)])
prove('R1',2,[('zero',),('zero',),('zero',),('zero',),('exact','Jodd',3),('exact','Jodd',1)])
join_endpoint('Qeven2','Qeven4','Q2',EVEN2)
join_endpoint('Rodd1','Rodd3','R1',ODD1)

old('TerminalZeroOldD','3 0 0 0 x-1 0',1,ODD3,'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md','Section 3 (3)',r'G(E_d)=1\quad(d\ge3\text{ odd})')
require('E_d=(3,0,0,0,d-1,0)' in SOURCES['CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md'],'terminal-zero source tuple')
old('T3even','1 0 0 0 x 2',2,EVEN2,'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md','Section 3 (3)',r'G(T_{3,c})=2\quad(c\ge2\text{ even})')
old('Modd','1 2 0 0 0 x 1',2,ODD1,'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md','Section 5 (5)-(6)',r'G(M_d)=2\quad(d\ge1\text{ odd})')
old('RshortEven','2 0 0 0 x',2,EVEN2,'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','Section 2 (2)',r'G(R_c)=2,\qquad G(L_c)=1\qquad(c\ge2\text{ even})')
build('Heven',EVEN,'3 0 0 0 x 2',EVEN2,'## 2.','## 3.',(9,6))
build('Leven',EVEN,'1 2 0 0 0 x 2',EVEN2,'## 3.','## 4.',(11,8))
prove('Heven',1,[('zero',),('zero',),('reply','D6','TerminalZeroOldD','x+1'),('zero',),('zero',),('zero',)])
prove('Leven',2,[('zero',),('reply','D1','T3even','x'),('reply','D1','Rodd1','x-1'),('reply','D6','Modd','x-1'),('exact','Heven','x'),('reply','D1','Qeven2','x'),('reply','D1','RshortEven','x+2'),('reply','D1','RshortEven','x')])
edge('Ceven_exclusion',position('1 2 0 0 1 x 2'),'D5','Leven','x',EVEN2)
verify_profiles('Heven',EVEN,'### H_c=','### L_c=')
verify_profiles('Leven',EVEN,'### L_c=','## 6.')

old('JfirstOld','1 0 0 1 x 2',2,ODD3,'CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md','Section 2 (2)',r'G(J_d)=2\quad(d\ge3\text{ odd})')
old('FoddOld','1 2 0 1 x',2,ODD3,'CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md','Section 4.2 (7)',r'G(F_d)=2\qquad(d\ge3\text{ odd})')
old('ZterminalOld','3 0 0 1 x 0',1,ODD3,'CRIM4_Q_D4_O_TERMINAL_REPLY.md','Section 2.2 (3)',r'G(Z^1_d)=1\qquad(d\ge3\text{ odd})')
old('KO3old','1 1 0 0 0 1 x 1',2,ODD3,'CRIM4_Q_D4_O_D3_REPLY.md','Section 5 establishing (1)',r'G(K^{O3}_d)=2')
old('BevenOld','1 0 1 0 0 x 2',2,EVEN2,'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md','Section 4 (5)',r'G(B_c)=2\quad(c\ge2\text{ even})')
old('BshortOld','2 1 0 0 1 x',2,ODD3,'CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','Section 4 establishing (1)',r'B_d=(2,1,0,0,1,d),\qquad G(B_d)=2')
build('Sodd',MAIN,'3 0 0 1 x 2',ODD3,'## 2.','## 3.',(10,8))
build('Wodd',MAIN,'1 2 0 0 1 x 2',ODD3,'## 3.','## 4.',(12,10))
build('Vodd',MAIN,'1 1 1 0 0 1 x 2',ODD3,'## 4.','## 5.',(14,12))
prove('Sodd',1,[('zero',),('zero',),('zero',),('reply','D6','ZterminalOld','x'),('zero',),('zero',),('zero',),('zero',)])
prove('Wodd',2,[('zero',),('reply','D1','JfirstOld','x'),('reply','D1','Rodd3','x'),('reply','D5','Leven','x-1'),('reply','D5','Modd','x'),('exact','Sodd','x'),('reply','drop','FoddOld','x'),('reply','D1','Qeven4','x+1'),('reply','M34','FoddOld','x+2'),('reply','M34','FoddOld','x')])
verify_profiles('Sodd',MAIN,'### S=','### W=')
verify_profiles('Wodd',MAIN,'### W=','### V=')
verify_profiles('Vodd',MAIN,'### V=','## Appendix B.')

# V is a complete inventory with one exact two option; it is not a new mex.
vcerts=[('reply','D1','JfirstOld','x'),('zero',),('reply','D8','KO3old','x'),('zero',),('zero',),('zero',),('zero',),('exact','Wodd','x'),('zero',),('reply','D2','BevenOld','x+1'),('reply','M12','BshortOld','x+2'),('reply','M12','BshortOld','x')]
vrows=[];v_twos=[]
for row,cert in zip(TABLES['Vodd']['rows'],vcerts):
    if cert[0]=='zero':require(row['profile']['zero'],'V asserted zero is nonzero',row['labels'])
    elif cert[0]=='reply':require(edge('V_inventory',row['child'],cert[1],cert[2],cert[3],ODD3)==2,'V child reply misses two')
    else:
        require(use(cert[1],cert[2],row['child'],ODD3,'V_inventory')==2,'V claimed two mismatch');v_twos+=row['labels']
    vrows.append({'operations':row['labels'],'child':display(row['child']),'certificate':cert})
require(v_twos==['M23'],'V unique-two option claim',v_twos)
require(edge('V_exclusion',TABLES['Vodd']['parent'],'M23','Wodd','x',ODD3)==2,'V exclusion target')
print('V_INVENTORY','zero_rows',sum(r['profile']['zero'] for r in TABLES['Vodd']['rows']),'unique_two_operation',v_twos,'no_exact_V_value')

# The pin supplies the exact criterion, not a future O value.
q36=named_section(SOURCES['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'],'### 36.3','### 36.4')
require(compact(r'G(O_d)=2\iff \bigl(G(B_d)\ne2\ \text{and}\ G(V_d)\ne2\bigr).') in compact(q36),'pinned pointwise O criterion')
require('B_d=(1,1,1,0,0,1,d-1,1,1)' in q36 and 'V_d=(1,1,1,0,0,1,d,2)' in q36,'pinned residual tuple identity')
old('O1old','1 1 1 0 0 1 1 1 1',2,FIXED,'CRIM4_Q_D4_O_TWO_REDUCTION.md','Section 5 (4)',r'G(O_1)=2.')
op=position('1 1 1 0 0 1 x 1 1');bp=position('1 1 1 0 0 1 x-1 1 1')
def literal(consumer,p,label,q,domain):
    require(equal(apply_move(p,label,domain),q,domain),'context edge mismatch',consumer,display(p),label,display(q))
    EDGES.append({'consumer':consumer,'source':display(p),'operation':label,'target':display(q),'domain':str(domain),'kind':'literal_context'})
literal('O_to_V',op,'M89',TABLES['Vodd']['parent'],ODD3)
literal('central_O_descent',bp,'D7',replace(op,'x-2'),ODD3)
require(replace(op,1)==CLAIMS['O1old'][0] and replace(replace(op,'x-2'),3)==CLAIMS['O1old'][0],'actual O1 endpoint mismatch')
# Exact rank arithmetic: (x-1)/2 - ((x-2)-1)/2 = 1, least target x-2=1.
rank_source=(Fraction(1,2),Fraction(-1,2));rank_target=(Fraction(1,2),Fraction(-3,2))
require(rank_source[0]==rank_target[0] and rank_source[1]-rank_target[1]==1 and ODD3.minimum-2==1,'O strict rank')
CLAIMS['OallOdd']=(op,2,ODD1);DEPENDENCIES.add(('OallOdd','V_exclusion'))
induction={'old_pointwise_source':'CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md Section 36.3','base':'O1old','rank':'(d-1)/2','rank_difference':1,'step_domain':'odd d>=3','least_target_parameter':1,'independent_noncentral_input':'V_exclusion','conclusion':'G(O_d)=2 for all positive odd d, with new proof on d>=3'}
print('O_INDUCTION','actual_base=O1','rank_drop=1','first_reply_target=O1','V_exclusion_independent_of_O')

parent=position('1 1 1 1 1 1 x 1 1');d4=position('1 1 1 0 1 1 x 1 1');d5=position('1 1 1 1 0 1 x 1 1')
literal('parent_to_D4',parent,'D4',d4,ODD3);literal('parent_to_D5',parent,'D5',d5,ODD3)
require(not equal(d4,d5,ODD3),'two claimed parent closures coincide')
require(edge('parent_D4_exclusion',d4,'D5','OallOdd','x',ODD3)==2,'original D4 reply')
require(edge('parent_D5_exclusion',d5,'D4','OallOdd','x',ODD3)==2,'original D5 reply')
old_parent=SOURCES['CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'];old_header=old_parent[:old_parent.index('**Status:**')]
require('13/18' in old_header and '12/18' in old_header and 'D3,D4,D5,M23,M45 open' in compact(old_header),'old parent scope differs')
before_large={'D3','D4','D5','M23','M45'};before_small=before_large|{'D7'};new={'D4','D5'}
after_large=before_large-new;after_small=before_small-new
require(after_large=={'D3','M23','M45'} and after_small=={'D3','D7','M23','M45'},'remaining original-parent sets')
require(18-len(after_large)==15 and 18-len(after_small)==14,'new parent counts')
residuals={'D3':position('1 1 0 1 1 1 x 1 1'),'M23':position('1 2 1 1 1 x 1 1'),'M45':position('1 1 1 2 1 x 1 1')}
for label,child in residuals.items():require(apply_move(parent,label,ODD3)==child,'residual full tuple mismatch',label)
require(replace(apply_move(parent,'D7',ODD3),3)==position('1 1 1 1 1 1 2 1 1'),'residual d3 parent D7')
scope={'new_original_rows':['D4','D5'],'odd_d_ge5':{'closed':15,'total':18,'open':sorted(after_large)},'d3':{'closed':14,'total':18,'open':sorted(after_small)},'residual_full_tuples':{k:display(v) for k,v in residuals.items()},'parent_value_not_proved':True,'general_Q_not_proved':True,'staircase_not_proved':True}
print('PARENT_SCOPE',json.dumps(scope,sort_keys=True))

# Frozen dependencies are byte-bound in the two consuming documents.
for consumer,dependency in [(EVEN,ENDPOINT),(MAIN,EVEN),(MAIN,ENDPOINT)]:
    require(dependency in PROOFS[consumer] and PROOF_IDENTITIES[dependency][1] in PROOFS[consumer],'new dependency unbound',consumer,dependency)
# Every advertised source hash resolves to the pinned read bytes.
for doc,text in PROOFS.items():
    for source,digest in re.findall(r'\|\s*`?([A-Za-z0-9_]+\.(?:md|py))`?\s*\|\s*`?([a-f0-9]{64})`?\s*\|',text):
        expected=SOURCE_IDENTITIES.get(source,PROOF_IDENTITIES.get(source,(None,None))[1])
        require(expected==digest,'advertised source hash mismatch',doc,source,digest)

nodes=set(CLAIMS)-set(CONTRACTS)
nodes|={a for a,b in DEPENDENCIES}|{b for a,b in DEPENDENCIES}
pending=set(nodes);order=[]
while pending:
    ready=sorted(n for n in pending if not any(a==n and b in pending for a,b in DEPENDENCIES))
    require(ready,'cyclic new proof dependencies',sorted(pending));order+=ready;pending-=set(ready)
require('OallOdd' not in {b for a,b in DEPENDENCIES if a in {'Heven','Leven','Sodd','Wodd'}},'support assumes O')
counts={'complete_new_tables':len(TABLES),'raw_operations':sum(t['raw'] for t in TABLES.values()),'within_table_rows':sum(len(t['rows']) for t in TABLES.values()),'fixed_pair_checks':sum(len(t['pairs']) for t in TABLES.values() if t['domain'].fixed),'affine_pair_checks':sum(len(t['pairs']) for t in TABLES.values() if not t['domain'].fixed),'fixed_words':sum(t['domain'].fixed*len(t['rows']) for t in TABLES.values()),'EE_profiles':sum((not t['domain'].fixed)*len(t['rows']) for t in TABLES.values()),'new_direct_mex':len(MEX),'specified_edges':len(EDGES),'O_inductions':1}
require(counts=={'complete_new_tables':7,'raw_operations':73,'within_table_rows':56,'fixed_pair_checks':30,'affine_pair_checks':182,'fixed_words':12,'EE_profiles':44,'new_direct_mex':6,'specified_edges':29,'O_inductions':1},'proof-object totals differ',counts)
print('COUNTS',json.dumps(counts,sort_keys=True));print('DEPENDENCY_ORDER',','.join(order))

def serial_table(t):
    return {'document':t['doc'],'parent':display(t['parent']),'domain':str(t['domain']),'raw_operations':t['raw'],'row_count':len(t['rows']),'rows':[{'operations':row['labels'],'child':display(row['child']),'profile':row['profile']} for row in t['rows']],'pair_checks':t['pairs']}

result={'pin':PIN,'proofs':proof_bindings,'sources':source_bindings,'tables':{n:serial_table(t) for n,t in TABLES.items()},'old_contracts':CONTRACTS,'uses':USES,'edges':EDGES,'mex':MEX,'domain_assemblies':ASSEMBLIES,'V_inventory':vrows,'O_induction':induction,'scope':scope,'dependencies':sorted([list(x) for x in DEPENDENCIES]),'dependency_order':order,'counts':counts,'boundary':'This is independent reviewer code. Exact old positive contracts and adopted DFA remain accepted inputs; no SG evaluation, recursion, parameter sweep, author checker, old executable checker, or CI.'}
output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('OBSERVATIONS_SHA256',sha(output.read_bytes()))

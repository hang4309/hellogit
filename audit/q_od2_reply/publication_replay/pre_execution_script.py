#!/usr/bin/env python3
"""Fresh verifier: exact one-layer affine algebra, literal DFA and proof rules.

No SG evaluator, game-tree recursion, finite parameter sweep, old checker,
certificate or CI execution. Positive old values are explicit pinned contracts.
"""
import argparse
import ast
from dataclasses import dataclass
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

# The exact supplied pin (kept explicitly, not taken from the working tree).
PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
SHORT='CRIM4_Q_O_D2_SHORT_SUPPORT.md'
D3='CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md'
CENTRAL='CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md'
EVEN='CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md'
TERMINAL='CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md'
MAIN='CRIM4_Q_O_D2_REPLY_TWO.md'
EXPECTED={
 SHORT:'010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255',
 D3:'559f9a6d2c9c91f379cb48b38581c58a8b1b7b63e0e8e6128012b3601ffe0391',
 CENTRAL:'4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be',
 EVEN:'9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622',
 TERMINAL:'ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15',
 MAIN:'1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16',
}
def digest(data): return hashlib.sha256(data).hexdigest()
def check(ok, *reason):
    if not ok: raise AssertionError(reason)
def compact(s): return re.sub(r'\s+', ' ', s).strip()

@dataclass(frozen=True)
class Aff:
    a:int=0
    b:int=0
    def __add__(self,other):
        other=aff(other); return Aff(self.a+other.a,self.b+other.b)
    def __sub__(self,other):
        other=aff(other); return Aff(self.a-other.a,self.b-other.b)
    def value(self,x): return self.a*x+self.b
    def sub(self,t):
        t=aff(t); return Aff(self.a*t.a,self.a*t.b+self.b)
    def __str__(self):
        if not self.a: return str(self.b)
        return ('x' if self.a==1 else str(self.a)+'x')+(('+'+str(self.b)) if self.b>0 else str(self.b) if self.b<0 else '')

def aff(s):
    if isinstance(s,Aff): return s
    if isinstance(s,int): return Aff(0,s)
    s=str(s).strip().replace('d','x').replace('c','x')
    if 'x' not in s: return Aff(0,int(s))
    m=re.fullmatch(r'x([+-]\d+)?',s)
    check(m is not None,'unsupported affine literal',s)
    return Aff(1,int(m.group(1) or 0))
def P(s):
    if isinstance(s,tuple): return s
    return tuple(aff(x) for x in s.replace('(','').replace(')','').replace(',',' ').split())
def fmt(p): return '('+','.join(map(str,p))+')'
def subst(p,t): return tuple(x.sub(t) for x in p)

@dataclass(frozen=True)
class Dom:
    lo:int
    parity:int=0
    fixed:bool=False
    def __str__(self): return ('fixed tuple / no parameter' if self.lo==0 else 'x='+str(self.lo)) if self.fixed else 'x>='+str(self.lo)+', x%2='+str(self.parity)
    def contains(self,x):
        return x.denominator==1 and (x==self.lo if self.fixed else x>=self.lo and int(x)%2==self.parity)
    def minimum(self,a):
        a=aff(a)
        check(self.fixed or a.a>=0,'unbounded negative affine minimum',str(a),str(self))
        return a.value(self.lo)
    def covers(self,other):
        if self.fixed: return other.fixed and other.lo==self.lo
        return other.lo>=self.lo and other.lo%2==self.parity and (other.fixed or other.parity==self.parity)
    def accepts_map(self,t,source):
        t=aff(t)
        if self.fixed: return (source.fixed and t.value(source.lo)==self.lo) or (t.a==0 and t.b==self.lo)
        check(source.fixed or t.a>=0,'negative parameter map',str(t),str(source))
        return source.minimum(t)>=self.lo and t.value(source.lo)%2==self.parity

ODD=Dom(3,1); EVEN2=Dom(2,0); EVEN4=Dom(4,0)
def same(p,q,dom):
    if len(p)!=len(q): return False
    if dom.fixed: return all(x.value(dom.lo)==y.value(dom.lo) for x,y in zip(p,q))
    return p==q

def move(p,label,dom):
    p=list(p)
    if label=='drop': return tuple(p[:-1])
    if label.startswith('D'):
        i=int(label[1:])-1
        check(0<=i<len(p) and dom.minimum(p[i])>=1,'illegal decrement',fmt(tuple(p)),label,str(dom))
        p[i]=p[i]-1
        while p and p[0]==Aff(): p.pop(0)
    else:
        m=re.fullmatch(r'M(\d)(\d)',label); check(m is not None,'bad merge',label)
        i,j=map(int,m.groups()); check(j==i+1 and 1<=i<j<=len(p),'illegal merge',label)
        p[i-1:j]=[p[i-1]+p[j-1]]
    return tuple(p)

def all_operations(p,dom):
    check(p and dom.minimum(p[0])>0 and all(dom.minimum(x)>=0 for x in p),'bad source',fmt(p),str(dom))
    labels=['D'+str(i+1) for i,x in enumerate(p) if dom.minimum(x)>0]
    labels += ['M'+str(i)+str(i+1) for i in range(1,len(p))]
    labels += ['drop']
    return {s:move(p,s,dom) for s in labels}

def collision(p,q,dom):
    if len(p)!=len(q): return {'reason':'different lengths','lengths':[len(p),len(q)]}
    if dom.fixed:
        check(not same(p,q,dom),'fixed collision',fmt(p),fmt(q),str(dom))
        return {'reason':'fixed unequal coordinate','coordinate':next(i+1 for i,(a,b) in enumerate(zip(p,q)) if a.value(dom.lo)!=b.value(dom.lo))}
    root=None
    for i,(a,b) in enumerate(zip(p,q)):
        d=a-b
        if d.a==0:
            if d.b: return {'reason':'constant contradiction','coordinate':i+1,'difference':str(d)}
        else:
            candidate=Fraction(-d.b,d.a)
            if root is not None and root!=candidate:
                return {'reason':'inconsistent coordinate roots','roots':[str(root),str(candidate)]}
            root=candidate
    check(root is not None,'identical rows',fmt(p),fmt(q))
    check(not dom.contains(root),'in-domain collision',fmt(p),fmt(q),str(root),str(dom))
    return {'reason':'only root excluded by exact domain','root':str(root),'domain':str(dom)}

def markdown_tables(text):
    out=[]; cur=[]
    for line in text.splitlines()+['']:
        if line.startswith('|'):
            cur.append([s.strip().replace('`','') for s in line.strip('|').split('|')])
        elif cur:
            if len(cur)>=3: out.append((cur[0],cur[2:]))
            cur=[]
    return out
def section(text,marker):
    i=text.index(marker)
    start=i+len(marker)
    m=re.search(r'\n#{1,3} ',text[start:])
    return text[i:start+m.start()] if m else text[i:]
def ops(s): return tuple(re.findall(r'D\d+|M\d\d|drop',s))
def word_fixed(p):
    check(all(c.a==0 and c.b>=0 for c in p),'word not fixed',fmt(p))
    return ''.join('E'*c.b+'N' for c in p)
def conjugate_word(w): return w[::-1].translate(str.maketrans('EN','NE'))

@dataclass
class Table:
    name:str
    document:str
    source:tuple
    domain:Dom
    rows:list
    raw:int
    profiles:list
    pair_records:list
    declared:tuple

def build_table(name,document,parent,dom,table_marker,profile_marker,expected_counts):
    text=PROOF_TEXT[document]
    block=section(text,table_marker)
    candidates=[(h,r) for h,r in markdown_tables(block) if len(h)>1 and ('child' in h[1].lower() or 'fixed child' in h[1].lower())]
    check(len(candidates)==1,'option table selector',name,len(candidates),table_marker)
    header,rawrows=candidates[0]
    source=P(parent); full=all_operations(source,dom); seen=[]; rows=[]
    for cells in rawrows:
        labels=ops(cells[0]); check(labels,'no row operation',name,cells)
        literal=re.findall(r'\(([-+\w ,]+)\)',cells[1])
        check(len(literal)==1,'explicit tuple parsing',name,cells[1],literal)
        child=P(literal[0]);
        for label in labels:
            check(label in full and same(full[label],child,dom),'wrong or omitted operation child',name,label,fmt(child),fmt(full.get(label,())))
        seen.extend(labels)
        rows.append({'labels':labels,'child':child,'cells':cells})
    check(len(seen)==len(set(seen)) and set(seen)==set(full),'operation partition mismatch',name,seen,list(full))
    pairs=[]
    for i,j in combinations(range(len(rows)),2):
        pairs.append({'rows':[i+1,j+1],**collision(rows[i]['child'],rows[j]['child'],dom)})
    profiles=[]
    if dom.fixed:
        for row in rows:
            w=word_fixed(row['child']); state=delta(0,w)
            check(row['cells'][-2]==w and int(row['cells'][-1])==state,'fixed child word/state mismatch',name,row['labels'],w,state)
            profiles.append({'labels':list(row['labels']),'fixed_word':w,'final':state,'zero':state in ACCEPT})
    else:
        block=section(text,profile_marker)
        candidates=[(h,r) for h,r in markdown_tables(block) if len(h)>1 and h[1]=='u']
        check(len(candidates)==1,'profile selector',name,len(candidates),profile_marker)
        ph,pr=candidates[0]
        check(len(pr)==len(rows),'profile row count',name)
        for row,cells in zip(rows,pr):
            check(ops(cells[0])==row['labels'],'profile labels mismatch',name,row['labels'],cells[0])
            varying=[i for i,c in enumerate(row['child']) if c.a]
            if not varying:
                w=word_fixed(row['child']); state=delta(0,w)
                m=re.findall(r'[EN]+',cells[1])
                check(m==[w] and int(cells[-1])==state,'fixed profile mismatch',name,row['labels'],cells,w,state)
                profiles.append({'labels':list(row['labels']),'fixed_word':w,'final':state,'zero':state in ACCEPT})
                continue
            check(len(varying)==1,'multiple affine exponents',name)
            i=varying[0]; c=row['child'][i]; check(c.a==1,'nonunit variable exponent',name)
            u=word_fixed(row['child'][:i]); v='N'+word_fixed(row['child'][i+1:])
            q=delta(0,u); exponent=dom.lo+c.b; seed=delta(q,'E'*exponent); ee=delta(seed,'EE'); final=delta(seed,v)
            check(exponent>=0 and ee==seed,'not whole-domain EE identity',name,row['labels'],q,exponent,seed,ee)
            expected=[','.join(row['labels']),u,str(q),str(exponent),str(seed)]
            if len(cells)==8: expected += [str(ee)]
            expected += [v,str(final)]
            check(cells[1:]==expected[1:],'profile differs from independently derived literal',name,row['labels'],cells,expected)
            profiles.append({'labels':list(row['labels']),'u':u,'q':q,'minimum_exponent':exponent,'r':seed,'EE_r':ee,'v':v,'final':final,'zero':final in ACCEPT})
    fixed=sum('fixed_word' in x for x in profiles)
    actual=(len(full),len(rows),0 if dom.fixed else len(pairs),len(pairs) if dom.fixed else 0,len(profiles)-fixed,fixed)
    check(actual==expected_counts,'declared counts mismatch',name,actual,expected_counts)
    for row,profile in zip(rows,profiles): row['profile']=profile
    table=Table(name,document,source,dom,rows,len(full),profiles,pairs,expected_counts)
    TABLES[name]=table
    print('TABLE',name,fmt(source),str(dom),dict(zip(['raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words'],actual)))
    return table

@dataclass
class Claim:
    name:str
    shape:tuple
    domain:Dom
    value:int
    source:str
    new:bool=False

def old(name,source,section_name,anchor,shape,domain,value,specialization=None):
    check(compact(anchor) in compact(SOURCES[source]),'old-source statement anchor absent',name,source,anchor)
    claim=Claim(name,P(shape),domain,value,source)
    CLAIMS[name]=claim
    CONTRACTS[name]={'source':'research/'+source,'section':section_name,'tuple':fmt(claim.shape),'domain':str(domain),'value':value,'anchor':anchor,'specialization':specialization}

def use(name,t,target,dom,consumer):
    claim=CLAIMS[name]
    check(all(a.a==0 for a in claim.shape) or claim.domain.accepts_map(t,dom),'contract domain exceeded',consumer,name,str(t),str(dom),str(claim.domain))
    shape=subst(claim.shape,t)
    check(same(shape,target,dom),'contract tuple mismatch',consumer,name,fmt(shape),fmt(target),str(dom))
    USES.append({'consumer':consumer,'claim':name,'parameter':str(aff(t)),'source_domain':str(dom),'minimum_call':dom.minimum(aff(t)),'target':fmt(target),'value':claim.value})
    if claim.new: DEPENDENCIES.add((consumer,name))
    return claim.value

def log_edge(key,document,p,label,q,dom):
    actual=move(p,label,dom)
    check(same(actual,q,dom),'reply edge mismatch',key,fmt(p),label,fmt(actual),fmt(q),str(dom))
    rec={'document':document,'source':fmt(p),'operation':label,'actual_target':fmt(actual),'domains':[str(dom)]}
    if key in EDGES:
        prior=EDGES[key]
        check(all(prior[k]==rec[k] for k in ('document','source','operation','actual_target')),'edge id reused inconsistently',key,prior,rec)
        if str(dom) not in prior['domains']: prior['domains'].append(str(dom))
    else: EDGES[key]=rec
    return actual

def exact(name,param='x'): return ('exact',name,param)
def reply(label,name,param,key): return ('reply',label,name,param,key)
def ih(label,param,key): return ('ih',label,param,key)
ZERO=('zero',)

def prove(table_name,value,certificate_contexts,result_domain=None,induction=None):
    table=TABLES[table_name]
    # contexts are a disjoint exact partition of the named table domain.
    domains=[d for d,c in certificate_contexts]
    if domains==[table.domain]: pass
    else:
        check(len(domains)==2 and domains[0]==Dom(table.domain.lo,table.domain.parity,True)
              and domains[1]==Dom(table.domain.lo+2,table.domain.parity), 'unverified case partition',table_name,domains)
    contexts=[]
    for dom,certificates in certificate_contexts:
        check(len(certificates)==len(table.rows),'mex row coverage',table_name,len(certificates),len(table.rows))
        witnesses=set(); records=[]
        for row,cert in zip(table.rows,certificates):
            child=row['child']; kind=cert[0]
            record={'operations':list(row['labels']),'child':fmt(child),'certificate':list(cert)}
            if kind=='zero':
                check(row['profile']['zero'],'DFA rejection used as zero',table_name,row['labels'])
                v=0; check(v!=value,'target zero improperly excluded'); witnesses.add(v); record['exact']=v
            elif kind=='exact':
                v=use(cert[1],cert[2],child,dom,table_name)
                check(v!=value,'mex forbidden exact option',table_name,row['labels'],v)
                witnesses.add(v); record['exact']=v
            elif kind=='reply':
                _,label,claim,param,key=cert
                target=subst(CLAIMS[claim].shape,param)
                log_edge(key,table.document,child,label,target,dom)
                v=use(claim,param,target,dom,table_name)
                check(v==value,'reply does not exclude desired value',table_name,row['labels'],v,value)
                record['excludes']=v
            elif kind=='ih':
                check(induction is not None,'unexpected induction',table_name)
                _,label,param,key=cert
                check(aff(param)==Aff(1,-2),'not stated strict descent',table_name,param)
                target=subst(table.source,param)
                log_edge(key,table.document,child,label,target,dom)
                theorem_dom=result_domain or table.domain
                check(theorem_dom.accepts_map(param,dom),'induction leaves theorem domain',table_name,str(dom),str(theorem_dom))
                check(dom.lo>=induction['step_lo'],'induction invoked in base',table_name,str(dom))
                check((dom.lo-induction['origin'])%2==0 and (dom.lo-induction['origin'])//2>=1,'bad induction rank',table_name)
                record['strict_descent']={'source_rank':'(x-'+str(induction['origin'])+')/2','target_rank':'(x-'+str(induction['origin']+2)+')/2','difference':1,'least_target_parameter':dom.lo-2}
                record['excludes']=value
            else: raise AssertionError(('unknown certificate',cert))
            records.append(record)
        check(set(range(value))<=witnesses,'missing smaller mex witnesses',table_name,str(dom),witnesses,value)
        contexts.append({'domain':str(dom),'exact_values_present':sorted(witnesses),'rows':records,'mex':value})
    if induction and induction.get('base_claim'):
        base=induction['origin']; base_dom=Dom(base,base%2,True)
        check(use(induction['base_claim'],base,subst(table.source,base),base_dom,table_name)==value,'wrong actual base')
    claim=Claim(table_name,table.source,result_domain or table.domain,value,table.document,True)
    CLAIMS[table_name]=claim
    MEX[table_name]={'document':table.document,'domain':str(claim.domain),'value':value,'induction':induction,'contexts':contexts}
    print('MEX',table_name,value,'domain',str(claim.domain),'contexts',len(contexts))

def consequence(key,document,p,label,claim,param,dom):
    target=subst(CLAIMS[claim].shape,param)
    log_edge(key,document,P(p),label,target,dom)
    v=use(claim,param,target,dom,key)
    CONSEQUENCES[key]={'source':fmt(P(p)),'excluded_value':v,'target_claim':claim,'domain':str(dom)}

def fixed_conjugate(key,document,left,right,old_claim,param,new_name=None,value=None):
    p=P(left); q=P(right); w=word_fixed(p); z=word_fixed(q)
    check(conjugate_word(w)==z,'conjugacy mismatch',key,w,z,conjugate_word(w))
    v=use(old_claim,param,q,Dom(0,0,True),key)
    if value is not None: check(v==value,'wrong conjugate value',key)
    CONJUGATES[key]={'document':document,'source':fmt(p),'word':w,'conjugate':fmt(q),'conjugate_word':z,'old_contract':old_claim,'value':v,'new_application':new_name is not None}
    if new_name:
        CLAIMS[new_name]=Claim(new_name,p,Dom(0,0,True),v,document,True)
    print('CONJUGATE',key,fmt(p),fmt(q),'value',v,'new',new_name is not None)

def out_table(t):
    return {'source':fmt(t.source),'domain':str(t.domain),'document':t.document,'raw_operations':t.raw,'distinct_rows':len(t.rows),'rows':[{'operations':list(r['labels']),'child':fmt(r['child'])} for r in t.rows],'profiles':t.profiles,'pair_checks':t.pair_records,'counts':dict(zip(['raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words'],t.declared))}

parser=argparse.ArgumentParser()
parser.add_argument('--repo',required=True)
parser.add_argument('--proof-dir',required=True)
parser.add_argument('--output-dir',required=True)
args=parser.parse_args()
output=Path(args.output_dir); output.mkdir(parents=True,exist_ok=True)
check(not (output/'verification.json').exists(),'refuse to overwrite verification record')
PROOF_TEXT={}; PROOF_HASHES={}; EXPECTED_SOURCES={}
for name,expected in EXPECTED.items():
    data=(Path(args.proof_dir)/name).read_bytes(); actual=digest(data)
    check(actual==expected,'STOP frozen mathematical input mismatch',name,expected,actual)
    PROOF_HASHES[name]=actual
    text=data.decode(); PROOF_TEXT[name]=text
    for source,h in re.findall(r'\|\s*`?([A-Za-z0-9_]+\.(?:md|py))`?\s*\|\s*`?([a-f0-9]{64})`?\s*\|',text):
        check(source not in EXPECTED_SOURCES or EXPECTED_SOURCES[source]==h,'conflicting old source hashes',source)
        EXPECTED_SOURCES[source]=h
SOURCES={}; SOURCE_IDENTITIES={}
for name,expected in sorted(EXPECTED_SOURCES.items()):
    argv=['git','-C',args.repo,'show',PIN+':research/'+name]
    result=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
    actual=digest(result.stdout)
    check(result.returncode==0 and actual==expected,'STOP pinned source mismatch',name,expected,actual,result.returncode,result.stderr.decode())
    SOURCES[name]=result.stdout.decode()
    SOURCE_IDENTITIES[name]={'pin':PIN,'path':'research/'+name,'sha256':actual,'argv':argv,'exit_code':result.returncode}
tree=ast.parse(SOURCES['crim4_family_automaton_check.py'])
TRANS=None; ACCEPT=None
for node in tree.body:
    if isinstance(node,ast.Assign):
        names=[n.id for n in node.targets if isinstance(n,ast.Name)]
        if 'TRANSITIONS' in names: TRANS=ast.literal_eval(node.value)
        if 'ACCEPTING' in names:
            check(isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='frozenset' and len(node.value.args)==1,'unexpected accepting literal syntax')
            ACCEPT=frozenset(ast.literal_eval(node.value.args[0]))
check(len(TRANS)==17 and all(len(r)==2 and all(isinstance(s,int) and 0<=s<17 for s in r) for r in TRANS),'bad literal transition dimensions')
check(ACCEPT=={0,1,2,4,10,14,16},'accepting-set mismatch')
def delta(q,word):
    for ch in word:
        check(ch in 'EN','invalid alphabet',word)
        q=TRANS[q][0 if ch=='E' else 1]
    return q

TABLES={}; CLAIMS={}; CONTRACTS={}; USES=[]; EDGES={}; MEX={}; DEPENDENCIES=set(); CONSEQUENCES={}; CONJUGATES={}
print('IDENTITY','pin',PIN,'frozen_proofs',len(PROOF_HASHES),'pinned_sources',len(SOURCE_IDENTITIES))

# Complete one-layer sources, each explicitly named in the frozen mathematics.
build_table('L',SHORT,'1 0 0 0 0 1 x',ODD,'## 2. Complete odd induction','### L4_odd',(10,6,15,0,5,1))
build_table('K',SHORT,'1 0 1 0 0 1 x',ODD,'## 3. Complete direct mex','### K_odd',(11,8,28,0,7,1))
build_table('Jterminal2',D3,'1 0 0 0 0 1 x 2',ODD,'## 2. Complete terminal-two table','## 3. Literal word identities',(12,8,28,0,8,0))
build_table('CandidateD3',D3,'1 0 0 0 0 1 x 1 1',ODD,'## 4. Exact obstruction','## 4. Exact obstruction',(14,10,45,0,10,0))
build_table('Zcentral',CENTRAL,'1 0 1 0 0 0 x 0 0',EVEN2,'## 2. The terminal-double-zero','## 2. The terminal-double-zero',(12,6,15,0,6,0))
build_table('E2',CENTRAL,'1 0 1 0 0 0 2',Dom(0,0,True),'## 3. The actual E2','',(10,6,0,15,0,6))
build_table('Tcentral',CENTRAL,'1 0 1 0 0 0 x 0 1',EVEN2,'## 5. The complete T table','## 5. The complete T table',(13,8,28,0,8,0))
build_table('Neven',EVEN,'1 0 1 0 x',EVEN4,'## 2. The short N family','### N_even',(8,6,15,0,5,1))
build_table('Teven',EVEN,'1 0 1 0 x 0 0',EVEN4,'## 3. The terminal-zero T','### T_even',(10,6,15,0,6,0))
build_table('Peven',EVEN,'1 0 1 0 x 0 1',EVEN4,'## 4. Complete P mex','### P_even',(11,8,28,0,8,0))
build_table('T1',TERMINAL,'1 0 1 0 0 1 x 0 0',ODD,'## 2. The actual terminal-decrement','### T1_odd',(13,8,28,0,8,0))
build_table('J0',TERMINAL,'1 0 0 1 x 0',ODD,'## 3. The two-zero-gap','### J0_odd',(9,6,15,0,6,0))
build_table('J4',TERMINAL,'1 0 0 0 0 1 x 0',ODD,'## 4. The four-zero-gap','### J4_odd',(11,6,15,0,6,0))
build_table('Cmain',MAIN,'1 0 1 0 0 1 x 0 1',ODD,'## 2. Complete C table','## 3. Whole-domain P/N',(14,10,45,0,10,0))

FOUR='CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'; S2='CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md'; U1='CRIM4_Q_D4_U1_OBSTRUCTION.md'
old('L1',U1,'Section 2 actual base table','F4(1)=(1,0,0,0,0,1,1) | (1,1,5) | 1','1 0 0 0 0 1 1',Dom(0,0,True),1)
old('ShortE','CRIM4_Q_D4_U2_OBSTRUCTION.md','Section 2 (3)','G(E(c))=2\\ (c\\text{ odd})','1 0 0 0 1 x',Dom(1,1),2)
hook_anchor='Hooks (1,0^k,c), k>=0,c>=1, have value 3 when k+c is even and 0 when k+c is odd.'
old('Hook5odd',FOUR,'Part III Inputs',hook_anchor,'1 0 0 0 0 0 x',Dom(1,1),3,{'k':5,'t':'x','5+x_even':True})
old('Hook4even',FOUR,'Part III Inputs',hook_anchor,'1 0 0 0 0 x',EVEN2,3,{'k':4,'t':'x','4+x_even':True})
old('OldH',FOUR,'Part II Section 2 (2.2)','G(H_c)=1\\ (c\\text{ odd})','1 0 0 1 x',Dom(1,1),1)
old('RowLodd','CRIM4_Q_D4_CGAP_OBSTRUCTION.md','Section 3 (6)','G(L_d)=2\\quad(d\\ge1\\text{ odd})','1 1 0 0 0 x',Dom(1,1),2)
old('Qstar','CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md','Section 2 (3)','G(A_1)=G(Q_*)=2','1 0 1 0 0',Dom(0,0,True),2)
old('BareTwo',S2,'Section 2.4 first paragraph','For odd c>=3, the bare position $(c,2)$ has SG 2','x 2',ODD,2)
old('EvenA','CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md','Section 3 (3)','G(A_c)=1\\quad(c\\ge2\\text{ even})','1 0 0 0 0 x 2',EVEN2,1)
old('R3',U1,'Section 3 (2)','G(R_3(c))=2\\ (c\\text{ even})','1 0 0 0 x 0',EVEN2,2)
old('BareF','CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md','Theorem 4','d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd}','x 0 1',EVEN4,2,{'q':0,'k':1,'d':'x','x+1_odd':True})
old('CF',FOUR,'Part I Section 7','Hence both restricted C-prefix F families are SG 2 for every q>=0.','1 1 0 0 x 0 1',EVEN4,2,{'prefix':'(1,1,0,0)','q':0,'k':1})
old('CF2','CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md','Section 3.6','### 3.6 The K base: $(1,1,0,0,2,0,1)$','1 1 0 0 2 0 1',Dom(0,0,True),2)
old('Eeven','CRIM4_Q_O_EVEN_GAP_REPLY.md','Section 2.1 (3)','Let `E_c=(1,0,1,0,0,0,c)`.','1 0 1 0 0 0 x',EVEN4,2)
old('Seven','CRIM4_Q_O_M67_EVEN_REPLY.md','Section 2 (2)','G(S_c)=1\\quad(c\\ge4\\text{ even})','2 0 0 0 x 0 0',EVEN4,1)
old('S2fixed','CRIM4_Q_O_D8_THREE_ZERO_REPLY.md','Section 2 fixed S2 conjugate','| S2 | (2,0,0,0,2,0,0)','2 0 0 0 2 0 0',Dom(0,0,True),1)
old('Leven','CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md','Section 2 (2)','G(R_c)=2,\\qquad G(L_c)=1\\qquad(c\\ge2\\text{ even})','1 1 0 0 0 x',EVEN2,1)
old('Drow',FOUR,'Part I Section 2','G(2,0,c)=1 for odd c, and 2 for even c>=2.','2 0 x',EVEN2,2)
old('TwoTerminal','CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md','Section 3.1','### 3.1 G(2,c,2)=2 for even c>=2','2 x 2',EVEN2,2)
old('RowPairodd',FOUR,'Part I Section 6','G(N_c)=2 for odd c and 1 for even c, by induction.','1 1 0 x',Dom(1,1),2)
old('RowPaireven',FOUR,'Part I Section 6','G(N_c)=2 for odd c and 1 for even c, by induction.','1 1 0 x',EVEN2,1)
old('Rect1',FOUR,'Part III Section 2 after (2.2)','with values 0,0,1,0, so G(A_c)=2.','1 0 x 0',EVEN2,2)
old('OddGapRect','CRIM4_Q_LEFT_ZERO_C_REPLY.md','Section 2 (3)','T_d=(1,0,1,0,d,0)\\qquad(d\\ge3\\text{ odd})','1 0 1 0 x 0',ODD,2)
old('S2F',S2,'Section 3 (3.1)','G(\\widehat{F_{c,1}(q)})=2','1 1 x 0 1',EVEN4,2,{'prefix':'(1,1)','q':0,'k':1})
old('S2one',S2,'Section 3 terminal-decrement witness preceding q=0 base','$\\widehat{(d,1^q,0^{k+1})}$ of value 1 by the all-P suffix lift','1 1 x 0 0',EVEN4,1,{'prefix':'(1,1)','q':0,'k':1,'d':'x'})
old('OldR','CRIM4_Q_O_M12_RIGHT_SUPPORT.md','Section 2 (4)','G(2,0,0,1,d,0,0)=1\\quad(d\\ge3\\text{ odd})','2 0 0 1 x 0 0',ODD,1)
old('OddL',S2,'Section 2.1 (2.1)','G(L_c)&3&1','1 x 0',Dom(1,1),3)
old('Rect2',FOUR,'Part III Section 2 (2.3)','G(B_c)=3\\ (c\\text{ odd}),\\qquad G(B_c)=1\\ (c\\text{ even})','1 0 0 x 0',EVEN2,1)
old('Rect4',U1,'Section 3 (3)','G(R_4(c))=1\\ (c\\text{ even})','1 0 0 0 0 x 0',EVEN2,1)
old('O1','CRIM4_Q_D4_O_TWO_REDUCTION.md','Section 5 (4)','G(O_1)=2','1 1 1 0 0 1 1 1 1',Dom(0,0,True),2)

# Every exact positive assertion below follows from a complete table certificate.
prove('L',1,[(ODD,[ZERO,exact('Hook5odd'),ih('D7','x-2','short:Lcentral'),exact('ShortE'),exact('Hook4even','x+1'),ZERO])],Dom(1,1),{'origin':1,'step_lo':3,'base_claim':'L1'})
prove('K',2,[(ODD,[exact('OldH'),exact('L'),reply('M12','RowLodd','x','short:KD6'),ZERO,ZERO,ZERO,ZERO,reply('drop','Qstar',0,'short:Kdrop')])])
consequence('short:Hdrop',SHORT,'1 0 1 0 0 1 x 1','drop','K','x',ODD)
consequence('short:Jmerge',SHORT,'1 0 1 0 0 1 x 1','M78','K','x+1',EVEN2)
log_edge('short:A-drop',SHORT,P('1 0 1 0 0 1 x 1 1'),'drop',P('1 0 1 0 0 1 x 1'),ODD)
log_edge('short:A-M78',SHORT,P('1 0 1 0 0 1 x 1 1'),'M78',P('1 0 1 0 0 1 x+1 1'),ODD)
log_edge('short:C-M78',SHORT,P('1 0 1 0 0 1 x 0 1'),'M78',P('1 0 1 0 0 1 x 1'),ODD)
log_edge('short:C-M89',SHORT,P('1 0 1 0 0 1 x 0 1'),'M89',P('1 0 1 0 0 1 x 1'),ODD)

prove('Jterminal2',2,[(ODD,[reply('D1','BareTwo','x','d3:J-D1'),ZERO,ZERO,ZERO,ZERO,exact('EvenA','x+1'),reply('M12','ShortE','x+2','d3:J-M78'),reply('M12','ShortE','x','d3:J-drop')])])
log_edge('d3:A-D3',D3,P('1 0 1 0 0 1 x 1 1'),'D3',P('1 0 0 0 0 1 x 1 1'),ODD)
consequence('d3:C-M89',D3,'1 0 0 0 0 1 x 1 1','M89','Jterminal2','x',ODD)

base2=Dom(2,0,True)
prove('Zcentral',1,[(base2,[ZERO,ZERO,ZERO,reply('M12','S2fixed',0,'central:Z-M12'),ZERO,ZERO]),(EVEN4,[ZERO,ZERO,ZERO,reply('M12','Seven','x','central:Z-M12'),ZERO,ZERO])])
prove('E2',2,[(Dom(0,0,True),[ZERO,ZERO,reply('M12','RowLodd',1,'central:E2-D7'),exact('Leven',2),ZERO,ZERO])])
fixed_conjugate('central:H1',CENTRAL,'1 0 0 0 0 0 2 0','2 0 6','Drow',6,'H1',2)
fixed_conjugate('central:H2',CENTRAL,'1 0 1 0 0 0 1 0','2 4 2','TwoTerminal',4,'H2',2)
prove('Tcentral',2,[
 (base2,[reply('drop','R3','x','central:T-D1'),reply('drop','H1',0,'central:T-D3-base'),reply('drop','H2',0,'central:T-D7-base'),exact('Zcentral'),reply('M23','CF2',0,'central:T-M12'),reply('M12','CF2',0,'central:T-M34'),reply('drop','E2',0,'central:T-M78'),ZERO]),
 (EVEN4,[reply('drop','R3','x','central:T-D1'),reply('D1','BareF','x','central:T-D3-step'),ih('D7','x-2','central:T-D7-step'),exact('Zcentral'),reply('M23','CF','x','central:T-M12'),reply('M12','CF','x','central:T-M34'),reply('drop','Eeven','x','central:T-M78'),ZERO])],induction={'origin':2,'step_lo':4,'base':'entire T table at the actual c=2'})
log_edge('central:C-D6',CENTRAL,P('1 0 1 0 0 1 x 0 1'),'D6',P('1 0 1 0 0 0 x 0 1'),ODD)
log_edge('central:C-D7',CENTRAL,P('1 0 1 0 0 1 x 0 1'),'D7',P('1 0 1 0 0 1 x-1 0 1'),ODD)
consequence('central:reply-D7',CENTRAL,'1 0 1 0 0 0 x 0 1','D7','Tcentral','x-1',ODD)
consequence('central:reply-D6',CENTRAL,'1 0 1 0 0 1 x-1 0 1','D6','Tcentral','x-1',ODD)

prove('Neven',2,[(EVEN4,[ZERO,ZERO,reply('M12','RowPairodd','x-1','even:N-D5'),exact('RowPaireven'),ZERO,ZERO])])
prove('Teven',1,[(EVEN4,[ZERO,ZERO,ZERO,reply('M23','S2one','x','even:T-M12'),ZERO,ZERO])])
prove('Peven',2,[(EVEN4,[reply('drop','Rect1','x','even:P-D1'),reply('drop','R3','x','even:P-D3'),reply('drop','OddGapRect','x-1','even:P-D5'),exact('Teven'),reply('M23','S2F','x','even:P-M12'),reply('M12','S2F','x','even:P-M34'),reply('drop','Neven','x','even:P-M56'),ZERO])])
consequence('even:G-M56',EVEN,'1 0 1 0 1 x 0 1','M56','Peven','x+1',ODD)

prove('T1',1,[(ODD,[ZERO,ZERO,ZERO,ZERO,reply('M12','OldR','x','terminal:T1-M12'),ZERO,ZERO,ZERO])])
prove('J0',2,[(ODD,[exact('OddL'),ZERO,ZERO,ZERO,exact('Rect2','x+1'),exact('OldH')])])
prove('J4',2,[(ODD,[exact('OddL'),ZERO,ZERO,ZERO,exact('Rect4','x+1'),exact('L')])])
log_edge('terminal:C-D9',TERMINAL,P('1 0 1 0 0 1 x 0 1'),'D9',P('1 0 1 0 0 1 x 0 0'),ODD)
consequence('terminal:drop-J0',TERMINAL,'1 0 0 1 x 0 1','drop','J0','x',ODD)
consequence('terminal:drop-J4',TERMINAL,'1 0 0 0 0 1 x 0 1','drop','J4','x',ODD)

prove('Cmain',2,[(ODD,[reply('drop','J0','x','main:C-D1'),reply('drop','J4','x','main:C-D3'),reply('D7','Tcentral','x-1','main:C-D6'),reply('D6','Tcentral','x-1','main:C-D7'),exact('T1'),reply('M56','CF','x+1','main:C-M12'),reply('M56','Peven','x+1','main:C-M34'),reply('M12','CF','x+1','main:C-M67'),reply('drop','K','x','main:C-M78'),ZERO])])
log_edge('main:O-D2',MAIN,P('1 1 1 0 0 1 x 1 1'),'D2',P('1 0 1 0 0 1 x 1 1'),ODD)
consequence('main:A-D8',MAIN,'1 0 1 0 0 1 x 1 1','D8','Cmain','x',ODD)
log_edge('main:B-D7',MAIN,P('1 1 1 0 0 1 x-1 1 1'),'D7',P('1 1 1 0 0 1 x-2 1 1'),ODD)

# Accepted fixed inputs remain separate from the two new conjugate applications.
old('Rstar5',S2,'Section 2.2 (2.2)','G(R^*_c)=1\\ (c\\text{ odd})','1 1 x',Dom(1,1),1)
old('ThreeZeroTerminalOne',FOUR,'Part I Section 4.1','1 gives (3,0,c,0) of SG 1: all nonterminal-N deletions give protected P words','3 0 x 0',EVEN2,1)
fixed_conjugate('old:L1',SHORT,'1 0 0 0 0 1 1','1 1 5','Rstar5',5,value=1)
fixed_conjugate('old:Qstar',SHORT,'1 0 1 0 0','3 2','BareTwo',3,value=2)
fixed_conjugate('old:S2',CENTRAL,'2 0 0 0 2 0 0','3 0 4 0','ThreeZeroTerminalOne',4,value=1)
o1=P('1 1 1 0 0 1 1 1 1'); o1c=P('1 1 1 1 3 1 1')
check(conjugate_word(word_fixed(o1))==word_fixed(o1c),'accepted O1 literal conjugacy')
CONJUGATES['old:O1']={'document':MAIN,'source':fmt(o1),'word':word_fixed(o1),'conjugate':fmt(o1c),'conjugate_word':word_fixed(o1c),'value':2,'new_application':False,'source_contract':'CRIM4_Q_D4_O_TWO_REDUCTION.md Sections 5-6'}

# Source-bound scope, direct companion hash bindings, and exact quantifiers.
qtext=SOURCES['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md']; q35=section(qtext,'### 35.3 ')
frontier_tables=markdown_tables(q35)
check(len(frontier_tables)==1,'old frontier table selector')
old_frontier={cells[0]:P(cells[1]) for cells in frontier_tables[0][1]}
check(old_frontier=={'D2':P('1 0 1 0 0 1 x 1 1'),'M89':P('1 1 1 0 0 1 x 2')},'old frontier tuple mismatch',old_frontier)
check('13/18 closed for odd d>=5' in q35 and 'D3,D4,D5,M23,M45 open' in q35 and '12/18' in q35 and 'original D7 is also open' in q35,'parent scope anchor')
maintext=PROOF_TEXT[MAIN]
for dep in (SHORT,CENTRAL,EVEN,TERMINAL):
    check(dep in maintext and EXPECTED[dep] in maintext,'unbound direct dependency',dep)
check(EXPECTED[SHORT] in PROOF_TEXT[TERMINAL],'unbound J4 companion')
check('not an input to this' in maintext,'independent D3 obstruction scope missing')
oldO=SOURCES['CRIM4_Q_D4_O_TWO_REDUCTION.md']
check('G(O_1)=2' in oldO and 'O_{d-2}' in oldO,'old actual base or edge absent')
old_pointwise='G(O_d)=2\\iff G(C_d)\\ne2,\\quad G(1,0,1,0,0,1,d,1,1)\\ne2,\\quad G(1,1,1,0,0,1,d,2)\\ne2.'
check(compact(old_pointwise) in compact(q35),'old pointwise equivalence differs')
# The fixed input contains a complete O table with actual zero/one witnesses.
old_o_table=markdown_tables(section(oldO,'## 2. Complete one-step O table'))[0][1]
old_o_map={ops(cells[0]):cells for cells in old_o_table}
check(len(old_o_map)==14 and 'P, value 0' in old_o_map[('drop',)][3] and 'Exactly 1' in old_o_map[('D9',)][3],'inherited O mex witnesses')
check('(1,1,1,0,0,1,d,1)' in old_o_map[('drop',)][1] and '(1,1,1,0,0,1,d,1,0)' in old_o_map[('D9',)][1],'inherited O witness tuples')
# Exact sets reproduce Q35's inherited frontier, then remove exactly D2.
scope={'old_noncentral_obligations':['D2','M89'],'new_closed':['D2'],'remaining_noncentral':['M89'],
       'pointwise_conditions':['G(1,1,1,0,0,1,d-1,1,1) != 2','G(1,1,1,0,0,1,d,2) != 2'],
       'actual_d3_central_target':fmt(subst(P('1 1 1 0 0 1 x-2 1 1'),3)),
       'global_equivalence_is_conditional':True,'O_d_for_d_ge_3_proved':False,
       'parent_odd_d_ge_5':{'closed':13,'total':18,'open':['D3','D4','D5','M23','M45']},
       'parent_d3':{'closed':12,'total':18,'open':['D3','D4','D5','D7','M23','M45']},
       'navigation_state':'not inspected or modified; this is mathematics against pinned source contracts'}
check(P(scope['actual_d3_central_target'])==o1,'central d3 base mismatch')

# Graph checking is a finite proof-dependency check, not recursion on games.
nodes=set(MEX)|{k for k,c in CLAIMS.items() if c.new}
pending=set(nodes); ordered=[]
while pending:
    ready=sorted(n for n in pending if all(dep not in pending for consumer,dep in DEPENDENCIES if consumer==n))
    check(ready,'cyclic new proof dependencies',sorted(pending),sorted(DEPENDENCIES))
    ordered.extend(ready); pending.difference_update(ready)
check(('J4','L') in DEPENDENCIES,'J4 dependency missing')
check(not any(a=='Jterminal2' or b=='Jterminal2' for a,b in DEPENDENCIES if a=='Cmain'),'D3 obstruction improperly enters main proof')
per_document={}
for doc in EXPECTED:
    ts=[t for t in TABLES.values() if t.document==doc]
    counts={k:sum(out_table(t)['counts'][k] for t in ts) for k in ['raw_operations','rows','affine_pairs','fixed_pairs','EE_profiles','fixed_words']}
    counts.update({'complete_tables':len(ts),'complete_mex_proofs':sum(m['document']==doc for m in MEX.values()),'literal_edges':sum(e['document']==doc for e in EDGES.values()),'new_fixed_conjugate_applications':sum(c['document']==doc and c['new_application'] for c in CONJUGATES.values()),'old_fixed_conjugates_audited':sum(c['document']==doc and not c['new_application'] for c in CONJUGATES.values())})
    per_document[doc]=counts
totals={k:sum(c[k] for c in per_document.values()) for k in next(iter(per_document.values()))}
check(totals['complete_tables']==14 and totals['complete_mex_proofs']==13,'wrong theorem accounting',totals)
result={'pin':PIN,'proof_hashes':PROOF_HASHES,'pinned_sources':SOURCE_IDENTITIES,
        'literal_DFA':{'transitions':TRANS,'accepting':sorted(ACCEPT)},'tables':{n:out_table(t) for n,t in TABLES.items()},
        'old_positive_contracts':CONTRACTS,'contract_uses':USES,'mex_certificates':MEX,'literal_edges':EDGES,
        'consequences':CONSEQUENCES,'fixed_conjugates':CONJUGATES,'new_dependencies':sorted([list(x) for x in DEPENDENCIES]),
        'topological_order':ordered,'counts_by_document':per_document,'totals':totals,'scope':scope,
        'negative_scope':['no SG evaluation','no game tree','no parameter sweep','no old executable or certificate run','no CI','no repository mutation'],
        'mathematical_checks_completed':True,'automatic_verdict':'mechanical checks completed; independent written severity verdict is separate'}
(output/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('TOTALS',json.dumps(totals,sort_keys=True))
print('DEPENDENCY_ORDER',','.join(ordered))
print('SCOPE',json.dumps(scope,sort_keys=True))
print('VERIFICATION_JSON_SHA256',digest((output/'verification.json').read_bytes()))

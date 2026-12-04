#!/usr/bin/env python3
"""Independent R54 (2,0,2) fixed-core and named full-column checks."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations,product
import hashlib,importlib.util,json
from pathlib import Path

BASE=Path('audit/narayanan01/round54/issue_review')
P=BASE/'independent_issue_controls.py'
assert hashlib.sha256(P.read_bytes()).hexdigest()=='18bb190586789afb9d209749fb40e2a2d96b714b24f9f162d99011359e76c4e3'
sp=importlib.util.spec_from_file_location('r54_review_ops',P);op=importlib.util.module_from_spec(sp);sp.loader.exec_module(op)
CORE=set(range(12))
CE={op.edge(*p) for p in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)]}


def matchings(V,m):
    V=tuple(sorted(V))
    if m==0:yield ();return
    if len(V)<2*m:return
    u=V[0]
    if len(V)>2*m:yield from matchings(V[1:],m)
    for v in V[1:]:
        if op.edge(u,v) in CE:
            for R in matchings([w for w in V[1:] if w!=v],m-1):yield (op.edge(u,v),)+R


def collisions(v,M):
    return tuple(p for p in M if op.induced_cycle(CE,{v}|{x for q in M if q!=p for x in q}))


def choose_q(v,M,C):
    d=sum(op.edge(v,x) in CE for p in M for x in p)
    typ=lambda p:sum(op.edge(v,x) in CE for x in p)
    if d in (2,4):q=min(p for p in M if typ(p)==1)
    elif len(M)>=4:q=min(p for p in M if typ(p)==0)
    else:q=min(p for p in M if p not in C)
    assert q not in C
    return q


def finite_core():
    triangles=[b for b in combinations(range(12),3) if all(op.edge(*e) in CE for e in combinations(b,2))]
    assert triangles==[(0,6,8),(0,6,10),(0,10,11),(4,5,7),(4,7,9),(5,6,8),(5,7,8)]
    exclusive=[];claws=[]
    for B in triangles:
        sets=[sorted(x for x in CORE-set(B) if {b for b in B if op.edge(x,b) in CE}=={v}) for v in B]
        for a in product(*sets):
            if len(set(a))<3:continue
            common=[v for v in CORE-set(B)-set(a) if all(op.edge(v,x) in CE for x in a) and all(op.edge(v,b) not in CE for b in B)]
            independent=not any(op.edge(*p) in CE for p in combinations(a,2))
            if common and independent:claws.append({'B':B,'A':a,'roots':common})
        exclusive.append({'B':B,'exclusive_neighbor_sets':sets})
    expected=[[[1,11],[],[7]],[[1],[5],[9]],[[1,8],[9],[5]],[[3],[6,11],[]],[[3],[8],[10]],[[4,11],[10],[]],[[11],[9],[0]]]
    assert [x['exclusive_neighbor_sets'] for x in exclusive]==expected and claws==[]
    histogram=Counter();cases=[];total_checked=0
    for v in range(12):
        for m in range(3,6):
            for M in matchings(CORE-{v},m):
                total_checked+=1
                C=collisions(v,M)
                if not C:continue
                d=sum(op.edge(v,x) in CE for p in M for x in p);c=len(C)
                types=sorted(sum(op.edge(v,x) in CE for x in p) for p in M)
                assert d in (2,3,4)
                if d==2:assert c<=2 and types==[0]*(m-2)+[1,1]
                elif d==3:assert c<=(2 if m==3 else 3) and types==[0]*(m-3)+[1,1,1]
                else:assert c==1 and types==[0]*(m-3)+[1,1,2]
                q=choose_q(v,M,C);typ=sum(op.edge(v,x) in CE for x in q)
                # Four literal directed output tours, with ordinary labels 100,101.
                invalid=[]
                for p in [q,q[::-1]]:
                    R=(100,101)+p
                    for RR in [R,R[::-1]]:
                        seen=lambda x:x in (100,101) or op.edge(v,x) in CE
                        invalid.append(sum(not(seen(RR[(i+2)%4]) and seen(RR[(i+3)%4])) for i in range(4)))
                assert invalid==[2 if typ==1 else 3]*4
                assert c<=(2 if typ==1 else 3)
                histogram[(m,d,c,typ)]+=1
                cases.append({'v':v,'M':M,'d':d,'C':C,'q':q,'q_type':typ,'invalid_blocks_per_exit':invalid})
    return {'triangles_and_exact_exclusive_sets':exclusive,'three_pool_claws':claws,
            'all_core_matchings_tested':total_checked,'pool_rows':len(cases),
            'histogram':[{'m':k[0],'d':k[1],'c':k[2],'q_type':k[3],'count':v} for k,v in sorted(histogram.items())],
            'all_pool_rows_and_q_choices':cases}


class Engine:
    def __init__(self,e):
        self.e=e;self.O=tuple(range(100,100+e-3));self.SAT=tuple(tuple(range(1000+5*i,1005+5*i)) for i in range(4))
        self.V=CORE|set(self.O)|{x for c in self.SAT for x in c};self.F=set(CE)
        for a,b in combinations(sorted(CORE|set(self.O)),2):
            if a in self.O or b in self.O:self.F.add(op.edge(a,b))
        for c in self.SAT:op.add_cycle(self.F,c);self.F.add(op.edge(0,c[0]))
    def source(self,odds,E,M):return tuple(sorted(op.canon(c) for c in odds)),tuple(sorted(op.canon(c) for c in E)),tuple(sorted(op.edge(*p) for p in M))
    @lru_cache(None)
    def metrics(self,s):
        odds,E,M=s;vv=[v for c in odds+E+M for v in c];assert len(vv)==len(set(vv)) and set(vv)==self.V
        rows,K,ch=op.outputs(self.F,list(odds),list(E),list(M))
        return K,sum(rows.values(),Q(0)),ch
    @lru_cache(None)
    def forward(self,s):return op.outputs(self.F,list(s[0]),list(s[1]),list(s[2]))[0]
    @lru_cache(None)
    def ledger(self,t):
        v,odd,E,M=t;A=op.phi(E);H=S0=SK=SW=C=L=Q(0);slots=[]
        for R in E:
            w=1/(4*(len(R)-1)*A)
            for i in range(len(R)):
                p=op.edge(R[i],R[(i+1)%len(R)]);path=tuple(R[(i+j)%len(R)] for j in range(2,len(R)));c=(v,)+path
                if not op.valid_cycle(self.F,c):
                    S0+=2*w;slots.append({'length':len(R),'block':p,'legal':False,'directions':2,'raw':str(w)});continue
                for cc in [c,c[::-1]]:
                    s=self.source(list(odd)+[cc],[x for x in E if x!=R],list(M)+[p]);K,W,ch=self.metrics(s)
                    admitted=K>=1;f=w/W if admitted else Q(0);H+=f
                    if admitted:SW+=w-f
                    else:SK+=w
                    if len(R)==4:C+=f
                    else:L+=f
                    slots.append({'length':len(R),'block':p,'legal':True,'source':s,'K':str(K),'W':str(W),'raw':str(w),'normalized':str(f),'qualified':admitted,'channels':ch})
        assert H+S0+SK+SW==1
        return {'H':H,'S0':S0,'SK':SK,'SW':SW,'C':C,'L':L,'slots':slots}
    def demand(self,t):
        if not op.pool(self.F,t):return Q(0)
        U=tuple(sorted({t[0]}|{x for p in t[3] for x in p}))
        old={(0,7,8,9,10):{9:Q(1),10:Q(1)},(4,5,6,9,10):{9:Q(1),10:Q(1)},(6,7,8,9,10):{6:Q(1),8:Q(1)},(5,6,7,9,10):{7:Q(3,4),9:Q(3,4),10:Q(1,2)}}
        assert len(U)==5
        return old[U].get(t[0],Q(0)) if U in old else Q(2,5)
    @lru_cache(None)
    def loss(self,s):
        K,W,ch=self.metrics(s);assert K>=1
        total=Q(0);pools=[]
        for t,beta in self.forward(s).items():
            if op.pool(self.F,t):
                h=self.demand(t);H=self.ledger(t)['H'];rho=max(Q(0),H+h-1)/H if H else Q(0)
                total+=rho*beta/W;pools.append({'target':t,'H':str(H),'h':str(h),'rho':str(rho),'normalized':str(beta/W)})
        return total,pools


def named():
    en=Engine(28);o=en.O
    E=(1,2,3,4,o[2],6)+o[3:]
    s=en.source([(10,o[0],o[1])]+list(en.SAT),[E],[(0,8),(7,9),(5,11)])
    K,W,ch=en.metrics(s);ell,pools=en.loss(s)
    assert K==W==Q(27,16) and len(en.forward(s))==24 and ell==Q(1,6) and len(pools)==8
    assert Counter(p['rho'] for p in pools)=={'0':4,'1':4}
    exits=[t for t in en.forward(s) if t[0]==10 and set(t[3])=={(0,8),(5,11)}]
    assert len(exits)==4 and all(not op.pool(en.F,t) for t in exits)
    receivers=[]
    for t in sorted(exits):
        led=en.ledger(t);delta=Q(0);arrivals=[]
        for z in led['slots']:
            if z['length']!=4 or not z.get('qualified',False):continue
            ss=z['source'];c=next(c for c in ss[0] if len(c)==3)
            if sum(v in CORE for v in c)!=1 or any(v not in CORE for p in ss[2] for v in p):continue
            v=next(v for v in c if v in CORE);C=collisions(v,ss[2])
            if not C:continue
            q=choose_q(v,ss[2],C)
            chosen=[u for u in en.forward(ss) if u[0]==v and set(u[3])==set(ss[2])-{q}]
            if t in chosen:
                loss,pp=en.loss(ss);assert len(chosen)==4;delta+=loss/4
                arrivals.append({'source':ss,'combined_loss':str(loss),'q':q,'increment':str(loss/4)})
        assert len(arrivals)==2 and delta==Q(1,12) and led['H']+delta<=1
        shortS0=sum(Q(z['raw'])*z.get('directions',1) for z in led['slots'] if z['length']==4 and not z['legal'])
        assert shortS0==4/(12*op.phi(t[2])) and delta<=shortS0
        receivers.append({'target':t,'complete_original_ledger':led,'arrivals':arrivals,'Delta':delta,'short_S0':shortS0,'H_plus_Delta':led['H']+delta})
    return {'e':28,'n':57,'K':K,'W':W,'complete_loss':ell,'all_pool_entries':pools,'all_four_complete_receivers':receivers}


if __name__=='__main__':
    out={'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'core':finite_core(),'named_e28':named()}
    print(json.dumps(out,indent=2,default=str))

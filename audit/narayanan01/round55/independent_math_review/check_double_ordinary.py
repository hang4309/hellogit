#!/usr/bin/env python3
"""Independent, exact controls for the fixed R50+x core and R55 witness.

No author checker is imported. Directed cycles identify rotation but not
reversal. All formal inverse blocks, original K gates and COMPLETE W are
reconstructed from the literal graph. This is a diagnostic control, not
an enumeration proof for arbitrary e.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORE = frozenset(range(12))
CORE_EDGES = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
              (4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
              (5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)]
CE = frozenset(frozenset(p) for p in CORE_EDGES)

def core_edge(a,b):
    return frozenset((a,b)) in CE

def cyc(v):
    v = tuple(v)
    return min(v[i:]+v[:i] for i in range(len(v)))

def pair(a,b):
    return tuple(sorted((a,b)))

def matching(pairs):
    return tuple(sorted(pair(*p) for p in pairs))

def cycles(cs):
    return tuple(sorted(cyc(c) for c in cs))

SUPPORT_TOURS = [
    (0,1,2,3,4,5,6), (0,1,2,3,4,5,8), (0,1,2,3,4,5,11),
    (0,1,2,3,4,7,8), (0,1,2,3,4,9,10),
    (0,8,7,9,10), (4,5,6,10,9), (4,5,11,10,9),
    (5,6,10,9,7), (5,11,10,9,7), (6,8,7,9,10)]
SUPPORTS = {frozenset(t):t for t in SUPPORT_TOURS}
OLD_C7S = [0,1,3,4]
ALLOC = {}
for j,t in enumerate(SUPPORT_TOURS):
    U = frozenset(t)
    if j in OLD_C7S:
        ALLOC[U] = {v:F(2,3) for v in (1,2,3)}
    elif j == 5:
        ALLOC[U] = {9:F(1),10:F(1)}
    elif j == 6:
        ALLOC[U] = {9:F(1),10:F(1)}
    elif j == 8:
        ALLOC[U] = {7:F(3,4),9:F(3,4),10:F(1,2)}
    elif j == 10:
        ALLOC[U] = {6:F(1),8:F(1)}
    else:
        ALLOC[U] = {v:F(2,len(t)) for v in t}

def deletion(t,v):
    i=t.index(v)
    path=t[i+1:]+t[:i]
    return matching(zip(path[::2],path[1::2]))

def fixed_core_control():
    found=set()
    for n in (5,7,9,11):
        for u in combinations(range(12),n):
            U=frozenset(u)
            adj={a:[b for b in U if core_edge(a,b)] for a in U}
            if any(len(adj[a])!=2 for a in U):
                continue
            seen={u[0]}; stack=[u[0]]
            while stack:
                a=stack.pop()
                for b in adj[a]:
                    if b not in seen:
                        seen.add(b); stack.append(b)
            if len(seen)==n:
                found.add(U)
    assert found == set(SUPPORTS), (found-set(SUPPORTS),set(SUPPORTS)-found)
    shared=defaultdict(list)
    max_inc=0
    for U,t in SUPPORTS.items():
        assert all(core_edge(t[i],t[(i+1)%len(t)]) for i in range(len(t)))
        assert sum(ALLOC[U].values())==2
        for w in CORE-U:
            inc=sum(core_edge(w,v) for v in U)
            max_inc=max(max_inc,inc)
            assert inc<=3
            for v in U:
                if core_edge(v,w):
                    assert sum(core_edge(w,a) for p in deletion(t,v) for a in p)<=2
        for v,h in ALLOC[U].items():
            shared[deletion(t,v)].append((v,h))
    assert sum(map(len,shared.values()))==38
    assert max(sum(h for _,h in vals) for vals in shared.values())==1
    repeated={str(D):[(v,str(h)) for v,h in vals] for D,vals in shared.items() if len(vals)>1}
    assert len(repeated)==1
    return {"induced_odd_supports":len(found),"positive_allocations":38,
            "max_external_incidence":max_inc,"max_shared_allocation":"1",
            "repeated_positive_matching":repeated}

class Control:
    def __init__(self,e):
        self.e=e
        self.O=frozenset(range(12,13+e))
        self.main=CORE|self.O
        start=13+e
        self.sats=tuple(tuple(range(start+5*j,start+5*j+5)) for j in range(4))
        edges=set(CE)
        for a in self.O:
            for b in self.main-{a}:
                edges.add(frozenset((a,b)))
        for c in self.sats:
            edges.update(frozenset((c[i],c[(i+1)%5])) for i in range(5))
            edges.add(frozenset((0,c[0])))
        self.edges=frozenset(edges)

    def edge(self,a,b):
        return frozenset((a,b)) in self.edges

    def legal_cycle(self,c):
        return len(c)==len(set(c)) and all(self.edge(c[i],c[(i+1)%len(c)]) for i in range(len(c)))

    def target(self,v,M,E):
        return (v,matching(M),cycles(E))

    def row(self,Q,M,E):
        return (cyc(Q),matching(M),cycles(E))

    @lru_cache(None)
    def outputs(self,s):
        Q,M,E=s
        out=set()
        for i,v in enumerate(Q):
            path=Q[i+1:]+Q[:i]
            for p in M:
                for ab in (p,p[::-1]):
                    R=path+ab
                    if not self.legal_cycle(R):
                        continue
                    remain=tuple(q for q in M if q!=p)
                    out.add(self.target(v,remain,E+(R,)))
                    out.add(self.target(v,remain,E+(R[::-1],)))
        return frozenset(out)

    @lru_cache(None)
    def data(self,s):
        Q,M,E=s
        phi=sum((F(len(R),2*(len(R)-1)) for R in E),F())
        m=len(M)
        K=W=F()
        mainD=None
        for j,C in enumerate((Q,)+self.sats):
            L=len(C); A=phi+F(L+1,2*L)
            r=sum(not self.edge(v,a) for v in C for p in M for a in p)
            J=0; deg=0
            for i,v in enumerate(C):
                x,y=C[i-1],C[(i+1)%L]
                for a,b in M:
                    J+=int(not self.edge(x,a) and not self.edge(y,b))
                    J+=int(not self.edge(x,b) and not self.edge(y,a))
                    deg+=2*int(self.edge(x,a) and self.edge(y,b))
                    deg+=2*int(self.edge(x,b) and self.edge(y,a))
            assert deg==4*L*m-4*r+2*J
            K+=max(F(),F(m)-F(r,L))/A
            W+=F(deg,4*L)/A
            if j==0:
                mainD=(r,J,deg,A)
            else:
                assert deg==0 and max(F(),F(m)-F(r,L))==0
        r,J,deg,A=mainD
        assert len(self.outputs(s))==deg
        return (K,W,F(1,4*len(Q))/A,r,J,deg)

    def inverse_slots(self,t):
        v,D,E=t
        seen=set()
        for R in E:
            raw=F(1,4*(len(R)-1))/sum((F(len(C),2*(len(C)-1)) for C in E),F())
            for i in range(len(R)):
                rotated=R[i:]+R[:i]
                p=rotated[:2]; path=rotated[2:]
                Q=(v,)+path
                for direction in (Q,Q[::-1]):
                    s=self.row(direction,D+(pair(*p),),tuple(C for C in E if C!=R))
                    identity=(R,s)
                    assert identity not in seen
                    seen.add(identity)
                    legal=self.legal_cycle(direction)
                    if legal:
                        assert t in self.outputs(s)
                    yield len(R),raw,s,legal

    def ledger(self,t):
        H=S0=SK=SW=F(); counts=Counter(); channels=defaultdict(lambda:dict(H=F(),S0=F(),SK=F(),SW=F(),legal=0,qualified=0))
        actual_rows=set()
        for size,w,s,legal in self.inverse_slots(t):
            c=channels[size]
            if not legal:
                S0+=w;c['S0']+=w;counts[(size,'illegal')]+=1;continue
            assert s not in actual_rows
            actual_rows.add(s);c['legal']+=1
            K,W,beta,*_=self.data(s)
            assert beta==w
            if K<1:
                SK+=w;c['SK']+=w;counts[(size,'rejected')]+=1;continue
            assert W>=K>=1
            f=w/W
            H+=f;SW+=w-f;c['H']+=f;c['SW']+=w-f;c['qualified']+=1
            counts[(size,'qualified')]+=1
        assert H+S0+SK+SW==1
        return dict(H=H,S0=S0,SK=SK,SW=SW,counts={str(k):v for k,v in counts.items()},channels=dict(channels))

    def pool_h(self,t,ordinary_only=True):
        v,D,E=t
        U=frozenset((v,)+tuple(a for p in D for a in p))
        if U not in SUPPORTS or deletion(SUPPORTS[U],v)!=D:
            return F()
        if sorted(map(len,E))!=[4,4,self.e]:
            return F()
        if ordinary_only and any(not set(c)<=self.O for c in E if len(c)==4):
            return F()
        return ALLOC[U].get(v,F())

    def witness(self):
        e=self.e;o=lambda i:12+i
        R1=tuple(o(i) for i in range(4));R2=tuple(o(i) for i in range(4,8))
        long=(1,o(8),2,o(9),3,o(10),4,o(11),5,o(12),6,o(13),11,o(14))+tuple(o(i) for i in range(15,e+1))
        cover=(SUPPORT_TOURS[5],R1,R2,long)+self.sats
        assert len(long)==e
        assert all(self.legal_cycle(c) for c in cover)
        assert len(set(a for c in cover for a in c))==e+33==sum(map(len,cover))
        s=self.row((10,o(2),o(3)),((0,8),(7,9),(o(0),o(1))),(R2,long))
        K,W,beta,r,J,deg=self.data(s)
        assert (r,J,deg)==(2,0,28) and K==W and K>=1 and beta/W==F(1,28)
        pools=[t for t in self.outputs(s) if self.pool_h(t)]
        assert len(pools)==4 and all(self.pool_h(t)==1 for t in pools)
        pool_ledgers=[self.ledger(t) for t in pools]
        assert all(d['H']>0 for d in pool_ledgers)
        loss=4*beta/W
        exits=[t for t in self.outputs(s) if t[0]==10 and t[1]==matching(((7,9),(o(0),o(1))))]
        assert len(exits)==4 and all(self.pool_h(t,False)==0 for t in exits)
        receiver=min(exits)
        ledger=self.ledger(receiver)
        assert ledger['channels'][4]['H']==F(1,14)+F(1,4)
        assert ledger['counts'][str((4,'illegal'))]==4
        assert ledger['counts'][str((4,'rejected'))]==2
        assert ledger['counts'][str((4,'qualified'))]==10
        arrivals=[]
        for size,w,row,legal in self.inverse_slots(receiver):
            if size!=4 or not legal or self.data(row)[0]<1:
                continue
            active=[t for t in self.outputs(row) if self.pool_h(t)]
            if active:
                assert len(active)==4 and all(self.pool_h(t)==1 for t in active)
                arrivals.append(row)
        assert len(arrivals)==2
        increment=2*loss/4
        assert increment==F(1,14) and ledger['H']+increment<1
        pool=min(pools)
        long_sources=[row for size,w,row,legal in self.inverse_slots(pool) if size==e and legal and self.data(row)[0]>=1]
        assert long_sources
        sr=min(long_sources)
        good=[v for i,v in enumerate(sr[0]) if v in self.O and sr[0][i-1] in self.O and sr[0][(i+1)%len(sr[0])] in self.O]
        long_exits=[t for t in self.outputs(sr) if t[0] in good]
        assert len(long_exits)==4*len(sr[1])*len(good)
        lt=min(long_exits);ll=self.ledger(lt)
        assert ll['S0']==0 and ll['channels'][4]['H']==F(4,9)
        assert ll['channels'][4]['qualified']==16
        complete_upper_increment=F()
        changed=0
        for size,w,row,legal in self.inverse_slots(lt):
            if size!=e or not legal or self.data(row)[0]<1:
                continue
            ps=[t for t in self.outputs(row) if self.pool_h(t)]
            if not ps:
                continue
            cs=w/self.data(row)[1]
            weighted_loss_bound=cs*sum((self.pool_h(t) for t in ps),F())
            assert weighted_loss_bound<=4*len(row[1])*cs
            gs=[v for i,v in enumerate(row[0]) if v in self.O and row[0][i-1] in self.O and row[0][(i+1)%len(row[0])] in self.O]
            if lt[0] in gs:
                changed+=1
                assert len(gs)>=e-25
                complete_upper_increment+=weighted_loss_bound/(4*len(row[1])*len(gs))
        assert ll['H']+complete_upper_increment<1
        return dict(e=e,vertex_count=e+33,short_row=dict(K=K,W=W,r=r,J=J,degree=deg,f=beta/W,exact_loss=loss),
                    short_receiver=ledger,short_arrivals=len(arrivals),short_exact_increment=increment,
                    short_final=ledger['H']+increment,long_receiver=ll,
                    long_modified_inverses=changed,long_increment_upper=complete_upper_increment,
                    long_final_upper=ll['H']+complete_upper_increment)

def serial(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [serial(v) for v in x]
    return x

if __name__=='__main__':
    result={'fixed_core':fixed_core_control(),'double_ordinary_e28':Control(28).witness()}
    p=ROOT/'double_ordinary_control_results.json'
    p.write_text(json.dumps(serial(result),ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(serial(result),ensure_ascii=False,indent=2))

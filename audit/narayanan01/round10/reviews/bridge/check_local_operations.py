#!/usr/bin/env python3
"""Independent local operation reconstruction, not a graph/order enumeration.

Inputs are exactly the named carrier witnesses L=5,7,9 and threshold L=35.
The routines implement original I/S/C/P and A/B operations from definitions,
not the submitted carrier formulae. Canonical cycles only quotient rotation;
reversal remains distinct except for two-cycles.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from collections import Counter
import hashlib, json, sys, time


def canon(c):
    c = tuple(c)
    if len(c) == 2:
        return tuple(sorted(c))
    return min(c[i:]+c[:i] for i in range(len(c)))


def src(q, ev):
    return canon(q), tuple(sorted(canon(c) for c in ev))


def tgt(v, cycles):
    return v, tuple(sorted(canon(c) for c in cycles))


def D(a,b):
    return 2*a*b+a+b+3*(a==3)+3*(b==3)


class Carrier:
    def __init__(self, L):
        self.L=L
        self.Q=tuple(f'q{i}' for i in range(L))
        self.X=('a','b','c','d','f','g')
        self.V=self.Q+self.X
        self.edges={frozenset((self.Q[i],self.Q[(i+1)%L])) for i in range(L)}
        self.edges.update(frozenset(e) for e in [('a','b'),('c','d'),('f','g')])
        self.edges.update(frozenset((q,x)) for q in self.Q for x in self.X
                          if (q,x)!=('q0','a'))
        self.R=('a','b')+self.Q[1:]

    def adj(self,x,y):
        return x!=y and frozenset((x,y)) in self.edges

    def cycle_ok(self,c):
        return len(c)==len(set(c)) and all(self.adj(c[i-1],c[i]) for i in range(len(c)))

    def source_ok(self,s):
        q,ev=s
        parts=(q,)+ev
        return (sorted(x for c in parts for x in c)==sorted(self.V)
                and len(q)%2==1 and len(q)>=3
                and all(len(c)%2==0 for c in ev)
                and all(self.cycle_ok(c) for c in parts))

    @lru_cache(None)
    def old_outputs(self,s):
        q,ev=s; ell=len(q)
        pairs=[c for c in ev if len(c)==2]
        long=[c for c in ev if len(c)>2]
        I=set(); S=set(); C=set(); P=set()
        for k,v in enumerate(q):
            path=q[k+1:]+q[:k]
            for pair in pairs:
                rest=list(ev);rest.remove(pair)
                for block in (pair,pair[::-1]):
                    cycle=path+block
                    if self.cycle_ok(cycle):
                        I.add(tgt(v,rest+[cycle]));I.add(tgt(v,rest+[cycle[::-1]]))
            for a in range(3,ell-3,2):
                p1,p2=path[:a],path[a:]
                if self.cycle_ok(p1) and self.cycle_ok(p2):
                    S.add(tgt(v,list(ev)+[p1,p2]))
        for r in long:
            rest=list(ev);rest.remove(r)
            for k,v in enumerate(r):
                cycle=r[k+1:]+r[:k]
                if self.cycle_ok(cycle):C.add(tgt(v,[q]+rest+[cycle]))
        for pair1,pair2 in combinations(pairs,2):
            four=pair1+pair2
            rest=list(ev);rest.remove(pair1);rest.remove(pair2)
            for v in four:
                tri=tuple(x for x in four if x!=v)
                if self.cycle_ok(tri):
                    P.add(tgt(v,[q]+rest+[tri]));P.add(tgt(v,[q]+rest+[tri[::-1]]))
        return tuple(map(frozenset,(I,S,C,P)))

    @lru_cache(None)
    def old_stats(self,s):
        assert self.source_ok(s),s
        q,ev=s;ell=len(q)
        pairs=[c for c in ev if len(c)==2]
        m=len(pairs); mv=sum(pairs,())
        par=sum((F(len(c),2*(len(c)-1)) for c in ev if len(c)>2),F(0))+F(ell+1,2*ell)
        r=sum(not self.adj(v,w) for v in q for w in mv)
        u=sum(not self.adj(v,w) for v,w in combinations(mv,2))
        K=max(F(0),F(m)-F(r,ell))/par
        Plb=F(max(0,4*m*(m-1)-4*u),D(ell,3))
        I,S,C,P=self.old_outputs(s)
        wi=1/(4*ell*par)
        def odd_weight(t):
            odd=[len(c) for c in t[1] if len(c)%2]
            assert len(odd)==2
            return F(1,D(*odd))
        sw=sum(map(odd_weight,S),F(0)); cw=sum(map(odd_weight,C),F(0));pw=sum(map(odd_weight,P),F(0))
        i=wi*len(I);eta=sw+cw+pw
        return dict(ell=ell,r=r,u=u,K=K,S=sw,C=cw,Plb=Plb,
                    dI=len(I),dS=len(S),dC=len(C),dP=len(P),
                    i=i,eta=eta,q=i+eta,Gamma=K+sw+cw+Plb,wi=wi)

    @lru_cache(None)
    def old_inverse(self,t):
        v,cycles=t
        inv={}
        odds=[c for c in cycles if len(c)%2]
        if not odds:
            for T in cycles:
                if len(T)<4:continue
                rest=list(cycles);rest.remove(T)
                c=len(T)
                for i in range(c):
                    block=(T[i],T[(i+1)%c])
                    path=tuple(T[(i+j)%c] for j in range(2,c))
                    q=(v,)+path
                    if self.cycle_ok(q):
                        for qq in (q,q[::-1]):
                            s=src(qq,rest+[block]);inv[s]='I'
        elif len(odds)==2:
            a,b=odds
            even=[c for c in cycles if len(c)%2==0]
            for A,B in ((a,b),(b,a)):
                for ia in range(len(A)):
                    pathA=A[ia:]+A[:ia]
                    for ib in range(len(B)):
                        pathB=B[ib:]+B[:ib]
                        q=(v,)+pathA+pathB
                        if self.cycle_ok(q):inv[src(q,even)]='S'
                for ib in range(len(B)):
                    rr=(v,)+B[ib:]+B[:ib]
                    if self.cycle_ok(rr):inv[src(A,even+[rr])]='C'
                if len(B)==3:
                    for x in B:
                        others=tuple(z for z in B if z!=x)
                        if self.adj(v,x):inv[src(A,even+[(v,x),others])]='P'
        for s,ch in inv.items():
            assert self.source_ok(s),(s,ch,t)
            assert t in self.old_outputs(s)['ISCP'.index(ch)],(s,ch,t)
        return tuple(inv.items())

    @lru_cache(None)
    def rho(self,t):
        load=F(0)
        for s,ch in self.old_inverse(t):
            st=self.old_stats(s)
            if st['Gamma']<1:continue
            if ch=='I':w=st['wi']
            else:
                odd=[len(c) for c in t[1] if len(c)%2]
                w=F(1,D(*odd))
            load+=w/st['q']
        assert 0<=load<=1,(t,load)
        return 1-load

    def merge_outputs(self,tri,R,keep=()):
        out=set()
        for root_cycle,cut_cycle in ((tri,R),(R,tri)):
            for k,v in enumerate(root_cycle):
                path=root_cycle[k+1:]+root_cycle[:k]
                for i in range(len(cut_cycle)):
                    cutpath=cut_cycle[i+1:]+cut_cycle[:i+1]
                    cyc=path+cutpath
                    if self.cycle_ok(cyc):out.add(tgt(v,list(keep)+[cyc]))
        return frozenset(out)

    def merge_inverse(self,t):
        v,cycles=t
        T=next(c for c in cycles if len(c)>2)
        keep=tuple(c for c in cycles if len(c)==2)
        c=len(T);out=set()
        for i in range(c):
            tri=(v,T[i],T[(i+1)%c])
            rr=tuple(T[(i+j)%c] for j in range(2,c))
            if self.cycle_ok(tri) and self.cycle_ok(rr):out.add((canon(tri),canon(rr),keep))
            tri=tuple(T[(i+j)%c] for j in range(3))
            rr=(v,)+tuple(T[(i+j)%c] for j in range(3,c))
            if self.cycle_ok(tri) and self.cycle_ok(rr):out.add((canon(tri),canon(rr),keep))
        return frozenset(out)

    @lru_cache(None)
    def theta(self,tri,R):
        DD={tgt(v,[R,tuple(x for x in tri if x!=v)]) for v in tri}
        MM=self.merge_outputs(tri,R)
        CC=set()
        for k,v in enumerate(R):
            rr=R[k+1:]+R[:k]
            if self.cycle_ok(rr):CC.add(tgt(v,[tri,rr]))
        val=sum((self.rho(t)/2 for t in DD),F(0))
        val+=sum((self.rho(t)/len(self.merge_inverse(t)) for t in MM),F(0))
        for t in CC:
            v,cs=t;rr=next(c for c in cs if len(c)>3)
            deg=sum(self.adj(v,rr[i-1]) and self.adj(v,rr[i]) for i in range(len(rr)))
            val+=self.rho(t)/deg
        return val

    def j_diagnostics(self,exact=False):
        tri=('q0','c','d');keep=(('f','g'),)
        outs=self.merge_outputs(tri,self.R,keep)
        count=Counter(t[0] for t in outs)
        rows=[];total=F(0)
        for t in sorted(outs):
            v,cs=t;T=next(c for c in cs if len(c)>2)
            inv=self.merge_inverse(t)
            assert (canon(tri),canon(self.R),keep) in inv
            for qq,rr,kk in inv:
                assert t in self.merge_outputs(qq,rr,kk)
            d=sum(self.adj(v,x) for x in T)
            oldinv=self.old_inverse(t)
            assert len(oldinv)<=2*d
            assert len(inv)<=2*d
            Qroot=v in self.Q
            row=dict(root=v,d=d,dJ=len(inv),old_inverse=len(oldinv))
            if Qroot:
                # Independent witness for every A competitor M lower bound.
                atri=(v,'f','g')
                good=[z for k,z in enumerate(T) if z in self.Q
                      and T[k-1] in self.Q and T[(k+1)%len(T)] in self.Q]
                assert len(good)>=self.L-9
                mouts=self.merge_outputs(atri,T)
                for z in good:
                    k=T.index(z)
                    cycle=T[k+1:]+T[:k]+('g',v,'f')
                    m=tgt(z,[cycle])
                    assert self.cycle_ok(cycle) and m in mouts
                    dM=len(self.merge_inverse(m))
                    droot=sum(self.adj(z,x) for x in cycle)
                    assert dM<=2*droot<=16
                row['good_M_roots']=len(good)
            if exact:
                rho=self.rho(t);theta=None
                if Qroot:
                    theta=self.theta(canon((v,'f','g')),canon(T))
                    theta_rev=self.theta(canon((v,'g','f')),canon(T))
                    assert theta==theta_rev
                sigma=rho*(1-1/theta) if theta is not None and theta>=1 else rho
                contribution=sigma/len(inv)
                total+=contribution
                row.update(rho=rho,theta=theta,sigma=sigma,contribution=contribution)
            rows.append(row)
        assert len(outs)==2*self.L+2
        assert sum(t[0] in self.Q for t in outs)==2*self.L-2
        assert count['q0']==self.L-2 and count['c']==1 and count['d']==2
        assert count['a']==1
        return dict(J_count=len(outs),roots=dict(sorted(count.items())),
                    Q_root_count=sum(t[0] in self.Q for t in outs),
                    Xi=total if exact else None,columns=rows)

    def d_diagnostics(self):
        tri=('q0','c','d')
        outs=[tgt(v,[self.R,tuple(x for x in tri if x!=v),('f','g')]) for v in tri]
        rows=[]
        for t in outs:
            inv=self.old_inverse(t)
            load=F(0);oldload=F(0);sources=[]
            for s,ch in inv:
                assert ch=='I'
                st=self.old_stats(s);eligible=st['Gamma']>=1
                if eligible:
                    assert st['eta']<1
                    load+=(1-st['eta'])/st['dI']
                    oldload+=st['wi']/st['q']
                sources.append(dict(source=s,eligible=eligible,stats=st))
            rows.append(dict(root=t[0],inverse=len(inv),eligible=sum(s['eligible'] for s in sources),
                             original_normalized_load=oldload,priority_load=load,sources=sources))
        # All four B sources and their shared D columns, both directions.
        fibers=[(('q0','c','d'),('f','g')), (('q0','f','g'),('c','d'))]
        bytarget=Counter()
        source_targets=[]
        for tr,pr in fibers:
            for qq in (tr,tr[::-1]):
                tt=[tgt(v,[self.R,tuple(x for x in qq if x!=v),pr]) for v in qq]
                source_targets.append(tt)
                bytarget.update(tt)
        assert [bytarget[t] for t in outs]==[4,2,2]
        loads={t:r['priority_load'] for t,r in zip(outs,rows)}
        # Graph symmetries equate the other four noncentral columns.
        for t in bytarget:
            if t not in loads:
                loads[t]=sum(((1-self.old_stats(s)['eta'])/self.old_stats(s)['dI']
                    for s,ch in self.old_inverse(t) if self.old_stats(s)['Gamma']>=1),F(0))
        vals=[sum(((1-loads[t])/bytarget[t] for t in tt),F(0)) for tt in source_targets]
        assert len(set(vals))==1 and vals[0]>1
        final={t:loads[t]+sum(((1-loads[t])/bytarget[t]/val
                             for tt,val in zip(source_targets,vals) if t in tt),F(0))
               for t in bytarget}
        assert max(final.values())<=1
        return dict(columns=rows,all_B_rows=vals,normalized_shared_column_loads={str(t):v for t,v in final.items()})


def encode(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x))


if __name__=='__main__':
    start=time.time();res={}
    for L in (5,7,9):
        c=Carrier(L)
        res[L]={'D':c.d_diagnostics(),'J':c.j_diagnostics(exact=True)}
        print(f'Completed named L={L} local D ancestors and exact J/A/O accounting',file=sys.stderr,flush=True)
    c=Carrier(35)
    res[35]={'D':c.d_diagnostics(),'J':c.j_diagnostics(exact=False)}
    print(f'Completed named L=35 root-degree and A-M witness diagnostics',file=sys.stderr,flush=True)
    print(json.dumps({'scope':'Four named carrier witnesses; no enumeration of graphs, orders, or Hamilton cycles',
                      'elapsed_seconds':time.time()-start,'observations':res},default=encode,indent=2,sort_keys=True))

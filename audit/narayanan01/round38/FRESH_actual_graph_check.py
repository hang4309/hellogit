#!/usr/bin/env python3
"""Independent ROUND38 verifier. No author or prior-round diagnostic imports.

Uses actual F adjacency and directed cycle identities. Formulas are assertions
after the original gate and legal I operations have been computed directly.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import hashlib
import json
import sys
import time


def cyc(xs):
    xs = tuple(xs)
    i = xs.index(min(xs))
    return xs[i:] + xs[:i]


def directed_both(xs):
    return (cyc(xs), cyc(tuple(reversed(xs))))


def pair(xs):
    return tuple(sorted(xs))


def src(odds, evens, pairs):
    return (tuple(sorted(cyc(c) for c in odds)),
            tuple(sorted(cyc(c) for c in evens)),
            tuple(sorted(pair(p) for p in pairs)))


def tgt(root, odds, evens, pairs):
    s = src(odds, evens, pairs)
    return (root, *s)


def phi(evens):
    return sum((Q(len(c), 2 * (len(c)-1)) for c in evens), Q(0))


class ActualGraph:
    def __init__(self, variant, t=1, defects=None):
        self.variant, self.t = variant, t
        if variant == "four_fault":
            self.B, self.m, zcount = 5*t, 4*t, 4
            defects = self.B
        else:
            self.B, self.m, zcount = 5*t+1, 4*t+1, 1
            defects = self.B if defects is None else defects
        self.defects = defects
        self.N, self.S = 2*self.m-1, 5*self.m+4
        self.n = self.N + 8*self.B + 20
        self.U = tuple(range(self.N))
        self.blocks = tuple(tuple(range(self.N+8*i,self.N+8*i+8)) for i in range(self.B))
        self.sats = tuple(tuple(range(self.N+8*self.B+5*i,self.N+8*self.B+5*i+5)) for i in range(4))
        self.marked = tuple(frozenset(b[:zcount] if i<defects else ()) for i,b in enumerate(self.blocks))
        a = [set() for _ in range(self.n)]
        def add(x,y):
            a[x].add(y); a[y].add(x)
        for c in (self.U,*self.sats):
            for x,y in zip(c,c[1:]+c[:1]): add(x,y)
        for sat in self.sats: add(0,sat[0])
        for i,b in enumerate(self.blocks):
            for x,y in combinations(b,2): add(x,y)
            for u in self.U:
                for z in b:
                    if u != 0 or z not in self.marked[i]: add(u,z)
        self.adj = tuple(frozenset(x) for x in a)
        self.w = Q(1,16*self.B)
        self.stats_calls = self.inverse_calls = self.full_output_calls = 0
        self.channel_cache = {}
        self.target_cache = {}

    def D(self,v):
        path = self.U[v+1:]+self.U[:v]
        return tuple(pair(path[j:j+2]) for j in range(0,len(path),2))

    def pool(self, v, tours=None, split=None, satellites=None):
        tours = list(self.blocks if tours is None else tours)
        if split is not None:
            b=tours.pop(split); tours.extend((b[:4],b[4:]))
        return tgt(v,self.sats if satellites is None else satellites,tours,self.D(v))

    def channel(self,C,M):
        # The output set is identical for reversed source directions; identities
        # of source rows themselves are not merged anywhere else.
        key = (min(directed_both(C)),M)
        if key in self.channel_cache: return self.channel_cache[key]
        ends=tuple(x for p in M for x in p)
        r=sum(y not in self.adj[x] for x in C for y in ends)
        out=set()
        for j,v in enumerate(C):
            path=C[j+1:]+C[:j]
            x,y=path[0],path[-1]
            for a,b in M:
                for aa,bb in ((a,b),(b,a)):
                    if aa in self.adj[x] and bb in self.adj[y]:
                        for R in directed_both(path+(bb,aa)):
                            out.add((v,pair((a,b)),R))
        self.channel_cache[key]=(r,tuple(sorted(out)))
        return self.channel_cache[key]

    def stats(self,s):
        self.stats_calls+=1
        O,E,M=s
        k=W=Q(0); D=0; detail=[]
        for C in O:
            L=len(C); A=phi(E)+Q(L+1,2*L); w=1/(4*L*A)
            r,out=self.channel(C,M)
            term=max(Q(0),Q(len(M))-Q(r,L))/A
            k+=term; W+=len(out)*w; D+=len(out)
            detail.append((C,r,term,len(out),w))
        return k,D,W,tuple(detail)

    def outputs(self,s):
        self.full_output_calls+=1
        O,E,M=s; out={}
        for i,C in enumerate(O):
            w=1/(4*len(C)*(phi(E)+Q(len(C)+1,2*len(C))))
            for v,p,R in self.channel(C,M)[1]:
                z=tgt(v,O[:i]+O[i+1:],E+(R,),tuple(q for q in M if q!=p))
                assert z not in out, "Distinct I identities unexpectedly give the same actual output"
                out[z]=w
        return out

    def inverse(self,z):
        self.inverse_calls+=1
        v,O,E,M=z; ans={}
        for i,R in enumerate(E):
            for j in range(len(R)):
                p=pair((R[j],R[(j+1)%len(R)]))
                path=tuple(R[(j+k)%len(R)] for k in range(2,len(R)))
                if path[0] not in self.adj[v] or path[-1] not in self.adj[v]: continue
                for C in directed_both((v,)+path):
                    s=src(O+(C,),E[:i]+E[i+1:],M+(p,))
                    assert s not in ans, "Inverse identities duplicated"
                    ans[s]=(1/(4*(len(R)-1)*phi(E)),R,p,C)
        return ans

    def is_pool(self,z):
        v,O,E,M=z
        if len(O)<4 or len(O)%2 or any(len(c)<5 or len(c)%2==0 for c in O): return False
        if any(any(len(self.adj[x]&set(c))!=2 for x in c) for c in O): return False
        if any(len(c)<4 or len(c)%2 for c in E): return False
        U={v}|{x for p in M for x in p}
        if len(U)<5 or len(U)%2!=1: return False
        if any(len(self.adj[x]&U)!=2 for x in U): return False
        seen={v}; stack=[v]
        while stack:
            for y in self.adj[stack.pop()]&U-seen:
                seen.add(y);stack.append(y)
        if seen != U: return False
        if min(tuple(sorted(U)),*(tuple(sorted(c)) for c in O)) != tuple(sorted(U)): return False
        return all(b in self.adj[a] for a,b in M)

    def assert_cover(self,z):
        root,O,E,M=z
        elems=[root]+[x for c in O+E+M for x in c]
        assert sorted(elems)==list(range(self.n))
        for c in O+E+M:
            assert all(y in self.adj[x] for x,y in zip(c,c[1:]+c[:1]))

    def target_load(self,z):
        if z in self.target_cache: return self.target_cache[z]
        ans=self.inverse(z); H=Q(0); qualified={}; hist=Counter()
        for s,(w,R,p,C) in ans.items():
            K,D,W,detail=self.stats(s)
            hist[(str(K),D,str(W))]+=1
            if K>=1:
                assert W>=1
                f=w/W; H+=f; qualified[s]=(f,R,p,C)
        assert H<=1
        result=(H,qualified,hist,len(ans));self.target_cache[z]=result
        return result

    def replacement(self,s):
        O,E,M=s
        C=next(c for c in O if len(set(c)&set(self.U))==1 and len(c)==7)
        v=next(iter(set(C)&set(self.U)))
        j=C.index(v); x,y=C[(j-1)%7],C[(j+1)%7]
        p=next(p for p in M if not(set(p)&set(self.U)))
        d=sum(a in self.adj[v] for q in M for a in q)
        U_pairs=[q for q in M if set(q)<=set(self.U)]
        typed=lambda q:sum(a in self.adj[v] for a in q)
        if self.variant=="one_fault":
            assert all(a in self.adj[x] and a in self.adj[y] for q in M for a in q)
            choices=[q for q in U_pairs if typed(q)==1]
            assert len(choices)==2
        else:
            typ=0 if v==0 and d==3 else 1
            choices=[q for q in U_pairs if typed(q)==typ and (v==0 or 0 not in q)]
            assert choices
            choices=[min(choices)]
        outs=self.outputs(s)
        selected=[]
        for z in outs:
            if z[0]!=v: continue
            remain=set(z[3]); removed=set(M)-remain
            if len(removed)==1 and next(iter(removed)) in choices:
                selected.append(z)
                assert not self.is_pool(z)
                assert sum(a in self.adj[v] for q in z[3] for a in q) in (1,3)
        assert len(selected)==4*len(choices)
        return tuple(selected)

    def good(self,z,s,R):
        if self.variant=="four_fault": return True
        v=z[0]
        usable=sum(R[(i-1)%len(R)] in self.adj[v] and R[(i+2)%len(R)] in self.adj[v] for i in range(len(R)))
        if usable<=Q(self.N-2,self.N)*len(R): return False
        C=next(c for c in s[0] if v in c)
        i=C.index(v);x,y=C[(i-1)%len(C)],C[(i+1)%len(C)]
        return all(a in self.adj[x] and a in self.adj[y] for q in s[2] for a in q)

    def withdrawal(self,z):
        H,QI,hist,ni=self.target_load(z); h=Q(2,self.N)
        A=sum((f for s,(f,R,p,C) in QI.items() if self.good(z,s,R)),Q(0))
        delta=max(Q(0),H+h-1)
        assert delta<=h*A
        lam=delta/A if A else Q(0)
        assert H-lam*A+h<=1
        return H,A,delta,lam


def check_local_words(g):
    """All 70 mark-position necklaces represented with labeled vertices.

    This is a finite local diagnostic at one graph, not graph-order search.
    """
    b=g.blocks[0]; checked=0; types=Counter(); samples={}
    Z=g.marked[0]; A=set(b)-Z
    positions=list(combinations(range(8),len(Z)))
    for zp in positions:
        zi=iter(sorted(Z));ai=iter(sorted(A))
        R=tuple(next(zi) if j in zp else next(ai) for j in range(8))
        for v in g.U:
            z=g.pool(v,(R,*g.blocks[1:]))
            for s,(w,actualR,p,C) in g.inverse(z).items():
                if set(actualR)!=set(b): continue
                K,D,W,detail=g.stats(s)
                operated=next(x for x in detail if set(x[0])==set(C))
                assert all(q[2]==0 and q[3]==0 for q in detail if q is not operated)
                r=operated[1]
                if v:
                    e=len(set(C)&Z)
                    q0=next(q for q in g.D(v) if 0 in q)
                    partner=next(x for x in q0 if x!=0)
                    eta=int(partner not in g.adj[v])
                    j=C.index(v)
                    kap=sum(C[(j+d)%7] in Z for d in (-2,2))
                    expected=4*(g.S-e)+2*eta*kap
                    assert eta==int(v not in (2,g.N-2))
                else:
                    e=len(set(p)&Z);eta=kap=0;expected=4*(g.S-e)
                assert r==2*g.m-4+e,(v,C,p,r,e)
                assert K==Q(g.S-e,4*g.B),(v,K,e)
                assert D==expected,(v,C,p,D,expected)
                assert W==D*g.w
                assert K>=1
                key=(v==0,e,eta,kap)
                types[(str(K),D,str(W))]+=1
                samples.setdefault(key,s)
                checked+=1
    return {"mark_position_words":len(positions),"inverse_directions_checked":checked,
            "observed_K_D_W_histogram":[{"K":k,"D":d,"W":w,"count":n} for (k,d,w),n in sorted(types.items())]},samples


def audit_rows_and_exits(g,samples):
    selected={}; row_results=[]
    for s in samples:
        K,D,W,_=g.stats(s); out=g.outputs(s)
        assert len(out)==D and sum(out.values(),Q(0))==W
        pools=[z for z in out if g.is_pool(z)]
        assert len(pools)==4
        assert len({(z[1],z[2]) for z in pools})==4
        loss=Q(0)
        for z in pools:
            H,A,de,lam=g.withdrawal(z)
            f,R,p,C=g.target_load(z)[1][s]
            assert f==out[z]/W
            if g.good(z,s,R): loss+=lam*f
        if not loss: continue
        exits=g.replacement(s)
        assert not(set(exits)&set(pools))
        assert loss<=4*Q(2,g.N)*g.w/W
        for z in exits: selected[z]=None
        row_results.append({"K":str(K),"D":D,"W":str(W),"pool_edges":len(pools),
                            "withdrawn":str(loss),"restoration_outputs":len(exits),
                            "increment_per_output":str(loss/len(exits)),
                            "final_row_mass":str(Q(1)-loss+len(exits)*(loss/len(exits)))})
    largest=Q(0); exact_anc=Counter(); baseline_max=Q(0)
    for z in selected:
        g.assert_cover(z)
        H,QI,hist,formal=g.target_load(z)
        assert H<=1-4*g.w
        increments=[]
        for s,(f,R,p,C) in QI.items():
            # This uses the recovered actual row and its full output set; no
            # two-ancestor formula is used to decide who may be increased.
            out=g.outputs(s);pools=[t for t in out if g.is_pool(t)]
            if not pools: continue
            assert len(pools)==4
            loss=Q(0)
            for t in pools:
                _,_,_,lam=g.withdrawal(t)
                ft,Rt,pt,Ct=g.target_load(t)[1][s]
                if g.good(t,s,Rt): loss+=lam*ft
            if not loss: continue
            if z in g.replacement(s):
                increments.append(loss/(8 if g.variant=="one_fault" else 4))
        assert len(increments)<=2
        addition=sum(increments,Q(0));h=Q(2,g.N)
        assert addition<=(h if g.variant=="one_fault" else 2*h)*g.w
        assert H+addition<=1
        largest=max(largest,H+addition);baseline_max=max(baseline_max,H)
        exact_anc[len(increments)]+=1
    return {"row_cases":row_results,"audited_shared_outside_columns":len(selected),
            "increment_ancestor_count_histogram":dict(exact_anc),
            "largest_baseline_load":str(baseline_max),"largest_final_load":str(largest)}


def run_family(variant,defects=None):
    g=ActualGraph(variant,defects=defects)
    if variant=="four_fault":
        tours=tuple(tuple(x for ab in zip(sorted(Z),sorted(set(b)-Z)) for x in ab) for b,Z in zip(g.blocks,g.marked))
        words,samples=check_local_words(g)
    else:
        tours=tuple(tuple(b[j] for j in (0,3,1,7,2,5,4,6)) for b in g.blocks)
        words=None;samples={}
    columns=[]
    for v in g.U:
        z=g.pool(v,tours);g.assert_cover(z)
        H,A,de,lam=g.withdrawal(z)
        QI=g.target_load(z)[1]
        if variant=="four_fault":
            expect=Q(0) if v==0 else Q(16*g.B,4*g.S-(12 if v in (2,g.N-2) else 10))
            assert H==expect
            if v:
                for s,(f,R,p,C) in QI.items():
                    j=C.index(v);x,y=C[(j-1)%7],C[(j+1)%7]
                    assert any(any(a not in g.adj[z0] for q in s[2] for a in q) for z0 in (x,y))
        else:
            S,r=g.S,g.defects
            expect=(Q(1)-Q(5,S)-Q(r*(S-2),S*(S-1)) if v==0 else
                    Q(1)-Q(5,S)+ (Q(3*r,S*(S-1)) if v in (2,g.N-2) else Q(r*(5*S-3),S*(S-1)*(2*S-1))))
            assert H==expect
            bad=sum((f for s,(f,R,p,C) in QI.items() if not g.good(z,s,R)),Q(0))
            if v: assert bad==Q(r,S-1)
            for s,(f,R,p,C) in QI.items():
                if g.good(z,s,R):
                    K,D,W,_=g.stats(s)
                    samples.setdefault((v,str(K),D),s)
        columns.append({"v":v,"H":str(H),"A":str(A),"delta":str(de),"lambda":str(lam),"qualified_inverse_rows":len(QI)})
    residual=sum((1-Q(x["H"]) for x in columns),Q(0))
    assert residual<2
    if variant=="four_fault":
        assert residual==1+Q(3*(g.N-3),2*g.S-5)+Q(2,g.S-3)
    else:
        S=g.S;r=g.defects
        assert residual==2-Q(13,S)+Q(r*(61*S-44),5*S*(S-1)*(2*S-1))
    split=[]
    for split_i in (0,g.B-1):
        for v in (0,1,2):
            z=g.pool(v,tours,split=split_i)
            H,QI,hist,formal=g.target_load(z)
            assert H==0 and not QI
            assert all(Q(k)<1 for (k,d,w) in hist)
            split.append({"split_block":split_i,"root":v,"formal_usable_inverse_directions":formal,
                          "largest_original_K":str(max((Q(k) for k,d,w in hist),default=None)),"normalized_load":str(H)})
    audit=audit_rows_and_exits(g,samples.values())
    edges=[(x,y) for x in range(g.n) for y in sorted(g.adj[x]) if x<y]
    return {"variant":variant,"t":g.t,"n":g.n,"m":g.m,"B":g.B,"defective_blocks":g.defects,
            "F_edges":edges,"F_edge_list_sha256":hashlib.sha256(json.dumps(edges,separators=(',',':')).encode()).hexdigest(),
            "all_group_root_columns":columns,"whole_group_direct_residual":str(residual),
            "whole_group_deficit":str(2-residual),"split_pool_checks":split,"local_word_check":words,
            "row_and_outside_audit":audit,"actual_channel_cache_size":len(g.channel_cache),
            "stats_calls":g.stats_calls,"inverse_calls":g.inverse_calls,"full_output_calls":g.full_output_calls}


def main():
    start=time.monotonic()
    cases=[]
    for kind,defects in (("four_fault",None),("one_fault",1),("one_fault",6)):
        data=run_family(kind,defects)
        cases.append(data)
        print(kind,defects,"n",data["n"],"group residual",data["whole_group_direct_residual"],
              "outside columns",data["row_and_outside_audit"]["audited_shared_outside_columns"],flush=True)
    result={"checker":"independent actual-F reconstruction; no author diagnostic imports",
            "scope":"named graph/local word checks only, not unbounded proof, no Lean/Lake/CI",
            "cases":cases,"elapsed_seconds":round(time.monotonic()-start,3)}
    dest=Path(__file__).with_name("FRESH_actual_graph_check.json")
    dest.write_text(json.dumps(result,indent=2)+"\n")
    print("Completed",dest.name,"elapsed",result["elapsed_seconds"],flush=True)


if __name__=="__main__":
    main()

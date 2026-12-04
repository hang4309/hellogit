#!/usr/bin/env python3
"""Independent literal R21/R25 reconstruction for named R55 columns.

No old control module is imported. Every old gate, complete degree and W,
pool withdrawal and receiving inverse is computed from the stated graph.
These named finite checks are not an unbounded proof or a graph search.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import argparse
import hashlib
import json


def edge(a, b):
    return tuple(sorted((a, b)))


def cyc(xs):
    xs = tuple(xs)
    i = xs.index(min(xs))
    return xs[i:] + xs[:i]


def reverse(xs):
    return cyc(tuple(reversed(xs)))


def cycles(cs):
    return tuple(sorted(cyc(c) for c in cs))


def matching(ps):
    return tuple(sorted(edge(*p) for p in ps))


def source(odds, evens, ps):
    return cycles(odds), cycles(evens), matching(ps)


def target(v, odds, evens, ps):
    return v, cycles(odds), cycles(evens), matching(ps)


def phi(cs):
    return sum((Q(len(c), 2 * (len(c)-1)) for c in cs), Q(0))


def encode(x):
    if isinstance(x, Q):
        return str(x)
    if isinstance(x, (set, frozenset)):
        return sorted(x)
    raise TypeError(type(x).__name__)


class Literal:
    def __init__(self, e):
        self.e = e
        self.core = set(range(12))
        self.ordinary = tuple(range(100, 101+e))
        self.oset = set(self.ordinary)
        self.sat = tuple(tuple(range(1000+5*j, 1005+5*j)) for j in range(4))
        self.vertices = self.core | self.oset | set(sum(self.sat, ()))
        es = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
              (4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
              (5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)]
        self.edges = {edge(*p) for p in es}
        for c in self.sat:
            self.edges.update(edge(a,b) for a,b in zip(c,c[1:]+c[:1]))
            self.edges.add(edge(0,c[0]))

    def adj(self, a, b):
        return a != b and (edge(a,b) in self.edges or
            ((a in self.oset and b in self.core | self.oset) or
             (b in self.oset and a in self.core | self.oset)))

    def cover(self, odds, evens, ps, v=None):
        vs = [x for c in odds+evens for x in c] + [x for p in ps for x in p]
        if v is not None:
            vs.append(v)
        assert len(vs) == len(set(vs)) and set(vs) == self.vertices
        assert all(len(c)>=3 and len(c)%2 for c in odds)
        assert all(len(c)>=4 and len(c)%2==0 for c in evens)
        assert all(self.adj(a,b) for c in odds+evens for a,b in zip(c,c[1:]+c[:1]))
        assert all(self.adj(*p) for p in ps)

    @lru_cache(None)
    def outputs(self, s, c, v, p):
        odds, evens, ps = s
        i = c.index(v)
        path = c[i+1:] + c[:i]
        out = set()
        for a,b in (p,p[::-1]):
            if self.adj(path[-1],a) and self.adj(b,path[0]):
                cc = cyc(path+(a,b))
                for directed in (cc,reverse(cc)):
                    t = target(v,tuple(x for x in odds if x!=c),
                               evens+(directed,),tuple(x for x in ps if x!=p))
                    assert t not in out
                    out.add(t)
        return frozenset(out)

    @lru_cache(None)
    def row(self, s):
        self.cover(*s)
        odds, evens, ps = s
        result = []
        K = W = Q(0)
        for c in odds:
            L = len(c)
            A = phi(evens)+Q(L+1,2*L)
            beta = Q(1,4*L)/A
            r = sum(not self.adj(a,b) for a in c for p in ps for b in p)
            out = set()
            for v in c:
                for p in ps:
                    new = self.outputs(s,c,v,p)
                    assert not out.intersection(new)
                    out.update(new)
            k = max(Q(0),len(ps)-Q(r,L))/A
            w = len(out)*beta
            assert w>=k
            K += k
            W += w
            result.append(dict(cycle=c,r=r,A=A,beta=beta,degree=len(out),K=k,W=w))
        return dict(K=K,W=W,channels=result)

    @lru_cache(None)
    def slots(self, t):
        v, odds, evens, ps = t
        self.cover(odds,evens,ps,v)
        A = phi(evens)
        result = []
        seen = set()
        for c in evens:
            b = Q(1,4*(len(c)-1))/A
            for i in range(len(c)):
                rotated = c[i:]+c[:i]
                p = edge(*rotated[:2])
                path = rotated[2:]
                if not (self.adj(v,path[0]) and self.adj(v,path[-1])):
                    result.append((c,p,b,None))
                    continue
                old = cyc((v,)+path)
                for directed in (old,reverse(old)):
                    s = source(odds+(directed,),tuple(x for x in evens if x!=c),ps+(p,))
                    assert s not in seen
                    seen.add(s)
                    assert t in self.outputs(s,directed,v,p)
                    result.append((c,p,b,s))
        return tuple(result)

    @lru_cache(None)
    def H(self, t):
        return sum((b/self.row(s)['W'] for c,p,b,s in self.slots(t)
                    if s is not None and self.row(s)['K']>=1), Q(0))

    @lru_cache(None)
    def support(self, t):
        v, odds, evens, ps = t
        U = {v} | {x for p in ps for x in p}
        if len(U) not in (5,7) or not U<=self.core:
            return None
        if any(sum(self.adj(a,b) for b in U)!=2 for a in U):
            return None
        rest=U-{v}
        ends=[a for a in rest if sum(self.adj(a,b) for b in rest)==1]
        if len(ends)!=2:
            return None
        path=[min(ends)]
        while len(path)<len(rest):
            nxt=[a for a in rest-set(path) if self.adj(path[-1],a)]
            if len(nxt)!=1:
                return None
            path.append(nxt[0])
        if matching(zip(path[::2],path[1::2]))!=ps:
            return None
        u=tuple(sorted(U))
        if u!=min([u]+[tuple(sorted(c)) for c in odds]):
            return None
        return u

    def h(self, t):
        if sorted(map(len,t[2]))!=[4,4,self.e]:
            return Q(0)
        if any(set(c)&self.core for c in t[2] if len(c)==4):
            return Q(0)
        U=self.support(t)
        if U is None:
            return Q(0)
        v=t[0]
        specific={
            (0,7,8,9,10):{9:Q(1),10:Q(1)},
            (4,5,6,9,10):{9:Q(1),10:Q(1)},
            (6,7,8,9,10):{6:Q(1),8:Q(1)},
            (5,6,7,9,10):{7:Q(3,4),9:Q(3,4),10:Q(1,2)}}
        old7={(0,1,2,3,4,5,6),(0,1,2,3,4,5,8),
              (0,1,2,3,4,7,8),(0,1,2,3,4,9,10)}
        if U in specific:
            return specific[U].get(v,Q(0))
        if U in old7:
            return Q(2,3) if v in (1,2,3) else Q(0)
        return Q(2,len(U))

    @lru_cache(None)
    def policy(self,s):
        row=self.row(s)
        if row['K']<1:
            return None
        main=[c for c in s[0] if set(c)&(self.core|self.oset)]
        assert len(main)==1
        c=main[0]
        if sorted([len(c)+1]+[len(r) for r in s[1]])!=[4,4,self.e]:
            return None
        channel=next(z for z in row['channels'] if z['cycle']==c)
        f=channel['beta']/row['W']
        pools=[]
        for v in c:
            if v not in self.core:
                continue
            for p in s[2]:
                for t in self.outputs(s,c,v,p):
                    h=self.h(t)
                    if h:
                        H=self.H(t)
                        rho=max(Q(0),H+h-1)/H if H else Q(0)
                        pools.append(dict(target=t,h=h,H=H,rho=rho,loss=rho*f))
        ell=sum((p['loss'] for p in pools),Q(0))
        if not pools:
            return None
        out=set()
        if len(c)==3:
            roots=set(c)&self.core
            assert len(roots)==1
            v=next(iter(roots))
            oo=[p for p in s[2] if set(p)<=self.oset]
            assert len(oo)==1 and all(set(p)<=self.core for p in s[2] if p!=oo[0])
            D=tuple(p for p in s[2] if p!=oo[0])
            d=min(p for p in D if sum(self.adj(v,x) for x in p)==1)
            out.update(self.outputs(s,c,v,d))
            assert len(out)==4 and ell<=4*f
            kind='short'
        else:
            assert len(c)==self.e-1
            good=[v for i,v in enumerate(c) if v in self.oset and
                  c[i-1] in self.oset and c[(i+1)%len(c)] in self.oset]
            assert len(good)>=self.e-25
            for v in good:
                for p in s[2]:
                    out.update(self.outputs(s,c,v,p))
            assert len(out)==4*len(s[2])*len(good)
            assert ell<=4*len(s[2])*f
            kind='long'
        assert all(self.support(t) is None for t in out)
        return dict(kind=kind,ell=ell,f=f,exits=frozenset(out),pools=pools,
                    increment=ell/len(out),row=row)

    def column(self,t):
        H=S0=SK=SW=delta=Q(0)
        rows=[]
        arrivals=[]
        formal=0
        per_circle={str(c):dict(H=Q(0),S0=Q(0),SK=Q(0),SW=Q(0),delta=Q(0))
                    for c in t[2]}
        for c,p,b,s in self.slots(t):
            cc=per_circle[str(c)]
            entry=dict(circle=c,block=p,beta=b,source=s)
            if s is None:
                formal+=2
                S0+=2*b;cc['S0']+=2*b
                entry.update(formal_directions=2,legal=False)
            else:
                formal+=1
                r=self.row(s)
                f=b/r['W'] if r['K']>=1 else Q(0)
                H+=f;cc['H']+=f
                if r['K']>=1:
                    SW+=b-f;cc['SW']+=b-f
                else:
                    SK+=b;cc['SK']+=b
                pol=self.policy(s) if r['K']>=1 else None
                inc=pol['increment'] if pol and t in pol['exits'] else Q(0)
                delta+=inc;cc['delta']+=inc
                entry.update(formal_directions=1,legal=True,original_K=r['K'],
                             complete_W=r['W'],channels=r['channels'],f=f,increment=inc)
                if inc:
                    arrivals.append(dict(source=s,kind=pol['kind'],ell=pol['ell'],
                                         exit_count=len(pol['exits']),increment=inc,pools=pol['pools']))
            rows.append(entry)
        assert formal==2*(8+self.e)
        assert H==self.H(t) and H+S0+SK+SW==1 and H+delta<=1
        return dict(target=t,H=H,S0=S0,SK=SK,SW=SW,delta=delta,final=H+delta,
                    formal_directions=formal,per_circle=per_circle,arrivals=arrivals,slots=rows)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--e',type=int,default=28)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    assert args.e>=28 and args.e%2==0
    g=Literal(args.e)
    o=g.ordinary
    R1=cyc(o[:4]);R2=cyc(o[4:8])
    long=cyc((1,o[8],2,o[9],3,o[10],4,o[11],5,o[12],6,o[13],11)+o[14:])
    assert len(long)==args.e
    pool=target(10,g.sat,(R1,R2,long),((0,8),(7,9)))
    g.cover(pool[1],pool[2],pool[3],pool[0])
    short=source(g.sat+((10,o[2],o[3]),),(R2,long),((0,8),(7,9),(o[0],o[1])))
    pol=g.policy(short)
    A=Q(11*args.e-8,6*(args.e-1))
    assert pol['row']['K']==pol['row']['W']==Q(7,3)/A
    assert pol['f']==Q(1,28) and pol['ell']==Q(1,7) and len(pol['pools'])==4
    assert all(p['h']==p['rho']==1 for p in pol['pools'])
    short_columns=[g.column(t) for t in sorted(pol['exits'])]
    for c in short_columns:
        assert len(c['arrivals'])==2 and c['delta']==Q(1,14)
        assert sum(v['S0'] for k,v in c['per_circle'].items() if len(eval(k))==4)==Q(1,3)/A
    candidates=[]
    for c,p,b,s in g.slots(pool):
        if c==long and s is not None and g.row(s)['K']>=1:
            lp=g.policy(s)
            if lp and lp['ell']>0:
                candidates.append((s,lp))
    assert candidates
    ls,lp=min(candidates,key=lambda x:x[0])
    long_column=g.column(min(lp['exits']))
    assert long_column['delta']>0 and all(a['kind']=='long' for a in long_column['arrivals'])
    short_load=sum(v['H'] for k,v in long_column['per_circle'].items() if len(eval(k))==4)
    assert short_load==Q(4,3*len(ls[2]))
    all_columns=dict(short_receivers=short_columns,long_receiver=long_column)
    summary=dict(e=args.e,n=len(g.vertices),q=len(o),A=A,
                 short_source=short,short_K=pol['row']['K'],short_W=pol['row']['W'],
                 short_f=pol['f'],short_loss=pol['ell'],pool_count=len(pol['pools']),
                 short_column_summaries=[{k:c[k] for k in ('H','S0','SK','SW','delta','final','formal_directions')}
                                         for c in short_columns],
                 long_source=ls,long_K=lp['row']['K'],long_W=lp['row']['W'],
                 long_loss=lp['ell'],long_exit_count=len(lp['exits']),
                 long_short_baseline=short_load,
                 long_column_summary={k:long_column[k] for k in ('H','S0','SK','SW','delta','final','formal_directions')},
                 source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 scope='Named finite reconstruction, not the unbounded proof.')
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'full_ledgers.json').write_text(json.dumps(all_columns,default=encode,indent=2)+'\n')
    (args.output/'summary.json').write_text(json.dumps(summary,default=encode,indent=2)+'\n')
    print(json.dumps(summary,default=encode,indent=2))


if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Fresh, target-local Round 35 verifier; no repository imports.

Checks B=4 actual local source/target identities with fixed spectators,
then single-coordinate spectator changes. It does NOT sweep graph orders
or enumerate the 6**B Cartesian product of K4 tours.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, permutations, product
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--repo', type=Path, default=Path.cwd(),
                    help='Repository root; defaults to the current working directory.')
args = parser.parse_args()
MANUSCRIPT = args.repo / 'research' / 'NARAYANAN_01_ROUND35.md'
EXPECTED = '880f94064298a8f3e36108e4fc5873147aac85bfd311fd104a46ec81c9972255'
assert hashlib.sha256(MANUSCRIPT.read_bytes()).hexdigest() == EXPECTED


def edge(x, y):
    return (min(x, y), max(x, y))


def cyc(xs):
    xs = tuple(xs)
    i = xs.index(min(xs))
    return xs[i:] + xs[:i]


def directions(xs):
    return tuple(sorted((cyc(xs), cyc(tuple(reversed(xs))))))


def source(odds, evens, matching):
    return (tuple(sorted(map(cyc, odds))), tuple(sorted(map(cyc, evens))),
            tuple(sorted(edge(*p) for p in matching)))


def target(root, odds, evens, matching):
    return (root, *source(odds, evens, matching))


class Audit:
    def __init__(self, B):
        self.B, self.M = B, 2*B-5
        self.N, self.w = 4*B-9, F(1, 8*B)
        self.U = tuple(range(self.N))
        self.V = [tuple(range(self.N+4*i, self.N+4*i+4)) for i in range(B)]
        self.S = [tuple(range(self.N+4*B+5*i, self.N+4*B+5*i+5)) for i in range(4)]
        self.adj = [set() for _ in range(8*B+11)]
        def add(x,y):
            self.adj[x].add(y)
            self.adj[y].add(x)
        for C in [self.U]+self.S:
            for j,x in enumerate(C): add(x, C[(j+1)%len(C)])
        for V in self.V:
            for x,y in combinations(V,2): add(x,y)
            for x in V:
                for u in self.U: add(x,u)
        for S in self.S: add(0,S[0])
        self.tours = [tuple(sorted({cyc(p) for p in permutations(V)})) for V in self.V]
        assert all(len(tours)==6 for tours in self.tours)
        self.default_E = tuple(tours[0] for tours in self.tours)
        self.default_S = tuple(cyc(S) for S in self.S)
        self.row_stats = Counter()

    def matching(self, v):
        i = self.U.index(v)
        path = self.U[i+1:] + self.U[:i]
        return tuple(sorted(edge(path[j],path[j+1]) for j in range(0,len(path),2)))

    @lru_cache(None)
    def qualification(self, s):
        odds, evens, matching = s
        points = {x for p in matching for x in p}
        phi = sum((F(len(C),2*(len(C)-1)) for C in evens),F(0))
        K = F(0)
        rs = []
        for Q in odds:
            r = sum(len(points)-len(self.adj[x]&points) for x in Q)
            rs.append(r)
            K += max(F(0), len(matching)-F(r,len(Q))) / (phi+F(len(Q)+1,2*len(Q)))
        return K, tuple(rs)

    @lru_cache(None)
    def outputs(self, s):
        odds, evens, matching = s
        phi = sum((F(len(C),2*(len(C)-1)) for C in evens),F(0))
        out = {}
        for i,Q in enumerate(odds):
            weight = 1/(4*len(Q)*(phi+F(len(Q)+1,2*len(Q))))
            for j,v in enumerate(Q):
                path = Q[j+1:]+Q[:j]
                for p in matching:
                    for a,b in (p,p[::-1]):
                        if a not in self.adj[path[-1]] or b not in self.adj[path[0]]: continue
                        for R in directions(path+(a,b)):
                            t = target(v,odds[:i]+odds[i+1:],evens+(R,),tuple(q for q in matching if q!=p))
                            assert t not in out, ('duplicate actual output',s,t)
                            out[t] = weight
        return out

    def inverses(self, t):
        v,odds,evens,matching = t
        inv = {}
        for i,R in enumerate(evens):
            # Directly enumerate the adjacent borrowed blocks of the actual tour.
            for j in range(len(R)):
                p = edge(R[j], R[(j+1)%len(R)])
                rest = tuple(R[(j+2+k)%len(R)] for k in range(len(R)-2))
                if rest[0] not in self.adj[v] or rest[-1] not in self.adj[v]: continue
                for Q in directions((v,)+rest):
                    s = source(odds+(Q,),evens[:i]+evens[i+1:],matching+(p,))
                    assert s not in inv, ('duplicate inverse identity',t,s)
                    phi = sum((F(len(C),2*(len(C)-1)) for C in evens),F(0))
                    inv[s] = (1/(4*(len(R)-1)*phi), R, p)
        return inv

    @lru_cache(None)
    def affected(self,s):
        odds,evens,pairs = s
        tri = [Q for Q in odds if len(Q)==3]
        if len(tri)!=1 or len(odds)!=5: return None
        T = tri[0]
        us = set(T)&set(self.U)
        if len(us)!=1: return None
        v = next(iter(us))
        ab = set(T)-us
        indices = [i for i,V in enumerate(self.V) if ab<=set(V)]
        if len(indices)!=1: return None
        i = indices[0]
        p = tuple(sorted(set(self.V[i])-ab))
        if pairs != tuple(sorted(self.matching(v)+(p,))): return None
        remaining = [Q for Q in odds if Q!=T]
        if {frozenset(Q) for Q in remaining}!={frozenset(S) for S in self.S}: return None
        if {frozenset(R) for R in evens}!={frozenset(V) for j,V in enumerate(self.V) if j!=i}: return None
        return v,i,p

    @lru_cache(None)
    def collision(self,t):
        root,odds,evens,pairs = t
        support = {root}|{x for p in pairs for x in p}
        if len(support)<5 or len(support)%2!=1: return False
        local = {x:self.adj[x]&support for x in support}
        if any(len(n)!=2 for n in local.values()): return False
        path = []
        prev,cur = root,min(local[root])
        while cur!=root and cur not in path:
            path.append(cur)
            nxt = next(x for x in local[cur] if x!=prev)
            prev,cur = cur,nxt
        if cur!=root or len(path)!=len(support)-1: return False
        recovered = tuple(sorted(edge(path[j],path[j+1]) for j in range(0,len(path),2)))
        if recovered!=pairs: return False
        if tuple(sorted(support))!=min([tuple(sorted(support))]+[tuple(sorted(Q)) for Q in odds]): return False
        # All retained odd supports have to be induced cycles in ROUND25.
        for Q in odds:
            qs=set(Q)
            if len(Q)<5 or any(len(self.adj[x]&qs)!=2 for x in Q): return False
        return True

    @lru_cache(None)
    def changes(self,s):
        info=self.affected(s)
        if info is None: return {},{},{}
        v,i,p=info
        out=self.outputs(s)
        lost={t:-w for t,w in out.items() if self.collision(t)}
        mixed={t for t in out if t[0]==v and t[3]!=self.matching(v)}
        assert len(lost)==4 and len(mixed)==4*self.M
        assert self.qualification(s)[0]==1 and sum(out.values())==1
        assert all(w==self.w for w in out.values())
        q=min(q for q in self.matching(v) if not(set(q)&self.adj[v]))
        candidate={t for t in mixed if t[3]==tuple(sorted(tuple(r for r in self.matching(v) if r!=q)+(p,)))}
        # Fix one undirected mixed tour by its least actual direction.
        best=min(candidate)
        C=next(R for R in best[2] if set(R)&set(self.U))
        pairdirs=set(directions(C))
        selected={t for t in candidate if any(R in pairdirs for R in t[2])}
        assert len(selected)==2
        spread={t:self.w/self.M for t in mixed}
        concentrated={t:2*self.w for t in selected}
        assert sum(out.values())+sum(lost.values())+sum(spread.values())==1
        assert sum(out.values())+sum(lost.values())+sum(concentrated.values())==1
        assert not any(self.collision(t) for t in mixed)
        return lost,spread,concentrated

    def seed_rows(self,E=None,S=None,roots=None,active=None):
        E=self.default_E if E is None else E
        S=self.default_S if S is None else S
        roots=self.U if roots is None else roots
        active=range(self.B) if active is None else active
        for v in roots:
            for i in active:
                for p in combinations(self.V[i],2):
                    ab=tuple(x for x in self.V[i] if x not in p)
                    for T in directions((v,)+ab):
                        yield source(S+(T,),E[:i]+E[i+1:],self.matching(v)+(p,))

    def run(self):
        rows=set(self.seed_rows())
        assert len(rows)==self.N*self.B*12
        touched=set()
        for s in rows:
            self.changes(s)
            touched.update(self.outputs(s))
        counts=Counter()
        spread_loads=defaultdict(set)
        concentrated_loads=defaultdict(set)
        qualified_counts=defaultdict(set)
        origin_rows=set()
        for t in touched:
            inv=self.inverses(t)
            qualified={s:d for s,d in inv.items() if self.qualification(s)[0]>=1}
            baseline=sum((d[0] for d in qualified.values()),F(0))
            ds=dc=F(0)
            increasing=[]
            for s,(w,R,p) in qualified.items():
                losses,spread,concentrated=self.changes(s)
                if self.affected(s) is not None:
                    origin_rows.add(s)
                    assert t in self.outputs(s) and self.outputs(s)[t]==w
                ds+=losses.get(t,0)+spread.get(t,0)
                dc+=losses.get(t,0)+concentrated.get(t,0)
                if t in spread: increasing.append(s)
            if self.collision(t):
                kind='pool'
                assert len(qualified)==8*self.B and baseline==1
                assert baseline+ds==0 and baseline+dc==0
                load_s=load_c=F(2,self.N)
            elif increasing:
                kind='mixed'
                assert len(qualified)==2 and set(increasing)==set(qualified)
                # Two distinct old triangle orientations, and no third row.
                assert len({self.affected(s) for s in increasing})==1
                assert baseline==2*self.w
                load_s,load_c=baseline+ds,baseline+dc
                assert load_s==2*self.w*(1+F(1,self.M))
                assert load_c<=6*self.w
                assert 6*self.w+8*(self.B-1)*self.w==1-F(1,4*self.B)
            else:
                kind='unchanged'
                load_s,load_c=baseline+ds,baseline+dc
                assert ds==dc==0
            assert 0<=load_s<=1 and 0<=load_c<=1
            counts[kind]+=1
            spread_loads[kind].add(str(load_s))
            concentrated_loads[kind].add(str(load_c))
            qualified_counts[kind].add(len(qualified))
        # Vary one retained spectator tour at a time, all six actual tours;
        # vary all satellite directions one at a time, with full local rows.
        contexts=[]
        for j in range(self.B):
            active=(j+1)%self.B
            for R in self.tours[j]:
                E=self.default_E[:j]+(R,)+self.default_E[j+1:]
                contexts.append((E,self.default_S,active,'K4'))
        for h in range(4):
            for Q in directions(self.S[h]):
                S=self.default_S[:h]+(Q,)+self.default_S[h+1:]
                contexts.append((self.default_E,S,0,'satellite'))
        spectator_rows=0
        for E,S,active,label in contexts:
            for s in self.seed_rows(E,S,roots=(0,),active=(active,)):
                lost,spread,conc=self.changes(s)
                for t in set(lost)|set(spread):
                    qualified=[(old,d) for old,d in self.inverses(t).items() if self.qualification(old)[0]>=1]
                    if t in lost: assert len(qualified)==8*self.B
                    else: assert len(qualified)==2 and all(self.affected(old) is not None for old,_ in qualified)
                spectator_rows+=1
        return {
          'B':self.B,'M':self.M,'N':self.N,'initial_distinct_old_rows':len(rows),
          'distinct_affected_rows_reconstructed_from_tested_columns':len(origin_rows),
          'all_actual_output_columns_checked':len(touched),
          'column_types':dict(counts),
          'spread_complete_column_loads':{k:sorted(v) for k,v in spread_loads.items()},
          'concentrated_complete_column_loads':{k:sorted(v) for k,v in concentrated_loads.items()},
          'qualified_inverse_counts':{k:sorted(v) for k,v in qualified_counts.items()},
          'spectator_contexts':len(contexts),'spectator_local_rows_checked_with_repetitions':spectator_rows,
          'all_qualified_inverse_rows_used_original_weights':True,
          'both_replacement_row_masses':'1',
          'scope':'B=4 local identities, all U roots/active K4s/pairs/triangle directions, fixed spectators plus single-coordinate variants; no Cartesian spectator sweep',
        }


def cap_checks():
    summary=[]
    for q in (4,6,8,10):
        maxload=F(0); maxowners=0; double=0
        for bits in product((0,1),repeat=q):
            usable={j for j in range(q) if bits[(j-1)%q] and bits[(j+2)%q]}
            claims=defaultdict(set)
            for j in usable:
                if not bits[j]: claims[(j+1)%q].add(j)
                if not bits[(j+1)%q]: claims[(j-1)%q].add(j)
            assert all(k not in usable and len(js)<=2 for k,js in claims.items())
            caps={j:F(0) for j in usable}
            for k,js in claims.items():
                for j in js: caps[j]+=F(1,len(js))
            load=2*len(usable)+2*sum(caps.values())
            assert load<=2*q
            maxload=max(maxload,load); maxowners=max(maxowners,max(map(len,claims.values()),default=0))
            for j in usable:
                if not bits[j] and not bits[(j+1)%q]:
                    assert (j+1)%q!=(j-1)%q and caps[j]==2
                    assert claims[(j+1)%q]=={j} and claims[(j-1)%q]=={j}
                    double+=1
        summary.append({'q':q,'words':2**q,'maximum_load':str(maxload),'envelope':2*q,'maximum_claimants':maxowners,'double_missing_blocks':double})
    return summary


def cut_checks():
    # Independent direct cut minimization on all binary capacities for
    # two rows / two targets, using exact Fraction arithmetic.
    n=0
    for vals in product((F(0),F(1)),repeat=8):
        demands=vals[:2]; residual=vals[2:4]; caps=(vals[4:6],vals[6:8])
        for y in product((0,1),repeat=2):
            direct=[]
            for z in product((0,1),repeat=2):
                value=sum(demands[s] for s in range(2) if not y[s])
                value+=sum(residual[t] for t in range(2) if z[t])
                value+=sum(caps[s][t] for s in range(2) for t in range(2) if y[s] and not z[t])
                direct.append(value)
            formula=sum(demands[s] for s in range(2) if not y[s])+sum(min(residual[t],sum(caps[s][t] for s in range(2) if y[s])) for t in range(2))
            assert min(direct)==formula
            n+=1
    return {'binary_networks':256,'old_row_subsets':n,'target_side_assignments_per_subset':4,'result':'exact equality of direct cut minimum and (35.22) right-side reduction'}


if __name__=='__main__':
    report={'manuscript_sha256':EXPECTED,'local':Audit(4).run(),'caps':cap_checks(),'cut':cut_checks()}
    assert hashlib.sha256(MANUSCRIPT.read_bytes()).hexdigest()==EXPECTED
    print(json.dumps(report,indent=2))

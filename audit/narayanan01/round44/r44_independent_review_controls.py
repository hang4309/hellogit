#!/usr/bin/env python3
"""Independent R44 checks of named actual interfaces; not an infinite proof."""
from __future__ import annotations
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
import sys

EXPECTED = "b9da15a2029beab758242e76ac6636adda43f7a8aef988a5974e5fb85c607f51"
MANUSCRIPT = Path(sys.argv[1])
assert sha256(MANUSCRIPT.read_bytes()).hexdigest() == EXPECTED
H = F(2, 7)

def cycle(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]

def pair(a, b):
    return tuple(sorted((a, b)))

def matching(m):
    return tuple(sorted(pair(*p) for p in m))

def circles(es):
    return tuple(sorted(cycle(c) for c in es))

def psi(es):
    return sum((F(len(c), 2 * (len(c) - 1)) for c in es), F(0))

class ActualGraph:
    def __init__(self, q):
        self.q = q
        self.ordinary = frozenset(range(11, 11 + q))
        self.core = frozenset(range(11 + q))
        self.edges = set()
        for a, b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
                     (4,7),(7,8),(8,0),(4,9),(9,10),(10,0)]:
            self.edges.add(pair(a, b))
        for a in self.ordinary:
            for b in self.core - {a}:
                self.edges.add(pair(a, b))
        self.satellites = []
        for k in range(4):
            c = tuple(range(11 + q + 5*k, 16 + q + 5*k))
            self.satellites.append(c)
            for i in range(5):
                self.edges.add(pair(c[i], c[(i+1) % 5]))
            self.edges.add(pair(0, c[0]))
        self.supports = {
            "B": (0,1,2,3,4,5,6),
            "C": (0,1,2,3,4,7,8),
            "D": (0,1,2,3,4,9,10),
        }
        self.full = frozenset(range(31 + q))

    def edge(self, a, b):
        return pair(a, b) in self.edges

    def domino(self, support, v):
        c = self.supports[support]
        i = c.index(v)
        p = c[i+1:] + c[:i]
        return matching(p[j:j+2] for j in range(0, 6, 2))

    def source(self, q, m, es=()):
        s = (cycle(q), matching(m), circles(es))
        pieces = [set(s[0]), *(set(p) for p in s[1]),
                  *(set(c) for c in s[2]), *(set(c) for c in self.satellites)]
        assert sum(map(len, pieces)) == len(set().union(*pieces))
        assert set().union(*pieces) == set(self.full)
        for c in (s[0], *s[2], *self.satellites):
            assert all(self.edge(c[j], c[(j+1) % len(c)]) for j in range(len(c)))
        assert all(self.edge(*p) for p in s[1])
        return s

    def op(self, s, v, p):
        q, m, es = s
        i = q.index(v)
        path = q[i+1:] + q[:i]
        remaining = tuple(x for x in m if x != p)
        result = set()
        for a, b in (p, p[::-1]):
            if self.edge(path[-1], a) and self.edge(b, path[0]):
                r = path + (a, b)
                for directed in (r, r[::-1]):
                    result.add((v, remaining, circles((*es, directed))))
        return result

    @lru_cache(None)
    def outputs(self, s):
        q, m, _ = s
        return frozenset(t for v in q for p in m for t in self.op(s, v, p))

    def pool(self, t):
        z, m, _ = t
        for name, c in self.supports.items():
            if z in c and m == self.domino(name, z):
                return name
        return None

    @lru_cache(None)
    def profile(self, s):
        q, m, es = s
        all_qs = (q, *self.satellites)
        counts = []
        misses = []
        K = F(0)
        W = F(0)
        for c in all_qs:
            L = len(c)
            r = sum(not self.edge(x, y) for x in c for p in m for y in p)
            d = 0
            for i in range(L):
                x, y = c[(i-1) % L], c[(i+1) % L]
                for a, b in m:
                    d += 2 * int(self.edge(x,a) and self.edge(y,b))
                    d += 2 * int(self.edge(x,b) and self.edge(y,a))
            A = psi(es) + F(L+1, 2*L)
            K += F(max(L*len(m)-r, 0), L) / A
            W += F(d, 4*L) / A
            counts.append(d)
            misses.append(r)
        assert all(x == 0 for x in counts[1:])
        assert counts[0] == len(self.outputs(s))
        return {"r": misses, "D": counts, "K": K, "W": W,
                "beta": 1 / (4*len(q)*(psi(es)+F(len(q)+1,2*len(q))))}

    @lru_cache(None)
    def recipe(self, s):
        q, m, es = s
        sig = [(name, v) for name, c in self.supports.items() for v in q
               if v in c and set(self.domino(name,v)) <= set(m)]
        pools = frozenset(t for t in self.outputs(s) if self.pool(t) is not None)
        if not pools:
            return {"signatures": sig, "pools": pools, "exits": frozenset(), "case": "none"}
        assert len(sig) in (1,2)
        v = sig[0][1]
        assert all(root == v for _, root in sig)
        i = q.index(v)
        neighbors = (q[(i-1) % len(q)], q[(i+1) % len(q)])
        weak = sorted(x for x in neighbors if x not in self.ordinary)
        if not weak:
            if len(sig) == 2:
                borrowed = [p for p in m if set(p) <= set(range(5))]
                assert len(borrowed) == 2
            else:
                borrowed = [p for p in self.domino(sig[0][0],v)
                            if all(not self.edge(v,a) for a in p)]
                assert len(borrowed) == 1
            exit_set = set().union(*(self.op(s,v,p) for p in borrowed))
            case = "A"
        else:
            assert len(sig) == 1
            x = weak[0]
            j = q.index(x)
            other = next(a for a in (q[(j-1)%len(q)],q[(j+1)%len(q)]) if a != v)
            D = self.domino(sig[0][0],v)
            conflict = next(iter(set(m)-set(D)))
            assert any(a in self.ordinary for a in conflict)
            if other in self.ordinary:
                borrowed = [p for p in D if sum(self.edge(v,a) for a in p) == 1]
                assert len(borrowed) == 2
                exit_set = set().union(*(self.op(s,x,p) for p in borrowed))
                case = "B"
            else:
                y = other
                assert pair(x,y) in [(5,6),(7,8),(9,10)]
                exit_set = self.op(s,y,conflict)
                case = "C"
        exits = frozenset(exit_set)
        assert exits <= self.outputs(s)
        assert not any(self.pool(t) is not None for t in exits)
        assert len(exits) >= len(pools)
        assert (len(pools),len(exits)) in [(4,4),(8,8),(2,4),(2,2)]
        for t in exits:
            changed = [r for r in t[2] if r not in es]
            assert len(changed) == 1
            assert any(not self.edge(t[0], a) for a in changed[0])
        return {"signatures": sig, "pools": pools, "exits": exits, "case": case}

    @lru_cache(None)
    def baseline(self, t):
        root, m, es = t
        all_slots = []
        channels = []
        Ht = F(0)
        S0 = SK = SW = F(0)
        for r in es:
            n = len(r)
            w = 1/(4*(n-1)*psi(es))
            usable = 0
            qualified = []
            slot_sources = []
            for j in range(n):
                path = tuple(r[(j+2+k)%n] for k in range(n-2))
                if not (self.edge(root,path[0]) and self.edge(root,path[-1])):
                    continue
                usable += 1
                b = pair(r[j],r[(j+1)%n])
                for direction in (path,path[::-1]):
                    s = self.source((root,*direction), (*m,b), tuple(c for c in es if c!=r))
                    assert t in self.outputs(s)
                    slot_sources.append(s)
                    p = self.profile(s)
                    if p["K"] >= 1:
                        assert p["W"] >= p["K"]
                        qualified.append((s,w,p["W"]))
            assert len(slot_sources) == len(set(slot_sources))
            incoming = sum((w/W for s,w,W in qualified), F(0))
            a = 2*(n-usable)*w
            b = (2*usable-len(qualified))*w
            c = sum((w*(1-1/W) for s,w,W in qualified),F(0))
            assert min(a,b,c) >= 0
            Ht += incoming
            S0 += a
            SK += b
            SW += c
            all_slots.extend((s,r,w,W) for s,w,W in qualified)
            channels.append({"circle":r,"weight":w,"usable_directions":2*usable,
                             "qualified_directions":len(qualified),"baseline":incoming,
                             "S0":a,"SK":b,"SW":c})
        assert len([s for s,r,w,W in all_slots]) == len(set(s for s,r,w,W in all_slots))
        assert 1-Ht == S0+SK+SW and 0 <= Ht <= 1
        return {"H":Ht,"S0":S0,"SK":SK,"SW":SW,"slots":tuple(all_slots),"channels":channels}

    @lru_cache(None)
    def loss(self, s):
        p = self.profile(s)
        assert p["K"] >= 1
        rec = self.recipe(s)
        loss = F(0)
        for t in rec["pools"]:
            old = self.baseline(t)["H"]
            delta = max(old+H-1,F(0))
            lam = delta/old if old else F(0)
            assert 0 <= lam <= H
            loss += lam * p["beta"]/p["W"]
        return loss

    def audit_target(self,t):
        b = self.baseline(t)
        chosen = {}
        actual_increment = F(0)
        selected_counts = {r:0 for r in t[2]}
        positive_counts = {r:0 for r in t[2]}
        by_source = []
        for s,r,w,W in b["slots"]:
            rec = self.recipe(s)
            if t not in rec["exits"]:
                continue
            assert s not in chosen
            chosen[s] = r
            selected_counts[r] += 1
            ell = self.loss(s)
            amount = ell/len(rec["exits"])
            assert amount <= H*w/W <= H*w
            if amount:
                positive_counts[r] += 1
            actual_increment += amount
            by_source.append({"source":s,"case":rec["case"],"K":self.profile(s)["K"],
                              "W":W,"pool_count":len(rec["pools"]),
                              "exit_count":len(rec["exits"]),"loss":ell,"increment":amount})
        bound = 6 if t[0] in range(5) else 8
        for ch in b["channels"]:
            r=ch["circle"]
            assert selected_counts[r] <= bound
            if selected_counts[r]:
                assert ch["S0"] >= 4*ch["weight"]
        active_weight = sum((ch["weight"] for ch in b["channels"]
                            if positive_counts[ch["circle"]]),F(0))
        assert 1-b["H"]-actual_increment >= F(12,7)*active_weight
        return {"target":t,"H":b["H"],"S0":b["S0"],"SK":b["SK"],"SW":b["SW"],
                "increment":actual_increment,"final":b["H"]+actual_increment,
                "channels":b["channels"],"selected_counts":list(selected_counts.values()),
                "positive_counts":list(positive_counts.values()),"selected_rows":by_source}

graphs = {q:ActualGraph(q) for q in (4,6,8,16)}
fixtures = [
    ("formal_double_dead",4,[0,10,9,11,12,13,14],[(1,2),(3,4),(5,6),(7,8)],(),0,0,"2","5/2"),
    ("formal_double_live",4,[0,11,10,9,12,13,14],[(1,2),(3,4),(5,6),(7,8)],(),8,8,"2","21/8"),
    ("weak_mixed_two",4,[0,8,7,11,12,13,10],[(1,2),(3,4),(5,6),(9,14)],(),2,2,"1","17/8"),
    ("R43_28_L9",6,[0,8,7,11,12,13,14,9,10],[(1,2),(3,4),(5,6),(15,16)],(),4,4,"2","16/5"),
    ("weak_B_two",8,[0,8,11,12,13,14,15],[(1,2),(3,4),(5,6),(9,16)],[(7,17,10,18)],2,4,"24/13","24/13"),
    ("C_retained_C4",16,[0,8,7,*range(11,21),9,10],[(1,2),(3,4),(5,6),(21,22)],[(23,24,25,26)],4,4,"17/9","20/9"),
]
rows = []
targets = {}
for name,q,Q,M,E,dp,ae,K,W in fixtures:
    g=graphs[q]
    s=g.source(Q,M,E)
    p=g.profile(s)
    rec=g.recipe(s)
    assert p["K"]==F(K) and p["W"]==F(W)
    assert len(rec["pools"])==dp and len(rec["exits"])==ae
    reverse=g.source(Q[::-1],M,E)
    assert reverse!=s
    assert g.profile(reverse)["W"]==p["W"]
    assert g.recipe(reverse)["exits"]==rec["exits"]
    rows.append({"name":name,"q":q,"source":s,"r":p["r"],"D":p["D"],"K":p["K"],"W":p["W"],
                 "formal_signatures":rec["signatures"],"pool_count":dp,"exit_count":ae,"recipe":rec["case"]})
    for t in rec["exits"]:
        targets[(q,t)]=g.audit_target(t)
assert any(len(t["channels"]) > 1 for t in targets.values())
assert any(len(t["channels"]) > 1 and all(c["qualified_directions"]>0 for c in t["channels"]) for t in targets.values())
assert all(t["increment"]==0 for t in targets.values())  # These are interface controls, not overload witnesses.
summary = {
    "reviewed_manuscript_sha256":EXPECTED,
    "scope":"Six named actual row interfaces, their actual repair columns, every inverse slot and complete row normalization at those columns; no graph-order enumeration and no infinite theorem inferred from these finite checks.",
    "rows":rows,
    "repair_columns":len(targets),
    "qualified_inverse_directions":sum(len(graphs[q].baseline(t)["slots"]) for q,t in targets),
    "complete_profile_counts":ActualGraph.profile.cache_info().currsize,
    "maximum_selected_count_one_actual_circle":max(max(t["selected_counts"]) for t in targets.values()),
    "actual_positive_withdrawal_columns":sum(t["increment"]>0 for t in targets.values()),
    "columns":list(targets.values()),
}
assert sha256(MANUSCRIPT.read_bytes()).hexdigest()==EXPECTED
print(json.dumps(summary,ensure_ascii=False,indent=2,default=lambda x:str(x) if isinstance(x,F) else list(x)))


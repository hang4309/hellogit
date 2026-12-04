#!/usr/bin/env python3
"""Independent ROUND48 named-control verifier; no prior verifier is imported.

Inputs: original R21/R25/R36 definitions and the public fixed carrier and
three named controls supplied to this fresh-context verifier.  All arithmetic
is exact.  Rotation of a long cycle is identified, reversal is distinct.
The results are finite evidence and do not prove an all-q theorem or the
arbitrary-n Narayanan conjecture.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
import gzip
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import sys


def edge(a, b):
    return tuple(sorted((a, b)))


def cycle(c):
    c = tuple(c)
    if not c or len(set(c)) != len(c):
        raise ValueError("cycle must have distinct vertices")
    i = c.index(min(c))
    return c[i:] + c[:i]


def reverse(c):
    return cycle(tuple(reversed(c)))


def undirected_cycle(c):
    return min(cycle(c), reverse(c))


def support(c):
    return tuple(sorted(c))


def cycle_edges(c):
    return tuple(sorted(edge(c[i], c[(i + 1) % len(c)]) for i in range(len(c))))


def jsonable(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, (Source, Target)):
        return x.data()
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [jsonable(v) for v in x]
    if isinstance(x, (set, frozenset)):
        return [jsonable(v) for v in sorted(x)]
    return x


def jdump(x):
    return json.dumps(jsonable(x), ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(x):
    return hashlib.sha256(jdump(x).encode()).hexdigest()


@dataclass(frozen=True, order=True)
class Source:
    odds: tuple
    evens: tuple
    matching: tuple

    def data(self):
        return {"odds": self.odds, "evens": self.evens, "matching": self.matching}

    def sid(self):
        return digest(self.data())


@dataclass(frozen=True, order=True)
class Target:
    root: int
    odds: tuple
    evens: tuple
    matching: tuple

    def data(self):
        return {"root": self.root, "odds": self.odds, "evens": self.evens, "matching": self.matching}

    def tid(self):
        return digest(self.data())


def source(odds, evens=(), matching=()):
    return Source(tuple(sorted(cycle(c) for c in odds)),
                  tuple(sorted(cycle(c) for c in evens)),
                  tuple(sorted(edge(*p) for p in matching)))


def target(root, odds, evens, matching):
    return Target(root, tuple(sorted(cycle(c) for c in odds)),
                  tuple(sorted(cycle(c) for c in evens)),
                  tuple(sorted(edge(*p) for p in matching)))


class Graph:
    def __init__(self, q):
        if q < 2 or q % 2:
            raise ValueError("public carrier requires even q>=2")
        self.q = q
        self.ordinary = tuple(range(11, 11 + q))
        self.satellites = tuple(tuple(range(11 + q + 5*j, 16 + q + 5*j)) for j in range(4))
        self.n = 31 + q
        self.vertices = frozenset(range(self.n))
        es = set()
        for path in ((0,1,2,3,4), (4,5,6,0), (4,7,8,0), (4,9,10,0)):
            es.update(edge(a,b) for a,b in zip(path,path[1:]))
        es.update((edge(5,8), edge(7,9), edge(6,10), edge(5,7)))
        es.update(edge(a,b) for a,b in combinations(self.ordinary,2))
        es.update(edge(a,b) for a in self.ordinary for b in range(11))
        for sat in self.satellites:
            es.update(cycle_edges(sat))
            es.add(edge(0,sat[0]))
        self.edges = frozenset(es)
        self.adj = {v: frozenset(w for p in es if v in p for w in p if w != v)
                    for v in self.vertices}
        self.metric_cache = {}
        self.pool_cache = {}
        self._even_cache = {}
        self._tour_cache = {}
        if len(self.reachable(0)) != self.n:
            raise AssertionError("carrier F is not connected")

    def has(self, a, b):
        return a != b and edge(a,b) in self.edges

    def reachable(self, start, allowed=None, removed=frozenset()):
        if allowed is None:
            allowed = self.vertices
        seen, stack = {start}, [start]
        while stack:
            v=stack.pop()
            for w in self.adj[v]:
                if w in allowed and w not in seen and edge(v,w) not in removed:
                    seen.add(w); stack.append(w)
        return frozenset(seen)

    def bridges_and_components(self):
        bridges = frozenset(p for p in self.edges
                            if p[1] not in self.reachable(p[0],removed=frozenset((p,))))
        remaining=set(self.vertices); components=[]
        while remaining:
            c=self.reachable(min(remaining),removed=bridges)
            components.append(tuple(sorted(c))); remaining.difference_update(c)
        return tuple(sorted(bridges)), tuple(sorted(components))

    def valid_cycle(self, c):
        return len(c)>=3 and len(set(c))==len(c) and all(self.has(*p) for p in cycle_edges(c))

    def induced_cycle(self, u):
        u=frozenset(u)
        if len(u)<3 or any(len(self.adj[v]&u)!=2 for v in u):
            return None
        start=min(u); path=[start]; prev=None; cur=start
        while True:
            choices=sorted((self.adj[cur]&u)-({prev} if prev is not None else set()))
            nxt=choices[0]
            if nxt==start:
                break
            if nxt in path:
                return None
            path.append(nxt); prev,cur=cur,nxt
        if len(path)!=len(u):
            return None
        return undirected_cycle(path)

    def induced_odd_cycles(self):
        found={}
        for start in sorted(self.vertices):
            def visit(path, used):
                last=path[-1]
                for nxt in sorted(self.adj[last]):
                    if nxt<=start or nxt in used:
                        continue
                    hits=self.adj[nxt]&used
                    if hits==frozenset((last,)):
                        visit(path+(nxt,),used|{nxt})
                    elif len(path)>=2 and hits==frozenset((last,start)):
                        c=path+(nxt,)
                        if len(c)>=5 and len(c)%2:
                            canonical=self.induced_cycle(c)
                            if canonical is None:
                                raise AssertionError("induced-path closure failed degree test")
                            found[support(c)]=canonical
            visit((start,),frozenset((start,)))
        return tuple(sorted(found.values(),key=support))

    def validate(self, obj, r25=False):
        used=[]
        if isinstance(obj,Target):
            used.append(obj.root)
        else:
            if len(obj.odds)<5 or len(obj.odds)%2!=1:
                raise AssertionError("original R21 odd-count domain violated")
        for c in obj.odds:
            if len(c)%2!=1 or not self.valid_cycle(c):
                raise AssertionError("invalid actual odd cycle")
            if r25 and (len(c)<5 or self.induced_cycle(c) is None):
                raise AssertionError("original R25 induced-odd domain violated")
            used.extend(c)
        for c in obj.evens:
            if len(c)<4 or len(c)%2 or not self.valid_cycle(c):
                raise AssertionError("invalid actual long even cycle")
            used.extend(c)
        for p in obj.matching:
            if len(p)!=2 or not self.has(*p):
                raise AssertionError("invalid matching edge")
            used.extend(p)
        if r25 and obj.matching:
            raise AssertionError("R25 old matching is nonempty")
        if len(used)!=self.n or set(used)!=self.vertices:
            raise AssertionError("full-cover domain failed")
        return True

    def tours(self, vertices):
        vertices=tuple(sorted(vertices))
        if vertices in self._tour_cache:
            return self._tour_cache[vertices]
        if len(vertices)<4 or len(vertices)%2:
            return ()
        start=vertices[0]; allset=frozenset(vertices); out=[]
        def visit(path,remaining):
            if not remaining:
                if self.has(path[-1],start): out.append(path)
                return
            for nxt in sorted(self.adj[path[-1]]&remaining):
                visit(path+(nxt,),remaining-{nxt})
        visit((start,),allset-{start})
        self._tour_cache[vertices]=tuple(sorted(out))
        return self._tour_cache[vertices]

    def even_covers(self, vertices):
        vertices=tuple(sorted(vertices))
        if vertices in self._even_cache:
            return self._even_cache[vertices]
        if not vertices: return ((),)
        if len(vertices)%2: return ()
        anchor=vertices[0]; tail=vertices[1:]; allset=frozenset(vertices); out=[]
        for size in range(4,len(vertices)+1,2):
            for others in combinations(tail,size-1):
                chosen=(anchor,)+others
                cs=self.tours(chosen)
                if not cs: continue
                residual=allset-frozenset(chosen)
                rest=self.even_covers(residual)
                for c in cs:
                    for remainder in rest:
                        out.append(tuple(sorted((c,)+remainder)))
        result=tuple(sorted(set(out)))
        if len(result)!=len(out):
            raise AssertionError("duplicate cycle-cover enumeration")
        self._even_cache[vertices]=result
        return result

    def r25_component_covers(self, vertices, induced):
        vertices=frozenset(vertices)
        eligible=tuple(c for c in induced if set(c)<=vertices)
        out=[]
        for count in range(len(eligible)+1):
            for oddset in combinations(eligible,count):
                allodd=[v for c in oddset for v in c]
                if len(allodd)!=len(set(allodd)): continue
                remaining=vertices-set(allodd)
                if len(remaining)%2: continue
                for ec in self.even_covers(remaining):
                    for bits in product((0,1),repeat=count):
                        odd=tuple(sorted(reverse(c) if bit else c for c,bit in zip(oddset,bits)))
                        out.append((odd,ec))
        if len(out)!=len(set(out)):
            raise AssertionError("duplicate component source cover")
        return tuple(sorted(out))

    def deletion_matching(self, c, v):
        i=c.index(v); path=c[i+1:]+c[:i]
        return tuple(sorted(edge(path[j],path[j+1]) for j in range(0,len(path),2)))

    def pool(self, t):
        if t in self.pool_cache: return self.pool_cache[t]
        self.validate(t)
        u=tuple(sorted((t.root,)+tuple(v for p in t.matching for v in p)))
        failure=[]
        if len(u)<5 or len(u)%2!=1: failure.append("recovered support is not odd length >=5")
        c=self.induced_cycle(u)
        if c is None: failure.append("recovered induced graph is not one chordless cycle")
        if c is not None and self.deletion_matching(c,t.root)!=t.matching:
            failure.append("matching is not the consecutive deletion matching")
        if len(t.odds)+1<5 or (len(t.odds)+1)%2!=1:
            failure.append("reconstructed odd count outside original R25")
        for retained in t.odds:
            if len(retained)<5 or self.induced_cycle(retained) is None:
                failure.append("retained odd cycle is not eligible for original R25")
        if any(support(retained)<u for retained in t.odds):
            failure.append("recovered support fails original lexicographic selector")
        result={"is_pool":not failure,"recovered_support":u,"failure_reasons":failure}
        if not failure:
            s=source(t.odds+(c,),t.evens,())
            self.validate(s,r25=True)
            group={"selected_support":u,"retained_odds":t.odds,"retained_evens":t.evens}
            result.update({"group_id":digest(group),"group":group,
                           "recovered_cycle":c,"source_directions":(c,reverse(c))})
        self.pool_cache[t]=result
        return result

    def metrics(self, s):
        if s in self.metric_cache: return self.metric_cache[s]
        self.validate(s)
        if not s.matching: raise AssertionError("I source has no borrowed pair")
        m=len(s.matching); ends=tuple(v for p in s.matching for v in p)
        phi=sum((F(len(c),2*(len(c)-1)) for c in s.evens),F(0))
        channels=[]; all_edges={}; operation_records=[]; K=F(0); W=F(0)
        for channel,q in enumerate(s.odds):
            L=len(q); r=sum(not self.has(x,y) for x in q for y in ends)
            A=phi+F(L+1,2*L); beta=F(1,4*L)/A
            k=max(F(0),F(m)-F(r,L))/A
            local_edges={}; local_ops=[]
            for root_index,v in enumerate(q):
                path=q[root_index+1:]+q[:root_index]
                for p in s.matching:
                    for pattern,ordered_pair in enumerate((p,tuple(reversed(p)))):
                        a,b=ordered_pair
                        needed=(edge(path[-1],a),edge(b,path[0]))
                        missing=tuple(e for e in needed if e not in self.edges)
                        base=cycle(path+(a,b))
                        for direction,rr in enumerate((base,reverse(base))):
                            rec={"channel":channel,"old_cycle":q,"root":v,
                                 "borrowed_pair":p,"pattern":pattern,
                                 "ordered_pair":ordered_pair,"output_direction":direction,
                                 "required_cross_edges":needed,"missing_cross_edges":missing,
                                 "legal":not missing,"output_even_cycle":rr}
                            if not missing:
                                t=target(v,s.odds[:channel]+s.odds[channel+1:],s.evens+(rr,),
                                         tuple(x for x in s.matching if x!=p))
                                self.validate(t)
                                if t in all_edges:
                                    raise AssertionError("two operation identities produced the same actual I edge")
                                ed={"target":t,"beta":beta,"channel":channel,"root":v,
                                    "borrowed_pair":p,"pattern":pattern,
                                    "output_direction":direction,"output_even_cycle":rr}
                                all_edges[t]=ed; local_edges[t]=ed
                                rec["target_id"]=t.tid()
                            local_ops.append(rec); operation_records.append(rec)
            degree=len(local_edges); actual=degree*beta
            channels.append({"channel":channel,"cycle":q,"length":L,"r_G":r,
                             "matching_size":m,"Phi_old_E":phi,"A":A,"beta":beta,
                             "K_contribution":k,"actual_I_degree":degree,"actual_I_mass":actual,
                             "legal_counts_by_root":{v:sum(ed["root"]==v for ed in local_edges.values()) for v in q},
                             "formal_operation_count":len(local_ops)})
            K+=k; W+=actual
        if W<K:
            raise AssertionError("actual complete I mass is below original K lower bound")
        result={"source":s,"source_id":s.sid(),"channels":channels,"K":K,"W":W,
                "qualified_original_K":K>=1,"actual_I_degree":len(all_edges),
                "edges":all_edges,"operations":operation_records}
        self.metric_cache[s]=result
        return result


T_SUPPORT=tuple(sorted((0,8,7,9,10)))
U_SUPPORT=tuple(sorted((4,5,6,10,9)))
V_SUPPORT=tuple(sorted((5,6,10,9,7)))
ACTIVE_RULE={
    (T_SUPPORT,8):("T8",edge(7,9)),
    (T_SUPPORT,9):("T9",edge(7,8)),
    (U_SUPPORT,6):("U6",edge(9,10)),
    (U_SUPPORT,10):("U10",edge(5,6)),
    (V_SUPPORT,6):("V6",edge(9,10)),
    (V_SUPPORT,9):("V9",edge(5,7)),
}


def source_public_metrics(metrics):
    return {k:v for k,v in metrics.items() if k not in ("edges","operations")}


def candidate_row(g,s):
    met=g.metrics(s); active={}; active_kinds={}; repairs={}
    for t,ed in met["edges"].items():
        p=g.pool(t)
        rule=ACTIVE_RULE.get((p["recovered_support"],t.root)) if p["is_pool"] else None
        if rule is not None:
            active[t]=ed
            active_kinds[rule[0]]=(t.root,rule[1])
    for t,ed in met["edges"].items():
        kinds=tuple(sorted(kind for kind,(v,p) in active_kinds.items()
                           if ed["root"]==v and ed["borrowed_pair"]==p))
        if kinds: repairs[t] = (ed,kinds)
    overlap=set(active)&set(repairs)
    if overlap:
        raise AssertionError("candidate repair edges overlap its withdrawn active pool edges")
    if len(active_kinds)>1:
        raise RuntimeError("PUBLIC RULE AMBIGUITY: one actual row has multiple active types: "+jdump(active_kinds))
    if active and not repairs:
        raise AssertionError("active row has no actual repair edge")
    loss=sum((ed["beta"]/met["W"] for ed in active.values()),F(0)) if met["W"] else F(0)
    increment=loss/len(repairs) if repairs else F(0)
    if met["qualified_original_K"] and met["W"]<1:
        raise AssertionError("qualified original row cannot be normalized to one")
    return {"active":active,"active_kinds":active_kinds,"repairs":repairs,
            "loss_once":loss,"increment_per_repair":increment,
            "repair_pool_memberships":{t.tid():g.pool(t) for t in repairs},
            "row_total_before":F(1) if met["qualified_original_K"] else None,
            "row_total_after":F(1)-loss+len(repairs)*increment if met["qualified_original_K"] else None}


def candidate_public(cand):
    return {"active_types":cand["active_kinds"],"active_edge_count":len(cand["active"]),
            "active_target_ids":tuple(sorted(t.tid() for t in cand["active"])),
            "repair_edge_count":len(cand["repairs"]),
            "repair_target_ids":tuple(sorted(t.tid() for t in cand["repairs"])),
            "loss_once":cand["loss_once"],"increment_per_repair":cand["increment_per_repair"],
            "repair_pool_memberships":cand["repair_pool_memberships"],
            "row_total_before":cand["row_total_before"],"row_total_after":cand["row_total_after"]}


class Ledger:
    def __init__(self,path):
        self.path=path
        self.raw=path.open("wb")
        self.z=gzip.GzipFile(filename="",mode="wb",fileobj=self.raw,mtime=0)
        self.count=0
    def add(self,record):
        self.z.write((jdump(record)+"\n").encode());self.count+=1
    def close(self):
        self.z.close();self.raw.close()
        return {"file":self.path.name,"records":self.count,
                "sha256":hashlib.sha256(self.path.read_bytes()).hexdigest(),"bytes":self.path.stat().st_size}


def control_A(out):
    g=Graph(2); induced=g.induced_odd_cycles(); bridges,components=g.bridges_and_components()
    ledger=Ledger(out/"control_A_full_source_ledger.jsonl.gz")
    cover_ledger=Ledger(out/"control_A_residual_covers.jsonl.gz")
    component_options=[g.r25_component_covers(comp,induced) for comp in components]
    source_ids=set(); groups=defaultdict(set); source_counts=Counter(); signatures=Counter()
    source_families=set()
    for cc in product(*component_options):
        odds=tuple(c for part in cc for c in part[0]); evens=tuple(c for part in cc for c in part[1])
        if len(odds)<5 or len(odds)%2!=1: continue
        s=source(odds,evens,());g.validate(s,r25=True)
        if s.sid() in source_ids: raise AssertionError("duplicate full R25 source")
        source_ids.add(s.sid());chosen=min(s.odds,key=support);chosen_u=support(chosen)
        retained=tuple(c for c in s.odds if c!=chosen)
        group={"selected_support":chosen_u,"retained_odds":retained,"retained_evens":s.evens}
        gid=digest(group);groups[gid].add(chosen);source_counts[chosen_u]+=1
        signatures[(len(s.odds),tuple(sorted(len(c) for c in s.evens)))]+=1
        source_families.add((tuple(sorted(support(c) for c in s.odds)),s.evens))
        deletion_targets=[]
        for v in chosen:
            t=target(v,retained,s.evens,g.deletion_matching(chosen,v))
            p=g.pool(t)
            if not p["is_pool"] or p["group_id"]!=gid:
                raise AssertionError("full original source deletion failed independent pool reconstruction")
            deletion_targets.append(t)
        ledger.add({"source_id":s.sid(),"source":s,"group_id":gid,"selected_support":chosen_u,
                    "all_vertices_covered_exactly_once":True,"source_domain":"original R25",
                    "actual_deletion_targets":deletion_targets})
    if any(len(ds)!=2 for ds in groups.values()):
        raise AssertionError("actual group did not consist of exactly two selected directions")
    core_vertices=frozenset(range(13)); core=[c for c in induced if set(c)<=core_vertices]
    core_records=[];direct_source_families=set()
    satellite_supports=tuple(sorted(support(c) for c in induced if not set(c)<=core_vertices))
    for c in core:
        u=support(c);residual=core_vertices-set(c);covers=g.even_covers(residual)
        residual_edges=tuple(sorted(p for p in g.edges if set(p)<=residual))
        by_lengths=Counter(tuple(sorted(len(r) for r in ec)) for ec in covers)
        for ec in covers:
            cover_ledger.add({"selected_support":u,"selected_undirected_cycle":c,
                              "residual_vertices":tuple(sorted(residual)),"actual_directed_even_cover":ec,
                              "actual_even_cycle_edges":tuple(cycle_edges(r) for r in ec)})
            direct_source_families.add((tuple(sorted((u,)+satellite_supports)),ec))
        core_records.append({"support":u,"canonical_cycle":c,"two_directions":(c,reverse(c)),
                             "residual_vertices":tuple(sorted(residual)),"residual_edges":residual_edges,
                             "actual_directed_residual_cover_count":len(covers),
                             "cover_counts_by_even_lengths":{str(k):v for k,v in sorted(by_lengths.items())},
                             "full_original_source_count":source_counts[u],
                             "full_group_count":source_counts[u]//2})
    if direct_source_families!=source_families:
        raise AssertionError("full component source enumeration differs from core-support residual reconstruction")
    return {"q":2,"n":g.n,"edges":tuple(sorted(g.edges)),"connected":True,
            "all_induced_odd_supports_length_at_least_five":[{"support":support(c),"cycle":c} for c in induced],
            "bridges":bridges,"bridge_deleted_components":components,
            "component_actual_cover_counts":[{"vertices":comp,"count":len(opts)} for comp,opts in zip(components,component_options)],
            "full_R25_source_count":len(source_ids),"full_R25_group_count":len(groups),
            "full_source_spectra":{str(k):v for k,v in sorted(signatures.items())},
            "core_support_residuals":core_records,
            "full_original_domain_matches_core_residual_reconstruction":True,
            "ledgers":[ledger.close(),cover_ledger.close()]}


def control_B(out):
    g=Graph(6);o=g.ordinary
    q=(10,o[0],1,2,3,4)+o[1:]
    s=source((q,)+g.satellites,(),((7,9),(0,8),(5,6)))
    met=g.metrics(s)
    ledger=Ledger(out/"control_B_full_I_operations.jsonl.gz")
    for rec in met["operations"]: ledger.add(rec)
    columns=[];root10=defaultdict(list);pool_counts=Counter()
    for t,ed in sorted(met["edges"].items()):
        p=g.pool(t)
        rec={"target_id":t.tid(),"target":t,"operation":{k:v for k,v in ed.items() if k!="target"},"pool":p}
        columns.append(rec)
        if p["is_pool"]:pool_counts[p["recovered_support"]]+=1
        if t.root==10:root10[ed["borrowed_pair"]].append(rec)
    tledger=Ledger(out/"control_B_actual_targets.jsonl.gz")
    for rec in columns:tledger.add(rec)
    cand=candidate_row(g,s)
    return {"q":6,"n":g.n,"ordinary_label_convention":"o1=11,...,oq=10+q",
            "source_metrics":source_public_metrics(met),"formal_operation_count":len(met["operations"]),
            "actual_pool_edge_counts_by_support":{str(k):v for k,v in sorted(pool_counts.items())},
            "root10_every_borrowed_pair":{str(p):recs for p,recs in sorted(root10.items())},
            "candidate_row":candidate_public(cand),"ledgers":[ledger.close(),tledger.close()]}


def control_C(out):
    g=Graph(4);o=g.ordinary
    original_q=(6,0,8,o[1],2,3,4)+o[2:]
    original_s=source((original_q,)+g.satellites,(),((5,7),(9,10),(1,o[0])))
    r=(0,8,o[1],2,3,4)+o[2:]+(9,10)
    t=target(6,g.satellites,(r,),((5,7),(1,o[0])))
    g.validate(t);g.validate(original_s)
    Et=t.evens;phi=sum((F(len(rr),2*(len(rr)-1)) for rr in Et),F(0))
    records=[];actual_sources=set();S0=F(0);SK=F(0);SW=F(0);H=F(0);increment=F(0);withdraw=F(0)
    inverse_ledger=Ledger(out/"control_C_full_inverse_ledger.jsonl.gz")
    operations_ledger=Ledger(out/"control_C_all_inverse_row_operations.jsonl.gz")
    edges_ledger=Ledger(out/"control_C_all_inverse_row_targets.jsonl.gz")
    even_summaries=[]
    for rr in Et:
        length=len(rr);beta=F(1,4*(length-1))/phi;b=0;qualified=0
        epsilon=tuple(int(g.has(t.root,v)) for v in rr)
        for i in range(length):
            block=edge(rr[i],rr[(i+1)%length])
            path=tuple(rr[(i+2+j)%length] for j in range(length-2))
            needed=(edge(t.root,path[0]),edge(path[-1],t.root))
            missing=tuple(e for e in needed if e not in g.edges)
            structural=not missing
            if structural:b+=1
            oldbase=cycle((t.root,)+path)
            for direction,oldq in enumerate((oldbase,reverse(oldbase))):
                rec={"actual_even_cycle":rr,"block_index":i,"borrowed_block":block,
                     "old_direction":direction,"old_odd_cycle":oldq,"root_cross_edges":needed,
                     "missing_root_cross_edges":missing,"structurally_usable":structural,
                     "formal_slot_beta":beta}
                if not structural:
                    S0+=beta;rec.update({"status":"structurally unavailable","baseline":F(0),"increment":F(0)})
                else:
                    s=source(t.odds+(oldq,),tuple(x for x in Et if x!=rr),t.matching+(block,))
                    if s in actual_sources:raise AssertionError("duplicate actual inverse source identity")
                    actual_sources.add(s);met=g.metrics(s)
                    if t not in met["edges"] or met["edges"][t]["beta"]!=beta:
                        raise AssertionError("actual inverse did not regenerate this exact directed target")
                    cand=candidate_row(g,s)
                    base=F(0);inc=F(0);wd=F(0)
                    if met["qualified_original_K"]:
                        qualified+=1;base=beta/met["W"];H+=base;SW+=beta-base
                        if t in cand["repairs"]:inc=cand["increment_per_repair"]
                        if t in cand["active"]:wd=base
                        increment+=inc;withdraw+=wd
                        status="qualified and incremented here" if inc else "qualified, unchanged here"
                    else:
                        SK+=beta;status="excluded by original K gate"
                    rec.update({"source_id":s.sid(),"source":s,"metrics":source_public_metrics(met),
                                "candidate":candidate_public(cand),"status":status,
                                "baseline":base,"increment":inc,"withdrawal":wd})
                    for op in met["operations"]:
                        operations_ledger.add({"source_id":s.sid(),**op})
                    for ot,ed in sorted(met["edges"].items()):
                        edges_ledger.add({"source_id":s.sid(),"target_id":ot.tid(),"target":ot,
                                          "operation":{k:v for k,v in ed.items() if k!="target"},
                                          "pool":g.pool(ot),"active_withdrawal":ot in cand["active"],
                                          "selected_repair":ot in cand["repairs"]})
                records.append(rec);inverse_ledger.add(rec)
        even_summaries.append({"actual_even_cycle":rr,"length":length,"Phi_target_E":phi,
                               "beta":beta,"root_adjacency_word":epsilon,"structurally_usable_blocks":b,
                               "qualified_inverse_directions":qualified})
    if H+S0+SK+SW!=1:
        raise AssertionError("complete four-part column budget is not exactly one")
    pool=g.pool(t);new_aggregate=F(1) if pool["is_pool"] and (pool["recovered_support"],t.root) in ACTIVE_RULE else F(0)
    final=H-withdraw+increment+new_aggregate
    residual=1-final
    om=g.metrics(original_s);oc=candidate_row(g,original_s)
    return {"q":4,"n":g.n,"ordinary_label_convention":"o0=11,...,o(q-1)=10+q",
            "receiving_target":t,"receiving_target_id":t.tid(),"receiving_pool_test":pool,
            "specified_old_source_metrics":source_public_metrics(om),"specified_old_source_candidate":candidate_public(oc),
            "all_actual_even_cycles":even_summaries,"formal_inverse_direction_slots":len(records),
            "actual_inverse_direction_count":len(actual_sources),
            "inverse_status_counts":dict(sorted(Counter(rec["status"] for rec in records).items())),
            "H":H,"S0":S0,"SK":SK,"SW":SW,"budget_identity":H+S0+SK+SW,
            "selected_increment":increment,"withdrawal_here":withdraw,"new_aggregate_here":new_aggregate,
            "final_column_load":final,"final_residual":residual,"within_capacity":final<=1,
            "actual_inverse_records":[rec for rec in records if rec["structurally_usable"]],
            "ledgers":[inverse_ledger.close(),operations_ledger.close(),edges_ledger.close()]}


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    script=Path(__file__).resolve()
    result={"scope":"Only the three named finite controls A(q=2), B(q=6), C(q=4); no q or graph-order sweep.",
            "limitations":"No all-q theorem and no proof of the arbitrary-n Narayanan conjecture.",
            "verifier_script":str(script),"verifier_sha256":hashlib.sha256(script.read_bytes()).hexdigest(),
            "arithmetic":"Python standard-library Fraction; all rational output is exact.",
            "orientation_convention":"Rotation identified, reversal separate, 2-cycle one orientation; odd/even families unlabelled.",
            "source_definitions":["research/NARAYANAN_01_ROUND21.md","research/NARAYANAN_01_ROUND25.md","research/NARAYANAN_01_ROUND36.md"],
            "candidate_supports":{"T":T_SUPPORT,"U":U_SUPPORT,"V":V_SUPPORT}}
    for name,fn in (("A",control_A),("B",control_B),("C",control_C)):
        print("Running named control "+name,flush=True)
        result[name]=fn(args.out)
        (args.out/("control_"+name+"_summary.json")).write_text(json.dumps(jsonable(result[name]),ensure_ascii=False,sort_keys=True,indent=2)+"\n")
        print("Completed named control "+name,flush=True)
    (args.out/"verification_results.json").write_text(json.dumps(jsonable(result),ensure_ascii=False,sort_keys=True,indent=2)+"\n")
    manifest=[]
    for p in sorted(args.out.iterdir()):
        if p.is_file() and p.name!="SHA256SUMS.txt":
            manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name)
    (args.out/"SHA256SUMS.txt").write_text("\n".join(manifest)+"\n")
    print(json.dumps({"A_sources":result["A"]["full_R25_source_count"],
                      "A_groups":result["A"]["full_R25_group_count"],
                      "B_K":str(result["B"]["source_metrics"]["K"]),
                      "B_W":str(result["B"]["source_metrics"]["W"]),
                      "C_H":str(result["C"]["H"]),"C_S0":str(result["C"]["S0"]),
                      "C_SK":str(result["C"]["SK"]),"C_SW":str(result["C"]["SW"]),
                      "C_increment":str(result["C"]["selected_increment"]),
                      "C_final":str(result["C"]["final_column_load"]),
                      "C_residual":str(result["C"]["final_residual"])}),flush=True)


if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Independent R53 V1 control: one e=28 graph, three complete receivers.

No author checker or old geometry implementation is imported. Original K,
complete W, every physical inverse slot and every actual pool loss are
computed from the literal graph and I operation. No graph-order sweep.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EXPECTED_DRAFT = "f845586be56d291ad2cac23621e23b099a8f7876f6261348676747dfd98f78ca"
E_LENGTH = 28
CORE = frozenset(range(12))
X = 11
ORDINARY = tuple(range(12, 12 + E_LENGTH - 3))
OSET = frozenset(ORDINARY)
SAT = tuple(tuple(range(37+5*i, 42+5*i)) for i in range(4))
N = 57
ADJ = [set() for _ in range(N)]


def edge(a, b):
    return min(a, b), max(a, b)


def add(a, b):
    assert a != b
    ADJ[a].add(b)
    ADJ[b].add(a)


def cyc_edges(c):
    return tuple(edge(c[i-1], c[i]) for i in range(len(c)))


def canon(c):
    c = tuple(c)
    j = c.index(min(c))
    return c[j:] + c[:j]


def canon_evens(E):
    return tuple(sorted((canon(c) for c in E), key=lambda c: (len(c), c)))


def source(c, E, M):
    return canon(c), canon_evens(E), tuple(sorted(edge(*p) for p in M))


def target(v, E, M):
    return v, canon_evens(E), tuple(sorted(edge(*p) for p in M))


def setup():
    for p in ((0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
              (4,7),(7,8),(8,0),(4,9),(9,10),(10,0),
              (5,8),(7,9),(6,10),(5,7),(6,8),(X,0),(X,5),(X,10)):
        add(*p)
    for a,b in combinations(ORDINARY,2):
        add(a,b)
    for a in ORDINARY:
        for b in CORE:
            add(a,b)
    for c in SAT:
        for p in cyc_edges(c):
            add(*p)
        add(c[0],0)


def legal_cycle(c):
    return len(c) == len(set(c)) and all(b in ADJ[a] for a,b in cyc_edges(c))


def channel_stats(c, M, E):
    L = len(c)
    m = len(M)
    phi = sum((Q(len(r), 2*(len(r)-1)) for r in E), Q(0))
    A = phi + Q(L+1, 2*L)
    r = sum(a not in ADJ[v] for v in c for p in M for a in p)
    legal_patterns = 0
    double_missing = 0
    for j in range(L):
        a,b = c[j-1],c[(j+1)%L]
        for x,y in M:
            for u,v in ((x,y),(y,x)):
                present_a = u in ADJ[a]
                present_b = v in ADJ[b]
                legal_patterns += present_a and present_b
                double_missing += not present_a and not present_b
    D = 2*legal_patterns
    assert D == 4*(L*m-r)+2*double_missing
    K = max(Q(0), m-Q(r,L))/A
    W = Q(D,4*L)/A
    assert W >= K
    return {"length":L,"r":r,"J":double_missing,"D":D,"A":A,"K":K,"W":W}


@lru_cache(None)
def stats(s):
    c,E,M = s
    parts = [set(c),*[set(r) for r in E],*[set(p) for p in M],*[set(q) for q in SAT]]
    assert sum(map(len,parts)) == N and set.union(*parts) == set(range(N))
    assert legal_cycle(c) and all(legal_cycle(r) for r in E)
    assert all(b in ADJ[a] for a,b in M)
    channels = tuple(channel_stats(q,M,E) for q in (c,*SAT))
    assert all(z["K"] == z["W"] == z["D"] == 0 for z in channels[1:])
    return {"K":sum(z["K"] for z in channels),"W":sum(z["W"] for z in channels),
            "D":sum(z["D"] for z in channels),"channels":channels}


@lru_cache(None)
def outputs(s):
    c,E,M = s
    ans = []
    for j,v in enumerate(c):
        path = c[j+1:]+c[:j]
        for p in M:
            rest = tuple(z for z in M if z != p)
            for a,b in (p,p[::-1]):
                if a not in ADJ[path[-1]] or path[0] not in ADJ[b]:
                    continue
                new = path+(a,b)
                for d in (canon(new),canon(new[::-1])):
                    ans.append((target(v,(*E,d),rest),p))
    assert len(ans) == stats(s)["D"]
    assert len({t for t,_ in ans}) == len(ans)
    return tuple(ans)


def pool_support(t):
    v,E,M = t
    U = {v}|{a for p in M for a in p}
    if not U <= CORE or len(U) < 5 or len(U)%2 == 0:
        return None
    if any(len(ADJ[a]&U) != 2 for a in U):
        return None
    # Recover the actual induced path and its unique alternating matching.
    V = U-{v}
    ends = sorted(a for a in V if len(ADJ[a]&V)==1)
    if len(ends)!=2 or any(a not in ADJ[v] for a in ends):
        return None
    path = [ends[0]]
    while len(path)<len(V):
        nxt = (ADJ[path[-1]]&V)-set(path)
        if len(nxt)!=1:
            return None
        path.append(next(iter(nxt)))
    if {edge(path[i],path[i+1]) for i in range(0,len(path),2)} != set(M):
        return None
    assert tuple(sorted(U)) < min(tuple(sorted(q)) for q in SAT)
    return tuple(sorted(U))


def h_new(t):
    U = pool_support(t)
    if U is None:
        return Q(0)
    v,E,M = t
    if sorted(map(len,E)) != [4,E_LENGTH]:
        return Q(0)
    c4 = next(c for c in E if len(c)==4)
    if len(set(c4)&CORE)!=1:
        return Q(0)
    # At e=28 the R52 ordinary-C4 e>=30 domain is not active. The older
    # all-long/five-circle domains have a different profile. Empty-pool
    # domains have no occupied edge and cause no positive withdrawal.
    allocations = {
        (0,7,8,9,10): {9:Q(1),10:Q(1)},
        (4,5,6,9,10): {9:Q(1),10:Q(1)},
        (5,6,7,9,10): {7:Q(3,4),9:Q(3,4),10:Q(1,2)},
        (6,7,8,9,10): {6:Q(1),8:Q(1)},
    }
    assert len(U)==5  # All three named columns have two target pairs.
    return allocations[U].get(v,Q(0)) if U in allocations else Q(2,len(U))


@lru_cache(None)
def ledger(t):
    v,E,M = t
    A = sum((Q(len(r),2*(len(r)-1)) for r in E),Q(0))
    entries = []
    H=S0=SK=SW=Q(0)
    seen = set()
    for ri,R in enumerate(E):
        w = Q(1,4*(len(R)-1))/A
        for j in range(len(R)):
            p = edge(R[j],R[(j+1)%len(R)])
            path = tuple(R[(j+k)%len(R)] for k in range(2,len(R)))
            valid = path[0] in ADJ[v] and path[-1] in ADJ[v]
            if not valid:
                S0 += 2*w
                entries.append({"circle_index":ri,"circle_length":len(R),"block":p,
                                "legal":False,"directions":2,"raw_weight_per_direction":w})
                continue
            oldE = E[:ri]+E[ri+1:]
            c = (v,)+path
            for q in (canon(c),canon(c[::-1])):
                s = source(q,oldE,(*M,p))
                assert s not in seen
                seen.add(s)
                z = stats(s)
                admitted = z["K"]>=1
                f = w/z["W"] if admitted else Q(0)
                if admitted:
                    H+=f; SW+=w-f
                else:
                    SK+=w
                entries.append({"circle_index":ri,"circle_length":len(R),"block":p,
                                "legal":True,"source":s,"K":z["K"],"W":z["W"],
                                "channel_stats":z["channels"],"admitted":admitted,
                                "raw_weight":w,"baseline":f})
    assert H+S0+SK+SW==1
    return {"target":t,"A":A,"H":H,"S0":S0,"SK":SK,"SW":SW,"entries":tuple(entries)}


@lru_cache(None)
def loss_record(s):
    z = stats(s)
    assert z["K"]>=1
    ch = z["channels"][0]
    beta = Q(1,4*ch["length"])/ch["A"]
    f = beta/z["W"]
    losses = []
    for t,p in outputs(s):
        h = h_new(t)
        if h==0:
            continue
        H = ledger(t)["H"]
        assert H>=f>0
        rho = max(Q(0),H+h-1)/H
        assert 0<=rho<=h<=1
        losses.append({"target":t,"borrowed":p,"support":pool_support(t),"h":h,
                       "H":H,"rho":rho,"f":f,"loss":rho*f})
    return {"ell":sum((r["loss"] for r in losses),Q(0)),"pool_edges":tuple(losses),"c":f}


@lru_cache(None)
def repair(s):
    loss = loss_record(s)
    ell = loss["ell"]
    if ell==0:
        return {"class":"unchanged","exits":(),"increment_per_exit":Q(0),"loss":loss}
    c,E,M = s
    cq = set(c)&CORE
    ordinary_matching = sum(a in OSET for p in M for a in p)
    if len(c)==3 and len(cq)==1 and ordinary_matching==1:
        cls="A"
        v=next(iter(cq))
        mixed=[p for p in M if len(set(p)&OSET)==1]
        assert len(mixed)==1
        D=tuple(p for p in M if p!=mixed[0])
        endpoints=ADJ[v]&{a for p in D for a in p}
        assert len(endpoints)==2
        choices=tuple(p for p in D if set(p)&endpoints)
        assert len(choices)==2
        borrow=min(choices)
        exits=tuple(t for t,p in outputs(s) if t[0]==v and p==borrow)
        assert len(exits)==4 and ell<=4*loss["c"]
    elif len(c)==3 and len(cq)==2 and ordinary_matching==2:
        cls="B"
        ordinary_pairs=[p for p in M if set(p)<=OSET]
        assert len(ordinary_pairs)==1
        v=next(iter(set(c)&OSET))
        exits=tuple(t for t,p in outputs(s) if t[0]==v and p==ordinary_pairs[0])
        assert len(exits)==4 and ell<=8*loss["c"]
    elif len(c)==E_LENGTH-1 and len(E)==1 and len(E[0])==4 and len(set(E[0])&CORE)==1:
        cls="long"
        good={v for j,v in enumerate(c) if v in OSET and c[j-1] in OSET and c[(j+1)%len(c)] in OSET}
        assert len(good)>=E_LENGTH-22
        exits=tuple(t for t,p in outputs(s) if t[0] in good)
        assert len(exits)==4*len(M)*len(good)
        assert ell/len(exits)<=Q(7,E_LENGTH-22)*loss["c"]
    else:
        raise AssertionError(("positive-loss row missing from draft classification",s,loss))
    assert len(set(exits))==len(exits)
    assert all(pool_support(t) is None for t in exits)
    # Exactly one combined loss and one distribution, including two-support B rows.
    assert ell == sum((r["loss"] for r in loss["pool_edges"]),Q(0))
    return {"class":cls,"exits":exits,"increment_per_exit":ell/len(exits),"loss":loss}


def full_receiver(t, label):
    base = ledger(t)
    entries = []
    Delta = Q(0)
    arrivals = []
    for row in base["entries"]:
        rec=dict(row)
        if row.get("admitted"):
            policy=repair(row["source"])
            inc=policy["increment_per_exit"] if t in policy["exits"] else Q(0)
            rec.update({"repair_class":policy["class"],"ell":policy["loss"]["ell"],
                        "number_of_actual_pool_edges":len(policy["loss"]["pool_edges"]),
                        "number_of_exits":len(policy["exits"]),"increment":inc})
            Delta+=inc
            if inc:
                arrivals.append({"source":row["source"],"class":policy["class"],
                                 "increment":inc,"loss_record":policy["loss"]})
        entries.append(rec)
    assert base["H"]+Delta<=1
    return {**{k:v for k,v in base.items() if k!="entries"},"label":label,"Delta":Delta,
            "final_load":base["H"]+Delta,"remaining_capacity":1-base["H"]-Delta,
            "entries":entries,"arrivals":arrivals}


def to_json(o):
    if isinstance(o,Q):
        return str(o)
    raise TypeError(type(o).__name__)


def main():
    p=HERE/"draft_v1_reviewed.md"
    assert hashlib.sha256(p.read_bytes()).hexdigest()==EXPECTED_DRAFT
    setup()
    o=ORDINARY
    c4=(X,o[0],o[1],o[2])
    long=(1,o[3],2,o[4],3,o[5],4,o[6],5,o[7],6,*o[8:])
    assert len(long)==E_LENGTH and legal_cycle(long) and legal_cycle(c4)
    D=((0,8),(7,9))
    pool=target(10,(c4,long),D)
    assert pool_support(pool)==(0,7,8,9,10) and h_new(pool)==1
    A=source((10,o[1],o[2]),(long,),(*D,(X,o[0])))
    B=source((10,X,o[2]),(long,),(*D,(o[0],o[1])))
    assert stats(A)["channels"][0]["r"]==2 and stats(A)["D"]==28
    assert stats(A)["K"]==stats(A)["W"]==Q(63,32)
    assert stats(B)["channels"][0]["r"]==5 and stats(B)["channels"][0]["J"]==1
    assert stats(B)["D"]==18 and stats(B)["K"]==Q(9,8) and stats(B)["W"]==Q(81,64)
    PA,PB=repair(A),repair(B)
    assert PA["loss"]["ell"]==Q(1,7) and PB["loss"]["ell"]==Q(2,9)
    assert len(PA["loss"]["pool_edges"])==len(PB["loss"]["pool_edges"])==4
    assert PA["increment_per_exit"]==Q(1,28) and PB["increment_per_exit"]==Q(1,18)
    longs=[r["source"] for r in ledger(pool)["entries"] if r.get("admitted") and
           r["circle_length"]==E_LENGTH and r["block"]==edge(o[10],o[11])]
    assert len(longs)==2
    L=min(longs)
    PL=repair(L)
    assert PL["class"]=="long" and PL["loss"]["ell"]>0
    chosen_long=next(t for t in PL["exits"] if t[0]==o[15] and t[2]==tuple(sorted(D)))
    cols=[full_receiver(PA["exits"][0],"A"),full_receiver(PB["exits"][0],"B"),
          full_receiver(chosen_long,"long")]
    aa,bb,ll=cols
    w4=Q(9,128)
    assert aa["S0"]>=4*w4 and aa["Delta"]==Q(1,14)
    assert len(aa["arrivals"])==2 and {x["class"] for x in aa["arrivals"]}=={"A"}
    shortB=sum((r.get("baseline",Q(0)) for r in bb["entries"] if r["circle_length"]==4),Q(0))
    assert shortB==Q(9,28) and bb["Delta"]==Q(1,9)
    assert len(bb["arrivals"])==2 and {x["class"] for x in bb["arrivals"]}=={"B"}
    assert bb["S0"]==bb["SK"]==0
    shortL=sum((r.get("baseline",Q(0)) for r in ll["entries"] if r["circle_length"]==4),Q(0))
    assert shortL==Q(5,18)<=Q(14,45)
    assert ll["S0"]==ll["SK"]==0 and {x["class"] for x in ll["arrivals"]}=={"long"}
    assert all(r["channel_stats"][0]["r"]<=30 for r in ll["entries"] if r["circle_length"]==E_LENGTH)
    assert ll["final_load"]<=Q(77,85)
    summary={"e":E_LENGTH,"vertices":N,"receivers":[],"positive_witnesses":{}}
    for z in cols:
        summary["receivers"].append({k:z[k] for k in ("label","H","S0","SK","SW","Delta","final_load","remaining_capacity")}|{
            "formal_directions":sum(r.get("directions",1) for r in z["entries"]),
            "legal_directions":sum(bool(r["legal"]) for r in z["entries"]),
            "qualified_directions":sum(bool(r.get("admitted")) for r in z["entries"]),
            "arriving_old_directions":len(z["arrivals"])})
    for label,s,policy in (("A",A,PA),("B",B,PB),("long",L,PL)):
        summary["positive_witnesses"][label]={"source":s,"K":stats(s)["K"],"W":stats(s)["W"],
            "D":stats(s)["D"],"r":stats(s)["channels"][0]["r"],"J":stats(s)["channels"][0]["J"],
            "ell":policy["loss"]["ell"],"pool_edges":len(policy["loss"]["pool_edges"]),
            "exits":len(policy["exits"]),"increment":policy["increment_per_exit"]}
    result={"scope":"one literal e=28 graph; three full physical receiving columns; no graph-order sweep",
            "draft_sha256":EXPECTED_DRAFT,"graph":{"core":sorted(CORE),"x":X,"ordinary":ORDINARY,
             "satellites":SAT,"F_edges":[[a,b] for a in range(N) for b in sorted(ADJ[a]) if a<b]},
            "summary":summary,"full_receivers":cols,
            "witness_pool":ledger(pool),"witness_losses":{"A":PA["loss"],"B":PB["loss"],"long":PL["loss"]},
            "source_stats_cache_entries":stats.cache_info().currsize,
            "computed_full_column_count_including_actual_loss_pools":ledger.cache_info().currsize}
    print(json.dumps(result,default=to_json,indent=2))


if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""ROUND40 global-port named actual-F author diagnostic.
Helpers adapted from ROUND39 MULTICENTER_diagnostic.py, without executing
that round main. Only q=28; all actual inverse directions at named columns.
This finite execution is not an unbounded proof or independent review.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

QSIZE = 28
NBLOCKS = 7
U = tuple(range(7))
BLOCKS = tuple(tuple(range(7 + i * QSIZE, 7 + (i + 1) * QSIZE)) for i in range(NBLOCKS))
MARKS = tuple(block[0] for block in BLOCKS)
SATS = tuple(tuple(range(7 + NBLOCKS * QSIZE + 5 * i, 7 + NBLOCKS * QSIZE + 5 * (i + 1))) for i in range(4))
NV = 7 + NBLOCKS * QSIZE + 20
ADJ = [set() for _ in range(NV)]


def join(a, b):
    ADJ[a].add(b)
    ADJ[b].add(a)


def cycle_edges(c):
    for a, b in zip(c, c[1:] + c[:1]):
        join(a, b)


cycle_edges(U)
for bi, block in enumerate(BLOCKS):
    for i, a in enumerate(block):
        for b in block[i + 1:]:
            join(a, b)
    for a in block:
        for u in U:
            if a != MARKS[bi] or u == bi:
                join(a, u)
for sat in SATS:
    cycle_edges(sat)
    join(0, sat[0])


PORTS = tuple(tuple(b[1:8]) for b in BLOCKS)
ALL_PORTS = frozenset(x for p in PORTS for x in p)
for a in ALL_PORTS:
    for block in BLOCKS:
        for b in block:
            if a != b:
                join(a,b)


def canon(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def both(c):
    return (canon(c), canon(tuple(reversed(c))))


def matching(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def dv(v):
    path = tuple((v + j) % 7 for j in range(1, 7))
    return matching(zip(path[::2], path[1::2]))


def source(c, evens, mat, sats=SATS):
    return (tuple(sorted((canon(c),) + tuple(canon(s) for s in sats))),
            tuple(sorted(canon(e) for e in evens)), matching(mat))


def target(v, odds, evens, mat):
    return (v, tuple(sorted(odds)), tuple(sorted(evens)), matching(mat))


def phi(evens):
    return sum((Q(len(e), 2 * (len(e) - 1)) for e in evens), Q())


@lru_cache(maxsize=None)
def profile(s):
    odds, evens, mat = s
    pe = phi(evens)
    vertices = tuple(a for p in mat for a in p)
    ks = []
    ws = []
    degrees = []
    rs = []
    roots = []
    for c in odds:
        ll = len(c)
        rr = sum(b not in ADJ[a] for a in c for b in vertices)
        aa = pe + Q(ll + 1, 2 * ll)
        ks.append(max(Q(), Q(len(mat)) - Q(rr, ll)) / aa)
        dd = 0
        root_degrees = []
        for j, root in enumerate(c):
            x, y = c[j - 1], c[(j + 1) % ll]
            count = 0
            for a, b in mat:
                count += 2 * ((a in ADJ[x] and b in ADJ[y]) + (b in ADJ[x] and a in ADJ[y]))
            dd += count
            root_degrees.append((root, count))
        rs.append(rr)
        degrees.append(dd)
        roots.append(tuple(root_degrees))
        ws.append(Q(dd, 4 * ll) / aa)
    return (sum(ks, Q()), sum(ws, Q()), tuple(rs), tuple(degrees), tuple(roots))


def inverses(t):
    v, odds, evens, mat = t
    for i, r in enumerate(evens):
        q = len(r)
        old_e = evens[:i] + evens[i + 1:]
        edge_weight = Q(1, 4 * (q - 1)) / phi(evens)
        for j in range(q):
            p = (r[j], r[(j + 1) % q])
            path = tuple(r[(j + k) % q] for k in range(2, q))
            if path[0] not in ADJ[v] or path[-1] not in ADJ[v]:
                continue
            for c in both((v,) + path):
                yield source(c, old_e, mat + (p,), odds), edge_weight, i, j


def outputs(s, channel=None, root=None, pair=None):
    odds, evens, mat = s
    for i, c in enumerate(odds):
        if channel is not None and i != channel:
            continue
        for j, v in enumerate(c):
            if root is not None and v != root:
                continue
            path = tuple(c[(j + k) % len(c)] for k in range(1, len(c)))
            for p in mat:
                if pair is not None and p != pair:
                    continue
                for a, b in (p, p[::-1]):
                    if a not in ADJ[path[-1]] or b not in ADJ[path[0]]:
                        continue
                    for r in both(path + (a, b)):
                        yield target(v, odds[:i] + odds[i + 1:], evens + (r,), tuple(x for x in mat if x != p))


def pool_incident(s):
    odds, evens, mat = s
    c = odds[0]
    us = tuple(a for a in c if a in U)
    if len(us) != 1 or len(c) != QSIZE - 1:
        return None
    v = us[0]
    block_indices = [i for i, b in enumerate(BLOCKS) if set(c) - {v} <= set(b)]
    if len(block_indices) != 1:
        return None
    i = block_indices[0]
    p = tuple(sorted(set(BLOCKS[i]) - set(c)))
    if len(p) != 2 or mat != matching(dv(v) + (p,)):
        return None
    if {frozenset(e) for e in evens} != {frozenset(b) for j, b in enumerate(BLOCKS) if j != i}:
        return None
    return v, i, p


def replacements(s):
    v, i, p = pool_incident(s)
    c = s[0][0]
    ordinary = set(BLOCKS[i]) - set(MARKS)
    choices = [z for j, z in enumerate(c) if z in PORTS[i] and c[j - 1] in ordinary and c[(j + 1) % len(c)] in ordinary]
    assert choices
    z = min(choices)
    a = min(dv(v))
    out = set(outputs(s, channel=0, root=z, pair=a))
    assert len(out) == 4
    for t in out:
        remaining_degree = sum(u in ADJ[z] for pp in t[3] for u in pp)
        assert remaining_degree == 6
    return out


def hz(v):
    q = QSIZE
    center = Q(4, 16 * q - 32) + Q(2 * (q - 4), 16 * q - 56) + Q(4, 16 * q - 48)
    exceptional = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 44)
    generic = Q(4, 16 * q - 36) + Q(2 * (q - 6), 16 * q - 52) + Q(4, 16 * q - 46)
    return center + 2 * exceptional + 4 * generic


HNEW=Q(2,7)
HOLD=hz(0)
LAM=(HOLD+HNEW-1)/HOLD
WEDGE=Q(1,14*QSIZE)
K0=Q(8*QSIZE-16,7*QSIZE)
assert 0<LAM<=HNEW and K0==Q(52,49)

def check_cover(o,is_target):
    if is_target:
        v,odds,evens,mat=o
        flat=[v]
    else:
        odds,evens,mat=o
        flat=[]
    for c in odds+evens:
        assert canon(c)==c
        assert all(b in ADJ[a] for a,b in zip(c,c[1:]+c[:1]))
        flat.extend(c)
    for a,b in mat:
        assert b in ADJ[a]
        flat.extend((a,b))
    assert sorted(flat)==list(range(NV))

def actual_pool(t):
    root,odds,evens,mat=t
    if root not in U or mat!=dv(root):
        return False
    return {frozenset(c) for c in evens}=={frozenset(b) for b in BLOCKS}

def named_source(p):
    t=target(0,tuple(map(canon,SATS)),tuple(map(canon,BLOCKS)),dv(0))
    candidates=[s for s,w,i,j in inverses(t) if tuple(sorted(set(BLOCKS[0])-set(s[0][0])))==p and pool_incident(s)]
    assert len(candidates)==2
    return min(candidates)

def source_record(s):
    k,w,rs,ds,roots=profile(s)
    return {"source":s,"K":str(k),"W":str(w),"r":rs,"degrees":ds,
            "root_degrees":roots}

tpool=target(0,tuple(map(canon,SATS)),tuple(map(canon,BLOCKS)),dv(0))
pool_load=Q()
pool_count=0
for s,w,i,j in inverses(tpool):
    check_cover(s,False)
    kk,ww,*_=profile(s)
    assert kk>=1
    pool_load+=w/ww
    pool_count+=1
assert pool_load==HOLD

bad=named_source((8,9))
bk,bw,br,bd,_=profile(bad)
assert bk==bw==1 and br[0]==10 and bd[0]==392
same_root=set(outputs(bad,channel=0,root=0))
assert len(same_root)==4 and all(actual_pool(t) for t in same_root)
allbad=set(outputs(bad))
assert len(allbad)==sum(bd)
assert len([t for t in allbad if actual_pool(t)])==4

records=[]
for label,p in (("two_ports",(8,9)),("two_nonports",(20,21))):
    s0=named_source(p)
    out=sorted(replacements(s0))
    assert len(out)==4
    t=out[0]
    check_cover(t,True)
    assert t[0] in ALL_PORTS
    assert sum(x in ADJ[t[0]] for pp in t[3] for x in pp)==6
    mixed=[i for i,c in enumerate(t[2]) if any(x in U for x in c)]
    assert len(mixed)==1
    mixed_i=mixed[0]
    rm=t[2][mixed_i]
    ublocks=[j for j in range(QSIZE) if rm[j] in U and rm[(j+1)%QSIZE] in U]
    assert len(ublocks)==1
    donor_i=min(i for i in range(len(t[2])) if i!=mixed_i)
    percycle=[{"R":c,"formal_slots":2*len(c),"actual":0,"qualified":0,"load":Q(),"increment":Q()} for c in t[2]]
    rows=[]
    donors={}
    marked=[]
    for s,w,i,j in inverses(t):
        check_cover(s,False)
        assert w==WEDGE
        kk,ww,rs,ds,roots=profile(s)
        assert all(d==0 for d in ds[1:])
        pc=percycle[i]
        pc["actual"]+=1
        f=w/ww if kk>=1 else Q()
        inc=Q()
        if kk>=1:
            pc["qualified"]+=1
            pc["load"]+=f
            info=pool_incident(s)
            if info and t in replacements(s):
                legal=set(outputs(s))
                assert len(legal)==sum(ds)
                selected=[a for a in legal if actual_pool(a)]
                assert len(selected)==4
                loss=sum((LAM*w/ww for a in selected),Q())
                inc=loss/4
                assert inc<=HNEW*w
                marked.append((s,inc))
                pc["increment"]+=inc
        if i==donor_i and j<5:
            donors.setdefault(j,[]).append((s,w-f,kk,ww))
        if i!=mixed_i:
            if label=="two_ports":
                assert kk>=K0 and f<=Q(49,52)*w and rs[0]<=4
            else:
                assert kk<1 and rs[0]>=QSIZE-9
        rows.append({"R_index":i,"adjacent_block_index":j,
                     "old_cycle":s[0][0],"K":str(kk),"W":str(ww),
                     "r":rs,"D":ds,"baseline":str(f),"increment":str(inc)})
    assert len(marked)==2
    assert all(c["actual"]==56 for c in percycle)
    if label=="two_ports":
        assert all(c["qualified"]>0 and c["load"]>0 for c in percycle)
    else:
        assert all(c["qualified"]==0 for i,c in enumerate(percycle) if i!=mixed_i)
    assert set(donors)==set(range(5)) and all(len(v)==2 for v in donors.values())
    assigned=[[],[]]
    for j,vals in sorted(donors.items()):
        vals.sort(key=lambda x:x[0])
        for direction,item in enumerate(vals):
            assigned[direction].append({"block":j,"old_cycle":item[0][0][0],
                                        "K":str(item[2]),"W":str(item[3]),
                                        "actual_deficit":str(item[1])})
    donor_sums=[sum((Q(r["actual_deficit"]) for r in part),Q()) for part in assigned]
    assert all(x>=Q(15,52)*WEDGE>HNEW*WEDGE for x in donor_sums)
    baseline=sum((c["load"] for c in percycle),Q())
    increment=sum((c["increment"] for c in percycle),Q())
    assert increment<=2*HNEW*WEDGE
    assert baseline+increment<=1
    assert sum(donor_sums)<=1-baseline
    record={"case":label,"original_source":source_record(s0),"target":t,
            "mixed_R_index":mixed_i,"unique_U_borrowblock":ublocks[0],
            "chosen_donor_R_index":donor_i,"channels":percycle,
            "baseline":str(baseline),"increment":str(increment),
            "final":str(baseline+increment),"all_actual_inverse_directions":rows,
            "assigned_donors":assigned,"donor_sums":list(map(str,donor_sums)),
            "actual_marked_directions":len(marked),
            "five_slot_sufficient_bound":str(Q(15,52)*WEDGE),
            "permarked_increment_bound":str(HNEW*WEDGE),
            "ten_slot_bound_margin":str(2*(Q(15,52)-HNEW)*WEDGE)}
    for c in record["channels"]:
        c["load"]=str(c["load"]);c["increment"]=str(c["increment"])
    records.append(record)

# Local structural controls, not a cycle-order sweep.
simplicial=[]
for y in MARKS:
    ns=ADJ[y]
    assert all(b in ADJ[a] for a in ns for b in ns if a!=b)
    simplicial.append(y)
assert all(ADJ[u]&set(U)=={(u-1)%7,(u+1)%7} for u in U)
edges=[(a,b) for a in range(NV) for b in sorted(ADJ[a]) if a<b]
result={"scope":"one named q28 global-port F; one purepool, two replacementcolumns; allactual inverse directions and completeI profiles at each",
        "graph":{"n":NV,"q":QSIZE,"U":U,"blocks":BLOCKS,"ports":PORTS,"marks":MARKS,"satellites":SATS,
                 "edge_count":len(edges),"edge_sha256":sha256(repr(edges).encode()).hexdigest()},
        "purepool":{"target":tpool,"actual_inverse_directions":pool_count,"H":str(pool_load),
                    "whole_group_direct_residual":str(7*(1-pool_load)),"lambda":str(LAM)},
        "same_root_obstructed_source":source_record(bad),
        "same_root_outputs":sorted(same_root),"records":records,
        "simplicial_marks_checked":simplicial,
        "formalization":"Lean/Lake/CI not run; finite check is not proof",
        "helper_provenance":"ROUND39 MULTICENTER_diagnostic.py adapted before its main; graph changed before any profile calculation"}
dest=Path(__file__).with_name("GLOBAL_PORT_results.json")
dest.write_text(json.dumps(result,separators=(",",":"))+"\n")
print(json.dumps({"n":NV,"purepool":result["purepool"]|{"target":"recorded in JSON"},
                  "cases":[{"case":r["case"],"baseline":r["baseline"],"increment":r["increment"],
                            "final":r["final"],"channel_qualified_counts":[c["qualified"] for c in r["channels"]],
                            "marked":r["actual_marked_directions"],"donor_sums":r["donor_sums"]}
                           for r in records]},indent=2))

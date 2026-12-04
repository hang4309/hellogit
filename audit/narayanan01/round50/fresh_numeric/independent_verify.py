#!/usr/bin/env python3
"""Frozen independent verifier; deliberately has no supplied-evidence reader.

Derivation used: R21 sections 2--4, R25 group directions, and R36 (36.1).
The formal inverse slots for an actual R have 2*len(R) entries. A legal
slot contributes its original edge weight only if the actual reconstructed
source passes K>=1. The full actual output set determines W. Therefore
H + S0 + SK + SW = 1, with all terms calculated using exact Fraction.
"""
from __future__ import annotations
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = json.loads((HERE / "input.json").read_text())
N = SPEC["N"]
assert N == 52, "This verifier is restricted to the one requested control."

def frac(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

def cycle(x):
    x = tuple(x)
    assert len(x) == len(set(x)) and len(x) >= 3
    i = x.index(min(x))
    return x[i:] + x[:i]

def reversal(x):
    return cycle(tuple(reversed(x)))

def pair(x):
    return tuple(sorted(x))

def identity(x):
    return hashlib.sha256(json.dumps(x, separators=(",", ":")).encode()).hexdigest()

def source_key(odds, evens, matching):
    return (tuple(sorted(cycle(x) for x in odds)),
            tuple(sorted(cycle(x) for x in evens)),
            tuple(sorted(pair(x) for x in matching)))

def target_key(root, odds, evens, matching):
    return (root,) + source_key(odds, evens, matching)

def serial_source(s):
    return {"odd_cycles": s[0], "even_cycles": s[1], "matching": s[2]}

def serial_target(t):
    return {"root": t[0], "odd_cycles": t[1], "even_cycles": t[2], "matching": t[3]}

q = 5*N - 6
ordinary = tuple(range(11, 11+q))
pure = tuple(cycle(ordinary[i*N:(i+1)*N]) for i in range(4))
Z = ordinary[4*N:]
assert len(Z) == N-6
sat_first = ordinary[-1]+1
satellites = tuple(cycle(range(sat_first+5*i, sat_first+5*(i+1))) for i in range(4))
nv = sat_first+20
adj = [set() for _ in range(nv)]

def edge(a,b):
    assert a != b
    adj[a].add(b)
    adj[b].add(a)

for a,b in SPEC["core_F_edges"]:
    edge(a,b)
assert len(SPEC["core_F_edges"]) == 18 and 4 not in adj[0]
for a in ordinary:
    for b in range(11):
        edge(a,b)
    for b in ordinary:
        if a < b:
            edge(a,b)
for c in satellites:
    for a,b in zip(c,c[1:]+c[:1]):
        edge(a,b)
    edge(0,min(c))

def is_cycle(c):
    return all(b in adj[a] for a,b in zip(c,c[1:]+c[:1]))

Q = cycle((10,Z[0],Z[1],1,Z[2],Z[3],2,Z[4],Z[5],3,Z[6],Z[7],4)+Z[8:])
M = tuple(sorted(pair(x) for x in SPEC["old_matching"]))
assert len(Q) == N-1 and is_cycle(Q)
assert all(is_cycle(x) for x in pure+satellites)
assert all(b in adj[a] for a,b in M)
old_sources = (source_key((Q,)+satellites,pure,M),
               source_key((reversal(Q),)+satellites,pure,M))
assert old_sources[0] != old_sources[1]
all_vertices = set(range(nv))

def check_cover(s):
    parts = [set(x) for x in s[0]+s[1]+s[2]]
    assert sum(map(len,parts)) == nv
    assert set().union(*parts) == all_vertices

def phi(evens):
    return sum((F(len(c),2*(len(c)-1)) for c in evens),F(0))

rows = {}
row_cache = {}

def get_row(s):
    """Enumerate the entire source row, deduplicating actual output edges.

    An output edge key is (consumed actual odd cycle index, released root,
    borrowed matching pair, actual directed new circle). Together with the
    source these determine the complete actual target uniquely. No two
    different consumed odd cycles can share a target because the retained
    actual odd family differs. This key therefore removes only true repeated
    generation of an actual source-target edge.
    """
    sid = identity(s)
    if sid in rows:
        return rows[sid]
    check_cover(s)
    assert all(is_cycle(c) for c in s[0]+s[1])
    assert all(b in adj[a] for a,b in s[2])
    # Reversing an old directed odd cycle permutes the two attachment
    # patterns and the two output directions. Full degrees and masses are
    # consequently invariant, but the stored actual row identities remain
    # distinct. Retained even directions influence identity, not W or K.
    calc_key = (tuple(sorted(min(c,reversal(c)) for c in s[0])),
                tuple(sorted(len(c) for c in s[1])),s[2])
    if calc_key in row_cache:
        numeric = row_cache[calc_key]
    else:
        P = phi(s[1])
        K = F(0)
        W = F(0)
        channels = []
        all_edges = set()
        for ci,c in enumerate(s[0]):
            L = len(c)
            A = P + F(L+1,2*L)
            w = F(1,4*L)/A
            r = sum(b not in adj[a] for a in c for p in s[2] for b in p)
            kval = max(F(0),F(len(s[2]))-F(r,L))/A
            K += kval
            generated = set()
            raw_patterns = 0
            for i,root in enumerate(c):
                rem = c[i+1:]+c[:i]
                for p in s[2]:
                    for block in (p,p[::-1]):
                        new = rem+block
                        if not is_cycle(new):
                            continue
                        raw_patterns += 1
                        for out in (cycle(new),reversal(new)):
                            generated.add((ci,root,p,out))
            assert not (all_edges & generated)
            all_edges |= generated
            D = len(generated)
            channel_mass = D*w
            W += channel_mass
            channels.append({"length":L,"A":A,"r_G":r,"K":kval,
                             "degree":D,"raw_attachment_patterns":raw_patterns,
                             "weight":w,"mass":channel_mass})
        assert W >= K
        numeric = {"K":K,"W":W,"degree":len(all_edges),"channels":channels}
        row_cache[calc_key] = numeric
    result = {"id":sid,"source":s,**numeric,"qualified":numeric["K"]>=1}
    rows[sid] = result
    return result

def row_edge_exists(s,t):
    """Directly check this actual source-target edge without inverse shortcuts."""
    root=t[0]
    hits=set()
    for ci,c in enumerate(s[0]):
        if root not in c:
            continue
        other_odds=s[0][:ci]+s[0][ci+1:]
        i=c.index(root)
        rem=c[i+1:]+c[:i]
        for p in s[2]:
            other_m=tuple(x for x in s[2] if x!=p)
            for block in (p,p[::-1]):
                new=rem+block
                if not is_cycle(new):
                    continue
                for out in (cycle(new),reversal(new)):
                    candidate=target_key(root,other_odds,s[1]+(out,),other_m)
                    if candidate==t:
                        hits.add((ci,p,out))
    return len(hits)

columns=[]
root=SPEC["root"]
qi=Q.index(root)
remainder=Q[qi+1:]+Q[:qi]
for group in SPEC["column_groups"]:
    p=pair(group["borrow"])
    targets=set()
    for block in (p,p[::-1]):
        new=remainder+block
        assert is_cycle(new)
        for directed in (cycle(new),reversal(new)):
            targets.add(target_key(root,satellites,pure+(directed,),tuple(x for x in M if x!=p)))
    assert len(targets)==4
    for index,t in enumerate(sorted(targets)):
        H=S0=SK=SW=F(0)
        formal=legal=qualified=0
        candidate_sources=set()
        details=[]
        phi_t=phi(t[2])
        cycle_ledgers=[]
        for ri,R in enumerate(t[2]):
            w=F(1,4*(len(R)-1))/phi_t
            local={"formal":0,"legal":0,"qualified":0,"H":F(0),"S0":F(0),"SK":F(0),"SW":F(0)}
            for bi in range(len(R)):
                p_inv=pair((R[bi],R[(bi+1)%len(R)]))
                rem=R[bi+2:]+R[:bi] if bi+1<len(R) else R[1:-1]
                assert len(rem)==len(R)-2
                reconstructed=cycle((root,)+rem)
                for direction,old in enumerate((reconstructed,reversal(reconstructed))):
                    formal+=1
                    local["formal"]+=1
                    record={"actual_even_index":ri,"block_index":bi,"block":p_inv,
                            "old_direction":direction,"weight":frac(w)}
                    if not is_cycle(old) or p_inv[1] not in adj[p_inv[0]]:
                        S0+=w
                        local["S0"]+=w
                        record["status"]="literal_illegal"
                    else:
                        legal+=1
                        local["legal"]+=1
                        s=source_key(t[1]+(old,),t[2][:ri]+t[2][ri+1:],t[3]+(p_inv,))
                        sid=identity(s)
                        assert sid not in candidate_sources,"duplicate inverse source-target edge"
                        candidate_sources.add(sid)
                        assert row_edge_exists(s,t)==1
                        data=get_row(s)
                        record.update({"source_id":sid,"K":frac(data["K"]),"W":frac(data["W"]),"degree":data["degree"]})
                        if not data["qualified"]:
                            SK+=w
                            local["SK"]+=w
                            record["status"]="K_rejected"
                        else:
                            qualified+=1
                            local["qualified"]+=1
                            normalized=w/data["W"]
                            H+=normalized
                            SW+=w-normalized
                            local["H"]+=normalized
                            local["SW"]+=w-normalized
                            record.update({"status":"qualified","normalized_edge":frac(normalized)})
                    details.append(record)
            assert sum(local[z] for z in ("H","S0","SK","SW"))==2*len(R)*w
            cycle_ledgers.append({"actual_even_index":ri,"cycle":R,**{k:frac(v) if isinstance(v,F) else v for k,v in local.items()}})
        assert H+S0+SK+SW==1
        h=F(group["new_h"])
        rho=max(F(0),H+h-1)/H if H else F(0)
        final_pool=(1-rho)*H+h
        out={"kind":group["kind"],"borrow":group["borrow"],"index":index,
             "id":identity(t),"target":serial_target(t),"formal_count":formal,
             "legal_count":legal,"qualified_count":qualified,
             "H":frac(H),"S0":frac(S0),"SK":frac(SK),"SW":frac(SW),
             "h":frac(h),"rho":frac(rho),"pool_after_proportional_withdrawal":frac(final_pool),
             "even_cycle_ledgers":cycle_ledgers,"inverse_slots":details}
        columns.append(out)
        print(json.dumps({k:out[k] for k in ("kind","index","id","formal_count","legal_count","qualified_count","H","S0","SK","SW","rho")}),flush=True)

selected=[]
for direction,s in enumerate(old_sources):
    data=get_row(s)
    actual_loss=F(0)
    ungated_loss=F(0)
    by_type=Counter()
    ungated_by_type=Counter()
    physical_edges=[]
    for col in columns:
        t=(col["target"]["root"],tuple(tuple(x) for x in col["target"]["odd_cycles"]),
           tuple(tuple(x) for x in col["target"]["even_cycles"]),tuple(tuple(x) for x in col["target"]["matching"]))
        count=row_edge_exists(s,t)
        assert count==1
        # Every selected source consumes Q of length N-1 into these columns.
        b=F(1,4*(len(Q)))/(phi(s[1])+F(len(Q)+1,2*len(Q)))
        f=b/data["W"]
        actual_f=f if data["qualified"] else F(0)
        physical_edges.append({"column_id":col["id"],"kind":col["kind"],"raw_edge":frac(b),
                               "normalized_if_admitted":frac(f),"actual_original_R21_edge":frac(actual_f)})
        if col["kind"]!="exit":
            loss=F(col["rho"])*actual_f
            hyp=F(col["rho"])*f
            actual_loss+=loss
            ungated_loss+=hyp
            by_type[col["kind"]]+=loss
            ungated_by_type[col["kind"]]+=hyp
    selected.append({"direction":direction,"id":data["id"],"source":serial_source(s),
                     "K":frac(data["K"]),"W":frac(data["W"]),"degree":data["degree"],
                     "qualified":data["qualified"],"actual_combined_loss":frac(actual_loss),
                     "actual_loss_by_type":{k:frac(v) for k,v in sorted(by_type.items())},
                     "ungated_hypothetical_combined_loss":frac(ungated_loss),
                     "ungated_hypothetical_loss_by_type":{k:frac(v) for k,v in sorted(ungated_by_type.items())},
                     "physical_edges":physical_edges})

combined_loss=sum((F(x["actual_combined_loss"]) for x in selected),F(0))
combined_ungated=sum((F(x["ungated_hypothetical_combined_loss"]) for x in selected),F(0))
for col in columns:
    if col["kind"]=="exit":
        col["increment_from_selected_actual_rows"]=frac(combined_loss/4)
        col["final_with_selected_actual_increment"]=frac(F(col["H"])+combined_loss/4)
        col["ungated_hypothetical_increment"]=frac(combined_ungated/4)

status_hist=Counter(slot["status"] for c in columns for slot in c["inverse_slots"])
summary={"scope":"One finite N=52 corroboration, not a graph-family proof",
         "N":N,"q":q,"vertex_count":nv,"core_edge_count":18,"has_core_04":False,
         "Q":Q,"pure_even_cycles":pure,"Z":Z,"satellites":satellites,
         "column_count":len(columns),"pool_column_count":8,"exit_column_count":4,
         "formal_inverse_slot_count":sum(c["formal_count"] for c in columns),
         "inverse_status_histogram":dict(status_hist),"distinct_legal_actual_rows":len(rows),
         "selected_original_rows":selected,
         "combined_selected_actual_loss":frac(combined_loss),
         "combined_selected_ungated_hypothetical_loss":frac(combined_ungated),
         "checks":{"all_columns_H_plus_slacks_equal_one":True,
                   "all_legal_inverse_edges_checked_by_forward_operation":True,
                   "original_K_gate_used":True,"complete_actual_W_used":True,
                   "actual_source_target_edges_deduplicated":True}}

def row_json(data):
    return {"id":data["id"],"source":serial_source(data["source"]),
            "K":frac(data["K"]),"W":frac(data["W"]),"degree":data["degree"],
            "qualified":data["qualified"],
            "channels":[{k:frac(v) if isinstance(v,F) else v for k,v in ch.items()} for ch in data["channels"]]}

(HERE/"independent_columns.json").write_text(json.dumps(columns,indent=2)+"\n")
(HERE/"independent_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
(HERE/"independent_rows.json").write_text(json.dumps([row_json(rows[k]) for k in sorted(rows)],indent=2)+"\n")
print(json.dumps({"selected_original_rows":[{k:r[k] for k in ("direction","K","W","degree","qualified","actual_combined_loss","ungated_hypothetical_combined_loss")} for r in selected],"combined_selected_actual_loss":frac(combined_loss),"distinct_actual_rows":len(rows)}),flush=True)

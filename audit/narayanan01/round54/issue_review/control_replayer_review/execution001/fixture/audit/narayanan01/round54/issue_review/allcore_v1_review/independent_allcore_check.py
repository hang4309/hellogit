#!/usr/bin/env python3
"""Independent fixed-twelve-core classification and two named column checks.

This imports only the R54 reviewer's own literal-operation engine, never a
drafter or prior-round implementation.  No graph-order sweep is performed.
"""
from fractions import Fraction as Q
from itertools import combinations
import hashlib
import importlib.util
import json
from pathlib import Path

P=Path('audit/narayanan01/round54/issue_review/independent_issue_controls.py')
assert hashlib.sha256(P.read_bytes()).hexdigest()=='18bb190586789afb9d209749fb40e2a2d96b714b24f9f162d99011359e76c4e3'
spec=importlib.util.spec_from_file_location('reviewer_literal_operations',P)
op=importlib.util.module_from_spec(spec);spec.loader.exec_module(op)
CORE=set(range(12))
CE={op.edge(*p) for p in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(4,7),(7,8),(8,0),(4,9),(9,10),(10,0),(5,8),(7,9),(6,10),(5,7),(6,8),(11,0),(11,5),(11,10)]}


def all_matchings(vertices,m):
    vertices=tuple(sorted(vertices))
    if m==0:
        yield ()
        return
    if len(vertices)<2*m:
        return
    u=vertices[0]
    if len(vertices)>2*m:
        yield from all_matchings(vertices[1:],m)
    for v in vertices[1:]:
        if op.edge(u,v) in CE:
            for rest in all_matchings([w for w in vertices[1:] if w!=v],m-1):
                yield (op.edge(u,v),)+rest


def core_gate():
    found=[]; support_tests=[]
    for u,v in sorted(CE):
        for m in range(3,6):
            for M in all_matchings(CORE-{u,v},m):
                endpoints={x for p in M for x in p}
                a=sum(op.edge(u,x) in CE for x in endpoints)
                b=sum(op.edge(v,x) in CE for x in endpoints)
                if a+b<m+4:
                    continue
                entry={'edge':[u,v],'m':m,'M':M,'a':a,'b':b}
                found.append(entry)
                for root in (u,v):
                    for p in M:
                        U={root}|{x for z in M if z!=p for x in z}
                        degrees={x:sum(op.edge(x,y) in CE for y in U if y!=x) for x in sorted(U)}
                        passes=op.induced_cycle(CE,U)
                        support_tests.append({'edge':[u,v],'M':M,'root':root,'borrow':p,
                                              'U':sorted(U),'degrees':degrees,'induced_cycle':passes})
    assert len(found)==6 and len(support_tests)==36
    survivors=[t for t in support_tests if t['induced_cycle']]
    assert len(survivors)==1
    s=survivors[0]
    assert s['edge']==[5,7] and s['root']==5 and s['borrow']==(6,8)
    assert s['M']==((4,9),(6,8),(10,11))
    # Check every witness written in the manuscript, not merely its outcome.
    listed=[
      ((0,6),((1,2),(5,8),(10,11)),0,[(0,3),(0,3),(2,1)]),
      ((0,6),((1,2),(5,8),(10,11)),6,[(5,3),(1,1),(1,1)]),
      ((5,6),((0,8),(4,7),(10,11)),5,[(5,3),(0,3),(0,1)]),
      ((5,6),((0,8),(4,7),(10,11)),6,[(4,1),(0,4),(4,1)]),
      ((5,7),((0,11),(4,9),(6,8)),5,[(5,3),(0,3),(0,1)]),
      ((5,7),((0,11),(4,9),(6,8)),7,[(6,1),(0,3),(0,1)]),
      ((5,7),((4,9),(6,8),(10,11)),5,[(5,3),None,(5,3)]),
      ((5,7),((4,9),(6,8),(10,11)),7,[(7,1),(9,3),(6,1)]),
      ((5,8),((0,6),(4,7),(10,11)),5,[(5,3),(0,3),(0,1)]),
      ((5,8),((0,6),(4,7),(10,11)),8,[(4,1),(0,4),(4,1)]),
      ((5,8),((0,11),(4,7),(6,10)),5,[(5,3),(0,3),(0,1)]),
      ((5,8),((0,11),(4,7),(6,10)),8,[(4,1),(0,4),(4,1)]),
    ]
    for E,M,v,witnesses in listed:
        for p,w in zip(M,witnesses):
            U={v}|{x for z in M if z!=p for x in z}
            if w is None: assert op.induced_cycle(CE,U)
            else:
                x,d=w
                assert x in U and d!=2 and sum(op.edge(x,y) in CE for y in U if y!=x)==d
    return {'core_adjacencies':{v:sorted(w for w in CORE if op.edge(v,w) in CE) for v in CORE},
            'original_gate_candidates':found,'all_36_support_tests':support_tests,
            'unique_survivor':s,'all_35_written_degree_witnesses_checked':True}


def named(e):
    O=list(range(100,100+e-3));SAT=[tuple(range(1000+5*i,1005+5*i)) for i in range(4)]
    F=set(CE)
    for a,b in combinations(sorted(CORE|set(O)),2):
        if a in O or b in O: F.add(op.edge(a,b))
    for c in SAT:op.add_cycle(F,c);F.add(op.edge(0,c[0]))
    S=(0,1,2,3)+tuple(O[1:]);C4=(7,O[0],6,8);U=(5,4,9,10,11)
    t=op.target(5,SAT,[S,C4],[(4,9),(10,11)])
    assert len(S)==e and op.pool(F,t)
    row, K, ch=op.outputs(F,[(5,7,O[0])]+SAT,[S],[(4,9),(6,8),(10,11)])
    pools=[x for x in row if op.pool(F,x)]
    assert len(row)==18 and len(pools)==2 and t in pools
    counts=[]
    for root in (5,7,O[0]):
        for p in [(4,9),(6,8),(10,11)]:
            # The newly created C4 contains Q minus root plus exactly p.
            wanted=({5,7,O[0]}-{root})|set(p)
            counts.append({'root':root,'borrow':p,'outputs':sum(x[0]==root and any(set(c)==wanted for c in x[2]) for x in row)})
    assert [x['outputs'] for x in counts]==[4,2,0,2,4,2,2,2,0]
    A=op.phi(t[2]);H=S0=SK=SW=Q(0);short_H=long_H=Q(0);slots=[]
    for R in t[2]:
        beta=1/(4*(len(R)-1)*A)
        for i in range(len(R)):
            p=op.edge(R[i],R[(i+1)%len(R)])
            path=tuple(R[(i+j)%len(R)] for j in range(2,len(R)))
            c=(5,)+path
            if not op.valid_cycle(F,c):
                S0+=2*beta;slots.append({'length':len(R),'borrow':p,'legal':False,'directions':2,'raw':str(beta)})
                continue
            for cc in [c,c[::-1]]:
                inv,k,channels=op.outputs(F,[cc]+SAT,[z for z in t[2] if z!=R],list(t[3])+[p])
                assert t in inv and inv[t]==beta
                W=sum(inv.values(),Q(0));qualified=k>=1
                f=beta/W if qualified else Q(0)
                H+=f
                if qualified:SW+=beta-f
                else:SK+=beta
                if len(R)==4:short_H+=f
                else:long_H+=f
                d=len(inv);r=channels[0]['r'];J=Q(d-4*(3*(len(R)-1)-r),2)
                slots.append({'length':len(R),'borrow':p,'Q':op.canon(cc),'legal':True,'r':r,'J':str(J),'D':d,'K':str(k),'W':str(W),'qualified':qualified,'normalized':str(f)})
    assert short_H==Q(1,9) and H+S0+SK+SW==1
    assert long_H<=Q(3*e,7*e-4) and H+Q(2,5)<1
    return {'e':e,'graph_order':e+29,'source_K':str(K),'source_W':ch[0]['raw_mass'],
            'all_18_output_counts':counts,'all_eight_short_slots':[s for s in slots if s['length']==4],
            'all_long_slots':[s for s in slots if s['length']==e],
            'H':str(H),'short_H':str(short_H),'long_H':str(long_H),
            'h':'2/5','actual_rho':'0','S0':str(S0),'SK':str(SK),'SW':str(SW),
            'actual_column_with_new':str(H+Q(2,5)),'universal_margin':str(Q(19*e-88,45*(7*e-4)))}


if __name__=='__main__':
    result={'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'core':core_gate(),'named_e6':named(6),'named_e28':named(28),
            'symbolic_margin_numerator_shift_e6':[26,19],
            'symbolic_margin_minus_e6': '6(e-6)/[19(7e-4)] >= 0',
            'verdict':'No P0/P1/P2 defect found in the sealed mathematical draft; approve stated pool-specific no-withdrawal scope.'}
    print(json.dumps(result,indent=2))

#!/usr/bin/env python3
"""R54 reviewer controls, written independently from the original contracts.

No production/reviewer checker is imported.  Fixed literal named issue graphs
only; their results are diagnostics, not arbitrary-parameter proofs.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path


def edge(a, b):
    return tuple(sorted((a, b)))


def add_cycle(F, c):
    F.update(edge(c[i], c[(i+1) % len(c)]) for i in range(len(c)))


def canon(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def valid_cycle(F, c):
    return len(set(c)) == len(c) and all(edge(c[i], c[(i+1) % len(c)]) in F for i in range(len(c)))


def induced_cycle(F, vertices):
    U = set(vertices)
    if len(U) < 3 or any(sum(edge(u, v) in F for v in U if v != u) != 2 for u in U):
        return False
    seen, stack = set(), [min(U)]
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x)
        stack.extend(y for y in U - seen if edge(x, y) in F)
    return seen == U


def phi(E):
    return sum((Q(len(c), 2*(len(c)-1)) for c in E), Q(0))


def target(v, odds, evens, matching):
    return (v, tuple(sorted(canon(c) for c in odds)),
            tuple(sorted(canon(c) for c in evens)),
            tuple(sorted(edge(*p) for p in matching)))


def outputs(F, odds, E, M):
    all_vertices = [v for c in odds + E + M for v in c]
    assert len(set(all_vertices)) == len(all_vertices)
    assert all(valid_cycle(F, c) for c in odds + E)
    assert all(edge(*p) in F for p in M)
    rows, channels, K = {}, [], Q(0)
    for j, c in enumerate(odds):
        L, m = len(c), len(M)
        A = phi(E) + Q(L+1, 2*L)
        w = 1/(4*L*A)
        r = sum(edge(x, y) not in F for x in c for p in M for y in p)
        kval = max(Q(0), m-Q(r, L))/A
        K += kval
        channel = {}
        for i, v in enumerate(c):
            path = c[i+1:] + c[:i]
            for z, pair in enumerate(M):
                for a, b in [pair, pair[::-1]]:
                    C = tuple(path) + (a, b)
                    if not valid_cycle(F, C):
                        continue
                    for directed in [C, C[::-1]]:
                        t = target(v, odds[:j]+odds[j+1:], E+[directed], M[:z]+M[z+1:])
                        assert t not in channel, ('duplicate physical forward target', t)
                        channel[t] = w
        assert not set(rows).intersection(channel)
        rows.update(channel)
        channels.append({'L': L, 'r': r, 'A': str(A), 'K': str(kval),
                         'degree': len(channel), 'raw_mass': str(sum(channel.values(), Q(0)))})
    return rows, K, channels


def pool(F, t):
    v, odd, E, M = t
    U = {v} | {x for p in M for x in p}
    if len(U) < 5 or len(U) % 2 == 0 or not induced_cycle(F, U):
        return False
    if any(len(c) < 5 or not induced_cycle(F, c) for c in odd):
        return False
    if any(tuple(sorted(U)) >= tuple(sorted(c)) for c in odd):
        return False
    pathset = U - {v}
    endpoints = [x for x in pathset if sum(edge(x, y) in F for y in pathset if x != y) == 1]
    if len(endpoints) != 2:
        return False
    path, prev, cur = [], None, min(endpoints)
    while cur is not None:
        path.append(cur)
        choices = [y for y in pathset if y != prev and edge(cur, y) in F]
        prev, cur = cur, choices[0] if choices else None
    return len(path) == len(pathset) and {edge(path[i], path[i+1]) for i in range(0,len(path),2)} == set(M)


def issue26():
    F = set()
    odds = [tuple(range(5))] + [tuple(range(11+5*j,16+5*j)) for j in range(4)]
    M = [(5,6),(7,8),(9,10)]
    for c in odds:
        add_cycle(F, c)
    F.update(M)
    F.add((8,9))
    for c in odds:
        for x in c:
            for y in range(5,11):
                if edge(x,y) not in {(0,8),(0,9)}:
                    F.add(edge(x,y))
    rows,K,channels = outputs(F, odds, [], M)
    collisions = [(t,w) for t,w in rows.items() if pool(F,t)]
    W = sum(rows.values(),Q(0)); B = sum((w for _,w in collisions),Q(0))
    assert [x['degree'] for x in channels] == [52,60,60,60,60]
    assert K == W == Q(73,3) and B == Q(1,3) and len(collisions)==4
    assert induced_cycle(F, range(5)) and all(induced_cycle(F,c) for c in odds)
    return {'vertices':31, 'F_edges':sorted(F), 'source_odds':odds, 'matching':M,
            'channels':channels, 'distinct_targets':len(rows), 'K':str(K), 'W':str(W),
            'collision_count':len(collisions), 'B':str(B), 'W_minus_K':str(W-K),
            'hB':str(Q(2,5)*B), 'W_minus_1':str(W-1),
            'collision_targets':collisions, 'ambient_triangle':[1,5,6]}


def issue24():
    # U=(0,1,2,3,4); actual retained C4=(5,6,7,8); root 0 sees 5,6.
    # Under the erroneous shortest-distance rule every U-root is safe;
    # choosing the least two roots picks 0 and 1, each with weight 1/2.
    F = set(); U = tuple(range(5)); C=(5,6,7,8)
    odd = [tuple(range(9+5*j,14+5*j)) for j in range(4)]
    for c in [U,C]+odd: add_cycle(F,c)
    F.update({(0,5),(0,6)})
    for x in (5,6):
        for y in range(1,5): F.add(edge(x,y))
    matching = [(7,8),(1,2),(3,4)]
    for c in odd:
        for x in c:
            for p in matching:
                for y in p: F.add(edge(x,y))
    t = target(0,odd,[C],[(1,2),(3,4)])
    inverse_data=[]
    for i in range(4):
        a,b=C[i],C[(i+1)%4]
        P=tuple(C[(i+2+j)%4] for j in range(2))
        q=(0,)+P
        if not valid_cycle(F,q): continue
        for d in [q,q[::-1]]:
            rows,K,ch=outputs(F,[d]+odd,[],[(a,b),(1,2),(3,4)])
            assert t in rows and K>=1
            inverse_data.append({'Q':canon(d),'borrowed':edge(a,b),'K':str(K),'edge_weight':str(rows[t])})
    raw=sum((Q(x['edge_weight']) for x in inverse_data),Q(0))
    assert len(inverse_data)==2 and raw==Q(1,4) and pool(F,t)
    return {'vertices':29,'F_edges':sorted(F),'U':U,'actual_C4':C,
            'qualified_inverse_data':inverse_data,'I_raw_load':str(raw),
            'old_zero_domino_selected_roots':[0,1], 'old_two_direction_load':'1',
            'historical_total':str(1+raw),'current_safe_root_rejects_0':True}


def r26_adjacency():
    F=set(); R=tuple(range(18)); S=range(18,23)
    add_cycle(F,R)
    F.update(edge(*p) for p in combinations(S,2))
    forbidden={edge(18+j,t) for j in range(5) for t in (2*j,(2*j+2)%18)}
    F.update(edge(x,y) for x in S for y in R if edge(x,y) not in forbidden)
    c=(18,)+tuple(range(1,17)); E=[(19,20,21,22)]; M=[(0,17)]
    rows,K,ch=outputs(F,[c],E,M)
    assert (0,18) not in F and K==0 and len(rows)==2 and ch[0]['r']==31
    assert {t[0] for t in rows} == {18}
    return {'vertices':23,'source_Q':c,'retained_C4':E[0],'borrowed':M[0],
            'missing_root_edge':[0,18], 'K':str(K),'I_degree':len(rows),
            'channel':ch[0],'r_lower_bound':30,'C_and_Gamma':'4/125',
            'actual_targets':list(rows)}


def algebra():
    q=28; P=Q(3*q,q-1); A=P+Q(q,2*(q-1))
    m,k=31,5
    sample={'q':q,'Phi':str(P),'A':str(A),'threshold_Phi':str(4*(q-1)-(q-1)*P),
            'threshold_A':str(4*(q-1)-(q-1)*A),
            'r28_K_threshold':str(1+Q(12*k,2*m-1)), 'r25_K_threshold':str(Q(2*m-1,2*m-3)),
            'thirteen_C4_A':str(Q(26,3)+Q(3,5)),
            'thirteen_C4_inverse_sum':str(5/(Q(26,3)+Q(3,5))),
            'thirteen_C4_surplus':str(Q(6,5)*5/(Q(26,3)+Q(3,5))),
            'uniform_surplus':'2/3','K_comparison_lower_bound':85,
            'e18_retained_C4_edge_weight':str(1/(4*17*(Q(2,3)+Q(18,34))))}
    assert sample['threshold_A']=='10' and sample['threshold_Phi']=='24'
    assert sample['thirteen_C4_surplus']=='90/139'
    return sample


def conventions():
    E={edge(0,1),edge(1,2)}
    hp=[p for p in permutations(range(3)) if all(edge(p[i],p[i+1]) in E for i in range(2))]
    per=[p for p in permutations(range(3)) if all(i==p[i] or edge(i,p[i]) in E for i in range(3))]
    assert len(hp)==2 and len(per)==3 and (0,2) not in E
    assert canon((0,1,2))!=canon((0,2,1))
    return {'P3_H':len(hp),'P3_permanent':len(per),'no_endpoint_closure':True,
            'reversal_distinct':True,'Hamilton_orders':hp,'permanent_permutations':per}


if __name__ == '__main__':
    result={'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'issue26':issue26(),'issue24':issue24(),'r26_correction':r26_adjacency(),
            'algebra':algebra(),'conventions':conventions()}
    print(json.dumps(result,ensure_ascii=False,indent=2,default=str))

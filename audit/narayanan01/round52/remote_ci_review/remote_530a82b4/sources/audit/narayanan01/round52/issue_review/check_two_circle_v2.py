#!/usr/bin/env python3
"""One named e=38 graph; independent complete short and long receiver ledgers."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
from check_r52_draft001 import Graph,edge,canon,cedges,operation_degree

ROOT=Path(__file__).resolve().parents[4]
EXPECTED='138302fd6db6e0e6edce3777cdc936293b8b340f40dfc56b3e9cc606f296767a'

def graph38():
    g=Graph(38)
    g.q=35;g.sat_start=47
    g.sats=[tuple(range(g.sat_start+5*j,g.sat_start+5*j+5)) for j in range(4)]
    g.sat_edges=set().union(*(cedges(c)|{edge(0,c[0])} for c in g.sats))
    return g

def pools(g,Q,M,retained):
    out=[]
    for j,v in enumerate(Q):
        if v>=12:continue
        for p in M:
            D=tuple(q for q in M if q!=p)
            U={v}|{x for q in D for x in q}
            if not g.induced5(U):continue
            # The source pool must have a PURE ordinary C4, not just length four.
            if len(Q)==3:
                new_vertices=(set(Q)-{v})|set(p)
                if not all(g.ordinary(x) for x in new_vertices):continue
            elif not any(len(c)==4 and all(g.ordinary(x) for x in c) for c in retained):continue
            x,y=Q[(j-1)%len(Q)],Q[(j+1)%len(Q)]
            n=2*(g.adj(x,p[0]) and g.adj(y,p[1]))+2*(g.adj(x,p[1]) and g.adj(y,p[0]))
            if n:out.append({'root':v,'support':sorted(U),'borrowed':p,'count':n})
    return out

def ledger(g,root,M,cycles,kind):
    A=sum((F(len(c),2*(len(c)-1)) for c in cycles),F(0))
    H=S0=SK=SW=delta=F(0);rows=[];keys=set();changed=[]
    raw=F(0);shortH=longH=F(0);short_s0=0
    for ci,R in enumerate(cycles):
        w=F(1,4*(len(R)-1))/A
        retained=[c for j,c in enumerate(cycles) if j!=ci]
        for j in range(len(R)):
            block=edge(R[j],R[(j+1)%len(R)])
            path=tuple(R[(j+k)%len(R)] for k in range(2,len(R)))
            legal=g.adj(root,path[0]) and g.adj(root,path[-1])
            if not legal:
                raw+=2*w;S0+=2*w
                if len(R)==4:short_s0+=2
                rows.extend([{'circle_length':len(R),'block':block,'state':'illegal','weight':str(w)}]*2)
                continue
            Q=(root,)+path;oldM=tuple(sorted((*M,block)))
            r=sum(not g.adj(u,v) for u in Q for p in oldM for v in p)
            D=operation_degree(g,Q,oldM)
            K=max(F(0),3-F(r,len(Q)))/A;W=D*w
            for sat in g.sats:
                assert operation_degree(g,sat,oldM)==0
                rs=sum(not g.adj(u,v) for u in sat for p in oldM for v in p)
                assert max(F(0),3-F(rs,5))==0
            ps=pools(g,Q,oldM,retained);pc=sum(p['count'] for p in ps)
            for direction in (Q,Q[::-1]):
                raw+=w
                key=(canon(direction),oldM,tuple(canon(c) for c in retained))
                assert key not in keys;keys.add(key)
                if K<1:
                    SK+=w;rows.append({'circle_length':len(R),'block':block,'state':'unqualified','K':str(K),'W':str(W)});continue
                f=w/W;inc=F(0);H+=f;SW+=w-f
                if len(R)==4:shortH+=f
                else:longH+=f
                if pc:
                    # Only T10 pools occur among the changed directions in these controls.
                    assert all(p['root']==10 and p['support']==[0,7,8,9,10] for p in ps)
                    if len(Q)==3:
                        core=[v for v in Q if v<12]
                        assert len(core)==1
                        v=core[0]
                        endpoint_pairs=sorted(p for p in oldM if all(x<12 for x in p)
                            and sum(g.adj(v,x) for x in p)==1)
                        assert len(endpoint_pairs)==2
                        chosen=endpoint_pairs[0]
                        if root==v and block==chosen:inc=pc*f/4
                    else:
                        good=[v for z,v in enumerate(Q) if g.ordinary(v)
                              and g.ordinary(Q[(z-1)%len(Q)]) and g.ordinary(Q[(z+1)%len(Q)])]
                        if root in good:inc=pc*f/F(12*len(good))
                if inc:
                    changed.append({'old_Q':canon(direction),'old_matching':oldM,'block':block,
                                    'r':r,'D':D,'K':str(K),'W':str(W),'pool_edges':pc,
                                    'increment':str(inc),'pool_descriptions':ps})
                delta+=inc
                rows.append({'circle_length':len(R),'block':block,'state':'qualified','r':r,'D':D,
                             'K':str(K),'W':str(W),'f':str(f),'increment':str(inc)})
    assert raw==1 and len(rows)==84 and S0+SK+SW==1-H
    assert H+delta<1
    if kind=='short':
        assert root<12 and short_s0==4 and len(changed)==2 and delta==F(1,14)
        assert all(len(r['old_Q'])==3 and r['block']==(0,8) for r in changed)
        assert H+delta==F(29966612609,80713945620)
    else:
        assert g.ordinary(root) and S0==SK==0 and shortH==F(2,9)
        assert all(len(r['old_Q'])==37 for r in changed)
        assert H+delta<=F(1847,2925)
    return {'kind':kind,'root':root,'matching':M,'cycles':cycles,'A':str(A),
            'formal_directions':len(rows),'legal_distinct_old_directions':len(keys),
            'qualified_directions':sum(r['state']=='qualified' for r in rows),
            'short_missing_directions':short_s0,'S0':str(S0),'SK':str(SK),'SW':str(SW),
            'H':str(H),'short_H':str(shortH),'long_H':str(longH),'Delta':str(delta),
            'final_load':str(H+delta),'final_slack':str(1-H-delta),'changed_directions':changed,
            'complete_ledger':rows}

def main():
    p=ROOT/'audit/narayanan01/round52/mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md'
    actual=hashlib.sha256(p.read_bytes()).hexdigest();assert actual==EXPECTED
    g=graph38();C4=(12,13,14,15)
    S=(1,16,2,17,3,18,4,19,5,20,6,21,11,*range(22,47))
    T=(0,8,7,9,10)
    assert len(S)==38 and all(g.valid_cycle(c) for c in [T,C4,S,*g.sats])
    parts=[*T,*C4,*S,*[v for c in g.sats for v in c]]
    assert len(set(parts))==len(parts)==67
    short=ledger(g,10,((7,9),(12,13)),[(14,15,8,0),S],'short')
    # A legal long pool inverse deletes the ordinary block 23,24.
    j=S.index(23);path=tuple(S[(j+k)%len(S)] for k in range(2,len(S)))
    Q=(10,)+path;M=((0,8),(7,9),(23,24));assert g.valid_cycle(Q)
    root=26;i=Q.index(root);newR=Q[i+1:]+Q[:i]+(8,0)
    long=ledger(g,root,((7,9),(23,24)),[C4,newR],'long')
    result={'draft_sha256':actual,'e':38,'q':35,'n':67,
            'scope':'one named graph, two complete physical receiving columns; independent direct operation counts',
            'short_receiver':short,'long_receiver':long}
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()

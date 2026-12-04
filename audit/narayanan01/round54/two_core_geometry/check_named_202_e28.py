#!/usr/bin/env python3
"""Literal e=28 family from DRAFT_202_CORE_ROOT_V1 section6.

Full original H,S0,SK,SW for all eight actual pools and all four exits;
complete original K/W and channels for every inverse direction. Actual
pool loss and every (2,0,2) arrival are reconstructed, not taken from bounds.
This is a drafter's named control, not independent review or an e sweep.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
import sys
import control_support as b

OUT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'named_e28'
OUT.mkdir(parents=True,exist_ok=True)
ORIGINAL_C7={
    (0,1,2,3,4,5,6),(0,1,2,3,4,5,8),
    (0,1,2,3,4,7,8),(0,1,2,3,4,9,10),
}
def h_alloc(U,v):
    original={
      (0,7,8,9,10):{9:F(1),10:F(1)},
      (4,5,6,9,10):{9:F(1),10:F(1)},
      (6,7,8,9,10):{6:F(1),8:F(1)},
      (5,6,7,9,10):{7:F(3,4),9:F(3,4),10:F(1,2)},
    }
    if U in original:return original[U].get(v,F(0))
    if U in ORIGINAL_C7:return F(2,3) if v in (1,2,3) else F(0)
    return F(2,len(U))

def pool_h(t):
    if sorted(map(len,t[2]))!=[4,b.E]:return F(0)
    R4=next(R for R in t[2] if len(R)==4)
    if sum(v in b.CORE for v in R4)!=2:return F(0)
    U=b.r25_support(t)
    return h_alloc(U,t[0]) if U else F(0)

@lru_cache(None)
def source_202(s):
    triangles=[Q for Q in s[0] if len(Q)==3]
    if len(triangles)!=1:return None
    Q=triangles[0]
    roots=[v for v in Q if v in b.CORE]
    if len(roots)!=1 or not all(x in b.CORE for p in s[2] for x in p):return None
    v=roots[0]
    collision={}
    for p in s[2]:
        ts=b.outputs(s,Q,v,p)
        assert len(ts)==4
        Us={b.r25_support(t) for t in ts}
        assert len(Us)==1
        U=next(iter(Us))
        if U:collision[p]=(U,frozenset(ts))
    if not collision:return None
    d=sum(b.adj(v,x) for p in s[2] for x in p)
    m=len(s[2])
    K,W,channels=b.metrics(s)
    A=b.phi(s[1])+F(2,3)
    assert 3<=m<=5 and d in (2,3,4)
    assert K==W==F(m+d,3)/A and K>1
    assert sum(ch['degree'] for ch in channels)==4*(m+d)
    assert F(1,12)/A/W==F(1,4*(m+d))
    pairs_by_type={j:[p for p in s[2] if sum(b.adj(v,x) for x in p)==j] for j in (0,1,2)}
    c=len(collision)
    if d in (2,4):
        assert c<=(2 if d==2 else 1)
        q=min(pairs_by_type[1])
    elif m>=4:
        assert c<=3
        q=min(pairs_by_type[0])
    else:
        assert c<=2
        q=min(p for p in s[2] if p not in collision)
    exits=b.outputs(s,Q,v,q)
    assert len(exits)==4 and all(b.r25_support(t) is None for t in exits)
    pools=[]
    f=F(1,4*(m+d))
    for p,(U,ts) in sorted(collision.items()):
        for t in sorted(ts):
            h=pool_h(t)
            H=b.old_H(t)
            rho=max(F(0),H+h-1)/H if H else F(0)
            assert 0<=rho<=h<=1
            pools.append(dict(borrowed_pair=p,support=U,target=t,h=h,H=H,rho=rho,
                              original_edge=f,removed=rho*f))
    ell=sum((p['removed'] for p in pools),F(0))
    assert ell<=4*c*f
    return dict(Q=Q,root=v,m=m,d=d,collision_pairs=tuple(collision),c=c,
                q=q,q_type=sum(b.adj(v,x) for x in q),K=K,W=W,f=f,
                ell=ell,exits=frozenset(exits),pools=pools)

def full_column(t,is_exit):
    b.check_cover(t[1],t[2],t[3],t[0])
    H=S0=SK=SW=delta=short=long=F(0)
    entries=[];arrivals=[]
    nformal=nlegal=nqual=0
    for R,p,beta,s in b.inverse_rows(t):
        if s is None:
            nformal+=2;S0+=2*beta
            entries.append(dict(circle=R,block=p,structurally_legal=False,
                                formal_directions=2,beta=beta))
            continue
        nformal+=1;nlegal+=1
        K,W,channels=b.metrics(s)
        qualified=K>=1
        f=beta/W if qualified else F(0)
        if qualified:nqual+=1;SW+=beta-f
        else:SK+=beta
        H+=f
        if len(R)==4:short+=f
        else:long+=f
        inc=F(0)
        policy=source_202(s) if qualified and is_exit else None
        if policy is not None and t in policy['exits']:
            inc=policy['ell']/4
            if inc:
                arrivals.append(dict(source=s,combined_loss=policy['ell'],
                                     q=policy['q'],q_type=policy['q_type'],
                                     collision_pairs=policy['collision_pairs'],
                                     increment=inc,complete_actual_pools=policy['pools']))
        delta+=inc
        entries.append(dict(circle=R,block=p,structurally_legal=True,
                            formal_directions=1,source=s,original_K=K,complete_W=W,
                            original_qualified=qualified,beta=beta,old_normalized=f,
                            all_original_channels=channels,actual_202_increment=inc))
    assert nformal==2*(4+b.E)
    assert H==b.old_H(t) and H+S0+SK+SW==1
    h=pool_h(t)
    rho=max(F(0),H+h-1)/H if H else F(0)
    if is_exit:
        assert h==0 and H+delta<=1
        assert len(arrivals)==2 and delta==F(1,12)
        assert S0>=4/(12*b.phi(t[2]))
    return dict(target=t,is_exit=is_exit,H=H,S0=S0,SK=SK,SW=SW,
                short_baseline=short,long_baseline=long,new_h=h,actual_rho=rho,
                actual_202_increment=delta,exit_final_load=H+delta if is_exit else None,
                full_pool_load_after_proportional_withdrawal=(1-rho)*H+h if h else None,
                formal_directions=nformal,legal_directions=nlegal,
                qualified_directions=nqual,all_arrivals=arrivals,all_inverse_slots=entries)

def enc(o):
    if isinstance(o,F):return str(o)
    if isinstance(o,(set,frozenset)):return sorted(o)
    raise TypeError(type(o).__name__)

def main():
    E=b.cycle((1,2,3,4,b.O[2],6)+b.O[3:])
    assert len(E)==b.E
    Q=b.cycle((10,b.O[0],b.O[1]))
    M=b.matching(((0,8),(7,9),(5,11)))
    s=b.source((Q,)+b.SAT,(E,),M)
    minus=b.source((b.rev(Q),)+b.SAT,(E,),M)
    b.check_cover(*s);b.check_cover(*minus)
    pol=source_202(s);polminus=source_202(minus)
    assert pol['ell']==polminus['ell']==F(1,6)
    assert pol['q']==(7,9) and len(pol['pools'])==8
    assert pol['exits']==polminus['exits']
    assert pol['K']==pol['W']==F(27,16) and pol['f']==F(1,24)
    mainch=next(ch for ch in b.metrics(s)[2] if ch['cycle']==Q)
    assert (mainch['r'],mainch['J'],mainch['degree'])==(3,0,24)
    for p in pol['pools']:
        if p['borrowed_pair']==(5,11):
            assert p['h']==p['rho']==1 and p['removed']==F(1,24)
        else:
            assert p['borrowed_pair']==(0,8) and p['h']==F(2,5) and p['rho']==0
            assert p['H']<=F(1,3)
    columns={}
    for i,p in enumerate(pol['pools']):columns[f'pool_{i:02d}']=full_column(p['target'],False)
    for i,t in enumerate(sorted(pol['exits'])):columns[f'exit_{i:02d}']=full_column(t,True)
    assert len(columns)==12
    summary=dict(status='PASS_NAMED_DRAFTER_CONTROL_NOT_INDEPENDENT_REVIEW',e=b.E,
                 graph_order=len(b.VERTICES),ordinary_count=len(b.O),
                 source=s,reverse_source=minus,main_channel=mainch,
                 complete_original_K=pol['K'],complete_W=pol['W'],
                 actual_row_loss=pol['ell'],one_chosen_q=pol['q'],
                 original_row_sum=1,restored_row_sum=F(1)-pol['ell']+4*pol['ell']/4,
                 pool_count=len(pol['pools']),exit_count=len(pol['exits']),
                 total_formal_directions=sum(c['formal_directions'] for c in columns.values()),
                 all_actual_pools=pol['pools'],
                 columns={name:{k:v for k,v in c.items() if k not in ('all_inverse_slots','all_arrivals')}
                          for name,c in columns.items()},
                 input_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in
                               (Path(__file__),Path(b.__file__),Path(__file__).parent/'DRAFT_202_CORE_ROOT_V1.md')})
    (OUT/'full_ledgers.json').write_text(json.dumps(columns,default=enc,indent=2)+'\n')
    (OUT/'summary.json').write_text(json.dumps(summary,default=enc,indent=2)+'\n')
    print(json.dumps(summary,default=enc,indent=2))

if __name__=='__main__':main()

#!/usr/bin/env python3
"""Reviewer-only adversarial arithmetic controls; not an implementation test."""
from fractions import Fraction as F
from pathlib import Path
import datetime
import hashlib
import json

HERE=Path(__file__).resolve().parent
SPEC=HERE.parent/'coupled_row_public_spec.md'
EXPECTED='01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6'

def withdrawal(H,h):
    return F(0) if H==0 else max(F(0),H+h-1)/H

def loss(P,f,rho):
    return sum((rho[t]*f[t] for t in P),F(0))

def delta(P,A,f,rho):
    # Lean real division is total with x/0=0; only boundary mutation uses it.
    return loss(P,f,rho)/len(A) if A else F(0)

def update(T,P,A,f,rho):
    d=delta(P,A,f,rho)
    return {t:f[t]-(rho[t]*f[t] if t in P else 0)+(d if t in A else 0)
            for t in T}

def record_row(name,T,P,A,f,rho):
    assert P.isdisjoint(A) and len(A)>0
    assert all(v>=0 for v in f.values())
    assert all(0<=rho[t]<=1 for t in P)
    u=update(T,P,A,f,rho)
    d=delta(P,A,f,rho)
    assert d>=0 and loss(P,f,rho)==len(A)*d
    assert all(u[t]==(1-rho[t])*f[t] for t in P)
    assert all(u[t]==f[t]+d for t in A)
    assert all(u[t]==f[t] for t in T-P-A)
    assert all(v>=0 for v in u.values())
    assert sum(u.values())==sum(f.values())
    return {'name':name,'P':sorted(P),'A':sorted(A),'loss':str(loss(P,f,rho)),
            'increment':str(d),'old_sum':str(sum(f.values())),
            'new_sum':str(sum(u.values())),'minimum_new_weight':str(min(u.values()))}

def main():
    actual=hashlib.sha256(SPEC.read_bytes()).hexdigest()
    assert actual==EXPECTED
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    scalar=[]
    for H in map(F,('0','1/8','1/2','1')):
        for h in map(F,('0','1/8','1/2','1')):
            r=withdrawal(H,h)
            final=H*(1-r)+h
            assert 0<=r<=h
            assert H*r==max(F(0),H+h-1)
            assert 0<=final<=1
            scalar.append({'H':str(H),'h':str(h),'rho':str(r),
                           'removed':str(H*r),'final_column':str(final)})

    T=set(range(8))
    f={t:v for t,v in enumerate(map(F,('0','1/7','2/3','1/9','4/5','2','0','3/2')))}
    rho={t:v for t,v in enumerate(map(F,('1','1/3','3/4','0','1/2','0','1','0')))}
    rows=[record_row('heterogeneous_unequal_counts',T,{0,1,2,3,4},{5,6},f,rho),
          record_row('empty_pool',T,set(),{5,6},f,rho),
          record_row('all_zero_losses',T,{0,3},{5},f,rho)]
    labels=[{0,1,2},{1,2,3},{2,3,4}]
    union=set().union(*labels)
    rows.append(record_row('overlapping_labels_actual_union',T,union,{5,6},f,rho))

    P1=set(range(4));P2=set(range(4,8));A=set(range(8,12))
    c=F(2,7)
    f2={t:c for t in P1|P2|A}
    rho2={t:(F(1) if t in P1 else F(1,2)) for t in P1|P2|A}
    saturated=delta(P1|P2,A,f2,rho2)
    assert saturated==F(3,2)*c==F(3,7)
    rho2[0]=F(0);rho2[4]=F(1,8)
    mixed=delta(P1|P2,A,f2,rho2)
    assert 0<=mixed<F(3,2)*c

    # Deliberately delete hypotheses or physical-set semantics.
    mutations={}
    mutations['H_upper_bound_is_needed']={
        'H':'2','h':'1/2','rho':str(withdrawal(F(2),F(1,2))),
        'violates_rho_le_h':withdrawal(F(2),F(1,2))>F(1,2)}
    mutations['h_upper_bound_is_needed_at_H_zero']={
        'H':'0','h':'2','removed':'0','claimed_excess':'1',
        'mass_identity_fails':F(0)*withdrawal(F(0),F(2))!=F(1)}
    base={0:F(1),1:F(0)};rho0={0:F(1),1:F(0)}
    true_u=update({0,1},{0},{1},base,rho0)
    duplicated_loss=sum((loss(P,base,rho0) for P in [{0},{0}]),F(0))
    bad_u={0:F(0),1:duplicated_loss}
    mutations['duplicating_labels_does_not_conserve_one_row']={
        'actual_union_sum':str(sum(true_u.values())),
        'duplicated_label_sum':str(sum(bad_u.values())),
        'old_sum':str(sum(base.values())),
        'violation':sum(bad_u.values())!=sum(base.values())}
    empty_u=update({0,1},{0},set(),base,rho0)
    mutations['empty_exit_set_breaks_conservation']={
        'new_sum':str(sum(empty_u.values())),
        'old_sum':str(sum(base.values())),
        'violation':sum(empty_u.values())!=sum(base.values())}
    overlapping=update({0,1},{0},{0},base,rho0)
    mutations['pool_exit_overlap_breaks_public_pool_formula']={
        'updated_at_pool':str(overlapping[0]),'claimed_formula':'0',
        'violation':overlapping[0]!=(1-rho0[0])*base[0]}
    bad_rho={0:F(2),1:F(0)}
    bad_weight=update({0,1},{0},{1},base,bad_rho)
    mutations['coefficient_upper_bound_is_needed']={
        'negative_pool_weight':str(bad_weight[0]),'violation':bad_weight[0]<0}
    assert all(x.get('violation',x.get('violates_rho_le_h',x.get('mass_identity_fails'))) for x in mutations.values())
    output={'spec_sha256':actual,'started_at':started,
            'ended_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'valid_scalar_controls':scalar,'valid_row_controls':rows,
            'two_pool':{'c':str(c),'saturated_increment':str(saturated),
                        'mixed_increment':str(mixed),'cap':str(F(3,2)*c)},
            'hypothesis_deletion_mutations':mutations,
            'scope':'Independent rational probes, not universal proof, Lean check, graph enumeration, or hidden holdout.'}
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()

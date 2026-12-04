#!/usr/bin/env python3
"""Independent named complete long ledgers and exact scalar identities."""
from fractions import Fraction as Q
import hashlib,importlib.util,json
from pathlib import Path

P=Path('audit/narayanan01/round54/issue_review/case202_v1_review/independent_202_check.py')
assert hashlib.sha256(P.read_bytes()).hexdigest()=='20397d0db19ac2da06d555ed2e5093ade052928e8aed24c9530d7320626a3a6c'
sp=importlib.util.spec_from_file_location('r54_reviewer_engine',P);r=importlib.util.module_from_spec(sp);sp.loader.exec_module(r)


def main_channel(s):return next(c for c in s[0] if len(c)==27)


def good_roots(s):
    c=main_channel(s)
    return {v for j,v in enumerate(c) if v not in r.CORE and c[j-1] not in r.CORE and c[(j+1)%len(c)] not in r.CORE}


def check(k):
    en=r.Engine(28);o=en.O
    if k==2:
        C4=(4,5,o[0],o[1]);S=(1,o[2],2,o[3],3,o[4],6,o[5],11)+o[6:]
    elif k==3:
        C4=(4,5,11,o[0]);S=(1,o[1],2,o[2],3,o[3],6)+o[4:]
    else:raise AssertionError(k)
    assert len(S)==28
    i=S.index(o[10]);assert S[(i+1)%len(S)]==o[11]
    c=(10,)+S[i+2:]+S[:i]
    s=en.source([c]+list(en.SAT),[C4],[(0,8),(7,9),(o[10],o[11])])
    K,W,ch=en.metrics(s);ell,pools=en.loss(s);g=good_roots(s)
    b=sum(v in r.CORE for v in c)
    assert b<=8-k and len(g)>=27-3*b and ell>0
    exits=[t for t in en.forward(s) if t[0] in g]
    assert len(exits)==4*len(s[2])*len(g) and all(not r.op.pool(en.F,t) for t in exits)
    targets=[t for t in exits if t[0]==o[16] and set(t[3])=={(7,9),(o[10],o[11])}]
    assert len(targets)==4
    t=min(targets);led=en.ledger(t);alpha=Q(8-k,27-3*(8-k));A=r.op.phi(t[2]);we=1/(4*27*A)
    cmax={2:25,3:20,4:16}[k];kappa=(3-Q(cmax,27))/A
    long_rows=[];Delta=Q(0)
    for z in led['slots']:
        if z['length']!=28:continue
        assert z['legal'] and z['qualified']
        ss=z['source'];kk,ww,cc=en.metrics(ss);assert kk>=kappa and ww>=kk
        ll,pp=en.loss(ss);gg=good_roots(ss)
        # The support-derived core-count bound belongs only to changed
        # rows with a pool loss. Unchanged long inverses retain their W.
        if ll:
            assert len(gg)>=27-3*(8-k)>0
        inc=ll/(4*len(ss[2])*len(gg)) if ll and t[0] in gg else Q(0)
        old=Q(z['normalized']);assert inc<=alpha*old and old+inc<=we
        Delta+=inc
        long_rows.append({'source':ss,'K':str(kk),'W':str(ww),'combined_loss':str(ll),'good_root_count':len(gg),'baseline':str(old),'increment':str(inc),'raw':str(we),'pool_count':len(pp)})
    assert len(long_rows)==56 and Delta<=alpha*led['L']
    assert led['L']+Delta<=56*we
    if k==3:assert led['L']+Delta<=Q(28*17,2*12*61)
    return {'k':k,'e':28,'source':s,'original_K':K,'complete_W':W,'source_b':b,'source_good_roots':sorted(g),'actual_combined_loss':ell,'actual_pool_count':len(pools),'receiving_column':t,'complete_old_ledger':led,'complete_long_rows':long_rows,'long_increment':Delta,'long_baseline_plus_increment':led['L']+Delta,'complete_H_plus_long_increment':led['H']+Delta,'raw_long_budget':56*we,'alpha':alpha,'kappa':kappa}


def scalars():
    e=28;A=Q(7*e-4,6*(e-1));k2=6*Q(3*e-28,7*e-4);a2=Q(6,e-19)
    assert k2-(1+a2)==Q(144,(7*e-4)*(e-19))
    # For e=28+t, the numerator is 11t^2+201t+144, all positive.
    # For e=30+t, the conditional 49/72 margin numerator is
    # 2*(33t^2+743t+1054), all positive.
    B28=Q(28*17,2*12*61);B30=Q(30*19,2*14*67)
    assert Q(49,72)+B28-1==Q(25,4392)
    assert 1-Q(49,72)-B30>0
    return {'e28_A':A,'e28_kappa2':k2,'e28_alpha2':a2,'e28_per_direction_final_to_raw_upper_bound':(1+a2)/k2,
            'raw_savings_polynomial_in_t_e_minus_28':[144,201,11],
            'conditional_margin_half_numerator_in_t_e_minus_30':[1054,743,33],
            'k3_long_bound_e28':B28,'k3_long_bound_e30':B30,
            'conditional_49_over_72_excess_e28':Q(49,72)+B28-1,
            'conditional_49_over_72_margin_e30':1-Q(49,72)-B30}


if __name__=='__main__':
    print(json.dumps({'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'named_k2':check(2),'named_k3':check(3),'scalar_checks':scalars()},indent=2,default=str))

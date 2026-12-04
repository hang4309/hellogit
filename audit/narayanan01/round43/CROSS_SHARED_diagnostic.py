#!/usr/bin/env python3
"""One additional actual shared column on ROUND43's SAME N40 graph.
Author diagnostic using frozen WITNESS_diagnostic.py helpers. This is not
an independent verifier, another graph order, or an all-parameter proof.
Four DISTINCT old rows, two support origins, all seven current channels,
and every actual pool withdrawal are included.
"""
from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
HELPER = HERE / 'WITNESS_diagnostic.py'
HELPER_SHA = '5ec519c62636260b3394ab5f1d6abafd4033aa844d13a5423bf13b420d967465'
assert sha256(HELPER.read_bytes()).hexdigest() == HELPER_SHA
spec = importlib.util.spec_from_file_location('round43_frozen_author_helpers', HELPER)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
assert m.N == 40 and m.QSIZE == 278 and m.NV == 307


def replacements(s):
    sig = m.signatures(s)
    assert len(sig) == 1
    name, v, p, count = sig[0]
    assert v == 2 and count == 4
    u = dict(m.SUPPORTS)[name]
    type0 = [a for a in m.dv(v,u) if not any(x in m.ADJ[v] for x in a)]
    assert len(type0) == 1
    out = set(m.outputs(s,channel=0,root=v,pair=type0[0]))
    assert len(out) == 4 and all(m.pool(t) is None for t in out)
    return out


def withdrawal(s, pools):
    ts = set(t for t in m.outputs(s) if m.pool(t))
    sig = m.signatures(s)
    assert len(sig) == 1 and len(ts) == 4
    assert all(m.pool(t) == sig[0][0] for t in ts)
    kk, ww, rr, dd, roots = m.profile(s)
    assert kk == ww == Q(8*m.N-36,7*m.N)
    assert rr[0] == 14 and dd[0] == 16*m.N-72
    assert len(set(m.outputs(s))) == sum(dd)
    loss = Q()
    records = []
    for t in sorted(ts):
        ht = m.old_load(t)
        assert ht >= Q(3*m.N,4*(m.N-2)) > Q(3,4)
        lam = (ht+m.HNEW-1)/ht
        assert Q(1,21) < lam <= m.HNEW
        raw = Q(1,4*len(s[0][0]))/m.phi(t[2])
        amount = lam*raw/ww
        assert amount > 0
        loss += amount
        records.append({'target':t,'support':m.pool(t),'H':str(ht),
                        'lambda':str(lam),'withdrawal':str(amount)})
        if t not in pools:
            channels = m.channel_records(t)
            assert len(channels) == 7
            assert all(Q(c['baseline'])>0 for c in channels)
            pools[t] = {'target':t,'support':m.pool(t),'H':str(ht),
                        'channels':channels,
                        'whole_group_residual_uniform_upper':
                            str(Q(7*(m.N-8),4*(m.N-2)))}
    return loss,records


def main():
    # Matching uses O[0:2]. R uses both other-branch pairs and O[2:N-2].
    # Four ordinary vertices separate the pairs; the cyclic end gap is large.
    ordinary = m.O[2:m.N-2]
    r = m.canon((5,6)+ordinary[:4]+(7,8)+ordinary[4:])
    assert len(r) == m.N
    retained = tuple(m.canon(m.O[m.N-2+i*m.N:m.N-2+(i+1)*m.N])
                     for i in range(6))
    mat = m.matching(((0,1),(3,4),(m.O[0],m.O[1])))
    t = m.target(2,m.SAT_DIRS,(r,)+retained,mat)
    m.check_cover(t,True)
    assert m.pool(t) is None
    inv = m.column_inventory(t)
    assert all(a[4] >= 1 for a in inv)
    pools = {}
    marked = []
    total = Q()
    for s,w,i,j,kk,ww,rr,dd in inv:
        sig = m.signatures(s)
        if not sig:
            continue
        assert len(sig) == 1 and sig[0][1] == 2
        assert t in replacements(s)
        active = s[0][0]
        theta = [k for k,x in enumerate(active) if x in m.T]
        assert len(theta) == 3
        assert all((k+2)%len(active) not in theta for k in theta)
        loss,records = withdrawal(s,pools)
        inc = loss/4
        assert inc <= m.HNEW*w/ww
        assert inc > Q(1,21*(16*m.N-72))
        total += inc
        marked.append({'source':s,'signature':sig[0],'channel':i,'block':j,
            'K':str(kk),'W':str(ww),'r':rr,'D':dd,
            'theta_positions_in_old_cycle':theta,
            'whole_row_loss':str(loss),'increment':str(inc),
            'outside_outputs':sorted(replacements(s)),'withdrawals':records})
    assert len(marked) == 4 and len({x['source'] for x in marked}) == 4
    assert sorted(x['signature'][0] for x in marked) == ['b','b','c','c']
    assert len({tuple(sorted(x['source'][0][0])) for x in marked}) == 2
    assert len(pools) == 8
    channels = m.channel_records(t)
    assert len(channels) == 7 and all(Q(c['baseline']) > 0 for c in channels)
    baseline = m.old_load(t)
    s0 = sum((Q(c['structural_deficit']) for c in channels),Q())
    sk = sum((Q(c['qualification_deficit']) for c in channels),Q())
    sw = sum((Q(c['normalization_deficit']) for c in channels),Q())
    assert s0 == Q(8,7*m.N) and sk == 0
    assert s0+sk+sw == 1-baseline
    assert total > Q(4,21*(16*m.N-72))
    assert total <= 4*m.HNEW/(14*m.N) < s0
    assert baseline+total < 1
    report = {'scope':'One additional actual target and its eight withdrawal columns on the same frozen N40 graph; author helper reuse, not independent verification or graph-order enumeration.',
        'input_helper_sha256':HELPER_SHA,'N':m.N,'q':m.QSIZE,'n':m.NV,
        'target':t,'Phi':str(m.phi(t[2])),
        'all_incoming_directions':len(inv),
        'all_qualified_directions':sum(a[4]>=1 for a in inv),
        'marked_actual_rows':marked,'withdrawal_columns':[pools[k] for k in sorted(pools)],
        'channels':channels,'baseline':str(baseline),
        'true_shared_increment':str(total),'final_load':str(baseline+total),
        'S0':str(s0),'SK':str(sk),'SW':str(sw),
        'all_parameter_actual_increment_lower':str(Q(4,21*(16*m.N-72))),
        'profile_count':m.profile.cache_info().currsize,
        'checklist':{'four_distinct_actual_rows':True,'two_directions_per_support':True,
           'single_signature_per_changed_row':True,'original_K_and_full_W':True,
           'four_pool_losses_once_per_actual_row':True,'seven_positive_baselines':True,
           'whole_group_residual_uniformly_below_two':True,
           'all_unchanged_ancestors_retained':True,'same_N40_graph_only':True,
           'finite_check_not_proof':True,'Lean_Lake_CI_run':False}}
    out = HERE/'CROSS_SHARED_results.json'
    out.write_text(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n')
    summary = {'N':m.N,'q':m.QSIZE,'n':m.NV,'Phi':report['Phi'],
        'marked_rows':len(marked),'marked_K_W':[x['K'] for x in marked],
        'marked_r_D':[(x['r'][0],x['D'][0]) for x in marked],
        'actual_withdrawal_columns':len(pools),
        'pool_loads':[pools[k]['H'] for k in sorted(pools)],
        'repair_baseline':str(baseline),'true_shared_increment':str(total),
        'final_load':str(baseline+total),'S0':str(s0),'SK':str(sk),'SW':str(sw),
        'qualified_channels':[c['qualified_directions'] for c in channels],
        'profile_count':report['profile_count'],'output':str(out),
        'result_sha256':sha256(out.read_bytes()).hexdigest()}
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    main()

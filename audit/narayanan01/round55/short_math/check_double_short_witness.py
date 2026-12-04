#!/usr/bin/env python3
"""Named e=28 drafter control, not an unbounded proof or independent review.

Use the frozen R54 graph/original-inverse primitives, with ONLY the stated
ordinary vertex count changed to q=e+1. The new ledger and all pool tests
below are explicit. No graph-order search is performed.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib
import importlib.util
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = ROOT / 'audit/narayanan01/round54/two_core_geometry/control_support.py'
BASE_SHA = '0aced8905a7419380cd06a92bff69decdb024115d7880ff9031c885c9be6ca16'


def load_support():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == BASE_SHA
    spec = importlib.util.spec_from_file_location('r55_frozen_r54_primitives', BASE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.E = 28
    mod.O = tuple(range(100, 100 + mod.E + 1))
    mod.VERTICES = set(mod.CORE + mod.O + sum(mod.SAT, ()))
    return mod


def main():
    g = load_support()
    e = g.E
    o = lambda i: 100 + i
    long = (1,o(6),2,o(7),3,o(8),4,o(9),11) + tuple(o(i) for i in range(10,e+1))
    p = g.pair(o(0),o(1))
    r1 = (0,8,o(2),o(3))
    r2 = (5,6,o(4),o(5))
    receiver = g.target(10, g.SAT, (r1,r2,long), ((7,9),p))
    g.check_cover(receiver[1],receiver[2],receiver[3],receiver[0])
    assert len(long) == e
    A = g.phi(receiver[2])
    assert A == F(11*e-8,6*(e-1))

    def ledger(t):
        H = S0 = SK = SW = F(0)
        rows = []
        classes = Counter()
        for R, block, beta, s in g.inverse_rows(t):
            row = dict(circle=R, block=block, raw=str(beta))
            if s is None:
                S0 += 2*beta
                row.update(directions=2, status='structurally_invalid')
            else:
                K,W,channels = g.metrics(s)
                Q = next(C for C in s[0] if C not in g.SAT)
                main_data = next(c for c in channels if c['cycle'] == Q)
                row.update(directions=1, source=s, K=str(K), W=str(W), channels=channels)
                if K < 1:
                    SK += beta
                    row['status'] = 'original_K_rejected'
                else:
                    H += beta/W
                    SW += beta-beta/W
                    row.update(status='admitted', normalized=str(beta/W))
                classes[(len(R),main_data['r'],main_data['J'],main_data['degree'],str(K),str(W))] += 1
            rows.append(row)
        assert H+S0+SK+SW == 1
        return dict(H=str(H),S0=str(S0),SK=str(SK),SW=str(SW),rows=rows,
                    classes=[dict(length=k[0],r=k[1],J=k[2],degree=k[3],K=k[4],W=k[5],directions=v)
                             for k,v in sorted(classes.items())])

    all_sources = []
    increment = F(0)
    for tag, Q, coreM, h in (
        ('T', (10,o(2),o(3)), ((0,8),(7,9)), F(1)),
        ('V', (10,o(4),o(5)), ((5,6),(7,9)), F(1,2)),
    ):
        retained = r2 if tag == 'T' else r1
        for C in (g.cycle(Q),g.rev(Q)):
            s = g.source(g.SAT+(C,), (retained,long), coreM+(p,))
            K,W,channels = g.metrics(s)
            assert K == W == F(7,3)/A
            c = F(1,28)
            pools = []
            for root in C:
                for borrow in s[2]:
                    for t in sorted(g.outputs(s,C,root,borrow)):
                        support = g.r25_support(t)
                        if support is None:
                            continue
                        assert root == 10 and borrow == p
                        expected = (0,7,8,9,10) if tag == 'T' else (5,6,7,9,10)
                        assert support == expected
                        pool_ledger = ledger(t)
                        H = F(pool_ledger['H'])
                        rho = max(F(0),H+h-1)/H
                        assert rho > 0
                        pools.append(dict(target=t, h=str(h), rho=str(rho), ledger=pool_ledger))
            assert len(pools) == 4
            ell = sum((F(z['rho'])*c for z in pools),F(0))
            if tag == 'T':
                assert ell == F(1,7)
            else:
                HH = F(pools[0]['ledger']['H'])
                assert all(F(z['ledger']['H']) == HH for z in pools)
                assert HH-F(1,2) >= F(3*e-68,84*(e-4)) > 0
                assert ell == F(1,7)*(1-F(1,2)/HH)
                long_rows = [row for row in pools[0]['ledger']['rows'] if len(row['circle']) == e]
                assert sum(row['directions'] for row in long_rows if row['status']=='structurally_invalid') == 16
                assert all(row['status'] == 'admitted' for row in long_rows if 'K' in row)
                assert all(cn['r'] in (18,19,21) for row in long_rows if 'channels' in row
                           for cn in row['channels'] if cn['length'] == e-1)
            chosen = g.pair(0,8) if tag == 'T' else g.pair(5,6)
            exits = g.outputs(s,C,10,chosen)
            assert len(exits) == 4 and receiver in exits
            assert all(g.r25_support(t) is None for t in exits)
            increment += ell/4
            all_sources.append(dict(tag=tag, source=s, K=str(K), W=str(W), f=str(c),
                                    combined_loss=str(ell), increment_here=str(ell/4),pools=pools))

    receiver_ledger = ledger(receiver)
    final = F(receiver_ledger['H'])+increment
    assert final <= 1
    assert F(receiver_ledger['S0']) >= 8/(12*A)
    result = dict(status='PASS',scope='one named e=28 drafter control; not an unbounded proof',
                  input_primitives_sha256=hashlib.sha256(BASE.read_bytes()).hexdigest(),
                  e=e,q=e+1,n=e+33,A=str(A),receiver=receiver,
                  distinct_arriving_directions=4, distinct_arriving_actual_C4_channels=2,
                  increment=str(increment),final_load=str(final),
                  complete_receiver_ledger=receiver_ledger,sources=all_sources)
    text = json.dumps(result,indent=2,sort_keys=True)
    (HERE/'double_short_witness_e28.json').write_text(text+'\n')
    print(json.dumps({k:result[k] for k in ('status','e','q','n','A','distinct_arriving_directions',
                                        'distinct_arriving_actual_C4_channels','increment','final_load')},indent=2))
    print(json.dumps([dict(tag=s['tag'],loss=s['combined_loss'],pool_H=s['pools'][0]['ledger']['H'])
                      for s in all_sources],indent=2))


if __name__ == '__main__':
    main()

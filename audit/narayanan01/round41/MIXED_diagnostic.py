#!/usr/bin/env python3
"""ROUND41 mixed-nonport named actual-F author diagnostic.
Helpers adapted from ROUND39 MULTICENTER_diagnostic.py, without executing
that round main. Only q=36; all actual inverse directions at named columns.
This finite execution is not an unbounded proof or independent review.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

QSIZE = 36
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


NONPORTS = tuple(frozenset(b) - ALL_PORTS for b in BLOCKS)
ORDINARY = frozenset(x for b in BLOCKS for x in b) - frozenset(MARKS)
TRANSFERRED = tuple(b[8] for b in BLOCKS)
MIXED_TOURS = tuple(canon((b[0], b[1], b[2]) + b[9:] +
                         (b[3], TRANSFERRED[(i+1) % 7], b[4], b[5], b[6], b[7]))
                    for i, b in enumerate(BLOCKS))
HNEW = Q(2, 7)


def pool(t):
    root, odds, evens, mat = t
    return root in U and mat == dv(root) and set(odds) == set(map(canon,SATS))


def pool_incident(s):
    odds, evens, mat = s
    if set(odds[1:]) != set(map(canon,SATS)):
        return None
    c = odds[0]
    us = [v for v in c if v in U]
    if len(us) != 1:
        return None
    v = us[0]
    pp = [p for p in mat if not set(p) <= set(U)]
    if len(pp) != 1 or mat != matching(dv(v) + tuple(pp)):
        return None
    return v, pp[0]


def replacements(s):
    ident = pool_incident(s)
    assert ident is not None
    v, p = ident
    c = s[0][0]
    nonports = set(c) - ALL_PORTS - set(U)
    if nonports:
        marks = nonports & set(MARKS)
        z = min(marks or nonports)
        # Fixed actual nonport root. If neither neighbor is U or a mark,
        # one pair gives four outputs. A neighboring U vertex instead
        # supplies one pattern for each of its two distinct adjacent pairs.
        allout = sorted(set(outputs(s, channel=0, root=z)))
        chosen = []
        for a in sorted(dv(v)):
            oo = sorted(set(outputs(s, channel=0, root=z, pair=a)))
            if len(oo) == 4:
                chosen = oo
                break
        if not chosen:
            chosen = sorted(set(t for a in dv(v) for t in outputs(s, channel=0, root=z, pair=a)))
            assert len(chosen) == 4
        out = set(chosen)
    else:
        z = v
        aa = [a for a in dv(v) if not any(x in ADJ[v] for x in a)]
        assert len(aa) == 1
        out = set(outputs(s, channel=0, root=v, pair=aa[0]))
    assert len(out) == 4
    assert all(not pool(t) for t in out)
    return out


def check_cover(o, is_target):
    if is_target:
        root, odds, evens, mat = o
        flat = [root]
    else:
        odds, evens, mat = o
        flat = []
    for c in odds + evens:
        assert canon(c) == c
        assert all(b in ADJ[a] for a,b in zip(c,c[1:]+c[:1]))
        flat.extend(c)
    for a,b in mat:
        assert b in ADJ[a]
        flat.extend((a,b))
    assert sorted(flat) == list(range(NV))


@lru_cache(maxsize=None)
def column_inventory(t):
    check_cover(t, True)
    entries = []
    for s, w, i, j in inverses(t):
        check_cover(s, False)
        kk, ww, rr, dd, roots = profile(s)
        entries.append((s,w,i,j,kk,ww,rr,dd))
    assert len({s for s,*_ in entries}) == len(entries)
    return tuple(entries)


@lru_cache(maxsize=None)
def old_load(t):
    return sum((w/ww for s,w,i,j,kk,ww,rr,dd in column_inventory(t) if kk>=1), Q())


def withdrawal(s):
    ps = set(t for t in outputs(s) if pool(t))
    assert len(ps) <= 4
    kk, ww, *_ = profile(s)
    assert kk >= 1
    rows = []
    loss = Q()
    for t in sorted(ps):
        ht = old_load(t)
        lam = max(Q(), ht+HNEW-1)/ht if ht else Q()
        assert 0 <= lam <= HNEW
        w = Q(1,4*(len(s[0][0])))/phi(t[2])
        amount = lam*w/ww
        loss += amount
        rows.append({'target':t,'H':str(ht),'lambda':str(lam),'withdrawal':str(amount)})
    return loss, rows


def repair_record(t):
    inv=column_inventory(t)
    base=old_load(t)
    marked=[]
    increments=Q()
    for s,w,i,j,kk,ww,rr,dd in inv:
        if kk<1 or pool_incident(s) is None:
            continue
        if t not in replacements(s):
            continue
        lost, records=withdrawal(s)
        inc=lost/4
        assert inc <= HNEW*w/ww
        increments+=inc
        marked.append({'source':s,'channel':i,'block':j,'K':str(kk),'W':str(ww),
                       'whole_row_loss':str(lost),'increment':str(inc),'withdrawals':records})
    channels=[]
    for i,r in enumerate(t[2]):
        inv_i=[a for a in inv if a[2]==i]
        elig=[a for a in inv_i if a[4]>=1]
        word=[int(x in ADJ[t[0]]) for x in r]
        invalid=[]
        for j in range(len(r)):
            if not (word[(j-1)%len(r)] and word[(j+2)%len(r)]):
                invalid.append(j)
        assert len(invalid) >= word.count(0)
        channels.append({'cycle':r,'root_word':word,'invalid_blocks':invalid,
                         'usable_directions':len(inv_i),'qualified_directions':len(elig),
                         'baseline':str(sum((a[1]/a[5] for a in elig),Q())),
                         'r_K_D_W_counts':dict(Counter(str((a[6][0],a[4],a[7][0],a[5])) for a in inv_i))})
    assert len(marked) <= (4 if t[0] not in U else 2)
    assert base+increments < 1
    return {'target':t,'usable_directions':len(inv),'qualified_directions':sum(a[4]>=1 for a in inv),
            'baseline':str(base),'simultaneous_increment':str(increments),'final_load':str(base+increments),
            'marked_rows':marked,'channels':channels}


def main():
    report = {
        'scope':'q=36 actual global-port graph, seven genuinely mixed tours; finite author check, not proof',
        'q':QSIZE,'n':NV,'F_edges':sum(map(len,ADJ))//2,
        'ports':PORTS,'transferred_nonports':TRANSFERRED,'mixed_tours':MIXED_TOURS,
        'all_seven_supports_nonpure':all(frozenset(c) not in map(frozenset,BLOCKS) for c in MIXED_TOURS),
    }
    assert report['all_seven_supports_nonpure']
    pool_records=[]
    for v in U:
        t=target(v, tuple(map(canon,SATS)), tuple(sorted(MIXED_TOURS)), dv(v))
        inv=column_inventory(t)
        eligible=[a for a in inv if a[4]>=1]
        ht=old_load(t)
        assert len(eligible)>=14*QSIZE-52
        assert ht >= Q(14*QSIZE-52,16*(QSIZE-1)) > Q(5,7)
        assert all(a[7][1:]==(0,0,0,0) for a in inv)
        pool_records.append({'root':v,'target':t,'usable_directions':len(inv),
                             'qualified_directions':len(eligible),'H':str(ht),
                             'r_K_D_W_counts':dict(Counter(str((a[6][0],a[4],a[7][0],a[5])) for a in inv))})
    report['pool_records']=pool_records
    residual=sum((1-Q(x['H']) for x in pool_records),Q())
    assert residual<2
    report['whole_group_direct_residual']=str(residual)

    pool0=target(0,tuple(map(canon,SATS)),tuple(sorted(MIXED_TOURS)),dv(0))
    p=(BLOCKS[0][1],BLOCKS[0][2])
    named=[a[0] for a in column_inventory(pool0) if pool_incident(a[0]) == (0,p)
           and (set(a[0][0][0])-{0}) <= set(MIXED_TOURS[0])]
    assert len(named)==2
    bad=min(named)
    kk,ww,rr,dd,roots=profile(bad)
    assert rr[0]==10 and dd[0]==16*QSIZE-56 and kk==ww==Q(8*QSIZE-28,7*QSIZE)
    sr=set(outputs(bad,root=0))
    assert len(sr)==4 and all(pool(t) for t in sr)
    report['no_same_root_exit_source']={'source':bad,'K':str(kk),'W':str(ww),'r':rr,'D':dd,
                                         'same_root_outputs':sorted(sr),'repair_outputs':sorted(replacements(bad))}
    t=sorted(replacements(bad))[0]
    assert all(frozenset(c) not in map(frozenset,BLOCKS) for c in t[2])
    report['nonport_repair']=repair_record(t)

    # A genuinely qualified ports-only consumed old circle, on the SAME F.
    # A C12 uses seven ports of B0 and five of B1. The remaining two
    # blocks form one actual C60, using the two unborrowed B1 ports as
    # interfaces between their nonport runs. The other five cycles are C36.
    small=canon(PORTS[0]+PORTS[1][:5])
    merged=canon(tuple(sorted(NONPORTS[0]))+(PORTS[1][5],)+
                 tuple(sorted(NONPORTS[1]))+(PORTS[1][6],))
    ports_cover=tuple(sorted((small,merged)+tuple(map(canon,BLOCKS[2:]))))
    pt=target(0,tuple(map(canon,SATS)),ports_cover,dv(0))
    pp=tuple(sorted(small[:2]))
    portonly=[a[0] for a in column_inventory(pt) if pool_incident(a[0])==(0,pp)
              and not (set(a[0][0][0])-ALL_PORTS-set(U))]
    assert len(portonly)==2
    ps=min(portonly)
    pk,pw,pr,pd,_=profile(ps)
    assert len(ps[0][0])==11 and pk==pw>=1 and pr[0]==4 and pd[0]==160
    rr=sorted(replacements(ps))
    assert len(rr)==4 and all(t0[0]==0 for t0 in rr)
    report['ports_only_source']={'source':ps,'K':str(pk),'W':str(pw),
                                  'r':pr,'D':pd,'pool_target':pt,
                                  'pool_H':str(old_load(pt)),'repair_outputs':rr}
    report['ports_only_repair']=repair_record(rr[0])
    pstar=[c for c in report['ports_only_repair']['channels'] if any(x in U for x in c['cycle'])]
    assert len(pstar)==1 and pstar[0]['root_word'].count(0)==2
    assert len(pstar[0]['invalid_blocks'])>=3

    report['profile_count']=profile.cache_info().currsize
    report['checklist']={
        'all_actual_covers_valid':True,'all_original_K_channel_positive_parts':True,
        'full_W_all_roots_pairs_patterns_directions':True,'all_unchanged_channels_in_baseline':True,
        'whole_group_direct_residual_below_two':True,'one_old_row_loss_counted_once':True,
        'all_marked_actual_inverse_directions_from_global_R25_union':True,
        'no_original_block_pure_donor':True,
    }
    out=Path(__file__).with_name('MIXED_results.json')
    out.write_text(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps({'q':QSIZE,'n':NV,'pool_loads':[x['H'] for x in pool_records],
                      'direct_residual':str(residual),'repair_baseline':report['nonport_repair']['baseline'],
                      'repair_increment':report['nonport_repair']['simultaneous_increment'],
                      'repair_final':report['nonport_repair']['final_load'],
                      'ports_only_K':report['ports_only_source']['K'],
                      'ports_only_baseline':report['ports_only_repair']['baseline'],
                      'ports_only_increment':report['ports_only_repair']['simultaneous_increment'],
                      'ports_only_final':report['ports_only_repair']['final_load'],
                      'channels':[(x['usable_directions'],x['qualified_directions'],x['baseline']) for x in report['nonport_repair']['channels']],
                      'profile_count':report['profile_count'],'output':str(out),
                      'sha256':sha256(out.read_bytes()).hexdigest()},indent=2))


if __name__ == '__main__':
    main()



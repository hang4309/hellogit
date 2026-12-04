#!/usr/bin/env python3
"""ROUND42 dense ordinary-core named actual-F author diagnostic.
Helpers adapted from ROUND41 MIXED_diagnostic.py; not an independent verifier.
One q=128 graph and one named cover: C6 + 4 C38 + C738.
All actual inverse slots, original channelwise K, full W, and withdrawals
are counted. This finite execution is not the all-parameter proof.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

QSIZE = 128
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


# Genuinely dense ordinary-cross-block extension. Marks retain exactly
# their original own-block + all-port + designated-U neighborhoods.
DENSE_ORDINARY = tuple(a for block in BLOCKS for a in block if a not in MARKS)
for i, a in enumerate(DENSE_ORDINARY):
    for b in DENSE_ORDINARY[i + 1:]:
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
    # A fixed actual support, not a private group label. This special
    # branch is used for every direction/tour on SMALL_SUPPORT, with
    # four mark-free C38 supports and a giant all-mark support retained.
    special = (len(c)==5 and set(c)-set(U) | set(p) == SMALL_SUPPORT
               and sorted(map(len,s[1]))==[38,38,38,38,GIANT_LENGTH]
               and sum(set(r)>=set(MARKS) for r in s[1])==1
               and all(not (set(r)&set(MARKS)) for r in s[1] if len(r)==38))
    j=c.index(v)
    neighbors={c[j-1],c[(j+1)%len(c)]}
    if special:
        interior=set(c)-set(U)-neighbors
        assert interior and interior <= ORDINARY-ALL_PORTS
        z=min(interior)
        out=set(outputs(s,channel=0,root=z,pair=min(dv(v))))
    elif not (neighbors & set(MARKS)):
        a=[a for a in dv(v) if not any(x in ADJ[v] for x in a)]
        assert len(a)==1
        out=set(outputs(s,channel=0,root=v,pair=a[0]))
    else:
        # The only mark adjacent to v is its own y_v.
        assert len(neighbors & set(MARKS))==1
        z=next(iter(neighbors & set(MARKS)))
        out=set(t for a in dv(v) for t in outputs(s,channel=0,root=z,pair=a))
    assert len(out)==4 and all(not pool(t) for t in out)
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
                         'structural_deficit':str(2*len(invalid)*Q(1,4*(len(r)-1))/phi(t[2])),
                         'qualification_deficit':str((len(inv_i)-len(elig))*Q(1,4*(len(r)-1))/phi(t[2])),
                         'normalization_deficit':str(sum((a[1]*(1-1/a[5]) for a in elig),Q())),
                         'r_K_D_W_counts':dict(Counter(str((a[6][0],a[4],a[7][0],a[5])) for a in inv_i))})
    assert len(marked) <= (4 if t[0] not in U else 2)
    assert base+increments < 1
    return {'target':t,'usable_directions':len(inv),'qualified_directions':sum(a[4]>=1 for a in inv),
            'baseline':str(base),'simultaneous_increment':str(increments),'final_load':str(base+increments),
            'marked_rows':marked,'channels':channels,
            'structural_deficit':str(sum((Q(x['structural_deficit']) for x in channels),Q())),
            'qualification_deficit':str(sum((Q(x['qualification_deficit']) for x in channels),Q())),
            'normalization_deficit':str(sum((Q(x['normalization_deficit']) for x in channels),Q()))}


SMALL_SUPPORT=frozenset(BLOCKS[0][8:14])
GIANT_LENGTH=7*QSIZE-158

def main():
    small=canon(tuple(sorted(SMALL_SUPPORT)))
    header=tuple(x for i,b in enumerate(BLOCKS)
                 for x in (b[1],b[0],b[2],b[14]))
    used=set(small)|set(header)
    available=sorted(set(ORDINARY)-used)
    medium=tuple(canon(tuple(available[38*i:38*(i+1)])) for i in range(4))
    used.update(x for r in medium for x in r)
    giant=canon(header+tuple(sorted(set(DENSE_ORDINARY)-used)))
    assert len(giant)==GIANT_LENGTH
    covers=tuple(sorted((small,)+medium+(giant,)))
    assert sum(map(len,covers))==7*QSIZE
    assert sorted(map(len,covers))==[6,38,38,38,38,GIANT_LENGTH]
    pp=tuple(sorted(small[:2]))
    pool_records=[]
    for v in U:
        t=target(v,tuple(map(canon,SATS)),covers,dv(v))
        inv=column_inventory(t)
        ht=old_load(t)
        assert ht>Q(4,5)
        assert all(a[7][1:]==(0,0,0,0) for a in inv)
        channels=[]
        for i,r in enumerate(t[2]):
            ii=[a for a in inv if a[2]==i]
            ee=[a for a in ii if a[4]>=1]
            channels.append({'cycle':r,'usable_directions':len(ii),
                             'qualified_directions':len(ee),
                             'baseline':str(sum((a[1]/a[5] for a in ee),Q())),
                             'r_K_D_W_counts':dict(Counter(str((a[6][0],a[4],a[7][0],a[5])) for a in ii))})
        pool_records.append({'target':t,'H':str(ht),'channels':channels})
    residual=sum((1-Q(x['H']) for x in pool_records),Q())
    assert residual<2
    p0=target(0,tuple(map(canon,SATS)),covers,dv(0))
    ss=[a[0] for a in column_inventory(p0) if pool_incident(a[0])==(0,pp)
        and len(a[0][0][0])==5]
    assert len(ss)==2
    s=min(ss)
    kk,ww,rr,dd,roots=profile(s)
    assert kk==ww==Q(16,5)/phi(covers)>1 and rr[0]==4 and dd[0]==64
    repairs=sorted(replacements(s))
    assert len(repairs)==4
    t=repairs[0]
    rec=repair_record(t)
    assert len(rec['marked_rows'])==2
    assert all(Q(x['increment'])>0 for x in rec['marked_rows'])
    structur=Q(rec['structural_deficit'])
    qualify=Q(rec['qualification_deficit'])
    norm=Q(rec['normalization_deficit'])
    incr=Q(rec['simultaneous_increment'])
    assert structur+qualify+norm==1-Q(rec['baseline'])
    assert 0<structur<incr
    assert structur==Q(6,GIANT_LENGTH-1)/phi(covers)
    assert incr>=Q(3,896)
    assert Q(rec['final_load'])<1
    # A mark-free C38 supplies COMPLETE occupied normalization deficits.
    donors=[x for x in rec['channels'] if len(x['cycle'])==38]
    assert len(donors)==4
    for x in donors:
        assert x['usable_directions']==x['qualified_directions']==76
        assert not x['invalid_blocks']
        assert Q(x['normalization_deficit'])==Q(19,37)/phi(covers)-Q(19,148)
        assert Q(x['normalization_deficit'])>incr
    report={'scope':'One named q128 dense ordinary-core graph; finite author transcription, not independent verification or infinite proof',
            'q':QSIZE,'n':NV,'F_edges':sum(map(len,ADJ))//2,
            'added_ordinary_cross_edges':21*(QSIZE-8)**2,
            'old_graph_ordinary_nonport_cross_pairs':21*(QSIZE-8)**2,
            'new_graph_ordinary_core_complete':True,
            'small_support':sorted(SMALL_SUPPORT),'four_medium_tours':medium,
            'giant_tour':giant,'Phi':str(phi(covers)),
            'pool_records':pool_records,'whole_group_direct_residual':str(residual),
            'source':s,'source_K':str(kk),'source_W':str(ww),'source_r':rr,'source_D':dd,
            'source_repair_outputs':repairs,'repair':rec,
            'profile_count':profile.cache_info().currsize,
            'checklist':{'all_actual_inverse_directions':True,'original_K_channel_positive_parts':True,
                         'full_W_all_roots_pairs_patterns_directions':True,'all_unchanged_baselines_included':True,
                         'whole_group_direct_residual_below_two':True,'two_positive_actual_marked_directions':True,
                         'each_actual_row_all_pool_withdrawals_once':True,'exact_structural_reserve_below_true_increment':True,
                         'occupied_normalization_deficits_pay_shortfall':True,
                         'not_a_graph_size_sweep':True}}
    out=Path(__file__).with_name('WITNESS_results.json')
    out.write_text(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps({'q':QSIZE,'n':NV,'Phi':report['Phi'],'K_W':str(kk),
                      'pool_loads':[x['H'] for x in pool_records],
                      'whole_group_direct_residual':str(residual),
                      'repair_root':t[0],'repair_baseline':rec['baseline'],
                      'true_shared_increment':rec['simultaneous_increment'],
                      'exact_structural_deficit':rec['structural_deficit'],
                      'qualification_deficit':rec['qualification_deficit'],
                      'normalization_deficit':rec['normalization_deficit'],
                      'final_load':rec['final_load'],
                      'channels':[{k:x[k] for k in ['usable_directions','qualified_directions','baseline','structural_deficit','qualification_deficit','normalization_deficit']} for x in rec['channels']],
                      'profile_count':report['profile_count'],'output':str(out),'sha256':sha256(out.read_bytes()).hexdigest()},indent=2))

if __name__=='__main__':
    main()

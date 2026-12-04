#!/usr/bin/env python3
"""ROUND43 named double-C7 theta actual-F author diagnostic.
Canonical cycles, I operations, profiles and inverse helpers adapt the
ROUND42 author diagnostic, not an independent verification implementation.
One N=40 graph (q=278,n=307), two support contexts, every inverse channel,
original K, complete W, and eight shared-row pool withdrawals are retained.
Finite execution is not the infinite proof in WITNESS_ANALYSIS.md.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

N = 40
QSIZE = 7*N-2
UB = (0,1,2,3,4,5,6)
UC = (0,1,2,3,4,7,8)
SUPPORTS = (("b",UB),("c",UC))
T = frozenset(range(9))
O = tuple(range(9,9+QSIZE))
SATS = tuple(tuple(range(9+QSIZE+5*i,9+QSIZE+5*(i+1))) for i in range(4))
NV = 29+QSIZE
ADJ = [set() for _ in range(NV)]


def join(a,b):
    ADJ[a].add(b)
    ADJ[b].add(a)


def cycle_edges(c):
    for a,b in zip(c,c[1:]+c[:1]):
        join(a,b)


cycle_edges(UB)
cycle_edges(UC)
for i,a in enumerate(O):
    for b in O[i+1:]:
        join(a,b)
    for b in T:
        join(a,b)
for c in SATS:
    cycle_edges(c)
    join(0,c[0])


def canon(c):
    c = tuple(c)
    i = c.index(min(c))
    return c[i:] + c[:i]


def both(c):
    return (canon(c), canon(tuple(reversed(c))))


def matching(pairs):
    return tuple(sorted(tuple(sorted(p)) for p in pairs))


def dv(v, u):
    j = u.index(v)
    path = tuple(u[(j+k) % len(u)] for k in range(1,len(u)))
    return matching(zip(path[::2],path[1::2]))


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


SAT_DIRS = tuple(map(canon,SATS))
HNEW = Q(2,7)


def pool(t):
    v, odds, evens, mat = t
    if tuple(sorted(odds)) != tuple(sorted(SAT_DIRS)):
        return None
    found=[name for name,u in SUPPORTS if v in u and mat==dv(v,u)]
    assert len(found)<=1
    return found[0] if found else None


@lru_cache(maxsize=None)
def signatures(s):
    odds,evens,mat=s
    if len(mat)!=4 or tuple(odds[1:])!=tuple(sorted(SAT_DIRS)):
        return ()
    c=odds[0]
    mm=set(mat)
    found=[]
    for name,u in SUPPORTS:
        for v in u:
            if v not in c:
                continue
            dm=set(dv(v,u))
            if not dm<=mm:
                continue
            p=next(iter(mm-dm))
            ts=set(outputs(s,channel=0,root=v,pair=p))
            assert all(pool(t)==name for t in ts)
            if ts:
                found.append((name,v,p,len(ts)))
    return tuple(found)


def dual_replacements(s):
    sig=signatures(s)
    assert len(sig)==2
    assert {x[0] for x in sig}=={'b','c'}
    v=sig[0][1]
    assert v==sig[1][1] and v in (0,2,4)
    common=set(dv(v,UB))&set(dv(v,UC))
    assert len(common)==2
    out=set(t for p in common for t in outputs(s,channel=0,root=v,pair=p))
    assert len(out)==8 and all(pool(t) is None for t in out)
    return out


def check_cover(obj,is_target):
    if is_target:
        root,odds,evens,mat=obj
        flat=[root]
    else:
        odds,evens,mat=obj
        flat=[]
    for c in odds+evens:
        assert canon(c)==c
        assert all(b in ADJ[a] for a,b in zip(c,c[1:]+c[:1]))
        flat.extend(c)
    for a,b in mat:
        assert b in ADJ[a]
        flat.extend((a,b))
    assert sorted(flat)==list(range(NV))


@lru_cache(maxsize=None)
def column_inventory(t):
    check_cover(t,True)
    entries=[]
    for s,w,i,j in inverses(t):
        check_cover(s,False)
        kk,ww,rr,dd,roots=profile(s)
        assert rr[1:]==tuple(39 if 0 in {x for p in s[2] for x in p} else 40 for _ in SATS)
        assert dd[1:]==(0,0,0,0)
        entries.append((s,w,i,j,kk,ww,rr,dd))
    assert len({s for s,*_ in entries})==len(entries)
    return tuple(entries)


@lru_cache(maxsize=None)
def old_load(t):
    return sum((w/ww for s,w,i,j,kk,ww,rr,dd in column_inventory(t) if kk>=1),Q())


def channel_records(t):
    inv=column_inventory(t)
    result=[]
    for i,r in enumerate(t[2]):
        ii=[a for a in inv if a[2]==i]
        ee=[a for a in ii if a[4]>=1]
        word=[int(x in ADJ[t[0]]) for x in r]
        invalid=[j for j in range(len(r)) if not(word[(j-1)%len(r)] and word[(j+2)%len(r)])]
        w=Q(1,4*(len(r)-1))/phi(t[2])
        result.append({'cycle':r,'root_word':word,'invalid_blocks':invalid,
            'usable_directions':len(ii),'qualified_directions':len(ee),
            'baseline':str(sum((a[1]/a[5] for a in ee),Q())),
            'structural_deficit':str(2*len(invalid)*w),
            'qualification_deficit':str((len(ii)-len(ee))*w),
            'normalization_deficit':str(sum((a[1]*(1-1/a[5]) for a in ee),Q())),
            'r_K_D_W_counts':dict(Counter(str((a[6][0],a[4],a[7][0],a[5])) for a in ii))})
    return result


def withdrawal(s):
    ps=set(t for t in outputs(s) if pool(t))
    assert len(ps)==8
    assert Counter(pool(t) for t in ps)==Counter({'b':4,'c':4})
    kk,ww,*_=profile(s)
    assert kk>=1
    lost=Q()
    records=[]
    for t in sorted(ps):
        ht=old_load(t)
        lam=max(Q(),ht+HNEW-1)/ht if ht else Q()
        assert Q(1,21)<lam<=HNEW
        raw=Q(1,4*len(s[0][0]))/phi(t[2])
        amount=lam*raw/ww
        assert amount>0
        lost+=amount
        records.append({'target':t,'support':pool(t),'H':str(ht),
                        'lambda':str(lam),'withdrawal':str(amount)})
    return lost,records


def repair_record(t):
    assert pool(t) is None
    inv=column_inventory(t)
    base=old_load(t)
    marked=[]
    total=Q()
    for s,w,i,j,kk,ww,rr,dd in inv:
        sig=signatures(s)
        if not sig:
            continue
        # This named actual target has only the two dual-signature inverses.
        assert len(sig)==2
        assert kk>=1 and t in dual_replacements(s)
        loss,records=withdrawal(s)
        inc=loss/8
        assert inc<=HNEW*w/ww
        assert inc>Q(1,21*dd[0])
        total+=inc
        marked.append({'source':s,'signatures':sig,'channel':i,'block':j,
            'K':str(kk),'W':str(ww),'D':dd,'whole_row_loss':str(loss),
            'increment':str(inc),'withdrawals':records})
    assert len(marked)==2
    channels=channel_records(t)
    assert len(channels)==7 and all(Q(c['baseline'])>0 for c in channels)
    s0=sum((Q(c['structural_deficit']) for c in channels),Q())
    sk=sum((Q(c['qualification_deficit']) for c in channels),Q())
    sw=sum((Q(c['normalization_deficit']) for c in channels),Q())
    assert s0+sk+sw==1-base
    assert s0==Q(4,7*N) and sk==0
    assert total<2*HNEW/(14*N)<s0
    assert base+total<1
    return {'target':t,'all_incoming_directions':len(inv),
        'all_qualified_directions':sum(a[4]>=1 for a in inv),
        'baseline':str(base),'true_shared_increment':str(total),
        'final_load':str(base+total),'structural_deficit':str(s0),
        'qualification_deficit':str(sk),'normalization_deficit':str(sw),
        'marked_rows':marked,'channels':channels}


def main():
    small=O[:N-2]
    retained=tuple(canon(O[N-2+i*N:N-2+(i+1)*N]) for i in range(6))
    mat=matching(((1,2),(3,4),(5,6),(7,8)))
    s=source((0,)+small,retained,mat)
    check_cover(s,False)
    kk,ww,rr,dd,roots=profile(s)
    assert signatures(s)==(('b',0,(7,8),4),('c',0,(5,6),4))
    assert kk==ww==Q(8*N-18,7*N)
    assert rr[0]==5 and dd[0]==16*N-36
    assert len(set(outputs(s)))==sum(dd)
    assert len(dual_replacements(s))==8
    sibling_groups=[]
    for name,u in SUPPORTS:
        other=(7,8) if name=='b' else (5,6)
        covers=tuple(sorted((canon(other+small),)+retained))
        records=[]
        for v in u:
            t=target(v,SAT_DIRS,covers,dv(v,u))
            inv=column_inventory(t)
            assert all(a[4]>=1 for a in inv)
            ht=old_load(t)
            assert ht>=Q(3*N,4*(N-2))>Q(3,4)
            channels=channel_records(t)
            assert all(Q(c['baseline'])>0 for c in channels)
            for c in channels:
                if not(set(c['cycle'])&T):
                    assert Q(c['baseline'])==Q(N,8*(N-2))
            records.append({'target':t,'H':str(ht),'channels':channels})
        residual=sum((1-Q(r['H']) for r in records),Q())
        assert residual<Q(7,4)<2
        sibling_groups.append({'support':name,'U':u,'even_covers':covers,
            'pool_records':records,'whole_group_direct_residual':str(residual)})
    repair_outputs=sorted(t for t in dual_replacements(s)
                          if t[3]==matching(((1,2),(5,6),(7,8))))
    assert len(repair_outputs)==4
    t=repair_outputs[0]
    rec=repair_record(t)
    report={'scope':'One named N40 double-C7 theta graph. Author transcription, not independent verification or infinite proof.',
      'N':N,'q':QSIZE,'n':NV,'F_edges':sum(map(len,ADJ))//2,
      'supports':SUPPORTS,'satellites':SATS,'ordinary_vertices':O,
      'source':s,'source_K':str(kk),'source_W':str(ww),
      'source_r':rr,'source_D':dd,'source_root_degrees':roots,
      'source_signatures':signatures(s),'source_pool_outputs':sorted(t for t in outputs(s) if pool(t)),
      'source_outside_outputs':sorted(dual_replacements(s)),
      'Phi':str(phi(t[2])),'sibling_groups':sibling_groups,'repair':rec,
      'profile_count':profile.cache_info().currsize,
      'checklist':{'original_K_all_positive_parts':True,'complete_actual_W':True,
          'both_supports_all_pool_roots':True,'same_actual_rows_not_duplicated':True,
          'eight_actual_pool_losses_once_per_row':True,'eight_outside_exits_per_dual_row':True,
          'two_global_marked_directions_at_named_repair':True,
          'seven_positive_inverse_channels':True,'all_baselines_kept':True,
          'whole_group_direct_residual_below_two':True,'no_graph_order_sweep':True,
          'not_a_full_Hall_failure':True,'Lean_Lake_CI_run':False}}
    out=Path(__file__).with_name('WITNESS_results.json')
    out.write_text(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n')
    summary={'N':N,'q':QSIZE,'n':NV,'Phi':report['Phi'],
       'source_K_W':str(kk),'source_D':dd[0],'source_signatures':signatures(s),
       'group_residuals':[g['whole_group_direct_residual'] for g in sibling_groups],
       'root0_group_loads':[g['pool_records'][0]['H'] for g in sibling_groups],
       'repair_baseline':rec['baseline'],'true_shared_increment':rec['true_shared_increment'],
       'final_load':rec['final_load'],'S0':rec['structural_deficit'],
       'SK':rec['qualification_deficit'],'SW':rec['normalization_deficit'],
       'qualified_channels':[c['qualified_directions'] for c in rec['channels']],
       'marked_rows':len(rec['marked_rows']),'profile_count':report['profile_count'],
       'output':str(out),'result_sha256':sha256(out.read_bytes()).hexdigest()}
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()


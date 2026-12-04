from fractions import Fraction as F
from collections import Counter, defaultdict
import json, hashlib, argparse
from pathlib import Path

parser=argparse.ArgumentParser(description='Independent exact ROUND45 named-control verification.')
parser.add_argument('output_dir', nargs='?', default='.', help='Directory for result files (default: current directory).')
BASE=Path(parser.parse_args().output_dir).resolve()
BASE.mkdir(parents=True, exist_ok=True)

def edge(a,b): return tuple(sorted((a,b)))
def canon(c):
    c=tuple(c)
    k=c.index(min(c))
    return c[k:]+c[:k]
def rev(c): return canon(tuple(reversed(c)))
def cycle_edges(c): return [edge(c[j],c[(j+1)%len(c)]) for j in range(len(c))]
def graph(q):
    core=list(range(11)); O=list(range(11,11+q)); ed=set()
    for c in [(0,1,2,3,4,5,6),(0,1,2,3,4,7,8),(0,1,2,3,4,9,10)]:
        ed.update(cycle_edges(c))
    ed.add((5,8))
    for a in O:
        for b in core+O:
            if a!=b: ed.add(edge(a,b))
    sats=[]
    for j in range(4):
        C=tuple(range(11+q+5*j,16+q+5*j))
        sats.append(C); ed.update(cycle_edges(C)); ed.add(edge(0,C[0]))
    return ed,tuple(sats)

def adj(ed,a,b): return edge(a,b) in ed if a!=b else False
def phi(E): return sum((F(len(C),2*(len(C)-1)) for C in E),F(0))
def src_key(Qs,E,M):
    return (tuple(sorted(canon(C) for C in Qs)),tuple(sorted(canon(C) for C in E)),tuple(sorted(edge(*p) for p in M)))
def tar_key(z,odd,E,M):
    return (z,tuple(sorted(canon(C) for C in odd)),tuple(sorted(canon(C) for C in E)),tuple(sorted(edge(*p) for p in M)))
def source_values(ed,Qs,E,M):
    P=phi(E); m=len(M); endpoints=tuple(v for p in M for v in p)
    K=F(0); W=F(0); details=[]
    for C in Qs:
        L=len(C); A=P+F(L+1,2*L)
        missing=sum(not adj(ed,v,a) for v in C for a in endpoints)
        beta=F(1,4*L*A)
        counts=[]
        for j,v in enumerate(C):
            x,y=C[j-1],C[(j+1)%L]
            counts.append(2*sum(int(adj(ed,x,a) and adj(ed,y,b))+int(adj(ed,x,b) and adj(ed,y,a)) for a,b in M))
        k=max(F(0),F(m)-F(missing,L))/A
        w=sum(counts)*beta
        K+=k; W+=w
        details.append({'cycle':canon(C),'L':L,'missing':missing,'beta':beta,'A':A,'degree':sum(counts),'root_counts':dict(zip(C,counts)),'K':k,'W':w})
    return {'K':K,'W':W,'channels':details}

def validate_cover(ed,z,Qs,E,M,n):
    vv=[] if z is None else [z]
    for C in Qs:
        assert len(C)%2==1 and len(C)>=3
        assert all(e in ed for e in cycle_edges(C)); vv.extend(C)
    for C in E:
        assert len(C)%2==0 and len(C)>=4
        assert all(e in ed for e in cycle_edges(C)); vv.extend(C)
    for p in M: assert edge(*p) in ed; vv.extend(p)
    assert len(vv)==n and len(set(vv))==n and set(vv)==set(range(n))

def inverse_column(ed,z,odd,E,M,n):
    validate_cover(ed,z,odd,E,M,n)
    P=phi(E); H=F(0); S0=F(0); SK=F(0); SW=F(0); rows=[]; counts=[]; seen=set()
    for ci,R in enumerate(E):
        nr=len(R); beta=F(1,4*(nr-1)*P)
        channel={'cycle_index':ci,'length':nr,'beta':beta,'usable_blocks':0,'qualified_directions':0,'W_gt_K_directions':0,'histogram':Counter()}
        for j in range(nr):
            block=edge(R[j],R[(j+1)%nr])
            usable=adj(ed,z,R[j-1]) and adj(ed,z,R[(j+2)%nr])
            if not usable:
                S0+=2*beta
                continue
            channel['usable_blocks']+=1
            rem=tuple(R[(j+k)%nr] for k in range(2,nr))
            Q=canon((z,)+rem)
            N=tuple(sorted(tuple(M)+(block,)))
            oldE=tuple(C for i,C in enumerate(E) if i!=ci)
            for direction,C in enumerate((Q,rev(Q))):
                key=src_key((C,)+odd,oldE,N)
                assert key not in seen, ('duplicate actual row',ci,j)
                seen.add(key)
                val=source_values(ed,(C,)+odd,oldE,N)
                qualified=val['K']>=1
                channel['histogram'][(val['channels'][0]['missing'],val['channels'][0]['degree'],str(val['K']),str(val['W']),qualified)]+=1
                if not qualified:
                    SK+=beta
                else:
                    channel['qualified_directions']+=1
                    if val['W']>val['K']: channel['W_gt_K_directions']+=1
                    assert val['W']>=val['K']>=1
                    H+=beta/val['W']; SW+=beta*(1-1/val['W'])
                rows.append({'channel':ci,'block_start':j,'block':block,'direction':direction,'Q':C,'E':oldE,'M':N,'K':val['K'],'W':val['W'],'degree':val['channels'][0]['degree'],'missing':val['channels'][0]['missing'],'beta':beta,'qualified':qualified})
        channel['histogram']=[{'missing':k[0],'degree':k[1],'K':k[2],'W':k[3],'qualified':k[4],'directions':v} for k,v in sorted(channel['histogram'].items())]
        counts.append(channel)
    assert H+S0+SK+SW==1
    return {'H':H,'S0':S0,'SK':SK,'SW':SW,'channels':counts,'rows':rows}

def source_outputs(ed,Q,odd,E,M,root,pair):
    j=Q.index(root); rest=Q[j+1:]+Q[:j]
    N=tuple(p for p in M if p!=pair); out=[]
    for a,b in (pair,tuple(reversed(pair))):
        if adj(ed,rest[-1],a) and adj(ed,b,rest[0]):
            C=canon(rest+(a,b))
            out.extend(tar_key(root,odd,E+(D,),N) for D in (C,rev(C)))
    assert len(set(out))==len(out)
    return out

supports={'B':(0,1,2,3,4,5,6),'C':(0,1,2,3,4,7,8),'D':(0,1,2,3,4,9,10),'X':(0,1,2,3,4,5,8)}
def pool_signature(t):
    z,odd,E,M=t; U={z}|{a for p in M for a in p}
    hits=[]
    for label,C in supports.items():
        if set(C)!=U: continue
        j=C.index(z); path=C[j+1:]+C[:j]
        desired={edge(path[k],path[k+1]) for k in range(0,len(path),2)}
        if desired==set(M) and tuple(sorted(U))<min(tuple(sorted(C0)) for C0 in odd): hits.append(label)
    assert len(hits)<=1
    return hits[0] if hits else None

def row_pool_outputs(ed,Q,odd,E,M):
    out={}
    for root in Q:
        for pair in M:
            for t in source_outputs(ed,Q,odd,E,M,root,pair):
                label=pool_signature(t)
                if label is not None: out[t]=label
    return out

def compact_column(c):
    return {k:v for k,v in c.items() if k!='rows'}
def jsonable(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict): return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [jsonable(v) for v in x]
    return x

N=56; q=7*N-4; ed,sats=graph(q); n=q+31
mixed=(5,6)+tuple(range(13,29))+(7,8)+tuple(range(29,46))+(9,10)+tuple(range(46,63))
ordinary=tuple(tuple(range(63+56*i,119+56*i)) for i in range(6))
Et=(mixed,)+ordinary; target=tar_key(2,sats,Et,((0,1),(3,4),(11,12)))
repair=inverse_column(ed,2,sats,Et,((0,1),(3,4),(11,12)),n)
selected=[r for r in repair['rows'] if r['channel']==0 and r['block'] in ((5,6),(7,8),(9,10))]
assert len(selected)==6 and all(r['qualified'] for r in selected)
pool_cache={}; selections=[]; repair_increment=F(0); pools_seen=set()
for r in selected:
    poolouts=row_pool_outputs(ed,r['Q'],sats,r['E'],r['M'])
    assert len(poolouts)==4 and {t[0] for t in poolouts}=={2}
    loss=F(0); pool_entries=[]
    for t,label in sorted(poolouts.items()):
        if t not in pool_cache:
            z,od,Es,Ms=t
            cc=inverse_column(ed,z,od,Es,Ms,n)
            h=F(2,3); delta=max(F(0),cc['H']+h-1); lam=delta/cc['H'] if cc['H'] else F(0)
            pool_cache[t]={'column':cc,'h':h,'delta':delta,'lambda':lam,'support':label,'target_hash':hashlib.sha256(repr(t).encode()).hexdigest()}
        c=pool_cache[t]; assert c['delta']>0
        f=r['beta']/r['W']; amount=c['lambda']*f
        loss+=amount; pools_seen.add(t)
        pool_entries.append({'target_hash':c['target_hash'],'support':label,'root':t[0],'f':f,'withdrawal':amount})
    exits=source_outputs(ed,r['Q'],sats,r['E'],r['M'],2,r['block'])
    assert len(exits)==4 and target in exits and all(pool_signature(t) is None for t in exits)
    increment=loss/4; repair_increment+=increment
    selections.append({'block':r['block'],'direction':r['direction'],'K':r['K'],'W':r['W'],'degree':r['degree'],'f_repair':r['beta']/r['W'],'pool_count':len(poolouts),'pool_entries':pool_entries,'loss':loss,'exit_count':len(exits),'increment_each_exit':increment,'row_sum_after':F(1)-loss+4*increment})
assert len(pool_cache)==12
final_slack=1-repair['H']-repair_increment
assert final_slack>0
# Complete repair-column increment classification: the three whole-branch
# blocks above are exactly the pool signature branch pairs present in R.
# An inverse row with source matching containing N may have signatures only
# at root 2; 01 and 34 are retained in N, so their borrowing cannot enter t.
all_inc_rows=[]
for r in repair['rows']:
    if not r['qualified']: continue
    pools=row_pool_outputs(ed,r['Q'],sats,r['E'],r['M'])
    active=[t for t in pools if t[0] in (1,2,3)]
    if active:
        all_inc_rows.append((r['channel'],r['block'],r['direction'],len(active)))
assert len(all_inc_rows)==6
assert set(all_inc_rows)=={(0,r['block'],r['direction'],r['pool_count']) for r in selections}

# q=8 literal rows, complete all-channel original qualification and weight.
ed8,sat8=graph(8)
literals=[('user',(6,11,8,12,13),((0,1),(2,3),(4,5),(14,15)),((7,16,9,10,17,18),)),('mixed',(6,11,8,7,12,13,14),((0,1),(2,3),(4,5),(9,15)),((10,16,17,18),))]
secondary=[]
for name,Q,M,E in literals:
    validate_cover(ed8,None,(Q,)+sat8,E,M,39)
    val=source_values(ed8,(Q,)+sat8,E,M)
    poolouts=row_pool_outputs(ed8,Q,sat8,E,M)
    root_support=Counter((t[0],label) for t,label in poolouts.items())
    active=[t for t in poolouts if t[0] in (1,2,3)]
    assert not active and val['K']>=1
    secondary.append({'name':name,'Q':Q,'M':M,'E':E,'K':val['K'],'W':val['W'],'channels':val['channels'],'pool_counts':[{'root':r,'support':l,'columns':c} for (r,l),c in sorted(root_support.items())],'active_pool_count':len(active),'withdrawal':F(0),'retained_normalized_row_mass':F(1)})

def target_descriptor(t):
    z,odd,E,M=t
    assert odd==tuple(sorted(canon(C) for C in sats))
    assert E[1:]==tuple(sorted(canon(C) for C in ordinary))
    return {'root':z,'matching':M,'mixed_cycle':E[0],'retained_odd_ref':'parameters.satellites','remaining_even_ref':'parameters.ordinary_cycles'}
out={'independence':'Written directly from permitted mathematical definitions; no author script or old audit read. Exact named-column control only, not graph-order enumeration or symbolic graph-level proof.','parameters':{'N':N,'q':q,'n':n,'root':2,'matching':target[3],'mixed_cycle':mixed,'ordinary_cycles':ordinary,'satellites':sats},'repair':compact_column(repair),'selected_rows':selections,'pools':[{'target_descriptor':target_descriptor(t),**{k:v for k,v in c.items() if k!='column'},'column':compact_column(c['column'])} for t,c in sorted(pool_cache.items())],'all_increment_rows':all_inc_rows,'repair_increment':repair_increment,'final_slack':final_slack,'final_load':repair['H']+repair_increment,'secondary':secondary}
# Compact per-block ledger reconstructs the full source from channel/block/direction.
ledger=[]
for label,c in [('repair',repair)]+[(pool_cache[t]['target_hash'],pool_cache[t]['column']) for t in sorted(pool_cache)]:
    for r in c['rows']:
        if r['direction']==0:
            ledger.append({'target':label,'directions':2,**{k:r[k] for k in ('channel','block_start','block','missing','degree','K','W','qualified')}})
(BASE/'r45_fresh_results.json').write_text(json.dumps(jsonable(out),indent=2)+'\n')
(BASE/'r45_fresh_block_ledger.jsonl').write_text(''.join(json.dumps(jsonable(r),separators=(',',':'))+'\n' for r in ledger))
summary={'repair':compact_column(repair),'selected_rows':[{k:r[k] for k in ('block','direction','K','W','degree','f_repair','pool_count','loss','increment_each_exit','row_sum_after')} for r in selections],'pool_classes':{},'repair_increment':repair_increment,'final_slack':final_slack,'final_slack_decimal':float(final_slack),'secondary':secondary,'distinct_pools':len(pool_cache),'ledger_rows':len(ledger)}
for c in pool_cache.values():
    l=c['support']
    value={k:c[k] for k in ('h','delta','lambda')};value['column']=compact_column(c['column'])
    if l in summary['pool_classes']: assert summary['pool_classes'][l]==value
    else:summary['pool_classes'][l]=value
(BASE/'r45_fresh_summary.json').write_text(json.dumps(jsonable(summary),indent=2)+'\n')
print(json.dumps(jsonable({'repair_H':repair['H'],'repair_S0':repair['S0'],'repair_SK':repair['SK'],'repair_SW':repair['SW'],'repair_increment':repair_increment,'final_slack':final_slack,'final_load':repair['H']+repair_increment,'distinct_pools':len(pool_cache),'ledger_rows':len(ledger),'pool_classes':{l:{k:v for k,v in c.items() if k!='column'}|{'H':c['column']['H']} for l,c in summary['pool_classes'].items()},'secondary':[{k:r[k] for k in ('name','K','W','pool_counts','withdrawal')} for r in secondary]}),indent=2))

#!/usr/bin/env python3
"""Independent exact-core support/allocation checks and full mixed receivers."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from itertools import combinations
import hashlib,importlib.util,json
from pathlib import Path

P=Path('audit/narayanan01/round54/issue_review/case202_v1_review/independent_202_check.py')
assert hashlib.sha256(P.read_bytes()).hexdigest()=='20397d0db19ac2da06d555ed2e5093ade052928e8aed24c9530d7320626a3a6c'
sp=importlib.util.spec_from_file_location('reviewer_r54_core',P);r=importlib.util.module_from_spec(sp);sp.loader.exec_module(r)
op=r.op;CORE=r.CORE;CE=r.CE
TOURS=[(0,1,2,3,4,5,6),(0,1,2,3,4,5,8),(0,1,2,3,4,5,11),(0,1,2,3,4,7,8),(0,1,2,3,4,9,10),
       (0,8,7,9,10),(4,5,6,10,9),(4,5,11,10,9),(5,6,10,9,7),(5,11,10,9,7),(6,8,7,9,10)]
OLD7={tuple(sorted(c)) for c in [TOURS[0],TOURS[1],TOURS[3],TOURS[4]]}
OLD5={(0,7,8,9,10):{9:Q(1),10:Q(1)},(4,5,6,9,10):{9:Q(1),10:Q(1)},(5,6,7,9,10):{7:Q(3,4),9:Q(3,4),10:Q(1,2)},(6,7,8,9,10):{6:Q(1),8:Q(1)}}


def allocation(U,v):
    if U in OLD7:return Q(2,3) if v in (1,2,3) else Q(0)
    if U in OLD5:return OLD5[U].get(v,Q(0))
    return Q(2,len(U))


def fixed_core():
    found=[U for n in (5,7,9,11) for U in combinations(range(12),n) if op.induced_cycle(CE,U)]
    assert set(found)=={tuple(sorted(c)) for c in TOURS} and len(found)==11
    external=[];positive=[];byD=defaultdict(dict)
    expected=[{7:2,8:3,9:1,10:2,11:2},{6:3,7:3,9:1,10:1,11:2},{6:2,7:2,8:2,9:1,10:2},{5:3,6:2,9:2,10:1,11:1},{5:1,6:2,7:2,8:1,11:2},
              {1:1,4:2,5:2,6:3,11:2},{0:2,3:1,7:3,8:2,11:2},{0:2,3:1,6:2,7:3,8:1},{0:2,4:3,8:3,11:2},{0:2,4:3,6:2,8:2},{0:3,4:2,5:3,11:1}]
    for tour,exp in zip(TOURS,expected):
        U=tuple(sorted(tour));inc={v:sum(op.edge(v,u) in CE for u in U) for v in CORE-set(U)};inc={v:d for v,d in inc.items() if d}
        assert inc==exp and max(inc.values())<=3
        external.append({'U':U,'all_positive_external_incidences':inc})
        for i,v in enumerate(tour):
            path=tour[i+1:]+tour[:i];D=tuple(sorted(op.edge(path[j],path[j+1]) for j in range(0,len(path),2)))
            h=allocation(U,v)
            if h:
                assert v not in byD[D];byD[D][v]=h;positive.append({'U':U,'root':v,'D':D,'h':str(h)})
    assert len(positive)==38 and all(sum(d.values())<=1 for d in byD.values())
    repeated=[{'D':D,'roots':d,'sum':sum(d.values())} for D,d in byD.items() if len(d)>1]
    assert len(repeated)==1 and repeated[0]['D']==((5,11),(9,10)) and repeated[0]['sum']==Q(4,5)
    # Check every actual fixed-core receiving path and matching, with all
    # other vertices left free for its arbitrary actual long circle.
    states=0;max_expr=Q(0);witness=None;patterns=Counter()
    for a,b,c in [(a,b,c) for a in range(12) for b in range(12) for c in range(a+1,12) if len({a,b,c})==3 and op.edge(a,b) in CE and op.edge(b,c) in CE]:
        eta=int(op.edge(a,c) in CE)
        for m in range(3,6):
            for D in r.matchings(CORE-{a,b,c},m-1):
                states+=1
                ds={v:sum(op.edge(v,x) in CE for p in D for x in p) for v in (a,b,c)}
                T=lambda u,v:sum(int(op.edge(u,x) in CE and op.edge(v,y) in CE)+int(op.edge(u,y) in CE and op.edge(v,x) in CE) for x,y in D)
                hs={v:byD.get(D,{}).get(v,Q(0)) for v in (a,b,c)}
                assert sum(hs.values())<=1
                ga=ds[a]+ds[b]+eta>=m+1;gc=ds[b]+ds[c]+eta>=m+1
                pa=ds[a]+ds[b]+T(a,b)+4+2*eta;pc=ds[b]+ds[c]+T(b,c)+4+2*eta
                ua=Q(1,2*(m+ds[a]+1+eta));uc=Q(1,2*(m+ds[c]+1+eta))
                value=ua+uc+(1+hs[b]+2*hs[a]/(1+eta))/pa*ga+(1+hs[b]+2*hs[c]/(1+eta))/pc*gc
                assert value<=Q(2,3)
                # Check the proof's endpoint-incidence implication as well.
                for u,v in ((a,b),(b,c)):
                    if hs[u]>0:assert ds[u]==2 and ds[v]<=2
                    if hs[v]>0:assert ds[v]==2 and ds[u]<=2
                patterns[(eta,ga,gc,any(hs.values()))]+=1
                if value>max_expr:max_expr=value;witness={'path':(a,b,c),'D':D,'eta':eta,'degrees':ds,'h':hs,'G_ab':ga,'G_bc':gc,'P_ab':pa,'P_bc':pc,'value':value}
    return {'all_11_supports':found,'external_incidences':external,'all_38_positive_allocations':positive,
            'repeated_positive_D':repeated,'all_D_shared_allocation_bound':True,
            'receiving_fixed_core_states':states,'finite_max_expression':max_expr,'finite_max_witness':witness,
            'note':'Finite maximum is a diagnostic; the reviewed analytic certificate remains 2/3.'}


def ordinary_good(c):return {v for i,v in enumerate(c) if v not in CORE and c[i-1] not in CORE and c[(i+1)%len(c)] not in CORE}


def named():
    en=r.Engine(28);o=en.O;S=(0,1,2,3)+o[2:]+(11,);D=((6,10),(7,9))
    s=en.source([(5,8,o[0])]+list(en.SAT),[S],list(D)+[(4,o[1])])
    K,W,ch=en.metrics(s);ell,pools=en.loss(s)
    assert K==W==Q(9,8) and len(en.forward(s))==16 and ell==Q(1,4)
    exits=[t for t in en.forward(s) if t[0]==o[0] and t[3]==D]
    assert len(exits)==2 and all(not op.pool(en.F,t) for t in exits)
    receivers=[]
    for t in sorted(exits):
        led=en.ledger(t);ds=dl=Q(0);short_arrivals=[];long_rows=[]
        for z in led['slots']:
            assert z['legal']
            ss=z['source']
            if z['length']==4 and z['qualified']:
                c=next(c for c in ss[0] if len(c)==3)
                ordinary=[v for v in c if v not in CORE]
                mixed=[p for p in ss[2] if sum(v in CORE for v in p)==1]
                if len(ordinary)==1 and len(mixed)==1:
                    loss,pp=en.loss(ss);p=mixed[0]
                    out=[u for u in en.forward(ss) if u[0]==ordinary[0] and set(u[3])==set(ss[2])-{p}]
                    if loss and t in out:
                        inc=loss/len(out);ds+=inc;short_arrivals.append({'source':ss,'combined_loss':loss,'exit_count':len(out),'increment':inc,'all_pool_entries':pp})
            if z['length']==28:
                assert z['qualified']
                loss,pp=en.loss(ss);c=next(c for c in ss[0] if len(c)==27);g=ordinary_good(c)
                if loss:assert len(g)>=12
                inc=loss/(4*len(ss[2])*len(g)) if loss and t[0] in g else Q(0)
                dl+=inc;long_rows.append({'source':ss,'K':z['K'],'W':z['W'],'combined_loss':loss,'good_root_count':len(g),'increment':inc,'pool_entries':pp})
        assert len(short_arrivals)==2 and ds==Q(1,4) and led['C']==Q(29,72)
        assert led['C']+ds==Q(47,72) and len(long_rows)==56
        assert led['H']+ds+dl<=Q(121,122) and led['S0']==0
        receivers.append({'target':t,'complete_original_ledger':led,'all_short_arrivals':short_arrivals,
                          'all_56_original_long_rows_with_repair_checks':long_rows,
                          'Delta_short':ds,'Delta_long':dl,'H_plus_all_increments':led['H']+ds+dl,
                          'short_baseline_plus_increment':led['C']+ds,'full_ledger_identity':True})
    return {'e':28,'n':57,'source_K':K,'source_W':W,'actual_combined_short_loss':ell,'source_all_pool_entries':pools,'two_complete_physical_receivers':receivers}


if __name__=='__main__':
    result={'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'core':fixed_core(),'named_e28':named(),
            'combined_bound_e28':str(Q(2,3)+Q(119,366)),
            'positive_polynomial_in_t_e_minus_28':[36,59,3]}
    assert Q(2,3)+Q(119,366)==Q(121,122)
    print(json.dumps(result,indent=2,default=str))

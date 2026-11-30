#!/usr/bin/env python3
"""Author symbolic bookkeeping only; not independent acceptance or SG evaluation."""
from pathlib import Path
import argparse, ast, hashlib, itertools, json, subprocess

FIXED='40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
DEFAULT_ROOT=Path('/workspace/scratch/41e6a1a96562/open-math-research')
HERE=Path(__file__).resolve().parent
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md','research/CRIM4_Q_D4_U1_OBSTRUCTION.md','research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md']

def const(v): return (0,v)
C=(1,0)
def norm(t): return tuple(const(x) if isinstance(x,int) else x for x in t)
def show(p):
    return '('+','.join(str(b) if a==0 else 'c'+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in p)+')'

def moves(p):
    result={}
    for i,(a,b) in enumerate(p):
        assert a in (0,1) and a*2+b>=0
        if a*2+b>0:
            q=list(p);q[i]=(a,b-1)
            while q and q[0]==(0,0):q.pop(0)
            result['D'+str(i+1)]=tuple(q)
    for i in range(len(p)-1):
        result['M'+str(i+1)+str(i+2)]=p[:i]+((p[i][0]+p[i+1][0],p[i][1]+p[i+1][1]),)+p[i+2:]
    result['drop']=p[:-1]
    return result

def collision(a,b):
    if len(a)!=len(b): return {'kind':'different_lengths'}
    candidate=None
    for (aa,ab),(ba,bb) in zip(a,b):
        coef=aa-ba;rhs=bb-ab
        if coef==0:
            if rhs:return {'kind':'inconsistent_constant','equation':[coef,rhs]}
        elif rhs%coef:
            return {'kind':'nonintegral_solution','equation':[coef,rhs]}
        elif candidate is None:candidate=rhs//coef
        elif candidate!=rhs//coef:return {'kind':'inconsistent_candidate','previous':candidate,'next':rhs//coef}
    assert candidate is not None, 'identical rows not grouped'
    assert not (candidate>=2 and candidate%2==0),'collision inside domain'
    return {'kind':'solution_outside_even_ge2','candidate':candidate}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,default=DEFAULT_ROOT)
    parser.add_argument('--manuscript',type=Path,default=HERE/'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md')
    parser.add_argument('--output-dir',type=Path,default=HERE)
    args=parser.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    source_data={};hashes=[]
    for path in SOURCES:
        data=subprocess.check_output(['git','show',FIXED+':'+path],cwd=args.repo)
        assert data==(args.repo/path).read_bytes()
        source_data[path]=data.decode();hashes.append({'path':path,'sha256':hashlib.sha256(data).hexdigest()})
    module=ast.parse(source_data[SOURCES[1]])
    transitions=None
    for node in module.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in node.targets):transitions=ast.literal_eval(node.value)
    assert len(transitions)==17
    accepting={0,1,2,4,10,14,16}
    def run(word,state=0):
        for letter in word:state=transitions[state][0 if letter=='E' else 1]
        return state
    def profile(p):
        before='';after='';offset=None
        for a,b in p:
            if a:
                assert a==1 and offset is None
                offset=b;after+='N'
            elif offset is None:before+='E'*b+'N'
            else:after+='E'*b+'N'
        assert offset is not None
        q=run(before);seed=run('E'*(2+offset),q);advanced=run('EE',seed)
        rec={'u':before,'v':after,'q':q,'minimum_exponent':2+offset,'seed':seed,'seed_suffix':run(after,seed),'seed_P':run(after,seed) in accepting,'EE_seed':advanced}
        if advanced==seed:rec['domain']='all even c>=2'
        else:
            assert run('EE',advanced)==advanced
            rec.update({'domain':'c=2 transient; all even c>=4 stable','stable_run':advanced,'stable_suffix':run(after,advanced),'stable_P':run(after,advanced) in accepting})
        return rec
    expected={
        'T2':[
            (['D1'],norm((C,2))),
            (['D4'],norm((1,0,0,(1,-1),2))),
            (['D5'],norm((1,0,0,C,1))),
            (['M12','M23','M34'],norm((1,0,C,2))),
            (['M45'],norm((1,0,0,(1,2)))),
            (['drop'],norm((1,0,0,C)))],
        'T3':[
            (['D1'],norm((C,2))),
            (['D5'],norm((1,0,0,0,(1,-1),2))),
            (['D6'],norm((1,0,0,0,C,1))),
            (['M12','M23','M34','M45'],norm((1,0,0,C,2))),
            (['M56'],norm((1,0,0,0,(1,2)))),
            (['drop'],norm((1,0,0,0,C)))]}
    parents={'T2':norm((1,0,0,C,2)),'T3':norm((1,0,0,0,C,2))}
    tables=[]
    for name in ['T2','T3']:
        listed=expected[name];actual=moves(parents[name]);labels=[o for ops,_ in listed for o in ops]
        assert sorted(actual)==sorted(labels)
        for ops,child in listed:
            assert all(actual[op]==child for op in ops)
        pairs=[{'left':i,'right':j,'resolution':collision(a,b)} for (i,(_,a)),(j,(_,b)) in itertools.combinations(enumerate(listed),2)]
        rows=[{'operations':ops,'child':show(child),'affine':child,'profile':profile(child)} for ops,child in listed]
        assert len(actual)==(8 if name=='T2' else 9) and len(rows)==6 and len(pairs)==15
        tables.append({'name':name,'parent':show(parents[name]),'raw_operation_count':len(actual),'distinct_children':len(rows),'rows':rows,'affine_pair_checks':pairs})
    assert tables[0]['rows'][0]['profile']['seed_suffix']==2
    transient=tables[0]['rows'][1]['profile']
    assert (transient['seed'],transient['seed_suffix'],transient['EE_seed'],transient['stable_suffix'])==(6,5,11,12)
    assert tables[1]['rows'][1]['profile']['seed_suffix']==2 and tables[1]['rows'][1]['profile']['EE_seed']==8
    edges=[
        ('T2 central reply',norm((1,0,0,(1,-1),2)),'D5',norm((1,0,0,(1,-1),1))),
        ('T2 merged-zero reply',norm((1,0,C,2)),'D4',norm((1,0,C,1))),
        ('literal source exclusion',norm((1,1,0,0,0,C,2)),'D1',parents['T3'])]
    edge_records=[]
    for name,start,op,end in edges:
        assert moves(start)[op]==end
        edge_records.append({'name':name,'source':show(start),'operation':op,'target':show(end)})
    record={'fixed_commit':FIXED,'manuscript_sha256':hashlib.sha256(args.manuscript.read_bytes()).hexdigest(),'source_hashes':hashes,'tables':tables,'legal_edges':edge_records,'domains':[{'contract':'F2 odd','argument':'c-1','minimum':1,'parity':'odd'},{'contract':'F2 even/F1 even/F3 even','argument':'c','minimum':2,'parity':'even'},{'contract':'Hooks','arguments':['c','c+2'],'minima':[2,4]}],'summary':{'complete_tables':2,'raw_operations':17,'sum_distinct_rows':12,'affine_pair_comparisons':30,'legal_edges':3,'parameter_values_sampled_for_SG':0},'scope':'Author proof-object bookkeeping; no independent verdict, no SG evaluator, no game-tree recursion or numerical parameter sweep.'}
    (args.output_dir/'terminal_support_observations.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    lines=['\n## 7. Complete canonical-word profiles\n','Every profile uses even c=2+2n. The sole transient is written explicitly.\n','| Table/operations | u | q | Initial exponent | Initial run state | EE image | v | Final state |\n','|---|---|---:|---:|---:|---:|---|---|\n']
    for table in tables:
        for row in table['rows']:
            p=row['profile'];last=str(p['seed_suffix'])
            if 'stable_suffix' in p:last+=' at c=2; '+str(p['stable_suffix'])+' at c>=4'
            lines.append('| '+table['name']+' '+','.join(row['operations'])+' | `'+p['u']+'` | '+str(p['q'])+' | '+str(p['minimum_exponent'])+' | '+str(p['seed'])+' | '+str(p['EE_seed'])+' | `'+p['v']+'` | '+last+' |\n')
    (args.output_dir/'profiles.md').write_text(''.join(lines))
    print(json.dumps(record['summary']))
    print('Recorded c=2 transient for T2 central child: run 6, EE -> 11, suffix states 5 / 12.')
    print('These are author observations, not an independent acceptance grade.')

if __name__=='__main__':main()

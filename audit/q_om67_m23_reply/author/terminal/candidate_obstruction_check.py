#!/usr/bin/env python3
"""Author-only complete one-layer bookkeeping; no SG evaluator."""
from pathlib import Path
import argparse, ast, hashlib, itertools, json, subprocess
FIXED='40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
HERE=Path(__file__).resolve().parent
EXPECTED_COMPANION='e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e'
SOURCES=['research/CRIM4_COMPOSITION_GAME.md','research/crim4_family_automaton_check.py','research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md','research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md','research/CRIM4_Q_D4_U1_OBSTRUCTION.md','research/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md']
def norm(p):return tuple((0,x) if isinstance(x,int) else x for x in p)
def show(p,symbol):return '('+','.join(str(b) if a==0 else symbol+('+'+str(b) if b>0 else str(b) if b<0 else '') for a,b in p)+')'
def moves(p,minimum):
    result={}
    for i,(a,b) in enumerate(p):
        assert a in (0,1) and a*minimum+b>=0
        if a*minimum+b>0:
            z=list(p);z[i]=(a,b-1)
            while z and z[0]==(0,0):z.pop(0)
            result['D'+str(i+1)]=tuple(z)
    for i in range(len(p)-1):result['M'+str(i+1)+str(i+2)]=p[:i]+((p[i][0]+p[i+1][0],p[i][1]+p[i+1][1]),)+p[i+2:]
    result['drop']=p[:-1]
    return result
def distinct(a,b,minimum):
    if len(a)!=len(b):return {'kind':'different_lengths'}
    value=None
    for (m,n),(p,q) in zip(a,b):
        coef=m-p;rhs=q-n
        if coef==0:
            if rhs:return {'kind':'inconsistent_constant','equation':[coef,rhs]}
        elif rhs%coef:return {'kind':'noninteger','equation':[coef,rhs]}
        elif value is None:value=rhs//coef
        elif value!=rhs//coef:return {'kind':'inconsistent_solutions','values':[value,rhs//coef]}
    assert value is not None
    assert not(value>=minimum and (value-minimum)%2==0)
    return {'kind':'solution_outside_domain','solution':value,'minimum':minimum}
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path('/workspace/scratch/41e6a1a96562/open-math-research'));p.add_argument('--manuscript',type=Path,default=HERE/'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md');p.add_argument('--companion',type=Path,default=HERE/'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md');p.add_argument('--output-dir',type=Path,default=HERE);args=p.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    assert hashlib.sha256(args.companion.read_bytes()).hexdigest()==EXPECTED_COMPANION
    sources={};hashes=[]
    for path in SOURCES:
        data=subprocess.check_output(['git','show',FIXED+':'+path],cwd=args.repo);assert data==(args.repo/path).read_bytes();sources[path]=data.decode();hashes.append({'path':path,'sha256':hashlib.sha256(data).hexdigest()})
    assert hashes[-1]['sha256']=='dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d'
    for n in ast.parse(sources[SOURCES[1]]).body:
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets):transitions=ast.literal_eval(n.value)
    def run(w,q=0):
        for x in w:q=transitions[q][0 if x=='E' else 1]
        return q
    def profile(p,minimum):
        u='';v='';off=None
        for a,b in p:
            if a:
                assert a==1 and off is None;off=b;v+='N'
            elif off is None:u+='E'*b+'N'
            else:v+='E'*b+'N'
        assert off is not None
        q=run(u);r=run('E'*(minimum+off),q);assert run('EE',r)==r
        z=run(v,r)
        return {'u':u,'v':v,'q':q,'minimum_exponent':minimum+off,'run_state':r,'EE_run_state':run('EE',r),'final_state':z,'P':z in {0,1,2,4,10,14,16}}
    X=(1,0)
    parents={'A':norm((1,0,1,0,0,X,1)),'B':norm((1,0,1,0,0,X,2))}
    tables=[]
    for name,minimum,last,symbol in [('A',3,1,'t'),('B',2,2,'c')]:
        expected=[(['D1'],norm((1,0,0,X,last))),(['D3'],norm((1,0,0,0,0,X,last))),(['D6'],norm((1,0,1,0,0,(1,-1),last))),(['D7'],norm((1,0,1,0,0,X,last-1))),(['M12','M23'],norm((1,1,0,0,X,last))),(['M34','M45','M56'],norm((1,0,1,0,X,last))),(['M67'],norm((1,0,1,0,0,(1,last)))),(['drop'],norm((1,0,1,0,0,X)))]
        actual=moves(parents[name],minimum);assert sorted(actual)==sorted(o for ops,_ in expected for o in ops)
        for ops,child in expected:assert all(actual[o]==child for o in ops)
        rows=[{'operations':ops,'child':show(child,symbol),'affine':child,'profile':profile(child,minimum)} for ops,child in expected]
        pairs=[{'left':i,'right':j,'result':distinct(a,b,minimum)} for (i,(_,a)),(j,(_,b)) in itertools.combinations(enumerate(expected),2)]
        assert len(actual)==11 and len(rows)==8 and len(pairs)==28
        tables.append({'name':name,'symbol':symbol,'minimum':minimum,'parent':show(parents[name],symbol),'raw_operations':len(actual),'distinct_rows':8,'rows':rows,'affine_pair_checks':pairs})
    for index in [3,4,5,6]:assert tables[0]['rows'][index]['profile']['P']
    for index in [2,4,5,6,7]:assert tables[1]['rows'][index]['profile']['P']
    def word(t):return ''.join('E'*x+'N' for x in t)
    conjugations=[]
    for a,b in [((1,0,1,0,0,1,1),(1,1,3,2)),((1,0,1,0,0),(3,2))]:
        wa=word(a);wb=word(b);assert wa[::-1].translate(str.maketrans('EN','NE'))==wb
        conjugations.append({'source':a,'target':b,'source_word':wa,'target_word':wb,'old_contract':'S2 Section 2.4 at parameter 3'})
    edges=[
        ('odd induction',norm((1,0,1,0,0,(1,-1),1)),'D6',norm((1,0,1,0,0,(1,-2),1)),3,'t'),
        ('fixed drop',norm((1,0,1,0,0,X)),'drop',norm((1,0,1,0,0)),3,'t'),
        ('even no-two source',norm((1,0,1,0,0,X,1)),'D6',norm((1,0,1,0,0,(1,-1),1)),2,'c'),
        ('V M67',norm((1,1,1,0,0,X,1,1)),'M67',norm((1,1,1,0,0,(1,1),1)),4,'c'),
        ('M67 candidate D2',norm((1,1,1,0,0,(1,1),1)),'D2',norm((1,0,1,0,0,(1,1),1)),4,'c'),
        ('V M78',norm((1,1,1,0,0,X,1,1)),'M78',norm((1,1,1,0,0,X,2)),4,'c'),
        ('M78 candidate D2',norm((1,1,1,0,0,X,2)),'D2',parents['B'],4,'c')]
    erecord=[]
    for name,source,op,target,minimum,symbol in edges:
        assert moves(source,minimum)[op]==target
        erecord.append({'name':name,'source':show(source,symbol),'operation':op,'target':show(target,symbol),'minimum_parameter':minimum})
    result={'fixed_commit':FIXED,'manuscript_sha256':hashlib.sha256(args.manuscript.read_bytes()).hexdigest(),'companion_sha256':EXPECTED_COMPANION,'sources':hashes,'tables':tables,'fixed_conjugations':conjugations,'legal_edges':erecord,'induction':{'base':'A1 conjugate to (1,1,3,2)=2','domain':'positive odd t','rank':'(t-1)/2','step':'t -> t-2','least_step':'3 -> 1'},'domains':[{'contract':'F2odd/F4odd','argument':'t','minimum':3,'parity':'odd'},{'contract':'A odd','argument':'t-2','minimum':1,'parity':'odd'},{'contract':'T2even/T4even','argument':'c','minimum':2,'parity':'even'},{'contract':'A odd','argument':'c-1','minimum':1,'parity':'odd'},{'contract':'A odd in candidate','argument':'c+1','minimum':5,'parity':'odd'},{'contract':'B even in candidate','argument':'c','minimum':4,'parity':'even'}],'summary':{'complete_tables':2,'raw_operations':22,'sum_distinct_rows':16,'affine_pair_checks':56,'fixed_conjugations':2,'legal_edges':7,'SG_parameter_samples':0},'scope':'Author bookkeeping only. No independent verdict; no SG evaluation, recursive game tree, numerical parameter sweep or old checker execution.'}
    (args.output_dir/'candidate_obstruction_observations.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    lines=['\n## 7. Complete canonical-word profiles\n','A uses t=3+2n; B uses c=2+2n. Every recorded run state is fixed by EE.\n','| Table/operations | u | q | Minimum exponent | r=delta(r,EE) | v | Final state |\n','|---|---|---:|---:|---:|---|---:|\n']
    for table in tables:
        for row in table['rows']:
            f=row['profile'];lines.append('| '+table['name']+' '+','.join(row['operations'])+' | `'+f['u']+'` | '+str(f['q'])+' | '+str(f['minimum_exponent'])+' | '+str(f['run_state'])+' | `'+f['v']+'` | '+str(f['final_state'])+' |\n')
    lines+=['\n## 8. Fixed accepted-source hashes\n','| Repository path | SHA-256 |\n','|---|---|\n']
    lines+=['| `'+x['path']+'` | `'+x['sha256']+'` |\n' for x in hashes]
    (args.output_dir/'candidate_profiles.md').write_text(''.join(lines))
    print(json.dumps(result['summary']));print('Actual A1 conjugation and strict t -> t-2 rank recorded; no even A value assigned.')
if __name__=='__main__':main()

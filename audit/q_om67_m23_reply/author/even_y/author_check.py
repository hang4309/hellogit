"""Author bookkeeping only: explicit one-layer proof objects, never SG search."""
from pathlib import Path
import argparse,hashlib,json,subprocess
import symbolic as sym

FIXED='40ef6b9aef3663d4e1efbb1dd70541d7291ef0de'
MAIN_HASH='11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64'
COMPANION_HASH='e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e'
def sha(b):return hashlib.sha256(b).hexdigest()
def tup(x):return tuple(map(sym.A,x))
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--manuscript',type=Path,required=True)
    ap.add_argument('--companion',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args()
    assert sha(args.manuscript.read_bytes())==MAIN_HASH
    assert sha(args.companion.read_bytes())==COMPANION_HASH
    sources=json.loads(Path(__file__).with_name('main_source_hashes.json').read_text())
    for row in sources:
        raw=subprocess.check_output(['git','show',FIXED+':'+row['path']],cwd=args.repo)
        assert sha(raw)==row['sha256'],row['path']
        row['working_sha256']=sha((args.repo/row['path']).read_bytes())
        row['working_equals_fixed']=row['working_sha256']==row['sha256']
    sym.configure(args.repo)
    c=sym.C
    named={'S':(2,0,0,0,c,0,0),'R':(2,0,0,0,c,1,1),'Y':(1,1,0,0,0,c,1,1),'V':(1,1,1,0,0,c,1,1)}
    tables={name:sym.table(name,parent) for name,parent in named.items()}
    for item in tables.values():
        assert not item['domain_collisions']
        for row in item['rows']:
            assert 'tail_after_one_pair' not in row['dfa']
            assert row['tuple'] in args.manuscript.read_text()
    assert all(row['dfa']['P'] for row in tables['S']['rows'])
    def by_op(name,op):return next(row for row in tables[name]['rows'] if op in row['operations'])
    for op in ['D1','D7','M12','M56','M67']:assert by_op('R',op)['dfa']['P']
    for op in ['D1','drop']:assert by_op('Y',op)['dfa']['P']
    for op in ['D2','D6','D7','M12','M34']:assert by_op('V',op)['dfa']['P']
    edges=[]
    def edge(name,source,operation,target,value,contract,parameter_offset=0,minimum=4):
        source=tup(source);target=tup(target)
        actual=dict(sym.children(source))[operation]
        assert actual==target,(name,sym.fmt(actual),sym.fmt(target))
        edges.append({'context':name,'source':sym.fmt(source),'operation':operation,'target':sym.fmt(target),'target_value_contract':value,'contract':contract,'parameter_offset':parameter_offset,'parameter_minimum':minimum+parameter_offset})
    edge('R central',(2,0,0,0,(1,-1),1,1),'D7',(2,0,0,0,(1,-1),1,0),1,'Old OAE Y, prefix(2,0,0,0), t=c-1>=3 odd,n=1',-1)
    edge('R penultimate',(2,0,0,0,c,0,1),'D7',named['S'],1,'new S')
    edge('R drop',(2,0,0,0,c,1),'D1',(1,0,0,0,c,1),1,'F3 even')
    edge('Y D2',(1,0,0,0,0,c,1,1),'drop',(1,0,0,0,0,c,1),2,'F4 even')
    edge('Y central',(1,1,0,0,0,(1,-1),1,1),'D8',(1,1,0,0,0,(1,-1),1,0),2,'old T, t=c-1>=3 odd',-1)
    edge('Y penultimate',(1,1,0,0,0,c,0,1),'M23',(1,1,0,0,c,0,1),2,'C-prefix F c>=4')
    edge('Y last decrement',(1,1,0,0,0,c,1,0),'D1',(1,0,0,0,c,1,0),2,'old A3 even>=2')
    edge('Y zero merge',(1,1,0,0,c,1,1),'D6',(1,1,0,0,c,0,1),2,'C-prefix F c>=4')
    edge('Y M67',(1,1,0,0,0,(1,1),1),'D1',(1,0,0,0,(1,1),1),2,'F3 odd',1)
    edge('Y M78',(1,1,0,0,0,c,2),'D1',(1,0,0,0,c,2),2,'frozen companion T3 even>=2')
    edge('V direct reply',named['V'],'D3',named['Y'],2,'new Y')
    edge('O child identification',(1,1,1,0,0,1,(1,-1),1,1),'M67',named['V'],None,'O_(c-1) child, odd d=c-1>=3',-1)
    for row in edges:
        if row['parameter_offset']==-1:assert row['parameter_minimum']==3
    prefix=(2,0,0,0);rows=[];total=0
    for x in prefix:total+=x;rows.append(total)
    top=list(reversed(rows));columns=[sum(v>=j for v in rows) for j in range(1,total+1)]
    assert top==[2,2,2,2] and columns==[4,4]
    assert all(v%2==0 for v in top[::2]+columns[::2])
    summary={'complete_tables':4,'raw_operations':sum(x['raw_operations'] for x in tables.values()),'sum_within_table_distinct_rows':sum(x['distinct_rows'] for x in tables.values()),'affine_pairs':sum(x['distinct_rows']*(x['distinct_rows']-1)//2 for x in tables.values()),'literal_edges':len(edges),'variable_row_profiles':sum(len(x['rows']) for x in tables.values())}
    assert summary=={'complete_tables':4,'raw_operations':47,'sum_within_table_distinct_rows':34,'affine_pairs':145,'literal_edges':12,'variable_row_profiles':34}
    observed={'role':'author bookkeeping; not independent acceptance','fixed_commit':FIXED,'repository_head_at_run':subprocess.check_output(['git','rev-parse','HEAD'],cwd=args.repo,text=True).strip(),'manuscript_sha256':MAIN_HASH,'companion_sha256':COMPANION_HASH,'sources':sources,'tables':tables,'edges':edges,'OAE_prefix':{'increments':prefix,'top_to_bottom_rows':top,'left_to_right_columns':columns,'used_suffix':'(c-1,1,0),c>=4 even'},'mex_logic':{'S':'complete all-zero options =>1','R':'zero present, each remaining child has value-one reply =>1','Y':'zero and R=1 present; all other rows have value-two replies =>2','V':'actual D3->Y2 =>V!=2'},'scope':'O-M67 only; no other O closure or exact V value claimed','summary':summary,'method':'only named affine one-layer tables, exact full-domain collisions, literal DFA identities and recorded theorem contracts; no SG evaluation or parameter sweep'}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    output=args.output_dir/'observations.json';output.write_text(json.dumps(observed,indent=2)+'\n')
    print(json.dumps({'summary':summary,'output_sha256':sha(output.read_bytes()),'author_only':True}))

if __name__=='__main__':main()

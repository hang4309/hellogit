#!/usr/bin/env python3
"""Author inventory for two specified fixed positions; no SG evaluator."""
import argparse
import ast
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--repo', type=Path, required=True)
parser.add_argument('--proof-dir', type=Path, default=HERE)
parser.add_argument('--output-dir', type=Path, default=HERE)
args = parser.parse_args()
REPO = args.repo.resolve()
PIN = '714b1451054e5e84dd2c3aa5712091d54ca929b8'
PROOF = 'CRIM4_Q_O_M89_FIXED_ENDPOINTS.md'
NAMES = [
    'CRIM4_COMPOSITION_GAME.md', 'crim4_family_automaton_check.py',
    'CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md',
    'CRIM4_Q_O_M23_M67_SHARED_REPLY.md',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md',
    'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md',
]
def sha(b): return hashlib.sha256(b).hexdigest()
sources = {}
texts = {}
for name in NAMES:
    raw = subprocess.check_output(['git', '-C', str(REPO), 'show', PIN+':research/'+name])
    assert raw == (REPO/'research'/name).read_bytes()
    sources[name] = {'sha256': sha(raw), 'git_commit': PIN, 'bytes': len(raw)}
    texts[name] = raw.decode()
tree = ast.parse(texts['crim4_family_automaton_check.py'])
trans = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
             and any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets))
accept = {0,1,2,4,10,14,16}
assert len(trans)==17
assert 'G(L_2)=1' in texts['CRIM4_Q_O_M23_M67_SHARED_REPLY.md']
assert 'G(T_{2,c})=1' in texts['CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md']
assert 'G(J_d)=1' in texts['CRIM4_Q_D4_CGAP_OBSTRUCTION.md']

def all_moves(p):
    rows = defaultdict(list)
    for i,x in enumerate(p):
        if not x: continue
        q=list(p);q[i]-=1
        while q and q[0]==0:q.pop(0)
        rows[tuple(q)].append('D'+str(i+1))
    for i in range(len(p)-1):
        q=p[:i]+(p[i]+p[i+1],)+p[i+2:]
        rows[q].append('M'+str(i+1)+str(i+2))
    rows[p[:-1]].append('drop')
    return rows
def state(w):
    s=0
    for letter in w:s=trans[s][letter=='N']
    return s

expected = {
    'Q2': ((2,0,0,2,2), [
        ((1,0,0,2,2), ['D1'], 1, 'old T2(c=2)'),
        ((2,0,0,1,2), ['D4'], 0, 'DFA'),
        ((2,0,0,2,1), ['D5'], 1, 'old actual L2'),
        ((2,0,2,2), ['M12','M23','M34'], 0, 'DFA'),
        ((2,0,0,4), ['M45'], 0, 'DFA'),
        ((2,0,0,2), ['drop'], 0, 'DFA')]),
    'R1': ((2,0,0,0,1,2), [
        ((1,0,0,0,1,2), ['D1'], 0, 'DFA'),
        ((2,0,0,0,0,2), ['D5'], 0, 'DFA'),
        ((2,0,0,0,1,1), ['D6'], 0, 'DFA'),
        ((2,0,0,1,2), ['M12','M23','M34','M45'], 0, 'DFA'),
        ((2,0,0,0,3), ['M56'], 1, 'old J(3)'),
        ((2,0,0,0,1), ['drop'], 1, 'old actual J(1)')]),
}
out={}
for name,(p,rows) in expected.items():
    generated=all_moves(p)
    assert generated == {q:labels for q,labels,value,why in rows}
    details=[]
    for q,labels,value,why in rows:
        w=''.join('E'*x+'N' for x in q);s=state(w)
        assert (s in accept)==(value==0)
        details.append({'operations':labels,'child':q,'word':w,'state':s,
                        'declared_value':value,'mathematical_contract':why})
    assert {v for _,_,v,_ in rows}=={0,1}
    out[name]={'source':p,'raw_operations':sum(map(len,generated.values())),
               'distinct_rows':len(generated),'rows':details,
               'mex_from_declared_exact_values':2}
result={'fixed_commit':PIN,'source_hashes':sources,
        'proof_sha256':sha((args.proof_dir/PROOF).read_bytes()),
        'script_sha256':sha(Path(__file__).read_bytes()),'tables':out,
        'scope':'Author one-layer and DFA inventory. Old positive values remain explicit theorem inputs. Not an independent acceptance or SG computation.'}
args.output_dir.mkdir(parents=True,exist_ok=True)
(args.output_dir/'author_observations.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'proof_sha256':result['proof_sha256'],'tables':2,'raw_operations':17,
                  'within_table_rows':12,'one_layer_inventory_matches':True}))

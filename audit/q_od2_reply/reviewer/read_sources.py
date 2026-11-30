#!/usr/bin/env python3
"""Read only fixed-pin mathematical sources and literal DFA data; never execute old code."""
import argparse
import ast
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

PIN = 'ad41ccec394051a4014da064dd8f3180041d728f'
EXPECTED = {
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_D4_U1_OBSTRUCTION.md':'144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
 'CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md':'ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':None,
 'CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md':None,
}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True)
    p.add_argument('--proof-dir',required=True)
    p.add_argument('--output-dir',required=True)
    a=p.parse_args();out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=False)
    ledger=[]
    for name, expected in EXPECTED.items():
        command=['git','show',f'{PIN}:research/{name}']
        began=datetime.datetime.now(datetime.timezone.utc).isoformat()
        result=subprocess.run(command,cwd=a.repo,capture_output=True)
        ended=datetime.datetime.now(datetime.timezone.utc).isoformat()
        actual=hashlib.sha256(result.stdout).hexdigest()
        row={'path':'research/'+name,'pin':PIN,'command':command,'utc_started':began,'utc_ended':ended,
             'exit':result.returncode,'stderr':result.stderr.decode(),'sha256':actual,'expected':expected,
             'hash_matches':expected is None or actual==expected,'bytes':len(result.stdout)}
        ledger.append(row)
        assert result.returncode==0, row
        assert row['hash_matches'],row
        # Exact stdout is retained once as input bytes; no duplicate raw read stream.
        (out/name).write_bytes(result.stdout)
        print(json.dumps(row))
    (out/'source_hash_ledger.json').write_text(json.dumps(ledger,indent=2)+'\n')
    old_code=(out/'crim4_family_automaton_check.py').read_text()
    node=ast.parse(old_code)
    literals={}
    for x in node.body:
        if isinstance(x,ast.Assign):
            try: val=ast.literal_eval(x.value)
            except (ValueError,TypeError): continue
            for t in x.targets:
                if isinstance(t,ast.Name): literals[t.id]=val
        elif isinstance(x,ast.AnnAssign) and isinstance(x.target,ast.Name):
            try: literals[x.target.id]=ast.literal_eval(x.value)
            except (ValueError,TypeError): pass
    print('LITERAL DATA',repr(literals))
    (out/'dfa_literals.json').write_text(json.dumps(literals,indent=2)+'\n')

if __name__=='__main__':main()

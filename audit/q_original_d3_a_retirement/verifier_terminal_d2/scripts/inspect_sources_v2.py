#!/usr/bin/env python3
"""Read only the frozen manuscript and four pinned source blobs."""
import argparse, ast, hashlib, json, subprocess
from pathlib import Path

PIN = 'afde3ffa4f9a7a2ece4b8443ca409950665c5148'
SOURCES = {
    'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':'0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583',
}
DRAFT = 'CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md'
DRAFT_HASH = '90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f'

def literal(node):
    if isinstance(node, ast.Call):
        assert isinstance(node.func, ast.Name) and node.func.id in {'set','frozenset'}
        assert not node.keywords and len(node.args)==1
        return frozenset(ast.literal_eval(node.args[0]))
    return ast.literal_eval(node)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',required=True)
    ap.add_argument('--proof-dir',required=True)
    ap.add_argument('--output',required=True)
    a=ap.parse_args()
    proof=Path(a.proof_dir)
    raw=(proof/DRAFT).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==DRAFT_HASH
    result={'pin':PIN,'draft_sha256':DRAFT_HASH,'sources':{}}
    for path,want in SOURCES.items():
        raw=subprocess.check_output(['git','-C',a.repo,'show',PIN+':'+path])
        got=hashlib.sha256(raw).hexdigest()
        assert got==want,(path,got,want)
        result['sources'][path]={'sha256':got,'bytes':len(raw)}
        print('VERIFIED',path,got)
        if path.endswith('.py'):
            data={}
            for node in ast.parse(raw).body:
                if isinstance(node,ast.Assign):
                    targets=node.targets
                elif isinstance(node,ast.AnnAssign):
                    targets=[node.target]
                else:
                    continue
                for target in targets:
                    if isinstance(target,ast.Name) and target.id in {'TRANSITIONS','ACCEPTING'}:
                        assert target.id not in data
                        value=literal(node.value)
                        data[target.id]=sorted(value) if isinstance(value,(set,frozenset)) else value
            assert set(data)=={'TRANSITIONS','ACCEPTING'}
            result['dfa_literals']=data
            print(json.dumps(data,indent=2))
        else:
            print(raw.decode())
    Path(a.output).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    return 0

if __name__=='__main__':
    raise SystemExit(main())

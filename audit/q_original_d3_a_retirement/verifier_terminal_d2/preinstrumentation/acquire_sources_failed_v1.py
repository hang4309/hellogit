from pathlib import Path
import hashlib, subprocess, ast, json
repo=Path('/workspace/scratch/41e6a1a96562/open-math-research')
pin='afde3ffa4f9a7a2ece4b8443ca409950665c5148'
sources={
'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
'research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':'0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583'}
out=Path('/workspace/scratch/bd9537b63cd9/terminal_d2_fresh')
(out/'inputs').mkdir(parents=True,exist_ok=True)
draft=Path('/workspace/scratch/bd9537b63cd9/y_reply_draft/CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md').read_bytes()
assert hashlib.sha256(draft).hexdigest()=='90938081c567fd7e56dc7a329d634bb79154fb6f6cecd4256b75351198abf05f'
(out/'inputs'/'CRIM4_Q_ORIGINAL_D3_TERMINAL_D2_ONE_REDUCTION.md').write_bytes(draft)
for path,want in sources.items():
    raw=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+path])
    got=hashlib.sha256(raw).hexdigest()
    assert got==want,(path,got,want)
    print('VERIFIED',path,got)
    if path.endswith('.py'):
        data={}
        for node in ast.parse(raw).body:
            if isinstance(node,ast.Assign):
                names=[n.id for n in node.targets if isinstance(n,ast.Name)]
                for name in names:
                    if name in {'TRANSITIONS','ACCEPTING'}:
                        value=ast.literal_eval(node.value)
                        data[name]=sorted(value) if isinstance(value,set) else value
        assert set(data)=={'TRANSITIONS','ACCEPTING'},data.keys()
        (out/'inputs'/'dfa_literals.json').write_text(json.dumps(data,indent=2)+'\n')
        print(json.dumps(data,indent=2))
    else:
        (out/'inputs'/Path(path).name).write_bytes(raw)
        print(raw.decode())

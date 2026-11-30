from pathlib import Path
import hashlib
import json
import subprocess

ROOT=Path('/workspace/scratch/ed9e1de5dec9/d6_verify')
REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
COMMIT='6eacee8f915d56d170e84354bb65e81f395f6e90'
SOURCE=Path('/workspace/scratch/ed9e1de5dec9/d6_author/frozen/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md')
EXPECTED='3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4'
SOURCES={
    'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
    'research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':'39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126',
    'research/CRIM4_Q_SIX_LEFT_EVEN_ROW.md':'6308267004d537603b81069b3118a760d622118e11293bfaf4f9217935ca401e',
    'research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
    'research/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
    'research/CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md':'48f1076cc5b0039f7f43799be9ffd748e30967f5743ca05295f28f015301f5ea',
    'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
data=SOURCE.read_bytes()
assert hashlib.sha256(data).hexdigest()==EXPECTED
(ROOT/'frozen_inputs'/SOURCE.name).write_bytes(data)
for rel,expected in SOURCES.items():
    raw=subprocess.run(['git','show',COMMIT+':'+rel],cwd=REPO,capture_output=True,check=True).stdout
    assert hashlib.sha256(raw).hexdigest()==expected,rel
    target=ROOT/'frozen_inputs/accepted'/rel
    if target.exists():
        assert target.read_bytes()==raw
    else:
        target.write_bytes(raw)
assert hashlib.sha256((ROOT/'AUXILIARY_JUDGMENT_SEAL.json').read_bytes()).hexdigest()=='39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a'
manifest={'accepted_commit':COMMIT,'main':{'path':str(SOURCE),'sha256':EXPECTED},
          'auxiliary':{'sha256':'45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de',
                       'prior_judgment_seal_sha256':'39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a'},
          'accepted_sources':SOURCES}
(ROOT/'MAIN_INPUT_HASH_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'main_hash':EXPECTED,'matched_fixed_accepted_sources':len(SOURCES),'prior_auxiliary_seal':'unchanged'},indent=2))

#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD = '629f24039300527772a9952a8ee9517f85623701'
SOURCES = {
 'research/CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md': '1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
}
provenance = json.loads((ROOT/'input_provenance.json').read_text())
for path, expected in SOURCES.items():
    data = subprocess.check_output(['git','-C',str(REPO),'show',HEAD+':'+path])
    actual = hashlib.sha256(data).hexdigest()
    assert actual == expected, {'path':path,'expected':expected,'actual':actual}
    local = ROOT/'inputs'/pathlib.Path(path).name
    local.write_bytes(data)
    provenance.append({'source':HEAD+':'+path,'local':str(local),'sha256':actual,'match':True})
(ROOT/'input_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
print(json.dumps(provenance,indent=2))
for p in sorted((ROOT/'inputs').iterdir()):
    if p.name == 'CRIM4_Q_D4_O_TERMINAL_REPLY.md': continue
    print('\nSOURCE',p.name,'BYTES',p.stat().st_size)
    for n, line in enumerate(p.read_text().splitlines(),1):
        if line.startswith('#') or any(x in line for x in ['TRANS', 'ACCEPT', 'START', 'DELTA', 'Wj', 'Cgap', 'iff', 'DFA', 'S^{end}', 'H_d']):
            print(f'{n}: {line}')

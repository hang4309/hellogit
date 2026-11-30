#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess
ROOT=pathlib.Path(__file__).resolve().parent
REPO='/workspace/scratch/ed9e1de5dec9/open-math-research'
HEAD='629f24039300527772a9952a8ee9517f85623701'
sources={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
 'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md':'ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd',
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':'1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
 'CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':'8f7bb04eebcf51448a11649c41a383479cd86728712e491ef99f0a8726316e28',
 'CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md':'4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_SIX_LEFT_EVEN_BASE.md':'ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26',
}
records=json.loads((ROOT/'input_provenance.json').read_text())
for name,expected in sources.items():
    data=subprocess.check_output(['git','-C',REPO,'show',HEAD+':research/'+name])
    actual=hashlib.sha256(data).hexdigest();assert actual==expected,(name,actual,expected)
    local=ROOT/'inputs'/name;local.write_bytes(data)
    records.append({'source':HEAD+':research/'+name,'local':str(local),'sha256':actual})
(ROOT/'input_provenance.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
for name in sources:
    if name=='crim4_family_automaton_check.py':continue
    print('\nSOURCE LOCATOR',name)
    for n,line in enumerate((ROOT/'inputs'/name).read_text().splitlines(),1):
        if line.startswith('#') or any(x in line for x in ['\\tag{1}','\\tag{5}','Statement','S_7','S7','positive even','d>=3','d>=5','\\ge3','\\ge5']):
            print(f'{n}: {line}')

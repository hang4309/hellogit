#!/usr/bin/env python3
import hashlib
import json
import pathlib
import subprocess

ROOT=pathlib.Path(__file__).resolve().parent
REPO=pathlib.Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
HEAD='629f24039300527772a9952a8ee9517f85623701'
provenance=json.loads((ROOT/'r_input_provenance.json').read_text())
for path,expected in [
 ('research/CRIM4_COMPOSITION_GAME.md','4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67'),
 ('research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md','6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3'),
 ('research/CRIM4_Q_D4_U2_OBSTRUCTION.md','20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975'),
 ('research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',None),
]:
    data=subprocess.check_output(['git','-C',str(REPO),'show',HEAD+':'+path])
    actual=hashlib.sha256(data).hexdigest()
    if expected is not None: assert actual==expected,(path,expected,actual)
    local=ROOT/'inputs'/pathlib.Path(path).name
    local.write_bytes(data)
    provenance.append({'source':HEAD+':'+path,'sha256':actual,'local':str(local)})
(ROOT/'r_input_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
assert hashlib.sha256((ROOT/'inputs/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md').read_bytes()).hexdigest()=='89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58'
print(json.dumps(provenance,indent=2))
for filename,start,end in [
 ('CRIM4_Q_ORIGINAL_D4_REDUCTION.md',1,110),
 ('CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md',1,90),
 ('CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md',1,110),
 ('CRIM4_Q_D4_U2_OBSTRUCTION.md',1,115),
]:
    print('\nSOURCE',filename,'LINES',start,end)
    lines=(ROOT/'inputs'/filename).read_text().splitlines()
    for n in range(start-1,min(end,len(lines))): print(f'{n+1}: {lines[n]}')
for filename in ['CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md']:
    print('\nHEADING/ACCOUNTING LOCATOR',filename)
    for n,line in enumerate((ROOT/'inputs'/filename).read_text().splitlines(),1):
        if line.startswith('#') or any(token in line for token in ['thirteen','twelve','13','12','five open','six open','D3,D4,D5','D3, D4, D5','B_c','B^','\\tag{4}']):
            print(f'{n}: {line}')

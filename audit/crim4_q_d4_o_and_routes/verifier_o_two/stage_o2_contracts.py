#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess
ROOT=pathlib.Path(__file__).resolve().parent
REPO='/workspace/scratch/ed9e1de5dec9/open-math-research'
HEAD='629f24039300527772a9952a8ee9517f85623701'
sources={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_BASE_D3.md':'d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd',
 'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
}
records=json.loads((ROOT/'input_provenance.json').read_text())
for name,expected in sources.items():
    data=subprocess.check_output(['git','-C',REPO,'show',HEAD+':research/'+name])
    actual=hashlib.sha256(data).hexdigest();assert actual==expected,(name,actual,expected)
    local=ROOT/'inputs'/name;local.write_bytes(data)
    records.append({'source':HEAD+':research/'+name,'local':str(local),'sha256':actual})
(ROOT/'input_provenance.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
for name in ['CRIM4_Q_FOUR_LEFT_BASE_D3.md','CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md']:
    print('\nSOURCE LOCATOR',name)
    for n,line in enumerate((ROOT/'inputs'/name).read_text().splitlines(),1):
        if line.startswith('#') or any(t in line for t in ['\\tag{1}','c,2','d,2','odd d','odd c','>=3','\\ge3','X_d(4,2)','X_3(4,2)']):
            print(f'{n}: {line}')

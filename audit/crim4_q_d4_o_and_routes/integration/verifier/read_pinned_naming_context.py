#!/usr/bin/env python3
"""Read-only fixed source headers for notation/status cross-references."""
import hashlib,json,pathlib,subprocess
ROOT=pathlib.Path(__file__).resolve().parent
REPO='/workspace/scratch/ed9e1de5dec9/open-math-research'
HEAD='629f24039300527772a9952a8ee9517f85623701'
records=[]
for name,end in [
 ('CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',48),
 ('CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',38),
 ('CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md',42),
 ('CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',26),
]:
    data=subprocess.check_output(['git','-C',REPO,'show',HEAD+':research/'+name])
    digest=hashlib.sha256(data).hexdigest();local=ROOT/'inputs'/name;local.write_bytes(data)
    records.append({'source':HEAD+':research/'+name,'local':str(local),'sha256':digest})
    print('\nSOURCE',name,'SHA256',digest)
    for n,line in enumerate(data.decode().splitlines()[:end],1):print(f'{n}: {line}')
(ROOT/'naming_source_provenance.json').write_text(json.dumps(records,indent=2)+'\n')

from pathlib import Path
from hashlib import sha256
import subprocess,json

root=Path(__file__).resolve().parent
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
commit='629f24039300527772a9952a8ee9517f85623701'
names=['CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md']
records=[]
outdir=root/'inputs'/'fixed_context'
outdir.mkdir(parents=True,exist_ok=False)
for name in names:
    ref=commit+':research/'+name
    argv=['git','-C',str(repo),'show',ref]
    proc=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    (outdir/name).write_bytes(proc.stdout)
    (outdir/(name+'.stderr')).write_bytes(proc.stderr)
    (outdir/(name+'.command.json')).write_text(json.dumps({'argv':argv,'exit_code':proc.returncode},indent=2)+'\n')
    assert proc.returncode==0 and not proc.stderr,(name,proc.returncode)
    object_argv=['git','-C',str(repo),'rev-parse',ref]
    object_proc=subprocess.run(object_argv,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    assert object_proc.returncode==0 and not object_proc.stderr
    records.append({'path':'research/'+name,'commit':commit,'blob_sha':object_proc.stdout.decode().strip(),
                    'sha256':sha256(proc.stdout).hexdigest(),'bytes':len(proc.stdout),
                    'object_read_command':object_argv,'object_read_exit_code':object_proc.returncode})
(root/'FIXED_CONTEXT_BINDINGS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))

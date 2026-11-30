"""Capture only a newly written publication checker; no project code import."""
from pathlib import Path
import hashlib,json,subprocess,sys,time
base=Path('/workspace/scratch/e844b1884790/d4_final_publication_verify')
label,source=sys.argv[1:]
run=base/'runs'/label;run.mkdir(parents=True,exist_ok=False)
data=Path(source).read_bytes();snapshot=run/'executed_source.py';snapshot.write_bytes(data)
argv=[sys.executable,str(snapshot)]
(run/'command.json').write_text(json.dumps({'argv':argv,'cwd':str(base),'source_original':source},indent=2)+'\n')
started=time.time();p=subprocess.run(argv,cwd=base,capture_output=True);finished=time.time()
(run/'stdout.txt').write_bytes(p.stdout);(run/'stderr.txt').write_bytes(p.stderr)
(run/'status.json').write_text(json.dumps({'started_unix':started,'finished_unix':finished,'exit_code':p.returncode,'source_sha256':hashlib.sha256(data).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest()},indent=2)+'\n')
print(p.stdout.decode(),end='');print(p.stderr.decode(),end='',file=sys.stderr)
print('CAPTURED_EXIT_CODE',p.returncode)
sys.exit(p.returncode)

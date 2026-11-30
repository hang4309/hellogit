import sys,subprocess,datetime,hashlib,json
from pathlib import Path
root=Path(__file__).parent
number,script=sys.argv[1:]
run=root/('run_'+number)
run.mkdir()
src=root/script
data=src.read_bytes();(run/script).write_bytes(data)
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
p=subprocess.run([sys.executable,str(src)],cwd=root,capture_output=True)
(run/'stdout.txt').write_bytes(p.stdout);(run/'stderr.txt').write_bytes(p.stderr)
meta={'started':started,'finished':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':[sys.executable,str(src)],'source_sha256':hashlib.sha256(data).hexdigest(),'exit_code':p.returncode}
(run/'execution.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta));print(p.stdout.decode());print(p.stderr.decode())
sys.exit(p.returncode)

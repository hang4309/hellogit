from pathlib import Path
import hashlib,json,subprocess,sys,datetime

work=Path('/workspace/scratch/e844b1884790/q30_r_author')
name,script=sys.argv[1:]
out=work/'runs'/name
out.mkdir(parents=True,exist_ok=False)
src=Path(script).read_bytes();(out/'executed_source.py').write_bytes(src)
command=[sys.executable,script]
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
p=subprocess.run(command,capture_output=True,cwd=work)
(out/'stdout.txt').write_bytes(p.stdout);(out/'stderr.txt').write_bytes(p.stderr)
(out/'exit.txt').write_text(str(p.returncode)+'\n')
h=lambda b:hashlib.sha256(b).hexdigest()
(out/'run.json').write_text(json.dumps({'command':command,'start_utc':start,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit':p.returncode,'source_sha256':h(src),'stdout_sha256':h(p.stdout),'stderr_sha256':h(p.stderr)},indent=2)+'\n')
print(p.stdout.decode(),end='');print(p.stderr.decode(),end='',file=sys.stderr)
sys.exit(p.returncode)

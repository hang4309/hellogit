from pathlib import Path
import subprocess,sys,json,datetime,hashlib
r=Path(__file__).parent;num,filename=sys.argv[1:];o=r/('run'+num);o.mkdir()
f=r/filename;b=f.read_bytes();(o/filename).write_bytes(b)
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
p=subprocess.run([sys.executable,str(f)],cwd=r,capture_output=True)
(o/'stdout.txt').write_bytes(p.stdout);(o/'stderr.txt').write_bytes(p.stderr)
meta={'started':start,'finished':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':hashlib.sha256(b).hexdigest(),'exit_code':p.returncode,'command':[sys.executable,str(f)]}
(o/'run.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta));print(p.stderr.decode())
sys.exit(p.returncode)

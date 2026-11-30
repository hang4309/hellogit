from pathlib import Path
import hashlib,json,subprocess,sys,time
ROOT=Path(__file__).resolve().parent
name, source = sys.argv[1:]
src=Path(source).resolve(); data=src.read_bytes()
run=ROOT/'runs'/name
run.mkdir(parents=True,exist_ok=False)
executed=run/'executed_source.py'; executed.write_bytes(data)
argv=[sys.executable,str(executed)]
(run/'command.json').write_text(json.dumps({'argv':argv,'cwd':str(ROOT),'original_source':str(src)},indent=2)+'\n')
t0=time.time()
p=subprocess.run(argv,cwd=ROOT,capture_output=True)
t1=time.time()
(run/'stdout.txt').write_bytes(p.stdout);(run/'stderr.txt').write_bytes(p.stderr)
(run/'status.json').write_text(json.dumps({'started_unix':t0,'finished_unix':t1,'exit_code':p.returncode,'source_sha256':hashlib.sha256(data).hexdigest(),'stdout_sha256':hashlib.sha256(p.stdout).hexdigest(),'stderr_sha256':hashlib.sha256(p.stderr).hexdigest()},indent=2)+'\n')
print(p.stdout.decode(),end='');print(p.stderr.decode(),end='',file=sys.stderr)
print('CAPTURED_EXIT_CODE',p.returncode)
sys.exit(p.returncode)

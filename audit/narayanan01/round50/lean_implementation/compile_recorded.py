from pathlib import Path
import datetime, hashlib, json, os, subprocess, sys, time
ROOT=Path('/workspace/scratch/99666618df81/open-math-research')
OUT=ROOT/'audit/narayanan01/round50/lean_implementation'
BUILD=OUT/'build/lib/lean'
BUILD.mkdir(parents=True, exist_ok=True)
LEAN='/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean'
DEPS=sorted(Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages').glob('*/.lake/build/lib/lean'))
label=sys.argv[1]; source=Path(sys.argv[2])
if not source.is_absolute(): source=ROOT/source
if (OUT/(label+'.json')).exists(): raise SystemExit('Evidence collision')
source_bytes=source.read_bytes()
(OUT/(label+'.source.lean')).write_bytes(source_bytes)
argv=[LEAN,'-o',str(BUILD/(source.stem+'.olean')),'-i',str(BUILD/(source.stem+'.ilean')),str(source)]
env=os.environ.copy(); env['LEAN_PATH']=':'.join(map(str,[BUILD]+DEPS))
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
r=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True)
end=datetime.datetime.now(datetime.timezone.utc).isoformat()
record={'command':argv,'cwd':str(ROOT),'environment':{'LEAN_PATH':env['LEAN_PATH']},'source_sha256':hashlib.sha256(source_bytes).hexdigest(),'started_at':start,'finished_at':end,'elapsed_seconds':time.monotonic()-t,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
(OUT/(label+'.json')).write_text(json.dumps(record,indent=2)+'\n')
(OUT/(label+'.stdout')).write_text(r.stdout)
(OUT/(label+'.stderr')).write_text(r.stderr)
print(json.dumps(record,indent=2))
raise SystemExit(r.returncode)

from pathlib import Path
import datetime, json, subprocess, sys, time
ROOT=Path('/workspace/scratch/99666618df81/open-math-research')
OUT=ROOT/'audit/narayanan01/round50/lean_implementation'
label=sys.argv[1]; argv=sys.argv[2:]
start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
r=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True)
end=datetime.datetime.now(datetime.timezone.utc).isoformat()
record={'command':argv,'cwd':str(ROOT),'started_at':start,'finished_at':end,'elapsed_seconds':time.monotonic()-t,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
p=OUT/(label+'.json')
if p.exists(): raise SystemExit('Evidence collision: '+str(p))
p.write_text(json.dumps(record,indent=2)+'\n')
(OUT/(label+'.stdout')).write_text(r.stdout)
(OUT/(label+'.stderr')).write_text(r.stderr)
print(json.dumps(record,indent=2))
raise SystemExit(r.returncode)

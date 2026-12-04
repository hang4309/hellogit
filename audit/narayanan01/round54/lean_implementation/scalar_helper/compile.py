from pathlib import Path
import hashlib, json, os, subprocess, datetime
base=Path(__file__).resolve().parent
repo=base.parents[4]
source=base/'Scalar.lean'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
attempt=base/('attempt_'+stamp)
attempt.mkdir()
snapshot=attempt/'Scalar.lean'
snapshot.write_bytes(source.read_bytes())
lean='/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean'
deps=Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages')
paths=[str(repo/'audit/narayanan01/round54/lean_implementation/objects')]+[str(p) for p in sorted(deps.glob('*/.lake/build/lib/lean'))]
env=os.environ.copy()
env['LEAN_PATH']=':'.join(paths)
cmd=[lean,'-o',str(attempt/'Scalar.olean'),str(snapshot)]
(attempt/'command.json').write_text(json.dumps({'argv':cmd,'cwd':str(repo),'LEAN_PATH':env['LEAN_PATH']},indent=2)+'\n')
(attempt/'source_hashes.json').write_text(json.dumps({str(snapshot):hashlib.sha256(snapshot.read_bytes()).hexdigest(),str(repo/'Narayanan54SharedCoreC4.lean'):hashlib.sha256((repo/'Narayanan54SharedCoreC4.lean').read_bytes()).hexdigest(),str(repo/'audit/narayanan01/round54/PUBLIC_SPEC.md'):hashlib.sha256((repo/'audit/narayanan01/round54/PUBLIC_SPEC.md').read_bytes()).hexdigest()},indent=2)+'\n')
res=subprocess.run(cmd,cwd=repo,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
(attempt/'stdout.txt').write_bytes(res.stdout)
(attempt/'stderr.txt').write_bytes(res.stderr)
(attempt/'result.json').write_text(json.dumps({'returncode':res.returncode},indent=2)+'\n')
print(str(attempt))
print('returncode',res.returncode)
print(res.stdout.decode(),end='')
print(res.stderr.decode(),end='')

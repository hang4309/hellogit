from pathlib import Path
import os, sys, subprocess, hashlib, json, datetime, shlex

root = Path(__file__).resolve().parents[4]
base = root / 'audit/narayanan01/round55/lean_implementation'
source = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'Narayanan55TwoShort.lean'
module = source.stem
obj = base / 'objects'
obj.mkdir(exist_ok=True)
paths = [str(obj), '/workspace/scratch/e891c16bba0c/open-math-research/audit/narayanan01/round54/lean_implementation/objects']
paths += [str(p) for p in sorted(Path('/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages').glob('*/.lake/build/lib/lean'))]
env = os.environ.copy()
env['LEAN_PATH'] = ':'.join(paths)
attempt = base / ('attempt_' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ') + '_' + module)
attempt.mkdir()
(attempt/source.name).write_bytes(source.read_bytes())
cmd = ['/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean', '-o', str(obj/(module+'.olean')), str(source)]
meta = {'label':'implementer self-test, not independent verification', 'command':cmd, 'cwd':str(root), 'LEAN_PATH':env['LEAN_PATH'], 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(), 'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(attempt/'command.json').write_text(json.dumps(meta,indent=2)+'\n')
(attempt/'command.txt').write_text('LEAN_PATH='+shlex.quote(env['LEAN_PATH'])+' '+shlex.join(cmd)+'\n')
with (attempt/'stdout.txt').open('w') as out, (attempt/'stderr.txt').open('w') as err:
    result = subprocess.run(cmd,cwd=root,env=env,stdout=out,stderr=err)
meta['returncode'] = result.returncode
meta['completed_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(attempt/'result.json').write_text(json.dumps(meta,indent=2)+'\n')
(attempt/'returncode.txt').write_text(str(result.returncode)+'\n')
print(str(attempt))
print('returncode='+str(result.returncode))
print((attempt/'stdout.txt').read_text())
print((attempt/'stderr.txt').read_text())
sys.exit(result.returncode)

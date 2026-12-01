#!/usr/bin/env python3
"""Capture one real author execution, with immutable pre-execution snapshots."""
import argparse, datetime, hashlib, json, pathlib, subprocess, sys, time

def sha(data):return hashlib.sha256(data).hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()

parser=argparse.ArgumentParser()
parser.add_argument('--repo',type=pathlib.Path,required=True)
parser.add_argument('--proof-dir',type=pathlib.Path,required=True)
parser.add_argument('--run-dir',type=pathlib.Path,required=True)
args=parser.parse_args()
if args.run_dir.exists():raise SystemExit('Refusing to overwrite an existing run directory.')
args.run_dir.mkdir(parents=True)
runner=pathlib.Path(__file__).resolve()
program=runner.with_name('author_v_inventory.py')
proof=args.proof_dir/'CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md'
program_bytes=program.read_bytes();runner_bytes=runner.read_bytes();proof_bytes=proof.read_bytes()
snapshot=args.run_dir/'author_v_inventory.py'
snapshot.write_bytes(program_bytes)
(args.run_dir/'run_author.py').write_bytes(runner_bytes)
(args.run_dir/proof.name).write_bytes(proof_bytes)
argv=[sys.executable,'-B',str(snapshot.resolve()),'--repo',str(args.repo.resolve()),'--proof-dir',str(args.proof_dir.resolve()),'--output',str((args.run_dir/'evidence.json').resolve())]
started=now();timer=time.monotonic()
result=subprocess.run(argv,capture_output=True)
ended=now();elapsed=time.monotonic()-timer
(args.run_dir/'stdout.txt').write_bytes(result.stdout)
(args.run_dir/'stderr.txt').write_bytes(result.stderr)
execution={'scope':'One actual author structural execution; no independent verdict.','runner_argv':sys.argv,'executed_argv':argv,'started_at_utc':started,'completed_at_utc':ended,'wall_seconds':elapsed,'exit_code':result.returncode,'snapshot_program_sha256':sha(program_bytes),'program_after_sha256':sha(program.read_bytes()),'executed_snapshot_after_sha256':sha(snapshot.read_bytes()),'snapshot_runner_sha256':sha(runner_bytes),'runner_after_sha256':sha(runner.read_bytes()),'snapshot_proof_sha256':sha(proof_bytes),'proof_after_sha256':sha(proof.read_bytes()),'stdout_sha256':sha(result.stdout),'stderr_sha256':sha(result.stderr)}
evidence=args.run_dir/'evidence.json'
execution['evidence_sha256']=sha(evidence.read_bytes()) if evidence.exists() else None
(args.run_dir/'execution.json').write_text(json.dumps(execution,indent=2)+'\n')
print(json.dumps({'run_dir':str(args.run_dir),'exit_code':result.returncode,'stdout':result.stdout.decode(),'stderr':result.stderr.decode(),'execution_sha256':sha((args.run_dir/'execution.json').read_bytes())}))
sys.exit(result.returncode)

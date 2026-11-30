#!/usr/bin/env python3
"""Run explicitly named independent-verifier operations with full durable logs."""
import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def main():
    if len(sys.argv) < 4 or sys.argv[2] != "--":
        raise SystemExit("usage: run_recorded.py NAME -- COMMAND [ARG ...]")
    name = sys.argv[1]
    if any(c not in "abcdefghijklmnopqrstuvwxyz0123456789_-" for c in name):
        raise SystemExit("unsafe record name")
    rec = ROOT / "runs" / name
    rec.mkdir(parents=True, exist_ok=False)
    argv = sys.argv[3:]
    source_paths = [pathlib.Path(__file__).resolve()]
    source_paths += [pathlib.Path(x).resolve() for x in argv if pathlib.Path(x).is_file()]
    seen = set()
    sources = []
    for p in source_paths:
        if str(p) in seen:
            continue
        seen.add(str(p))
        data = p.read_bytes()
        out = rec / ("source_%02d_" % len(sources) + p.name)
        out.write_bytes(data)
        sources.append({"original": str(p), "saved": str(out), "sha256": digest(data)})
    command = {"argv": argv, "cwd": str(ROOT), "sources": sources}
    (rec / "command.json").write_text(json.dumps(command, ensure_ascii=False, indent=2) + "\n")
    result = subprocess.run(argv, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    (rec / "stdout.txt").write_bytes(result.stdout)
    (rec / "stderr.txt").write_bytes(result.stderr)
    (rec / "exit.json").write_text(json.dumps({"returncode": result.returncode}) + "\n")
    manifest = {p.name: digest(p.read_bytes()) for p in sorted(rec.iterdir()) if p.is_file()}
    (rec / "record_hashes.json").write_text(json.dumps(manifest, indent=2) + "\n")
    sys.stdout.buffer.write(result.stdout)
    sys.stderr.buffer.write(result.stderr)
    print(json.dumps({"record": str(rec), "returncode": result.returncode, "record_hashes_sha256": digest((rec / "record_hashes.json").read_bytes())}), flush=True)
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())

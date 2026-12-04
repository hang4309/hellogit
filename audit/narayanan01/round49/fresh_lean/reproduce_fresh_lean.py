#!/usr/bin/env python3
"""Prepare a new isolated build from the pinned sources and run the unchanged original runner.

This portable entry point was added after the successful original build. It
does not overwrite or amend any original execution evidence. It has not been
executed as part of preparing the independent report.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import argparse
import json
import shutil
import subprocess
import sys

EXPECTED = {
    "Narayanan44RootWord.lean": "8add3c2e212541d4a206eacb403c00dee5d9bd16ee964d9f08f989fcc7df7de8",
    "Narayanan49MissingSlotUnion.lean": "9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e",
    "lean-toolchain": "582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a",
    "lake-manifest.json": "3837846c821d2c9c1497a26a6c047801c314e6e41ff255e1c1858c27f7092249",
    "FreshR49Interface.lean": "bde56e37d5a4c1a287e51fdd1815e47754ad94060f1eeb3ae40c139b43d97f5d",
    "run_fresh_build.py": "2543cc695d59750072ade507bfd5c55589772d39dca2e1fb8a3560be83dbf175",
}
SPEC_HASH = "a72b06172bb62d487d2d32d476d7ea5b36e07a41c6f2b7a46f181f7de4d56ece"
ORIGINAL_MANIFEST_HASH = "f8b9ae9db9e74be84dc446ed2dacf61a3391bb4b03d135f940665a44d932974e"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="repository containing the pinned R44/R49 sources and .lake/packages")
    parser.add_argument("--lean", required=True, help="Lean 4.36.0 executable path or command")
    parser.add_argument("--output", required=True, help="new scratch directory; must not already exist")
    parser.add_argument("--evidence-root", default=str(Path(__file__).resolve().parent),
                        help="directory containing the original run_fresh_build.py and FreshR49Interface.lean")
    parser.add_argument("--spec", help="optional original approved public spec; its exact hash is checked if provided")
    args = parser.parse_args()
    repo = Path(args.repo).resolve()
    evidence = Path(args.evidence_root).resolve()
    output = Path(args.output).resolve()
    if output.exists():
        raise SystemExit(f"Refusing to overwrite existing output directory: {output}")
    located_lean = shutil.which(args.lean)
    lean = Path(located_lean or args.lean).resolve()
    if not lean.is_file():
        raise SystemExit(f"Lean executable not found: {lean}")

    sources = {}
    for name, expected in EXPECTED.items():
        parent = evidence if name in ("FreshR49Interface.lean", "run_fresh_build.py") else repo
        path = parent / name
        if not path.is_file() or digest(path) != expected:
            raise SystemExit(f"Pinned source hash mismatch: {path}")
        sources[name] = path
    if args.spec:
        spec = Path(args.spec).resolve()
        if not spec.is_file() or digest(spec) != SPEC_HASH:
            raise SystemExit(f"Approved public spec hash mismatch: {spec}")
        sources["approved_public_spec.md"] = spec

    dependency_libs = []
    packages = repo / ".lake/packages"
    if not packages.is_dir():
        raise SystemExit(f"Built dependency package directory is missing: {packages}")
    for package in sorted(packages.iterdir()):
        library = package / ".lake/build/lib/lean"
        if library.is_dir():
            for forbidden in ("Narayanan44RootWord.olean", "Narayanan49MissingSlotUnion.olean"):
                if (library / forbidden).exists():
                    raise SystemExit(f"Project object unexpectedly present in dependency library: {library / forbidden}")
            dependency_libs.append(str(library.resolve()))
    if not (packages / "mathlib/.lake/build/lib/lean").is_dir():
        raise SystemExit("Built mathlib dependency objects are required")
    excluded = str((repo / ".lake/build/lib/lean").resolve())
    if excluded in dependency_libs:
        raise SystemExit("Repository project objects must not enter the dependency search path")

    output.mkdir(parents=True)
    (output / "objects").mkdir()
    for name, source in sources.items():
        shutil.copyfile(source, output / name)
    source_files = [
        {"path": name, "sha256": digest(output / name), "bytes": (output / name).stat().st_size}
        for name in sorted(sources) if name != "run_fresh_build.py"
    ]
    freeze = {
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "source_files": source_files,
        "runner_sha256": EXPECTED["run_fresh_build.py"],
        "lean_executable": str(lean),
        "LEAN_PATH_entries": [str(output / "objects")] + dependency_libs,
        "excluded_repository_object_path": excluded,
        "initial_objects_empty": True,
        "approved_public_spec_sha256": SPEC_HASH,
        "original_execution_manifest_sha256": ORIGINAL_MANIFEST_HASH,
        "original_independent_wrapper_sha256": EXPECTED["FreshR49Interface.lean"],
        "portable_entry_sha256": digest(Path(__file__).resolve()),
        "portable_invocation": sys.argv,
        "required_lean_version": "4.36.0",
        "original_runner_and_original_evidence_unchanged": True,
    }
    (output / "source_freeze.json").write_text(json.dumps(freeze, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"event": "portable_fresh_lean_prepared", "output": str(output),
                      "source_freeze_sha256": digest(output / "source_freeze.json")}), flush=True)
    process = subprocess.run([sys.executable, "-u", str(output / "run_fresh_build.py")], cwd=output)
    if process.returncode:
        return process.returncode
    version_path = output / "00_version.stdout.txt"
    if not version_path.exists() or "Lean (version 4.36.0," not in version_path.read_text():
        print("The recorded compiler version does not satisfy the pinned Lean 4.36.0 requirement.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

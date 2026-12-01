#!/usr/bin/env python3
"""Reproduce only the round-3 local checks, without modifying the checkout.

The archived reviewer programs are preserved byte for byte. This runner verifies
their hashes and the proof hashes, stages their original input layout in a
temporary directory, and adapts one hard-coded directory locator in a temporary
copy of the layer review program. It does not edit any mathematical check.
These diagnostics are not the unbounded proofs and do not run Lean or CI.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

REPO = Path(__file__).resolve().parents[3]
ARTIFACTS = (
    (
        "research/NARAYANAN_01_JOINT_SHARED_HALL.md",
        "48e16b14c1ad97263cc5407b7d57c4396481cdb32b966bb580ae369500c88a40",
        "cycle_competition/joint_hall_switching.md",
    ),
    (
        "audit/narayanan01/round3/frozen/shared_hall_initial.md",
        "e806dab514c29a2f41ae6cbe27b953e37d9a42e57e00b92faf6d5d55afc8b06f",
        "cycle_competition/joint_hall_switching_initial_e806dab5.md",
    ),
    (
        "research/NARAYANAN_01_JOINT_LAYER_HALL.md",
        "da34230144e830efcc19a00e5b16e3b3b76ff3ee9aa74cf0f8a4df7b45f2499a",
        "union_hall/joint_even_layer_hall.md",
    ),
    (
        "research/NARAYANAN_01_COMMON_BASE_OBSTRUCTION.md",
        "05a7b0cf43248b195064eb752ecf8e60b43a5bf22f81b8c505c89119fe72c272",
        "reversible/common_base_obstruction.md",
    ),
    (
        "audit/narayanan01/round3/review_shared/local_audit.py",
        "4ed875a3ea5343379a00bc6e4e3b3f3c8225af739da92099c96d029ddf04bd79",
        "review_shared/local_audit.py",
    ),
    (
        "audit/narayanan01/round3/review_layers/targeted_review_checks.py",
        "82d814df28c332f51f668b2e02fcf9acbcb641dbda9d1947291f0e23a1119882",
        "review_layers/targeted_review_checks.py",
    ),
)
ORIGINAL_ROOT = "ROOT = Path('/workspace/scratch/narayanan-round3-20261201')"
PORTABLE_ROOT = "ROOT = Path(__file__).resolve().parent.parent"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=("all", "shared", "layers"),
                        nargs="?", default="all")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="narayanan-round3-") as temporary:
        stage = Path(temporary)
        for relative, expected, staged_name in ARTIFACTS:
            source = REPO / relative
            data = source.read_bytes()
            actual = digest(data)
            if actual != expected:
                raise RuntimeError(f"Input hash mismatch: {relative}: {actual}")
            destination = stage / staged_name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            print(f"INPUT_SHA256_OK {relative} {actual}", flush=True)

        layers = stage / "review_layers/targeted_review_checks.py"
        original = layers.read_text(encoding="utf-8")
        if original.count(ORIGINAL_ROOT) != 1:
            raise RuntimeError("Expected exactly one archived root locator")
        portable = original.replace(ORIGINAL_ROOT, PORTABLE_ROOT, 1)
        layers.write_text(portable, encoding="utf-8")
        print("TEMPORARY_PATH_ADAPTATION one ROOT locator; mathematical checks unchanged",
              flush=True)
        print(f"PORTABLE_LAYER_SCRIPT_SHA256 {digest(portable.encode('utf-8'))}",
              flush=True)

        scripts = []
        if args.suite in ("all", "shared"):
            scripts.append(("shared", stage / "review_shared/local_audit.py"))
        if args.suite in ("all", "layers"):
            scripts.append(("layers", layers))
        for name, script in scripts:
            print(f"RUN_SUITE {name}", flush=True)
            result = subprocess.run([sys.executable, str(script)], cwd=stage)
            print(f"SUITE_EXIT_CODE {name} {result.returncode}", flush=True)
            if result.returncode != 0:
                return result.returncode
        print("ROUND3_LOCAL_REPRODUCTION_COMPLETE; no Lean or CI run", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

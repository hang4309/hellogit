#!/usr/bin/env python3
"""Fresh R50/R51/R52/R53/R54 sources and the independently frozen R54 contract.

Exactly seven project modules are compiled into a newly created empty object
directory. The original mathematical checks are unchanged; diagnostic_v2
removes one unsupported pretty-print option after independent review.
Both the pre-implementation frozen file and corrected file are pinned.
Only pinned external package caches and the actual Lean library
are retained. Every attempt is immutable; an existing output is rejected.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ROUND = HERE.parent
IMPLEMENTATION = "Narayanan54SharedCoreC4.lean"
EXPECTED_SPEC = "04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84"
EXPECTED_FREEZE = "896244ff31cc4294160d2b6b44da3e275b8e582afa0905ff8e9b11596d23be57"
DIAGNOSTIC_CONTRACT = HERE / "diagnostic_v2/FrozenContract.lean"
EXPECTED_DIAGNOSTIC_CONTRACT = "67156f8956d7df69a5eff738f6ec85f91ccca487ca1a7770ef24c0631c694457"
MODULES = ["Narayanan50CoupledRestoration", "Narayanan51ShiftedRoot",
           "Narayanan52MixedProfiles", "Narayanan53CoreC4",
           "Narayanan54SharedCoreC4", "IndependentDefinitions", "FrozenContract"]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_json(path: Path, value: object) -> None:
    path.open("x").write(json.dumps(value, indent=2) + "\n")


def source_code_only(source: str) -> str:
    """Mask nested Lean comments and strings, preserving diagnostic line numbers."""
    result = list(source)
    i = 0
    depth = 0
    string = False
    line_comment = False
    while i < len(source):
        pair = source[i:i + 2]
        char = source[i]
        if line_comment:
            if char == "\n":
                line_comment = False
            else:
                result[i] = " "
            i += 1
        elif depth:
            if pair == "/-":
                result[i:i + 2] = [" ", " "]
                depth += 1
                i += 2
            elif pair == "-/":
                result[i:i + 2] = [" ", " "]
                depth -= 1
                i += 2
            else:
                if char != "\n":
                    result[i] = " "
                i += 1
        elif string:
            if char == "\\" and i + 1 < len(source):
                result[i:i + 2] = [" ", " "]
                i += 2
            else:
                if char != "\n":
                    result[i] = " "
                if char == '"':
                    string = False
                i += 1
        elif pair == "--":
            result[i:i + 2] = [" ", " "]
            line_comment = True
            i += 2
        elif pair == "/-":
            result[i:i + 2] = [" ", " "]
            depth = 1
            i += 2
        elif char == '"':
            result[i] = " "
            string = True
            i += 1
        else:
            i += 1
    return "".join(result)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--lean", help="Direct compiler; defaults to lake env which lean.")
    parser.add_argument("--dependency-root", type=Path,
                        help="Pinned Lake packages; defaults to repository .lake/packages.")
    parser.add_argument("--expected-implementation-sha256",
                        help="Independently received production source handoff digest.")
    args = parser.parse_args()

    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    objects = out / "objects"
    sources = out / "sources"
    objects.mkdir()
    sources.mkdir()
    records: list[dict] = []
    env = os.environ.copy()
    inherited_lean_path = env.pop("LEAN_PATH", "")
    inherited_source_path = env.pop("LEAN_SRC_PATH", "")
    result: dict = {
        "started_utc": utc(), "passed": False, "records": records,
        "project_objects_initially_empty": not any(objects.iterdir()),
        "expected_project_modules": MODULES, "expected_source_compile_count": 7,
        "discarded_inherited_lean_path": inherited_lean_path,
        "discarded_inherited_lean_src_path": inherited_source_path,
        "scope": "Fourteen definitions and nine complete finite-real R54 theorem contracts; no encoded graph theorem or Narayanan01.Conjecture.",
    }

    def run(name: str, argv: list[str], cwd: Path = ROOT) -> tuple[int, Path, Path]:
        started = utc()
        process = subprocess.run(argv, cwd=cwd, env=env, capture_output=True)
        stdout = out / (name + ".stdout.txt")
        stderr = out / (name + ".stderr.txt")
        stdout.open("xb").write(process.stdout)
        stderr.open("xb").write(process.stderr)
        record = {"name": name, "argv": argv, "cwd": str(cwd),
                  "LEAN_PATH": env.get("LEAN_PATH", ""),
                  "LEAN_SRC_PATH": env.get("LEAN_SRC_PATH"),
                  "started_utc": started, "completed_utc": utc(),
                  "returncode": process.returncode,
                  "stdout_sha256": sha(stdout), "stderr_sha256": sha(stderr)}
        command = out / (name + ".command.json")
        write_json(command, record)
        records.append(record)
        if process.returncode:
            print(process.stdout.decode(errors="replace"))
            print(process.stderr.decode(errors="replace"), file=sys.stderr)
        return process.returncode, stdout, command

    rc = 1
    try:
        result["git_head"] = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        result["runner_sha256"] = sha(Path(__file__).resolve())
        freeze_path = HERE / "freeze_receipt.json"
        if sha(freeze_path) != EXPECTED_FREEZE:
            raise ValueError("The independently sealed freeze receipt has changed.")
        freeze = json.loads(freeze_path.read_text())
        if freeze["public_spec_sha256"] != EXPECTED_SPEC:
            raise ValueError("Unexpected approved public specification.")
        if (freeze["production_module_exists_at_freeze"]
                or freeze["implementation_source_seen"]
                or freeze["implementation_olean_used"]):
            raise ValueError("Freeze does not precede implementation exposure.")
        if (freeze["public_definition_count"], freeze["complete_typed_wrapper_count"],
                freeze["expected_axiom_closures"]) != (14, 9, 60):
            raise ValueError("Unexpected frozen contract inventory.")
        expected_inputs = {HERE / name: digest for name, digest in freeze["frozen_files"].items()}
        original_contract = (HERE / "FrozenContract.lean").read_bytes()
        removed_line = b"set_option pp.width 120\n"
        if (original_contract.count(removed_line) != 1
                or original_contract.index(removed_line)
                <= original_contract.index(b"end Narayanan54IndependentAudit\n")
                or DIAGNOSTIC_CONTRACT.read_bytes() != original_contract.replace(removed_line, b"")):
            raise ValueError("Diagnostic correction is not the exact approved one-line deletion.")
        expected_inputs[DIAGNOSTIC_CONTRACT] = EXPECTED_DIAGNOSTIC_CONTRACT
        result["diagnostic_correction"] = {
            "original_preimplementation_contract_sha256": freeze["frozen_files"]["FrozenContract.lean"],
            "actual_compiled_contract_sha256": sha(DIAGNOSTIC_CONTRACT),
            "expected_corrected_contract_sha256": EXPECTED_DIAGNOSTIC_CONTRACT,
            "change": "Delete only set_option pp.width 120 after all mathematical declarations.",
            "mathematical_checks_and_expected_declarations_unchanged": True,
            "corrected_diagnostic_file_created_after_implementation": True,
            "original_failed_attempt_and_frozen_file_preserved": True,
        }
        expected_inputs[ROOT / "lakefile.lean"] = freeze["lakefile_sha256_at_freeze"]
        expected_inputs[ROUND / "PUBLIC_SPEC.md"] = EXPECTED_SPEC
        expected_inputs.update({ROOT / name: digest for name, digest in freeze["baseline_sha256"].items()})
        integrity = {str(path.relative_to(ROOT)): {"expected": digest, "actual": sha(path)}
                     for path, digest in expected_inputs.items()}
        result["freeze_receipt_sha256"] = sha(freeze_path)
        result["frozen_input_hashes"] = integrity
        write_json(out / "frozen_input_hashes.json", integrity)
        if any(item["expected"] != item["actual"] for item in integrity.values()):
            raise ValueError("Frozen specification, contract, checker, or inherited source has changed.")

        lean_arg = args.lean
        if lean_arg is None:
            discovery_rc, discovery_out, _ = run("00a_lean_discovery", ["lake", "env", "which", "lean"])
            if discovery_rc:
                raise ValueError("Could not resolve the compiler with lake env which lean.")
            lean_arg = discovery_out.read_text().strip()
        lean = Path(lean_arg).resolve()
        version_rc, version_out, _ = run("00b_lean_version", [str(lean), "--version"])
        result["lean_binary"] = str(lean)
        result["lean_binary_sha256"] = sha(lean)
        result["lean_version"] = version_out.read_text().strip()
        if version_rc or not re.search(r"\bversion 4\.36\.0\b", result["lean_version"]):
            raise ValueError("The actual compiler is not the pinned Lean 4.36.0.")
        prefix_rc, prefix_out, _ = run("00c_lean_prefix", [str(lean), "--print-prefix"])
        if prefix_rc:
            raise ValueError("Could not locate the actual compiler library prefix.")
        lean_library = Path(prefix_out.read_text().strip()).resolve() / "lib/lean"
        if not lean_library.is_dir():
            raise ValueError("The actual Lean library directory is absent.")

        manifest = json.loads((ROOT / "lake-manifest.json").read_text())
        if len(manifest["packages"]) != 9:
            raise ValueError("The pinned dependency inventory must contain exactly nine packages.")
        package_root = (args.dependency_root or ROOT / ".lake/packages").resolve()
        package_inventory = []
        retained = []
        for package in manifest["packages"]:
            path = package_root / package["name"]
            revision = subprocess.check_output(
                ["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
            build = path / ".lake/build/lib/lean"
            unexpected_objects = []
            if build.is_dir():
                unexpected_objects = sorted({str(p) for p in build.glob("Narayanan*.olean")}
                    | {str(build / (name + ".olean")) for name in MODULES[5:]
                       if (build / (name + ".olean")).exists()})
            item = {"name": package["name"], "source_path": str(path),
                    "expected_revision": package["rev"], "actual_revision": revision,
                    "matches": revision == package["rev"], "build_path": str(build),
                    "build_exists": build.is_dir(), "unexpected_project_objects": unexpected_objects}
            package_inventory.append(item)
            if revision != package["rev"]:
                raise ValueError("Dependency revision mismatch: " + package["name"])
            if unexpected_objects:
                raise ValueError("Project objects found in external package cache: " + package["name"])
            if build.is_dir():
                retained.append(str(build.resolve()))
        unexpected_core_objects = [str(lean_library / (name + ".olean")) for name in MODULES
                                   if (lean_library / (name + ".olean")).exists()]
        result["unexpected_project_objects_in_lean_library"] = unexpected_core_objects
        if unexpected_core_objects:
            raise ValueError("Project objects found inside the actual compiler library.")
        retained.append(str(lean_library))
        result["dependency_inventory"] = package_inventory
        result["dependency_manifest_pin_count"] = len(package_inventory)
        result["all_nine_dependency_manifest_pins_match"] = len(package_inventory) == 9 and all(item["matches"] for item in package_inventory)
        result["retained_dependency_paths"] = retained
        result["excluded_project_build_paths"] = [
            str((ROOT / ".lake/build/lib/lean").resolve()),
            str((package_root.parent / "build/lib/lean").resolve())]
        env["LEAN_PATH"] = os.pathsep.join([str(objects), *retained])
        result["LEAN_PATH"] = env["LEAN_PATH"]

        compile_inputs = [
            ("01_r50", ROOT / (MODULES[0] + ".lean"), MODULES[0]),
            ("02_r51", ROOT / (MODULES[1] + ".lean"), MODULES[1]),
            ("03_r52", ROOT / (MODULES[2] + ".lean"), MODULES[2]),
            ("04_r53", ROOT / (MODULES[3] + ".lean"), MODULES[3]),
            ("05_r54", ROOT / IMPLEMENTATION, MODULES[4]),
            ("06_definitions", HERE / "IndependentDefinitions.lean", MODULES[5]),
            ("07_contract", DIAGNOSTIC_CONTRACT, MODULES[6]),
        ]
        input_hashes = {str(path.relative_to(ROOT)): sha(path) for _, path, _ in compile_inputs}
        result["input_sha256"] = input_hashes
        result["expected_implementation_sha256"] = args.expected_implementation_sha256
        if (args.expected_implementation_sha256 is not None
                and input_hashes[IMPLEMENTATION] != args.expected_implementation_sha256):
            raise ValueError("Implementation handoff digest does not match the delivered source.")
        for _, path, module in compile_inputs:
            target = sources / (module + ".lean")
            target.open("xb").write(path.read_bytes())
            if sha(target) != input_hashes[str(path.relative_to(ROOT))]:
                raise ValueError("A source changed while the immutable snapshot was created.")
        for name in ["public_spec_approved.md", "expected_declarations.json", "check_axioms.py",
                     "contract_transcription_check.json", "public_spec_handoff_receipt.json",
                     "preread_inventory001.json", "freeze_receipt.json"]:
            target = sources / name
            target.open("xb").write((HERE / name).read_bytes())
            expected = EXPECTED_FREEZE if name == "freeze_receipt.json" else freeze["frozen_files"][name]
            if sha(target) != expected:
                raise ValueError("Frozen contract artifact changed while snapshotting: " + name)
        (sources / "original_FrozenContract.lean").open("xb").write(original_contract)
        for name in ["lake-manifest.json", "lean-toolchain", "lakefile.lean"]:
            (sources / name).open("xb").write((ROOT / name).read_bytes())
        result["lakefile_sha256_at_freeze"] = freeze["lakefile_sha256_at_freeze"]
        result["lakefile_sha256_at_execution"] = sha(sources / "lakefile.lean")
        result["lakefile_note"] = "R54 target was registered before freeze; exact lakefile bytes are pinned, and direct source compilation excludes project build objects."
        result["snapshot_sha256"] = {path.name: sha(path) for path in sorted(sources.iterdir())}

        code = source_code_only((sources / IMPLEMENTATION).read_text())
        forbidden = [{"token": match.group(), "line": code.count("\n", 0, match.start()) + 1}
                     for match in re.finditer(
                         r"(?<![\w\x27])(?:sorry|admit|axiom|native_decide|sorryAx|Lean\.ofReduceBool)(?![\w\x27])",
                         code)]
        result["implementation_forbidden_tokens"] = forbidden
        if forbidden:
            raise ValueError("Forbidden implementation token outside comments/strings.")
        suspicious = [{"text": match.group(), "line": code.count("\n", 0, match.start()) + 1}
                      for match in re.finditer(
                          r"(?<![\w\x27])(?:unsafe|run_elab|run_tac|elab|macro|opaque|constant|initialize|builtin_initialize|implemented_by|extern)(?![\w\x27])|"
                          r"set_option\s+debug\.[A-Za-z0-9_.]*", code)]
        result["implementation_sensitive_constructs_for_review"] = suspicious
        if suspicious:
            raise ValueError("Implementation contains metaprogramming or unchecked constructs requiring independent rejection/review.")
        imports = [word for line in re.findall(r"(?m)^\s*import\s+([^\n]+)", code) for word in line.split()]
        result["implementation_imports"] = imports
        allowed_project_imports = set(MODULES[:4])
        if "Narayanan53CoreC4" not in imports or any(
                word not in allowed_project_imports and not word.startswith("Mathlib.") for word in imports):
            raise ValueError("Implementation imports must use the approved old project dependency or pinned Mathlib modules.")

        rc = 0
        for name, _, module in compile_inputs:
            rc, stdout, command = run(name, [str(lean), "-o", str(objects / (module + ".olean")),
                                            str(sources / (module + ".lean"))], sources)
            if rc:
                break
        if rc == 0:
            rc, _, _ = run("08_axiom_gate", [sys.executable, str(sources / "check_axioms.py"),
                "--stdout", str(stdout), "--command", str(command),
                "--output", str(out / "axioms.json")], sources)
        if rc == 0:
            result["axiom_gate"] = json.loads((out / "axioms.json").read_text())
            if not result["axiom_gate"]["passed"] or result["axiom_gate"]["actual_closure_count"] != 60:
                raise ValueError("The frozen 60-closure axiom gate did not pass.")
        after = {str(path.relative_to(ROOT)): sha(path) for _, path, _ in compile_inputs}
        result["original_source_sha256_after"] = after
        result["source_inputs_unchanged_during_run"] = after == input_hashes
        if after != input_hashes:
            raise ValueError("A handed-off source changed during verification of the snapshot.")
        result["frozen_inputs_unchanged_after"] = all(sha(path) == digest for path, digest in expected_inputs.items())
        if not result["frozen_inputs_unchanged_after"] or sha(freeze_path) != EXPECTED_FREEZE:
            raise ValueError("A frozen input changed during verification.")
        compiled = [record for record in records if record["name"] in {name for name, _, _ in compile_inputs}]
        result["actual_source_compile_count"] = len(compiled)
        result["successful_source_compile_count"] = sum(record["returncode"] == 0 for record in compiled)
        result["fresh_object_sha256"] = {path.name: sha(path) for path in sorted(objects.glob("*.olean"))}
        result["exact_seven_objects_present"] = set(result["fresh_object_sha256"]) == {m + ".olean" for m in MODULES}
        if rc == 0 and (result["successful_source_compile_count"] != 7 or not result["exact_seven_objects_present"]):
            raise ValueError("Successful verification requires all seven fresh project objects.")
        result["git_head_after"] = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        result["git_head_stable"] = result["git_head_after"] == result["git_head"]
        if not result["git_head_stable"]:
            raise ValueError("Git HEAD changed during source verification; publication attribution is unstable.")
        result["passed"] = rc == 0
    except Exception as error:
        result["error"] = {"type": type(error).__name__, "message": str(error)}
        print(type(error).__name__ + ": " + str(error), file=sys.stderr)
        rc = 1
    finally:
        result["completed_utc"] = utc()
        write_json(out / "receipt.json", result)
        print(json.dumps({key: result.get(key) for key in [
            "git_head", "passed", "input_sha256", "actual_source_compile_count",
            "successful_source_compile_count", "exact_seven_objects_present",
            "source_inputs_unchanged_during_run", "error"]}, indent=2))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())

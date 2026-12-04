#!/usr/bin/env python3
"""Enforce the pre-implementation R54 declaration, body, type and axiom inventory."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SPEC_SHA256 = "04079432c7b69931775d8b09b208ee100428120128a0d3e09cbea59ba134dd84"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
DEFINITIONS = [
    "mixedOriginalK", "zeroLossOriginalK", "zeroLossNormalizer",
    "receiverOriginalK", "receiverNormalizer", "qualifiedShortSlots",
    "receiverPairMass", "receiverIncrementFactor", "longK25", "longAlpha6",
    "longK20", "longAlpha5", "commonColumnBound", "commonColumnMargin",
]
THEOREMS = [
    "counted_missing_slot_repair", "mixed_original_gate_nat",
    "literal312_pool_no_withdrawal", "long_original_gate_25",
    "long_original_gate_20", "shared_core_parameter_certificate",
    "receiver_original_qualification", "receiver_short_scalar_bound",
    "shared_core_complete_column",
]
PUBLIC_DEFS = ["Narayanan54SharedCoreC4." + name for name in DEFINITIONS]
PUBLIC_THEOREMS = ["Narayanan54SharedCoreC4." + name for name in THEOREMS]
INDEPENDENT_DEFS = ["Narayanan54IndependentSpec." + name for name in DEFINITIONS]
EQUALITIES = ["Narayanan54IndependentAudit." + name + "_rfl" for name in DEFINITIONS]
WRAPPERS = ["Narayanan54IndependentAudit." + name + "_contract" for name in THEOREMS]
ORDERED = PUBLIC_DEFS + PUBLIC_THEOREMS + INDEPENDENT_DEFS + EQUALITIES + WRAPPERS
EXPECTED = set(ORDERED)
BODY_PRINTS = PUBLIC_DEFS + INDEPENDENT_DEFS


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect(stdout: Path, command: Path) -> dict:
    output = stdout.read_text()
    receipt = json.loads(command.read_text())
    manifest_path = HERE / "expected_declarations.json"
    manifest = json.loads(manifest_path.read_text())
    matched = re.findall(r"^'([^']+)' depends on axioms: \[(.*?)\]", output, re.M | re.S)
    entries = [(name, [a.strip() for a in body.split(",") if a.strip()])
               for name, body in matched]
    entries += [(name, []) for name in re.findall(
        r"^'([^']+)' does not depend on any axioms", output, re.M)]
    closures = dict(entries)
    duplicates = sorted({name for name, _ in entries
                         if sum(candidate == name for candidate, _ in entries) > 1})
    unexpected_axioms = {}
    for name, axioms in closures.items():
        names = {re.sub(r"\.\{[^}]*\}$", "", value) for value in axioms}
        if names - ALLOWED:
            unexpected_axioms[name] = sorted(names - ALLOWED)
    type_counts = {name: len(re.findall(
        r"^" + re.escape(name) + r"(?:\.\{|\s|:)", output, re.M)) for name in ORDERED}
    body_counts = {name: len(re.findall(
        r"^(?:noncomputable\s+)?def\s+" + re.escape(name) + r"(?:\.\{|\s|:)",
        output, re.M)) for name in BODY_PRINTS}
    missing_types = sorted(name for name, count in type_counts.items() if count == 0)
    missing_bodies = sorted(name for name, count in body_counts.items() if count == 0)
    typed_entries = manifest.get("type_and_body_contracts", {})
    entry_flags_valid = set(typed_entries) == EXPECTED and all(
        entry.get("type_print_required") is True
        and entry.get("axiom_closure_required") is True
        and entry.get("body_print_required") == (name in BODY_PRINTS)
        for name, entry in typed_entries.items())
    entry_text_hashes_valid = all(
        hashlib.sha256(entry.get("exact_declaration", entry.get("complete_signature", "")).encode()).hexdigest()
        == entry.get("declaration_sha256", entry.get("signature_sha256"))
        for entry in typed_entries.values())
    manifest_consistent = (
        manifest["public_spec_sha256"] == SPEC_SHA256
        and manifest["public_definitions"] == PUBLIC_DEFS
        and manifest["public_theorems"] == PUBLIC_THEOREMS
        and manifest["independent_definitions"] == INDEPENDENT_DEFS
        and manifest["rfl_equalities"] == EQUALITIES
        and manifest["full_typed_wrappers"] == WRAPPERS
        and manifest["all_declarations"] == ORDERED
        and manifest["expected_type_prints"] == ORDERED
        and manifest["expected_definition_body_prints"] == BODY_PRINTS
        and manifest["expected_axiom_closure_count"] == len(EXPECTED) == 60
        and set(manifest["allowed_axioms"]) == ALLOWED
        and set(manifest["axiom_contracts"]) == EXPECTED
        and all(set(value) == ALLOWED for value in manifest["axiom_contracts"].values())
        and entry_flags_valid and entry_text_hashes_valid
    )
    result = {
        "compiler_returncode": receipt["returncode"],
        "stdout_sha256": sha(stdout),
        "stdout_matches_command_receipt": sha(stdout) == receipt["stdout_sha256"],
        "command_receipt_sha256": sha(command), "manifest_sha256": sha(manifest_path),
        "manifest_consistent": manifest_consistent,
        "manifest_entry_text_hashes_valid": entry_text_hashes_valid,
        "expected_closure_count": len(EXPECTED), "actual_closure_count": len(closures),
        "missing_closures": sorted(EXPECTED - set(closures)),
        "unexpected_closures": sorted(set(closures) - EXPECTED),
        "duplicate_closures": duplicates, "unexpected_axioms": unexpected_axioms,
        "expected_type_print_count": 60, "expected_definition_body_print_count": 28,
        "missing_type_prints": missing_types,
        "missing_definition_body_prints": missing_bodies,
        "type_print_occurrences": type_counts, "definition_body_print_occurrences": body_counts,
        "closures": closures,
        "diagnostic_error_lines": [line for line in output.splitlines()
                                   if re.search(r"\berror(?:\(|:)", line)],
    }
    result["passed"] = (
        receipt["returncode"] == 0 and result["stdout_matches_command_receipt"]
        and manifest_consistent and set(closures) == EXPECTED
        and not duplicates and not unexpected_axioms and not missing_types
        and not missing_bodies and not result["diagnostic_error_lines"]
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdout", type=Path, required=True)
    parser.add_argument("--command", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = inspect(args.stdout, args.command)
    args.output.open("x").write(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in [
        "compiler_returncode", "manifest_consistent", "expected_closure_count",
        "actual_closure_count", "missing_closures", "unexpected_closures",
        "duplicate_closures", "unexpected_axioms", "missing_type_prints",
        "missing_definition_body_prints", "passed"]}, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

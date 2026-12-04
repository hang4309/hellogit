# Reproduce the published ROUND47 evidence

These commands assume a checkout of the published research commit and its
Lean4.36.0 dependencies. Use new output directories to preserve earlier
records: the verifier writes into the supplied directory. No network data or graph sweep
is involved in the named numerical control. The repository must retain pinned
commit9bc3a099ed1c1eeab9f0569287d603d32688cc92 for its original definitions.

```bash
python3 audit/narayanan01/round47/fresh_control/verify_round47.py --repo "$PWD" --output /tmp/narayanan-r47-control
lake build Narayanan01 Narayanan44RootWord Narayanan45RowRestoration Narayanan46RowRestoration Narayanan47MatchingExclusivity
lake env lean audit/narayanan01/round47/lean_axioms.lean
lake env lean audit/narayanan01/round47/fresh_lean/FreshTypesAndAxioms.lean
python3 audit/narayanan01/round47/run_local_validation.py /tmp/narayanan-r47-local
```

`fresh_control/REPORT.md`, `input.json`, and the gzip ledger were byte-identical
in root's actual archived-source replay. New process receipts can legitimately
differ in local paths. Compare mathematical artifacts and the code/input hashes,
not timestamps or path strings. `fresh_control/manifest.sha256.json` is the
original verifier inventory; its archive mapping explains compressed command
receipts, preserved warning-run source and pinned old manuscripts.

The implementer/fresh Lean inventories also identify local generated objects.
Those binaries are reproducible and deliberately not copied to Git. Their
archive maps point identical source copies to the one canonical module.
Execution logs preserve the successful commands and earlier API/path failures.
The fresh wrapper checks exact public predicates/types and uses the already
built research module when the displayed portable command is used.

The eventual round seal verifies published byte integrity and lossless archive
structure only. Neither a hash check nor the named finite control proves the
unbounded graph theorem. Read ROUND47 §§1–12 and its independent reviews for
that analytic argument; §14 fixes the exact local Lean boundary.

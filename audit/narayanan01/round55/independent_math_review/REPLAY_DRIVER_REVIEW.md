# Independent review of the R55 replay driver

**PASS for the stated replay function.** Reviewed and hash-checked
`audit/narayanan01/round55/reproduce_controls.py`, SHA256
`6680b575115cc45ede87b7456566e09feefd07af1eb5a4316118658a099b9a47`.

The driver pins eight inputs: the four independently authored checkers and
their four expected exact JSON files. It creates a new output directory
with `exist_ok=False`, creates a fresh fixture, and copies only Python
sources into it. It does not copy the frozen expected JSON into the
execution fixture. All eight input hashes are checked before the first
subprocess is started. A hash mismatch raises an error and cannot set the
receipt to passed.

Each checker is run as a subprocess using the current Python executable,
with the fresh fixture as cwd and its own fixture source path as argv.
The local checker imports resolve to the independently authored engine
copied into that fixture. The checked sources compute their results from
literal graph and symbolic data; they do not read a frozen result to
manufacture their output. Bytecode writing is disabled and the hash seed
is fixed. SymPy's required version is checked explicitly.

The semantic acceptance condition compares the **whole parsed output JSON**
to the whole parsed frozen expected JSON and independently compares the
whole parsed stdout JSON to the freshly produced JSON. It is not restricted
to a status flag or a few selected numbers. A nonzero process return code,
missing output, malformed JSON, mismatched result or mismatched stdout
fails the attempt. Stdout/stderr, command information and final receipt
are preserved. The receipt's passed flag is set only after all four cases.

The driver's actual acceptance test is semantic JSON equality, not byte
identity of result formatting. It records both result and expected hashes.
In the reported attempt01, all four result byte hashes are also equal to
their pinned expected hashes, so the parent's stronger observation about
that particular run is supported. This is not a stronger invariant that
the driver itself enforces for future formatting changes.

Independent readback of `control_replay/attempt01/receipt.json` and its
files confirmed: passed=true, four zero return codes, four full-JSON and
stdout comparisons true, actual stdout/stderr hashes matching their
records, fixture source hashes matching the pinned inputs, and the four
recorded result hashes matching their pinned expected hashes. The runner
hash is the exact reviewed hash above.

Scope: this was a static driver audit and evidence readback. The reviewer
had already independently executed the four underlying controls during
the mathematical review. No second full replay or wrong-hash negative
fixture was run here; the root requested release of the reviewer slot
after the completed review. The code path for a wrong hash was inspected
directly. No author checker, driver or frozen file was modified.

There is no blocking finding and no evidence of fabricated results or
reuse of expected JSON as computed output. This driver reproduces named
controls and symbolic identities; it does not prove the unbounded graph
theorem or perform Lean verification.

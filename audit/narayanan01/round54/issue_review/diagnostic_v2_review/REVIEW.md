# Independent evidence-only review: versioned R54 diagnostic correction

Decision: **APPROVE the exact diagnostic-v2 contract and runner for a new
independent verification attempt.** This approval is limited to preserving
the original mathematical checks while removing one unsupported diagnostic
option. It is not approval of an implementation, a successful Lean execution,
or a retrospective PASS for the failed first attempt.

## Hash-first inputs

| Input | SHA256 |
|---|---|
| Original frozen contract | `9b49796ed37577ff064b8e66aa47c4aaca7e4388e93176429fd5d2497df0be20` |
| Versioned diagnostic contract | `67156f8956d7df69a5eff738f6ec85f91ccca487ca1a7770ef24c0631c694457` |
| Original runner | `94f7cb814ce5dfc1b34c6f32fcbb8e7928992a3f791d40b0256727424964dad3` |
| Versioned diagnostic runner | `7aebd48df1cb0134023e54e0e6bcf46209db9aa88b3714ae3d94d11a70502771` |

All four supplied hashes were checked before reading. Their exact bytes,
the draft receipt, supplied diffs, and original failure evidence are copied
under `inputs/`. `hash_gate.json` records source paths, hashes and timestamps.
The original freeze receipt and all eight files named in its frozen inventory
still match their pre-implementation hashes. The production source was
hashed only, not inspected: it remains the supplied
`e2c9741e073f33cdcb0d6084d1f0d28bb717a87e82de5335f653944707a10790`.
All 169 files in the previously sealed reviewer package remain unchanged.

## Defect classification

**P2: verification-harness diagnostic compatibility defect.** The actual
first-attempt compiler output has exactly one reported error:

    FrozenContract.lean:307:0: error: Unknown option `pp.width`

The original source contains `set_option pp.width 120` at that location.
Its mathematical namespace ends at line 303. The option is therefore after
all mathematical declarations and affects requested printing only; it is
not a theorem, definition, binder, assumption, proof, axiom allowance, or
expected-declaration entry. This defect prevented successful process
completion on the pinned toolchain. It does not establish a mathematical
defect in the proposed contracts or authorize dropping any check.

The original attempt remains **FAIL**: its compiler return code is one,
its receipt says passed=false, and the original stdout/stderr are retained.
The reviewer invoked the unchanged frozen parser on that original failed
output. It correctly returned failure even though all 60 axiom closures,
all required type prints, and all 28 body prints were present, with no
missing/unexpected closures or nonstandard axioms. Complete printed data
does not override the nonzero compiler exit or diagnostic error.

## Exact preservation checks

The independently computed byte comparison proves that the new Lean file
is exactly the old file with the single byte string
`set_option pp.width 120\n` deleted once. No other byte differs. The full
14,235-byte prefix through the namespace end is identical, SHA256
`84c707017ccd56ff640e9b1d12bbba9bd4ba539f5779464e9a064141b310ec94`.
The independent diff is retained in `independent_contract.diff`.

The following complete inventories are identical in both versions and
agree with the unchanged expected-declarations manifest:

- 14 definition-body equality checks;
- 9 complete typed theorem wrappers;
- 60 type-print commands;
- 28 definition-body-print commands;
- 60 axiom-closure-print commands.

The manifest itself remains
`f83809e816093abbbb415bbaf31d36bd57ed2dc60e2592790717a1f592bf252d`,
and the original gate remains
`cc4b248e47c13591468a20c0506845f65a8c7a709c6370ee93dbecdf6b0adf92`.
No accepted axiom, complete signature, definition, or expected output
inventory was modified after implementation.

## Runner review

The new runner adds the diagnostic file's exact hash while retaining the
original frozen contract in the original hash inventory. Before execution
it requires the exact one-line deletion and its position after the original
mathematical namespace end. The compiled contract source changes to the
versioned diagnostic file; the artifact additionally saves the unchanged
original contract as `original_FrozenContract.lean`.

All pre-implementation freeze validation, compiler/version checks, nine
dependency pins, project-object isolation, and original frozen-artifact
copy/hash guards remain. The entire post-snapshot implementation validation,
seven-source compile loop, full original axiom/type/body gate, post-run
source-integrity checks, and seven-object success condition are byte-identical
to the old runner. Both Python files parse as Python source; neither runner
was executed by this reviewer.

The new receipt explicitly records that the diagnostic correction was
created after implementation and distinguishes the old frozen hash from
the actual compiled diagnostic hash. The old frozen file, runner, freeze
receipt, expected data, and failed attempt remain unchanged. This is a
versioned execution-diagnostic correction, not a rewritten historical freeze.

## Scope of approval

The fresh verifier may now run the exact approved versioned runner against
the supplied unchanged implementation hash and all seven source modules.
A successful result still requires the original complete gate and a zero
compiler exit, with its own new command receipts and raw outputs. No success
for that future attempt, production implementation review, remote CI result,
or graph-theorem formalization is claimed here. This reviewer did not edit
the correction files and performed no Lean compilation.

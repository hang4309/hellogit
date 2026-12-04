# R53 independent frozen-contract verification

**PASS.** Delivered `Narayanan53CoreC4.lean`, SHA256
`03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18`,
satisfies all nine independently frozen definition checks and all five
complete public theorem contracts. Six project modules were actually compiled
from source into a new empty project-object directory. The original frozen
wrapper compiled directly, with no adapter, statement change, or alteration of
any frozen artifact. The original 37-declaration axiom gate passed.

This is **independent local verification of the recorded source bytes**.
The execution base was `c46bdddfd922fe3d41bb88e7efead29a0cce4806`, which did
**not** contain the then-uncommitted R53 production module. This result is not
remote CI on that base commit. Any later publication and remote execution must
be attributed to its own exact commit and run.

No P0 or P1 contract-conformance defect was observed. Four P2 linter-only
warnings concern unused public hypothesis names; those specified binders remain
present, and the complete signatures are unchanged. The graph interpretation
and the arbitrary-size conjecture remain outside this verification's scope.

## 1. Independence, approval, and freeze order

The verifier first inspected inherited R50–R52 interfaces and existing evidence.
It did not read the new mathematical draft, the mathematical review reasoning,
or any R53 implementation while preparing the contract.

Root confirmed the independent reviewer's approval of the exact public
specification SHA256
`7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d`.
The verifier rehashed that file before reading it. It also verified the
approval report's supplied SHA256
`e6eb2cf022eb2b8432fb697a4d52b4785ac511c832041a5f0db6c1c867400e04`
without reading the report's contents.

The [freeze receipt](freeze_receipt.json) records
**2026-12-04T14:40:17.518968+00:00** and confirms that
`Narayanan53CoreC4.lean` did not exist at that point. The independently written
definitions import only mathlib. Their preparatory syntax compilation returned
zero with empty stdout and stderr before the freeze; it imported no production
project module. The complete wrappers were frozen without trying to compile a
nonexistent implementation.

The freeze includes the exact approved specification, nine independent
definitions, nine `rfl` equalities, five complete typed wrappers, explicit
37-declaration manifest, axiom checker, and transcription-check record. The
[transcription record](contract_transcription_check.json) verifies every complete
theorem signature against the approved public specification after only whitespace
and independent-namespace normalization. In particular, it retains all Nat/Real
distinctions, parameter ranges, four-group assignments, cardinalities, complete
complement partitions, and increment-support hypotheses.

The portable [driver](run_ci.py) was subsequently prepared and preflighted while
the verifier still had not read implementation code or used implementation
objects. The [driver receipt](runner_preread_receipt.json) fixes that order.

Root delivered the production source hash later. The verifier first checked the
exact source bytes and all frozen hashes, recorded the
[handoff receipt](implementation_handoff_receipt.json) at
**2026-12-04T14:47:46.171008+00:00**, and only then read the full source.
The implementer's reported attempt and compiled objects were not used to establish
this independent result.

## 2. Actual fresh execution

Exact invocation from the repository root:

```bash
python3 audit/narayanan01/round53/formal_contract/run_ci.py \
  --output audit/narayanan01/round53/formal_contract/verification_runs/attempt01 \
  --lean /workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean \
  --dependency-root /workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages \
  --expected-implementation-sha256 03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18
```

The execution ran from **14:48:16.886662 UTC to 14:48:40.366103 UTC** on
2026-12-04. The complete [receipt](verification_runs/attempt01/receipt.json)
contains the actual executable arguments, working directories, timestamps,
return codes, source and output hashes, dependency revisions, and `LEAN_PATH`.

| Actual command | Exit | Stdout bytes | Stderr bytes |
|---|---:|---:|---:|
| Lean `--version` | 0 | 106 | 0 |
| Lean `--print-prefix` | 0 | 60 | 0 |
| Fresh R50 source compilation | 0 | 0 | 0 |
| Fresh R51 source compilation | 0 | 0 | 0 |
| Fresh R52 source compilation | 0 | 0 | 0 |
| Fresh R53 production source compilation | 0 | 1,844 | 0 |
| Fresh independent-definition compilation | 0 | 0 | 0 |
| Fresh original frozen-contract compilation | 0 | 20,598 | 0 |
| Original frozen axiom gate | 0 | 321 | 0 |

The new object directory was initially empty. Exactly six expected project
`.olean` files were produced; their names and hashes were independently checked
against the execution receipt after completion. All fourteen source/metadata
snapshots were likewise rehashed. The driver refuses to overwrite an existing
attempt directory, and the complete raw outputs and command records remain in
`verification_runs/attempt01/`.

The actual compiler was Lean **4.36.0**, release commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. All nine external package Git
revisions matched the pinned manifest. Eight external package build directories
were available; `Cli` had no build directory and was not required by this import
closure. No project-named objects were present at those retained package roots.

`LEAN_PATH` consisted exactly of the new project-object directory followed by
the pinned external dependency caches and the actual Lean library. Neither the
current checkout nor the older cache checkout's project build directory was
retained. `LEAN_SRC_PATH` was removed. This is a fresh **project-source build**
with pinned dependency objects reused, not a complete rebuild of mathlib.

All production and independent source inputs, all frozen files, the original
target, the R50–R52 sources, manifest, and toolchain retained their required
hashes. Git HEAD was stable throughout the execution. The Lake target-registration
file was separately snapshotted and was not used to import project build objects.

## 3. Exact source and contract conformance

The [source review record](implementation_structure_review.json) confirms:

- Exactly nine public definition bodies match the approved specification after
  whitespace normalization. The nine kernel-checked `rfl` equalities independently
  establish definitional equality to the frozen definitions.
- All five full public theorem signatures match the approved specification,
  without stronger assumptions or shorter conclusions.
- The sole import is the unchanged `Narayanan52MixedProfiles` module. Three
  private helper lemmas support the proofs and are not counted as extra public
  R53 results.
- The full source contains no `sorry`, `admit`, new axiom, `native_decide`,
  `Lean.ofReduceBool`, custom elaborator, unsafe definition, or kernel-check
  bypass option outside comments and strings.

The checked contracts retain the following substantive distinctions:

### Original discrete qualification

`typeB_original_gate_nat` proves the complete equivalence
`1 ≤ typeBOriginalK x m d ↔ m - 2 ≤ d` for every real `x ≥ 28` and natural
`m ≥ 3`, `d`. Subtraction inside the original positive-part gate is over the
reals; the right-side threshold is the specified natural subtraction. The
larger complete normalizer is not substituted for original admission.

### One complete Type B column

`typeB_complete_column` keeps four pairwise-disjoint groups of two identities,
with all four literal normalizer assignments. It derives the exact normalized
short baseline and the short raw mass from per-slot weights and group
cardinalities. Neither is supplied as a final-load assumption.

Only group zero receives increments, each capped by twice its own actual
normalized edge weight. The theorem derives all nine specified consequences,
including the short bound `137/252`, one shared short normalization reserve of
at least `19/1008`, the total raw-mass bound, and the complete-column bound
`1 - 19/1008`. The qualified complement remains in the same column with arbitrary
nonnegative weights and heterogeneous complete normalizers at least one.

### Original long gate and unbounded parameter certificate

`one_core_long_original_gate` derives the specified lower bound for the literal
original positive-part expression from `ell ≥ x-1`, `m ≥ 3`, and `0 ≤ r ≤ 30`.
The geometric cross-count bound is an input to this arithmetic statement.

`one_core_parameter_certificate` establishes all twelve stated conclusions for
**every real `x ≥ 28`**, including the exact two-circle normalization, both
denominator signs, `actualLongK > 1`, the two rational identities, uniform margin
at least `8/85`, and complete bound at most `77/85 < 1`. Its type is not a finite
list of lengths or a test of the endpoint.

### Complete column with long repair

`one_core_complete_column` keeps the exact complement partition into two disjoint
four-direction short groups. It derives their normalized loads
`1/(3*m)` and `1/(3*m-r)`, their complete short sum and `14/45` upper bound,
and their short raw mass. Long weights and complete normalizers remain arbitrary
functions subject only to the stated raw-mass and pointwise lower bounds.

All increments are supported on the actual long subset. The theorem derives
the long normalized-load bound, the total increment estimate, one total raw
budget, and the complete repaired-column bound at most `77/85`, hence strictly
less than one. It supplies all eleven public conclusions and permits an empty
long subset. It does not assume the desired final load or assert a separate
per-long-edge raw-cap fit at the threshold.

The inherited Type A missing-slot theorem remains an R52 result. Compiling
R50–R52 as dependencies does not create additional new R53 public theorems.

## 4. Actual types, definition bodies, axiom closures, and warnings

| Checked declaration class | Count |
|---|---:|
| Public production definitions | 9 |
| Public production theorems | 5 |
| Independent definitions | 9 |
| Independent `rfl` equalities | 9 |
| Complete typed wrappers | 5 |
| **Total actual closures** | **37** |

The [actual compiler output](verification_runs/attempt01/06_contract.stdout.txt)
prints all **18 definition bodies**, all **37 declaration types**, and all
**37 axiom closures**. The frozen checker found no missing, unexpected, or
duplicate closure, no omitted type/body print, and no compiler error. A separate
post-execution parser and raw-output inspection recovered the same complete
inventory rather than relying only on the checker's summary.

The complete axiom union is exactly:

```text
Classical.choice
Quot.sound
propext
```

There is no `sorryAx`, evaluator-generated axiom, or additional project axiom
in any accepted closure. Private helper proof dependencies are included
transitively in these public closures.

The production compiler emits four unused-variable warnings: `hr0` in the long
gate and complete long-column theorem, and `hδ` in the two complete-column
theorems. Those four hypotheses are part of the approved public contract and
remain present. No implementation edit or contract change was made to silence
them. The frozen contract compilation emits no warning, and all stderr files
are empty.

## 5. Reproducible evidence hashes

| Artifact | SHA256 |
|---|---|
| Delivered production source | `03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18` |
| Pre-implementation freeze receipt | `31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43` |
| Original frozen wrapper | `88543fdd28ab86baf461b2a7295de2f34f60e50b8a2a201474ebbbc18c52e657` |
| Independent definitions | `9e5b31b6dd4c293b36a509a49eb6701284a40b4749a767980644932dcd7826d0` |
| Portable driver | `92ee1285a50558bb314fca18df75db42603c6d43ac93a0fe37b2105a35816abe` |
| Actual fresh execution receipt | `dae9d3f53b783065fb317202b7fee37d2934ea835661c0d040567f7c44139b18` |
| Actual frozen-contract compiler output | `cd6566df80ef3da71d2efcc57ef6795c5823e4bc8c903777effb92214470e34c` |
| Actual frozen axiom-gate result | `8404cd0439bb475376936066e7a167d12fae520c7825592fb422172a76aa557c` |
| Independent final verification summary | `1d5e3817faf580bdfaa410ec5fc2c40ecc0672348c60c09cf25285c2598a3af7` |

[verification_summary.json](verification_summary.json) records the independent
postchecks, every observed return code and output size, complete closure names,
warnings, hashes, isolation checks, unchanged inputs, and the absence of the
production module from the execution base commit. `VERIFICATION_SHA256SUMS.txt`
binds the text/source evidence without publishing compiled objects.

## 6. Precise scope and limits

The Lean kernel checked the newly specified finite-set, real-weight, and
universally quantified scalar arithmetic contracts. It did not encode or prove
the actual graph's I-operation legality, original graph qualification values,
triangle classification, core cross counts, pool reconstruction, selectors,
source identity, physical receiver completeness, or the analytical unbounded
source-union theorem. Those are distinct graph-to-contract obligations.

`Narayanan01.Conjecture` remains the unproved arbitrary-size simple-graph target
with directed Hamilton orderings counted separately from their reversals and
no closing edge. This finite-contract verdict does not prove that conjecture.

No production source, prior theorem, frozen contract, adapter, workflow, remote
object, issue, pull request, or Git commit was changed by this verifier. All
verification writes are confined to this formal-contract directory, using the
explicitly authorized portable driver.

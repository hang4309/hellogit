# R52 independent frozen-contract verification

**PASS.** The delivered `Narayanan52MixedProfiles.lean`, SHA256
`d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c`,
passed five fresh project-module compilations and the pre-frozen 57-closure
axiom gate. All eleven definition-equality checks and all twelve complete
typed wrappers compiled directly from the original frozen contract. No
adapter or statement change was needed.

This is a local source-verification result for the recorded file hashes.
The checkout base was `2992c94715d74d5e49a5c6c27bec47fa45407da3`; the new R52
module was not present in that base commit. Consequently this receipt must
not be described as remote CI on that checkpoint. A publication run must
bind its later exact commit separately.

## 1. Independence and freeze order

The verifier previously performed a read-only R51 contract/environment
intake. For R52 it received the public specification, prepared independent
definitions and complete type wrappers, and did not read implementation
code or reuse an implementation object before freezing them.

Root explicitly confirmed the independent mathematical reviewer's approval
of public-specification SHA256
`4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc`.
The [freeze receipt](freeze_receipt.json) records the seal at
**2026-12-04T13:27:48.851531+00:00**, before the implementation file existed.
Its SHA256 is
`2e92d46cd37073533125fd206138f47a410cc7a8735aa98fab0cc4ce4b580fd3`.

The frozen items are the exact approved specification, independently written
eleven definitions, eleven `rfl` checks plus twelve complete typed wrappers,
explicit declaration manifest, and public axiom checker. The manifest
contains 57 declarations. All frozen hashes still match after verification.

The definitions alone were syntax-compiled before the freeze, importing
only mathlib and no project implementation. That preparatory attempt
returned zero with empty stdout/stderr; its source snapshot and command
record are retained under [definitions_syntax/attempt01](definitions_syntax/attempt01/).

Only after root supplied the implementation's SHA256 did the verifier check
the delivered bytes and begin the full fresh build. The implementer's own
success report and objects were not used to establish this verdict.

## 2. Actual fresh execution

The portable [runner](../run_ci.py), explicitly authorized by root, has SHA256
`bd69302b3c14534acf15fbcdc3c8ae7c163cd240e396b2f9640165ef7eac8b55`.
The exact local invocation was:

```bash
python3 audit/narayanan01/round52/run_ci.py \
  --output audit/narayanan01/round52/formal_contract/verification_runs/attempt01 \
  --lean /workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean \
  --dependency-root /workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages \
  --expected-implementation-sha256 d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c
```

The runner created a new empty `objects/` and byte-checked source snapshots.
It checked the sealed freeze-receipt hash, all ten live/frozen/baseline
content hashes, Lean 4.36.0, and all nine dependency Git revisions against
the current manifest. It constructed `LEAN_PATH` from the new object
directory, external dependency caches, and the compiler's own library.
It retained no inherited `LEAN_PATH` entry and neither checkout's project
build objects.

| Actual command | Exit code | Compiler stdout | Stderr |
|---|---:|---:|---:|
| Lean `--version` | 0 | 106 bytes | 0 bytes |
| Lean `--print-prefix` | 0 | 60 bytes | 0 bytes |
| Fresh `Narayanan50CoupledRestoration` compilation | 0 | 0 bytes | 0 bytes |
| Fresh `Narayanan51ShiftedRoot` compilation | 0 | 0 bytes | 0 bytes |
| Fresh `Narayanan52MixedProfiles` compilation | 0 | 0 bytes | 0 bytes |
| Fresh independent definitions compilation | 0 | 0 bytes | 0 bytes |
| Fresh original frozen contract compilation | 0 | 26405 bytes | 0 bytes |
| Frozen public axiom gate | 0 | 321 bytes | 0 bytes |

The unchanged R50 and R51 input hashes are respectively
`33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19`
and `c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d`.
Exactly the five expected new project `.olean` objects were produced. All
original source bytes stayed unchanged during the run. Dependency caches
were reused at their pinned revisions; this was not a rebuild of all mathlib.

The complete [execution receipt](verification_runs/attempt01/receipt.json)
contains the actual commands, timestamps, source hashes, snapshots, retained
paths, return codes and output hashes. The verifier independently rehashed
each stdout/stderr file against its command receipt after completion.

## 3. Exact declarations and actual axiom closure inventory

| Group | Count |
|---|---:|
| Public implementation definitions | 11 |
| Public implementation theorems | 12 |
| Independently written definitions | 11 |
| Independent `rfl` definition equalities | 11 |
| Full typed theorem wrappers | 12 |
| **Actual checked closures** | **57** |

The actual [compiler output](verification_runs/attempt01/05_contract.stdout.txt)
prints all 22 public/independent definition bodies, all 57 declaration types,
and all 57 axiom closures. The frozen checker reports no missing, unexpected
or duplicate closure, no missing type/body print, and no diagnostic error.
A separate read of the raw closure output recovered exactly the same
inventory. The entire axiom union is:

```text
Classical.choice
Quot.sound
propext
```

No `sorryAx`, `Lean.ofReduceBool`, or extra axiom appears. Direct source
inspection after handoff verification found one import of the unchanged
R51 module, the eleven specified definitions and twelve standard tactic
proofs; it found no new axiom, evaluator-generated proof, custom elaborator,
or kernel-check bypass option. The runner's scan also found no prohibited
token outside comments/strings.

The exact wrappers preserve the material distinctions in the approved
specification:

- `selective_normalization_repair` requires the stronger `k` bound only on
  `C`. Directions in the same qualified column outside `C` retain the
  original `W≥1` premise and zero increment.
- `shared_missing_slot_repair` has one finite invalid-slot set `Z`; its
  complete-column conclusion is derived from finite cardinalities and
  pointwise weights rather than supplied as an assumption.
- `two_circle_complete_repair` uses exactly eight unchanged short
  directions, their exact weights and complete normalizers, a raw long-mass
  bound, and individual long normalizer bounds. It derives the short load,
  long-load bound and complete repaired-column bound for every real `x≥30`.
- For `30≤x<38`, the complete two-circle theorem makes no claim that every
  repaired long edge is individually below its raw weight. The separate
  per-long-edge parameter certificate retains the `x≥38` threshold.

## 4. Verification hashes and evidence preservation

| Record | SHA256 |
|---|---|
| Fresh execution receipt | `42fdad9639e92680e03a710133ff3ac8f3f5c706bf64ae8c0ea7157e79bea89a` |
| Actual frozen-contract compiler output | `b8d058c46713ad09a54f9a9c41bdcf90eb8d619fa4bc97eb56d8906f9b7d3e78` |
| Frozen axiom-gate result | `1fc1fd3ca154a2abb09c006f82f8810fd1efff8d7ab92f5344ed019990bc57fc` |
| Independent definitions | `2713b320e2e1b4cb01674fca21733e8e381466173c6baf3998e225ce5fdf2874` |
| Original frozen wrapper | `28b481c3fc68e2bc60684723572a414f623674c114c860d5b4750c97c04fdf3b` |

[verification_summary.json](verification_summary.json) records the final
checks and confirms that the implementation was not yet in the base commit.
The verifier needed one full verification attempt and no adapter. Its
preparatory definition syntax attempt, runner preflight, source snapshots,
raw outputs and command receipts remain separately retained. The runner
uses `exist_ok=False` for a requested output directory so subsequent
attempts cannot overwrite this record. The implementer's historical
attempts are separate evidence and were not substituted for this run.

## 5. Scope of the verdict

The kernel checked finite real-weight ledger statements and universally
quantified real-arithmetic parameter certificates, including the complete
two-circle arithmetic result from `x=30`. The statements do not encode the
graph, legal I operations, original `K` classification, source identity,
physical-column completeness, the analytical source-union theorem, or
`Narayanan01.Conjecture`. Those interpretation and completeness obligations
retain the boundary stated in the approved public specification.

No production Lean implementation, workflow, Lake target, prior evidence,
commit or push was performed by this verifier. Root separately authorized
the one new portable runner file; all remaining verifier writes are in
this frozen-contract/evidence directory.

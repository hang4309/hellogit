# R50 fresh Lean verification

## Verdict

**The delivered source satisfies all four independently frozen public contracts and all four exact definition checks.** The source compiled in a fresh project directory with no initial project objects. A separate wrapper with the same frozen declarations compiled after a proof-only repair to the verifier's adapter tactics. No implementation defect, strengthened mathematical assumption, weakened conclusion, new axiom, `sorry`, or `admit` was found.

The original frozen wrapper did **not** compile on its first attempt. That failure is preserved and must not be described as a successful frozen-byte build. The successful wrapper preserves every original theorem signature and every exact-definition check byte-for-byte; only three proof bodies were changed to construct conjunctions and translate complement-of-union membership explicitly. This is successful independent verification of the frozen mathematical contracts, with a documented adapter repair after implementation exposure.

## Independence and exact bytes

The verifier read only the approved public specification before authoring and freezing the wrapper. No reviewer files, reviewer probes, root manuscript, implementer logs, hidden materials, or other analysis were read. The implementation was first read only after the parent supplied its delivered source hash.

| Artifact | SHA256 |
| --- | --- |
| Approved public specification | `01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6` |
| Delivered and unchanged implementation | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| Wrapper frozen before implementation exposure | `8e06c65c1f742a169bb0d3bb13dc8de08aa92a9d7b3e12e2ce18a4e8f5070239` |
| Passing wrapper after proof-only repair | `3f757987bec0ff954cc95b9586de8d4cdd93bc79df95cad3a8a8d86ee49ccc63` |

The wrapper was frozen at `2026-12-04T09:45:20.081414+00:00`. The delivered source was first hashed and read at `2026-12-04T09:46:37+00:00`. Final hashes of the public specification, repository source, original wrapper, passing wrapper, and their fresh build copies all matched these values.

`010_proof_only_adapter_repair.json` records a byte comparison and SHA256 for each theorem signature. It also records that the independent definitions and all `rfl` examples are unchanged.

## Build isolation and exact commands

Lean executable:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean
```

Observed version:

```text
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

Fresh project directory:

```text
/workspace/scratch/99666618df81/fresh_lean_verifier/build_20261204T094637274082Z
```

The directory was created empty. Its initial directory listing was `[]`, and its initial project-object count was zero. The delivered `.lean` source and frozen wrapper were then copied into it and checked against the pinned hashes.

`LEAN_PATH` contained only this fresh project directory and dependency-object directories matching:

```text
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages/*/.lake/build/lib/lean
```

No repository project-object directory was present. `LEAN_SRC_PATH` was removed. The source imports only four Mathlib modules. The exact expanded path, working directory, executable, arguments, environment overrides, timestamps, exit codes, full stdout, and full stderr are recorded in the numbered JSON logs.

| Attempt | Command arguments after the executable | Exit | Result |
| --- | --- | --- | --- |
| 008 | `-o Narayanan50CoupledRestoration.olean Narayanan50CoupledRestoration.lean` | 0 | Delivered source compiled without diagnostics. |
| 009 | `-o FreshR50PublicSpecWrapper.olean FreshR50PublicSpecWrapper.lean` | 1 | Preserved failure of generic adapter automation. |
| 011 | `-o FreshR50PublicSpecWrapperProofRepair.olean FreshR50PublicSpecWrapperProofRepair.lean` | 0 | All exact definition checks and frozen mathematical contracts passed. |

The successful wrapper emitted two harmless linter warnings about an unused fallback tactic in the already successful withdrawal wrapper. It emitted no errors. The implementation itself emitted no warnings or errors.

## Contract-by-contract findings

### Exact proportional withdrawal

The implementation's definition is definitionally equal to the independently written formula

```lean
if H = 0 then 0 else max 0 (H + h - 1) / H
```

The wrapper assumes only `0 ≤ H`, `H ≤ 1`, `0 ≤ h`, and `h ≤ 1`. It obtains all five public conclusions, including the exact removed mass and both bounds on the augmented load. In particular, no `H > 0` or `H ≠ 0` hypothesis was added. Inspection of the delivered proof confirms a separate `H = 0` branch.

### One complete finite row

The loss is the finite sum over the physical set `P`, and the uniform increment divides that one loss by the real cast of `A.card`. The updated row is definitionally equal to the specified subtraction and addition formula.

The wrapper includes disjointness, positive exit cardinality, global nonnegativity of `f`, and both coefficient bounds on `P`. It derives all seven conclusions, including the complete ambient sum over `T`, with no uniform-weight assumption, equal-cardinality assumption, or conservation premise.

The implementation bundles the two coefficient inequalities into a conjunction and states the outside case using two nonmembership premises. The passing adapter constructs the conjunction from the separately frozen hypotheses and derives each nonmembership fact from nonmembership in `P ∪ A`. No extra mathematical fact is introduced by this conversion.

### Two pools and one common exit set

The wrapper has no ambient `Fintype T` requirement. It includes both disjointness assumptions, each required cardinality equality, positive exit cardinality, all five scalar bounds, uniform weights on the actual union, and both coefficient ranges on each pool. It derives nonnegative increment and the exact public upper bound `(a + b) * c`.

The delivered proof uses `Finset.sum_union` under `Disjoint P1 P2` to sum each physical pool once. It bounds each pool by its own pointwise coefficient cap, adds those bounds, and divides by the single common exit cardinality. The combined-loss inequality is proved internally and is not an input premise.

### Four exits and coefficient three halves

The wrapper includes all three pairwise disjointness hypotheses, all three cardinalities equal to four, nonnegative `c`, uniform weights on the union, and the two explicit coefficient ranges capped by `1` and `1 / 2`. It derives the specified nonnegative increment and upper bound `3 * c / 2`.

The implementation invokes the preceding two-pool theorem with caps `1` and `1 / 2`, then proves the scalar identity. It assumes no graph inverse count, graph exit existence, or graph capacity bound.

## Axiom and source checks

`printed_declarations_full.txt` contains the complete Lean output with `pp.all true`: the four implementation definitions, all four public theorem types, all four independently frozen wrapper types, and the eight transitive theorem axiom closures. `axiom_closures.txt` contains the closures separately.

Each of the eight theorem declarations has exactly the following closure, with the printed universe parameters:

```text
[propext, Classical.choice.{u}, Quot.sound.{u}]
```

No successful theorem closure contains `sorryAx` or a new project axiom. A source-token scan for `sorry`, `admit`, `axiom`, `opaque`, `unsafe`, `constant`, `run_elab`, `run_tac`, `elab`, and `macro` returned no matches; `rg` therefore exited 1, which is its ordinary no-match result.

The failed initial wrapper compilation printed recovery declarations containing `sorryAx`; those declarations belong only to the rejected exit-1 attempt. They are not accepted proof evidence. The successful wrapper output contains no `sorryAx`.

An auxiliary log parser initially expected each axiom closure on one line and exited 1 when Lean wrapped a closure across lines. That reporting failure is preserved in `014_postprocessor_format_failure.json`; the multiline parser then completed successfully in `015_multiline_postprocessor.json`. It made no Lean source or theorem changes.

## Scope and limits

This verification establishes the specified finite algebraic interface for the delivered source bytes. It is a local independent build, not remote CI. It does not establish graph geometry, complete physical loads, legal exit existence, inverse-count reconstruction, selector obligations, missing-slot cardinality, or the main permanent inequality.

The verifier did not edit the implementation, commit, push, or read the old R44–R49 files. Global preservation of those older files must be checked by the parent workflow; this fresh verifier makes no claim about unread repository files.

All verifier output is confined to this audit directory and the verifier's scratch directory. `verification_result.json` provides the machine-readable verdict. Numbered records preserve the actual attempts rather than replacing failed results.

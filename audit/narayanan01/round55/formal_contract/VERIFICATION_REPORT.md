# R55 independent formal verification

## Verdict

**PASS for the complete approved finite-set and real-parameter Lean contract.**
The independent run compiled all **eight** project source snapshots into a
new, initially empty object directory. All eight compiler invocations exited
zero. The frozen acceptance contract compiled unchanged and verified all
**19 whole-definition `rfl` equalities**, **nine complete theorem function
types**, **75 actual type prints**, **38 definition-body prints**, and
**75 transitive axiom closures**. No P0 or P1 discrepancy was observed in
these formal obligations.

This is a **local verification of exact working-tree source bytes**. It is not
a claim that the new R55 source already belonged to the HEAD named below, nor
a claim that a remote CI job ran. Publication and remote-CI attribution require
their separate evidence.

## Approved bytes and role separation

| Artifact | SHA256 |
| --- | --- |
| Mathematically approved `PUBLIC_SPEC.md` | `7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0` |
| Preimplementation `freeze_receipt.json` | `5c45ef4d6f2cbf303ed5b2cb4186aed345d366ac1652507898e735b1b9245a73` |
| Preimplementation `FROZEN_SHA256SUMS.txt` | `be3021dc86e076b230a934d44421033769a25da33799f27115eb6f0543f6749a` |
| `IndependentDefinitions.lean` | `588a2a6438cf7fbae529ea3ee03491dbeb17b6428eedeac94f6071151efaa2c3` |
| `FrozenContract.lean` | `11d8bab8cc06587fea592e2cb64351b5ae3b3501f68d76e4336e77269a125794` |
| Frozen `run_verification.py` | `fef424c4f454fe70afdcd2da4a7c9997c9cc3df0039f1e6663ae127e47e35509` |
| Delivered `Narayanan55TwoShort.lean` | `7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe` |

The verifier began in a fresh task context, separately from the mathematical
reviewer and the production implementer, and applied the
`adversarial-spec-verification` protocol. It did not write, repair, or edit
the production Lean file. The verifier independently restated all twelve new
definitions and seven inherited definitions. All twelve new definition texts
also matched the approved public definition texts exactly.

An initial public-spec handoff contained an editorial count of eight reused
definitions where the list actually named seven. The drafter corrected that
count before approval and final freezing. Both received versions are retained;
the Lean blocks are unchanged. The verifier did not modify the public spec.

Before final freezing, the actual new module and every other root-level
`Narayanan55*.lean` file were absent. Independent definitions, all nine expected
types, the seven inherited `rfl` checks, and diagnostic print syntax were
compiled successfully in the preparation attempt. The final contract, checker,
runner, source hashes, and declaration inventory were then sealed. Only after
that freeze was the implementation commissioned and delivered. The delivery
hash and original contract seal were verified before reading the production
source; see `handoffs/implementation01/`.

## What the complete contract checked

The nineteen `rfl` checks compare entire definition constants, including their
full function types and bodies. They cover:

- Twelve new definitions: `Phi`, `oneCoreOriginalK`, `oneCoreW`,
  `twoCoreOriginalK`, `longOriginalK`, `longK`, `longAlpha`, `longRawMass`,
  `shortMassBound`, `completeBound`, `completeCeiling`, and `qualified`.
- Seven inherited definitions: `withdrawalFraction`, `normalizedLoad`,
  `addedLoad`, `rawMass`, `missingSlack`, `gateSlack`, and `normalSlack`.

Each theorem wrapper uses the **unapplied original theorem constant at its
entire independently fixed Pi type**. It cannot replace the specified theorem
with a conveniently true conjunct, add a final-bound hypothesis, or apply an
adapter to derive a weaker corollary. The full source signatures and their
hashes are preserved in `expected_declarations.json`.

| Full theorem contract | Required result retained in the checked type |
| --- | --- |
| `parameter_certificate` | Exact Phi identity and bounds, raw-mass identity, positivity in all three regimes, all three uniform ceilings strictly below one, and the two stated strict long-K inequalities |
| `one_core_gate_and_normalization` | Literal original K equals W, the exact integer qualification equivalence, and the exact normalized-weight formula |
| `two_core_original_exclusion` | Original two-core K is strictly below one under the actual stated count hypotheses |
| `shared_pool_loss` | Nonnegativity and the shared loss bound over the actual disjoint pool partition |
| `two_circle_counted_missing_repair` | The full residual identity, added load bounded by actual missing slack, and the complete column bound for both physical short-circle accounts |
| `actual_long_gate_lower` | The actual original long-K lower bound and the stated qualification guarantee in the nonzero branches |
| `one_core_short_baseline` | The original gate equivalence, nonnegative complete short baseline, and its one-half bound |
| `complete_long_column` | The complete residual identity, nonnegative combined short slack, payment of added load, the exact branch bound, its uniform ceiling, and strict ceiling below one |
| `double_channel_positive` | Strict actual withdrawal and all six stated positivity/upper-bound conclusions for the second channel |

All subtractions and cast locations in these types and definitions remain as
specified. Original qualification, the actual finite sets, full normalizers,
both physical short-circle accounts, and every conjunction are present.

## Actual execution and source attribution

The independent run was `verification_runs/attempt01/`, from
**2026-12-04 18:07:31 UTC to 18:08:08 UTC**. Its retained invocation was:

```sh
python audit/narayanan01/round55/formal_contract/run_verification.py \
  --output audit/narayanan01/round55/formal_contract/verification_runs/attempt01 \
  --lean /workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean \
  --dependency-root /workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages \
  --expected-implementation-sha256 7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe
```

The actual compiler reported Lean **4.36.0**, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, with binary SHA256
`db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00`.

All of R50, R51, R52, R53, R54, R55, `IndependentDefinitions`, and
`FrozenContract` were compiled from saved source snapshots. The project object
directory was empty initially and contained exactly their eight newly generated
`.olean` files afterward. Inherited `LEAN_PATH` and `LEAN_SRC_PATH` were
discarded. Existing project build directories and preparation objects were
excluded. The run used the existing external package caches and actual Lean
core library; it did not rebuild or independently certify every mathlib cache
object. All **nine** package HEAD revisions were checked against the pinned
manifest and matched, including the Cli source revision even though Cli had no
retained build directory. No project objects were found in the retained package
cache locations or core library.

HEAD before and after execution was exactly:

`4fe7f12de664dc15ae1422a310712b347c5bb684`.

The R50--R54 source snapshots match their blobs at that HEAD. R55,
`IndependentDefinitions`, and `FrozenContract` were not yet present in that
HEAD. The corresponding `git show HEAD:...` probes therefore exited 128; those
expected absence observations are retained as raw output and do not signify a
Lean compilation failure. The run's proof attribution is to the recorded
working-tree hashes for those three files. Every compiled source and every
frozen input remained byte-identical throughout execution.

The lakefile at execution was also snapshotted. Direct Lean compilation did not
read the lakefile to choose targets. Any later target registration or workflow
change requires its own source/commit attribution.

## Axiom and source audit

All **75 of 75** required axiom closures were printed, with no missing,
unexpected, or duplicate declaration. Every closure uses only:

- `propext`;
- `Classical.choice`;
- `Quot.sound`.

All **75** actual types and **38** full definition bodies were present exactly
once in the captured contract output. The checker found no unexpected axiom,
missing print, diagnostic error, or inconsistent declaration inventory.

The 614-line implementation imports only `Narayanan54SharedCoreC4`. Its source
contains the twelve required public definitions, nine required public theorems,
and five private proof lemmas. The static supplemental review found no `sorry`,
`admit`, custom `axiom`, `native_decide`, `unsafe`, `sorryAx`, `ofReduceBool`,
custom elaborator, initialization command, external implementation attribute,
or altered diagnostic option. These token observations supplement the actual
kernel compilation and transitive axiom closures; they are not a substitute
for them. See `implementation_structure_review.json`.

Before freezing, seven verifier-authored synthetic diagnostic controls checked
that the print checker accepts a complete standard inventory and rejects a
missing axiom closure, a nonstandard axiom, duplicate closure, missing type,
failed compiler, or missing definition body. They are documented as ordinary
checker controls, not a blind holdout or an independent success rate.

## Evidence and limits

The main execution receipt SHA256 is
`66106c03d23e0426ba9ddddb6bdd27df665b560505a65a3c7994807f5d2da424`.
The axiom-audit receipt SHA256 is
`230eee388704ba2fa4a9565dc8f3408a1abbd0fc297713b13714146cab731046`.
The run retains real command arguments, working directories, Lean search paths,
stdout, stderr, source snapshots, source/HEAD comparisons, compiler outputs,
dependency revisions, and all observed axiom closures. No verification attempt
failed, and no frozen contract or production source was patched after a failed
check. Earlier preparation artifacts and the initial document-manifest
invocation mistake remain retained in their separate directories.

Publication requires the source, receipts, and text logs. Compiled `objects/`
and bytecode caches are reproducible working files and are deliberately excluded
from the verification seal; no binary object is required to replay the check.

**The graph, induced supports, actual graph operations, source classification,
canonical choices, and arbitrary-graph conjecture are not encoded or proved by
this Lean module.** Their reviewed analytic arguments and finite controls are
separate evidence. In particular, this formal pass neither closes the main
conjecture nor transfers a pool-specific exclusion to an arbitrary receiver.
The issue 28 typography repair also has its own independent report; it makes no
new mathematical claim.

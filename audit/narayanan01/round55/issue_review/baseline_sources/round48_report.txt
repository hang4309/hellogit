# R48 matching conflicts — implementer handoff

This is an IMPLEMENTER record, not an independent review verdict. The
exact public specification was approved by the independent reviewer
before any Lean implementation was written. The frozen specification is
`r48_matching_public_spec.md`, SHA256
`f3be3774ef637fea91bd63d6747cb99ad81a67cd7b56f5c6fd5bd165e16cdc46`.

## Frozen source and public scope

Source: `/workspace/scratch/b2c15bdc70ea/Narayanan48MatchingConflicts.lean`.
SHA256: `694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc`.
Namespace: `Narayanan48MatchingConflicts`.

The module imports the unchanged `Narayanan47MatchingExclusivity` and
reuses only its general shared-edge theorem in the two generic proofs.
The actual repository dependency source SHA256 remains
`968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.

There are exactly SIX public theorem declarations:

1. `generic_active_type_unique`.
2. `generic_repair_type_unique`.
3. `six_row_conflict`.
4. `six_repair_conflict`.
5. `six_active_type_unique`.
6. `six_repair_type_unique`.

The generic theorem uses arbitrary type index I, arbitrary vertex type V
with decidable equality, finite edge sets, an actual finite matching M,
and Q disjoint from M.biUnion id. Active means root in Q AND the FULL
deletion-edge family D contained in M. Its sufficient obstruction is a
root lying in the other's D endpoints, or two required distinct edges
with an actual shared vertex. Receiving uniqueness is restricted to
the same physical root v and has its OWN independent matching-N premise.

The concrete root/borrow/retain table is exactly the approved U6,U10,V6,
V9,T8,T9 table. The implementation proves all six-type obstructions
from the injective Fin11 embedding. It constructs three actual pair
conflicts (45 versus57, 9-10 versus79, 6-10 versus0-10), transports
their endpoint witnesses and distinctness by injectivity, and checks
the finite type cases. The U6/V6 versus T8 proof therefore uses the
FULL D and the conflicting borrowed pairs, as required. No caller
assumption of six-type incompatibility, exclusive capacity, or uniqueness
is present. Finite case analysis is limited to the six declared kinds
and finite numeric label membership; no graph-order enumeration is used.

The receiving signature is explicitly necessary only. Graph geometry,
the original selector, I-edge legality and counts, all-pool avoidance,
K/W, normalization, row restoration, missing slots, common column
capacity and common flow remain outside this module. The permanent
conjecture is not asserted. Old row-restoration modules are unchanged.

## Actual execution

The runner `run_compile.py` preserves each source snapshot and every
actual command, working directory, complete LEAN_PATH, timestamps,
exit code and full stdout/stderr. It invokes the real Lean 4.36.0
binary, obtains the repository's dependency path with a real Lake
command, compiles a fresh scratch object, and imports that object in
the separate `ImplementationCheck.lean` checker.

- `attempt1/`: every command returned exit 0, including compilation
  and checker import. The compiler reported two unused-proof-interface
  warnings: a section instance in a private symmetry lemma and an
  unused simp argument. This source and all logs are preserved.
- `attempt2/`: only those two unused items were removed. Version,
  dependency-path command, scratch-object compilation and checker
  import ALL returned exit 0. Compile stdout and stderr are both
  empty; checker stderr is empty. This is the frozen source named above.

No failed command occurred in this implementation sequence; the earlier
warning-bearing successful run is retained instead of being hidden.

The actual checker prints generic and concrete definitions, all six
public theorem types, and the axiom closure of all six theorems. Every
closure reports only `[propext, Classical.choice, Quot.sound]`. The
full output is `attempt2/check_axioms.stdout.txt`; the exact successful
commands and return values are `attempt2/execution.json`. No sorry,
admit, custom axiom, native-decide axiom, or simulated output is used.

This implementer did not run research-branch CI and did not alter any
repository file, Lake target, workflow, Git state, remote, or issue.
Parent owns copying the new source, adding the new target/workflow,
publication and actual research-branch CI. A fresh verifier must still
review and independently compile the frozen source; this handoff does
not certify independent review.

## Manifest

`SHA256SUMS` binds the frozen public specification, final source and
every evidence file in this directory other than the manifest itself.
The scratch generated object is included so the actually imported
object is identified. Publishing that binary is unnecessary. The
runner and complete attempt records are retained for reproducibility.

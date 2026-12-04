# R51 resumed: independent baseline formal-contract audit

Audit status: **BASELINE PASSED; NEW R51 IMPLEMENTATION NOT YET RECEIVED**.

This report was produced by the independent formal verifier in the resumed
session, using the current repository at commit
`fdd33b81fcf151e9174118bbe93706e3501a25a8`. No old PASS receipt was counted as
an executed result. The stopped checkout was read only; its R51 source was
neither copied into this checkout nor compiled in this audit.

## 1. What actually ran

The verifier copied the eight current research module sources, the lakefile,
the dependency manifest and the toolchain pin into `baseline_sources/`.
The initially empty `baseline_objects/` directory was the only search path
containing project objects. All eight project objects were freshly built:

| Source module | This session's compile exit code |
|---|---:|
| `Narayanan01` | 0 |
| `Narayanan44RootWord` | 0 |
| `Narayanan45RowRestoration` | 0 |
| `Narayanan46RowRestoration` | 0 |
| `Narayanan47MatchingExclusivity` | 0 |
| `Narayanan48MatchingConflicts` | 0 |
| `Narayanan49MissingSlotUnion` | 0 |
| `Narayanan50CoupledRestoration` | 0 |

All eight compilations had empty stdout and stderr. This is a local
compilation result for those eight modules, not a new `Main` build or remote
CI result. Sources and protected project configuration still matched their
precompilation hashes after execution.

The verifier's first contract/axiom audit returned **1**. Its declaration
name scan mistakenly treated the English comment `theorem or an axiom` in
`Narayanan01.lean` as a declaration named `Narayanan01.or`. The original
wrapper, stdout, stderr and command receipt remain intact. The error did not
come from any project theorem or from the independent exact contract
examples. `BaselineContractAuditCorrected.lean` removes those two invalid
print/check commands and additionally prints the R49 definitions and the
nine relevant definition axiom closures. Its actual execution returned
**0**, with empty stderr.

The corrected audit contains:

- Five independent definitional equality examples: the fixed conjecture and
  all four R50 definitions.
- Four independently stated examples requiring all R50 theorem conclusions
  under precisely the public finite algebraic hypotheses.
- Exact type output for all 44 public theorems in the eight modules.
- Axiom output for those 44 theorems and nine definitions; all 53 expected
  outputs were found, with no extra or missing closure.

The only axiom names appearing are `propext`, `Classical.choice`, and
`Quot.sound`; some declarations use a subset. No `sorryAx`, native decision
axiom, or additional axiom appears in any inspected closure. This statement
is based on the successful fresh audit output, not the earlier failed run.

Evidence files:

- `run_baseline.py`: source freeze, environment binding and eight compiles.
- `baseline_receipt.json`: original complete receipt, retaining its
  `all_commands_succeeded: false` because the initial wrapper failed.
- `baseline_logs/09_baseline_contract_and_axioms.*`: preserved failure.
- `run_corrected_contract.py`: correction and separately recorded rerun.
- `corrected_contract_receipt.json`: successful exact-contract/axiom audit.
- `baseline_logs/10_corrected_contract_and_axioms.stdout.txt`: fresh printed
  definitions, theorem types and axiom closures.

The initial failure was not overwritten or relabelled PASS.

## 2. Exact original target and what has been proved

`Narayanan01.Conjecture` is a **definition of a proposition**, with exact
content

```lean
∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
  hamiltonCount G ≤ (loopedAdjacency G).permanent
```

It is not declared as a theorem or an axiom. `hamiltonCount` counts vertex
permutations with each consecutive pair adjacent, with no wraparound edge.
Reversal is counted separately. `loopedAdjacency G i j` is 1 exactly when
`i = j ∨ G.Adj i j`, and 0 otherwise. The file proves its equality with
`1 + G.adjMatrix ℕ`, its symmetry, the 0/1 indicator interpretation, the
permanent/finite-legal-permutation count identity, and equivalence of the
counting and 0/1-weight formulations of the same open obligation.

The graph inequality is proved only for the one-vertex case in this file.
There is no arbitrary-size proof in the audited declarations. The 0/1
weight equivalence is not a theorem about arbitrary real weighted matrices.

## 3. R49: missing-direction finite-set contract

`Narayanan49MissingSlotUnion` imports `Narayanan44RootWord`, not a graph
traffic construction. Its `zeroWitnessDirections z` is exactly

```lean
({z + 1, z - 2} : Finset (ZMod n)) ×ˢ Finset.univ
```

with direction type `Fin 2`. For an actual zero of the supplied Boolean
word, the witness set is included in that word's unavailable directions.
For `n ≥ 4`, the two modular starts are proved distinct, so the witness
cardinality is four. The statement does not assume distinctness as an
extra input.

`two_blocks_shared_zero_budget` takes an arbitrary finite claim set whose
starts lie in `{z-1,z}`, a nonnegative weight `w`, and per-claim bounds
`0 ≤ delta ≤ w`. It proves that at most four claims occur and that their
mass is bounded first by this one four-slot witness and then by the full
unavailable-direction set. The word zero, the allowed claim starts and
the per-claim mass bounds are explicit premises.

`clusterSlots blocks witnesses c` is the finite union of all witness sets
belonging to the blocks of a cluster. `cluster_union_budget` proves a
global finite union bound under all of the following supplied premises:

- Different clusters have disjoint block sets.
- Different clusters have disjoint *unions* of witness slots.
- Each individual witness set lies in the supplied missing-slot set.
- Each block mass is nonnegative and at most `cap b * w`, with `w ≥ 0`.
- Each cluster's sum of block caps is at most its one witness-union
  cardinality.

Individual witnesses inside the same cluster may overlap; their union
counts overlap once. Nonnegativity of every `cap` is also present as a
redundant explicit input. None of the required block partition,
cross-cluster disjointness, local cardinality budget, word-to-graph
interpretation, or physical inverse identification is constructed from an
arbitrary graph by this theorem.

The generic slot type `S` and block type `B` must be instantiated faithfully
by a graph application. Finite sets prevent duplicates within the chosen
identity type; the theorem itself has no graph map proving those identities
are physical graph targets. R49 proves a sufficient finite accounting
lemma, not common-flow existence or the permanent inequality.

## 4. R50: exact scalar withdrawal and complete finite-row conservation

The definitions are fixed as follows:

```text
rho(H,h) = if H = 0 then 0 else max(0,H+h-1)/H
totalLoss(P,f,rho) = sum[t in P] rho(t)*f(t)
uniformIncrement(P,A,f,rho) = totalLoss(P,f,rho)/card(A)
updatedRow(t) = f(t) - 1_P(t)*rho(t)*f(t)
                       + 1_A(t)*uniformIncrement(P,A,f,rho)
```

The exact public theorems have these boundaries:

| Theorem | Explicit input facts | Proved conclusion |
|---|---|---|
| `withdrawal_fraction_contract` | `H,h ∈ [0,1]` | `0≤rho≤h`, exact removed excess, and updated scalar load in `[0,1]`, including `H=0` |
| `finite_combined_row_restoration` | Finite ambient `T`, `P∩A=∅`, `card(A)>0`, all `f≥0`, and `rho∈[0,1]` on `P` | One loss sum; increment nonnegative; exact pool/exit/outside values; every updated entry nonnegative; complete sum over `T` preserved |
| `two_pool_increment_bound` | Pairwise pool/exit disjointness, `card(P1)=card(P2)=card(A)>0`, equal pool weight `c≥0`, caps `a,b∈[0,1]` | Combined increment is nonnegative and at most `(a+b)c` |
| `four_exit_three_halves_bound` | Three four-element sets with the specified disjointness, equal pool weight `c≥0`, coefficient caps `1` and `1/2` | One common increment is between zero and `3c/2` |

The complete-row theorem permits arbitrary old nonnegative weights and
does not assume row conservation as an input. If an application proves the
old row sum is one, preservation implies the new row sum is one. It does
not prove column capacities, legal exits, or existence of any exit.

The two-pool bound has no ambient `Fintype T` requirement. Its repair
disjointness and coefficient-range hypotheses are retained in the public
type even though the numeric bound does not need every redundant premise.
The four-exit corollary is an increment bound, not a graph column theorem;
it does not assert that any graph has only two inverse contributors.

Again, generic `T` is not formally connected to graph targets. Graph
applications must separately prove the identity representation,
edge legality, original K qualification, full W and H, the original
selector, pool cardinalities, exit existence, complete inverse inventory,
and shared-column accounting. No theorem in R50 supplies those premises.

## 5. Stopped R51 belongs to a different analytical application

The stopped source `Narayanan51OrdinaryRootRestoration.lean` was inspected
read only. Strictly speaking it encodes **no graph at all**: its statements
are generic cyclic-position, finite-sum and real-scalar lemmas. Its public
contract and analytical application are the ordinary-root route:

1. `good_positions_bound`: `n ≤ card(goodPositions C)+3*card(C)` for cyclic
   positions avoiding `C` at themselves and their two neighbours.
2. `eight_pool_many_exit_bound`: pool cardinality at most eight, coefficients
   at most `3/4`, and exit cardinality at least `12b`, imply increment at
   most `c/(2b)` using R50's actual loss/increment definitions.
3. `full_normalization_column_budget`: from an explicitly supplied complete
   finite inverse set, nonnegative weights summing to one, `W≥kappa>0`,
   per-slot increment bound `delta≤a*beta/W`, and `1+a≤kappa`, derive the
   aggregate bound and payment from the normalization slack.
4. `parameter_certificate`: for real `N≥32`, prove the ordinary-root
   parameter inequalities for
   `kappa=(6N-26)/(5N)` and `a=1/(2(N-13))`, including a positive scalar
   margin. This is an unbounded **scalar theorem**, not an unbounded
   graph-family theorem.

The analytical file `relay_family/ORDINARY_ROOT_REPAIR.md` explicitly
introduces a new eight-vertex core
`{v,u,p,z1,z2,x,b1,b2}` and a restricted domain with exactly five residual
`C_N`s. Its control input sets `N=32`, uses those eight core labels, and
records the same five-circle domain. That graph is not the R50 carrier
modified by deleting `x7` and `x9`.

The stopped file `relay_family/SUPERSEDED_WEAK_X_ROUTE.md` instead starts
from the R50 carrier, chooses ordinary `x`, removes `x7,x9`, and treats
the eleven old core vertices plus `x` as twelve exceptional vertices.
It expressly states that this route had **no numerical control run** and
was not the primary R51 theorem. It also warns that new induced supports
involving `x` can occur, so the old global support table cannot simply be
carried over. The document says the primary work moved to the new
eight-core domain.

Thus the old R51 materials are not evidence that the present R50+x
contract has been met. Some of its abstract finite lemmas might be usable
after new graph hypotheses are proved, but that would require a new,
explicit instantiation and fresh verification. Its old ordinary-root
proof or PASS receipts cannot establish any R50+x graph fact or actual
R50+x control result. No old R51 code was copied or executed here.

## 6. Toolchain and build inputs

The repository pins `leanprover/lean4:v4.36.0` and mathlib `v4.36.0`.
The actual executable reports:

```text
Lean (version 4.36.0, x86_64-unknown-linux-gnu,
commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
```

Available executable:

```text
/workspace/scratch/b2c15bdc70ea/toolchain/lean-4.36.0-linux/bin/lean
```

Available dependency cache root:

```text
/workspace/scratch/b2c15bdc70ea/open-math-research/.lake/packages
```

All nine dependency Git HEADs match the fixed manifest and have no tracked
source changes. Mathlib is exactly
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Existing dependency `.olean`
files were used read only; mathlib and external dependencies were not
rebuilt from scratch. `Cli` has no compiled cache directory and was not
required by these imports. The complete path inventory and counts are in
`baseline_receipt.json`.

Each source compile used the pinned absolute executable, `-o` directed to
the new object directory, and `LEAN_PATH` consisting of that directory
plus external dependency caches only. No existing project object directory
from either old checkout was on `LEAN_PATH`. Full argv, cwd, environment,
timestamps, output hashes and exit codes are preserved per command.

The new checkout has no usable Lean executable on its ambient PATH;
direct invocation with this pinned executable and explicit `LEAN_PATH`
avoids changing the lakefile or running a dependency update.

## 7. Key source bindings and next gate

| Current source | SHA256 |
|---|---|
| `Narayanan01.lean` | `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| `Narayanan49MissingSlotUnion.lean` | `9561fe1f886b3f5ca69e4e0c2c6137904386c588770c87ace95e8d77255aa07e` |
| `Narayanan50CoupledRestoration.lean` | `33f9219e738025636eef088a2c17fbb5e99e22ce9401c6d1afef6b6bf7522c19` |
| `lakefile.lean` | `150d58f4b74043c47bbe83acace286a5b6769d4f19c4d85d802038d5071f9005` |
| `lake-manifest.json` | `3837846c821d2c9c1497a26a6c047801c314e6e41ff255e1c1858c27f7092249` |
| `lean-toolchain` | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |

The read-only stopped R51 source hash is
`ea572f91b9b8617b1e601a48b5e400570bffd8963426b05b45046594c007fe85`.
Its inclusion here is only an inspected-source identity, not a new compile
claim. All additional source/object/output hashes appear in the receipts.

The next gate is receipt of the new independently approved R50+x public
specification. The verifier will first write and freeze exact independent
wrappers from that specification, then inspect and compile the delivered
implementation in a new isolated project-object directory. As of this
report, no new R51 specification or implementation has been received and
no R50+x formalization result is claimed.

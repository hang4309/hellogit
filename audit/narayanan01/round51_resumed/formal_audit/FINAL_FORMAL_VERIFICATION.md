# Independent formal verification of Narayanan51ShiftedRoot

Final result: **PASS for the approved finite counting and real-arithmetic
contract**, after one separately recorded proof-call adapter. The original
frozen wrapper's first failure remains a failure in its complete receipt.
This report does not certify the graph application or the main conjecture.

## 1. Fixed inputs and independent freeze

The approved public specification has SHA256
`8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d`.
The verifier received that specification before the implementation, wrote
seven independent mathematical definitions, seven definitional-equality
checks and seven complete typed theorem wrappers, then froze them at
`2026-12-04T11:51:24.234544+00:00`.

The freeze receipt explicitly records that neither the implementation
source nor its object had been seen or used. The frozen materials are:

| Artifact | SHA256 |
|---|---|
| `new_contract/IndependentDefinitions.lean` | `8e82c0975824868fdc5c4ad6f1c3987fcaa2aeef444b4a6d81a21e5bc9217631` |
| `new_contract/FrozenContract.lean` | `efbc6dee3328b067e66b241baae23088c2301a126e5f052170f988c8bb9227c3` |
| `new_contract/check_axioms.py` | `b9f5eed2742d04fc22e93814a173504552553063b3c588443607ceee03cfcfb2` |

All frozen hashes were checked before and after each verification attempt.
The approved specification's bytes and the independently written
definitions were never changed to accommodate implementation.

Only after the freeze, the verifier was authorized to read the delivered
`Narayanan51ShiftedRoot.lean`, SHA256
`c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d`.
That exact hash was checked before taking the source snapshot and again
after compilation. The implementer's reported PASS was not used as
verification evidence.

## 2. Two actual independent runs

Each attempt began with its own **empty** project-object directory. Each
freshly compiled the unchanged published R50 source, the exact delivered
R51 source, the frozen independent definitions, and the corresponding
audit wrapper. Existing project objects were not reused in either attempt.

| Compilation | Attempt 01 | Attempt 02 |
|---|---:|---:|
| `Narayanan50CoupledRestoration.lean` | 0 | 0 |
| `Narayanan51ShiftedRoot.lean` | 0 | 0 |
| `IndependentDefinitions.lean` | 0 | 0 |
| Wrapper | 1, original frozen wrapper | 0, proof-call adapter |
| Frozen axiom checker | 1 | 0 |

The initial wrapper's only diagnostic was an application type mismatch:
the implementation declares `ordinary_triples_count (n : ℕ) [NeZero n] C`,
whereas the frozen wrapper called it as if `n` were implicit. The argument
`C : Finset (ZMod n)` was therefore supplied where a natural number was
expected. No independent `rfl` check or other typed wrapper reported an
error.

Lean's error recovery attributed `sorryAx` to that one failed *audit*
wrapper declaration. The frozen checker detected this and correctly
reported failure, together with compiler return code 1. This was not an
axiom in the delivered implementation. The initial source snapshot,
diagnostic output, command receipt, and failed axiom report remain intact
under `new_contract/verification_runs/attempt01/`.

The separate adapter changes exactly one proof call:

```diff
-  Narayanan51ShiftedRoot.ordinary_triples_count C
+  Narayanan51ShiftedRoot.ordinary_triples_count n C
```

No theorem statement, mathematical assumption, conclusion, independent
definition or `rfl` proof changed. Extraction and direct comparison of all
14 audit theorem signatures found byte-identical signatures before and
after adaptation. The signature collection has SHA256
`81cce720f8698b7f3cf6e58b68134cddc97dc6e02de766e9f338f6c6e98c313d`.

The adapter file `new_contract/FrozenContractAdapter.lean` has SHA256
`e2ea052bbd893af2cd87f68dac481c472d5da4f15de46085d1d9bf9b1e231ac8`.
The exact change is recorded in `adapter_only.diff` and
`adapter_change_record.json`. The frozen original file remains unchanged.

Attempt 02 then rebuilt all four modules in another empty object directory.
All four commands returned zero. The R50, R51 and independent-definition
compiles had empty stdout and stderr. The adapter's stdout contains the
requested printed information; its stderr is empty. The separately frozen
axiom checker returned zero and `passed: true`.

## 3. What the successful checks establish

All seven public definitions are definitionally equal to the independently
written specification versions, as certified by successful `rfl` proofs:

1. `ordinaryTriples`: actual cyclic positions whose center and immediate
   neighbours avoid the supplied finite bad set.
2. `normalizedLoad`: the sum of `w i / W i` over the supplied finite set.
3. `addedLoad`: the sum of `d i` over that same finite set.
4. `completeSlack`: unused total raw weight plus every supplied
   normalization-saving term.
5. `kappa L = (6L-78)/(5L)`.
6. `alpha L = 8/(L-25)`.
7. `margin L = (L²-143L+1950)/((6L-78)(L-25))`.

The seven independent complete-type wrappers establish the following
contracts under exactly the frozen mathematical hypotheses:

| Public theorem | Verified mathematical content | Scope that remains outside this theorem |
|---|---|---|
| `two_exit_three_halves_bound` | Two disjoint two-element pools and one disjoint two-element repair set, constant nonnegative pool weight, and coefficient caps 1 and 1/2 imply one combined increment between 0 and `3c/2` | No graph realization, exit legality, or inverse-column count |
| `ordinary_triples_count` | For every positive cyclic size, the actual good-position count plus three times the bad-set count is at least the size; no lower size bound is added | No graph-to-position identification |
| `counted_uniform_increment` | From natural `m,g>0`, pool size at most `4mb`, exit size at least `4mg`, constant pool weight `c≥0`, and pointwise coefficients in `[0,1]`, derive increment at most `(b/g)c` | No pre-summed loss premise, but also no construction of graph pools or exits |
| `complete_weighted_column` | All eight conclusions concerning nonnegative old/added loads, load bounds, exact slack identity, nonnegative slack and conditional payment hold for heterogeneous weights and denominators | The theorem does not itself prove that the supplied finite set contains every physical inverse |
| `original_gate_arithmetic` | The explicit numerical assumptions on real `L,ell,m,r,A` imply `kappa L ≤ max 0 (m-r/ell)/A` | No graph definition of the original K gate or proof of its matching/circle premises |
| `long_circle_parameter_certificate` | For every real `L≥128`, the positivity, strict threshold and exact margin identity hold on the entire unbounded interval | This is a scalar parameter theorem, not an entire graph-family theorem |
| `threshold_values` | At 128, `kappa=69/64`, `alpha=8/103`, `margin=1/2369`, and `(1+alpha)/kappa=2368/2369` | An exact endpoint computation adds no graph hypotheses |

For `complete_weighted_column`, the frozen wrapper retains `sum w≤1`, not
an equality requirement. It permits empty finite sets and zero weights.
No constant-weight, common-denominator or extra positive-cardinality
assumption was inserted. Its last conclusion remains the implication
`1+a≤k → addedLoad≤completeSlack`; it is not silently assumed in the
preceding conclusions.

For `counted_uniform_increment`, the frozen wrapper requires no ambient
`Fintype` and no pool/exit disjointness. The latter is an independent flow
compatibility condition handled by the analytical application and R50's
complete-row conservation theorem.

The R50 loss and increment definitions are imported and used directly.
There is no renamed or altered normalization. The unchanged R50 complete
finite-row theorem assumes disjoint pool/repair sets, positive repair
cardinality, nonnegative old entries, and coefficients in `[0,1]`; it has
**no equal-cardinality assumption**. The two-pool increment theorem is the
separate equal-cardinality result.

## 4. Public type/body output and axiom closure

Attempt 02 prints all seven definition bodies and all seven public theorem
types. It also prints 28 axiom closures:

- Seven public definitions.
- Seven public theorems.
- Seven independent definitional-equality theorems.
- Seven independent complete-type wrappers.

The frozen checker found exactly all 28 expected declarations, with no
missing, unexpected or duplicate closure. The only axiom names in the
successful run are from the allowed standard set:

```text
propext
Classical.choice
Quot.sound
```

Some declarations use a subset or no axioms. There is no `sorryAx`, native
decision axiom, or additional axiom in the successful closure output.
Source inspection found exactly the seven public definitions and seven
public theorems, with no source-level `sorry`, `admit`, `native_decide` or
new axiom declaration. The source scan ignores Lean comments, avoiding
the earlier baseline scan's English-comment false positive.

The successful result is based on compiler exit code zero and matching
stdout hash, not merely the presence of selected PASS strings.

## 5. Trust and scope boundary

The pinned executable is Lean 4.36.0, reporting compiler commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Its binary hash matches the
independent baseline receipt. All nine external dependency Git revisions
match the fixed manifest, and their tracked sources remain clean; mathlib
is `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

Existing external dependency object caches were used read only. This is
fresh source compilation of the project modules and independent wrappers;
it is not a from-scratch rebuild of Lean or every mathlib dependency.
The exact binary, dependency inventory, `LEAN_PATH`, argv, working
directories, object inventory, input hashes, output hashes, timestamps and
return codes are recorded. No old stopped R51 source or project object was
imported into this verification.

At the end of each attempt, the baseline project sources, lakefile,
manifest, toolchain pin, frozen contract files and delivered R51 source
still matched their pre-run hashes. The verifier did not change the main
Lean module, protected configuration, Main, CRIM or HANDOFF, and performed
no commit, push or external comment.

The current analytical graph has a twelfth core vertex x with exactly
core neighbours `{0,5,10}`, the universal ordinary clique, and four C5
satellites. It is distinct both from the stopped two-edge-deletion
exploratory graph and the stopped eight-core ordinary-root graph. See
`CURRENT_GRAPH_CLARIFICATION.md`; the baseline report's earlier current-
graph identification remains preserved and explicitly corrected there.

None of these graph structures is defined in the new Lean module. In
particular, a variable called a “complete” finite column is still an
arbitrary supplied finite set in the formal theorem. The analytical proof
must establish actual physical identities, cover all original inverse
competitors, prove original K admission, compute complete W and H, and
verify every claimed legal I operation and support/selector condition.
The new arithmetic lemmas can then be instantiated with those proven
facts. Their successful kernel checking does not discharge those graph
obligations.

`Narayanan01.Conjecture` remains the original unproved arbitrary-size
0/1 graph inequality. Neither this local verification nor its scalar
unbounded threshold certificate proves that conjecture. This report also
makes no remote-CI or publication claim.

## 6. Evidence index

- `new_contract/freeze_receipt.json`: pre-implementation contract freeze.
- `new_contract/public_spec_approved.md`: exact approved specification.
- `new_contract/verification_runs/attempt01/receipt.json`: complete first
  independent run, correctly marked failed.
- `new_contract/verification_runs/attempt01/axiom_check.json`: detected
  error-recovery `sorryAx` in the failed audit wrapper.
- `new_contract/adapter_change_record.json` and `adapter_only.diff`: exact
  one-line proof-call adaptation and unchanged signature certificate.
- `new_contract/verification_runs/attempt02/receipt.json`: complete fresh
  successful run.
- `new_contract/verification_runs/attempt02/axiom_check.json`: exact 28
  successful axiom closures.
- `new_contract/verification_runs/attempt02/logs/04_FrozenContractAdapter.stdout.txt`:
  the successful printed public definitions, theorem types and closures.
- `new_contract/run_fresh_verification.py`: actual independent verification
  runner, refusing reuse of an existing attempt directory.

Both failed and successful evidence sets are retained; source snapshots
bind the exact implementation and independent wrapper bytes for each run.

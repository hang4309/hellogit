# Fresh independent verification: original-D3 A-local D2

## Verdict and frozen scope

**ACCEPT the submitted small theorem and its stated consequence, relative to
the named accepted mathematical inputs.** No P0 or P1 finding was found.
Two P2 scope limitations are recorded below; neither requires a manuscript
change because the manuscript already states them.

The accepted conclusions are exactly

\[
G(1,0,0,0,1,1,d,1)=2\quad(d\ge1\text{ odd}),
\]

and

\[
G(1,0,0,0,1,1,d,1,1)\ne2\quad(d\ge3\text{ odd}).
\]

The second conclusion closes **A-local D2 only**. The pointwise A residual
count falls from nine to eight. The full-domain criterion has seven
noncentral universal exclusions and the unchanged actual nine-coordinate
boundary `(1,1,0,0,1,1,2,1,1)!=2`. This verification gives no exact value
for U or A, no closure of original D3, and **zero additional closed rows of
the original parent**.

| Severity | Finding | Disposition |
|---|---|---|
| P0 | None: no submitted mathematical or evidence claim was falsified within this scope. | No blocking issue. |
| P1 | None: no reliable gap in the submitted bounded argument was found. | No blocking issue. |
| P2-L1 | The fixed P/N theorem, conjugacy invariance, four old positive contracts, and accepted A residual reduction are premises. Their full historical proofs are not re-proved. | Accepted and explicitly bounded. |
| P2-L2 | This is an independent mathematical verification with exact symbolic computational corroboration, not a proof-assistant formalization. | Accepted and explicitly bounded. |

## Independence and input identity

The Verifier received a new, empty-context subtask. The author program and
records, Reviewer programs and reports, previous review scripts, and
historical executable checkers were not read or executed. A repository
filename listing was metadata only; no audit-file content was used.

Before reading the submitted manuscript, I computed its SHA-256 and matched
the supplied value:

`47116e5f112176bca88926ba468ab972e66340105c1f9c7c4caf4bf795e97f49`

The manuscript is
`CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md`. All old source contents were read
with `git show` at the single accepted pin
`6154612f14970fc488489487e0212fc006cff3ec`; working-tree source versions were
not substituted. Their hashes were checked before their contents were
consumed. The only old Python input was parsed by AST for the literal
`TRANSITIONS` and `ACCEPTING` data; no old function body was executed.

| Fixed source under `research/` | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md` | `033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876` |

No manuscript or repository file was modified. The new verifier, recorder,
input snapshots, report, and execution artifacts are separate files in this
delivery directory.

## Independent mathematical checks

### 1. Actual least member and exact old contract

For the actual
`F1=(1,0,0,0,1,1,1,1)`, cumulative sums give bottom-to-top rows
`(1,1,1,1,2,3,4,5)`. Directly counting the five column heights and reversing
them gives conjugate bottom-to-top rows `(1,2,3,4,8)`. Their increments are
exactly `(1,1,1,1,4)`.

Independently, reversal and E/N exchange take the actual canonical word
`ENNNNENENENEN` to `ENENENENEEEEN`. Thus the claimed conjugacy is literal,
not a family-name substitution.

The applicable input is **Four, Part II, the unnumbered Statement**, proved
by that part's Section 5. It gives the four-left-one row value two for every
positive even final increment, so the substitution is the genuine allowed
value `c=4`. Part II equation `(1.1)` is the S5 base and was not substituted
for this contract. This establishes F1 without an F1 option table, a new
fixed mex computation, or any use of A1.

### 2. Complete single F table and every possible collision

The independently written move routines implement only the accepted rules:
positive-coordinate decrement with newly leading zeros removed, adjacent
merge, and final-coordinate deletion. The sole complete expansion is F on
odd `d>=3`.

There are five positive-coordinate decrements, seven adjacent merges, and
one final deletion. The raw count is therefore thirteen. Exactly
`M12=M23=M34=M45`; grouping these literal equal affine tuples leaves ten
rows. The D1 target is `(1,1,d,1)`, with the decremented initial zero and the
following three zeros removed. The D8 target retains its terminal zero.

All 45 pairs among the ten rows were independently solved as simultaneous
affine coordinate equations over the rationals, then intersected with the
actual domain `d>=3` odd. None has a domain collision. This establishes
full-domain distinctness, including the endpoint, without parameter
sampling.

| F operation(s) | Independently reconstructed child | DFA state | Mathematical role |
|---|---|---:|---|
| D1 | `(1,1,d,1)` | 2 | Zero |
| D5 | `(1,0,0,0,0,1,d,1)` | 2 | Zero |
| D6 | `(1,0,0,0,1,0,d,1)` | 2 | Zero |
| D7 | `(1,0,0,0,1,1,d-1,1)` | 8 | Its own D7 reaches smaller F of value two |
| D8 | `(1,0,0,0,1,1,d,0)` | 2 | Zero |
| M12,M23,M34,M45 | `(1,0,0,1,1,d,1)` | 9 | Old Bgap value one |
| M56 | `(1,0,0,0,2,d,1)` | 2 | Zero |
| M67 | `(1,0,0,0,1,d+1,1)` | 8 | Old even V value one |
| M78 | `(1,0,0,0,1,1,d+1)` | 2 | Zero |
| drop | `(1,0,0,0,1,1,d)` | 5 | Its own drop reaches fixed E(1) of value two |

The word decomposition for each row is reconstructed from its complete
tuple, then evaluated against the literal 17-state automaton. For each of
the ten decompositions `u E^(d+b) v`, the actual `d=3` seed is reached and
is fixed by EE. This proves the displayed final state for all `d=3+2n`,
`n>=0`. All ten detailed profiles agree with the manuscript. The six
accepting rows have value zero. No rejecting state is used to infer an
exact positive Grundy value.

### 3. Old positive contracts and their actual domains

| Use | Exact accepted source | Substitution and domain check |
|---|---|---|
| F1 base | Four Part II, unnumbered Statement and Section 5 | `(1,1,1,1,c)`, `c=4>0` even, value two |
| F common zero-merge child | U2 obstruction equation (1), Section 4 | `(1,0,0,1,1,d,1)`, unchanged odd `d>=3`, value one |
| F M67 child | U2 obstruction equation (2), Section 3 | `(1,0,0,0,1,c,1)`, `c=d+1=4+2n`, inside even `c>=2`, value one |
| Reply from F's drop child | U2 obstruction Section 2, equation (3) | Actual `E(1)=(1,0,0,0,1,1)`, value two; that section explicitly proves the `c=1` mex |

In particular, the last row is not an extension of an odd-parameter
`>=3` theorem. The old manuscript expressly includes the actual `c=1`
start. The current proof makes no even-support call at `c=2`; its first
such call is `c=4`.

### 4. Four edges, strict induction, and the first step

The checker separately constructs the four specified edges with operation
indices local to their actual source:

1. `A_d --D2--> U_d`.
2. `U_d --drop--> F_d`.
3. `(1,0,0,0,1,1,d-1,1) --D7--> F_(d-2)`.
4. `(1,0,0,0,1,1,d) --drop--> (1,0,0,0,1,1)=E(1)`.

The third edge decrements a coordinate at least two and reaches a positive
odd parameter at least one. The fourth deletes the entire final increment;
its target contains no remaining variable d. Both value-two replies start
in F's displayed children, rather than being counted as direct F moves.

Use rank `n=(d-1)/2`. The base is the established F1. In the step, the only
new-family call is `F_(d-2)` and its rank is exactly one less. Six rows are
zero, two are exactly one by the fixed old contracts, and the final two
rows have value-two options. Therefore every option avoids two while zero
and one are present; the mex is exactly two.

At the actual first step `d=3`, the central source is
`(1,0,0,0,1,1,2,1)` and its D7 target is the proved F1. The other calls are
Bgap at `d=3`, V at `c=4`, and E at `c=1`, all in domain. The new proof
does not assume an exact U value, an exact A value, or A1. The theorem-level
dependency graph is acyclic after isolating the explicitly decreasing F
induction; accepted older contracts remain leaves.

### 5. The precise A consequence

Since U has the actual F option of value two, U cannot have value two.
That settles the already accepted A table's D2 obligation. Reading the
accepted residual criterion and removing only this member gives the eight
pointwise obligations

`D6, D7, D8, M12, M56, M67, M78, M89`.

The seven whole-domain noncentral obligations are the same list without
D7, and the actual fixed boundary is still
`C2=(1,1,0,0,1,1,2,1,1)`. This is a nine-coordinate A child, distinct from
the eight-coordinate F central child used above. Neither C2's exclusion
nor either side of the A full-domain equality has been proved here.

The old accepted A criterion already implies the relevant conditional
equivalence; only its certified D2 clause has changed. The original-parent
ledger therefore has increment zero. Its previously recorded 15/18 count
for odd `d>=5` and 14/18 count at `d=3` are not promoted by this result.

## Actual execution and artifact bindings

The standard-library verifier was written independently as `verify_f.py`.
The separate recorder `run_frozen_f.py` copied the checker to
`run_001/script.before.py` and wrote `pre_execution.json` **before** launching
that exact snapshot as a subprocess. This was the sole mathematical
verification run of this script version.

- Actual start: `2026-12-01T00:57:28.819569+00:00`.
- Actual finish: `2026-12-01T00:57:28.901517+00:00`.
- Actual subprocess exit code: **0**.
- Per-assertion checks: **73**, all passed with measured values printed.
- Raw stderr: **0 bytes**.
- Checker source, executed snapshot, recorder source, and proof source were
  unchanged during the run.

| Artifact | SHA-256 |
|---|---|
| `verify_f.py` and `run_001/script.before.py` | `b149e85d7d6cc1e8fb00c3b81ee45b2ba14f2d55db089bd176c9605131cb8a17` |
| `run_frozen_f.py` | `d21d6356afe0c29a232e964cd814c27905ac0e2f87b9e8b959ac19cf50dd931a` |
| `run_001/evidence.json` | `b56c260d559aa7ed489edbc68c2e98fa23f69e86c0ea25accb08014af864184e` |
| `run_001/execution.json` | `7d4326070a78637de08ee24f90eeb4bbae8a1edc56aea1e840c7675a67e9383d` |
| `run_001/stdout.txt` | `61263628b0775bccb93e5d99aacd47de3533fbffdbfbf2cda4d6319270702dd0` |
| `run_001/stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Full argv, UTC timestamps, raw stdout/stderr paths and hashes, actual
return code, before/after script snapshots, proof snapshot, source hashes,
all 45 pair solutions, all ten profiles, four edges, the fixed conjugacy,
domain substitutions and scope fields are retained in the execution
directory. `SHA256SUMS` binds the complete delivery excluding itself.

The counts are proof-object counts for this one small theorem, not a
benchmark success rate. No SG evaluator, recursive game tree, numeric
parameter sweep, historical checker, CI run, or extra support-family
expansion was used. The manuscript's claims have been independently
checked rather than accepted from an author's reported pass.

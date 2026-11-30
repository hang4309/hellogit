# Independent Reviewer decision: O's local M12 child is one

**ACCEPT relative to the fixed accepted sources and the two separately
independently reviewed companions. P0: none. P1: none. P2: scope
and local-name guards only; the frozen manuscript respects them.**

Fixed input: `30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
Manuscript: `CRIM4_Q_O_M12_VALUE_ONE.md`.
SHA-256, checked before mathematical reading:
`f4ce591e5120bd3e459fda8f9b11b67abee258d3b7e2d8f3d69ed441a5c8c76c`.

## Exact accepted result

For every odd d>=3,

`G(V12_d)=1`, where `V12_d=(2,1,0,0,1,d,1,1)`.

The literal O M12 move reaches exactly this V12. Its exact value 1
therefore excludes it from value 2 and closes **precisely O's local
M12 row**. The new noncentral O residual is `D2,D8,M89`.
This does not close a new row of the original X_d(6,2) parent;
that parent's M12 row was already among its established exclusions.

## Independence and companion acceptance

Both bound supports passed independent Reviewer reconstruction and
actual execution before being used here:

| Companion | Bound SHA-256 | Exact imported family |
|---|---|---|
| Left support, v2 | `5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c` | `(2,1,0,0,0,d,1,0)=1`, odd d>=3 |
| Right supports | `2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b` | `(2,1,0,0,1,d,0,0)=1`, odd d>=3, after its complete shorter R proof |

Their exact bytes are checked again by the main review script. Their
mathematical checks were not rerun and their author's code/outputs were
not consulted. The fact that both authors call different tuples Z
creates no ambiguity: every check uses the complete literal tuple.

The Reviewer independently wrote `main_review.py`. It uses only the
Game rules, exact affine equations, fixed accepted-source statements,
literal DFA data, and complete mex obligations. No SG evaluator,
recursive tree, parameter sweep, old mathematics checker or CI was
run. The old DFA source was parsed as inert AST data, never imported
or executed. No positive nimber is inferred from rejection.

## Actual execution and portable entry point

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om12/main_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om12_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om12/main_review
```

This actual command was captured and executed from
`2026-11-30T21:14:32.753592+00:00` to
`2026-11-30T21:14:32.822070+00:00`. **Exit 0; stderr empty.**
`commands/main_review_01/` retains the executing script's pre-run
bytes, actual argv, UTC times, raw outputs and exit. Manuscript
hash/read records are `commands/main_hash_01/` and
`commands/main_read_01/`. The two current scope-source read commands
also have actual captured records. Full mathematical observations
are in `main_review/observations.json`.

The script accepts `--repo`, `--proof-dir`, `--output-dir`, and
individual `--manuscript`, `--left-companion`, `--right-companion`
overrides. It requires the pinned repo HEAD, reads source bytes by
`git show`, checks their hashes and working-byte equality, and checks
each manuscript hash before decoding its mathematical text.

## Complete successor and collision analysis

Independent move generation yields all six positive-coordinate
decrements, seven adjacent merges and drop: **14 raw operations**.
Only M23=M34=M45 coincide, leaving **12 different children**.
The complete tuple/label map agrees with the manuscript.

All **66** distinct-row equality systems were solved exactly over
odd d>=3. They are excluded by incompatible lengths, nonzero
constant-coordinate differences, inconsistent affine equations or
an exact root outside the domain. No extra collision appears at d=3.
The leading 2 remains positive under D1, and the D8 child retains
its final zero; it is distinct from drop.

All **12** prefix/seed/EE/suffix profiles were reconstructed and
compared to the manuscript. Every minimum seed is already EE-fixed,
including the central d-1=2 row. The other minimum exponents are
3 and 4. Eight rows are accepting: D1 ends in state 14 and the
other seven in state 2. The non-P rows are exactly D5,D7,M67,drop.

## Four actual replies and exact domains

| V12 row | Single operation from that child | Full value-one target | Minimum parameter |
|---|---|---|---:|
| D5 | D8 | (2,1,0,0,0,d,1,0), left Z | d=3 |
| D7 | D8 | (2,1,0,0,1,d,0,0), right U | d=3 |
| M67 | M56 | (2,1,0,0,d+2,1), old Wj | t=5 |
| drop | D1 | (1,1,0,0,1,d,1), old Cgap | t=3 |

All four operations are legal and their full targets match. The
old Wj source is §4.2/(4) of the D6 odd-support note and requires
odd t>=3; the actual t=d+2>=5 is valid. The Cgap source is equation
(1) of its obstruction note and requires odd t>=3; the use is the
identity t=d. There is no t=1 or even-t extension. The companions
have already proved their exact odd d>=3 formulas without relying
on V12 or O.

At d=3 the calls are left Z3, right U3, Wj5 and Cgap3. The central
zero row is a direct DFA assertion at its actual parameter 2, not
a positive-value theorem used below its bound.

## Complete mex and acyclic dependence

The independently checked twelve-row certificate list is

`0,0,!=1,0,!=1,0,0,0,0,!=1,0,!=1`.

Each inequality has its own checked value-one reply. Zero occurs,
and every child avoids one. Therefore the complete mex is exactly
one. None of those child replies is counted as a direct value-one
option of V12. No smaller V12 value or induction is assumed.

The dependency order is fixed old sources -> left Z and right R/U
independent complete proofs -> V12=1 -> O-local M12 exclusion.
There is no cyclic premise involving the parent or O.

## Exact residual and original-parent scope

For scope validation the Reviewer independently reconstructed the
pinned O table: 16 raw moves, 14 different children and all 91
pair equalities excluded over odd d>=3. It matches the preserved
accepted O table, and its M12 target is this exact V12.

The current pinned O header and Q §33 establish the four residual
labels D2,D8,M12,M89. Removing only M12 leaves the exact tuples:

| O operation | Remaining child |
|---|---|
| D2 | (1,0,1,0,0,1,d,1,1) |
| D8 | (1,1,1,0,0,1,d,0,1) |
| M89 | (1,1,1,0,0,1,d,2) |

The central child C_d=(1,1,1,0,0,1,d-1,1,1) remains separate.
Its D7 reply is literally O_(d-2). At d=3 this is the actual O1;
the old O1 conjugation to `(1,1,1,1,3,1,1)` was independently
checked by boundary words and Ferrers transpose. For larger d,
the smaller O value must first be proved. Rank (d-1)/2 falls by
exactly one. Thus there are four pointwise conditions in general
and three at d=3; the global equivalence with three universal
noncentral exclusions is conditional, and neither side is established.

The original parent's 18 distinct one-layer rows and all 153 pair
inequalities were independently reconstructed for count consistency.
Its accepted status remains 13/18 for odd d>=5, with
D3,D4,D5,M23,M45 open; at d=3, D7 is additionally open, giving
12/18. This proof establishes no O equality, original D4 exclusion,
original-parent equality, general Q=3 or staircase result.

## Severity ledger

- **P0: none.** No false exact value, circular premise or inflated
  frontier claim found.
- **P1: none.** Complete moves, all-domain collisions, DFA identities,
  actual d3, all four reply indices and contract domains, complete
  mex, companion independence and residual accounting all pass.
- **P2: scope and naming guard only.** V12 is O's local M12 child;
  the identically numbered original-parent row was already closed.
  The right companion's Z and the left companion's Z are distinct
  tuples. The manuscript correctly distinguishes both issues.


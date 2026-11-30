# Independent Reviewer decision: O-M12 left support, frozen v2

**ACCEPT relative to the fixed accepted input. P0: none. P1: none.
P2: informational scope only; no correction required.**

Fixed source pin: `30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
Manuscript: `CRIM4_Q_O_M12_LEFT_SUPPORT.md`, frozen v2.
SHA-256, verified before reading:
`5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c`.

The Reviewer never read or executed the earlier v1. The author-side
removal of two text-assembly plus signs is not used as new mathematical
evidence; the acceptance here binds only these v2 bytes.

## Accepted statements

For every odd d>=3, the literal family
`Z(d)=(2,1,0,0,0,d,1,0)` has value 1, and
`J(d)=(2,1,0,0,0,d,1,1)` differs from 1 by its single D8 reply to Z.
The orientation statement P(d) D5 -> J(d), with
`P(d)=(2,1,0,0,1,d,1,1)`, is also correct. The two-edge P->J->Z
path is not a direct value-one option of P and does not by itself
prove P=1 or close O-M12.

## Independent reconstruction and actual execution

The Reviewer independently implemented the complete one-layer game
relation, affine collision equations, literal canonical words and
reply/domain checks in `left_review.py`. No author checker or author
observations were read or run. The source Game, DFA and old T theorem
were retrieved by `git show` at the pin, hashed, and compared to
working bytes. Only the literal DFA assignments were extracted by AST.
No SG evaluator, recursive tree, parameter sweep, old mathematics
program or CI was used.

The actual portable command was:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om12/left_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om12_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om12/left_review
```

Captured execution interval:
`2026-11-30T21:11:59.279230+00:00` to
`2026-11-30T21:11:59.343904+00:00`. **Exit 0; stderr empty.**
`commands/left_review_01/` contains actual argv, true UTC start/end,
exit, raw output and the executing script's bytes captured before
execution. Separate hash/read command records are in
`commands/left_hash_01/` and `commands/left_read_01/`.
Full symbolic results are in `left_review/observations.json`.

The script accepts explicit `--repo`, `--proof-dir`, `--manuscript`
and `--output-dir` paths; pin and frozen-hash gates remain in force.

## Complete table, collisions and DFA

Independent move generation finds exactly four positive-coordinate
decrements, seven adjacent merges and drop: **12 raw operations**,
**8 different children**. It reproduces exactly the duplicate groups
M23=M34=M45=M56 and M78=drop. All 28 different-row pair equalities
were solved over the whole odd d>=3 domain using exact affine
coefficients. No extra collision occurs at the actual d=3 boundary.

All eight printed canonical-word profiles were independently checked:
prefix, prefix state, actual least exponent, run state, EE image,
suffix and final state. Every seed is already EE-fixed. The central
predecessor uses exponent 2 at d=3, while the raised-parameter merge
uses exponent 4. Both endpoints are covered directly.

Seven children have final state 2 and value zero. The D1 child is
exactly `(1,1,0,0,0,d,1,0)`, with rejecting DFA state 9. Its exact
value 2 comes only from the accepted old T theorem, not from rejection.

## Exact source domain and mex

The sole positive import is `CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md`
§6, equation (12):

`G(1,1,0,0,0,d,1,0)=2` for odd d>=3.

The substitution is the identity d->d. The full tuple is unchanged,
including all three internal zeros and the final zero. The source
really includes d=3. No T1, even-T, or c>=4 theorem at c=2 is invoked.

The complete exact value list is `2,0,0,0,0,0,0,0`, so the option-value
set is exactly `{0,2}`. It contains zero and excludes one, proving
Z=1 by the complete mex. J's eighth coordinate is a positive 1;
its legal D8 decrement produces this exact Z, and therefore J!=1.
There is no induction, unproved smaller value or circular dependency.

## Severity ledger

- **P0: none.** No false claim or overextended conclusion found.
- **P1: none.** All complete successors, duplicate groups, 28 collision
  systems, eight whole-domain profiles, source substitutions and both
  literal edges independently check.
- **P2: scope guard only.** No exact J or P value, O closure,
  original-parent equality, general Q or staircase statement follows
  from this support alone. The frozen manuscript correctly says so.


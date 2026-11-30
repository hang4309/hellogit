# Independent review: even Y and O's local M67 row

## Decision

**Accepted relative to the pinned accepted sources and the separately
independently reviewed terminal-two companion. P0: none. P1: none.
P2: retain the stated domain and scope; no manuscript correction required.**

The manuscript SHA-256 was observed and matched before its text was read:

`CRIM4_Q_O_M67_EVEN_REPLY.md`

`11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64`.

Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.

The exact accepted new conclusions, for even c>=4, are:

- S(c)=(2,0,0,0,c,0,0) has value 1.
- R(c)=(2,0,0,0,c,1,1) has value 1.
- Y(c)=(1,1,0,0,0,c,1,1) has value 2.
- V(c)=(1,1,1,0,0,c,1,1) differs from 2, by its actual D3 move to Y(c).
- O(d)'s local M67 child is V(d+1) and therefore differs from 2 for every odd d>=3.

There is no accepted Y(2) or V(2) claim, and no new exact value of O,
the original parent, or general Q.

## Independence and actual execution

The Reviewer independently reconstructed the legal move relation and
affine families in `even_y_review.py`. Its helper code derives from
the Reviewer's own earlier reconstruction, never from author code.
No author checker or observations were read. The new terminal-two
companion is a mathematical premise only after its separate Reviewer
execution and decision in `REVIEW_TERMINAL_TWO.md`; its hash is
`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.

All eight accepted source files were retrieved by `git show` at the
pin, hashed, and compared to working bytes. The script reads only
the literal DFA assignments through AST. No SG evaluator, recursive
tree, numeric parameter sweep, old mathematics program or CI was run.

The explicit portable run exited **0**, with empty stderr:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om67/even_y_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/even_y_run
```

The script also supports explicit `--manuscript` and `--companion`
paths. Actual argv, exit, stdout/stderr and script hash are retained
in `even_y_run/run01.*`. Script SHA-256:
`8f6ae48f7efe88c6e64d98f7a411cf9f5f42098f762a92936ac4b5f725f5b981`.
Detailed observations are in `even_y_run/even_y_observations.json`.

## Complete structural and DFA reconstruction

| Table | Raw operations | Distinct rows | Exact pair comparisons | DFA profiles |
|---|---:|---:|---:|---:|
| S | 9 | 4 | 6 | 4 |
| R | 11 | 8 | 28 | 8 |
| Y | 13 | 10 | 45 | 10 |
| V | 14 | 12 | 66 | 12 |
| Sum within tables | 47 | 34 | 145 | 34 |

Every positive-coordinate decrement, every adjacent merge and the
final deletion was generated independently and compared to the
manuscript table, including its full duplicate groups. Every pair of
different rows was tested by exact affine coordinate equations over
the entire even c>=4 domain. There is no additional c=4 collision.
The 34 count is correctly a sum within tables; several positions
recur across tables and are not claimed globally distinct.

For every row the Reviewer reconstructed the canonical word
u E^(c+b) v, prefix state, actual initial exponent 4+b, run state,
EE fixed-point identity, and suffix state. All 34 profiles match the
manuscript. Their least initial exponent is 3. No unhandled initial
transient or parameter-dependent acceptance remains in this domain.
Every zero assertion in the informational V table is also correct.

## Exact contracts, legal replies and actual c=4

All eleven child-to-target replies in the proof and informational V
row were independently checked as single legal operations with local
indices. Seven of them certify Y's nonzero unknown children against
value 2; three certify R's unknown children against value 1; the last
rechecks V's D1-child reply. The two frontier edges O M67 -> V and
V D3 -> Y were separately checked.

The R D5-child's reply is the exact meld
`(2,0,0,0) meld (c-1,1,0)`. Its prefix has top-to-bottom row lengths
`(2,2,2,2)` and left-to-right column heights `(4,4)`. The defining
odd-indexed entries are even. The old OAE Theorem 3 therefore applies
with t=c-1 odd>=3 and n=1. This does not invoke preservation of
arbitrary positive values under OAE prefixes.

The C-prefix F target is literally `(1,1,0,0) meld (c,0,1)`, with
k=1, q=0, even c>=4. Four Part I.7 proves that restricted target.
Both Y uses, and the informational V use, stay inside this exact
domain. The proof does not extrapolate this source theorem to c=2.

At the actual c=4 endpoint the old odd T call uses t=3; the OAE
call also uses t=3; F3(c+1) uses odd 5; F3(c), F4(c), A3(c) and
the terminal-two companion use 4. Every one is in its exact proved
range. The old odd Y obstruction depends on old T, not on this new
even Y formula. The dependency graph is acyclic:
accepted inputs and T3 -> S -> R -> Y -> V exclusion. There is no
new induction and no assumed c=2 base.

## Complete mex certificates

All four S child rows are zero, so its complete option-value set is
`{0}`, proving S=1. For R the complete table has certificates
`0, !=1, !=1, 0, 0, 0, 0, !=1`. Each inequality is supported by its
own checked value-1 reply. Hence zero occurs and one is excluded
from all options, proving R=1.

For Y, D1 and drop supply zero; M12 supplies the actual R=1 option.
The remaining seven distinct child rows each have the displayed
checked value-2 reply. Thus zero and one occur and all children
avoid two, proving Y=2. No exact mex is asserted for V. Its actual
D3 option Y=2 is sufficient to show V!=2.

## Local coordinates and frontier accounting

For arbitrary odd d>=3, the exact edge chain is

`(1,1,1,0,0,1,d,1,1) --M67--> (1,1,1,0,0,d+1,1,1) --D3--> (1,1,0,0,0,d+1,1,1)`.

The value-two reply is the second edge, from the O child. The proof
does not conflate the two-edge chain with a direct O option of value 2.
The smallest original parameter d=3 maps to c=4.

The Reviewer additionally reconstructed the pinned O inventory:
16 operations, 14 distinct children, and all 91 pair equalities
excluded over odd d>=3. Its current accepted noncentral list is
`D2,D8,M12,M23,M67,M89`. Removing only M67 leaves exactly
`D2,D8,M12,M23,M89`: five noncentral rows. At arbitrary fixed d,
the central row remains a separate condition, giving six. At d=3
its reply reaches the actual O1; the fixed O1 conjugation to
`(1,1,1,1,3,1,1)` was independently checked by words and partitions.
At larger d the smaller O_(d-2)=2 premise is still required.

For the original parent, the independent move generation gives
18 genuinely different rows over odd d>=3, with all 153 affine
pair comparisons excluding extra collisions. The accepted ledger's
13/18 count for odd d>=5 and 12/18 at d=3 is unchanged: a new
exclusion of one O child does not prove O=2 or close original D4.

## Severity ledger

- **P0: none.** No incorrect theorem or promoted open conclusion found.
- **P1: none.** The complete one-layer coverage, collisions, DFA identities,
  exact source ranges, boundary calls, OAE hypothesis, reply indices,
  dependency direction and mex obligations are all supported.
- **P2: scope guard only.** Five remaining noncentral rows is the result
  of this manuscript by itself at the pin. Any separately proved M23
  closure would be a further combined update, not a defect in this
  intermediate frozen statement. c=2 and a pointwise central exclusion
  at larger d remain outside the present conclusion.


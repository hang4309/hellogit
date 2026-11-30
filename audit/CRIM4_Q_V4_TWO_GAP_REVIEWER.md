# Independent review — two-gap suffix after the four-left-one prefix

## Verdict

**APPROVE. P0: 0; P1: 0; P2: 0.**

The submitted proof establishes

\[
G\bigl(P\diamond(d,1^p,0,1^q,0,1)\bigr)=2
\quad(P\in\{D,R,C,A\},\ d\ge5\text{ odd},\ p,q\ge0),
\]

relative to the already-proved inputs at the fixed repository checkpoint.
Its stated exclusion of every internal-right-zero child after S4 follows.
No extension to d=3, a J/E positive-value lift, or the complete X5(4,4)
mex is being approved by this review.

This review was written by a separate reviewer, who did not draft or edit
the submitted proof. No repository file or submitted draft was changed.

## Frozen inputs and procedure

- Repository: `/workspace/scratch/261f044369bd/open-math-research`.
- Actual HEAD: `ab45922aec042178ac06f29c9feb0e1c6838ca04`.
- Draft: `/workspace/scratch/261f044369bd/q_v4_suffix_draft.md`.
- Draft SHA-256, checked before reading:
  `a5c4c360e2573be0544bcc82fa0403466b859d9e97e53ef78ded2adda26f54a4`.
- The repository worktree was clean before review.
- Protocol: adversarial-spec-verification, with independent symbolic code
  executed against the mathematical identities rather than accepting a
  drafter's self-test result.

The reviewer read the actual fixed source statements and their parameter
domains. The older mathematical lemmas were treated as fixed inputs,
not reproved and not tested with old scripts. No SG evaluator, recursive
game tree, finite-parameter sweep, or existing certificate was executed.

## 1. Actual input domains

The imported statements match the tuples and ranges required in the draft:

| Prefix | Needed domains | Verified source at fixed HEAD |
|---|---|---|
| empty | even c>=4, k=1; odd d>=5, k=2; all t>=0 | Old Theorem 4; its larger d+k odd domain contains both |
| S=(1,1) | same two domains | S2 Section 3, equations (3.1), (3.2) |
| D=(2,0) | same two domains | Four Part I Section 2 |
| R=(3,1) | same two domains | Four Part I Section 5 |
| C=(1,1,0,0) | same two domains | Four Part I Section 7 |
| A=(1,1,1,1) | same two domains | Closure Sections 7.1 and 7.2 |

Here `F_(c,k)(t)=(c,1^t,0^k,1)`. In particular, the sole external
suffix reply is the same-prefix `F_(d-1,1)(q)`: d-1 is even and at
least 4. The proof never relies on a general c=2 F family.

The bare Z input is Old Lemma 6.3, and the S-prefixed Z input is S2
Section 5.1, both with all odd d>=5 and arbitrary nonnegative p,q.
The fixed A-prefix F theorem is taken from Closure, not mistakenly
inferred from the still-conditional historical Four Part IV text.

The relevant source paths are:

- `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` (Old).
- `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` (S2).
- `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` (Four).
- `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` (Closure).
- `research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md` (the old odd-d>=5 X_d(4,2) theorem used only in the failed-route discussion).

The evidence artifact records hashes of these exact source files.

## 2. Prefix legality, survival, and finite dependency order

The independent checker labels every E and N in each finite prefix,
deletes each possible first letter, performs leading-N trimming, and
checks that its partner is still present. It then deletes that partner
and checks the resulting word against the claimed contraction. The
suffix is an opaque `U=E...N`, not a finite numerical example.

All **24 possible first prefix-letter deletions** across D,R,C,A pass:

| Prefix | E-pair contraction | N-pair contraction |
|---|---|---|
| D | empty | empty, spill 2 |
| R | S or D | empty, spill 4 |
| C | empty | S or D |
| A | S or C | R, or S with spill 2 |

For E pairing, leading-N trimming cannot delete the surviving E, and
the opaque suffix's final N prevents trailing-E trimming. For N pairing,
an E remains before the paired N after the first deletion. Thus the
mate survives and the reply is one legal deletion from the actual child.
The final prefix N is included, so interface merges are covered.

Every target is earlier in

`{empty,S} < D < {R,C} < A`.

The code checks this strict rank decrease for every ordered pair, and
checks that all spills preserve odd d>=5. There is no hidden induction
on decreasing d; the entire d-domain is established before proceeding
to the next prefix. The finite words also have explicit decompositions
into the already-accepted OAE tiles EE, NN, ENEN.

## 3. Zero/one witnesses and their hypotheses

Dropping the final 1 yields a suffix of boundary length
`d+2p+2q+3`, which is even. It begins with at least EEE and ends
with at least NN, including p=0 and q=0. Old's doubled-ends lemma
gives P, and its initial EE allows the OAE-prefix P preservation.

Decrementing the final 1 gives boundary length `d+2p+2q+4`, which
is odd, with initial EEE and terminal NNN. This is precisely the
protected-ends SG-1 class covered in Four I.1. Its even spills preserve
the same class, so the finite prefix argument cited there applies.
The proof does not apply the more specific Y_d(n) terminal-zero theorem
to an unqualified suffix or assume arbitrary positive-nimber neutrality.

The new checker executes both witness moves and verifies the affine
length identities. The interpretation of the fixed P/SG-1 lemmas is
separately checked by reading their hypotheses.

## 4. Exhaustive suffix classes and unbounded parameters

The review independently derives the possible operations from the grammar

`d | 1^p | zero1 | 1^q | zero2 | final1`.

The positive-coordinate classes are d, a member of the p-run, a member
of the q-run, and final1. The adjacency classes are d/p, d/zero1,
p/p, p/zero1, zero1/q, zero1/zero2, q/q, q/zero2, zero2/final1.
Together with terminal deletion these exhaust the move rules; zero
decrements are illegal.

The checker uses arbitrary nonnegative integer variables and represents
`d=2h+5`. An arbitrary position in a run is exposed as `a+1+b` or an
arbitrary adjacent pair as `a+2+b`. It performs the first move and the
claimed reply on these exposed atoms, then compares normalized symbolic
one-runs. These are identities of free affine block expressions and
cover unbounded p,q; no small-parameter enumeration is used as evidence.

The two possible successors of a decremented variable 1 are checked
separately: another 1, or its old following zero. Merging the newly
created zero with that successor reduces exactly the relevant run count
by one and retains both designated zero gaps.

All five old-zero interface types are separately checked, including:

- d/zero1 when p=0;
- both sides of zero1 when q>0;
- the mutual zero1/zero2 merge at q=0;
- q/zero2 and zero2/final1 when q>0;
- zero2/final1 when q=0 and p>0.

The q=1 boundary at the zero1/q merge is checked explicitly as a
structural case because the reply acts on the newly merged 1 itself.
The p=q=0 branch is exactly the imported F base. In every recursive Z
branch, symbolic subtraction gives `L_source-L_reply=1`; the remaining
branch is the already-valid F_(d-1,1)(q) input. None requires a negative
run length or a two-move reply disguised as one move from the child.

The nested induction is consequently well founded and supplies a
value-2 option from every non-witness child. With the explicit zero and
one options, the mex is 2.

## 5. Claimed consequences and exclusions of scope

For `Y=(1^4,d,1^p,0,1^r)`, r=1 has the one-step central-decrement
reply `A meld F_(d-1,1)(p)`. For r>=2, decrementing the penultimate
tail 1 gives `A meld Z_d(p,r-2)`. Both operations were executed in
the checker with symbolic counts. This proves the exclusion for all
internal right-zero children without a parity assumption on p+r.

The three displayed n=4 applications have the correct tuples. In
particular, the middle one has adjacent zeros and is indeed in the
already-proved F family.

The J/E discussion does not use an unproved E/J lift. At the draft's
odd d>=5 range, the already-proved X_d(4,2)=2 theorem does make
`(1^4,d,2)` unusable as a value-2 reply, since it is an option of that
parent. The terminal-right-merge child of X_d(4,4) drops its final 2
to that old base. The draft correctly leaves other merge and prefix
children unresolved.

## Executed independent evidence

Command actually executed:

`python /workspace/scratch/261f044369bd/scratchreview/v4_suffix_checker.py`

Observed result: **167 checked observations, all symbolic assertions
verified; 24 ordered prefix first deletions.** The observation count is
a record count, not a sampled parameter count or a mathematical
coverage percentage.

- Checker: `scratchreview/v4_suffix_checker.py`.
- Checker SHA-256:
  `2e7bc3185913cb2930134e7066c97a7ccea46941b445af7bd7f4948b5faaded0`.
- Raw evidence: `scratchreview/v4_suffix_evidence.json`.
- Evidence SHA-256:
  `7634fc7db9f236b5e23aebf4a38c22be89a1d9205fa077dff4461f20f68868da`.

This is an independently executed algebraic and structural audit, not a
formalization of SG theory or a re-certification of the fixed old lemmas.

## Final artifact binding

After approval, the final artifact was separately handed off as
`/workspace/scratch/261f044369bd/q_v4_suffix_final.md` with SHA-256
`123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96`.
The reviewer recomputed that hash before reading the difference. The
complete exact diff has one replacement only:

`**Status:** symbolic proof draft for independent review.`

becomes

`**Status:** proved by complete symbolic mex arguments on the stated domains.`

All mathematical content and the fixed-input declaration are unchanged.
The approval above therefore also binds to this exact final artifact.
The already-passed symbolic mathematical checks were not rerun for this
status-only change.

# Independent review — the d=3 endpoint of X_d(4,2)

## Verdict

**APPROVE. P0: 0; P1: 0; P2: 0.**

The submitted endpoint argument proves `G(X_3(4,2))=2` from the
fixed inputs. Combining it with the established odd-d>=5 theorem gives
`G(X_d(4,2))=2` for every odd d>=3. The two stated one-step exclusions
then follow over their claimed domains. The argument does not prove a
general c=2 F family, an S4-prefixed even-c E family, or X_d(4,4).

The reviewer did not draft or repair this proof. Only independent
scratch checker, evidence, and review files were written.

## Frozen handoff

- Repository: `/workspace/scratch/261f044369bd/open-math-research`.
- Fixed and actual HEAD: `ab45922aec042178ac06f29c9feb0e1c6838ca04`.
- Draft: `/workspace/scratch/261f044369bd/q_v4_endpoint_draft.md`.
- SHA-256 verified before reading:
  `a81dfe6d67fb6b764cd582eb06b3e5ae118537277e77fb9b8e317c9a799505ec`.
- Independent protocol: adversarial-spec-verification.

The old source theorems are fixed mathematical inputs. Their actual
statements, tuples, and domains were inspected, without redoing their
proofs or executing any old script. No SG evaluation, recursive option
generation, parameter sweep, or old certificate rerun was used.

## 1. The fixed input is exactly the required C_*

`research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 5,
equation (5.1), proves

`G(1,1,1,1,2,0,1)=2`.

This is a proved fixed composition. The general theorem in that note's
Section 7.1 still begins at even c>=4. The endpoint draft distinguishes
these two facts and never applies the general theorem at c=2.

The same Closure note already records the resulting exclusion of
`(1,1,1,1,3,0,1)` in (5.2). The endpoint draft's repeated single move
to C_* is therefore compatible with an existing fixed conclusion; no
new positive-value formula for that child is being asserted.

## 2. Independent complete option list at the endpoint

The new checker starts from the single fixed tuple

`(1,1,1,1,3,1,1)`.

It applies every positive-coordinate decrement with leading-zero
normalization, every adjacent merge, and final-increment deletion.
These give **7 decrements + 6 merges + 1 final deletion = 14 distinct
children**. Each actual result matches the corresponding row of the
old symbolic table specialized at d=3. In particular there is no
endpoint collision that invalidates a row label or the witness count.

No recursion is used: this is the immediate move list of one requested
endpoint, rather than a computation of its Grundy value.

For the two rows that the old full-base proof handled through the
even-c>=4 Closure contract, the new replies are exactly:

| Row | Actual child | Actual single reply |
|---|---|---|
| 5 | `(1,1,1,1,2,1,1)` | Decrement index 5, counting from zero, to `(1,1,1,1,2,0,1)` |
| 6 | `(1,1,1,1,3,0,1)` | Decrement index 4 to `(1,1,1,1,2,0,1)` |

Both decremented coordinates are positive and both outputs are exactly
C_*. Thus each child has a value-2 option and cannot itself have value
2. No exact SG value for either child is inferred.

## 3. Every other old contract contains d=3

The twelve remaining rows have the following actual inputs:

| Old rows | Fixed source and required domain | Endpoint substitution |
|---|---|---|
| 1,14 | Old's adopted odd-spike P theorem: odd d>=3 and odd outer total | d=3; outer totals 3+2 and 4+1 both equal 5 |
| 2 | FIRST_ZERO_LAST_REPLY statement (2): odd d>=3 | d=3 |
| 3 | SECOND_ZERO_LAST_REPLY statement (1): odd d>=3 | d=3 |
| 4 | LEFT_ZERO_C_REPLY statement (2): odd d>=3 | d=3 |
| 7 | Old Theorem 3: OAE prefix, odd d>=3, odd n>=1 | prefix S4, d=3, n=1 |
| 8 | FIRST_LEFT_MERGE theorem (1): odd d>=3 | d=3 |
| 9,13 | FOUR_LEFT_ONES_TERMINAL_TWO statement: G(1,2,1,d,2)=2 for odd d>=3 | d=3; the stated merge reaches this exact tuple |
| 10 | LAST_LEFT_MERGE_AND_BASE statement (1): G(1,1,2,d,1)=2 for odd d>=3 | d=3; final deletion reaches this exact tuple |
| 11 | THREE_LEFT_ONES_INTERFACE statement (2): X_c(3,2)!=2 for even c>=2 | c=d+1=4 |
| 12 | Closure Section 7.3: X_c(4,b)!=2 for even c>=4 and b>=1 | c=d+1=4, b=1 |

All source files are under `research/CRIM4_Q_*.md`; their full names
and exact SHA-256 hashes are recorded in the evidence JSON.

The review checked these source statements rather than accepting the
draft's domain summary. The three terminal-reply theorems genuinely
include d=3. The old complete-base theorem itself remains restricted
to d>=5, and is used only for that range.

The independent checker also executes the already-stated single replies
at the endpoint in rows 2,3,4,9,10,13, to verify tuple alignment. This
is not a rerun of their old positive-value proofs. Rows 1 and 14 supply
zero, while rows 7 and 8 supply one. Every remaining row is excluded
from value two by an input within its actual domain. Hence the complete
mex is two.

## 4. Unbounded consequences and scope

For the first corollary the checker uses `c=2h+2`, with arbitrary
nonnegative integer h, and performs the single merge of the fifth left
1 with c. Its output is exactly

`(1,1,1,1,2h+3,1,1)=X_(c+1)(4,2)`.

The target parameter is odd and at least 3. This proves the stated
exclusion of `X_c(5,2)` for every even c>=2.

For the second corollary the checker uses `d=2h+3` and decrements the
distinguished 2 in `(1^4,d,2,1)`. The exact output is `X_d(4,2)`.
The reply is legal and has value 2 under the newly completed base.

The failed alternative target `(1^4,d,2)` is indeed a one-move option
of `X_d(4,2)` obtained by merging its last two 1s. Therefore it is not
a value-2 reply anywhere in the new odd-d>=3 range.

These conclusions supply exclusions, not exact values for their
parents. In particular the draft explicitly leaves the other children
of the prospective even-c `(1^4,c,2,1)` equality unclassified. It does
not silently promote one repaired child to an E-family theorem.

The dependency graph has no cycle: fixed C_*, fixed old d>=5 base,
and fixed terminal/interface inputs precede the new d=3 mex; the two
new exclusions follow it. The two-gap Z draft is not an input, and
the Z theorem's own d>=5 range is not extended here.

## Executed checker and evidence

Command actually executed:

`python /workspace/scratch/261f044369bd/scratchreview/v4_endpoint_checker.py`

Observed result: **48 checked observations; all asserted one-step and
domain checks verified; 14 distinct endpoint children.** Positive SG
values are explicitly identified as fixed imported contracts, not
reported as values produced by the checker.

- Checker: `/workspace/scratch/261f044369bd/scratchreview/v4_endpoint_checker.py`.
- Checker SHA-256:
  `124e249e012c7fd5b491569bd13c9310d037f3ffee4ce7bc55a635d1397f2f32`.
- Evidence: `/workspace/scratch/261f044369bd/scratchreview/v4_endpoint_evidence.json`.
- Evidence SHA-256:
  `fc4e579926fc5a50753e740b1da3cb08bb5ecb9c9b872e9c8d0592ad6f8d442f`.

The review approves the mathematical extension relative to the fixed
source theorems. It is an independent executed audit of this extension,
not a formal verification or a re-audit of every older lemma.

## Final artifact binding

The final artifact was separately supplied as
`/workspace/scratch/261f044369bd/q_v4_endpoint_final.md`, SHA-256
`d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd`.
The reviewer recomputed this hash and inspected the complete exact diff.
The only change is the Status line, from “symbolic proof draft for
independent review” to “proved by complete symbolic mex arguments on
the stated domains.” All mathematical content is unchanged.

The approval therefore binds to this final hash as well. The already
passed endpoint mathematical checks were not rerun for this status-only
change.

# Independent review of the R/A v4 proof chain

## Verdict

**APPROVE the mathematical chain on the three frozen author hashes below.**
No P0 or P1 defect was found. No new P2 defect was found in the R or A
drafts. The H/K note's earlier P2 parameter-name typo remains cosmetic.

| Frozen author artifact | SHA-256 |
|---|---|
| H/K replacements | `95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668` |
| R proof | `1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67` |
| A/v4 closure | `f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43` |

Each hash was independently verified before its artifact was read. Fixed
theorems refer exclusively to repository commit
`064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.

The resulting principal conclusion is exactly

`G(X_d(4,4))=2` for every odd `d>=5`,

with the stated one-move corollary

`G(X_c(5,4))!=2` for every even `c>=4`.

The approval also covers the explicitly proved restricted R/A auxiliary
families and the new K/H replacements. It does not establish a general R
strip, the entire four-left-one strip, v4 at d=3, general Q, exact Q=3,
or the staircase conjecture.

This verdict was reached on the author artifacts before examining any
candidate publication headers or status assertions. Publication bindings
are a separate byte-level check.

## Independent method and executed evidence

The reviewer authored none of the three mathematical drafts, made no
repository edits, and did not write a repair to any draft. Established
source statements and their exact domains were read at the fixed commit.
A separate narrow reviewer independently examined source applicability,
protected-end hypotheses, and dependency order, with no blocking finding.

The reviewer wrote and ran the independent portable checker
`check_ra_chain.py`. It accepts explicit repository, proof, and output paths.
The fixed sources are always loaded using `git show` at the recorded commit,
so subsequent status-page changes cannot substitute new theorem content.

Executed command:

```text
python3 /workspace/scratch/261f044369bd/r_reviewer_bM4Cvl/check_ra_chain.py --repo /workspace/scratch/261f044369bd/open-math-research --hk-proof /workspace/scratch/261f044369bd/q_r_replacement_draft.md --r-proof /workspace/scratch/261f044369bd/r_strip_drafter_064d7b7/R_TARGET_PROOF_DRAFT.md --a-proof /workspace/scratch/261f044369bd/m78_reply_drafter/CRIM4_Q_FOUR_LEFT_V4_CLOSURE_DRAFT.md --out /workspace/scratch/261f044369bd/r_reviewer_bM4Cvl/ra
```

The command exited 0. Its observed summary was:

```json
{
  "source_manifest_entries": 18,
  "distinct_child_counts": {
    "R_T1": 10,
    "R_T2": 12,
    "R_NN_W": 8,
    "R_E": 10,
    "R_J": 10,
    "R_X4": 14,
    "A_NN_W": 12,
    "A_E": 14
  },
  "one_step_reply_checks": 57,
  "domain_checks": 29,
  "P_certificates": 35,
  "uniform_T_prefix_EN_fixed_state": 5,
  "A_E_c4_endpoint_parameter": 3,
  "old_v4_ledger_regenerated": false
}
```

The complete observed expressions and operation aliases are in
`ra/ra_observations.json`. The code implements decrement, adjacent merge,
final deletion, and leading-zero trimming directly from the accepted game
rules. It compares independently generated immediate child sets with the
draft's symbolic lists. Parameter expressions are affine in arbitrary
integer h>=0. Potential collisions between different expressions are
solved exactly as affine equalities, including h=0; no parameter values
are swept.

The finite DFA check uses Old Lemma 1's four-state fragment. EE is the
identity on all four states, allowing arbitrary even E runs to be removed
algebraically. The checked states certify P only; state 2 is never
interpreted as Grundy value 2. Positive values enter through reviewed
source statements or the new complete mex arguments, not through P/N
classification alone.

No SG evaluator, recursive game tree, parameter sweep, old test, or CI
was run. The accepted old eighteen-child v4 ledger was not regenerated
or computationally checked. Only its three previously unresolved child
replies were checked as new single-move identities.

## R terminal-two support

The ten-child T(1) and twelve-child T(2) sets are complete and distinct
for arbitrary odd d>=5. All stated P children independently finish at
accepting state 2. The four prefix types are covered for arbitrary t>=0:
the first three pre-spike states are 5; the fourth starts its even spike
from state 8; in either case the spike ends at state 5, EN fixes 5, and
the terminal EEN reaches 2. This verifies an identity for all t, not a
list of sampled t values.

The exceptional R(d,1,1) child is used only with the bound G>=2. Its
final deletion is P, and its final decrement is the specified Old
Theorem 3 suffix with n=1. No exact X value is assumed. For T(2)'s other
exceptional child R(d,1,3), decrementing the last 3 legally reaches the
already established T(1)=1. Both complete mexes therefore give 1 without
depending on the desired R X-at-four theorem.

## Short R E and J

Both short families have ten distinct children. The four prefix replies
were checked literally, including the prefix/suffix interface. They land
in fixed S, D, or bare E/J targets; the bare target's initial parameter
is increased by four. Those domains are preserved.

All remaining suffix replies were checked as one move. R E uses H_(c-1),
R F_(c,1)(0), U_(c+2), and K_c. At c=4 these targets are H_3, R F_4,
U_6, and K_4, all valid. R J uses the even R F parameter d+1, the odd
R F parameter d, and H_d; d=5 is in every required domain.

R E's SG-1 witness R(c,2,0) has odd length c+11 and ends in exactly NN.
The direct independent check finds eight distinct immediate children and
certifies all eight P. The final merge and final deletion coincide at
R(c,2). Thus the argument correctly handles both exceptional terminal-N
deletions; it does not invoke an NNN-only corollary on an NN word.

R J's SG-1 witness has initial EEE, terminal NNN, and odd length d+12.
Its SG-0 witness has initial EE, terminal NN, and even length d+11.
Those protected-end hypotheses hold for the complete words, without
assuming arbitrary positive-nimber preservation by an OAE prefix.

## Complete R X-at-four mex

All fourteen displayed children equal the independently generated
seven decrements, six merges, and final deletion. They remain distinct
at d=5 and throughout the affine domain.

The eleven claimed single-move SG-2 replies are legal. The three other
rows are the P final deletion, the specified SG-1 final decrement, and
the new SG-1 T(2) child. Consequently zero and one occur and every child
avoids two. The two genuinely new merge replies land in short R J_d
and short R E_(d+1); their theorems have already been proved independently
of this parent.

The fixed F parameters are d-1>=4 even and d+1>=6 even; the Z and odd F
parameter is d>=5; the bare X shift is d+4>=9 odd; and the S/D strips
are invoked only at n=4. There is no domain leakage at the selected d=5.

## Restricted A NN support and A E

The W_c suffix has four distinct child types. The last type (c,2) is
produced by both final-zero deletion and merging the final 2/0. All four
are EE-initial and P, so the accepted OAE P-preservation theorem applies.

For R W, the four prefix replies land in fixed bare/S/D W values. For
A W, its eight prefix replies land in fixed S/C W values or the preceding
R W theorem. The complete A W position has twelve distinct children;
every prefix child avoids one by a valid reply, and every suffix child
is P. This proves precisely the restricted A W_c=1 assertion. No general
positive-value prefix principle is introduced.

The A E table has fourteen distinct immediate children, including all
eight prefix operations and all six suffix operations. All twelve
claimed SG-2 replies were independently checked, including leading-zero
trimming after either of the first two left decrements.

The central-decrement child replies by decrementing its distinguished
2, reaching X_(c-1)(4,2). At c=4 this is the independently established
endpoint X_3(4,2)=2. At c>=6 it lies in the old odd-d>=5 base theorem.
The rejected final-deletion shortcut is not used. The other calls have
even c>=4, even shifted c+2>=6, or the same restricted W_c domain.
The actual zero and one children complete the mex at 2.

## Assembly and dependency boundary

The three formerly open v4 children now have these verified one-move
replies:

- M1,2 and M2,3 both merge to R(d,1^4), proved 2 for odd d>=5;
- M7,8 merges d with its following 1 to A(d+1,2,1), proved 2 since
  d+1 is even and at least 6.

The accepted fifteen exclusions and zero/one witnesses then imply
X_d(4,4)=2. The new corollary merges the fifth left 1 of X_c(5,4) with
c, reaching X_(c+1)(4,4), in its valid odd parameter domain.

The dependency order checked is fixed inputs, H/K, R T/W and short R
E/J, R X4, A W, A E, the three v4 replies, the v4 conclusion, and the
corollary. R/A W depend only on fixed inputs and finite prefix contraction.
A E uses R E and fixed v=2, never R X4 or A X4. No desired conclusion
is used as an input to itself.

## Findings

- **P0: none observed.** The new tables, source domains, protected ends,
  and dependency structure support the stated claims.
- **P1: none observed.** No reliable scoped bypass or evidence deficiency
  remains in the reviewed proof chain.
- **P2: no new issue in R/A.** The separately recorded H/K parameter-name
  typo is cosmetic and does not alter its verified composition.

The code is a bounded symbolic transcription and legality audit, not a
formal proof assistant or an independent reproof of the accepted source
theorems. The mathematical approval rests on the complete argument plus
these executed obligations, with the old theorems and old v4 criterion
explicitly retained as inputs.

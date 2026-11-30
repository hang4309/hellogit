# Independent verification: the M6,7 central merge

## Verdict and scope

**APPROVE the mathematical correction and the delivered scope changes listed below. No P0, P1, or P2 defect found.** Final proof binding is complete.

This verifier started from the frozen draft and the named source files only. No other reviewer's mathematical reasoning, author checker, or old conversation was consulted. The later scope check inspected only changed metadata/reproduction instructions in the historical audit index, not its original review body. No repository file was edited. The existing theorem statements were accepted as fixed inputs; their proofs were not rerun or independently reproved.

The repository HEAD observed before source inspection was `58318f773fc9d1d340ce6a120122b224ab9d7089`. To prevent concurrent working-tree edits from changing the baseline, every source below was obtained with `git show <that commit>:<path>`, then hashed before inspection.

## Frozen input and actual source hashes

The draft at `/workspace/scratch/261f044369bd/q_m67_correction_draft.md` was hashed **before it was read**. Its actual SHA-256 exactly matched the supplied value:

`045a79072ae127149fe7a77ac4df335294aeb353c9fac3d69070305fd89bbe74`

| Fixed source, relative to the repository | Actual SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| research/CRIM4_Q_FOUR_LEFT_BASE_D3.md | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md | `4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1` |
| research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md | `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd` |
| research/CRIM4_Q_DC_PREFIX_X_STRIPS.md | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |

## Decisive check

Section 2 of the composition-game source permits merging any adjacent pair of increments into their sum. In

\[
B_d=(1,1,1,1,d,2,1,1),
\]

coordinates 5 and 6 are adjacent, so one legal move gives

\[
B_d\longrightarrow(1,1,1,1,d+2,1,1)=X_{d+2}(4,2).
\]

No trimming, additional move, or changed prefix is involved. A single inline symbolic tuple calculation, using an indeterminate `d`, produced the displayed target and returned exact equality with the expected tuple. It did not evaluate any SG value, enumerate any parameter values, or invoke an existing checker.

The old base note, equation (2) and Section 4, states `G(X_e(4,2))=2` for odd `e>=5`. Substitution `e=d+2` therefore already proves `G(B_d)!=2` for every odd `d>=3`, including the entire current frontier `d>=5`. In particular `B_5` reaches `X_7(4,2)=2`.

The endpoint note, equation (1), explicitly extends the existing base to odd `e>=3`. It supplies precisely the additional source case `d=1`, whose target is `X_3(4,2)`. Thus the draft's stated exclusion holds for every odd `d>=1`. The logical step is the defining mex property: a position cannot have the same SG value as one of its options. No exact value of `B_d` follows.

## Complete eighteen-child ledger

Section 3 of the fixed v=4 reduction contains nine decrement rows, eight adjacent-merge rows, and one final-deletion row. M6,7 is exactly `B_d`; its newly supplied reply changes its classification without changing this list.

On the unchanged domain of odd `d>=5`, the fourteen previously established exclusions remain inputs and M6,7 adds one. Thus there are **fifteen closed rows and three remaining exclusions**:

| Remaining row | Child whose exclusion is still needed |
|---|---|
| M1,2 | `(2,1,1,d,1,1,1,1)` |
| M2,3 | `(1,2,1,d,1,1,1,1)` |
| M7,8 | `(1,1,1,1,d,1,2,1)` |

The existing zero witness (D1 or final deletion) and one witness (D9) are unaffected. Consequently, for each odd `d>=5`, the parent's value is 2 if and only if all three remaining exclusions hold. The correction alone does not establish that parent value.

The subtotal attribution also checks: the old-source rows are D1, D2, D5, D7, D8, D9, M3,4, M4,5, M5,6, M6,7, M8,9, and final deletion, making twelve. The Z input supplies D6; the C input supplies D3 and D4. Hence `12+1+2=15`.

## Limits

The Z note's equations (1)-(2) still require odd `d>=5`; the D/C strip note's equation (1) still requires odd `d>=5` and even `n>=4`. The wider domain of this one exclusion does not lower the domain of the combined v=4 reduction. Its former J reply target acquires no positive-value theorem from this argument. The R and E candidate targets remain unproved, and all three remaining exclusions remain unresolved in the fixed ledger.

This verification is limited to the move identity, theorem-domain substitution, and resulting status/count correction. It contains no SG recursion, parameter sweep, old-test execution, reproof of the accepted inputs, or claim about the general u=4 strip, general Q exclusion, or staircase theorem.

## Final artifact binding

Both `/workspace/scratch/261f044369bd/q_m67_correction_final.md` and its publication copy `research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md` were hashed before inspection and matched the announced SHA-256:

`ea15228d5ef25c17dc8f8ffde8f9797dc8173fea3d9c8fb65db2ac6bdcc0fb9d`

The observed diff from the reviewed draft changes exactly one line: `**Status:** symbolic proof draft for independent review.` becomes `**Status:** proved by one legal merge and the established v=2 base.` No mathematical text changes. The verdict therefore binds to the delivered final proof.

## Limited status and scope check

The following current artifacts were hashed before their changed lines were inspected against commit `58318f773fc9d1d340ce6a120122b224ab9d7089`. All actual hashes matched the supplied values; immutable local snapshots were used for the comparisons.

| Artifact | Actual current SHA-256 |
|---|---|
| research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md | `b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c` |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | `10d1b2689216efc7db686aa4ac30b8fa8708a00b120e525b765c4c634960d1ac` |
| research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md | `33e1148c3c85e7f71d29a5c76e6ec29aff4ae480f48792046353ba2ca0c8cba0` |
| research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md | `36596058e322e7040797db50e398883b42584ab3a825c9a897b8b0ec60274cf0` |
| audit/CRIM4_Q_V4_PROGRESS_REVIEW.md | `299926a97693703dbe13c95c9528864cd50c6ddb35e6ffa582e0babfa430e2e5` |
| q_m67_handoff_prefix.md, outside the repository | `644f8d3b598287c36e263f2df8d8e6877d554e0f426e687ea142d5f2368b1f50` |

These changes consistently state fifteen closed rows, the same three residual exclusions, and the unchanged odd-`d>=5` frontier. They remove the J candidate as an obligation for M6,7 without claiming its target value. The family note makes Section 16 current and identifies Section 15's four-child ledger as historical; the plan and boundary note point to Section 16. The current table changes only the M6,7 classification among its eighteen rows. No old row was reverified in this scope check.

The audit index now directs historical reproduction to extract the reduction at `ced35bb71c8fa1f4bea18d555b0611d37235afc1` into `/tmp/crim4_q_v4_reduction_at_ced35bb.md` and explicitly pass that file through `--reduction`. Hashing that Git object produced `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd`, exactly the original reduction hash recorded above. The commands and old checkers were not executed or otherwise certified.

The handoff prefix's mathematical scope is consistent with this verdict. Its external PR/mail observations are the root author's responsibility and were not independently verified. Replacement of `__MATH_SHA__`/`__MATH_SHORT__`, the final concatenation, and preservation of its historical tail remain root integration checks; this report binds to the exact prefix hash above. No additional mathematical execution was performed for final binding or the scope check.

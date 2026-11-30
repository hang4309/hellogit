# Independent mathematical review: Q D8

## Verdict and exact scope

**ACCEPT for the stated mathematical scope.** No P0 or P1 defect was
found in either frozen manuscript. The two proofs together establish

\[
G(1^6,d,0,1)=1\qquad\text{for every odd }d\ge3.
\]

The main manuscript proves this for odd `d>=5` and proves its sixteen
new terminal-zero support families for odd `d>=3`. The endpoint
manuscript separately proves `G(1^6,2,0,0)=1`. Its actual one-move
reply closes the remaining central child of K3. The old theorem with
even parameter `c>=4` is never used at `c=2`.

This closes only original-parent D8. It does not establish the value
of the original parent `X_d(6,2)`, original-parent D7 at d=3, general
Q, or the staircase conjecture. In the inherited parent ledger, odd
`d>=5` consequently has eleven closed exclusions and seven remaining:
D3, D4, D5, D6, M23, M34, M45. At d=3 there are ten closed and eight
remaining, with D7 additionally open.

One nonblocking P2 formatting finding remains in the frozen main
manuscript: Appendix A and Appendix B each contain a blank line
between a Markdown table delimiter row and its first data row.
Those two gaps break GitHub-flavored Markdown table rendering. They
do not alter the mathematical claims. Publication may remove these
two gaps, retaining the exact frozen object and an explicit diff.

## Role separation and fixed identities

This reviewer did not draft either proof, use the authors' checkers,
inspect author checker output as evidence, or inspect a draft before
its hash-bound handoff. Each manuscript hash was verified before
reading, then the exact bytes were copied into `frozen/`.

Fixed accepted mathematical checkpoint:
`b0d32b10887aee19d98c3dde1443591f208e63d5`.
The checkout HEAD matched this checkpoint and was initially clean.

| Frozen object | SHA-256 |
|---|---|
| `CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md` | `222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1` |
| `CRIM4_Q_SIX_LEFT_D8_D3_ENDPOINT.md` | `5533bd729bd95ab99fbf0ab51463e54c0d11ab828ae9c7eef45157040ae0c4a4` |

The handoff observations are preserved in `odd_handoff.json` and
`endpoint_handoff.json`. The exact accepted-source hashes in each
manuscript were independently matched to `git show` at the fixed
checkpoint. The P/N transition array was transcribed independently
and matched against the accepted source's literal data by AST literal
inspection. The old program was neither imported nor executed.

## Inherited domain review

The preliminary `INHERITED_SCOPE_REVIEW.md` records the source-bound
review before new drafts were opened. It found no scoped inherited
P0/P1 blocker and identified the required c=2 separation explicitly.

The accepted Central R2 Section 5 table has 17 raw K operations,
16 distinct children, seven P children and nine non-P children.
The sole duplicate pair is M78/M89. This was independently checked
for all odd `d>=3` by exact affine equality and DFA fixed points.

The five-left theorem gives `G(1^5,d,0)=1` at every odd `d>=3`;
its independent d=1 induction base and its stated independence from
the even interface were read. Central R2 Section 2.1 gives the
protected suffix lift only for even `c>=4`. Its use with the OAE
prefix S6 and `c=d-1` is valid precisely at odd `d>=5` in this proof.

The separate endpoint inputs were also read at the fixed checkpoint:
Two Left Ones Section 1 gives the specific S2 all-P suffix lift, with
all children of both W and W+2 required to be P and still EE-initial;
Four Left Ones Base Closure Sections 2 and 4 give the fixed values
T2, TR and T4. These are actual stated values, not extrapolated
parameters or numerical certificates.

Live GitHub and authorized personal-notification checks belong to
the parent's separate external-status record. This mathematical
report does not represent those checks as independently performed
by this reviewer.

## Main odd-parameter proof

The complete manuscript was read, including every support table,
reply, DFA profile, accepted input and domain statement. The sixteen
new supports occur in the order

`J1, J0, J2, R0, R1, R2, R3, H1, H2, H3, H4, A, B, C, U, V`.

Every newly introduced support dependency points strictly backward
in that list. Other reply values come from one of the exact accepted
inputs or from the protected-end corollary. No induction in d or
assumption concerning K is used in this finite dependency chain.

The source identity that could otherwise have been easy to confuse
was checked directly: First Merge Section 3.1 equation (5) gives
`J3=(2,1,1,1,d,0,0)` and `J4=(2,1,1,1,1,d,0,0)`, both SG 1 for
odd `d>=3`. They are the exact targets used by the new proof.
Their accepted short arguments do not assume the new D8 result.

For all seven kinds of reply invoking Old Corollary 1.1, the whole
target word starts with at least EEE, ends in NNN and has odd length
across the full odd domain. This is a direct use of that corollary,
not an arbitrary positive-value preservation claim under meld.

The independent checker reads the frozen manuscript's stated tables
and reconstructs all legal one-step operations from each named
parent using the composition rules. It verifies each asserted target,
including leading-zero trimming and preservation of trailing zeros.
It then applies only the prescribed reply to each non-P child; it
does not expand those children's full option sets.

The 17 named parents, including K, have 197 raw operations and 154
distinct displayed children in total. All 36 displayed non-P replies
are legal and terminate at an earlier support or a correctly scoped
accepted value. For each family, all pairs of different displayed
rows were compared by solving their affine coordinate equations
over `d=m+2h`, `h>=0`. No unlisted endpoint collision was found.

All 27 DFA profiles were independently reconstructed from their
actual child words. Each profile has the stated prefix state, exact
seed, exact EE fixed point, tail and terminal state. Hence its
classification holds for every nonnegative h. This proves the
infinite P claims and does not extrapolate finite parameter samples.
Rejecting states are used only as the non-P classification; their
exclusion of SG 1 comes from the legal reply proofs.

K has seven P children and nine children with SG-1 replies. The
central reply uses the accepted protected-even target at
`c=d-1>=4`. Thus K has a zero option and no option of value one,
which gives the claimed mex 1 for odd `d>=5`.

## Separate d=3 endpoint

The endpoint proof establishes the fixed support
`J=(1^6,2,0,0)` via its conjugate `T6=(3,0,1^6)`.
The conjugation is literal boundary reversal with E/N exchanged;
both the whole words and their distinct one-step option boards were
checked. J has 16 raw operations and T6 has 15, but both have 14
distinct option boards, and conjugation gives exactly the same set.
The differing raw counts are correctly explained by duplicate
increment moves.

The six named H supports have odd word length 13, begin EEE and
end with exactly NN. Every non-final-N deletion leaves protected
EE/NN ends at even length. The common final-N deletion target in
each case has the exact accepting DFA block trace shown in the
manuscript. The narrow checker independently reconstructs every
one-step child of these six named supports and confirms the same
all-P conclusion. No positive value is inferred from a rejecting
state.

A and B each have 11 operations and ten distinct children. T6 has
15 operations and 14 distinct children. Each list is complete and
has only the declared M12/M23 duplicate. Their 17 non-P-child
replies collectively use accepted T2/TR/T4, the six preceding H
supports, the protected-end corollary, and three specifically
justified paired-zero targets:

- PL is conjugate to `(1^4,4,0,0)`. The accepted protected-even
  lift is applied at actual `c=4`, with the OAE S4 prefix.
- PM is conjugate to S2 meld `W=(3,1,2,0,0)`. Both W and W+2
  have odd length, EEE/NNN ends and therefore all children P and
  EE-initial. These are exactly the accepted S2 lift hypotheses.
- PR itself has odd length with EEE/NNN ends.

This dependency chain is acyclic. T6 has P options and every other
child has an SG-1 reply, giving T6=1 and therefore J=1. The final
coordinate decrement of `C=(1^6,2,0,1)` is the actual move C to J,
so C is not SG 1.

For the combined K3 conclusion, the other eight non-P replies use
the main manuscript's support families and the accepted Z/J4
values, all of whose domains include odd d=3. The same complete K
ledger therefore has seven P children and nine legal SG-1 replies
at d=3. The independent endpoint checker also binds these literal
K3 replies. This is a separate fixed endpoint argument, not use of
the old c>=4 theorem at c=2.

## Actual independent executions

Every checker below was newly written by this reviewer and actually
executed. All three executions returned exit code 0 with empty
stderr on their first run. No failed mathematical run or corrected
checker version is omitted. Counts are transcription diagnostics,
not measures of proof quality.

| Reviewer program | SHA-256 | Evidence prefix |
|---|---|---|
| `review_k_ledger.py` | `2ea739698ff565227509d242a57737c4327a1acf6ba13ecc4ee71a51659102a0` | `k_ledger` |
| `review_odd_frozen.py` | `c58fa621eab9bd73b049bad672f509bd1240722d0f92575eb48917f3364c62c4` | `odd_frozen` |
| `review_endpoint_frozen.py` | `624e99c0b0b26216f3615d53e60924bed4f5d86ac9e8d8208923000c433ea936` | `endpoint_frozen` |

For each prefix, `.execution.json` gives the actual command, exit
code and executable/helper/output hashes; `.stdout.txt` and
`.stderr.txt` preserve raw observations. The corresponding
`*_observations.json` preserves the exact row-level evidence.
The scripts were run with this review directory beside the fixed
`open-math-research` checkout; their source checks use git objects
at b0d32b, not mutable unpinned mathematical inputs.

There was no SG evaluator, SG recursion, game-tree expansion,
parameter sampling or sweep, old checker/test/certificate execution,
or CI run. This is independent model review of a symbolic proof,
not a Lean formalization or an assertion of external peer review.

## Publication boundary

This verdict seals the two frozen mathematical objects only.
Publication binding is a separate later operation and must preserve
their mathematical bodies, record the two table-gap repairs and
any status/navigation edits explicitly, bind the review evidence,
and verify the new root HANDOFF's exact domain-sensitive parent
ledger. The inherited root historical tail must retain its 17,004
bytes and SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
The sealed mathematics needs no rerun for those packaging checks.

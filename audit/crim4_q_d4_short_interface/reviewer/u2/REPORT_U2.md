# Independent Reviewer judgment: U2 obstruction and short A refutation

## Verdict and frozen binding

**APPROVE the frozen mathematical manuscript within its stated scope. P0: none. P1: none.**

Input: `CRIM4_Q_D4_U2_OBSTRUCTION.md`, SHA-256
`38e3397e8e8b4b283e7c588f7218680ccd9862cb3725b5191381f8b26f235a3f`.
The hash was verified before the manuscript was read.

Mathematical dependencies: frozen U1 object
`a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02`
and frozen odd-gap object
`c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b`.
Old sources are the declared exact blobs at
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
My U1 mathematical judgment was sealed before I opened U2. I did not read the new author's programs, outputs, provenance or another new review. I did not edit the manuscript. This judgment is sealed before opening the next Cgap draft.

## Accepted scope

The new E theorem is correct:

`E(c)=(1,0,0,0,1,c)` has value 2 for odd c and 0 for even c, for every c>=0.

The new V theorem is correct:

`V(c)=(1,0,0,0,1,c,1)` has value 1 for every even c>=2.

For every odd d>=3, U2's literal D4 move reaches V(d-1), so U2 differs from one. Together with the already reviewed U1 exclusion and the separately accepted old two-condition Bgap equivalence, **Bgap has value exactly one**. Three actual A moves provide values 0,1,2, proving **A>=3**, with no exact A value asserted. This refutes the short A=1 candidate and leaves original D4 and the original parent unresolved.

## Independent reconstruction

My checker was written for this review and generated all legal one-step moves from affine tuples, retained internal/final zeros and trimmed leading zeros only. It compared the generated duplicate groups with the frozen manuscript's parsed tables and solved every distinct-row affine equality over the stated domains.

| Table | Domain | Raw operations | Distinct rows | Pair obligations |
|---|---|---:|---:|---:|
| E | integer c>=1 | 9 | 6 | 15 |
| V | even integer c>=2 | 11 | 8 | 28 |

All groups agree and no extra boundary collision exists. The collision proof uses length differences and exact coordinate equations, intersected with the integer/parity/lower-bound domains; it does not sample parameters.

For the actual E0 base I independently reconstructed row lengths `(1,1,1,1,2,2)`, transposed them to bottom-to-top `(2,6)`, and recovered conjugate increments `(2,4)`. The accepted S2 positive-even two-row contract gives zero. This preserves the actual final zero and does not confuse E0 with deleting the last coordinate.

The odd symbolic E step, including c=1, has child values `0,0,0,1,0,3`, mex 2. The positive-even step has `3,3,2,2,3,3`, mex 0. Every same-family use is precisely E(c-1), including E0 at the first step. The hook, I and H contracts and their full domains were read from the actual S2/Four sources. This proves E by ordinary induction without a new conjectural base.

V's exact-value rows are K(c)=2, F4(c)=2, F3(c+1)=2, E(c+1)=2 and E(c)=0. Its three other rows have independently performed replies:

- the odd predecessor's D1 trims to K(c-1)=1, with c-1>=1 odd;
- the terminal-zero child's D1 trims to L(c)=1, retaining its final zero;
- the common zero-merge child's local D4 reaches F3(c)=1.

Every reply is child-local and legal. The complete V option set contains zero and omits one, so mex is one. No V induction, V odd value, or earlier false U2 seed flag is needed. At c=2 the only reduced odd old parameter is exactly 1, which is inside the accepted K theorem; all F3/F4/E calls are in their proved domains.

I rebuilt all eight printed V DFA identities directly from their exact child tuples and literal transition data. Every prefix, q, exponent, r, EE(r), tail and final state matches. All eight displayed r values are actually EE-fixed. Only the drop row is P, ending at state 2. These calculations corroborate zero/nonzero only and do not assign positive nimbers.

## Consequences and direction checks

U2's D4 reaches exactly `(1,0,0,0,1,d-1,1)`. The transformation keeps the first coordinate positive and preserves all internal zeros. Odd d>=3 implies even c=d-1>=2, including the d=3 -> V2 endpoint.

The old iff has the direction `Bgap=1 iff (U1!=1 and U2!=1)`. Both inequalities are now established, so its right side is true. The conclusion is Bgap=1, not Bgap!=1. The latter was the failed short A route's requirement.

For A=(1,1,0,1,1,d,1), I performed the three named witnesses:

| Operation | Exact child | Value |
|---|---|---:|
| M23 | (1,1,1,1,d,1) | 0 |
| D2 | (1,0,0,1,1,d,1) | 1 |
| drop | (1,1,0,1,1,d) | 2 |

The zero child's exact word has prefix `(EN)^4`, q=10, odd seed r=4 at d=3, EE(4)=4 and tail NEN ending at accepting state 2. The last child is the accepted OldB theorem for every odd d>=3. These three legal values prove A>=3 regardless of any other A option, without needing a Cgap value or a complete exact A computation.

The dependency order is accepted sources -> E; accepted sources plus E and frozen U1 F3/F4 -> V; V -> U2 exclusion; U1 exclusion plus U2 exclusion plus old odd-gap iff -> Bgap=1; and Bgap plus accepted DFA/OldB -> A>=3. There is no backward assumption or cycle.

## Evidence, severity and limits

`runs/symbolic_review_01` preserves the executed source, full stdout/stderr and numeric exit status. This new checker had one actual mathematical execution, exit 0 with empty stderr. `EVIDENCE.json` contains the generated tables, all 43 pair obligations, base conjugation, two general parity steps, exact reply identities, all V DFA identities and A witnesses. Accepted-source hashes and frozen mathematical input identities were checked inside the recorded invocation as well as before reading.

No SG evaluator, recursive game-tree search, parameter sweep, old mathematical program/test/certificate, or CI ran. A finite mex is computed only from the six analytically supplied E option values, never from a game-position evaluator. The A claim is a lower bound from three witnesses.

**P2:** author execution-history statements remain outside the mathematical review input policy. This judgment covers the frozen mathematics and my own records. It is conditional on the separate acceptance of the bound U1 and odd-gap premises and cannot be transferred to rewritten bytes without rebinding.

No mathematical correction is requested. Original D4 remains open, and a move to A of unspecified value at least three gives no no-one or no-two certificate by itself.

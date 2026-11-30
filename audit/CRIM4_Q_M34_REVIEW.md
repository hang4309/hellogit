# Q original M34: independent mathematical review and publication binding

## 1. Accepted result and exact boundary

At fixed accepted input
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`, the separately frozen
main and terminal-support manuscripts have independent Reviewer
and fresh-context Verifier acceptance for their stated scopes.

For every odd integer d>=3, the new [main proof](../research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md)
establishes

$$G(1,2,1,1,d,1)=G(1,1,2,1,1,d,1,1)=1.$$

The latter tuple is exactly original M34 of X_d(6,2)=(1^6,d,1,1).
This closes only that original-parent exclusion of value 2. The
parent SG=2, general Q exclusion, exact Q=3 and the staircase
conclusion remain unproved. This is independent model review of
symbolic mathematics conditional on the fixed accepted input
theorems; it is not CRIM Lean formalization.

The [terminal note](../research/CRIM4_Q_M34_TERMINAL_SUPPORTS.md)
independently proves SG 1 for the four precise tuples
(4,2,d,1,0), (1,1,2,2,d,1,0), (1,3,1,1,d,0,1), and
(1,0,2,1,1,d,1,0), on odd d>=3. It also proves
G(1,2,2,d,1,0)!=1 by the actual D1 trim to the old specified
target (2,2,d,1,0)=1. There is no reverse edge to the longer Z
and no mutual circular dependence.

## 2. Frozen mathematical objects and separate judgments

| Frozen object | SHA-256 |
|---|---|
| `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md` | `97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8` |
| `CRIM4_Q_M34_TERMINAL_SUPPORTS.md` | `4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25` |

Every independent intake verified the supplied hash before reading
the mathematical object. The exact author objects are preserved in
`crim4_q_m34/frozen/`. The two roles wrote their own narrow
checkers and did not use author outputs as proof acceptance.

| Independent role and scope | Sealed report | Report SHA-256 |
|---|---|---|
| Reviewer, terminal support | [Auxiliary review](crim4_q_m34/reviewer/AUXILIARY_REVIEW.md) | `81fb7f3f408faf62d3bf6b41f69a4b7c1106477a32b8fe5f96e3cf2e0ba85ca5` |
| Reviewer, main proof | [Main review](crim4_q_m34/reviewer/MAIN_REVIEW.md) | `9a8a07ba6ff6224ad13327ba9fd179b278e0b7569ae2143ab0ab369e9f2c0b54` |
| Fresh-context Verifier, terminal support | [Support verification](crim4_q_m34/verifier/SUPPORT_VERIFIER_REPORT.md) | `35322647d39d08267d662fa5de92ebb3c6b2efcfeee40b464db76d16f09be53f` |
| Fresh-context Verifier, main proof | [Main verification](crim4_q_m34/verifier/main/MAIN_VERIFIER_REPORT.md) | `2f285e6318e84d987e52fede5da0f5ea562aa9789b9192c944b1f2bd785edbc5` |

The [accepted-report gate](crim4_q_m34/accepted_reports.json)
records the exact role, object and report bindings. Each role first
sealed its own auxiliary decision, then reused that unchanged
decision while reviewing the main proof. The Verifier was started
without inherited conversation history; its later main pass had
its own previous support verification as an explicit dependency.
Neither role read the other's new judgment or the authors' new
checkers, outputs or provenance before its mathematical decisions.
Their later publication-only access is a separately recorded phase.

## 3. What the independent checks establish

Both roles reconstruct the legal moves from the accepted rules:
positive coordinate decrement, leading-zero trimming only,
adjacent merge and final deletion. They keep internal and terminal
zeros until an actual move removes them. Equality of affine tuple
rows is solved over the complete parity/lower-bound domain, rather
than checked at sampled parameter values.

The complete source tables have these counts:

| Table group | Raw operations | Different successors | P | N | Distinct-row collision obligations |
|---|---:|---:|---:|---:|---:|
| Four terminal supports R,Z,U,V | 49 | 44 | 36 | 8 | 226 |
| Nine main tables H,J0,J,Eshort,B,F,P,A,L | 81 | 78 | 38 | 40 | 351 |

The Verifier additionally reconstructed the actual P1 base as a
fixed eight-child table and checked its 28 pair obligations. Its
main record therefore reports 379 total comparisons. This extra
base is not a sample used to infer a parameter formula. The
Reviewer reports its own actual coverage and execution history
separately; count conventions are not used as interchangeable
claims about what each checker ran.

For every variable P/N row, the checker derives its literal
prefix, finite seed, EE fixed point and final tail from its tuple.
The identity at t=t0+2k proves the final state for all k>=0.
Rejecting DFA states are never assigned a positive nimber. Exact
positive values come from the cited old contracts or the new
complete mex arguments. All 57 main tabulated profiles and the
eight J0 literal words are checked in the Verifier record, together
with Eshort's independently derived profiles and 47 precise
source/new-contract invocations.

The main interfaces have especially simple complete mex conclusions:

| Interface | P rows | Other rows |
|---|---|---|
| A=(1,2,1,1,d,1) | D2,D3,D5,M45: four zeros | Eight literal SG-1 replies exclude one |
| L=(1,1,2,1,1,d,1,1) | D3,D4,D6,D8,M56,M78: six zeros | Ten literal SG-1 replies exclude one |

Zero occurs and one is absent from each complete option set, so
both mex values are one. The short A is proved before either
endpoint child of L uses it. L's D1 child drops its last 1 to A;
L's drop child decrements its first 1 and trims to A.

## 4. Endpoint, source and dependency challenges

The proofs need two explicit new inductions. J_c=(1,3,1,c,1)
starts from the actual J0=(1,3,1,0,1), and its rank c/2 strictly
decreases. P_d=(3,2,d,1) starts from the actual P1=(3,2,1,1),
and its rank (d-1)/2 strictly decreases. The special P1 reply
uses F=(5,0,1)=1 and Old Y5(1), never a Bare theorem whose odd
parameter lower bound is 3 at parameter 1.

At d=3, J2 uses J0 and P3 uses P1. H_c=(4,1,c,0) and
Eshort_c=(3,1,1,c) prove their own even c=2 endpoints. The old
five-left even interface is used only at c=d+1>=4. The D8 note's
specific U support is explicitly proved on odd d>=3 even though
that note's main K theorem was initially restricted to d>=5.
The source contracts were checked at the exact tuple and theorem
location, rather than inherited from the title or a family name.

The OAE prefix is precisely (1,1,3,1), with top rows (6,5,2,1),
left column heights (4,3,2,2,2,1), and word ENEN|EE|ENEN.
The suffix is exactly Y_d(1)=(d,1,0), inside Old Theorem 3.
No arbitrary positive-value suffix-preservation rule is used.

The new terminal U reply from L's M23 child uses its **D6,
decrementing the penultimate 1**. A final-coordinate decrement
would be a different tuple. The fixed-prefix old support used
after L's M12 is its specific (2,2,1,1) prefix theorem, not an
assumed arbitrary OAE lift. Every one of these operations is a
single legal child-local move.

Dependencies point from accepted sources to the independent short
and terminal supports, then A, then L. The only self-family
references strictly decrease their stated nonnegative rank.
No new support assumes A, L, the original parent, or another open
original-parent row. The old rejected I_d=(1^5,d,1)=1 route is
not used.

## 5. Actual failures and role provenance remain visible

The archives retain source versions, original output, exit status,
timestamps and hashes for every mathematical execution, including
failed attempts. A successful record wrapper is not treated as
success of a failed inner checker.

- [Main-author provenance](crim4_q_m34/author/main/AUTHOR_PROVENANCE.md)
  retains six actual successful named-family program runs and the
  rejected or unused short routes. The exploratory (4,1,d) argument
  is explicitly not promoted as an independently reviewed theorem.
  Its initial source-path lookup failure and prefreeze prose
  corrections are also disclosed.
- [Terminal-author provenance](crim4_q_m34/author/terminal/AUTHOR_PROVENANCE.md)
  retains two actual successful runs and its prefreeze all-P mex
  wording and two-leading-zero trimming corrections.
- [Root-author provenance](crim4_q_m34/author/root_short_supports/AUTHOR_PROVENANCE.md)
  retains one successful Eshort check and three actual odd-reply
  attempts. The first two odd attempts failed on drafted rejecting
  state labels: F D1 and P M12/M23 should end at state 8, not 5.
  The final frozen text and final run use the corrected states.
  These were actual assertion failures; neither changed P/N,
  a legal reply or the mex argument, but neither is hidden.
- The Reviewer's auxiliary checker ran once successfully. Its
  first main checker attempt stopped on a LaTeX-versus-ASCII
  literal comparison (`d\ge3` versus `d>=3`). The failed source
  and transcript remain, followed by its separately frozen
  corrected execution. The full exact sequence is in its main
  report and run directories.
- The Verifier retained its initial failed AST extractor: it
  rejected the old `frozenset` literal wrapper. A new extractor
  interprets only that wrapper's literal data, without executing
  the old code. The subsequent auxiliary checker and the main
  checker each completed once. Its earlier support seal is
  unchanged after the main phase.

The [author-seal byte readback](crim4_q_m34/author_seal_readback.json)
checks the three stopped author manifests without rerunning any
mathematical script. Authors supply evidence and manuscripts;
their checks are not independent grades. No author output is used
as a substitute for either independent mathematical report.

No SG evaluator, recursive SG computation, game-tree expansion,
parameter sample/sweep, old mathematical program/test/certificate
or CI execution occurred. The finite computations are narrowly
identified symbolic identities and actual fixed proof bases,
not numerical evidence substituted for an unbounded theorem.

## 6. Publication-only binding and preserved history

After both roles seal both mathematical decisions, the coordinator
changes only the current status/review/navigation paragraph in
each published proof. Every mathematical body byte remains the
frozen author's byte. The exact [binding map](crim4_q_m34/proof_bindings.json)
and [publication diff](crim4_q_m34/proof_publication.diff) make this
claim directly reviewable. Historical author statements about
awaiting review remain labeled as frozen provenance.

The [core publication manifest](crim4_q_m34/publication_core_manifest.json)
binds the proofs, this index, complete stopped role archives,
external read records, current Q/plan/parent navigation, and actual
root HANDOFF. Each independent role then performs a separate
byte/scope check without rerunning mathematics. Their reports and
the final `crim4_q_m34/publication_acceptance.json` bind this core;
only those declared publication artifacts are appended afterward.
The payload builder requires its final changed-file set to equal
the union of the sealed core and declared publication evidence.

The root historical tail, starting with its historical-snapshot
marker, remains exactly 17,004 bytes with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Two preexisting missing historical navigation targets remain
identified as historical documentation matters and are not proof
dependencies. The old original-parent proof body is retained;
its current navigation is updated to the new Q Section 27.

For odd d>=5, the current original-parent count is 13 closed and
5 open: D3,D4,D5,M23,M45. At d=3 it is 12 closed and 6 open:
add original D7=(1^6,2,1,1). No other original-parent row is
silently closed by a subsidiary theorem or a repeated label.

## 7. Public audit and repository boundary

The latest PR HEAD, actual root HANDOFF and public audit issues
were read before the proof work. The inherited scope review
found no new P0/P1 defect in the accepted dependencies. Existing
Q formatting fixes from [issue #9](https://github.com/hang4309/open-math-research/issues/9),
the balanced-square condition from [#12](https://github.com/hang4309/open-math-research/issues/12),
and the three historical backtick fixes from [#15](https://github.com/hang4309/open-math-research/issues/15)
remain on this branch. Their unrelated main/other-research claims
are not certified and no issue is globally closed.

The [sanitized initial record](crim4_q_m34/external_status.json)
and [public refresh](crim4_q_m34/external_refresh.json) show PR #5
Open/Draft/unmerged at the fixed HEAD before publication, actual
main `f82d7321cad795548e12c22adcfe503092250e91`, unchanged public
audit timestamps, and no PR comments. Only the already-authorized
personal Gmail GitHub-notification scope was queried. No work
mailbox, reauthorization, mail sending or issue/PR commenting was
used. Private mailbox identifiers and contents are not published.

The latest listed branch workflow remains historical run
46291772192 at 6316eec; it is not evidence for this unbounded
proof. Publication uses `[skip ci]`, stays on
`crim4-staircase-sg-20261129`, preserves PR #5 Draft, and neither
merges, synchronizes the base, nor changes main. Remote commit,
tree, branch-head, root-HANDOFF and clean local readback are
checked after the guarded same-branch update.

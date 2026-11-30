# Q module: the four-left-one v=4 reduction

**Status:** complete eighteen-child ledger; G(X_d(4,4))=2 for every odd d>=5 is now proved by the separate closure note.
**Old input checkpoint:** ab45922aec042178ac06f29c9feb0e1c6838ca04.

**Later scope:** the [general strip proof](CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md) now covers every positive even right-side length for odd d>=5. This page retains the accepted v=4 ledger unchanged.

**Correction, 30 November 2026:** the user's direct central-merge reply
closes M6,7 using the already-proved v=2 base; see the
[one-step correction](CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md).
The subsequent [closure proof](CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) supplies
the final three exclusions. All eighteen children now avoid SG 2.

For odd d>=5 set X_d(a,b)=(1^a,d,1^b), and write
$$
S=(1,1),\quad C=(1,1,0,0),\quad R=(3,1),\quad A=(1,1,1,1).
$$
Meld denotes boundary-word concatenation. This note combines two new
independent inputs with the existing Q lemmas, enumerates the eighteen
children of X_d(4,4), and records their exclusions. The three formerly
open R/E replies are supplied by the separate closure chain; the original
classification and its other fifteen exclusions are retained.

## 1. Inputs and their exact domains

The fixed old inputs are:

- [Old](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md): the odd-spike,
  odd-outer-total P theorem and the specified OAE-prefix terminal-zero
  SG-1 theorem.
- [S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md), Section 7:
  G(X_d(2,n))=2 for odd d>=5 and even n>=4.
- [Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), Part I Section 1:
  the complete geometric paired-prefix contractions, including
  legality and survival of the reply letter after normalization.
- [Closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md), Sections 7.1--7.3:
  G(A meld F_{c,1}(q))=2 for even c>=4 and q>=0;
  G(A meld F_{d,2}(q))=2 for odd d>=5 and q>=0; and
  G(X_c(4,b))!=2 for even c>=4 and b>=1.
- [The v=2 base](CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md), Section 4:
  G(X_d(4,2))=2 for odd d>=5.

Here F_{c,k}(q)=(c,1^q,0^k,1). The two additional new inputs are:

- [Two-gap prefix lift](CRIM4_Q_FOUR_LEFT_TWO_GAPS.md):
  G(A meld Z_d(p,q))=2 for odd d>=5 and p,q>=0, where
  Z_d(p,q)=(d,1^p,0,1^q,0,1).
- [D/C-prefix X strips](CRIM4_Q_DC_PREFIX_X_STRIPS.md):
  G(C meld X_d(0,n))=2 for odd d>=5 and even n>=4.

Both new inputs are proved independently of X_d(4,4). Neither follows
merely from an OAE label, and neither gives the R-prefixed X value.
The separate d=3 extension of the v=2 base is not needed here;
this reduction retains odd d>=5 throughout.

The later [R theorem](CRIM4_Q_R_FOUR_RIGHT_ONES.md) proves
G(R meld(d,1^4))=2 for odd d>=5, and the
[A E(0) theorem](CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) proves
G(A meld(c,2,1))=2 for even c>=4. These use only the accepted
fifteen-row reduction at fixed checkpoint 064d7b7 and lower inputs;
they do not assume the desired X_d(4,4) value.

## 2. Complete left-prefix reply table for even n>=4

Let W=(d,1^n). Number the E and N letters of the prefix (EN)^4
separately from left to right; N numbering is bottom-to-top. The
following eight operations include the left prefix/suffix interface.
Each reply is one legal move from the displayed child.

| First operation | Child of X_d(4,n) | One reply | Actual target value |
|---|---|---|---|
| E1: decrement first left 1 and trim | (1,1,1,d,1^n) | Decrement first 1 and trim to S meld W | 2 by S2 |
| E2: decrement second left 1 | (1,0,1,1,d,1^n) | Decrement first 1 and trim both leading zeros to S meld W | 2 by S2 |
| E3: decrement third left 1 | (1,1,0,1,d,1^n) | Decrement isolated left 1 to C meld W | 2 by the new C strip |
| E4: decrement fourth left 1 | (1,1,1,0,d,1^n) | Decrement third left 1 to C meld W | 2 by the new C strip |
| N1: merge first two left 1s | (2,1,1,d,1^n) | Merge first 2 and next 1 to R meld W | 2 at n=4 by the new R theorem; unproved for general even n>=6 |
| N2: merge second and third left 1s | (1,2,1,d,1^n) | Merge first 1 and 2 to R meld W | 2 at n=4 by the new R theorem; unproved for general even n>=6 |
| N3: merge third and fourth left 1s | (1,1,2,d,1^n) | Merge 2 with d to S meld W^{+2} | 2 by S2 |
| N4: merge fourth left 1 with d | (1,1,1,d+1,1^n) | Merge last left 1 with d+1 to S meld W^{+2} | 2 by S2 |

Here W^{+2}=(d+2,1^n). The S2 applications require even n>=4 and
odd central parameters d or d+2, both at least 5. The new C theorem
has the same domain. Thus six of these eight prefix children avoid 2
throughout even n>=4, and the new R theorem also closes the other two
at n=4, including every left-1 decrement. The E1 child is also P because
its outer total is 3+n, which is odd.

For general even n>=6, the two remaining rows have a common sufficient candidate:
$$
G(R\diamond X_d(0,n))=2.
\tag{1}
$$
Equation (1) is proved at n=4 only. At general even n>=6 it remains
a sufficient route, not a necessary condition for excluding those children; other value-two replies could
instead work. The pair-deletion word identity alone does not give a
positive nimber for its target.

The n>=4 threshold must remain explicit. At n=2 the old first-left-merge
note Section 5 proves G(C meld(d,1,1))!=2. This failed contraction
does not conflict with the new C theorem, whose domain starts at n=4,
or with the separately proved S4 n=2 base using different replies.

## 3. Complete eighteen-child list at n=4

The parent (1,1,1,1,d,1,1,1,1) has nine positive coordinates,
eight adjacent merge sites, and one final deletion. For every odd
d>=5 these eighteen operations give eighteen distinct children.

Write E_c(p)=(c,1^p,2,1). The separate closure proof supplies only
the A-prefixed p=0 value needed for M7,8. It does not transfer a
positive value from bare, S2, D or C by analogy. M6,7 continues to
use its direct merge to the old v=2 base, with no A-prefixed J input.

| Move | Child | Established exclusion |
|---|---|---|
| D1 | (1,1,1,d,1,1,1,1) | P by odd outer total 3+4 |
| D2 | (1,0,1,1,d,1,1,1,1) | Decrement first 1 and trim to X_d(2,4)=2 |
| D3 | (1,1,0,1,d,1,1,1,1) | Decrement isolated left 1 to C meld X_d(0,4)=2 |
| D4 | (1,1,1,0,d,1,1,1,1) | Decrement third left 1 to the same C meld X_d(0,4)=2 |
| D5 | (1,1,1,1,d-1,1,1,1,1) | Closure: X_(d-1)(4,4)!=2, even d-1>=4 |
| D6 | (1,1,1,1,d,0,1,1,1) | Decrement penultimate tail 1 to A meld Z_d(0,1)=2 |
| D7 | (1,1,1,1,d,1,0,1,1) | Decrement penultimate tail 1 to A meld F_{d,2}(1)=2 by old Closure 7.2 |
| D8 | (1,1,1,1,d,1,1,0,1) | Decrement d to A meld F_{d-1,1}(2)=2 by Closure |
| D9 | (1,1,1,1,d,1,1,1,0) | SG 1 by Old's OAE-prefix Y_d(3) theorem |
| M1,2 | (2,1,1,d,1,1,1,1) | Merge first 2 and next 1 to R meld X_d(0,4)=2 by the new R theorem |
| M2,3 | (1,2,1,d,1,1,1,1) | Merge first 1 and 2 to the same R meld X_d(0,4)=2 |
| M3,4 | (1,1,2,d,1,1,1,1) | Merge 2 with d to X_(d+2)(2,4)=2 |
| M4,5 | (1,1,1,d+1,1,1,1,1) | Merge last left 1 with d+1 to X_(d+2)(2,4)=2 |
| M5,6 | (1,1,1,1,d+1,1,1,1) | Closure: X_(d+1)(4,3)!=2, even d+1>=6 |
| M6,7 | (1,1,1,1,d,2,1,1) | Merge adjacent d and 2 to X_(d+2)(4,2)=2 by the old v=2 base; d+2 is odd and at least 7 |
| M7,8 | (1,1,1,1,d,1,2,1) | Merge d with its following 1 to A meld E_{d+1}(0)=2; even d+1>=6 |
| M8,9 | (1,1,1,1,d,1,1,2) | Delete final 2 to the proved X_d(4,2)=2 |
| Delete final 1 | (1,1,1,1,d,1,1,1) | P by odd outer total 4+3 |

At checkpoint 064d7b7, fifteen children avoided 2 and these three
exclusions remained. The new reply theorems now establish all three:
$$
\begin{aligned}
G(2,1,1,d,1,1,1,1)&\ne2,\\
G(1,2,1,d,1,1,1,1)&\ne2,\\
G(1,1,1,1,d,1,2,1)&\ne2.
\end{aligned}
\tag{2}
$$
Since the parent has zero and one witnesses, for each odd d>=5,
G(X_d(4,4))=2 if and only if all three exclusions (2) hold.
All three exclusions (2) are now proved, so G(X_d(4,4))=2 for every
odd d>=5, including d=5. The R/E target values are established
sufficient replies; they need not be necessary conditions for the exclusions.

The progress count is precise. The fixed old inputs and elementary
reply edges close twelve children, including the direct M6,7 merge.
D7 is the old restricted
F_{d,2}(1) consequence and is not counted as new progress. The new
Z lift closes D6; the new C strip closes D3 and D4. This gives
fifteen closed children. The former eleven-old/fourteen-total ledger
overlooked M6,7's elementary reply to an input already available at
that checkpoint. The earlier J candidate was legal but unnecessary.
The archived review records retain their original fourteen/four count;
the [correction record](../audit/CRIM4_Q_M67_DIRECT_MERGE_REVIEW.md)
supersedes that count without redoing the other seventeen rows.
The new R theorem closes M1,2 and M2,3, and the new A E(0) theorem
closes M7,8: fifteen plus three gives eighteen. These exact target
values come from the separate complete mex proofs, not from P/N status
or from an assumed general prefix preservation rule.

## 4. Remaining research boundary

The left-zero and right-zero exclusions are uniform for the stated
four-left-one strip, and all merge children at v=4 are now closed.
The next selected parent is X5(4,6), whose value remains unproved.
The general R-prefixed X, A-prefixed E/J beyond the short proved cases,
full u=4 strip, general even-even X5, general Q exclusion, exact Q=3
and staircase conclusion remain open.
For even u>=6,v=0, the SG-1 witness gap is unchanged.

This reduction uses no SG evaluator, recursive game search, parameter
sweep or old-test execution. The eighteen-child list and its replies
are finite affine identities; the new theorem inputs supply the actual
values of the C and Z response targets. All source-domain substitutions
remain explicit, including d=5 and n=4.

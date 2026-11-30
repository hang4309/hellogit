# Independent review: the five-obligation central route

## Verdict and severity

**APPROVE the frozen central reduction and failed-reply statement on their
exact fixed theorem inputs. P0: none. P1: none.**

**P2, acknowledged limitation:** no value is assigned to X4(6,0), X5(6,0),
or B_d. All five listed no-one obligations remain open. Approval of the
reduction is not approval of the central equality or of the full parent mex.

This review remains in the Reviewer role. It checks the author's assembly,
does not draft a missing proof, and does not repeat the old proofs. The
initial boundary review, its checker, outputs, and manifest remain byte-frozen.

## Input, source, and execution binding

The assigned target is
`/workspace/scratch/261f044369bd/six_central_author/CRIM4_Q_SIX_LEFT_CENTRAL_OBSTRUCTION.md`.
Its SHA-256 was independently computed **before content read**, and matched
the handoff:

`1c9378efbd829d89c4c76e3cb96419fc1c429839ec6924b211519a95276c867a`.

The target's fixed input checkpoint is
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`. The exact source blobs were read
using `git show` at that commit, and their bytes matched all four source
hashes printed in the target. The independent checker additionally verified
every hash in the initial boundary review's existing manifest without
modifying those files or executing its checker again.

The new `check_central.py` was actually executed and exited **0**.
It passed **53 explicit structural/domain assertions**. The full observed
states, edges, source digests, and assertion log are in `observations.json`;
raw stdout and exit code are in `execution.txt`. The exact target bytes are
preserved in `frozen_central_note.md`.

This check uses one complete move set for one selected parent, three
individually specified witness moves, and a symbolic two-move identity.
There is no SG recurrence/evaluator, game-tree expansion, parameter grid,
old program execution, author-checker import, certificate rerun, or CI run.
Only the existing DFA's transition literal is read as data. A checker pass
does not prove the imported theorems or solve the still-open mex conditions.

## 1. Exact taxonomy and eight zero children

Let Y=(1,1,1,1,1,1,4). Its seven decrements, six adjacent merges, and final
deletion give fourteen distinct compositions. Independent literal deletion
of each of the seventeen boundary-word letters gives precisely the same
set. Four deletions inside the central E-run give the same decrement child;
the other displayed operations are distinct.

The independent DFA computation agrees with every table entry in the
frozen draft:

| Label | Child | State | Information used in the reduction |
|---|---|---:|---|
| D1 | (1,1,1,1,1,4) | 12 | At least 3, from Section 2 below. |
| D2 | (1,0,1,1,1,1,4) | 2 | SG 0. |
| D3 | (1,1,0,1,1,1,4) | 9 | Nonzero; exclusion of 1 remains open. |
| D4 | (1,1,1,0,1,1,4) | 2 | SG 0. |
| D5 | (1,1,1,1,0,1,4) | 9 | Nonzero; exclusion of 1 remains open. |
| D6 | (1,1,1,1,1,0,4) | 2 | SG 0. |
| D7 | (1,1,1,1,1,1,3) | 8 | Nonzero; exclusion of 1 remains open. |
| M12 | (2,1,1,1,1,4) | 2 | SG 0. |
| M23 | (1,2,1,1,1,4) | 9 | Nonzero; exclusion of 1 remains open. |
| M34 | (1,1,2,1,1,4) | 2 | SG 0. |
| M45 | (1,1,1,2,1,4) | 9 | Nonzero; exclusion of 1 remains open. |
| M56 | (1,1,1,1,2,4) | 2 | SG 0. |
| M67 | (1,1,1,1,1,5) | 14 | SG 0. |
| Delete | (1,1,1,1,1,1) | 10 | SG 0. |

The accepted states are {0,1,2,4,10,14,16}. Thus the exact zero set is
{D2,D4,D6,M12,M34,M56,M67,Delete}; the remaining six children are N.
No rejecting state is used as a positive SG value.

The complete table is an exact application of an accepted finite-state
P/N theorem to fourteen explicit words. It is not a parameter sample or
a numerical SG evaluation.

## 2. D1 has the claimed lower bound

Put H=(1,1,1,1,1,4). The following individual moves and exact domains
were independently checked:

| Move | Reached target | Exact old input |
|---|---|---|
| Decrement final 4 | X3(5,0)=(1^5,3) | Q Section 4: d=3 is odd and at least 3; outer total 5 is odd; SG 0. |
| Delete final 4 | S5 | Four Part II Section 1, equation (1.1): G(S5)=1. |
| Decrement first 1, trim | (1^4,4) | Four Part II row formula, positive even c=4: SG 2. |

H therefore has options of all values 0,1,2, giving G(H)>=3. A complete
option-value list for H is unnecessary for that lower bound and is not
claimed. In particular H avoids SG 1.

The source statement G(S5)=1 is explicitly the symbolic S5 base in Four
Part II; it was not supplied by an old finite certificate. The row formula
has domain every positive c, so the c=4 application is in range.

## 3. The five-obligation equivalence is exact

Let U consist of the central table's rows D3,D5,D7,M23,M45. Eight children
are P, and H=D1 is at least 3. These are the other nine distinct children,
all of which avoid 1. A zero option exists. Therefore the complete mex
definition gives both directions of

\[
G(X_4(6,0))=1\iff
\forall Z\in\{D3,D5,D7,M23,M45\},\ G(Z)\ne1.
\]

There is no missing existence condition in this equivalence: the complete
table already supplies SG 0. There is also no dropped nonzero child: six N
children minus the proved H exclusion leave exactly the stated five.

The D7 requirement is precisely G(X3(6,0))!=1. Its rejecting state 8 only
establishes nonzeroness and does not satisfy this condition. The draft
correctly retains it.

This is an equivalence for the particular central candidate X4(6,0). It is
not an equivalence for G(X5(6,0))=2. The larger parent could obtain a one
witness from another child, and it still has its separate no-two obligations.

## 4. The proposed B_d reply cannot be SG 1

For d>=1 odd, B_d=(1,1,0,1,1,d) has two legal adjacent merges involving
its zero. Either merge removes the zero and gives (1,1,1,1,d). Four Part II
assigns that target value 1 for every positive odd d, including d=1.
The mex definition then forces G(B_d)!=1.

The checker verifies the uniform identity with d=1+2h, h>=0, represented
as an affine coefficient pair. It checks both adjacent merges coefficient
by coefficient; no h values are sampled. The target still has four initial
ones, and its last affine increment is positive and odd throughout the
domain, exactly as the imported row theorem requires.

For the selected D3 child, merging its final 1 and 4 gives

\[
(1,1,0,1,1,1,4)\longrightarrow(1,1,0,1,1,5)=B_5.
\]

That edge is legal, but the target has value different from 1. It therefore
cannot be the SG-1 reply needed to exclude 1 from D3. This failed candidate
does not itself determine the D3 value, B5's value, or any of the five
remaining conditions. The draft's conclusion is correctly limited.

## Handoff

The central reduction and B_d exclusion can be treated as independently
reviewed partial results with the scope above. All five central no-one
conditions remain unresolved by this artifact. A separately frozen new
endpoint proof requires its own review; it is not implicitly approved here.
The repository remained clean at the assigned HEAD throughout this check.

`SHA256SUMS.txt` binds this report, checker, exact target copy, observations,
and actual execution output. The initial boundary artifacts retain their
original separate manifest unchanged.

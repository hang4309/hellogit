# Independent review: shared A reply for O-M23 and O-M67

## Decision and exact claims

**Accepted relative to the fixed accepted sources and the independently
reviewed T2 companion. P0: none. P1: none. P2: scope and notation
guards only, already respected by the frozen manuscript.**

The hash was observed and matched before the manuscript was read:

`CRIM4_Q_O_M23_M67_SHARED_REPLY.md`

SHA-256: `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155`.

Fixed source pin: `40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.

The principal accepted theorem is
`G(1,2,0,0,c,1,1)=2` for every even c>=4. The following support
statements are also fully proved on exactly these domains:

| Literal family | Exact value and domain |
|---|---|
| L(c)=(2,0,0,c,1) | 1 for every even c>=2; only the actual L2 is newly proved, then joined with old EvenL>=4 |
| S(t)=(3,0,0,t,1,0) | 1 for every positive odd t |
| T(c)=(3,0,0,c,0,0) | 1 for every even c>=2 |
| B(c)=(3,0,0,c,1,1) | 1 for every even c>=2 |
| R(t)=(3,0,0,t,2) | 1 for every odd t>=3 |
| B(t)=(3,0,0,t,1,1) | 2 for every odd t>=3 |
| I(c)=(2,0,0,c,1,0) | 2 for every even c>=4 |
| Q(c)=(2,0,0,c,2) | 2 for every even c>=4 |

For odd d>=3, O's M23 child `(1,2,0,0,1,d,1,1)` replies by its
own M56 to A(d+1), while O's M67 child `(1,1,1,0,0,d+1,1,1)`
replies by its own M23 to the same A(d+1). Both O children differ
from 2. This closes precisely those two O rows. The independently
authored Y proof is not a premise of this manuscript.

## Independent execution and reproduction

The Reviewer independently wrote `shared_reply_review.py`. No author
checker or observations were read, imported or executed. The script
contains named theorem-contract checks and complete mex certificates,
not an SG evaluator for game positions. There was no recursive game
tree, numerical parameter sweep, old mathematical program or CI run.
Only literal pinned DFA assignments are extracted through inert AST.

The explicit run exited **0**, with empty stderr:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om67/shared_reply_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/shared_reply_run
```

Individual `--manuscript` and `--companion` paths can override the
proof directory. All inputs are hashed before decoding. Accepted
source bytes are read with `git show` at the pin, hash checked and
compared to working bytes. Actual argv, exit, stdout/stderr and script
hash are retained in `shared_reply_run/run01.*`. Detailed observations
are in `shared_reply_run/shared_reply_observations.json`.
Script SHA-256:
`89451e7cdeee8ce875b1e8115dfc6c9fd6e085a58deae539f7df26ede7502964`.

The only new companion is T2=(1,0,0,c,2)=1, frozen at
`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.
It had already passed this Reviewer's independent complete scrutiny.
Its T3 result is not needed here.

## Complete one-layer reconstruction and all-domain collisions

| Table | Raw operations | Different children | Exact row pairs |
|---|---:|---:|---:|
| Actual L2 | 8 | 6 | 15 |
| S, odd t>=1 | 9 | 6 | 15 |
| T, even c>=2 | 8 | 4 | 6 |
| B even, c>=2 | 10 | 8 | 28 |
| R odd, t>=3 | 8 | 6 | 15 |
| B odd, t>=3 | 10 | 8 | 28 |
| I, even c>=4 | 9 | 6 | 15 |
| Q, even c>=4 | 8 | 6 | 15 |
| A, even c>=4 | 12 | 10 | 45 |
| Total within tables | 82 | 60 | 182 |

The independent generator checks every positive-coordinate decrement,
every adjacent merge, and final deletion, retaining internal and final
zeros. Every full tuple and duplicate group agrees with the manuscript.
Every different-row pair was solved by exact affine coordinate equations
and intersected with its complete domain. All 182 comparisons exclude
additional collisions, including the smallest t=1, c=2 and c=4 cases.

All 60 manuscript word rows were independently reconstructed: six are
actual fixed L2 words, and 54 use exact prefix/seed/EE/suffix identities
over their whole parity domains. Every variable seed is EE-fixed.
The S central row at t=1 has exponent zero, run state 2 and EE image 2;
its literal tuple is `(3,0,0,0,1,0)`. No internal zero is lost and no
positive theorem at parameter zero is invoked.

## The actual L2 base and endpoint chain

The Reviewer independently verified the central L2 child
`Z=(2,0,0,1,1)` conjugate to `(1,1,3,0)` by both Ferrers transposition
and reversal/exchange of its boundary word. The rows from bottom are
`(2,2,2,3,4)` and `(1,2,5,5)`; the words are `EENNNENEN` and
`ENENEEENN`. The accepted S2 rectangle theorem applies exactly at
odd parameter 3 and gives Z=2.

The six L2 certificates are `2,2,!=1,!=1,3,0`. The two inequalities
have actual D1 replies to R2(2)=1 and F1(2)=1. F2(2)=2 and Mrow(3)=3
are inside their old positive domains, while drop is directly DFA-zero.
Thus zero occurs and every child avoids one, proving the true L2=1.

The old EvenL contract still has even c>=4. The new all-even L statement
is the explicit union of the new fixed c=2 proof and that old domain.
The Reviewer kept those cases separate in the contract ledger.

The smallest downstream calls were checked as actual tuples:

- A4's central child merges by M12 to B3=(3,0,0,3,1,1).
- B3's central option is B2=(3,0,0,2,1,1), whose value 1 is already proved.
- The B2 drop child decrements its first 3 to actual L2=(2,0,0,2,1).
- The other B2 replies use the actual S1 and T2 in this manuscript's local notation.

The dependency graph is therefore acyclic. B-even uses S,T,L only;
B-odd subsequently uses B-even,S,R and old Dold/Uold/Wold. There is
no mutual parity induction, unproved B1, or assumed A2.

## Exact source contracts and all local replies

The Reviewer checked **31 individual theorem applications**, including
five fixed-argument calls and repeated applications in different rows.
This count is the Reviewer's per-use accounting, not a restatement of
the author's differently grouped 23 parameter-inclusion objects. All
actual uses are listed in the independent observations.

The material domain restrictions are:

| Accepted input | Allowed domain retained | Least use here |
|---|---|---|
| F2 even, F1 even, R2 even | Every positive even parameter | 2 in actual L2 |
| Mrow odd | Every positive odd parameter | Fixed 3 |
| S2 rectangle | Odd t>=3 | Fixed 3, after actual conjugation |
| Old EvenL | Even c>=4 | 4 in I and Q; the new L2 proof handles 2 elsewhere |
| Dold | Odd t>=3 | 3 in B-odd; 5 in A's c+1 reply |
| Uold | Even c>=2 | 4 in B-odd's t+1 reply |
| Wold | Odd t>=3 | 3 in B-odd |
| ThreeRow | Every positive odd parameter | 3 and 5 in R-odd |
| C-prefix F | Even c>=4, q>=0, k=1 | c=4, q=0 |
| Mone | Odd t>=3 | 5 in A's c+1 reply |
| New T2 companion | Even c>=2 | 4 in Q |

All **17 child-to-target replies** are actual single legal operations
with local indices and exact target tuples. In particular the B-odd
shorter child `(3,0,t,1,1)` uses D4, decrementing its first terminal 1;
A's common shorter child `(1,2,0,c,1,1)` uses M45, merging c with its
first terminal 1. The distinction is preserved.

No rejecting DFA state is assigned an exact positive value. New values
come only from the complete mex proofs, the actual conjugation, or
the exact named accepted contracts.

## Complete mex coverage

S and T have only zero options, hence are one. R-odd has the exact
option-value set `{0,2}`, hence is also one. For B-even the complete
certificates are `0,!=1,!=1,0,0,0,0,!=1`; its three inequalities have
actual value-one replies. For B-odd they are
`!=2,1,!=2,1,!=2,!=2,1,0`. Thus B-odd has zero and one and no two.

I has certificates `!=2,0,0,0,0,1`; Q has the exact list
`1,0,1,0,0,0`. Both therefore have value two. Finally A's complete
certificates are `0,!=2,!=2,!=2,!=2,1,!=2,!=2,!=2,0`.
Every inequality is attached to its checked value-two reply. The
complete mex has zero and one and excludes two, proving A=2.

## Two O closures and the exact remaining scope

The script independently reconstructed the O operation table and checked
all four source/child/reply edges: O M23 -> P, P M56 -> A(d+1),
O M67 -> V, V M23 -> A(d+1). Together with the 17 proof replies,
these are 21 distinct context-specific literal edge checks. The least
original parameter d=3 maps exactly to c=4.

The pinned six noncentral O residuals are
`D2,D8,M12,M23,M67,M89`. Removing the two newly excluded rows leaves
exactly **D2,D8,M12,M89**. There are five pointwise conditions when
the separate central row is retained. At d=3 the actual O1 reply
settles that row, leaving four; at larger d the smaller O_(d-2)=2
premise still has to be established.

The original parent has 18 different one-layer rows. Its accepted
13/18 count for odd d>=5 and 12/18 at d=3 remains unchanged. This
proof establishes no O equality, original D4 exclusion, original-parent
value, general Q=3 or staircase result.

## Severity ledger

- **P0: none.** No false formula, circular dependency or overclaimed
  closure was found.
- **P1: none.** All nine complete tables, 182 full-domain collision
  checks, fixed and periodic DFA identities, exact source domains,
  actual L2 and S1 boundaries, local replies and mex obligations pass.
- **P2: informational scope and notation guards.** The local A and B
  names refer only to this manuscript's literal tuples. Combined with
  the separate Y proof there are three successful reply edges closing
  two O rows, because both proofs close O-M67. The frozen manuscript
  correctly uses neither Y nor a value of O as a premise.


# Q: a complete value-two reply closes O-M89 and the two adjacent original-parent decrements

**Author mathematical draft, conditional on separate independent acceptance of the
new even support and fixed endpoint companion; no independent review or verification
verdict is asserted by the author.**
Fixed accepted project source checkpoint: `714b1451054e5e84dd2c3aa5712091d54ca929b8`.
The source repository and the O-D2 frozen mathematics were read only. All new
files are confined to this task directory. The proof below uses only complete
one-step tables, exact old positive-value contracts, and literal legal replies.
No SG evaluator, recursive game tree, numerical parameter sweep, or old
mathematical checker was executed.

For every odd integer d>=3 define the complete tuples

\[
V_d=(1,1,1,0,0,1,d,2),\qquad
W_d=(1,2,0,0,1,d,2),\qquad
S_d=(3,0,0,1,d,2).
\]

V is the local M89 child of O_d=(1,1,1,0,0,1,d,1,1). All indices
below are local to the displayed source tuple. The W notation here does not
denote the previously excluded candidate (1,0,0,1,d,1,1).

Relative to the exact new even-support manuscript bound below, this draft proves

\[
\boxed{G(W_d)=2,\qquad G(V_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{T1}
\]

The actual edge is V_d --M23--> W_d. A direct complete mex proves W,
including d=3 through the genuine even c=2 support; no W1 premise is used.
Combining this with the existing complete O reduction and actual O1=2
then proves O_d=2 on all odd d>=3. Two separate original-parent children
reach O by single moves, so both original D4 and original D5 avoid two.
No exact value of the original parent, general Q, or staircase is asserted.

## 1. Rules and exact old contracts

The composition rules are the established `CRIM4_COMPOSITION_GAME.md`,
Sections 1-2: decrement a positive coordinate, trim only resulting leading
zeros, merge adjacent coordinates, or delete the final coordinate. Internal
and final zeros remain. The accepted literal 17-state P/N automaton has
initial state 0, columns E,N and accepting states {0,1,2,4,10,14,16}. It proves
zero versus nonzero only; rejecting states never supply positive nimbers.

The following old contracts are used on exactly the stated domains.

| Exact tuple and value | Domain | Source |
|---|---|---|
| (1,0,0,1,t,2)=2 | odd t>=3 | `CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md`, Section 2, (2) |
| (2,0,0,0,t,2)=2 | odd t>=3 | `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 2, (2) |
| (1,2,0,0,0,t,1)=2 | positive odd t>=1 | `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`, Section 5, (5)-(6) |
| (1,2,0,1,t)=2 | odd t>=3 | `CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md`, Section 4.2, (7) |
| (2,0,0,c,2)=2 | even c>=4 | `CRIM4_Q_O_M23_M67_SHARED_REPLY.md`, Section 6.2, (12) |
| (3,0,0,1,t,0)=1 | odd t>=3 | `CRIM4_Q_D4_O_TERMINAL_REPLY.md`, Section 2.2, (3) |
| (1,1,0,0,0,1,t,1)=2 | odd t>=3 | `CRIM4_Q_D4_O_D3_REPLY.md`, Section 5, (1) |
| (1,0,1,0,0,c,2)=2 | even c>=2 | `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md`, Section 4, (5) |
| (2,1,0,0,1,t)=2 | odd t>=3 | `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md`, Section 4, (1) |

The first contract is already an accepted old theorem. Its reidentification
here is not a new support theorem and does not reopen the retired source
candidate (1,0,0,1,t,1,1). The fifth contract retains c>=4; the main W table
never substitutes c=2 into it. The third contract includes its actual t=1
base, but the main W table uses it only at t=d>=3.

The single new positive-value premise of the W proof, beyond Section 2's
short support proved here, is the separately frozen even-support result

\[
G(L_c)=2,\qquad L_c=(1,2,0,0,0,c,2),\qquad c\ge2\text{ even}.
\tag{C}
\]

Its source is `CRIM4_Q_O_M89_EVEN_SUPPORT.md`, Section 3, equation (6); its frozen
SHA-256 is `c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0`. That support proves its own shorter
H_c=(3,0,0,0,c,2)=1 first. At c=2 it explicitly uses the two actual endpoint
proofs in `CRIM4_Q_O_M89_FIXED_ENDPOINTS.md`, SHA-256
`e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b`:
G(2,0,0,2,2)=2 and G(2,0,0,0,1,2)=2. It then assembles their respective
old even-c>=4 and odd-t>=3 contracts by disjoint cases. It does not extend
an old contract by changing its lower bound.

The dependency order is old contracts -> actual fixed endpoints -> even
H and L; independently old terminal-one contract -> S in Section 2;
then L,S and old replies -> W -> V. The final O induction comes only after
all-odd V!=2, using the accepted O1 base. No L, S or W proof uses an O value.

## 2. New short value-one support S_d=(3,0,0,1,d,2), odd d>=3

S has four positive decrements, five adjacent merges and drop: ten raw
operations, eight distinct children.

| Operation(s) | Complete child | Proof that the child is not one |
|---|---|---|
| D1 | (2,0,0,1,d,2) | P, value 0 |
| D4 | (3,0,0,0,d,2) | P, value 0 |
| D5 | (3,0,0,1,d-1,2) | P, value 0 |
| D6 | (3,0,0,1,d,1) | Its D6 reaches old (3,0,0,1,d,0)=1 |
| M12,M23,M34 | (3,0,1,d,2) | P, value 0 |
| M45 | (3,0,0,d+1,2) | P, value 0 |
| M56 | (3,0,0,1,d+2) | P, value 0 |
| drop | (3,0,0,1,d) | P, value 0 |

The D6 reply starts in the listed child, whose final coordinate is 1;
it retains the resulting final zero. It is a legal one-step reply to the
old exact value-one target. The other seven distinct children have zero
value by the explicit whole-domain DFA profiles below. There is zero and
no one in the complete option set, so

\[
\boxed{G(3,0,0,1,d,2)=1\quad(d\ge3\text{ odd}).}
\tag{1}
\]

This proof has no induction and makes no assertion at d=1. At d=3 the
central decrement child has the actual positive coordinate d-1=2, handled
by its own zero profile; no positive even contract is used there.

## 3. Complete W_d=(1,2,0,0,1,d,2) table, odd d>=3

W has five positive decrements, six adjacent merges and drop: twelve raw
operations, ten distinct children. Its only duplicate group is
M23=M34=M45.

| W operation(s) | Complete child | Exact value or literal reply excluding two |
|---|---|---|
| D1, with leading trim | (2,0,0,1,d,2) | P, value 0 |
| D2 | (1,1,0,0,1,d,2) | D1 with trim -> old (1,0,0,1,d,2)=2 |
| D5 | (1,2,0,0,0,d,2) | D1 with trim -> old (2,0,0,0,d,2)=2 |
| D6 | (1,2,0,0,1,d-1,2) | D5 -> new L_(d-1)=(1,2,0,0,0,d-1,2)=2 by (C) |
| D7 | (1,2,0,0,1,d,1) | D5 -> old (1,2,0,0,0,d,1)=2 |
| M12 | S_d=(3,0,0,1,d,2) | Exactly 1 by (1) |
| M23,M34,M45 | (1,2,0,1,d,2) | drop -> old (1,2,0,1,d)=2 |
| M56 | (1,2,0,0,d+1,2) | D1 with trim -> old (2,0,0,d+1,2)=2 |
| M67 | (1,2,0,0,1,d+2) | M34 -> old (1,2,0,1,d+2)=2 |
| drop | (1,2,0,0,1,d) | M34 -> old (1,2,0,1,d)=2 |

All replies begin in the displayed W child. The M34 replies merge the two
consecutive internal zeros, removing exactly one zero. In the M56 row the
parameter c=d+1 is even and at least four, so the old Q contract is used
only inside its established c>=4 domain. Unshifted odd calls have d>=3,
and the only upward odd shift is d+2>=5.

The central reply decrements the fifth coordinate, an isolated 1, to zero.
It retains every internal zero and the final 2. Its even parameter c=d-1
is at least two, inside (C). At the actual least odd parameter d=3 this is

\[
(1,2,0,0,1,2,2)\xrightarrow{D5}(1,2,0,0,0,2,2)=L_2.
\tag{2}
\]

The L2 proof uses the actual Q2 and R1 just named, not a substitution into
a c>=4 theorem. The other even positive call in this main table is at
c=d+1=4 when d=3. All unshifted odd calls are at least three, and upward
calls are at least five.

The complete table contains zero and one. Every other child has an actual
value-two option and therefore differs from two. Thus its complete mex is

\[
\boxed{G(W_d)=G(1,2,0,0,1,d,2)=2\quad(d\ge3\text{ odd}).}
\tag{3}
\]

This is a direct proof for each parameter. There is no W induction, no
smaller W premise, and no assertion about W1=(1,2,0,0,1,1,2).

## 4. Complete V_d=(1,1,1,0,0,1,d,2) table, odd d>=3

There are six positive decrements, seven adjacent merges and drop: fourteen
raw operations and twelve distinct children. The sole duplicate group is
M34=M45=M56.

| V operation(s) | Complete child | Exact value or proved exclusion from two |
|---|---|---|
| D1, with leading trim | (1,1,0,0,1,d,2) | D1 with trim -> old (1,0,0,1,d,2)=2 |
| D2 | (1,0,1,0,0,1,d,2) | P, value 0 |
| D3 | (1,1,0,0,0,1,d,2) | D8 -> old (1,1,0,0,0,1,d,1)=2 |
| D6 | (1,1,1,0,0,0,d,2) | P, value 0 |
| D7 | (1,1,1,0,0,1,d-1,2) | P, value 0 |
| D8 | (1,1,1,0,0,1,d,1) | P, value 0 |
| M12 | (2,1,0,0,1,d,2) | P, value 0 |
| M23 | W_d=(1,2,0,0,1,d,2) | Exactly 2 by (3) |
| M34,M45,M56 | (1,1,1,0,1,d,2) | P, value 0 |
| M67 | (1,1,1,0,0,d+1,2) | D2 -> old (1,0,1,0,0,d+1,2)=2 |
| M78 | (1,1,1,0,0,1,d+2) | M12 -> old (2,1,0,0,1,d+2)=2 |
| drop | (1,1,1,0,0,1,d) | M12 -> old (2,1,0,0,1,d)=2 |

The six P rows are certified independently by their complete boundary
words below. Every other row except W has an actual value-two reply and
therefore avoids two. The unique value-two option among this complete
V table is precisely W, as now established by (3). In particular the
single legal edge

\[
V_d=(1,1,1,0,0,1,d,2)\xrightarrow{M23}
(1,2,0,0,1,d,2)=W_d
\tag{4}
\]

proves

\[
\boxed{G(V_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{5}
\]

No exact value of V is assigned. The two-step path O_d -> V_d -> W_d is
not a direct O option of value two. The role of (5) is exactly to exclude
the local M89 option from the value sought for O.

## 5. The actual O1 base closes the O induction

The accepted complete O table in `CRIM4_Q_D4_O_TWO_REDUCTION.md`, with
the subsequent accepted exclusions summarized in `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md`,
Section 36.3, gives for each fixed odd d>=3

\[
G(O_d)=2\iff
\bigl(G(B_d)\ne2\text{ and }G(V_d)\ne2\bigr),
\tag{6}
\]

where the full tuples are

\[
O_d=(1,1,1,0,0,1,d,1,1),\qquad
B_d=(1,1,1,0,0,1,d-1,1,1).
\]

The value-two reply family used in the accepted O-D2 proof is
(1,0,1,0,0,1,d,0,1), which is different from this old central B_d.
Neither family is silently substituted for the other.

The actual base, already proved in Section 5 of the accepted O note, is

\[
O_1=(1,1,1,0,0,1,1,1,1)\cong(1,1,1,1,3,1,1)=X_3(4,2),
\qquad G(O_1)=2.
\tag{7}
\]

No new base conjugation is claimed here: (7) is the old exact input.
For odd d>=3 the central child has the legal reply

\[
B_d\xrightarrow{D7}O_{d-2}.
\tag{8}
\]

Induct on n=(d-1)/2 with base n=0 supplied by (7). At d=3, (8) reaches
that actual O1. At each larger d the target has rank one less, so its
value is two by the induction hypothesis. Hence B_d!=2. Equation (5)
supplies the other condition of (6) independently of the induction.
The complete mex criterion (6) therefore proves

\[
\boxed{G(O_d)=2\quad\text{for every odd }d\ge3.}
\tag{9}
\]

The old pointwise central premise has not been discarded: it is satisfied
at each step by the explicitly decreasing O reply. The direct W proof
and the subsequent O induction are separate arguments.

## 6. Both original D4 and original D5 now avoid two

The original parent's complete eighteen-child table is in
`CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md`, Section 2. Its full tuple is

\[
P_d=X_d(6,2)=(1,1,1,1,1,1,d,1,1),\qquad d\ge3\text{ odd}.
\]

Its two different children and their local replies are

| Original operation | Complete original child | Single legal reply |
|---|---|---|
| D4 | (1,1,1,0,1,1,d,1,1) | D5 -> O_d=(1,1,1,0,0,1,d,1,1)=2 |
| D5 | (1,1,1,1,0,1,d,1,1) | D4 -> O_d=(1,1,1,0,0,1,d,1,1)=2 |

In each reply an actual coordinate equal to 1 is decremented to zero;
there is no leading trim. The two sources are distinct original-parent
rows. Therefore both original children differ from two for every odd
d>=3. This closes two original-parent obligations, not merely the local
O-M89 obligation and not only original D4.

Applying exactly these two additions to the accepted previous ledger gives

| Original-parent parameter | Closed distinct rows | Remaining rows |
|---|---:|---|
| odd d>=5 | 15 of 18 | D3, M23, M45 |
| d=3 | 14 of 18 | D3, D7, M23, M45 |

The remaining full tuples, retaining their domains, are

| Operation | Complete child whose exclusion from two remains open |
|---|---|
| D3, odd d>=3 | (1,1,0,1,1,1,d,1,1) |
| M23, odd d>=3 | (1,2,1,1,1,d,1,1) |
| M45, odd d>=3 | (1,1,1,2,1,d,1,1) |
| D7 only at d=3 | (1,1,1,1,1,1,2,1,1) |

No value of these residual children is assigned by the new O theorem.
In particular the original parent is not proved to have value two;
neither general Q=3 nor a staircase formula follows.

## 7. Distinctness, full-domain DFA profiles, and scope

Every table exhausts all positive-coordinate decrements, adjacent merges,
and final deletion. The displayed grouped zero-block merges are literal
identical tuples. All other pairs are compared by equal length and then
simultaneous affine coordinate equations. Intersecting each solution set
with odd d>=3 leaves no further collision, including at d=3. Counts are
28 pairs for S, 45 for W, and 66 for V, totaling 139 exact row pairs.

Each canonical child word has form u E^(d+b) v. Writing d=3+2n, n>=0,
the profile columns record q=delta(0,u), seed exponent 3+b, seed state r,
delta(r,EE), and final state delta(r,v). Every seed is fixed by EE; hence
the state holds throughout the whole odd domain. The finite identities
are symbolic certificates, not sampled SG values or parameter sweeps.

The author record appended below contains the literal profiles and source
hashes. Its computation checks only the named one-layer tables, exact
row-pair equalities and specified legal edges. Positive nimbers follow
from the cited old contracts and the explicit complete mex in Section 2.

The mathematical conclusions are the new S=1, W=2 and V!=2 formulas on
odd d>=3, the consequent O=2 induction from its actual accepted O1 base,
and the two literal original-parent exclusions with the ledger above.
They depend on independent acceptance of the separately frozen even support
and its fixed-endpoint companion. Author table checks or this manuscript's
wording do not constitute independent acceptance of any claim.

## Appendix A. Complete literal DFA profiles
Each table has domain odd d=3+2n, n>=0. Every displayed r equals EE(r).

### S=(3,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D4 | `EEENNNN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D5 | `EEENNNEN` | 8 | 2 | 8 | 8 | `NEEN` | 2 |
| D6 | `EEENNNEN` | 8 | 3 | 5 | 5 | `NEN` | 8 |
| M12,M23,M34 | `EEENNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M45 | `EEENNN` | 2 | 4 | 2 | 2 | `NEEN` | 2 |
| M56 | `EEENNNEN` | 8 | 5 | 5 | 5 | `N` | 2 |
| drop | `EEENNNEN` | 8 | 3 | 5 | 5 | `N` | 2 |

### W=(1,2,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D2 | `ENENNNEN` | 3 | 3 | 11 | 11 | `NEEN` | 12 |
| D5 | `ENEENNNN` | 9 | 3 | 11 | 11 | `NEEN` | 12 |
| D6 | `ENEENNNEN` | 12 | 2 | 12 | 12 | `NEEN` | 12 |
| D7 | `ENEENNNEN` | 12 | 3 | 15 | 15 | `NEN` | 12 |
| M12 | `EEENNNEN` | 8 | 3 | 5 | 5 | `NEEN` | 5 |
| M23,M34,M45 | `ENEENNEN` | 14 | 3 | 16 | 16 | `NEEN` | 12 |
| M56 | `ENEENNN` | 12 | 4 | 12 | 12 | `NEEN` | 12 |
| M67 | `ENEENNNEN` | 12 | 5 | 15 | 15 | `N` | 12 |
| drop | `ENEENNNEN` | 12 | 3 | 15 | 15 | `N` | 12 |

### V=(1,1,1,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENENNNEN` | 3 | 3 | 11 | 11 | `NEEN` | 12 |
| D2 | `ENNENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D3 | `ENENNNNEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| D6 | `ENENENNNN` | 7 | 3 | 8 | 8 | `NEEN` | 2 |
| D7 | `ENENENNNEN` | 10 | 2 | 2 | 2 | `NEEN` | 2 |
| D8 | `ENENENNNEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |
| M12 | `EENENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M23 | `ENEENNNEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| M34,M45,M56 | `ENENENNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M67 | `ENENENNN` | 3 | 4 | 9 | 9 | `NEEN` | 9 |
| M78 | `ENENENNNEN` | 10 | 5 | 4 | 4 | `N` | 8 |
| drop | `ENENENNNEN` | 10 | 3 | 4 | 4 | `N` | 8 |

## Appendix B. Read-only accepted-source byte bindings
The source files were read as text from the repository snapshot. Their complete
bytes have the following SHA-256 values; no old source program was executed.

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md` | `c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440` |
| `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md` | `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d` |
| `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md` | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` |
| `CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md` | `3c63d9276a74f053d163947fcc8d65c0947c6c1414685396b6ac4750c5995048` |
| `CRIM4_Q_O_M23_M67_SHARED_REPLY.md` | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |
| `CRIM4_Q_D4_O_TERMINAL_REPLY.md` | `ed14a885ddf22fa95110ae30090cef35efcd51c7f27f572bf36b67375d7f85be` |
| `CRIM4_Q_D4_O_D3_REPLY.md` | `cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806` |
| `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md` | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` |
| `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| `CRIM4_Q_D4_O_TWO_REDUCTION.md` | `677b7b115756bb0030b0b85274245712b0b8a8e4fa3093a42daf6afe7e41723f` |
| `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `9aa3e389dd27f6f5a28d270a2f99e4c7bd8d3c42d37be908f1ee88e628a82f50` |
| `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `b701958f85d7bbf4980d3ef35658f7e1e9bedf7ec72fb4bf3d88021795ea53da` |

## Appendix C. Frozen new dependencies and author scope

| New companion | SHA-256 |
|---|---|
| `CRIM4_Q_O_M89_EVEN_SUPPORT.md` | `c8a7961843868d179741bf0babf7267cf0da5e8b30c50125defb3a97b8918be0` |
| `CRIM4_Q_O_M89_FIXED_ENDPOINTS.md` | `e9950546eed561a6ff9838c2d78a4953838003666ec15dc7029f351d50e3ae8b` |

This main manuscript contributes three complete family tables, 36 raw
operations, 30 within-table rows, 139 exact affine pair comparisons and
30 EE profiles. The newly written author program also checks the 21 specified
reply/application identities, including the central O reply and both
original-parent sources and responses. It does not assign positive values.

The main text has two new direct complete mexes (S and W), the one-step
V exclusion, and the O induction using its already accepted complete table.
The two companion manuscripts contribute four other complete mexes in
four tables: two fixed endpoint tables and two even family tables. Thus the
three manuscripts together contain seven newly inventoried tables with
73 raw operations and 56 rows summed within those tables, and six new direct
complete mex arguments. The inherited O table is not inventoried or counted
again. The original parent's eighteen-row table is likewise reused for the
two source identifications; only the displayed literal edges are checked here.

These are proof-object counts, not globally distinct game positions,
numerical samples, independent review grades, or a Lean formalization.
Independent Reviewer and fresh-context Verifier decisions must bind all
three exact mathematical files before the new statements are promoted.

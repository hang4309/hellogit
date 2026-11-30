# Q: the even five-left-one interface has value one

**Status:** independently reviewed for the stated new support lemmas,
odd terminal-zero and even-interface values, and the scoped central
application. The parent X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).
Review requirements in the preserved author body have been met for
its stated scope; the original frozen hashes and evidence are archived.
Fixed accepted repository checkpoint:
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`.
The new odd terminal-zero theorem cited in Section 1 is a separate
new dependency, not an input silently attributed to that checkpoint.

For every even integer c>=4, put

\[
 E_c=X_c(5,1)=(1,1,1,1,1,c,1).
\]

Subject only to acceptance of the separately frozen odd terminal-zero
proof specified in Section 1, this note proves

\[
 \boxed{G(E_c)=1\qquad(c\ge4\text{ even}).}                 \tag{1}
\]

The proof lists all fourteen different options of E_c. Six are P;
each of the other eight has an actual single legal move to an
established value-one position. The new supporting families also
have complete option classifications. There is no induction in c,
no assertion about an exact positive value from a rejecting DFA
state, and no hypothesis that an odd I_d=(1^5,d,1) has value one.

## 1. Exact inputs, notation and dependency order

All old results below are read at the fixed checkpoint above.
**Four** is `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`;
**FirstMerge** is `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`;
**Old** is `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`.

| Accepted input | Exact location and domain used |
|---|---|
| G(1^4,t)=1 for positive odd t | Four Part II, exact row formula; here t=c+1>=5 |
| G(S5)=1, S5=(1^5) | Four Part II.1 |
| G(1,1,0,1,c)=1 for even c>=2 | Four Part II.2, equation (2.1); here c>=4 |
| G(2,1,c,0)=1 for even c>=2 | Four Part III.4, final complete all-P argument; here c>=4 |
| G(2,1,1,1,c,0)=1 for even c>=2 | FirstMerge Section 3.2, first equality in (7); here c>=4 |
| Initial EE, final NN, even canonical length implies P | Old Lemma 1 |
| The complete P/N classification | Fixed 17-state DFA, used solely to prove SG 0 or to label an option as N |

The sole new external input is

\[
 G(Z_d)=1,\qquad Z_d=(1,1,1,1,1,d,0),\quad d\ge3\text{ odd}. \tag{Z}
\]

The separately frozen source for (Z) is
`/workspace/scratch/261f044369bd/even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`,
SHA-256
`f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3`.
Its separate new M45 support is
`CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`, SHA-256
`eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb`.
Both hashes were matched and the full Z proof was read to check its
scope and dependency direction before this note was frozen. Both
proofs still require independent review. The present note uses (Z) only in the
D6 row of Section 5, at d=c-1>=3. No helper in Sections 2--4 uses
(Z). Conversely the separate proof of (Z) does not use (1) or any
helper in this note; the dependency is one-way.

Canonical increments retain trailing zeros. D_i means decrementing
positive coordinate i by one and trimming any leading zeros;
M_ij, with j=i+1, means merging those adjacent coordinates; `drop`
means deleting the final coordinate, even when it is zero. Every
move label in a reply refers to its displayed child, not to an
earlier ancestor. A position with a value-one option cannot itself
have value one, by the defining mex rule.

Every parameter in Sections 2--5 is the same arbitrary even c>=4.
We will establish the new helpers in this acyclic order:

\[
 H_1,H_2,H_3,H_4\ ;\ \Theta\ ;\ A,B,C\ ;\ E.
\]

## 2. Four protected-end helpers

Define

\[
\begin{aligned}
 H_1(c)&=(2,0,0,1,c,0),& H_2(c)&=(2,1,0,0,c,0),\\
 H_3(c)&=(3,0,1,c,0),& H_4(c)&=(4,1,c,0).
\end{aligned}
\]

Each has canonical word length c+9, which is odd, and starts EE
and ends NN. Every option of each of these four families is P,
and hence

\[
 G(H_i(c))=1\qquad(i=1,2,3,4).                            \tag{2}
\]

Here is the complete deletion classification. Except for a first-E
deletion from H1 or H2, or a terminal-N deletion from any Hi, every
letter deletion retains protected EE/NN ends and gives even length,
so it is P by Old Lemma 1. No trimming occurs in these protected
cases. For H1,H2 the first-E children are respectively

\[
 (1,0,0,1,c,0),\qquad(1,1,0,0,c,0).
\]

Their fixed prefixes both end in DFA state 10. Reading E^c, for
even c>=4, reaches state 2, which is fixed by EE; the final NN
returns state 2. Thus both exceptional children are P.
The fixed prefixes preceding c in each Hi end in state 5.
Since E^(even) fixes state 5 and N sends 5 to 2, every terminal-N
child (obtained by removing the last zero) is also P. H3 and H4
start with at least three Es, so have no first-E exception.

For completeness the distinct increment options are all displayed
below. Each listed option has terminal DFA state 2. Repeated labels
in one row identify the exact operation collisions.

| Parent | Moves | Distinct child, SG 0 |
|---|---|---|
| H1 | D1 | (1,0,0,1,c,0) |
| H1 | D4 | (2,0,0,0,c,0) |
| H1 | D5 | (2,0,0,1,c-1,0) |
| H1 | M12, M23, M34 | (2,0,1,c,0) |
| H1 | M45 | (2,0,0,c+1,0) |
| H1 | M56, drop | (2,0,0,1,c) |
| H2 | D1 | (1,1,0,0,c,0) |
| H2 | D2 | (2,0,0,0,c,0) |
| H2 | D5 | (2,1,0,0,c-1,0) |
| H2 | M12 | (3,0,0,c,0) |
| H2 | M23, M34, M45 | (2,1,0,c,0) |
| H2 | M56, drop | (2,1,0,0,c) |
| H3 | D1 | (2,0,1,c,0) |
| H3 | D3 | (3,0,0,c,0) |
| H3 | D4 | (3,0,1,c-1,0) |
| H3 | M12, M23 | (3,1,c,0) |
| H3 | M34 | (3,0,c+1,0) |
| H3 | M45, drop | (3,0,1,c) |
| H4 | D1 | (3,1,c,0) |
| H4 | D2 | (4,0,c,0) |
| H4 | D3 | (4,1,c-1,0) |
| H4 | M12 | (5,c,0) |
| H4 | M23 | (4,c+1,0) |
| H4 | M34, drop | (4,1,c) |

H1 and H2 each have nine raw operations and six different children;
H3 has eight operations and six children; H4 has seven operations
and six children. The displayed collisions are the only ones for
every even c>=4. This includes c=4; no smaller-parameter positive
identity or hidden base case is required.

## 3. A shorter zero-containing terminal helper

Let

\[
 \Theta_c=(1,0,1,1,c,0).
\]

Its ten raw operations give exactly the following eight children:

| Moves | Distinct child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,c,0) | 2 | P |
| D3 | (1,0,0,1,c,0) | 2 | P |
| D4 | (1,0,1,0,c,0) | 2 | P |
| D5 | (1,0,1,1,c-1,0) | 2 | P |
| M12, M23 | (1,1,1,c,0) | 9 | M12 reaches fixed (2,1,c,0)=1, Four III.4 |
| M34 | (1,0,2,c,0) | 2 | P |
| M45 | (1,0,1,c+1,0) | 2 | P |
| M56, drop | (1,0,1,1,c) | 2 | P |

The two displayed pairs are the only collisions. There is a zero
option, for example drop, and every option avoids one. Therefore

\[
 \boxed{G(\Theta_c)=1.}                                  \tag{3}
\]

This step only calls an accepted value-one helper; in particular it
uses no new assertion about an odd interface.

## 4. Three terminal-zero replies for the even interface

Define

\[
\begin{aligned}
 A_c&=(1,0,1,1,1,c,0),\\
 B_c&=(1,1,1,0,1,c,0),\\
 C_c&=(1,1,2,1,c,0).
\end{aligned}
\]

We prove each has value one. The tables are complete; all positive
coordinates, all adjacent merges, and the terminal deletion appear.

### 4.1 The first-zero helper A

| Moves | Distinct child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,1,c,0) | 9 | M12 reaches fixed (2,1,c,0)=1 |
| D3 | (1,0,0,1,1,c,0) | 9 | M12 reaches Theta_c=1 by (3) |
| D4 | (1,0,1,0,1,c,0) | 2 | P |
| D5 | (1,0,1,1,0,c,0) | 2 | P |
| D6 | (1,0,1,1,1,c-1,0) | 2 | P |
| M12, M23 | (1,1,1,1,c,0) | 2 | P |
| M34 | (1,0,2,1,c,0) | 2 | P |
| M45 | (1,0,1,2,c,0) | 2 | P |
| M56 | (1,0,1,1,c+1,0) | 2 | P |
| M67, drop | (1,0,1,1,1,c) | 2 | P |

There are twelve raw operations and ten distinct children. Both
non-P children have the displayed legal value-one reply, and drop
is an actual zero option. Thus G(A_c)=1.

### 4.2 The later-zero helper B

| Moves | Distinct child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,0,1,c,0) | 12 | Drop its final zero to fixed (1,1,0,1,c)=1, Four II.2 |
| D2 | (1,0,1,0,1,c,0) | 2 | P |
| D3 | (1,1,0,0,1,c,0) | 9 | M12 reaches H1(c)=1 |
| D5 | (1,1,1,0,0,c,0) | 9 | M12 reaches H2(c)=1 |
| D6 | (1,1,1,0,1,c-1,0) | 2 | P |
| M12 | (2,1,0,1,c,0) | 2 | P |
| M23 | (1,2,0,1,c,0) | 9 | M12 reaches H3(c)=1 |
| M34, M45 | (1,1,1,1,c,0) | 2 | P |
| M56 | (1,1,1,0,c+1,0) | 2 | P |
| M67, drop | (1,1,1,0,1,c) | 2 | P |

There are twelve operations and ten distinct children. The four
non-P children have value-one replies from fixed Four or from (2).
Drop is a zero option. Hence G(B_c)=1.

### 4.3 The middle-two helper C

| Moves | Distinct child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,2,1,c,0) | 12 | D1 trims to fixed (2,1,c,0)=1, Four III.4 |
| D2 | (1,0,2,1,c,0) | 2 | P |
| D3 | (1,1,1,1,c,0) | 2 | P |
| D4 | (1,1,2,0,c,0) | 2 | P |
| D5 | (1,1,2,1,c-1,0) | 2 | P |
| M12 | (2,2,1,c,0) | 2 | P |
| M23 | (1,3,1,c,0) | 9 | M12 reaches H4(c)=1 |
| M34 | (1,1,3,c,0) | 2 | P |
| M45 | (1,1,2,c+1,0) | 2 | P |
| M56, drop | (1,1,2,1,c) | 2 | P |

There are eleven operations and ten different children. The only
two non-P children have value-one replies. Drop is a zero option,
and thus G(C_c)=1. Combining these three complete mex arguments,

\[
 \boxed{G(A_c)=G(B_c)=G(C_c)=1.}                         \tag{4}
\]

## 5. All fourteen children of the even interface

E_c has seven positive coordinates, giving seven decrements,
six merges and one final deletion. All fourteen children are
different for every even c>=4:

| Move | Complete child | DFA state | Why the child avoids SG 1 |
|---|---|---:|---|
| D1 | (1,1,1,1,c,1) | 5 | M56 reaches (1^4,c+1)=1, fixed Four II |
| D2 | (1,0,1,1,1,c,1) | 8 | D7 reaches A_c=1 by (4) |
| D3 | (1,1,0,1,1,c,1) | 14 | P |
| D4 | (1,1,1,0,1,c,1) | 8 | D7 reaches B_c=1 by (4) |
| D5 | (1,1,1,1,0,c,1) | 14 | P |
| D6 | (1,1,1,1,1,c-1,1) | 9 | D7 reaches Z_(c-1)=1 by the separate new input (Z) |
| D7 | (1,1,1,1,1,c,0) | 9 | M12 reaches fixed (2,1,1,1,c,0)=1, FirstMerge 3.2 |
| M12 | (2,1,1,1,c,1) | 8 | D6 reaches the same fixed (2,1,1,1,c,0)=1 |
| M23 | (1,2,1,1,c,1) | 14 | P |
| M34 | (1,1,2,1,c,1) | 8 | D6 reaches C_c=1 by (4) |
| M45 | (1,1,1,2,c,1) | 14 | P |
| M56 | (1,1,1,1,c+1,1) | 2 | P |
| M67 | (1,1,1,1,1,c+1) | 14 | P |
| drop | (1,1,1,1,1,c) | 12 | Drop c to fixed S5=1 |

The decrement children have seven coordinates and differ at their
changed coordinates, apart from D1 which trims its first zero and
has six coordinates. That D1 child has four initial 1s, central c,
and final 1. The six-coordinate merge children have either a new
2 in one of the first four positions, central c+1, or final c+1;
the drop child ends in c. Since c>=4, none can coincide with D1
or one another. The affine collision check also verifies this over
the complete domain, including c=4, without sampling values of c.

Six children are P, so zero occurs. Every other child has the
displayed single value-one reply, and therefore no child has value
one. The complete mex is 1, proving (1). The parameter call
d=c-1 to (Z) is odd and at least three, including the endpoint
c=4. All fixed even-spike calls use c>=4 inside their already
proved c>=2 domains.

## 6. Scope and evidence record

The result is the even-interface theorem (1) on c>=4. It does not
assume or prove the parent target X5(6,2)=2, nor does it determine
an exact value of X_c(5,2). It provides the actual reply the parent
task requested: deleting the last 1 of X_c(5,2) reaches E_c=1,
and hence X_c(5,2) is not of value one. The previously accepted
central reduction R2 may then be applied separately by the
coordinator. No old proof is repeated here.

The author's new evidence files are:

- `inspect_even_interface.py` and its emitted JSON: the named E
  parent, fourteen operations, exact affine collision equations,
  and DFA states for all even c>=4.
- `inspect_terminal_supports.py` and its emitted JSON: the three
  expressly named A,B,C parents, one-step operations only.
- `inspect_named_helpers.py` and its emitted JSON: the four
  expressly named Hi parents and Theta, one-step operations only.
- `check_literal_replies.py` and its emitted JSON: the displayed
  one-step replies with exact affine tuple equality and old/new
  dependency labels.

These programs contain no SG evaluation, mex computation, recursive
game-tree routine, recursive successor expansion, parameter sweep
or call to an old checker. They AST-read only the literal transition
table from the fixed DFA file. All c-dependent DFA statements use
c=4+2k symbolically: after the four necessary E transitions (with
the stated +/-1 adjustment) the reached state is fixed by a further
EE. The remaining fixed suffix is read exactly. This proves every
listed state for arbitrary k>=0, rather than testing a finite set.
Positive values come exclusively from the displayed mex arguments
and the explicitly cited fixed or separate new proofs.

The fixed source SHA-256 values are:

| Source | SHA-256 |
|---|---|
| Four | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| FirstMerge | `42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec` |
| Old | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| DFA literal source | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |

The author is not the independent reviewer of this draft or of (Z).

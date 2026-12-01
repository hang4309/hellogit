# Minimal next step: the original-parent D3 child

**Unpromoted author continuation, outside the three frozen O-M89 manuscripts.**
Those manuscripts are unchanged and remain subject to their ongoing independent
review and fresh verification. This note neither enlarges their scope nor claims
an independent result. Source research files are read only.

The source in this note is exactly

\[
D^{\mathrm{src}}_d=(1,1,0,1,1,1,d,1,1),\qquad d\ge3\text{ odd},
\]

the D3 child of P_d=(1,1,1,1,1,1,d,1,1). It differs from the seven-coordinate
short witness (1,1,0,1,1,1,d) in the old `CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md`.
No theorem for that shorter witness is imported here.

The smallest useful conclusion is an exact one-step inventory. No direct
value-two reply has yet been proved. A concrete next candidate is

\[
A_d=(1,1,0,0,1,1,d,1,1),\qquad d\ge3\text{ odd},
\]

reached by local D4. Its established zero and one options prove G(A_d)>=2;
the equality G(A_d)=2 remains a distinct proof obligation. No auxiliary package
or full A table is developed in this minimal continuation.

## 1. Complete original-D3 one-step table

The positive coordinates are 1,2,4,5,6,7,8,9. Their eight decrements,
eight adjacent merges and drop give seventeen raw operations. Exactly
M23=M34 coincide, so there are sixteen distinct children.

| Local operation(s) | Complete child | DFA state | Current exact information |
|---|---|---:|---|
| D1 with leading trim | (1,0,1,1,1,d,1,1) | 5 | M12 reaches old (1,1,1,1,d,1,1)=2, so not two |
| D2 | (1,0,0,1,1,1,d,1,1) | 8 | Value-two status unresolved |
| D4 | A_d=(1,1,0,0,1,1,d,1,1) | 8 | G(A_d)>=2 by Section 3; equality unresolved |
| D5 | (1,1,0,1,0,1,d,1,1) | 9 | Value-two status unresolved |
| D6 | (1,1,0,1,1,0,d,1,1) | 14 | P, value zero |
| D7 | (1,1,0,1,1,1,d-1,1,1) | 9 | Value-two status unresolved; actual minimum d-1=2 |
| D8 | (1,1,0,1,1,1,d,0,1) | 14 | P, value zero |
| D9 | (1,1,0,1,1,1,d,1,0) | 9 | Value-two status unresolved |
| M12 | (2,0,1,1,1,d,1,1) | 2 | P, value zero |
| M23,M34 | (1,1,1,1,1,d,1,1) | 14 | P, value zero |
| M45 | (1,1,0,2,1,d,1,1) | 9 | Value-two status unresolved |
| M56 | (1,1,0,1,2,d,1,1) | 14 | P, value zero |
| M67 | (1,1,0,1,1,d+1,1,1) | 9 | Value-two status unresolved; actual minimum d+1=4 |
| M78 | (1,1,0,1,1,1,d+1,1) | 14 | P, value zero |
| M89 | (1,1,0,1,1,1,d,2) | 9 | Value-two status unresolved |
| drop | (1,1,0,1,1,1,d,1) | 12 | Value-two status unresolved |

D3 is not legal because the third coordinate is zero. Internal and final
zeros are retained. The D1 child's M12 is a genuine reply from that child,
not a direct move of Dsrc to X_d(4,2). The target value two is the old
`CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1), which explicitly covers all
odd d>=3 including its actual d=3 endpoint.

There are six P rows and one further row rigorously excluded from two.
The nine remaining possible direct value-two replies have operation labels

\[
\mathcal C=\{D2,D4,D5,D7,D9,M45,M67,M89,\mathrm{drop}\}.
\tag{1}
\]

Their full tuples and common odd-d>=3 domain are in the table; no rejecting
DFA state is assigned a positive nimber.

## 2. What the newly authored O=2 result does and does not supply here

The current O result, conditional on acceptance of the three frozen M89
manuscripts, concerns exactly

\[
O_t=(1,1,1,0,0,1,t,1,1),\qquad t\ge3\text{ odd},
\]

with its older actual O1 base. None of the sixteen direct children in
Section 1 is this tuple for a positive odd t. Thus the new O theorem does
not immediately give a direct value-two reply from Dsrc by literal identity.

A direct conjugate identification with O_t also fails on this family.
Dsrc has row count 9 and width d+7. Every decrement child has width d+6,
every merge child has width d+7, and drop has width d+6. Conjugation
exchanges row count and width, while O_t always has row count 9. Hence a
conjugate child can equal O_t only when d=3 and the child is a decrement
or drop; merge children already have width at least 10.

At d=3, D1 and drop have eight rows, so their conjugates have width 8.
Matching O_t would require t+6=8, or t=2, outside its positive-odd domain.
Every other decrement child has nine rows, so a possible match would have
t=3. The actual tuple O3 is self-conjugate under boundary-word reversal
and E/N exchange. None of these listed decrement children equals O3;
therefore none has conjugate O3 either. This deals explicitly with the
only possible d=3 boundary instead of extrapolating a stable argument.

This rules out only literal and direct-conjugate reuse of O=2 as a
single value-two option. It does not rule out later proofs using O as a
support inside a different candidate's complete table.

## 3. A precise next candidate with zero and one already supplied

Use the actual D4 move

\[
D^{\mathrm{src}}_d\xrightarrow{D4}
A_d=(1,1,0,0,1,1,d,1,1).
\tag{2}
\]

This candidate has two explicitly known options:

| A operation | Complete target | Value and exact justification |
|---|---|---|
| drop | (1,1,0,0,1,1,d,1) | Zero by the profile below |
| D9 | (1,1,0,0,1,1,d,1,0) | One by the exact old OAE-prefix terminal theorem |

The zero target has canonical word

\[
\texttt{ENENNNENEN}\ E^d\ \texttt{NEN}.
\]

The literal DFA gives prefix state 10, state 4 after the actual least
EEE, EE fixes 4, and suffix NEN takes 4 to accepting state 2. Thus the
zero assertion holds for every odd d>=3, including d=3.

The value-one target is already identified explicitly in
`CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Section 9. Its exact prefix
mu=(1,1,0,0,1,1) has top-to-bottom rows (4,3,2,2,2,1) and column
heights (6,5,2,1), with each odd-indexed entry even; hence mu is OAE.
`CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Section 3.3, Theorem 3 applies
to this precise prefix and suffix Y_d(1)=(d,1,0), with odd d>=3 and
odd n=1. It gives the displayed exact value one. This is the specific
proved SG-1 lift, not a general positive-value preservation rule.

Consequently

\[
\boxed{G(A_d)\ge2\quad(d\ge3\text{ odd}).}
\tag{3}
\]

A complete proof that every A option avoids two would prove A_d=2,
and (2) would then close original D3. That is the clearly scoped next
obligation. This minimal continuation does not assert that A=2 is true,
does not assign A an exact value, and does not expand its full table or
start additional support families.

## 4. Exact residual logic and stop point

Let Opt(Dsrc_d) denote its full sixteen-child set and let C_d be the
nine full positions selected in (1). The complete table proves

\[
\exists Z\in\mathrm{Opt}(D^{\mathrm{src}}_d):G(Z)=2
\iff \exists Z\in C_d:G(Z)=2.
\tag{4}
\]

Because zero is known to occur, the exact mex condition is

\[
G(D^{\mathrm{src}}_d)=2\iff
[\exists Z\in\mathrm{Opt}(D^{\mathrm{src}}_d):G(Z)=1]
\ \land\ [\forall Z\in C_d:G(Z)\ne2].
\tag{5}
\]

No value-one option of Dsrc has been established here. Thus (4) must not
be relabeled as an unconditional equivalence between Dsrc!=2 and the
existence of a two-valued reply: absence of all one-valued options is
another possible reason for Dsrc!=2. Neither route is completed.

This note closes no additional original-parent row. The previous M89
package's conditional ledger remains 15/18 for odd d>=5 and 14/18 at
d=3, pending that package's independent acceptance; original D3 remains
among its residuals. The next chosen candidate is exactly A_d in (2).

## 5. Symbolic one-layer scope

The sole new complete table is Dsrc: 17 raw operations, 16 within-table
rows, 120 affine row-pair comparisons and 16 seed/EE/suffix profiles.
Each pair of different rows is separated by unequal length or by solving
all coordinate equations simultaneously and excluding every solution in
odd d>=3. There is no additional collision at d=3.

The two specified A options and the one fixed O3 conjugacy are checked
individually; no A option table is generated. The author record uses only
one-layer affine operations and literal finite-state transitions. It
computes no SG value, traverses no game tree, performs no numerical
parameter sweep, and does not modify the frozen M89 mathematics.

### Complete Dsrc profiles

Write d=3+2n, n>=0. Every r below is fixed by EE. Accepting final states
are exactly zero inputs; other states are only non-P labels.

| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNENENEN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| D2 | `ENNNENENEN` | 10 | 3 | 4 | 4 | `NENEN` | 8 |
| D4 | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NENEN` | 8 |
| D5 | `ENENNENNEN` | 14 | 3 | 16 | 16 | `NENEN` | 9 |
| D6 | `ENENNENENN` | 9 | 3 | 11 | 11 | `NENEN` | 14 |
| D7 | `ENENNENENEN` | 12 | 2 | 12 | 12 | `NENEN` | 9 |
| D8 | `ENENNENENEN` | 12 | 3 | 15 | 15 | `NNEN` | 14 |
| D9 | `ENENNENENEN` | 12 | 3 | 15 | 15 | `NENN` | 9 |
| M12 | `EENNENENEN` | 8 | 3 | 5 | 5 | `NENEN` | 2 |
| M23,M34 | `ENENENENEN` | 3 | 3 | 11 | 11 | `NENEN` | 14 |
| M45 | `ENENNEENEN` | 14 | 3 | 16 | 16 | `NENEN` | 9 |
| M56 | `ENENNENEEN` | 9 | 3 | 11 | 11 | `NENEN` | 14 |
| M67 | `ENENNENEN` | 12 | 4 | 12 | 12 | `NENEN` | 9 |
| M78 | `ENENNENENEN` | 12 | 4 | 12 | 12 | `NEN` | 14 |
| M89 | `ENENNENENEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| drop | `ENENNENENEN` | 12 | 3 | 15 | 15 | `NEN` | 12 |

### Read-only source bindings

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `b701958f85d7bbf4980d3ef35658f7e1e9bedf7ec72fb4bf3d88021795ea53da` |

The new O theorem was considered only conditionally from the still-frozen
`CRIM4_Q_O_M89_REPLY_TWO.md`, SHA-256
`e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c`.
None of the unconditional next-task conclusions relies on its acceptance.

# Q: a complete value-two reply closes the local O-D2 row

**Author mathematical manuscript; independent review and fresh verification
are separate.** Fixed accepted repository input:
`ad41ccec394051a4014da064dd8f3180041d728f`.

For every odd integer d>=3 define the full local tuples

$$C_d=(1,0,1,0,0,1,d,0,1),\qquad
A_d=(1,0,1,0,0,1,d,1,1).$$

This manuscript proves, from the exact companion results listed below,

$$\boxed{G(C_d)=2,\qquad G(A_d)\ne2
\quad(d\ge3\text{ odd}).}\tag{1}$$

The literal move A_d --D8--> C_d supplies the exclusion for A.
A is the D2 child of O_d=(1,1,1,0,0,1,d,1,1). Thus (1) closes
exactly **O-local D2**, leaving only O-local M89 as a universal
noncentral no-two obligation. The central condition remains
separate at an arbitrary fixed d. No exact A value or O equality
is asserted.

The new C here is not the old central O child. To avoid confusion,
the latter will be denoted B_d=(1,1,1,0,0,1,d-1,1,1) throughout
this manuscript. All operation indices are local to the complete
tuple beside them.

## 1. Exact inputs and acyclic dependency order

The rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are a
positive-coordinate decrement with only newly leading zeros
trimmed, an adjacent merge, and deletion of the final coordinate.
Internal and final zeros remain.

The accepted 17-state P/N DFA starts at state 0, uses E/N columns,
and accepts {0,1,2,4,10,14,16}. Its literal assignments in
`crim4_family_automaton_check.py` are read as data. The old program
is not executed. Only acceptance supplies value zero; a rejecting
state never supplies an exact positive value.

The one positive old contract used directly in the C proof is

$$G(1,1,0,0,c,0,1)=2\qquad(c\ge4\text{ even}),\tag{CF}$$

from `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part I Section 7,
the C-prefix F theorem at q=0,k=1. Its prefix C is (1,1,0,0),
unrelated to this manuscript's C_d. We call (CF) only at c=d+1>=4.

The four new mathematical dependencies are byte-bound as follows.
Each file is hash-checked before its mathematical text is read.
Independent acceptance of this main theorem requires acceptance
of these precise companion statements as well.

| Companion under research/ | Exact imported results and domain | SHA-256 |
|---|---|---|
| CRIM4_Q_O_D2_SHORT_SUPPORT.md | Section 3: G(K_d)=2, K_d=(1,0,1,0,0,1,d), odd d>=3 | 010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255 |
| CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md | Section 6: G(T_c)=2, T_c=(1,0,1,0,0,0,c,0,1), even c>=2, with the actual T2 base proved separately before the induction step | 4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be |
| CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md | Section 4: G(P_c)=2, P_c=(1,0,1,0,c,0,1), even c>=4 | 9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622 |
| CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md | Sections 2-4: G(T1_d)=1 for T1_d=(1,0,1,0,0,1,d,0,0); G(J0_d)=2 for J0_d=(1,0,0,1,d,0); G(J4_d)=2 for J4_d=(1,0,0,0,0,1,d,0); all odd d>=3 | ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15 |

The terminal-support J4 theorem uses the short-support theorem
L_d=(1,0,0,0,0,1,d)=1 at unchanged odd d>=3. That short theorem
is proved from its actual old d=1 base by strict descent; it does
not use any C or terminal-support value. The even T theorem uses
its own actual T2 base and induction on (c-2)/2; it does not use C.
The even P theorem uses only old inputs and its own two earlier
supports. Thus old inputs precede these supports, and all supports
precede the complete C proof. There is no C/O induction in (1),
no smaller-C hypothesis, and no dependency back from a support to C.

The separately recorded `CRIM4_Q_O_D2_D3_REPLY_OBSTRUCTION.md`
proves a different candidate exclusion. It is not an input to this
main C proof. In particular its J_d=(1,0,0,0,0,1,d,2) is not the J4
ending in 0 used here.

## 2. Complete C table and eight actual value-two replies

C has five positive coordinates, eight adjacent pairs and drop:
fourteen raw operations. The groups M12=M23, M34=M45=M56 and
M78=M89 are the displayed duplicates, leaving ten distinct rows.

| C operation(s) | Complete child | Exact value or actual reply excluding two |
|---|---|---|
| D1 and leading trim | (1,0,0,1,d,0,1) | drop -> J0_d=(1,0,0,1,d,0)=2 |
| D3 | (1,0,0,0,0,1,d,0,1) | drop -> J4_d=(1,0,0,0,0,1,d,0)=2 |
| D6 | (1,0,1,0,0,0,d,0,1) | D7 -> T_(d-1)=(1,0,1,0,0,0,d-1,0,1)=2 |
| D7 | (1,0,1,0,0,1,d-1,0,1) | D6 -> the same T_(d-1)=2 |
| D9 | T1_d=(1,0,1,0,0,1,d,0,0) | Exactly 1, terminal-support theorem |
| M12,M23 | (1,1,0,0,1,d,0,1) | M56 -> (1,1,0,0,d+1,0,1)=2 by old (CF) |
| M34,M45,M56 | (1,0,1,0,1,d,0,1) | M56 -> P_(d+1)=(1,0,1,0,d+1,0,1)=2 |
| M67 | (1,0,1,0,0,d+1,0,1) | M12 -> (1,1,0,0,d+1,0,1)=2 by old (CF) |
| M78,M89 | (1,0,1,0,0,1,d,1) | drop -> K_d=(1,0,1,0,0,1,d)=2 |
| drop | (1,0,1,0,0,1,d,0) | P, value 0 |

Every arrow on the right starts in the displayed C child. It is
one legal move from that child, so it excludes the value two for
that child. None of these two-move paths from C is counted as a
direct C option of value two.

The D1 operation trims the two newly leading zeros and leaves
exactly (1,0,0,1,d,0,1); the other zeros in that tuple remain.
In the M34/M45/M56 row the child's fifth and sixth coordinates
are 1,d. Its M56 therefore gives (1,0,1,0,d+1,0,1), with
exactly one zero before the parameter. The M67 child's M12
merges its first 1 with its following zero and leaves the two
zeros before d+1 in the (CF) target. These are literal identities,
not general zero-sliding or prefix-invariance principles.

All unchanged d calls lie in odd d>=3. Both d+1 calls have even
parameter at least four. The two central-support calls use the
even parameter d-1>=2. At d=3 they call the actual proved T2,
not a c>=4 statement. The complete T2 base uses its own Z2=1,
fixed E2=(1,0,1,0,0,0,2)=2, actual CF2, and the displayed
fixed conjugate replies in its companion; it assumes no T0 or C3.

The last row supplies zero and D9 supplies one. The other eight
rows have value-two options and hence avoid two. Consequently
every option avoids two and both smaller nonnegative values occur:

$$\boxed{G(C_d)=\operatorname{mex}\{G(Y):C_d\to Y\}=2
\quad(d\ge3\text{ odd}).}\tag{2}$$

No exact value of any of the eight reply-bearing children is
needed or assigned.

## 3. Whole-domain P/N identities and collision completeness

For every child write its canonical word u E^(d+b) v. The table
gives q=delta(0,u), the actual minimum exponent 3+b, the seed
r=delta(q,E^(3+b)), delta(r,EE), and the final suffix image.

| C operation(s) | u | q | Minimum exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENNNEN | 10 | 3 | 4 | 4 | NNEN | 5 |
| D3 | ENNNNNEN | 10 | 3 | 4 | 4 | NNEN | 5 |
| D6 | ENNENNNN | 2 | 3 | 4 | 4 | NNEN | 5 |
| D7 | ENNENNNEN | 5 | 2 | 5 | 5 | NNEN | 5 |
| D9 | ENNENNNEN | 5 | 3 | 8 | 8 | NNN | 5 |
| M12,M23 | ENENNNEN | 3 | 3 | 11 | 11 | NNEN | 12 |
| M34,M45,M56 | ENNENNEN | 8 | 3 | 5 | 5 | NNEN | 5 |
| M67 | ENNENNN | 5 | 4 | 5 | 5 | NNEN | 5 |
| M78,M89 | ENNENNNEN | 5 | 3 | 8 | 8 | NEN | 5 |
| drop | ENNENNNEN | 5 | 3 | 8 | 8 | NN | 2 |

Since every odd d>=3 has the form 3+2n, n>=0, and each seed is
EE-fixed, these identities hold over the whole domain. The sole
accepting row is drop. Every other state is only a nonzero record;
its value or exclusion in Section 2 comes from the mathematical
certificates there.

The complete tuples in Section 2 are affine in d. For all 45
unordered pairs of different rows, first compare their lengths;
for equal lengths solve every coordinate equality simultaneously.
No solution is an odd integer d>=3. This checks the actual d=3
boundary as part of the whole domain and leaves no hidden extra
duplicate. These are exact affine equations, not sampled parameter
values. All ten children have variable profiles; there are no
fixed child words in this C table.

## 4. Actual O-local D2 closure

The complete source identities are

$$O_d=(1,1,1,0,0,1,d,1,1)
\xrightarrow{D2}A_d=(1,0,1,0,0,1,d,1,1)
\xrightarrow{D8}C_d=(1,0,1,0,0,1,d,0,1).$$

The second edge decrements A's penultimate 1 and retains the last
1. Since its target has value two by (2), the mex definition
gives G(A_d)!=2 for every odd d>=3. This is an actual value-two
reply from the O-D2 child, closing that one O exclusion. It is not
a direct option of O of value two and proves no exact A value.

## 5. One remaining noncentral obligation and exact quantifiers

At the fixed input, Q Section 35 leaves precisely the two universal
noncentral O obligations D2 and M89. Its complete O table, previous
closures, and zero/one witnesses remain accepted. Applying Section 4
removes D2 and leaves

$$V_d=(1,1,1,0,0,1,d,2),\qquad
G(V_d)\ne2\quad(d\ge3\text{ odd})\tag{R}$$

as the sole universal **noncentral** obligation. This is O's M89
child. It remains unproved.

For an arbitrary fixed odd d>=3, keep the old central O child

$$B_d=(1,1,1,0,0,1,d-1,1,1).$$

The exact pointwise statement is therefore

$$\boxed{G(O_d)=2\iff
\bigl(G(B_d)\ne2\ \text{and}\ G(V_d)\ne2\bigr).}\tag{3}$$

There are two pointwise conditions in general. The accepted
`CRIM4_Q_D4_O_TWO_REDUCTION.md`, Sections 5-6, gives the actual
base G(O1)=2 and the literal edge B_d --D7--> O_(d-2).
At d=3 its target is O1, so B3!=2 is already proved and (3)
reduces to the single condition G(V3)!=2. For larger d the central
condition is removed by this reply only after the smaller O_(d-2)
value two has been established.

In particular the following is a conditional equivalence:

$$\boxed{
\bigl[\forall d\ge3\text{ odd},\ G(O_d)=2\bigr]
\iff
\bigl[\forall d\ge3\text{ odd},\ G(V_d)\ne2\bigr].
}\tag{4}$$

For the forward implication V_d is an O_d option. For the reverse
implication assume (R) on the entire domain and induct on
n=(d-1)/2, with the actual O1 base at n=0. At d>=3 the reply
to O_(d-2) uses rank n-1, excludes B_d from two, and (R)
excludes the sole remaining noncentral row. The old complete O
table and its zero/one witnesses then give O_d=2. This establishes
the equivalence, not either side. No O3 or other d>=3 equality
has been proved by this manuscript.

The original parent X_d(6,2) remains 13/18 closed for odd d>=5,
with D3,D4,D5,M23,M45 open. At d=3 its D7 is also open, so
the count remains 12/18. O=2, original D4, the original-parent
equality, general Q=3 and the staircase formula all remain unproved.

## 6. Proof objects, acceptance boundary and next task

This main manuscript has one complete parameterized C table,
14 raw operations, 10 within-table distinct rows, 45 affine pair
comparisons, 10 minimum-seed/EE/suffix identities, and one complete
mex proof. Its eight support replies are separate literal edge
checks. The O-to-A and A-to-C identifications, and the imported
central B-to-smaller-O edge, are three additional context edges;
they are not additional complete option tables or mex proofs.

The companion tables and the separate D3-candidate obstruction
are counted in their own manuscripts. No exploratory A table or
duplicate T2 specialization is added to this main count. The old
complete O table and its actual O1 conjugacy are fixed inputs,
not new theorem or fixed-conjugacy counts.

The author's bookkeeping reads pinned source bytes, regenerates
only the named C one-layer table, solves the full affine row
equations, checks literal DFA profiles and the eleven stated edges,
and records exact parameter domains and dependency hashes. It does
not compute Grundy values. Author observations are not independent
review acceptance or a formalization. No SG evaluator, recursive
game tree, numerical parameter sweep, old mathematical checker or
certificate, or CI is executed.

Continue only Q, now prioritizing O-M89=(1,1,1,0,0,1,d,2).
Preserve the actual central premise and all endpoint domains.
The completed O-D2, O-D8 and O-M12 rows do not need reopening;
the previously retired Kshort/W/S/R/H/L^M45 routes remain retired.
PR #5 stays Draft, with no merge, main edit or baseline synchronization.

## Appendix. Fixed accepted source identities

All files below are read with git show at the accepted pin above.
The Q and O source hashes bind the current scope and inherited
conditional reduction, not an execution of an old checker.

| Source under research/ | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 2db86ea053bc54048948511baf8a24b08c41e0a856fe58185e09147032bb58d0 |
| CRIM4_Q_D4_O_TWO_REDUCTION.md | 0ce8f97fe5323fb878505c2af6c4003e5564085a0224ab976818241a150edc87 |
| CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md | dc9b7050a17783d48e0124fdb9ebe2b8d0d8e9ba2460f8eac09e0bdbc829ab05 |

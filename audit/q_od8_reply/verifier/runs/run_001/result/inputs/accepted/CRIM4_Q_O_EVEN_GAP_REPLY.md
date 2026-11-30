# Q: one even-spike value-two family closes two local O exclusions

**Mathematical manuscript.** Fixed repository input:
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
Independent acceptance belongs to the accompanying review and verification
record; this author's bookkeeping is not an independent grade.

For every even integer c>=4, define

$$K_c=(1,1,1,0,0,0,c,1).$$

We prove

$$\boxed{G(K_c)=2\quad(c\ge4\text{ even}).}\tag{1}$$

Consequently, for every odd d>=3 the two exact children of
`O_d=(1,1,1,0,0,1,d,1,1)` satisfy

$$\boxed{G(1,1,1,0,0,0,d,1,1)\ne2,\qquad
G(1,1,1,0,0,1,d+1,1)\ne2.}\tag{2}$$

These are **O's local D6 and M78 rows**, not the original parent's
D6 or a differently numbered row. The replies are respectively
M78 and D6 to the same K_(d+1). Both are actual single moves from
their source child. No value at c=2 is asserted or needed.

The proof uses seven explicitly named complete one-layer tables,
four short lower bounds supplied by actual 0/1/2 options, and old
positive values on their exact domains. It makes no induction call
to K and does not assume any value of O or of the original parent.

## 1. Rules and exact dependencies

The composition game is `CRIM4_COMPOSITION_GAME.md`, Sections 1-2:
decrement one positive coordinate, trimming only leading zeros;
merge adjacent coordinates by summing them; or delete the final
coordinate. Internal and final zeros stay. All move labels below
refer to the tuple in the row where they are used.

Let Four denote `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`.
The following are fixed, already-published inputs at the pinned commit.

| Contract | Exact positive statement and domain |
|---|---|
| Hooks | Four Part III, stated hook input: G(1,0^k,t)=3 if k+t is even and 0 otherwise, k>=0,t>=1. Used at k=3,5 and even t=c>=4. |
| N-row | Four Part I Section 6: G(1,1,0,c)=1 for positive even c. |
| M-row | Four Part I Section 6: G(2,0,0,c)=0 for positive even c. |
| C-row | Four Part I Section 6: G(1,1,0,0,t)=1 for positive odd t and 2 for positive even t. |
| R2 | Four Part III Section 2, (2.3): G(1,0,0,c,0)=1 for positive even c. |
| Old T | Four Part II Section 4, (4.3): G(2,1,0,t)=1 for odd t>=3. |
| F3/F4/R3/R4 | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, (2)-(5): at positive even c, G(1,0^3,c,1)=1, G(1,0^4,c,1)=2, G(1,0^3,c,0)=2, G(1,0^4,c,0)=1. |
| Old L | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 3, (6): G(1,1,0,0,0,t)=2 for every positive odd t. |
| Old rectangle K | The same note, Section 4, (7): G(2,0,0,0,t,0)=2 for odd t>=3. |
| Even short R/L | `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md`, Section 2, (2): G(2,0,0,0,c)=2 and G(1,1,0,0,0,c)=1 for even c>=2. |
| Short V | The same note, Section 3, (3): G(2,1,0,0,0,c)=2 for even c>=2; G(2,1,0,0,0,t)=1 for odd t>=3. Its odd assertion is deliberately not extended to t=1. |
| Wj and Ej | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 4.2, (4): G(2,1,0,0,t,1)=1 for odd t>=3; Section 3.3, (3): G(2,1,0,0,c,0)=1 for even c>=2. |
| Three-two-zero row | `CRIM4_Q_THREE_TWO_ZERO_ROW.md`, (1): G(3,0,0,t)=2 for every positive odd t. |
| EvenL | `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Section 7: G(2,0,0,c,1)=1 for even c>=4. This lower bound is retained exactly. |

Two additional inputs are supplied by the separately frozen companion
`CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`, SHA-256

`55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c`.

Its hash was checked before use. Acceptance of this note requires
independent acceptance of that companion as well. Only these two
precise results are imported:

$$G(3,0,0,0,c,0)=1\quad(c\ge2\text{ even})\tag{C1}$$

from its Section 3, (3), with its parameter d=c+1; and

$$G(1,2,0,0,0,t,1)=2\quad(t\ge1\text{ odd})\tag{C2}$$

from its Section 5, (6). We use C2 only at t=c-1>=3.
The companion establishes C1 directly from all-P children and C2
by a strict decreasing induction with an actual t=1 base. Neither
proof uses any even K value, any theorem below, or O=2.

The P/N input is the literal 17-state DFA in
`crim4_family_automaton_check.py`, initial state 0, columns E,N,
accepting states `{0,1,2,4,10,14,16}`. A rejecting state is never
used to assign a positive nimber.

Every new parameter below is even c>=4. The dependency order is
old inputs and C1/C2 -> E,T,F -> J,N -> M -> K. The four lower
bounds in Section 3 use only old inputs and DFA, so they precede
all new exact families.

## 2. Three short direct value-two supports

### 2.1 The middle-isolated-one row E

Let `E_c=(1,0,1,0,0,0,c)`. There are three positive entries,
six adjacent pairs, and drop: ten operations, six distinct children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 and leading trim | (1,0,0,0,c) | Hook value 0, k=3 |
| D3 | (1,0,0,0,0,0,c) | Hook value 0, k=5 |
| D7 | (1,0,1,0,0,0,c-1) | M12 reaches Old L_(c-1)=2 |
| M12,M23 | (1,1,0,0,0,c) | Even short L, exactly 1 |
| M34,M45,M56,M67 | (1,0,1,0,0,c) | P, value 0 |
| drop | (1,0,1,0,0,0) | P, value 0 |

The central response merges 1 and 0; it leaves the following 1 and
three zeros in precisely the Old L position. Its odd parameter
c-1>=3 is in range. The table has zero and one and excludes two,
so

$$\boxed{G(E_c)=2.}\tag{3}$$

### 2.2 The even companion of Old T

Let `T_c=(2,1,0,c)`. Its three positive entries, three adjacent
pairs, and drop give seven operations and six distinct children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 | (1,1,0,c) | 1 by N-row |
| D2 | (2,0,0,c) | 0 by M-row |
| D4 | (2,1,0,c-1) | 1 by Old T, c-1>=3 |
| M12 | (3,0,c) | 0 by DFA |
| M23,M34 | (2,1,c) | 0 by DFA |
| drop | (2,1,0) | 0 by DFA |

Its full option-value set is `{0,1}`, so

$$\boxed{G(T_c)=2.}\tag{4}$$

No c=2 extension is made: the source Old T call used here requires
c-1>=3.

### 2.3 The short even terminal-zero support F

Let `F_c=(2,0,0,c,0)`. Its two positive entries, four adjacent
pairs, and drop give seven operations and four distinct children.

| Operation(s) | Complete child | Exact value |
|---|---|---:|
| D1 | (1,0,0,c,0) | 1 by R2 |
| D4 | (2,0,0,c-1,0) | 0 by DFA |
| M12,M23,M34 | (2,0,c,0) | 0 by DFA |
| M45,drop | (2,0,0,c) | 0 by M-row |

Again the full value set is `{0,1}`. Hence

$$\boxed{G(F_c)=2.}\tag{5}$$

## 3. Four exact lower bounds, with three actual options apiece

This section makes no exact-value claim for its four source tuples.
Each has actual options of all three values 0,1,2, so each has
Grundy value at least 3 and in particular avoids two. A full mex
table is not needed for this lower-bound inference.

| Source | Operation to value 0 | Operation to value 1 | Operation to value 2 |
|---|---|---|---|
| A^J_c=(2,1,0,0,c+1) | D5 -> (2,1,0,0,c), P | D1 -> (1,1,0,0,c+1), C-row odd | M12 -> (3,0,0,c+1), Three-two-zero row |
| A^N_c=(1,1,0,0,0,c,0) | M12 -> (2,0,0,0,c,0), P | D2 -> (1,0,0,0,0,c,0), R4 even | D1 -> (1,0,0,0,c,0), R3 even |
| B^N_c=(1,2,0,0,0,c) | D6 -> (1,2,0,0,0,c-1), P | D2 -> (1,1,0,0,0,c), even short L | D1 -> (2,0,0,0,c), even short R |
| A^K_c=(1,1,1,0,0,0,c+1) | D7 -> (1,1,1,0,0,0,c), P | M12 -> (2,1,0,0,0,c+1), Short V odd | D1 and trim -> (1,1,0,0,0,c+1), Old L odd |

All parameters c+1 are odd and at least 5; all c-1 are odd and
at least 3. No source theorem at odd 1 or even 2 is required.
Every displayed operation is a single legal move and every zero
has its own uniform DFA profile in Section 8. Therefore

$$G(A^J_c),G(A^N_c),G(B^N_c),G(A^K_c)\ge3.\tag{6}$$

## 4. The two-zero final-one family J equals two

Put `J_c=(2,1,0,0,c,1)`. Four positive decrements, five merges,
and drop give ten operations and eight distinct children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 | (1,1,0,0,c,1) | Drop reaches C-row even `(1,1,0,0,c)=2` |
| D2 | (2,0,0,0,c,1) | Drop reaches even short R `(2,0,0,0,c)=2` |
| D5 | (2,1,0,0,c-1,1) | Exactly 1 by Wj at odd c-1>=3 |
| D6 | (2,1,0,0,c,0) | Exactly 1 by Ej |
| M12 | (3,0,0,c,1) | M45 reaches `(3,0,0,c+1)=2` |
| M23,M34,M45 | (2,1,0,c,1) | Drop reaches T_c=2 by (4) |
| M56 | A^J_c=(2,1,0,0,c+1) | At least 3 by (6) |
| drop | (2,1,0,0,c) | P, value 0 |

The complete table has zero and one, and excludes two. Thus

$$\boxed{G(J_c)=2.}\tag{7}$$

The c=4 step uses precisely Wj_3, already inside the old theorem.
Nothing in this proof assumes an odd/even recurrence for J.

## 5. The (1,2)-prefix terminal-zero and final-one families

### 5.1 Terminal zero N has value two

Let `N_c=(1,2,0,0,0,c,0)`. Three positive entries, six adjacent
pairs, and drop give ten operations and six distinct children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 and leading trim | (2,0,0,0,c,0) | P, value 0 |
| D2 | A^N_c=(1,1,0,0,0,c,0) | At least 3 by (6) |
| D6 | (1,2,0,0,0,c-1,0) | D1 and trim reaches Old rectangle K_(c-1)=2 |
| M12 | (3,0,0,0,c,0) | Exactly 1 by C1 |
| M23,M34,M45,M56 | (1,2,0,0,c,0) | D1 and trim reaches F_c=2 by (5) |
| M67,drop | B^N_c=(1,2,0,0,0,c) | At least 3 by (6) |

The central reply is at odd c-1>=3, including c=4 -> 3. The
complete table supplies zero and one and excludes two, proving

$$\boxed{G(N_c)=2.}\tag{8}$$

### 5.2 Final one M has value one

Let `M_c=(1,2,0,0,0,c,1)`. Its four positive entries, six
adjacent pairs, and drop give eleven operations and eight
distinct children.

| Operation(s) | Complete child | Why it is not one |
|---|---|---|
| D1 and leading trim | (2,0,0,0,c,1) | D1 reaches F3(c)=1 |
| D2 | (1,1,0,0,0,c,1) | P, value 0 |
| D6 | (1,2,0,0,0,c-1,1) | Exactly 2 by C2 at odd c-1>=3 |
| D7 | N_c=(1,2,0,0,0,c,0) | Exactly 2 by (8) |
| M12 | (3,0,0,0,c,1) | D6 reaches `(3,0,0,0,c,0)=1` by C1 |
| M23,M34,M45,M56 | (1,2,0,0,c,1) | D1 and trim reaches EvenL `(2,0,0,c,1)=1` |
| M67 | (1,2,0,0,0,c+1) | P, value 0 |
| drop | (1,2,0,0,0,c) | D2 reaches even short L `(1,1,0,0,0,c)=1` |

All replies are one operation. The exact EvenL bound c>=4 is
retained. The companion C2 value at c-1 is an already proved odd
value, not a call to the new even M result. Thus there is no
circular parity assumption. Zero occurs, and every child avoids
one, giving

$$\boxed{G(M_c)=1.}\tag{9}$$

## 6. Complete proof of the even-spike K theorem

Recall `K_c=(1,1,1,0,0,0,c,1)`, even c>=4. Five positive
entries, seven adjacent pairs, and drop give thirteen operations
and ten distinct children.

| Operation(s) | Complete child | Why it is not two |
|---|---|---|
| D1 and leading trim | (1,1,0,0,0,c,1) | P, value 0 |
| D2 | (1,0,1,0,0,0,c,1) | Drop reaches E_c=2 by (3) |
| D3 | (1,1,0,0,0,0,c,1) | D1 and trim reaches F4(c)=2 |
| D7 | (1,1,1,0,0,0,c-1,1) | M23 reaches `(1,2,0,0,0,c-1,1)=2` by C2 |
| D8 | (1,1,1,0,0,0,c,0) | M23 reaches N_c=2 by (8) |
| M12 | (2,1,0,0,0,c,1) | Drop reaches Short V_even `(2,1,0,0,0,c)=2` |
| M23 | M_c=(1,2,0,0,0,c,1) | Exactly 1 by (9) |
| M34,M45,M56,M67 | (1,1,1,0,0,c,1) | M12 reaches J_c=2 by (7) |
| M78 | A^K_c=(1,1,1,0,0,0,c+1) | At least 3 by (6) |
| drop | (1,1,1,0,0,0,c) | P, value 0 |

This is the entire option set. Its D1 and drop rows supply zero,
its M23 row supplies one, and every row avoids two. The mex is
exactly two, proving (1).

At the smallest c=4, the odd companion calls are at 3, the even
row calls are at 4, and the odd c+1 calls are at 5. All are in
their precise source domains. There is no missing c=2 base: the
proof is direct for each c>=4, and (1) makes no c=2 assertion.

## 7. Two actual replies in O and the exact remaining scope

Let d>=3 be odd and c=d+1>=4 be even. The literal edges are

$$\begin{aligned}
O_d&\xrightarrow{D6}U_d=(1,1,1,0,0,0,d,1,1),\\
U_d&\xrightarrow{M78}(1,1,1,0,0,0,d+1,1)=K_{d+1},\\[2pt]
O_d&\xrightarrow{M78}V78_d=(1,1,1,0,0,1,d+1,1),\\
V78_d&\xrightarrow{D6}(1,1,1,0,0,0,d+1,1)=K_{d+1}.
\end{aligned}$$

The two replies originate respectively in U and V78. Since each
has an option of value two, both avoid two. This proves (2) on
the full odd d>=3 domain, including d=3 via c=4.

Combined with the previously accepted O-D3 exclusion at the fixed
repository input, this closes **two additional noncentral O rows**.
The full-domain noncentral list decreases from eight to six:
`D2,D8,M12,M23,M67,M89`. An arbitrary fixed d still has the separate
central child `(1,1,1,0,0,1,d-1,1,1)`. At d=3 its no-two property
follows from the actual O1=2 base; for larger d the standard
decreasing reply can be used only after O_(d-2)=2 is established.

Thus this note does not prove O=2 or original D4. The original
parent X_d(6,2) remains at 13/18 closed rows for odd d>=5 and
12/18 at d=3. General Q=3 and the staircase formula remain open.

The companion's failure of the **odd** terminal K candidate is
consistent with (1)'s **even** K theorem. No parity-neutral value
preservation is being asserted.

## 8. Full-domain zero identities, distinctness, and evidence boundary

Every variable child in the seven complete tables has canonical word
`u E^(c+b) v`. For arbitrary even c=4+2n, n>=0, each profile below
records q=delta(0,u), r=delta(q,E^(4+b)), delta(r,EE)=r, and
s=delta(r,v). The exact EE identity proves the state for the whole
domain. The minimum exponent in these tables is 3. Fixed words
are evaluated directly. The four lower-bound zero witnesses have
their own profiles below as well.

These are P/N identities only. Every positive value comes from an
exact imported theorem, a complete mex above, or the displayed
three-option lower bound. No SG function is evaluated by the
bookkeeping program.

All complete tables were reconstructed by listing every positive
decrement, adjacent merge, and final deletion. Grouping is by the
full resulting tuple. There are 68 operations and 48 distinct
children in total. For every pair of different listed children,
different lengths separate them or their affine coordinate
equalities were solved exactly and intersected with even c>=4.
The 152 pair checks leave no extra collision, including at c=4.

Source bytes were read by the fixed commit, checked against the
working files, and hashed. The companion was checked against the
stated hash. Only literal DFA data were parsed from the old checker;
the old program, SG evaluators, recursive game trees, parameter
sweeps, old mathematical certificates and CI were not executed.

### E profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNNN` | 7 | 4 | 5 | `N` | 2 |
| D3 | `ENNNNNN` | 7 | 4 | 5 | `N` | 2 |
| D7 | `ENNENNNN` | 2 | 3 | 4 | `N` | 8 |
| M12,M23 | `ENENNNN` | 13 | 4 | 12 | `N` | 9 |
| M34,M45,M56,M67 | `ENNENNN` | 5 | 4 | 5 | `N` | 2 |
| drop | `ENNENNNN` (fixed) | — | — | — | — | 2 |

### T profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENN` | 13 | 4 | 12 | `N` | 9 |
| D2 | `EENNN` | 5 | 4 | 5 | `N` | 2 |
| D4 | `EENENN` | 2 | 3 | 4 | `N` | 8 |
| M12 | `EEENN` | 5 | 4 | 5 | `N` | 2 |
| M23,M34 | `EENEN` | 5 | 4 | 5 | `N` | 2 |
| drop | `EENENN` (fixed) | — | — | — | — | 2 |

### F profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENNN` | 3 | 4 | 9 | `NN` | 9 |
| D4 | `EENNN` | 5 | 3 | 8 | `NN` | 2 |
| M12,M23,M34 | `EENN` | 2 | 4 | 2 | `NN` | 2 |
| M45,drop | `EENNN` | 5 | 4 | 5 | `N` | 2 |

### J profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNN` | 10 | 4 | 2 | `NEN` | 5 |
| D2 | `EENNNN` | 2 | 4 | 2 | `NEN` | 5 |
| D5 | `EENENNN` | 5 | 3 | 8 | `NEN` | 5 |
| D6 | `EENENNN` | 5 | 4 | 5 | `NN` | 5 |
| M12 | `EEENNN` | 2 | 4 | 2 | `NEN` | 5 |
| M23,M34,M45 | `EENENN` | 2 | 4 | 2 | `NEN` | 5 |
| M56 | `EENENNN` | 5 | 5 | 8 | `N` | 5 |
| drop | `EENENNN` | 5 | 4 | 5 | `N` | 2 |

### N profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 4 | 2 | `NN` | 2 |
| D2 | `ENENNNN` | 13 | 4 | 12 | `NN` | 12 |
| D6 | `ENEENNNN` | 9 | 3 | 11 | `NN` | 12 |
| M12 | `EEENNNN` | 5 | 4 | 5 | `NN` | 5 |
| M23,M34,M45,M56 | `ENEENNN` | 12 | 4 | 12 | `NN` | 12 |
| M67,drop | `ENEENNNN` | 9 | 4 | 9 | `N` | 12 |

### M profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EENNNN` | 2 | 4 | 2 | `NEN` | 5 |
| D2 | `ENENNNN` | 13 | 4 | 12 | `NEN` | 14 |
| D6 | `ENEENNNN` | 9 | 3 | 11 | `NEN` | 9 |
| D7 | `ENEENNNN` | 9 | 4 | 9 | `NN` | 9 |
| M12 | `EEENNNN` | 5 | 4 | 5 | `NEN` | 8 |
| M23,M34,M45,M56 | `ENEENNN` | 12 | 4 | 12 | `NEN` | 14 |
| M67 | `ENEENNNN` | 9 | 5 | 11 | `N` | 14 |
| drop | `ENEENNNN` | 9 | 4 | 9 | `N` | 12 |

### K profiles

| Operations | u or fixed word | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENENNNN` | 13 | 4 | 12 | `NEN` | 14 |
| D2 | `ENNENNNN` | 2 | 4 | 2 | `NEN` | 5 |
| D3 | `ENENNNNN` | 10 | 4 | 2 | `NEN` | 5 |
| D7 | `ENENENNNN` | 7 | 3 | 8 | `NEN` | 5 |
| D8 | `ENENENNNN` | 7 | 4 | 5 | `NN` | 5 |
| M12 | `EENENNNN` | 2 | 4 | 2 | `NEN` | 5 |
| M23 | `ENEENNNN` | 9 | 4 | 9 | `NEN` | 12 |
| M34,M45,M56,M67 | `ENENENNN` | 3 | 4 | 9 | `NEN` | 12 |
| M78 | `ENENENNNN` | 7 | 5 | 8 | `N` | 5 |
| drop | `ENENENNNN` | 7 | 4 | 5 | `N` | 2 |

### Zero witnesses in the four lower bounds

| Bound | Zero target | u | q | 4+b | r=delta(r,EE) | v | s |
|---|---|---|---:|---:|---:|---|---:|
| J M56 | (2,1,0,0,c) | `EENENNN` | 5 | 4 | 5 | `N` | 2 |
| N D2 | (2,0,0,0,c,0) | `EENNNN` | 2 | 4 | 2 | `NN` | 2 |
| N last | (1,2,0,0,0,c - 1) | `ENEENNNN` | 9 | 3 | 11 | `N` | 14 |
| K M78 | (1,1,1,0,0,0,c) | `ENENENNNN` | 7 | 4 | 5 | `N` | 2 |

### Fixed source bytes

| Repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `research/CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| `research/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `research/CRIM4_Q_THREE_TWO_ZERO_ROW.md` | `220a1035590dbbceccd2982e535a727a2b5aeed763586dece1ed5cddc0e27d73` |
| `research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8` |

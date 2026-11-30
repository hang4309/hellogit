# Q module: the first left-merge child has value one

Repository inputs are those at `2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc`:

- **Old:** [CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Interface:** [three-left-one interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md),
  specifically `G(1,1,1,d,1)=1` for odd `d>=1`.
- **Support:** [terminal-two support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md),
  used only in the failed-route observation of Section 5.

Only Interface is a new input to the main theorem. The first failed-route
observation in Section 5 additionally uses the terminal-support D lemma.
The main argument below does not use
the terminal-merge draft, the value of `X5(4,2)`, or any of the other five
left-child exclusions.

## 1. The first left-merge value

For every odd d>=3,
$$
\boxed{G(2,1,1,d,1,1)=1.}
\tag{1}
$$
In particular, `(2,1,1,5,1,1)` is not SG 2. This is the child of
`X5(4,2)` produced by merging its first two left-side 1s.

All values below follow from complete option arguments or explicit options
of known values. No SG recursion or parameter sweep is used.

## 2. Two six-letter prefixes before a terminal-zero suffix

Put
$$
B_1=(2,1,0),\qquad B_2=(2,2),\qquad Y_d=(d,1,0).
$$
For odd d>=3, Old Theorem 3 gives
$$
G(1,1,d,1,0)=1.
\tag{2}
$$
We claim, separately for each displayed prefix,
$$
\boxed{G(B_i\diamond Y_d)=1\quad(i=1,2).}
\tag{3}
$$

Each whole word has odd length, starts with EE, and ends with exactly NN.
Apart from deleting one of the first two E letters or one of the final two
N letters, every deletion leaves EE and NN, has even length, and involves
no trimming. Each such option is P by Old Lemma 1.

The exceptional first-E deletion and its SG-1 reply are:

| Prefix | First-E child | One legal SG-1 reply |
|---|---|---|
| B1 | `(1,1,0,d,1,0)` | Merge its zero with d to `(1,1,d,1,0)` |
| B2 | `(1,2,d,1,0)` | Decrement its 2 to `(1,1,d,1,0)` |

The two first E letters give the same child. By (2), neither displayed
child has value 1.

Deleting either final N gives `B_i meld (d,1)`. Both are P. Their prefix
words both reach DFA state 2:
$$
\delta(0,\operatorname{word}(2,1,0))=
\delta(0,\operatorname{word}(2,2))=2.
$$
For odd d, reading `E^d N EN` from state 2 returns to state 2, since
`2 --E^odd--> 4 --N--> 8 --E--> 5 --N--> 2`.

Thus every option avoids 1 and a zero option exists, proving (3).
Consequently both positions `B_i meld (d,1,1)` have a zero option obtained
by dropping the final 1, and a one option obtained by decrementing it:
$$
\boxed{G(B_i\diamond(d,1,1))\ge2\quad(i=1,2).}
\tag{4}
$$
No exact value for either position in (4) is needed.

## 3. Three suffix estimates after A=(2,1,1)

The word of A reaches DFA state 5. The first increment is 2, so its word
starts with EE. It has word length 7.

### 3.1 An odd-spike double-zero value

For odd d>=3,
$$
\boxed{G(2,1,1,d,0,0)=1.}
\tag{5}
$$
The word has odd length and ends with NNN. Every move other than a
first-E deletion preserves EE and NN and gives even length, hence P.
The exceptional child is J_d=(1,1,1,d,0,0). It is not P: `(EN)^3`
reaches state 3, and an odd E-run of length at least 3 followed by NNN
sends `3 -> 11 -> 14 -> 12 -> 9`, a rejecting state.

To exclude value 1 from this exceptional child, first prove
G(L_d)=1 for L_d=(2,1,d,0,0). Its word has odd length d+8, initial
EE and terminal NNN. Every move except deleting a first E preserves
EE/NN at even length, hence gives P. The first-E child is
(1,1,d,0,0), which is P by S2 OAE-prefix preservation of the
EE-initial, even-length protected suffix (d,0,0). Therefore every
option of L_d is P, and G(L_d)=1.

Now J_d can merge its first two left 1s to L_d, so J_d is not 1.
Every option of (2,1,1,d,0,0) therefore avoids 1. A P option exists,
for example by dropping the final zero to the even-length protected
position (2,1,1,d,0). Its complete mex is 1, proving (5).

This repairs a rejected first draft that incorrectly labelled J_d as P.
The repaired proof uses a positive SG-1 reply, not that false DFA claim.

Dropping the last 1 of `(2,1,1,d,0,1)` gives `(2,1,1,d,0)`, which has
even length and protected EE/NN ends, so is P. Decrementing that final 1
gives (5). Therefore
$$
\boxed{G(2,1,1,d,0,1)\ge2\quad(d\ge3\text{ odd}).}
\tag{6}
$$

### 3.2 An even-spike terminal-zero value

For every even c>=2,
$$
\boxed{G(2,1,1,c,0)=1.}
\tag{7}
$$
Again the word has odd length, starts EE, and ends exactly NN.
All moves except first-E deletion or one of the last two N deletions
are protected even-length P positions.

First-E deletion gives `(1,1,1,c,0)`. This has three explicit children:

| Value | Child | Existing input |
|---|---|---|
| 0 | `(1,1,c,0)` | S2 (2.3), even c |
| 1 | `(2,1,c,0)` | Four III.4, even c |
| 2 | `(1,1,c+1,0)` | S2 (2.3), odd c+1>=3 |

The moves are respectively first-left-1 decrement, first-two-left-1
merge, and left-interface merge. Hence the first-E child has value at
least 3 and is not 1.

Either final-N deletion gives `(2,1,1,c)`, which is P: after A the
DFA state is 5, an even E-run stays at 5, and the final N reaches 2.
Thus a zero option exists and every option avoids 1, proving (7).

Dropping the final 1 of `(2,1,1,c,1)` gives that same P row position;
decrementing it gives (7). Therefore
$$
\boxed{G(2,1,1,c,1)\ge2\quad(c\ge2\text{ even}).}
\tag{8}
$$
This assertion is only a lower bound. In fact the Interface input gives
an additional SG-2 option from the first-E deletion, so this family
cannot supply an SG-2 reply. No such use is made here.

### 3.3 The shorter odd-spike last-1 child

For odd d>=3, decrementing the first increment of `(2,1,1,d,1)` gives
`(1,1,1,d,1)`. The latter is SG 1 by the Interface result. Hence
$$
\boxed{G(2,1,1,d,1)\ne1.}
\tag{9}
$$

## 4. Complete mex of the assigned left-merge child

Fix any odd d>=3. The twelve distinct options of `(2,1,1,d,1,1)` are
exactly the following six decrements, five merges, and final deletion.
This classification has no exceptional collision at d=3.

| Move | Child | Why its SG is not 1 |
|---|---|---|
| First 2 decreases | `(1,1,1,d,1,1)` | P by the odd-spike odd-total theorem; DFA state 14 |
| First left 1 decreases | `(2,0,1,d,1,1)` | P; DFA state 2 |
| Second left 1 decreases | `(2,1,0,d,1,1)` | At least 2 by (4), prefix B1 |
| d decreases | `(2,1,1,d-1,1,1)` | P; DFA state 2 |
| First right 1 decreases | `(2,1,1,d,0,1)` | At least 2 by (6) |
| Final right 1 decreases | `(2,1,1,d,1,0)` | Protected even-length EE/NN position, hence P |
| First 2 merges with next 1 | `(3,1,d,1,1)` | At least 2 by the OAE argument below |
| Two left 1s merge | `(2,2,d,1,1)` | At least 2 by (4), prefix B2 |
| Left interface merges | `(2,1,d+1,1,1)` | P; DFA state 2 |
| Right interface merges | `(2,1,1,d+1,1)` | At least 2 by (8), since d+1 is even |
| Two right 1s merge | `(2,1,1,d,2)` | P; DFA state 2 |
| Final 1 is deleted | `(2,1,1,d,1)` | Not 1 by (9) |

For the remaining R=(3,1) prefix, R is OAE (Four Part I). Dropping the
final 1 of `R meld (d,1,1)` gives `R meld (d,1)`, which is P by
OAE-prefix P/N preservation and the odd-spike odd-total P theorem for
the bare suffix. Decrementing the final 1 gives `R meld Y_d`, of value
1 by Old Theorem 3. Thus this R-prefixed child has value at least 2.

For clarity, the non-protected P entries in the table are symbolic
uses of the adopted DFA, not observed numerical SG values. The useful
fixed prefix states are:

| Prefix word | State |
|---|---:|
| `(EN)^3` | 3 |
| `word(2,0,1)` | 8 |
| `word(2,1,1)` | 5 |
| `word(2,1)` | 5 |

An odd E-run sends 8 to 5, after which N reaches 2. An even E-run
keeps 5 at 5, after which N reaches 2. `(EN)^2` fixes state 2.
For the terminal-2 entry, from A-state 5 an odd E-run followed by N
returns to 5, and the final EEN sends 5 to 2.
The first entry is also covered directly by the cited odd-spike theorem.

The complete option list contains P positions and contains no value 1.
Its mex is therefore 1, proving (1) from the stated inputs.

## 5. Scope and unfinished assigned children

This note closes the first left-merge child. The middle left-merge
child `(1,2,1,d,1,1)` is treated separately by merging its last two 1s
to the SG-2 position proved in the
[terminal-two response note](CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md).

The following d=5 exclusions remain unproved in this continuation:

- `(1,0,1,1,5,1,1)`;
- `(1,1,0,1,5,1,1)`;
- `(1,1,1,0,5,1,1)`;
- `(1,1,2,5,1,1)`.

Two explored reply shortcuts must not be reused:

1. Paired E3/E4 contraction gives `C meld(d,1,1)` with
   `C=(1,1,0,0)`. For odd d>=3, `G(C meld(d,2))=2` has the
   following complete proof. Four I.1 pairs its prefix children to
   bare, S2, or D=(2,0) meld (d,2), all of value 2: use S2 Section
   2.4 and the separate terminal-support note Section 4 for D. Its
   two suffix-decrement children are P by OAE-prefix preservation
   of (d-1,2) and (d,1), both EE-initial. The final merge and final
   deletion give C-prefixed odd rows, of value 1 by Four I.6.
   Thus the complete mex is 2. Merging the final two 1s now proves
   `C meld(d,1,1)!=2`, so the contraction cannot be an SG-2
   certificate. This scope observation uses terminal-support, but
   the main theorem (1) does not depend on it.
2. For A equal to any of `(1,0,1,1)`, `(1,1,1,0)`, `(2,1,1)`,
   `(1,1,2)`, the candidate even-center child `A meld(c,1)` has a
   legal move to `(1,1,1,c,1)`, of SG 2 by the Interface theorem.
   Hence these candidate replies themselves are not 2. The proof
   above uses only the weaker `>=2` statement (8), which is sufficient
   to exclude 1 from the actual parent's mex.

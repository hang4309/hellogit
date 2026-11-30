# Q module: independent support for the terminal-two response

**Proof inputs:** the established Q notes at [2bda035](https://github.com/hang4309/open-math-research/commit/2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc).
This note gives complete symbolic mex arguments; no SG recursion or
parameter sweep is used. It is independent of the new interface theorem.

## Target and stronger auxiliary

For odd d>=3 define
$$
 C_d=(1,2,0,d,2),\qquad N_d=(1,1,0,d,2).
$$
This note proves
$$
 \boxed{G(N_d)=1,\qquad G(C_d)\ge3\quad(d\ge3\text{ odd}).}
\tag{1}
$$
In particular the required exclusion $G(C_d)\ne2$ holds in particular at the
required d=5 boundary.

The proof does not use the later result
$G(1,2,1,d,2)=2$, and does not assume an exact value for C_d.
It is independent of the new interface E_c theorem.

References below are to the already-established Q notes:

- **Old:** [CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).

Increment moves are positive decrement with leading-zero trimming,
adjacent merge, and final-increment deletion. Conjugation preserves G.

## 1. Existing short inputs

For c>=1 the following values are already proved:

$$
\begin{array}{c|cc}
 \text{position}&c\text{ odd}&c\text{ even}\\\hline
 (c,1)&0&3\\
 (1,c,1)&1&2\\
 (1,0,c)&3&0\\
 (1,0,c,0)&0&2\\
 (1,0,0,c,0)&3&1\\
 (1,1,0,c)&2&1
\end{array}
\tag{2}
$$
The first three rows are S2 Section 2. The next two are Four III.2,
and the last is Four I.6 / III.2.

The ordinary hook formula, already attributed in Four I.6 and III,
gives for c>=1
$$
 G(1,0,0,c)=0\ (c\text{ odd}),\qquad
 G(1,0,0,c)=3\ (c\text{ even}).
\tag{3}
$$
Also, for odd d>=3,
$$
 G(d,2)=G(1,1,d,2)=2
\tag{4}
$$
by S2 Section 2.4, and
$$
 G(2,0,d)=1,\qquad G(1,1,0,d,0)=1
\tag{5}
$$
by Four I.2 and Four III.2. OAE-prefix P/N preservation for
EE-initial suffixes is Old Lemma 3.1.

## 2. Two short parity recurrences

Define, for positive c,
$$
 U_c=(1,0,c,1),\qquad V_c=(1,0,0,c,1).
$$
We prove
$$
 \boxed{
 G(U_c)=2\ (c\text{ odd}),\quad G(U_c)=1\ (c\text{ even});
 \qquad
 G(V_c)=1\ (c\text{ odd}),\quad G(V_c)=2\ (c\text{ even}).}
\tag{6}
$$
These auxiliary names are local to this proof and do not import any
other research module.

### 2.1 U

The actual base U1 is conjugate to $(1,1,2)$, so has value 2
by the S2 row formula. For c>=2 the complete distinct options are
$$
 (c,1),\quad U_{c-1},\quad(1,0,c,0),\quad
 (1,c,1),\quad(1,0,c+1),\quad(1,0,c).
\tag{7}
$$
At even c the six values, in this order, are
$$
 3,\ 2,\ 2,\ 2,\ 3,\ 0,
$$
so the mex is 1. At odd c>=3 they are
$$
 0,\ 1,\ 0,\ 1,\ 0,\ 3,
$$
so the mex is 2. This proves the first formula in (6), including
c=2 without any extra assumed boundary value.

### 2.2 V

The actual base V1 is conjugate to $(1,1,3)$, so has value 1
by the S2 row formula. For c>=2 its complete distinct options are
$$
 (c,1),\quad V_{c-1},\quad(1,0,0,c,0),\quad
 U_c,\quad(1,0,0,c+1),\quad(1,0,0,c).
\tag{8}
$$
All three merges involving the two-zero block give U_c. The other merge combines c
with its final 1, and the final deletion gives the last displayed hook.

At even c the option values are
$$
 3,\ 1,\ 1,\ 1,\ 0,\ 3,
$$
whose mex is 2. At odd c>=3 they are
$$
 0,\ 2,\ 3,\ 2,\ 3,\ 0,
$$
whose mex is 1. This proves the second formula in (6).

## 3. An odd-parameter child with values 0,1,2 among its options

Put $T_d=(1,0,0,d,2)$, for odd d>=3. It has these three legal
options:

| Move | Child | Value |
|---|---|---:|
| Drop final 2 | $(1,0,0,d)$ | 0 by (3) |
| Decrement final 2 | $V_d=(1,0,0,d,1)$ | 1 by (6) |
| Decrement first 1 and trim | $(d,2)$ | 2 by (4) |

Thus
$$
 G(T_d)\ge3.
\tag{9}
$$
This is precisely the no-one information needed below; its exact
value is not required.

## 4. The D-prefix terminal-2 value, included to keep the chain independent

For odd d>=3,
$$
 \boxed{G(2,0,d,2)=2.}
\tag{10}
$$
Let the prefix be D=(2,0), whose boundary word is EENN, and let
W=(d,2). Both W and its initial increment raised by 2, namely
$(d+2,2)$, have value 2 by (4).

Deleting either prefix E and then the other gives bare W after leading-N
trimming. Deleting either prefix N and then the other gives
$(d+2,2)$. These legal paired replies are the D row of the already
proved contraction table in Four I.1. Thus every prefix-move child
of D meld W avoids SG 2.

The remaining complete suffix-child types are
$$
 D\diamond(d-1,2),\quad D\diamond(d,1),\quad
 D\diamond(d+2),\quad D\diamond(d).
$$
The first two have value 0: their bare suffixes are P, begin with EE,
and D is OAE. Here d-1>=2, so the EE condition includes d=3.
The last two are $(2,0,d+2)$ and $(2,0,d)$, each SG 1 by the
existing D-prefix odd-row formula (5).

Thus 0 and 1 occur and every child avoids 2. The complete mex proves (10).
No use of C_d, N_d, or the parent's terminal-reply conjecture occurs in
this lemma.

## 5. Complete mex proof that N_d is SG 1

Fix odd d>=3. The complete distinct options of
$N_d=(1,1,0,d,2)$ are
$$
\begin{array}{ll}
 (1,0,d,2),&(1,0,0,d,2),\\
 N_{d-1},&(1,1,0,d,1),\\
 (2,0,d,2),&(1,1,d,2),\\
 (1,1,0,d+2),&(1,1,0,d).
\end{array}
\tag{11}
$$
The first four are the positive-increment decrements. The three
merge types give the next three distinct positions; merging at either
side of the internal zero gives the same $(1,1,d,2)$. The final
deletion gives the last position.

Every child is handled as follows:

| Child | Information proving it is not SG 1 |
|---|---|
| $(1,0,d,2)$ | P, by the fixed-DFA chain stated below |
| $(1,0,0,d,2)=T_d$ | At least 3 by (9) |
| $N_{d-1}$ | Has an SG-1 option: drop final 2 to $(1,1,0,d-1)$, using the even-c last row of (2) |
| $(1,1,0,d,1)$ | Has an SG-1 option: decrement final 1 to $(1,1,0,d,0)$, by (5) |
| $(2,0,d,2)$ | SG 2 by (10) |
| $(1,1,d,2)$ | SG 2 by (4) |
| $(1,1,0,d+2)$ | SG 2 by the odd-c last row of (2) |
| $(1,1,0,d)$ | SG 2 by the same row |

For the first row, its word is ENN E^d N EEN. The existing DFA gives
$$
 0\xrightarrow{ENN}7\xrightarrow{E(EE)^{(d-1)/2}}8
 \xrightarrow{N}5\xrightarrow{EE}5\xrightarrow{N}2.
$$
State 2 is accepting, proving P. The displayed expression is valid
for every positive odd d; in particular it covers the required d>=3.

Thus a zero option exists and no child is SG 1. The complete mex gives
$$
 \boxed{G(1,1,0,d,2)=1\quad(d\ge3\text{ odd}).}
\tag{12}
$$
No recursive assumption on N_d is made: N_(d-1) is ruled out from 1
by its explicit SG-1 option, rather than by an assumed exact even-N value.

## 6. The required exclusion for C_d

For odd d>=3, $C_d=(1,2,0,d,2)$ has explicit options of all three
values 0,1,2:

| Move | Child | Value |
|---|---|---:|
| Merge first 1 and 2 | $(3,0,d,2)$ | 0 |
| Decrement the distinguished first 2 | $(1,1,0,d,2)=N_d$ | 1 by (12) |
| Decrement first 1 and trim | $(2,0,d,2)$ | 2 by (10) |

The zero assertion follows from the same fixed DFA:
$$
 0\xrightarrow{EEENN}5\xrightarrow{E(EE)^{(d-1)/2}}8
 \xrightarrow{N}5\xrightarrow{EE}5\xrightarrow{N}2.
$$
Consequently
$$
 \boxed{G(C_d)\ge3,\qquad G(C_d)\ne2\quad(d\ge3\text{ odd}).}
$$
This closes the requested child exclusion for every odd d>=3.
The complete proof for the parent $(1,2,1,d,2)$ is given in the
[terminal-two response note](CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md).

# Q module: the second left-zero child has a value-two last deletion

**Status:** proved by complete symbolic mex arguments on the stated domains.
**Input checkpoint:** [a388675](https://github.com/hang4309/open-math-research/commit/a38867595284c3eb0d2bc1a6f8de761e0f88ddef).

All names in this note are local. For odd d>=3 define
$$
 B_d=(1,1,0,1,d,1,1),\qquad
 K_d=(1,1,0,1,d,1).
$$
We prove
$$
 \boxed{G(K_d)=2,\qquad G(B_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{1}
$$
The second conclusion follows by deleting B_d's final 1. It assigns no
exact value to B_d. At d=5 it closes the second internal-left-zero child
of X5(4,2); the complete X5 mex requires the other child exclusions too.

The alternative penultimate-1 decrement is rigorously rejected in
Section 5: its target is P, not SG 2. No SG recursion or parameter sweep
is used.

## 1. Established inputs

We use only existing results at the input checkpoint:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **Interface:** [three-left-one interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md).
- **Support:** [terminal-two support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md).

The exact imported positive values are:

| Position | Stated input used |
|---|---|
| (1,0,0,c,1) | Support Section 2: value 1 for positive odd c; value 2 for positive even c |
| (2,0,0,c) | Four I.6 / II input table: value 3 for positive odd c; value 0 for positive even c |
| (1,d,1) | S2 Section 2.1: value 1 for positive odd d |
| (1,0,1,d) | Four II.2: value 2 for positive odd d |
| (1,1,0,0,d,0) | Four I.6: value 2 for odd d>=3 |
| (1,1,1,d,1) | Interface: value 1 for positive odd d |
| (1,1,0,1,c) | Four II.2: value 1 for positive even c |
| (1,1,0,1) | Four II.2: fixed base value 2 |

Every parameter substitution below lies in these domains. P assertions
use the already-adopted complete DFA and Old's protected-ends consequence.
Only the automaton's zero/nonzero classification is used, never a
positive nimber inferred from a rejecting state.

## 2. A short two-zero helper

For odd d>=3 set
$$
 D_d=(2,0,0,d,1).
$$
We prove
$$
 \boxed{G(D_d)=2.}
\tag{2}
$$
Its complete distinct option set is:

| Child | Information excluding SG 2 |
|---|---|
| (1,0,0,d,1) | SG 1 by Support Section 2 |
| (2,0,0,d-1,1) | Decrement first 2 to reach (1,0,0,d-1,1), SG 2 by Support Section 2 |
| (2,0,0,d,0) | P by even-length protected ends |
| (2,0,d,1) | P |
| (2,0,0,d+1) | P by the existing positive-even row formula |
| (2,0,0,d) | SG 3 by the existing positive-odd row formula |

There are three positive-increment decrements. The three adjacent
merges involving the two initial zeros all give the fourth row; the last
merge gives the fifth row; final deletion gives the sixth. Thus eight
formal move types give exactly six distinct children.

For the second row, d-1>=2 is positive even, including d=3.
No exact value for that child is required. The protected child in row
three has word length d+7, which is even, with initial EE and final NN.
For row four, the prefix (2,0) takes the DFA to state 2; an odd E-run
takes 2 to 4, and NEN takes 4 to accepting state 2.

Rows three through five supply value 0; row one supplies value 1.
Every row avoids 2, so mex is 2. This proves (2) without introducing
an unnecessary parity formula for D at even parameters.

## 3. A short lower-bound witness

For odd d>=3 put
$$
 U_d=(1,0,1,d,1).
$$
Three legal options establish
$$
 \boxed{G(U_d)\ge3.}
\tag{3}
$$

| Move | Child | Value |
|---|---|---:|
| Decrement final 1 | (1,0,1,d,0) | 0 |
| Decrement first 1 and trim | (1,d,1) | 1 by S2 Section 2.1 |
| Delete final 1 | (1,0,1,d) | 2 by Four II.2 |

For the zero assertion, prefix (1,0,1) takes the DFA to state 5.
An odd E-run takes 5 to 8, and the final NN takes 8 to accepting
state 2. This is also the already-used P identity in the preceding
internal-zero reply note. No exact value for U_d is asserted.

## 4. Complete ten-child mex for K_d

For odd d>=3, K_d=(1,1,0,1,d,1) has exactly the following ten
distinct options:

| Move class | Child | Information excluding SG 2 |
|---|---|---|
| Decrement first 1 and trim | (1,0,1,d,1)=U_d | At least 3 by (3) |
| Decrement second 1 | (1,0,0,1,d,1) | P |
| Decrement isolated 1 after zero | (1,1,0,0,d,1) | P |
| Decrement d | (1,1,0,1,d-1,1) | P |
| Decrement final 1 | (1,1,0,1,d,0) | Decrement the isolated 1 to (1,1,0,0,d,0), SG 2 by Four I.6 |
| Merge first two 1s | (2,0,1,d,1) | Decrement its isolated 1 to D_d, SG 2 by (2) |
| Merge at either edge of zero | (1,1,1,d,1) | SG 1 by Interface |
| Merge isolated 1 with d | (1,1,0,d+1,1) | P |
| Merge d with final 1 | (1,1,0,1,d+1) | SG 1 by Four II.2 |
| Delete final increment | (1,1,0,1,d) | Delete d to (1,1,0,1), the SG-2 base in Four II.2 |

The five positive increments produce the first five rows. Five adjacent
merges produce four distinct rows because the two edges incident to the
zero coincide. Final deletion supplies the last row. Thus eleven formal
move types give ten distinct children for every odd d>=3.

The four P claims follow from these uniform DFA identities:

| Child | Prefix before the variable run | Prefix state | E-run output | Suffix | Final state |
|---|---|---:|---:|---|---:|
| (1,0,0,1,d,1) | (1,0,0,1) | 10 | 4 | NEN | 2 |
| (1,1,0,0,d,1) | (1,1,0,0) | 10 | 4 | NEN | 2 |
| (1,1,0,1,d-1,1) | (1,1,0,1) | 12 | 12 | NEN | 14 |
| (1,1,0,d+1,1) | (1,1,0) | 13 | 12 | NEN | 14 |

For odd d>=3, EEE sends state 10 to 4 and EE fixes 4.
For d-1>=2 even, EE fixes state 12.
For d+1>=4 even, the first EE sends state 13 to 12 and every later
EE fixes 12. Finally NEN sends 4 to 2 and sends 12 to 14.
Both 2 and 14 are accepting states.

The second SG-1 row uses c=d+1, which is positive even. All imported
values cover the smallest d=3 without a new boundary exception.
There are zero options and one options, while all ten options avoid
2. Hence G(K_d)=2.

Deleting the last 1 of B_d reaches K_d. Therefore G(B_d)!=2,
proving (1).

## 5. The penultimate-decrement candidate is P

The initially suggested alternative move gives
$$
 B_d\longrightarrow V_d=(1,1,0,1,d,0,1).
$$
Its prefix (1,1,0,1) has DFA state 12. A single E sends 12 to 15,
and EE fixes 15, so any odd E-run sends 12 to 15. The suffix satisfies
$$
15\xrightarrow{N}12\xrightarrow{N}9
  \xrightarrow{E}11\xrightarrow{N}14.
$$
State 14 is accepting. Consequently
$$
 \boxed{G(1,1,0,1,d,0,1)=0\quad(d\ge3\text{ odd}).}
\tag{4}
$$
It cannot supply an SG-2 reply. The successful last-increment deletion
proved above uses the different target K_d.

## 6. Scope

The new positive-value facts needed here are the complete six-child
mex (2), the explicit three-option lower bound (3), and the complete
ten-child mex for K_d. Their dependencies are established inputs
followed by D_d and U_d, followed by K_d, followed by the B_d exclusion.
No step assumes the desired B_d exclusion or any unresolved X5 value.

At d=5 this removes the second internal-left-zero obstruction from
the fixed checkpoint's X5(4,2) list. This note alone does not settle
the other checkpoint obligations, a full u=4 strip, the general
even-even X5 theorem, or an exact Q formula.

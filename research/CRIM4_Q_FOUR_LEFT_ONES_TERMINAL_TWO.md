# Q module: the terminal-two response after four left ones

**Proof inputs:** the established Q notes at [2bda035](https://github.com/hang4309/open-math-research/commit/2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc)
and the two new prerequisite notes linked below.
This is a symbolic proof, with no SG recursion or parameter sweep.

## Statement and proof dependencies

For every odd d>=3, we prove
$$
G(1,2,1,d,2)=2.
$$
Merging the second and third left 1s therefore gives
$$
G(1^4,d,2)\ne2,
\qquad
G(1,2,1,d,1,1)\ne2.
$$
The second exclusion follows by merging its final two 1s. At d=5 these
settle the terminal-merge child and one internal left-merge child of
X5(4,2). No full X5 theorem is claimed.

Use the existing [Old](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md),
[S2](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md),
[Four](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md) and
[Closure](CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md) notes.
Two new independent inputs are:

- [Interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md):
  its Lemma 2 gives the parity formula
  for (2,c,1); its E theorem gives G(1^3,d,1)=1 for odd d; its
  Section 4.3 gives G(2,1,c,1)>=3 for positive even c.
- [Support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md): it proves
  G(1,2,0,d,2)>=3 for odd d>=3 independently of the target proved here.
  The two input notes precede the present argument and do not use it.

All earlier row, rectangle and fixed boundary values below have symbolic
proofs in those inputs. G>=3 always means explicit 0,1,2 options, not a
finite table. The only new exact mexes are written out.

## 1. Uniform P facts and elementary inputs

The following positions are P for positive parameters in the displayed
domains. They are direct evaluations of the adopted DFA:

| Position | Domain | Final DFA state |
|---|---|---:|
| (c,2) | c>=2 even | 2 |
| (2,d,2) | d>=1 odd | 2 |
| (3,c,2) | c>=2 even | 2 |
| (4,d,2) | d>=1 odd | 2 |
| (2,1,d,2) | d>=1 odd | 2 |
| (3,0,d,2) | d>=1 odd | 2 |
| (1,3,d,1) | d>=1 odd | 14 |

These are uniform transitions in parity, not computed SG values.
For example, after the prefix (2,1) the DFA is in state 5; an odd
E-run takes it to 8, and the remaining N E E N takes it to 2.
After the prefix (1,3) it is in state 14; an odd E-run takes it to
16, and N E N ends at 14.

An OAE prefix S=(1,1), D=(2,0), R=(3,1) or C=(1,1,0,0) preserves
a P suffix starting EE. We use this only for zero values.

Existing S2 and Four results used repeatedly are
$$
G(c,2)=2\quad(c\ge3\text{ odd}),\qquad
G(1,1,c,2)=2\quad(c\ge3\text{ odd}),
$$
$$
G(1,c,1)=1\ (c\text{ odd}),\quad 2\ (c\text{ even}),
$$
$$
G(2,c,1)=2\ (c\text{ odd}),\quad 1\ (c\text{ even}),
$$
where the last formula is Interface Lemma 2. Also,
$$
G(1,2,c)=2\ (c\text{ odd}),\quad 1\ (c\text{ even}),
$$
$$
G(1,3,c)=1\ (c\text{ odd}),\quad 3\ (c\text{ even}),
$$
$$
G(3,1,c)=1\ (c\ge2\text{ even}),\quad \ge4\ (c\ge1\text{ odd}).
$$
The two displayed short-row formulas hold for positive c. They are
Four III.3, and the last is Four I.3.
The input (4,c,0) has value 1 for every positive even c by Four III.3.
The input (3,d,0) has value 1 for odd d>=1 by the same protected-end
argument used there (the d=1 case is Old Y_3(1)).

## 2. A short terminal-two family

Let
$$
J_c=(1,c,2).
$$
We prove
$$
G(J_1)=2,\quad
G(J_c)=1\quad(c\ge2\text{ even}),\quad
G(J_d)=3\quad(d\ge3\text{ odd}).
\tag{2.1}
$$
The actual base J1=(1,1,2) has value 2 by the S2 row formula.
For c>=2, the complete options are
$$
(c,2),\ J_{c-1},\ (1,c,1),\ (c+1,2),\ (1,c+2),\ (1,c).
$$
At positive even c, the values are
$$
0,\quad 2\text{ or }3,\quad 2,\quad2,\quad3,\quad3,
$$
where the predecessor is 2 at c=2 and 3 thereafter. The mex is 1.
At odd d>=3, the values are
$$
2,\quad1,\quad1,\quad0,\quad0,\quad0,
$$
so the mex is 3. This is a complete parity induction.

## 3. Three short first-increment families

### 3.1 G(2,c,2)=2 for even c>=2

Its complete options are
$$
(1,c,2),\ (2,c-1,2),\ (2,c,1),\
(c+2,2),\ (2,c+2),\ (2,c).
$$
Their values are respectively 1,0,1,0,0,0 by (2.1), the P facts
and the Interface parity formula. Hence the mex is 2.

### 3.2 G(3,d,2)=1 for odd d>=1

First (3,d,1) has explicit options of values 0,1,2,3:
$$
(3,d),\quad(3,d,0),\quad(2,d,1),\quad(d+3,1).
$$
They come from dropping the final 1, decrementing it, decrementing the
first 3, and merging 3+d. All statements include d=1.
Thus G(3,d,1)>=4.

For odd d>=3 the complete options of (3,d,2) are
$$
(2,d,2),\ (3,d-1,2),\ (3,d,1),\
(d+3,2),\ (3,d+2),\ (3,d).
$$
All except (3,d,1) are P; hence the mex is 1.
At d=1 the same conclusion is already the existing even row value
G(3,1,2)=1. No zero-central-increment case is smuggled into a
positive-even-domain assertion.

### 3.3 G(4,c,2)=1 for even c>=2

Its complete options are
$$
(3,c,2),\ (4,c-1,2),\ (4,c,1),\
(c+4,2),\ (4,c+2),\ (4,c).
$$
All except (4,c,1) are P. The exceptional child can decrement its
last 1 to the previously proved SG-1 position (4,c,0), so it is
not SG 1. A zero option exists; the complete mex is 1.

## 4. Two preparatory exclusions

### 4.1 G(1,2,c,2)>=3 for all c>=1

The following direct moves provide 0,1,2:

| Parameter | SG 0 option | SG 1 option | SG 2 option |
|---|---|---|---|
| c>=3 odd | (2,c,2) | (3,c,2) | (1,1,c,2) |
| c>=2 even | (1,1,c,2) | (1,2,c) | (2,c,2) |
| c=1 | (2,1,2) | (3,1,2) | (1,2,1) |

For even c, the first is P by S2 OAE-prefix preservation.
The c=1 SG-2 position is the old K_2 value from S2 Section 2.1.
Every entry is a single decrement, merge or final deletion.

### 4.2 G(1,3,0,2)=2

The complete distinct children are
$$
(3,0,2),\ (1,2,0,2),\ (1,3,0,1),\
(4,0,2),\ (1,3,2),\ (1,3,0).
$$
Their information is:

- (3,0,2) is P.
- (1,2,0,2) has explicit 0,1,2 options (3,0,2),
  (1,2,2), and (2,0,2), so is at least 3.
- (1,3,0,1) can merge its first two increments to (4,0,1),
  the already-proved bare F value 2.
- (4,0,2) has value 1 by Closure Section 4A.1.
- (1,3,2) and (1,3,0) have value 3 by the old short-row formulas.

Thus 0 and 1 occur and every option avoids 2, proving the claim.

## 5. The (1,3,c,2) parity lemma

Let
$$
K_c=(1,3,c,2).
$$
We prove
$$
G(K_c)=2\quad(c\ge2\text{ even}),\qquad
G(K_d)\ge3\quad(d\ge1\text{ odd}).
\tag{5.1}
$$
At d=1 there are three explicit witnesses:
$$
(1,3,1,1)=0,\quad (1,3,1)=1,\quad (1,3,0,2)=2.
$$
The first is the P fact in Section 1; the second is an old row; the
third is Section 4.2. Therefore K1>=3.

For positive even c, the complete eight option types are
$$
(3,c,2),\ (1,2,c,2),\ K_{c-1},\ (1,3,c,1),\
(4,c,2),\ (1,c+3,2),\ (1,3,c+2),\ (1,3,c).
$$
The first is P; the second is at least 3 by Section 4.1; the third
is at least 3 by the preceding odd step. The fourth can decrement
its final 1 to (1,3,c,0), of value 2 by Four III.3. The fifth has
value 1 by Section 3.3. The sixth has value 3 by (2.1), since
c+3 is odd and at least 5. The last two have value 3 by old rows.
Hence 0 and 1 occur and no option has value 2; G(Kc)=2.

For odd d>=3, Kd has the following direct 0,1,2 options:
$$
(1,3,d,1),\qquad(1,3,d),\qquad K_{d-1}.
$$
The first is P, the second is an old SG-1 row, and the third is the
preceding even step. This completes the joint induction.

## 6. Three families used in the final mex

### 6.1 G(2,1,c,2)=1 for positive even c

The eight complete options are
$$
(1,1,c,2),\ (2,0,c,2),\ (2,1,c-1,2),\ (2,1,c,1),\
(3,c,2),\ (2,c+1,2),\ (2,1,c+2),\ (2,1,c).
$$
All except (2,1,c,1) are P. The first two use OAE-prefix P
preservation of (c,2); the third, fifth and sixth use the uniform
P facts; the last two are the existing even-c DFA row values.
The exception has value at least 3 by Interface Section 4.3.
Thus the complete mex is 1, including c=2.

### 6.2 G(3,1,d,2)=1 for odd d>=3

The complete eight options are
$$
(2,1,d,2),\ (3,0,d,2),\ (3,1,d-1,2),\ (3,1,d,1),\
(4,d,2),\ (3,d+1,2),\ (3,1,d+2),\ (3,1,d).
$$
The first six are P, using Section 1 and OAE-prefix preservation
for the third and fourth. The last two are at least 4 by Four I.3.
Thus the mex is 1. The condition d>=3 ensures d-1>=2.

### 6.3 G(1,1,1,d,2)>=3 for odd d>=3

It has direct options
$$
(2,1,d,2)=0,\quad(1,1,1,d,1)=1,\quad(1,1,d,2)=2.
$$
They are respectively a prefix merge, a final decrement and the
first increment decrement with normalization. The one witness is
the independently proved odd Interface E value.

## 7. The complete terminal-two response

Put
$$
H_c=(1,2,1,c,2).
$$
For positive even c, it has three direct witnesses:
$$
(3,1,c,2)=0,\quad(2,1,c,2)=1,\quad(1,3,c,2)=2.
$$
The zero uses the OAE prefix R and P suffix (c,2), and the other
two are Sections 6.1 and 5. Therefore G(Hc)>=3.

For odd d>=3 the complete ten options are:

| Child | Established value or exclusion |
|---|---|
| (2,1,d,2) | P |
| (1,1,1,d,2) | At least 3 by Section 6.3 |
| (1,2,0,d,2) | At least 3 by the separate terminal-support proof |
| H_(d-1) | At least 3 by the even-c witnesses above |
| (1,2,1,d,1) | Decrement final 1 to (1,2,1,d,0), SG 2 by Four III.5 |
| (3,1,d,2) | SG 1 by Section 6.2 |
| (1,3,d,2) | At least 3 by Section 5 |
| (1,2,d+1,2) | At least 3 by Section 4.1 |
| (1,2,1,d+2) | At least 3 by Four III.4 |
| (1,2,1,d) | At least 3 by Four III.4 |

There is a genuine SG-0 option and SG-1 option, and every child avoids
SG 2. Together with the independently established supporting lemma,
this full mex proves
$$
\boxed{G(1,2,1,d,2)=2\qquad(d\ge3\text{ odd}).}
$$
The two one-step consequences in the statement follow. No statement
about general X5, arbitrary OAE positive-value preservation, or exact
Q=3 follows from these two child exclusions alone.

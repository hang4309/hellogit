# Q module: a zero-three replacement for the four-left-one prefix

**Status:** proved on the stated domains; independently reviewed.
**Fixed input checkpoint:** 51e8d15167099ac50de40762d6ab717c0592960a.
**Audit:** [independent review and fresh verification](../audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md).

All auxiliary names in this note are local. We prove

$$
\boxed{G(C_d^{(3)})=2,\qquad
C_d^{(3)}=(1,1,1,0,d,0,3),\qquad d\ge5\text{ odd}.}
\tag{1}
$$

This gives a legal value-two reply from the central-decrement child of
the proposed A-prefixed M family, with A=(1,1,1,1):

$$
(1^4,c-1,0,3)\longrightarrow(1,1,1,0,c-1,0,3)=C_{c-1}^{(3)}
\qquad(c\ge6\text{ even}).
\tag{2}
$$

The move decrements the fourth left 1. Its exact domain is even c>=6.
The false odd-rectangle reply A meld(d,0)=2 is not used, and no value
at A meld(2,0,3) or C_3^{(3)} is assumed. This note does not itself
prove the A M/E/J/X strip; those are downstream uses of (1).

## 1. Fixed inputs and the separate new input

The legal increment moves are positive decrement with leading-zero
trimming, adjacent merge, and final deletion, as in [Rules](CRIM4_COMPOSITION_GAME.md).
The fixed source abbreviations are:

- **Old:** [positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md).
- **S2:** [two-left-one lemmas](CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md).
- **Four:** [four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md).
- **HK:** [short R replacements](CRIM4_Q_R_SHORT_REPLACEMENTS.md).
- **Support:** [terminal-two support](CRIM4_Q_TERMINAL_TWO_SUPPORT.md).
- **Two:** [four-left terminal-two response](CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md).
- **First:** [first left-merge proof](CRIM4_Q_FIRST_LEFT_MERGE.md).
- **C1:** [the old internal-zero reply](CRIM4_Q_LEFT_ZERO_C_REPLY.md).
- **DC:** [D/C strips and their auxiliaries](CRIM4_Q_DC_PREFIX_X_STRIPS.md).

The exact fixed positive values used below are:

| Input | Domain and fixed source |
|---|---|
| G(1,t)=0 at odd t and 3 at even t; G(2,t)=3 at odd t and 0 at even t | Positive t, S2 Section 2 |
| G(1,0,t)=3 at odd t and 0 at even t | Positive t, S2 Section 2 |
| G(1,1,3)=1 | S2 odd-row formula |
| G(1,c,2)=1 for positive even c; G(1,d,2)=3 for odd d>=3 | Two Section 2 |
| G(3,d,2)=1 | Odd d>=1, Two Section 3.2 |
| G(3,0,d)=3 | Odd d>=3, Four II.4 |
| G(3,0,c,3)=2 | Even c>=2, HK Section 4 |
| G(2,0,c)=2 | Positive even c, Four I.2 |
| G(1,2,0,d,2)>=3 | Odd d>=3, Support Section 6 |
| G(2,1,d,0,0)=1 | Odd d>=3, First Section 3.1, its intermediate L_d proof |
| G(1,1,0,d,0)=1 | Odd d>=3, Four III.2 |
| G(1,0,1,0,d,0)=2 | Odd d>=3, C1 Section 2 |
| G(1,1,0,0,d,0)=2 | Odd d>=3, Four I.6 |
| G(1,1,1,0,d,0,1)=2 | Odd d>=3, C1 Section 4 |
| G((1,1) meld(c,0,3))=2 | Even c>=4, S2 Section 4.1 |
| G((1,1,0,0) meld(c,0,3))=2 | Even c>=4, DC Section 2.3 |

Rows and the complete P/N automaton are accepted fixed inputs as well.
The prefixes (1,1) and (2,0) are OAE; Old Lemma 3.1 preserves a P
canonical suffix beginning EE through these prefixes. This preservation
is used for P values only.

The separately authored [R zero-three replacement](CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md)
supplies precisely two **new external inputs**, both for odd d>=3:

$$
G(V_d^L)=G(3,0,d,0,2)=1,\qquad
G(L_d)=G(3,0,d,0,3)=2.
\tag{L}
$$

Its frozen author file is
[byte-frozen L draft](../audit/crim4_q_general_strip/frozen/l_author.md), SHA-256
`66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b`.
Section 2 proves V_d^L and Section 3 proves L_d independently of every
new result in the present note. These new inputs and the present note
have separate independent review and fresh-verification evidence in the linked audit.

## 2. Three short last-three families

### 2.1 The parity formula for I_c=(1,c,3)

We first record the elementary two-increment values

$$
G(t,3)=0\quad(t\ge1\text{ odd}),\qquad
G(c,3)=3\quad(c\ge2\text{ even}).
\tag{3}
$$

For odd t>=3 the first is the fixed DFA identity with final state 2;
t=1 is the fixed G(1,3)=0. At positive even c, the complete four
children are (c-1,3), (c,2), (c+3), and (c). The first two are P;
the latter two are respectively an odd row of value 1 and an even
row of value 2. Hence the complete mex is 3. At c=2 the first child
is the explicitly covered (1,3), so no c=1 run assumption is hidden.

We claim

$$
\boxed{G(I_c)=1\ (c\ge1\text{ odd}),\qquad
G(I_c)=2\ (c\ge2\text{ even}).}
\tag{4}
$$

The actual base I_1=(1,1,3) has value 1 by the fixed S2 row formula.
For c>=2 the complete six distinct children are

$$
(c,3),\ I_{c-1},\ (1,c,2),\ (c+1,3),\ (1,c+3),\ (1,c).
$$

At even c their values, using the preceding odd induction step, are
3,1,1,0,0,3, whose mex is 2. At odd c>=3 the values, using the
preceding even step, are 0,2,3,3,3,0, whose mex is 1. Thus a parity
induction proves (4) for every positive c, including the c=2 start.
There is no assertion about I_0.

### 2.2 U_d=(1,0,d,3) has value two

For odd d>=3 its complete six distinct children are:

| Child | Value or one SG-2 reply |
|---|---|
| (d,3) | P by (3) |
| (1,0,d-1,3) | Merge away the zero to I_(d-1), value 2 by (4) |
| (1,0,d,2) | P, final DFA state 2 |
| (1,d,3), either edge of the zero | I_d, value 1 by (4) |
| (1,0,d+3) | P by the fixed even-parameter hook formula |
| (1,0,d) | Value 3 by the fixed odd-parameter hook formula |

There are three positive decrements, three raw adjacent merges with
one duplicate pair, and final deletion. This is the complete option
set. Here d-1>=2 is even. The table supplies 0 and 1 and excludes
2 from every child, giving

$$
\boxed{G(U_d)=2\qquad(d\ge3\text{ odd}).}
\tag{5}
$$

### 2.3 V_d=(2,d,3) has value two

For odd d>=3 the complete six distinct children are:

| Child | Value or one SG-2 reply |
|---|---|
| (1,d,3) | I_d, value 1 by (4) |
| (2,d-1,3) | Decrement its first 2 to I_(d-1), value 2 by (4) |
| (2,d,2) | P, fixed Two Section 1 DFA identity |
| (d+2,3) | P by (3) |
| (2,d+3) | P by the fixed positive-even second-increment formula |
| (2,d) | Value 3 by the fixed positive-odd second-increment formula |

These are the three decrements, two merges and final deletion.
Again d-1>=2, so every reply is in its stated domain. Zero and one
occur and two does not. Consequently

$$
\boxed{G(V_d)=2\qquad(d\ge3\text{ odd}).}
\tag{6}
$$

## 3. A short SG-1 support and the (1,2,0) last-three family

### 3.1 K_d^o=(3,0,d,3) has value one

For odd d>=3 its complete six distinct children are:

| Child | Reason it is not SG 1 |
|---|---|
| (2,0,d,3) | P: OAE prefix (2,0) and EE-initial P suffix (d,3) |
| (3,0,d-1,3) | Fixed HK value 2, at even d-1>=2 |
| (3,0,d,2) | P, fixed Two Section 1 DFA identity |
| (3,d,3), either edge of the zero | Decrement its final 3 to (3,d,2), fixed value 1 |
| (3,0,d+3) | P, fixed even-central DFA row identity |
| (3,0,d) | Fixed value 3 |

The three decrements, the two distinct merge targets, and final deletion
are all shown. A zero child exists and every child avoids 1, proving

$$
\boxed{G(K_d^o)=1\qquad(d\ge3\text{ odd}).}
\tag{7}
$$

This is an odd-central statement; its proof uses the fixed even-central
HK theorem but does not change that theorem's domain or assign the same
value to the two parities.

### 3.2 M_d=(1,2,0,d,3) has value two

For odd d>=3 its complete eight distinct children are:

| Child | Value or one SG-2 reply |
|---|---|
| (2,0,d,3) | P, as in Section 3.1 |
| (1,1,0,d,3) | Decrement its first 1 and trim to U_d, value 2 by (5) |
| (1,2,0,d-1,3) | Merge first 1 and 2 to (3,0,d-1,3), fixed HK value 2 |
| (1,2,0,d,2) | At least 3 by fixed Support Section 6 |
| (3,0,d,3) | K_d^o, value 1 by (7) |
| (1,2,d,3), either edge of the zero | Decrement its first 1 to V_d, value 2 by (6) |
| (1,2,0,d+3) | Decrement its first 1 to (2,0,d+3), fixed even-row value 2 |
| (1,2,0,d) | P, final DFA state 14 |

The first four are the four decrements. Four raw merges give the next
three targets, with exactly the duplicate zero-edge pair displayed;
the final row is final deletion. The replies use even d-1>=2 and even
d+3>=6, so the smallest d=3 is included. The table supplies 0 and 1
and excludes 2 from every child. Thus

$$
\boxed{G(M_d)=2\qquad(d\ge3\text{ odd}).}
\tag{8}
$$

In particular, merging the second and third left 1s gives the useful
one-step exclusion

$$
(1,1,1,0,d,3)\longrightarrow M_d,
\qquad G(1,1,1,0,d,3)\ne2.
\tag{9}
$$

## 4. The terminal-two support for C_d^{(3)}

### 4.1 P_d=(2,1,d,0,2) has value one

First (2,1,d,0,1) has a zero option obtained by deleting its final 1
and a one option obtained by decrementing it. The targets are
(2,1,d,0), an even-length protected-ends P word, and the fixed
(2,1,d,0,0)=1 from First Section 3.1. Hence

$$
G(2,1,d,0,1)\ge2\qquad(d\ge3\text{ odd}).
\tag{10}
$$

The complete eight distinct children of P_d are:

| Child | Information excluding value 1 |
|---|---|
| (1,1,d,0,2) | P |
| (2,0,d,0,2) | P |
| (2,1,d-1,0,2) | P |
| (2,1,d,0,1) | At least 2 by (10) |
| (3,d,0,2) | P |
| (2,d+1,0,2) | P |
| (2,1,d,2), either edge of the zero | P |
| (2,1,d,0) | P |

The four decrements, three distinct merge targets and final deletion
are shown. The seven P identities are uniformly justified in Section 6;
the even central predecessor d-1 is at least 2. Thus zero occurs and
one does not, proving

$$
\boxed{G(P_d)=1\qquad(d\ge3\text{ odd}).}
\tag{11}
$$

### 4.2 C_d^{(2)}=(1,1,1,0,d,0,2) has value one

For odd d>=3 the complete ten distinct children are:

| Child | Value or one SG-1 reply |
|---|---|
| (1,1,0,d,0,2) | Delete final 2 to (1,1,0,d,0), fixed value 1 |
| (1,0,1,0,d,0,2) | P |
| (1,1,0,0,d,0,2) | P |
| (1,1,1,0,d-1,0,2) | P |
| (1,1,1,0,d,0,1) | Fixed C1 value 2 |
| (2,1,0,d,0,2) | P |
| (1,2,0,d,0,2) | Merge first 1 and 2 to V_d^L=(3,0,d,0,2), value 1 by external (L) |
| (1,1,1,d,0,2), either edge of the first zero | Merge first two 1s to P_d, value 1 by (11) |
| (1,1,1,0,d,2), either edge of the second zero | P |
| (1,1,1,0,d,0) | P |

There are five positive decrements, six raw merges producing four
distinct targets, and final deletion. Neither fixed zero can decrement.
The two pairs of duplicate merges are precisely the edges around each
zero. All ten compositions remain distinct for odd d>=3.

The six P rows are covered by Section 6. Each other row has value 2
or has an actual value-one reply. Therefore a zero option exists and
no option has value 1. The complete mex proves

$$
\boxed{G(C_d^{(2)})=1\qquad(d\ge3\text{ odd}).}
\tag{12}
$$

## 5. Complete ten-child mex for C_d^{(3)}

Fix an odd d>=5. All its children and their exclusions appear below:

| Child | Value or one SG-2 reply |
|---|---|
| (1,1,0,d,0,3) | P, final DFA state 14 |
| (1,0,1,0,d,0,3) | Delete final 3 to (1,0,1,0,d,0), fixed C1 Section 2 value 2 |
| (1,1,0,0,d,0,3) | Delete final 3 to (1,1,0,0,d,0), fixed Four I.6 value 2 |
| (1,1,1,0,d-1,0,3) | Decrement third left 1 to (1,1,0,0,d-1,0,3), fixed DC M value 2 |
| (1,1,1,0,d,0,2) | C_d^{(2)}, value 1 by (12) |
| (2,1,0,d,0,3) | Merge first 2 and 1 to L_d=(3,0,d,0,3), value 2 by external (L) |
| (1,2,0,d,0,3) | Merge first 1 and 2 to the same L_d, value 2 by external (L) |
| (1,1,1,d,0,3), either edge of the first zero | Merge last left 1 with d to (1,1,d+1,0,3), fixed S2 M value 2 |
| (1,1,1,0,d,3), either edge of the second zero | Merge second and third left 1s to M_d, value 2 by (8) |
| (1,1,1,0,d,0) | P, final DFA state 2 |

This is the same complete operation taxonomy as in Section 4.2:
five decrements, six raw merges with two duplicate pairs, and final
deletion, giving ten distinct children. All replies are exactly one
legal move from the displayed child. The first and final rows supply
zero, and the fifth supplies one; every child avoids two. The mex is
therefore two, proving (1).

The parameter restrictions are essential and explicit. The fourth
row uses the C-prefixed M input at even c=d-1>=4. The eighth uses
the S2-prefixed M input at even c=d+1>=6. All other fixed/new inputs
allow odd d>=3. Thus d=5 is covered, but this argument does not claim
the d=3 endpoint of (1).

## 6. Uniform DFA certificates for the new P claims

The fixed 17-state automaton has accepting states
{0,1,2,4,10,14,16}. An accepting state proves SG 0 only. The needed
prefix states, read directly from the fixed transition table, are:

| Increment prefix | State |
|---|---:|
| (1,0) | 7 |
| (2) | 5 |
| (3) | 8 |
| (2,0) | 2 |
| (3,0) | 5 |
| (2,1) | 5 |
| (1,1) | 10 |
| (1,0,1,0) | 2 |
| (1,1,0,0) | 10 |
| (1,1,1,0) | 7 |
| (2,1,0) | 2 |
| (1,1,0) | 13 |
| (1,2,0) | 9 |

For odd d>=3 the relevant E^d outputs are
2->4, 5->8, 7->8, 8->5, 9->11, 10->4 and 13->15.
Each identity follows by reading EEE and then using the fixed EE
loop at the result. For even c>=2 the required outputs are 5->5
and 7->5, again followed by the EE loop. The suffix identities are:

$$
\delta^*(4,NNEEN)=\delta^*(5,NNEEN)=2,
\quad \delta^*(8,NEEN)=\delta^*(8,NN)=2,
$$
$$
\delta^*(4,NEEEN)=2,\qquad
\delta^*(15,NNEEEN)=14,\qquad
\delta^*(11,N)=14,\qquad \delta^*(5,N)=2.
$$

These prove every P assertion in the two new support tables, with
the following explicit grouping:

| P family | Prefix state | E-run output | Remaining suffix | Final state |
|---|---:|---:|---|---:|
| (1,1,d,0,2); (2,0,d,0,2) | 10 or 2 | 4 | NNEEN | 2 |
| (2,1,d-1,0,2); (2,d+1,0,2) | 5 | 5 | NNEEN | 2 |
| (3,d,0,2) | 8 | 5 | NNEEN | 2 |
| (2,1,d,2) | 5 | 8 | NEEN | 2 |
| (2,1,d,0) | 5 | 8 | NN | 2 |
| (1,0,1,0,d,0,2); (1,1,0,0,d,0,2); (2,1,0,d,0,2) | 2 or 10 | 4 | NNEEN | 2 |
| (1,1,1,0,d-1,0,2) | 7 | 5 | NNEEN | 2 |
| (1,1,1,0,d,2) | 7 | 8 | NEEN | 2 |
| (1,1,1,0,d,0) | 7 | 8 | NN | 2 |
| (1,1,0,d,0,3) | 13 | 15 | NNEEEN | 14 |

The remaining short new P statements use these same identities:
(1,0,d,2) starts at 7 and uses E^d NEEN; (1,2,0,d) starts at 9
and uses E^d N; (3,0,d+3) starts at 5 and uses an even E-run then N.
For (d,3) with odd d>=3, E^d N reaches 8, and EEEN then reaches 2.
For (c,2) with positive even c, E^c N reaches 5, and EEN reaches 2.

The E-run closure is an exact finite-state identity for arbitrary
nonnegative repetitions of EE. There is no bounded parameter sweep
and no positive SG value inferred from a nonaccepting DFA state.

## 7. Dependency order and scope

The chain is acyclic:

1. Fixed sources and the separately authored external V_d^L/L_d proof.
2. The elementary two-increment formula and I parity induction.
3. U, V, K^o, then M and the exclusion (9).
4. The independent P_d value-one mex, then C_d^{(2)} using V_d^L.
5. The complete C_d^{(3)} mex using the old DC/S2 M inputs and L_d.
6. The immediate A-central-child reply (2), on even c>=6 only.

No new R M/E/J/X theorem is used in this chain. No new A-prefixed
M/E/J/X theorem is used either. In particular, the existing C-prefix
M input is not replaced by an A-prefix analogue, and the old false
A odd-rectangle helper is never called.

All reasoning consists of complete symbolic first-move tables, legal
one-step replies, a single parity induction, and fixed DFA closures.
No SG evaluator, SG-recursive computation, game-tree expansion,
parameter scan, old test rerun, or CI invocation is involved.

## 8. Frozen source manifest

The files below are fixed at checkpoint
51e8d15167099ac50de40762d6ab717c0592960a.

| Source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_R_SHORT_REPLACEMENTS.md | 0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91 |
| research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md | 63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f |
| research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md | 2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f |
| research/CRIM4_Q_FIRST_LEFT_MERGE.md | 8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617 |
| research/CRIM4_Q_LEFT_ZERO_C_REPLY.md | 0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055 |
| research/CRIM4_Q_DC_PREFIX_X_STRIPS.md | e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf |
| research/crim4_family_automaton_check.py, transition constants only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The automaton source is read for its fixed transition constants only;
its parameter-sweep function is not executed. The separate new external
proof and its frozen hash are stated explicitly in Section 1.

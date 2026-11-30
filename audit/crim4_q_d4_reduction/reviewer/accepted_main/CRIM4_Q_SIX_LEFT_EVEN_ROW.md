# Q: the six-left-one even row has SG 1

**Status:** independently reviewed theorem, together with the separate
short base. The [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md)
preserves the distinct Reviewer and fresh-context Verifier evidence.
**Fixed old-input checkpoint:** 9061df7a0679e423c644145caa33c061f113dff5.

## 1. Statement, inputs and dependency order

The user's proposed row lemma is true:

$$
\boxed{G(X_c(6,0))=G(1,1,1,1,1,1,c)=1
\qquad(c\ge2\text{ even}).}
\tag{1}
$$

We prove it by induction in steps of two. The complete first-move
table is in Section 5. Its eight P children are removed by the
accepted P/N classification; every other child has an explicit SG-1
reply. At c=2 the central-decrement child is S7, and the reply merges
its first two ones to the separately proved K=(2,1,1,1,1,1)=1.

Use the fixed composition rules: decrement a positive coordinate,
trim leading zeros, merge adjacent coordinates, or delete the last
coordinate. A trailing zero is retained. Every old input below is
read at the fixed checkpoint, not from a moving branch:

| Name | Exact input used |
|---|---|
| Old | [Positive auxiliary lemmas](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md), Lemma 2: G(d,1^n,0)=1 for odd d>=3 and odd n>=1; Section 3.3, Theorem 3 lifts this specific suffix through any OAE prefix |
| Four | [Four-left-one reduction](CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md), II.1: G(S5)=1; III.4: G(3,1,c)=1 for even c>=2 and G(3,1,d,0)=1 for positive odd d, including d=1 |
| Interface | [Three-left-one interface](CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md), Section 4.2: G(1,1,1,c,0)>=3 for even c>=2, including c=2 |
| Endpoint | [Short endpoint](CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md), equation (1): G(1,2,1,1,0)=2 |
| P/N | The adopted exact 17-state DFA, used solely for zero/nonzero status, and the fixed even-staircase P theorem |
| New Base | [Separate short base](CRIM4_Q_SIX_LEFT_EVEN_BASE.md), equations (1) and (2): K=(2,1^5) and E=(2,0,1,1,0) both have SG 1 |

The reviewed New Base input was frozen with SHA-256
37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725.
The audit archives that original and binds its publication-only
status and source-locator edits to the current note. Its proof uses
only fixed old inputs and does not assume (1) or any
family introduced below. The dependency order is New Base, the four
rows in Section 2, the S row, the T/J rows, then (1). No D3 witness
equivalence or unresolved V value is used as a premise.

## 2. Four even-row SG-1 helpers

For even c>=0 define

$$
\begin{aligned}
V_c&=(2,0,1,1,c),&
U_c&=(2,1,1,0,c),\\
R_c&=(3,1,1,1,c),&
W_c&=(5,1,c).
\end{aligned}
$$

Then

$$\boxed{G(V_c)=G(U_c)=G(R_c)=G(W_c)=1
\qquad(c\ge0\text{ even}).}\tag{2}
$$

The four c=0 bases are exact fixed or separately established values:

| Base | Justification for SG 1 |
|---|---|
| V0=(2,0,1,1,0) | E in New Base |
| U0=(2,1,1,0,0) | Conjugate to (3,1,1,0), Four III.4 at odd parameter 1 |
| R0=(3,1,1,1,0) | Old Lemma 2 at d=3,n=3 |
| W0=(5,1,0) | Old Lemma 2 at d=5,n=1 |

For each family at even c>=2, the central-decrement child is its
same row at c-1. All other distinct children are listed here; every
listed child ends in fixed DFA state 2 and is P:

| Parent | Complete noncentral distinct children |
|---|---|
| V_c | (1,0,1,1,c); (2,0,0,1,c); (2,0,1,0,c); (2,1,1,c); (2,0,2,c); (2,0,1,c+1); (2,0,1,1) |
| U_c | (1,1,1,0,c); (2,0,1,0,c); (2,1,0,0,c); (3,1,0,c); (2,2,0,c); (2,1,1,c); (2,1,1,0) |
| R_c | (2,1,1,1,c); (3,0,1,1,c); (3,1,0,1,c); (3,1,1,0,c); (4,1,1,c); (3,2,1,c); (3,1,2,c); (3,1,1,c+1); (3,1,1,1) |
| W_c | (4,1,c); (5,0,c); (6,c); (5,c+1); (5,1) |

Including the central child, the distinct-child counts are respectively
8,8,10,6. V's two merges adjacent to its zero coincide; U's two
merges adjacent to its zero also coincide. There are no other collisions
on c>=2. These lists exhaust all positive decrements, adjacent merges
and final deletion.

Induct on even c, starting from the four c=0 bases. The central
child at c-1 has the legal reply obtained by decrementing its last
coordinate once more, to its same family at c-2. This has value 1
by induction, including c=2 replying to the stated c=0 base.
Consequently that child cannot have value 1. All other children
are P, so zero is present and one absent in the complete option
set. Its mex is 1. This proves (2) without assigning a value to
the odd-parameter central child.

## 3. The remaining S2-prefixed even row

For even c>=0 set S_c=(1,1,3,1,c). We prove

$$\boxed{G(S_c)=1\qquad(c\ge0\text{ even}).}\tag{3}$$

The base S0=(1,1) meld (3,1,0) has SG 1 by Old Section 3.3, Theorem 3:
the prefix S2=(1,1) is OAE and the suffix is exactly Y3(1).
This is the stated terminal-zero lifting theorem, not an assumed
general OAE preservation of positive SG values.

For even c>=2 the ten distinct children are:

| Child | DFA state | Exclusion of SG 1 |
|---|---:|---|
| (1,3,1,c) | 12 | Decrement its first 1 and trim to fixed (3,1,c)=1 |
| (1,0,3,1,c) | 2 | P |
| (1,1,2,1,c) | 2 | P |
| (1,1,3,0,c) | 2 | P |
| S_(c-1) | 8 | Decrement its last coordinate to S_(c-2)=1 |
| (2,3,1,c) | 2 | P |
| (1,4,1,c) | 9 | Merge initial 1+4 to W_c=1 from (2) |
| (1,1,4,c) | 2 | P |
| (1,1,3,c+1) | 2 | P |
| (1,1,3,1) | 2 | P |

The first reply uses Four III.4 only at even c>=2. The second
positive reply uses W_c already proved in Section 2. The central
reply supplies a strict c->c-2 induction, with S0 as its first
target at c=2. The table contains zero and excludes one everywhere,
so the mex proves (3).

## 4. Two direct SG-1 replies for the internal zero children

For even c>=2 define

$$T_c=(2,0,1,1,1,c),\qquad J_c=(2,1,1,0,1,c).$$

We prove

$$\boxed{G(T_c)=G(J_c)=1\qquad(c\ge2\text{ even}).}\tag{4}$$

Both parents have eleven raw operations and ten distinct children.
For T the two merges adjacent to its zero coincide; for J the
two merges adjacent to its zero coincide. No other collision occurs.
Here are their complete tables, with indices local to each parent:

| Operation in T | Child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,0,1,1,1,c) | 2 | P |
| D3 | (2,0,0,1,1,c) | 2 | P |
| D4 | (2,0,1,0,1,c) | 2 | P |
| D5 | (2,0,1,1,0,c) | 2 | P |
| D6 | (2,0,1,1,1,c-1) | 2 | P, including c=2 |
| M12 or M23 | (2,1,1,1,c) | 2 | P |
| M34 | (2,0,2,1,c) | 2 | P |
| M45 | (2,0,1,2,c) | 2 | P |
| M56 | V_(c+1)=(2,0,1,1,c+1) | 8 | Decrement c+1 to V_c=1 |
| Delete c | (2,0,1,1,1) | 8 | Conjugate to fixed (1,1,1,2,0), SG at least 3 |

| Operation in J | Child | DFA state | Exclusion of SG 1 |
|---|---|---:|---|
| D1 | (1,1,1,0,1,c) | 2 | P |
| D2 | (2,0,1,0,1,c) | 2 | P |
| D3 | (2,1,0,0,1,c) | 2 | P |
| D5 | (2,1,1,0,0,c) | 2 | P |
| D6 | (2,1,1,0,1,c-1) | 2 | P, including c=2 |
| M12 | (3,1,0,1,c) | 2 | P |
| M23 | (2,2,0,1,c) | 2 | P |
| M34 or M45 | (2,1,1,1,c) | 2 | P |
| M56 | U_(c+1)=(2,1,1,0,c+1) | 8 | Decrement c+1 to U_c=1 |
| Delete c | (2,1,1,0,1) | 8 | Conjugate to fixed H=(1,2,1,1,0), SG 2 |

The first terminal conjugate uses Interface Section 4.2 exactly at
its allowed even endpoint 2. The second uses the already-proved
short H endpoint. Every row avoids 1 and eight rows supply P options.
This is a complete mex proof of (4); no induction in T or J and no
new assertion about their odd-parameter values is required.

These direct first-pair merges are important. A different proposed
paired-E reply L_c=(1,1,0,0,1,1,c) cannot be substituted:
L2 decrements its last 2 to (1,1,0,0,1,1,1), conjugate to
(1,1,1,3,1), whose SG is 1 by the fixed Interface equation (1)
at odd parameter 3. Thus G(L2)!=1. The proof of (1) uses T_c,
not this invalid alternate helper.

## 5. Complete mex and induction for X_c(6,0)

For every even c>=2, X_c(6,0) has seven decrements, six adjacent
merges and final deletion. They give the fourteen distinct children
below. D_i and M_i,j refer to its seven coordinates.

| Operation | Child | DFA state | P value or explicit SG-1 reply |
|---|---|---:|---|
| D1 | (1,1,1,1,1,c) | 12 | Delete c to fixed S5=1 |
| D2 | (1,0,1,1,1,1,c) | 2 | P |
| D3 | (1,1,0,1,1,1,c) | 9 | Merge its first two 1s to T_c=1 |
| D4 | (1,1,1,0,1,1,c) | 2 | P |
| D5 | (1,1,1,1,0,1,c) | 9 | Merge its first two 1s to J_c=1 |
| D6 | (1,1,1,1,1,0,c) | 2 | P |
| D7 | (1^6,c-1) | 3 at c=2; 8 at c>=4 | The two cases are given below |
| M12 | (2,1,1,1,1,c) | 2 | P |
| M23 | (1,2,1,1,1,c) | 9 | Merge initial 1+2 to R_c=1 |
| M34 | (1,1,2,1,1,c) | 2 | P |
| M45 | (1,1,1,2,1,c) | 9 | Merge its third 1 with 2 to S_c=1 |
| M56 | (1,1,1,1,2,c) | 2 | P |
| M67 | (1,1,1,1,1,c+1) | 14 | P |
| Delete c | (1^6)=S6 | 10 | P |

At c=2, D7 is exactly S7. The user's specified legal reply is

$$S_7=(1,1,1,1,1,1,1)\longrightarrow K=(2,1,1,1,1,1),$$

merging the first two coordinates. New Base proves G(K)=1.
Hence S7 is not 1; no exact value of S7 is assumed. Every other
non-P row has the displayed reply using Sections 2--4 or fixed S5.
The complete table contains zero and no one. Therefore X2(6,0)=1.

For even c>=4 assume (1) at c-2. The central-decrement child has
the reply

$$X_{c-1}(6,0)\longrightarrow X_{c-2}(6,0),$$

decrementing its last coordinate once again. The reply has value 1
by induction. All other rows have exactly the same already-proved
exclusions as at c=2. Thus the complete mex is 1. This proves (1)
for every even c>=2, with no central-parameter-0 call in the main
induction.

For distinctness, internal decrements have seven coordinates and
different zero locations; the central decrement changes only the
last coordinate and creates no zero, even at c=2. D1 has six
coordinates with five leading ones. The five internal prefix merges
have their new 2 in different locations; the interface merge ends
in c+1 rather than c. Final deletion gives six ones. No boundary
value c>=2 creates an extra collision.

## 6. Exact consequences and remaining parent scope

Taking c=4 gives the requested actual one-witness

$$X_5(6,0)\longrightarrow X_4(6,0),\qquad G(X_4(6,0))=1.$$

The parent already has the zero option S6. Its D7 child is now
known to be 1 and therefore also avoids 2. Combining this with
the fixed fourteen-child boundary ledger leaves exactly six
no-two obligations:

$$D4,\ D5,\ D6,\ M12,\ M23,\ M34.$$

These six exclusions remain separate and unproved here. We do
not assert G(X5(6,0))=2. More generally, for every odd d>=3,
decrementing d reaches X_(d-1)(6,0)=1 and deleting d reaches S6=0,
so the direct consequence is G(X_d(6,0))>=2, with no exact odd value.

The necessary helper V_c also resolves the earlier local test:
V6=(2,0,1,1,6)=1. The fixed B6 conditional supplement then gives
G(1,1,0,1,1,6)>=3. This settles only U6 of the older direct-D3
witness route; its other five conditions are not used or proved.
The central witness above supplies the needed one-option directly.
General Q exclusion, exact Q=3 and the staircase conclusion remain open.

## 7. All-parameter verification and frozen source bindings

Read an increment tuple as E^c1 N ... E^cr N. The accepted DFA
has initial state 0, transition columns (E,N), and accepting states
{0,1,2,4,10,14,16}. All new table calculations concern c=2+2h with
arbitrary integer h>=0. Each child has at most one variable block.
Its exact states are obtained by finite EE-orbit closure after the
fixed initial part; no parameter sample is used. The exceptional
main D7 row genuinely has the two states 3 and 8 recorded above.
Rejecting states are never assigned a positive SG value.

The independent Reviewer and fresh-context Verifier checked complete
one-step symbolic lists, affine collisions, finite-state identities,
named reply identities and conjugations. Their mathematical readings
also checked the actual positive source domains, four c=0 helper
bases, separate K base, complete mex arguments and acyclic dependency
order. The [audit](../audit/CRIM4_Q_SIX_LEFT_EVEN_ROW_REVIEW.md) records
each role's own program, actual execution and publication binding.
No SG evaluator, recursion, game-tree search, finite parameter sweep,
old test or certificate execution, or CI run is used.

| Fixed source at 9061df7 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| research/CRIM4_Q_SIX_LEFT_TERMINAL_OBSTRUCTION.md | 73b8e3158a5dfcacd59f4ade77dc8bb23c1bde4949eb394d04b05107eab13f74 |
| research/CRIM4_Q_SIX_LEFT_B6_REDUCTION.md | adbb79d1a85e9b8f75732b2770ff14184aadc0f066a7ad3a4b6121c57d387d55 |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | 5e418237d37a1f1d899cff9fe8df60951827fa96d5fac6da18dcab459793638f |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

# Q: two short supports exclude the terminal O-D2 reply candidates

**Status:** author mathematical manuscript; independent acceptance is separate.
**Fixed accepted input:** ad41ccec394051a4014da064dd8f3180041d728f.

For positive odd d define

$$L_d=(1,0,0,0,0,1,d),$$

and, for odd d>=3, define

$$K_d=(1,0,1,0,0,1,d),\qquad
H_d=(1,0,1,0,0,1,d,1).$$

For even c>=2 put

$$J_c=(1,0,1,0,0,1,c,1).$$

We prove the exact supports and actual reply exclusions

$$\boxed{G(L_d)=1\ (d\ge1\text{ odd}),\qquad
G(K_d)=2\ (d\ge3\text{ odd}),} \tag{1}$$

$$\boxed{G(H_d)\ne2\ (d\ge3\text{ odd}),\qquad
G(J_c)\ne2\ (c\ge2\text{ even}).} \tag{2}$$

All short names refer only to the displayed full tuples. In particular
K here is not the retired short-K candidate with a different prefix.
The conclusions do not assign any exact value to H, J, O's D2 child,
O itself or the original parent.

## 1. Exact rules and accepted mathematical contracts

All indices are local to their displayed source. The complete rules
are positive-coordinate decrement with only leading-zero trimming,
adjacent merge and deletion of the final coordinate, as proved in
CRIM4_COMPOSITION_GAME.md, Sections 1-2. Internal and terminal zeros
are retained.

The following are the only positive-value inputs.

| Contract | Complete statement and precise source |
|---|---|
| Actual L1 | CRIM4_Q_D4_U1_OBSTRUCTION.md, Section 2 base table: F4(1)=(1,0,0,0,0,1,1)=1. This is exactly L1. Its actual conjugate (1,1,5) and old value are already proved there. |
| Short E | CRIM4_Q_D4_U2_OBSTRUCTION.md, Section 2, (3): G(1,0,0,0,1,t)=2 for every positive odd t. Only t=d>=3 is used. |
| Hook | CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md, Part III, Inputs: G(1,0^k,t)=3 when k+t is even, and 0 otherwise, for k>=0 and t>=1. The new positive calls use (k,t)=(5,d) and (4,d+1). |
| Old H | The same Four manuscript, Part II Section 2, (2.2): G(1,0,0,1,t)=1 for every positive odd t; used at t=d>=3. |
| Old row L | CRIM4_Q_D4_CGAP_OBSTRUCTION.md, Section 3, (6): G(1,1,0,0,0,t)=2 for every positive odd t; used at t=d>=3. |
| Actual Q-star | CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md, Section 2, (3): Q-star=(1,0,1,0,0)=2 by its actual conjugation to (3,2) and the accepted odd terminal-two theorem at 3. |

The old names F4, E, H and L in this contract table remain qualified
by their full tuples. Their earlier author-stage headers do not replace
their accepted status at the fixed repository pin.

Zero values use the accepted 17-state P/N automaton, initial state 0,
columns E,N and accepting set {0,1,2,4,10,14,16}. Only its literal
transition data are read from crim4_family_automaton_check.py; the old
program is not executed. Rejecting states never supply positive values.

## 2. Complete odd induction for L=1

The actual base L1 is precisely the old F4(1) in Section 1.
For odd d>=3 the three positive coordinates 1,6,7, six adjacent
merges and drop give ten raw operations and six distinct children.

| Operation(s) in L | Complete child | Why its value is not one |
|---|---|---|
| D1 and leading trim | (1,d) | P, value 0 |
| D6 | (1,0,0,0,0,0,d) | Hook k=5 and positive odd d: value 3 |
| D7 | (1,0,0,0,0,1,d-1) | Its D7 reaches the smaller L_(d-2)=1 |
| M12,M23,M34,M45,M56 | (1,0,0,0,1,d) | Exactly 2 by Short E |
| M67 | (1,0,0,0,0,d+1) | Hook k=4 and positive even d+1: value 3 |
| drop | (1,0,0,0,0,1) | P, value 0 |

Induct on the nonnegative integer (d-1)/2. At an induction step,
d-1>=2, so the central child's D7 is legal. It gives exactly
L_(d-2), with rank one smaller. The first d=3 step reaches the
actual L1 base, retaining its final 1; it does not reach a dropped
or zero-parameter position. No value is assigned to the central
even child.

Every other positive contract is used inside its domain. For the two
hook calls, 5+d and 4+(d+1) are even, with both actual hook width and
height greater than one. The full table has a zero option and no
one-valued option, so mex is one. This proves the first part of (1)
for every positive odd d.

The d=1 position is handled by the accepted actual base, not by
extending the d>=3 table or its collision assertions to d=1.

## 3. Complete direct mex proof for K=2

For odd d>=3, K has four positive coordinates, six adjacent pairs
and a final coordinate: eleven raw operations and eight distinct rows.

| Operation(s) in K | Complete child | Why its value is not two |
|---|---|---|
| D1 and leading trim | (1,0,0,1,d) | Exactly 1 by Old H |
| D3 | (1,0,0,0,0,1,d)=L_d | Exactly 1 by Section 2 |
| D6 | (1,0,1,0,0,0,d) | Its M12 reaches (1,1,0,0,0,d)=2 by Old row L |
| D7 | (1,0,1,0,0,1,d-1) | P, value 0 |
| M12,M23 | (1,1,0,0,1,d) | P, value 0 |
| M34,M45,M56 | (1,0,1,0,1,d) | P, value 0 |
| M67 | (1,0,1,0,0,d+1) | P, value 0 |
| drop | (1,0,1,0,0,1) | Its drop reaches the actual Q-star=(1,0,1,0,0)=2 |

The D1 trimming removes the first 1 and then the following leading
zero, leaving the displayed five-entry tuple. The D3 and D6 zeros
are internal and remain. The central d-1=2 endpoint is zero by its
own exact DFA identity; no positive theorem is used at that endpoint.

The two reply statements begin at K's children. No two-valued
option of K itself is asserted. Every row avoids two, while zeros
and ones both occur, so the complete mex is two. There is no
induction on K and no K1 premise.

## 4. Literal terminal-candidate exclusions

The actual one-step edges are

$$H_d\xrightarrow{\mathrm{drop}}K_d,\qquad
J_c\xrightarrow{M78}K_{c+1}.$$

In the second edge the last adjacent entries c and 1 merge; no
coordinate is decremented. Since c>=2 is even, c+1>=3 is odd and
lies inside the proved K domain. Both sources therefore have a
value-two option, proving (2).

For O's local D2 child

$$A_d=(1,0,1,0,0,1,d,1,1),$$

the actual candidate edges are A_d --drop--> H_d and
A_d --M78--> J_(d+1). Their targets are excluded from value two
by (2). Each corresponding two-edge path from A to a K value
is not a single legal move from A to K. Thus neither terminal
candidate supplies the desired value-two reply from A.

Separately, the actual terminal-merge child of
C_d=(1,0,1,0,0,1,d,0,1) is H_d: both M78 and M89 give it.
Its exclusion (2) may be used in a later complete C mex proof;
this note does not assert C=2 or close O-local D2.

## 5. Whole-domain identities and complete collision accounting

The two tables have respectively 6 and 8 distinct rows, with
15 and 28 unordered row pairs. Every pair is compared by full
tuple length and all affine coordinate equations. No extra
collision occurs in odd d>=3. These 43 comparisons include
constant-versus-affine pairs, and are not numerical samples.

For each variable child write its exact word as u E^(d+b) v.
The appended table records q=delta(0,u), the actual minimum
exponent 3+b, r=delta(q,E^(3+b)), EE(r)=r and delta(r,v).
Every odd d>=3 is 3+2n, so each identity covers the entire
domain. There are 12 such profiles and two separate fixed child
words. The fixed words are not counted as EE profiles.

The new proof objects are exactly two complete mex arguments,
21 raw operations, 14 distinct rows summed within tables,
43 affine row-pair comparisons, 12 EE profiles and two fixed
child words. The old L1 and Q-star facts are exact accepted
fixed inputs, not newly proved conjugations.

## 6. Scope and evidence boundary

This proof adds L=1 and K=2 on their stated domains and the
actual H/J exclusions. It supplies no exact H, J, C or A value,
no O equality, no original D4 closure, no original-parent
equality, no general Q=3 and no staircase formula. Original
parent counts remain 13/18 for odd d>=5 and 12/18 at d=3.

Only complete explicitly named one-layer affine tables, actual
reply edges, exact domain substitutions and literal DFA
identities are checked. No SG evaluation, recursive game tree,
numerical parameter sweep, old checker/certificate or CI is run.
Accepted old mathematical contracts are inputs rather than
claims to have re-proved all their transitive dependencies.

The author does not grade its own manuscript. The exact frozen
bytes require a separate Reviewer and a fresh-context Verifier.

## Appendix A. Actual profile and fixed-word ledger

### L4_odd

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | EN | 3 | 3 | 11 | N | 14 |
| D6 | ENNNNNN | 7 | 3 | 8 | N | 5 |
| D7 | ENNNNNEN | 10 | 2 | 2 | N | 5 |
| M12,M23,M34,M45,M56 | ENNNNEN | 5 | 3 | 8 | N | 5 |
| M67 | ENNNNN | 3 | 4 | 9 | N | 12 |
| drop | fixed word ENNNNNEN | - | - | - | - | 10 |

### K_odd

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNNEN | 10 | 3 | 4 | N | 8 |
| D3 | ENNNNNEN | 10 | 3 | 4 | N | 8 |
| D6 | ENNENNNN | 2 | 3 | 4 | N | 8 |
| D7 | ENNENNNEN | 5 | 2 | 5 | N | 2 |
| M12,M23 | ENENNNEN | 3 | 3 | 11 | N | 14 |
| M34,M45,M56 | ENNENNEN | 8 | 3 | 5 | N | 2 |
| M67 | ENNENNN | 5 | 4 | 5 | N | 2 |
| drop | fixed word ENNENNNEN | - | - | - | - | 5 |

## Appendix B. Fixed accepted-source hashes

| Source under research/ | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_D4_U1_OBSTRUCTION.md | 144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0 |
| CRIM4_Q_D4_U2_OBSTRUCTION.md | 20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975 |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md | ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3 |

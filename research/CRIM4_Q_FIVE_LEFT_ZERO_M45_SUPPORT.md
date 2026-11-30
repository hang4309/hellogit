# Q: a value-one reply from the last internal merge of the five-left zero row

**Status:** independently reviewed for the stated new support lemmas,
odd terminal-zero and even-interface values, and the scoped central
application. The parent X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).
Review requirements in the preserved author body have been met for
its stated scope; the original frozen hashes and evidence are archived.
**Fixed accepted-source checkpoint:**
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`.

For odd d>=3 define

$$C_d=(1,1,1,2,d,0),\qquad R_d=(1,1,3,d,0).$$

The support result is

$$\boxed{G(R_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}$$

Merging the third and fourth coordinates of C_d gives R_d in
one legal move. Consequently

$$\boxed{G(C_d)\ne1\qquad(d\ge3\text{ odd}).}\tag{2}$$

Here C_d is the M45 child of the larger proposed terminal-zero
family (1,1,1,1,1,d,0). This note proves exactly the one reply
needed for that child. No exact value for C_d or the larger family
is a premise or conclusion.

## 1. Exact fixed inputs

Use the following accepted sources at the fixed commit above:

| Input | Exact source and scope |
|---|---|
| Positive decrement with leading-zero trimming, adjacent merge, final deletion | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2; trailing zeros are retained |
| EE-initial, NN-terminal canonical word of even length is P | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` (Old), Lemma 1 |
| OAE prefix S2=(1,1) preserves P for an EE-initial suffix | Old Lemma 3.1; the S2 application is recorded in `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 1 |
| The four S2-prefix children have replies to W or W^(+2) | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 1, prefix reply lemma; this includes the interface merge |
| Exact zero classification | The fixed accepted 17-state DFA; only its literal transition data are read |

The proof invokes neither I_d=(1^5,d,1)=1 nor an unproved even
interface theorem. The only positive new inputs for (1) are the
two short bare values proved next.

## 2. Two complete four-child bare mex arguments

For a in the fixed set {3,5}, put

$$W_a(d)=(a,d,0),\qquad d\ge3\text{ odd}.$$

There are two positive decrements, two adjacent merges and final
deletion. These five operations have exactly four distinct children;
only M23 and final deletion coincide:

| Operation(s) | Complete child | Zero certificate |
|---|---|---|
| D1 | (a-1,d,0) | Initial EE, terminal NN, even canonical length a+d+2 |
| D2 | (a,d-1,0) | Initial EE, terminal NN, the same even length |
| M12 | (a+d,0) | Initial EE, terminal NN, the same even length |
| M23 or drop | (a,d) | Exact DFA state 2, as shown below |

The domain gives a-1>=2, d-1>=2 and a+d>=6. Thus every
protected-end claim is valid, including a=d=3. There is no leading
trimming in these children. The two length-three decrement children
have different initial coordinates; the two length-two children
have different final coordinates 0 and d>0. These are the only
coincidences throughout the domain.

For the remaining P claim, E^a N ends in state 8 for both fixed
a=3 and a=5. Write d=3+2h with h>=0. From state 8, E^3
reaches state 5, EE fixes state 5, and final N reaches accepting
state 2. This proves (a,d) is P for the whole odd domain, not
merely for finitely many parameters.

All four children are P, so their complete mex is 1:

$$\boxed{G(3,d,0)=G(5,d,0)=1\qquad(d\ge3\text{ odd}).}\tag{3}$$

Every child in both bare tables still begins with EE. Therefore
the hypotheses of the already proved S2 all-P suffix lift hold
for W=(3,d,0) and its initial-increment shift W^(+2)=(5,d,0).
The next section also gives the literal complete S2-prefixed table.

## 3. Complete eight-child proof for R_d

The tuple R_d=(1,1,3,d,0) has four positive decrements, four
adjacent merges and a final deletion: nine operations and eight
distinct children, with only M45=drop duplicated.

| Operation(s) | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,3,d,0) | Decrement its first 1 and trim to (3,d,0)=1 by (3) |
| D2 | (1,0,3,d,0) | Decrement its first 1 and trim both leading zeros to (3,d,0)=1 |
| D3 | (1,1,2,d,0) | P: S2 prefixed to the EE-initial P suffix (2,d,0) |
| D4 | (1,1,3,d-1,0) | P: S2 prefixed to the EE-initial P suffix (3,d-1,0) |
| M12 | (2,3,d,0) | Merge its first 2+3 to (5,d,0)=1 by (3) |
| M23 | (1,4,d,0) | Merge its first 1+4 to (5,d,0)=1 |
| M34 | (1,1,d+3,0) | P: S2 prefixed to the EE-initial P suffix (d+3,0) |
| M45 or drop | (1,1,3,d) | P: S2 prefixed to the EE-initial P suffix (3,d) |

All four suffix zeros are covered by Section 2 at a=3. The four
other rows are exactly the S2 prefix moves, including the interface
merge M23. Each listed reply is one legal move and reaches a proved
value-one position. Hence these four children cannot themselves
have value 1.

Completeness follows directly from the three composition move types:
only coordinate 5 is zero and has no decrement, all four adjacent
pairs are listed, and the final deletion is included. The three
length-five decrement children differ in their zero location or
their third coordinate 2 versus 3. The remaining length-four rows
are distinguished by their leading pair (1,3), (2,3), (1,4),
(1,1), and, for the last two, the final zero versus positive d.
There are no additional collisions at d=3.

The complete option set therefore contains zero and omits one,
proving (1). No assumption of arbitrary OAE positive-value
preservation is involved: the actual prefix replies and all four
suffix zeros are displayed.

## 4. The actual reply and the least parameter

In C_d=(1,1,1,2,d,0), local coordinates 3 and 4 are adjacent
positive values 1 and 2. Their merge is

$$C_d\xrightarrow{M34}(1,1,3,d,0)=R_d.$$

By (1) its target has value 1, establishing (2). At d=3 this
uses only W_3(3), W_5(3) and the same complete R3 table. Every
positive suffix still begins with at least EE, including the
decremented a=3 and d=3 boundary children. There is no call to
a zero parameter or to a theorem whose odd domain starts at 5.

The initially suggested alternate target (2,1,2,d,0), obtained
by merging C_d's first two 1s, is not assigned a value here.
Its terminal-deletion condition was not resolved in that route;
the present proof uses the different explicit M34 reply above.
No unsupported claim about that alternate target is an input.

## 5. Fixed source hashes and verification scope

| Fixed source at afe4b996 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/crim4_family_automaton_check.py, literal data only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The dependency order is fixed P facts and the fixed S2 prefix lemma,
then the two bare four-child mex arguments, then the R_d mex, then
the one-step C_d exclusion. None depends on the longer terminal-zero
target, an I-family equality, or a current even-interface candidate.

Only complete new named one-step tables, literal replies, exact
collision/domain checks and static DFA identities are used. No SG
evaluator, SG recursion, exploratory game tree, parameter sampling
or sweep, old script/test/certificate, or CI execution is used.
Independent review of this frozen support proof is required.

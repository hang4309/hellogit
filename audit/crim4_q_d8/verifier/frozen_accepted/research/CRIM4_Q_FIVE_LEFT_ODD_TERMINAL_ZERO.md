# Q: the five-left odd-spike terminal-zero row has value one

**Status:** independently reviewed for the stated new support lemmas,
odd terminal-zero and even-interface values, and the scoped central
application. The parent X5(6,2)=2 remains unproved. See the
[separate review record](../audit/CRIM4_Q_FIVE_LEFT_EVEN_REVIEW.md).
Review requirements in the preserved author body have been met for
its stated scope; the original frozen hashes and evidence are archived.
**Fixed accepted-source checkpoint:**
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`.

For positive integers t define the local family

$$Z_t=(1,1,1,1,1,t,0).$$

The result proved here is

$$\boxed{G(Z_d)=1\qquad(d\ge3\text{ odd}).}\tag{1}$$

The proof gives all thirteen legal composition operations and their
twelve distinct children. Six children are P. Each of the other six
has an actual single-move SG-1 reply. The only induction decreases
the odd parameter by two from an independently accepted d=1 base.
No value of the even interface X_c(5,1) is assumed.

An immediate consequence is that the earlier sufficient candidate

$$I_d=(1,1,1,1,1,d,1)$$

does not have value 1 on this domain:

$$\boxed{G(I_d)\ne1\qquad(d\ge3\text{ odd}).}\tag{2}$$

Indeed its final 1 can decrease to Z_d. No exact value of I_d or
of the larger parent X_d(6,2) follows from this exclusion alone.
The local Z notation here is the displayed terminal-zero tuple;
it does not refer to earlier differently defined Z families.

## 1. Exact fixed inputs and one new short support

All old inputs below are read at the fixed commit above. Write
**Old** for `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` and
**Four** for `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`.

| Input | Exact source and domain used |
|---|---|
| Positive decrement, adjacent merge and final deletion | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2; leading zeros are trimmed, internal and trailing zeros remain |
| Initial EE, final NN and even canonical length imply P | Old Lemma 1 |
| Conjugation reverses the boundary word and exchanges E/N, preserving G | Old Section 3.2, as used in the accepted short-base notes |
| G(1,1,1,1,d)=1 | Four Part II, the exact row formula for every positive odd d; used only at d>=3 |
| G(2,0,1,1,d,0)=1 | `CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md`, equation (1), its V-star theorem for every odd d>=3 |
| G(3,1,1,d,0)=1 | `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md`, Section 7.2, the complete H_d all-P mex for odd d>=3 |
| G(2,1,1,0,d)=2 | `CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md`, equation (1), odd d>=3 |
| G(2,1,1,1,1,1)=1 | `CRIM4_Q_SIX_LEFT_EVEN_BASE.md`, equation (1), the fixed K base |
| P classification | The accepted 17-state DFA; only its literal transition data and accepting-state consequences are used |
| New G(1,1,3,d,0)=1 | Separate `CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`, equation (1), odd d>=3 |

The last new input is frozen at
`/workspace/scratch/261f044369bd/even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`,
SHA-256
`eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb`.
Its hash was matched and its complete proof read before this note
was frozen. It first proves the two bare values (3,d,0)=(5,d,0)=1
by complete four-child all-P mex arguments, then gives all eight
distinct children after S2. It uses only fixed old P inputs and
the specific S2 prefix replies; it assumes neither (1), (2), nor
any new odd/even interface equality.

The old V-star and H inputs are already accepted at afe4b996.
They were proved without assuming I_d=1. Their earlier use in
failed-certificate analyses does not make their positive support
values conditional. Those old proofs are reused, not repeated here.

## 2. A short terminal-zero support for D5

For odd d>=3 put

$$U^*_d=(2,1,1,0,d,0).$$

We prove

$$\boxed{G(U^*_d)=1\qquad(d\ge3\text{ odd}).}\tag{3}$$

There are four positive decrement operations, five adjacent merges,
and final deletion. These ten operations have exactly eight distinct
outcomes. The only duplicate groups are M34=M45 and M56=drop:

| Operation(s) in U-star | Complete child | Exclusion of value 1 |
|---|---|---|
| D1 | (1,1,1,0,d,0) | P by the exact DFA identity below |
| D2 | (2,0,1,0,d,0) | Protected EE/NN, even length |
| D3 | (2,1,0,0,d,0) | Protected EE/NN, even length |
| D5 | (2,1,1,0,d-1,0) | Protected EE/NN, even length |
| M12 | (3,1,0,d,0) | Protected EE/NN, even length |
| M23 | (2,2,0,d,0) | Protected EE/NN, even length |
| M34 or M45 | (2,1,1,d,0) | Protected EE/NN, even length |
| M56 or delete final 0 | (2,1,1,0,d) | Exactly 2 by the fixed odd-U theorem |

The parent's canonical word has length d+10, which is odd. The
six protected children have length d+9, retain initial EE and
terminal NN, and undergo no trimming. They are P by Old Lemma 1.

For the remaining zero, word(1,1,1,0) reaches DFA state 7. Reading
E^3 reaches state 8, EE fixes state 8, and the final NN goes
8 -> 5 -> 2, an accepting state. This proves that row is P for
every d=3+2h, h>=0.

The four decrement children have six coordinates, distinguished
by initial 1, their zero positions, or the changed central value
d-1>=2. The four shorter classes start 3,1; 2,2; or 2,1,1.
The latter two differ in their final entries (d,0) versus (0,d).
Thus no additional collisions occur, including at d=3.

All eight distinct children avoid 1: seven are exactly zero and
the last is exactly 2. Their complete mex is 1, proving (3).
The only positive external call here is the accepted odd-U value
at the same parameter d>=3. No even-parameter interface is used.

## 3. The actual odd-induction base

The literal parameter-1 position is

$$Z_1=(1,1,1,1,1,1,0).$$

Its canonical word is (EN)^6 N. Reversing and exchanging E/N
gives EEN(EN)^5, the canonical word of

$$K=(2,1,1,1,1,1).$$

The accepted short-base theorem gives G(K)=1. Hence conjugation
gives the exact independent base

$$G(Z_1)=1.\tag{4}$$

This is not the different tuple I1=S7. The accepted S7!=1
certificate remains valid and is consistent with (4). A trailing
zero is retained in Z1; deleting or ignoring it would change the
position and invalidate the base.

## 4. The complete twelve-child Z table

Fix odd d>=3. The tuple Z_d=(1,1,1,1,1,d,0) has six positive
coordinates, six adjacent pairs, and a final deletion. Thus there
are thirteen operation types. Exactly one pair coincides:
merging d with the final zero is the same child as deleting that
zero. The twelve distinct children and all their exclusions are:

| Operation(s) in Z_d | Complete child | Exact zero or actual SG-1 reply |
|---|---|---|
| D1 | (1,1,1,1,d,0), after leading-zero trimming | Delete its final zero to fixed (1^4,d)=1 |
| D2 | (1,0,1,1,1,d,0) | P, final DFA state 2 |
| D3 | (1,1,0,1,1,d,0) | Merge its first two 1s to fixed V-star_d=(2,0,1,1,d,0)=1 |
| D4 | (1,1,1,0,1,d,0) | P, final DFA state 2 |
| D5 | (1,1,1,1,0,d,0) | Merge its first two 1s to U-star_d=(2,1,1,0,d,0)=1 by (3) |
| D6 | (1,1,1,1,1,d-1,0)=Z_(d-1) | Decrement its positive central parameter again to Z_(d-2)=1 by the odd induction hypothesis |
| M12 | (2,1,1,1,d,0) | P, final DFA state 2 |
| M23 | (1,2,1,1,d,0) | Merge its first 1+2 to fixed (3,1,1,d,0)=1 |
| M34 | (1,1,2,1,d,0) | P, final DFA state 2 |
| M45 | (1,1,1,2,d,0) | Merge its third and fourth coordinates 1+2 to new (1,1,3,d,0)=1 |
| M56 | (1,1,1,1,d+1,0) | P, final DFA state 2 |
| M67 or delete final 0 | (1,1,1,1,1,d) | P, final DFA state 14 |

### Completeness, collisions, and all reply indices

There is no decrement at coordinate 7, whose value is zero. All
six positive decrements, all six adjacent pairs, and final deletion
are displayed. The five length-seven children D2--D6 differ in
their zero positions or their positive central decrement. D1 has
length six. Among the length-six rows, D1 has four initial 1s
and final pair (d,0); M12--M45 have a 2 in one of their first
four positions; M56 has final pair (d+1,0); and M67/drop ends
in positive d rather than zero. Therefore the sole duplicate is
M67=drop throughout d>=3, with no new endpoint collision.

Each reply is a single legal operation on its displayed child.
The D1 reply deletes a retained terminal zero. The D3 and D5
replies merge their first two 1s. The M23 reply merges the initial
1+2. The M45 reply uses local positions 3,4, not the parent
indices that originally produced that child.

For D6, the child has central increment d-1>=2, so a second
decrement is legal and reaches the smaller positive odd parameter
d-2. At d=3 that target is exactly the independent Z1 base (4).
No value for Z_(d-1) or any other even Z is asserted or required.

### The six P rows on the full odd domain

Use the accepted DFA from initial state 0 and write d=3+2h with
h>=0. The following states after the minimum E exponent are fixed
by a further EE. Reading the displayed tail gives the listed P
state for the entire domain:

| Child row(s) | Constant prefix before the variable E block | Prefix state | Minimum E exponent | State after that exponent and after further EE | Tail | Final state |
|---|---|---:|---:|---:|---|---:|
| D2 | (1,0,1,1,1) | 5 | 3 | 8 | NN | 2 |
| D4 | (1,1,1,0,1) | 5 | 3 | 8 | NN | 2 |
| M12 | (2,1,1,1) | 5 | 3 | 8 | NN | 2 |
| M34 | (1,1,2,1) | 5 | 3 | 8 | NN | 2 |
| M56 | (1,1,1,1) | 10 | 4 | 2 | NN | 2 |
| M67 or drop | (1,1,1,1,1) | 3 | 3 | 11 | N | 14 |

States 2 and 14 are accepting. The M56 row has exponent d+1,
whose minimum is 4 and whose increment is still two. These exact
fixed-point calculations are unbounded identities, not parameter
samples, and do not assign any positive SG value to rejecting states.

## 5. Odd induction and the immediate interface exclusion

Start from the accepted Z1 value (4). At the next odd d>=3,
assume G(Z_(d-2))=1. Section 4's complete table then contains
six zeros and six children each having an actual option of value
1. None of those six can itself have value 1. Thus zero occurs
and one does not occur in the entire option set. Its mex is 1.
Induction in steps of two proves (1) for every odd d>=3.

Every new or fixed support call other than the explicit Z1 base
is at the same odd d>=3. In particular the least step d=3 uses
only V-star3, U-star3, H3, the new short (1,1,3,3,0), and Z1,
all in their stated domains. No theorem restricted to odd d>=5
has been used at d=3.

For I_d=(1^5,d,1), the last coordinate is a positive 1. Decrementing
it gives the actual edge

$$I_d\longrightarrow Z_d.$$

Equation (1) makes this an SG-1 option, proving (2) on the full
odd d>=3 domain. This is earlier and stronger than a hypothetical
argument through a new even-interface value; that hypothetical
input is absent from this proof.

## 6. Failure records and exact scope

The earlier candidate I_d=1 was a sufficient proposed input to
other conditional reductions. Equation (2) now refutes that input
for every odd d>=3, including d=5. It does not refute the logical
conditional reductions themselves, and it does not determine the
first-merge child or the parent X_d(6,2).

The old Delta=(1,1,0,1,1,d,0) failure certificate is reused in
its correct direction. Its known value-one reply to V-star means
Delta is not 1; that is precisely what is needed for Z's D3 row.
Delta is never treated as a value-one reply from the different
interface child (1,1,0,1,1,d,1).

The alternate M45 reply target (2,1,2,d,0), obtained by merging
the first two 1s, was considered but not assigned a value. Its
terminal-deletion condition was unresolved on that route. The
proof uses the different successful local M34 reply to
(1,1,3,d,0), with its independent complete support proof.

The scope is exactly (1), its new U-star support (3), and the
single-edge interface exclusion (2). No exact even X_c(5,1) value,
no new value of X_c(6,2), and no general Q or staircase equality
is asserted here. A subsequent proof may use (1) only as an
explicitly identified new input after independent review.

## 7. Dependency order and fixed source hashes

The dependency order is fixed accepted inputs; then the local
U-star support and separately frozen M45 support; then the odd
Z induction from the independent fixed base; then I_d!=1.
Neither support assumes Z, I, an even-interface equality, or any
larger parent value. The only self-reference is the strictly smaller
odd Z parameter d-2.

| Fixed source at afe4b996 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md | d560d9f77b4d1a0c531d742d1ad8296e1cff56b77a4e5b2bfbd213d2ae73701f |
| research/CRIM4_Q_SIX_LEFT_EVEN_BASE.md | ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26 |
| research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md | 42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec |
| research/CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md | aed65d89782d07c50251e343d6f2f57c130282fe6004dd6a919576e8afcdce44 |
| research/crim4_family_automaton_check.py, literal transitions only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

Only complete new symbolic one-step lists, explicit replies and
conjugation, exact collision and source-domain checks, and static
DFA identities are used. There is no SG evaluator or recursive SG
calculation, exploratory game tree, parameter sampling or sweep,
old script/test/certificate execution, or CI run. This frozen proof
and its separate new M45 support require independent review before
promotion.

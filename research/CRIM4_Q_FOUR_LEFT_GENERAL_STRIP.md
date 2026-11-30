# Q module: the complete four-left-one positive-even strip

**Status:** proved on the stated domains; independently reviewed.
**Fixed old-input checkpoint:** 51e8d15167099ac50de40762d6ab717c0592960a.
**Audit:** [independent review and fresh verification](../audit/CRIM4_Q_GENERAL_STRIP_REVIEW.md).

Put A=(1,1,1,1), R=(3,1), S=(1,1), C=(1,1,0,0), and
X_d(a,b)=(1^a,d,1^b). Meld denotes canonical-word concatenation.
This note derives, from the exact proof inputs below,

$$
\boxed{G(X_d(4,n))=2\qquad(d\ge5\text{ odd},\ n\ge6\text{ even}).}
\tag{A.X}
$$

The fixed n=2 and n=4 theorems consequently give the same value for
every positive even n, for odd d>=5. The d=3 endpoint of n=2 is
not extended to larger n. General Q and the staircase claim are
not conclusions of this note.

## 1. Exact inputs and external author bindings

Fixed inputs at the stated checkpoint are:

- Old: CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md, especially protected
  EE/NN P words, the odd-spike P theorem, OAE preservation of an
  EE-initial P suffix, and the specified OAE Y_d(t)=1 theorem.
- Four: CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md, I.1's geometric paired
  prefix contractions and its restricted EEE/NNN value-one lift;
  Part II's A-prefixed row value 2 for every positive even parameter.
- S2: CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md and DC:
  CRIM4_Q_DC_PREFIX_X_STRIPS.md. Their S/C B,M,E,W values cover
  even c>=4 and arbitrary nonnegative runs, their J values cover
  odd d>=5, and their X strips cover odd d>=5/even n>=4.
- Closure: CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md gives
  G(A meld F_(c,1)(q))=2 for even c>=4 and q>=0,
  G(A meld F_(d,2)(q))=2 for odd d>=5 and q>=0, and
  G(X_c(4,b))!=2 for even c>=4 and b>=1.
- TwoGap: CRIM4_Q_FOUR_LEFT_TWO_GAPS.md gives
  G(A meld Z_d(p,q))=2 for odd d>=5 and p,q>=0.
- V4: CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md gives
  G(A meld E_c(0))=2 for even c>=4 and G(X_d(4,4))=2 for odd d>=5.
- V2: CRIM4_Q_FOUR_LEFT_BASE_D3.md, combined with its cited old
  base, gives G(X_d(4,2))=2 for all odd d>=3.

The new external R input proves R B=1, R M/E/W=2/2/1 on even
c>=4 with all displayed nonnegative runs, R J=2 on odd d>=5,
and R X=2 on odd d>=5/even n>=4. Its frozen author file is
[the byte-frozen R draft](../audit/crim4_q_general_strip/frozen/r_author.md),
SHA-256 c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb.
It in turn uses the separate L proof, not this A note.

The second new input is precisely

$$
G(C^{(3)}_d)=2,\qquad C^{(3)}_d=(1,1,1,0,d,0,3),
\qquad d\ge5\text{ odd}.
\tag{C3}
$$

Its frozen external author file is
[the byte-frozen C3 draft](../audit/crim4_q_general_strip/frozen/c3_author.md),
SHA-256 17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8.
It uses only the separate L/V replacement and fixed inputs; it does
not use A M/E/J/X established below.

These are new proof dependencies reviewed with the present note;
they are not results already present in the fixed checkpoint.

## 2. Finite A-prefix closure

For any suffix W=(a,rest), the eight prefix operations and their
one-move replies are exactly:

| First operation | Child | One reply target |
|---|---|---|
| Decrement first left 1 and trim | (1,1,1,a,rest) | Decrement first 1 and trim: S meld W |
| Decrement second left 1 | (1,0,1,1,a,rest) | Decrement first 1 and trim both leading zeros: S meld W |
| Decrement third left 1 | (1,1,0,1,a,rest) | Decrement isolated following 1: C meld W |
| Decrement fourth left 1 | (1,1,1,0,a,rest) | Decrement third left 1: C meld W |
| Merge first two left 1s | (2,1,1,a,rest) | Merge first 2 and next 1: R meld W |
| Merge second and third left 1s | (1,2,1,a,rest) | Merge first 1 and 2: R meld W |
| Merge third and fourth left 1s | (1,1,2,a,rest) | Merge 2 with a: S meld W^(+2) |
| Merge fourth left 1 with a | (1,1,1,a+1,rest) | Merge last left 1 with a+1: S meld W^(+2) |

Here W^(+2)=(a+2,rest). Four I.1 supplies geometric legality,
including the interface and surviving reply letter after trimming.
All bare/S/C inputs are fixed, and the new R input is proved
independently of A. The shifts preserve every stated domain.
This is a finite prefix argument, not general positive-value OAE
preservation. The interface is not counted again as a suffix move.

## 3. B and the corrected M base

Write B_c(q)=(c,1^q,0,2), M_c(q)=(c,1^q,0,3).
Throughout this section c>=6 is even and q>=0.

For A meld B_c(q), every prefix child avoids 1 by Section 2 and
the fixed S/C and new R B values. The final-2 decrement reaches
the fixed A F_(c,1)(q)=2. Old Lemma 6.1's complete B suffix
classification makes all other bare suffix children P and EE-initial,
with first increment at least c-1>=5; they remain P after A.
A zero option exists, so G(A meld B_c(q))=1.

For q=0, the complete M suffix-child types are:

| Child, with A retained | Value or one SG-2 reply |
|---|---|
| (c-1,0,3) | Decrement A's fourth left 1 to C^(3)_(c-1)=2 by (C3) |
| (c,0,2) | Value 1 by the B proof |
| (c,3), from either zero-adjacent merge | Delete final 3 to A meld(c)=2 by Four II |
| (c,0), final deletion | P by protected ends and OAE P preservation |

The new C3 parameter c-1 is odd and at least five. All prefix
children avoid 2 using the S/C/R M inputs. Thus the q=0 mex is 2.
The old attempted reply deleting 3 from A meld(c-1,0,3) would
reach A meld(c-1,0), which is known to have value at least 3;
it is not used. No c=4 or c=2 M base is assumed.

For q>=1, induct on q. Prefix moves are handled by Section 2;
final deletion is P and final-3 decrement is B=1. The complete
remaining suffix replies to A meld M_c(q-1) are:

| First suffix move | Single reply |
|---|---|
| Decrement c | Merge c-1 with first run 1 |
| Decrement a run 1 | Merge its new zero with its successor, including the old zero at the run's end |
| Merge c with first run 1 | Decrement new c+1 back to c |
| Merge two run 1s | Decrement their new 2 to 1 |
| Merge away old zero at either edge | In (c,1^q,3), decrement last run 1 |

The run-pair class is absent at q=1; every other listed reply is
still legal. These are all remaining suffix operations. Hence

$$
G(A\diamond M_c(q))=2\quad(c\ge6\text{ even},\ q\ge0).
\tag{3.1}
$$

Consequently G(A meld(c,1^p,3))!=2 for even c>=6 and p>=0.
At p=0 delete final 3 to the fixed even-row value 2; at p>=1
decrement the last run 1 to A meld M_c(p-1)=2.

## 4. NN support and E on the sufficient c>=6 domain

Let W_c(p)=(c,1^p,2,0), with even c>=6 and p>=0.
Every bare suffix deletion except either terminal N leaves initial
EE and final NN at even length and is P. The two exceptional
terminal N deletions coincide at (c,1^p,2), also P: E^c N reaches
state 5, EN fixes 5, and EEN reaches accepting state 2.
Every such suffix starts EE, so each remains P after A.

All eight A-prefix children avoid 1 by Section 2: S/C W=1 are
fixed inputs and R W=1 is the separate new R theorem. A zero
option exists and no child has value 1, proving G(A meld W_c(p))=1.
This argument treats NN, not NNN, and does not assert arbitrary
positive-value prefix preservation.

Let E_c(p)=(c,1^p,2,1). Its p=0 value 2 is fixed for every even
c>=4; retain it as input and extend only c>=6 to arbitrary p.
For p>=1 induct on p. Section 2 excludes every prefix child.
Final deletion gives the P position A meld(c,1^p,2), and final
decrement gives W=1. The complete other suffix operations are:

| First suffix move | Reply or exclusion |
|---|---|
| Decrement c | Merge c-1 with first run 1 to A E_c(p-1)=2 |
| Decrement a run 1 | Merge new zero with successor, including distinguished 2, to A E_c(p-1)=2 |
| Merge c with first run 1 | Decrement new c+1 to A E_c(p-1)=2 |
| Merge two run 1s | Decrement new 2 to 1, reaching A E_c(p-1)=2 |
| Merge last run 1 with distinguished 2 | Decrement new 3 to 2, reaching A E_c(p-1)=2 |
| Decrement distinguished 2 | Even-spike X_c(4,p+2)!=2 by fixed Closure |
| Merge distinguished 2 with final 1 | A meld(c,1^p,3)!=2 by Section 3 |

At p=1 the run-pair class is empty and all recursive targets are
the fixed E_c(0). Thus

$$
G(A\diamond E_c(p))=2\quad(c\ge6\text{ even},\ p\ge0).
\tag{4.1}
$$

The separate fixed E_4(0) remains available; E_4(p>0) is not
claimed and will not be needed.

## 5. J with a different s=0 reply

For odd d>=5 and p,s>=0 put J_d(p,s)=(d,1^p,2,1^s,0,1).
We prove G(A meld J_d(p,s))=2 by induction on p+s.
All eight prefix children avoid 2 by Section 2 and S/C/R J.
Final deletion is an EE-initial protected P suffix, still P after A.
Final decrement is an EEE-initial, NNN-final suffix of odd length,
whose value after A is 1 by the fixed restricted Four I.1 lift.

The complete other suffix operations have these replies, retaining A:

| First suffix move | One SG-2 reply |
|---|---|
| Decrement d, p>0 | Merge first following 1: J_d(p-1,s) |
| Decrement d, p=0 | Merge d-1 with 2: F_(d+1,1)(s) |
| Decrement distinguished 2 | In (d,1^(p+s+1),0,1), decrement last preceding 1: F_(d,2)(p+s) |
| Decrement a 1 in the p-run | Merge new zero with successor, including 2: J_d(p-1,s) |
| Decrement a 1 in the s-run | Merge new zero with successor, including old zero: J_d(p,s-1) |
| Merge two 1s in either run | Decrement new 2 to 1: reduce that run length by one |
| Merge last p-run 1 with 2, p>0 | Decrement new 3 to 2: J_d(p-1,s) |
| Merge 2 with first s-run 1, s>0 | Decrement new 3 to 2: J_d(p,s-1) |
| Merge d with first run 1, p>0 | Decrement new d+1: J_d(p-1,s) |
| Merge d with 2, p=0 | Decrement new d+2: F_(d+1,1)(s) |
| Merge away final zero, s>0 | In (d,1^p,2,1^(s+1)), decrement penultimate tail 1: J_d(p,s-1) |
| Merge away final zero, s=0,p=0 | In (d,2,1), decrement d: fixed E_(d-1)(0) |
| Merge away final zero, s=0,p>0 | In (d,1^p,2,1), merge d with its first following 1: E_(d+1)(p-1) |

Both zero-adjacent merges are included. A run decrement requires
a nonempty run, and an internal run-pair merge requires length
at least two. In the s>0 zero-removal row, s=1 still supplies
the penultimate tail 1. At p=s=0 no J target is needed: the F
and fixed E_(d-1)(0) rows complete the base mex.

All J targets decrease p+s by one. Fixed F targets have even
d+1>=6 or odd d>=5. Crucially the last row uses even d+1>=6,
so (4.1) applies at every p>0; only p=0 invokes d-1, where the
fixed E_(d-1)(0) theorem allows d-1=4. No E_4(p>0) enters.
Thus the complete mex proves the J theorem on the full stated domain.

## 6. Complete X strip by induction from fixed n=4

Induct on even n>=6, simultaneously for all odd d>=5, with fixed
G(X_d(4,4))=2 as base. All eight prefix children avoid 2 by
Section 2, using the fixed S/C and new R strips at the same n.
The final deletion is X_d(4,n-1)=0 by odd outer total; the final
decrement is A meld(d,1^(n-1),0)=1 by Old Theorem 3.

The complete suffix classification is:

| Child, with A retained | Exclusion or one reply |
|---|---|
| (d-1,1^n) | Fixed even-spike exclusion, d-1>=4 |
| (d+1,1^(n-1)) | Fixed even-spike exclusion, d+1>=6 |
| (d,1^(n-1),0) | The exact SG-1 witness |
| (d,1^p,0,1), p=n-2 | Decrement d to fixed F_(d-1,1)(p)=2 |
| (d,1^p,0,1^r), r>=2,p+r=n-1 | Decrement penultimate tail 1 to fixed Z_d(p,r-2)=2 |
| (d,2,1^(n-2)) | Merge d with 2 to X_(d+2)(4,n-2)=2 by the earlier n stage |
| (d,1^p,2,1), p=n-3>=3 | Merge d with first following 1 to E_(d+1)(p-1)=2 by (4.1) |
| (d,1^p,2,1^r), p>=1,r>=2,p+r=n-2 | Decrement penultimate tail 1 to J_d(p,r-2)=2 |
| (d,1^(n-2),2) | Delete final 2 to X_d(4,n-2)=2 by the earlier n stage |
| (d,1^(n-1)), final deletion | The P endpoint |

The two-spike rows partition p=0, r=0, r=1, and p>=1/r>=2.
Because n>=6, the first three classes do not overlap. The zero
rows similarly partition every tail decrement. With the central
decrement and central interface merge, this is every suffix move.

Both X replies strictly decrease n by two; n=6 uses only the
fixed n=4 theorem at d or d+2. The E target has even d+1>=6
and nonnegative p-1=n-4, while every J target is in Section 5's
domain. No same-n A X value is used. All children avoid 2 and
0,1 occur, so the mex is 2, proving (A.X).

In particular X_d(4,6)=2 for all odd d>=5, including the selected
X_5(4,6). At n=6 the two endpoint tail merges use only the fixed
v=4 input, exactly as in the direct central-merge route.

## 7. Consequences and remaining boundary

Combining (A.X) with the fixed n=2 and n=4 theorems gives

$$
G(X_d(4,n))=2\quad(d\ge5\text{ odd},\ n\ge2\text{ even}).
$$

For every even c>=4 and every positive even n, merging the fifth
left 1 with c in X_c(5,n) reaches X_(c+1)(4,n)=2. Hence

$$
\boxed{G(X_c(5,n))\ne2\quad(c\ge4\text{ even},\ n\ge2\text{ even}).}
$$

This includes Q(5,n)!=2 for positive even n; n=2,4 reuse earlier
cases, and the newly proved part is all even n>=6. No exact Q
value follows. General even-even X5 with larger left parameter,
the even-u>=6/v=0 SG-1 witness gap, general Q!=2, exact Q=3 and
the staircase conclusion remain open.

The dependency order is fixed inputs, independent L then R/C3,
A B then M, restricted NN support, E on c>=6, J with its separate
p=0 and p>0 s=0 replies, and finally X induction in n. Neither
new external proof may use any downstream A theorem here.

This author derivation uses complete new symbolic move classes and
well-founded inductions. No SG recursion/evaluator, game-tree
expansion, parameter grid, old certificate/test or CI is run.
Separate independent review and fresh verification are recorded in the audit linked above.

## 8. Fixed source manifest

These old source blobs are fixed at checkpoint
51e8d15167099ac50de40762d6ab717c0592960a. The separate new R and
C3 inputs are bound to their frozen author files in Section 1.

| Source | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md | 123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96 |
| research/CRIM4_Q_DC_PREFIX_X_STRIPS.md | e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf |
| research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md | bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6 |
| research/CRIM4_Q_FOUR_LEFT_BASE_D3.md | d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd |
| research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md | 4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1 |
| research/crim4_family_automaton_check.py, transition constants only | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |

The old automaton script supplies transition constants only; its
parameter-sweep routines are not run or imported.

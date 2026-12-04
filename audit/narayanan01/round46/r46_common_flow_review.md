# ROUND46 independent common-flow proof review

Reviewer: `/root/audit_issues`, independent REVIEWER seat.
Date: 2026-12-04 (UTC+8). Repository read-only; no proof fixes authored here.

## Input binding and strict verdict

| Reviewed input | SHA256 |
| --- | --- |
| `r46_c5_flow_draft.md` | `2774c65bc04bb1eda5bc17a7c59bc394c467417e097614cd6900c8b0ed235eb3` |
| `r46_c7_extension_draft.md` | `099f870f8aa51f137f9cc5c71bb9f53df41ac8452f33cf905e0cd74d0cbb4ee4` |
| Earlier geometry draft, §§4–5 also checked | `44451eeefb06f0b2036f5b881aead5ff109b6b938a942f783d4f0b99e626a206` |

The original R21/R25/R36 definitions and the previously reviewed R45 proof
were read from the actual research branch. Each new draft was hash-checked
before reading. The strict geometry/layer checkpoint has its separate
approved manuscript binding `0121d1f2f59176589f91cd7a0098ad3a816f35b52956aab8bfd44c826486b7eb`.

**PASS:** the roots-9/10 C5 construction and the corrected C7 construction
give simultaneous feasible tables for their full stated layers, and actual
matching cardinality permits their union. This proves the stated auxiliary
union on the exact +5–8,+7–9 carrier for every even q>=2 and every actual
residual cover/tour/direction. No P0/P1 mathematical gap was found in the
reviewed arguments. This is not a proof of the unrestricted permanent
inequality or either old uniform allocation rule.

No other reviewer's verdict or fresh-verifier output was used in this proof
review. The drafter's q=4 table was checked below as a literal hand calculation;
I did not claim or perform a new executed inverse enumeration or q sweep.

## 1. C5 active rows, actual exits and complete row conservation

The C5 table and external-neighbor list are correct. A pool ancestor has
m=3 and retains exactly the four satellite cycles. Its formal T root is
unique because all other T vertices are matched. In particular this is a
classification of actual roots outside M, not merely D containment.

At root 10, both core neighbors are matched, so its actual Q neighbors
are ordinary. Borrowing the extra p gives four pool edges and the fixed
borrow 79 gives four legal repair edges. At root 9, the only possible weak
Q neighbor is 4, and the other Q neighbor is ordinary. With that weak
neighbor, the pool count is twice the number of endpoints of p seen by 4,
hence 0,2 or4. The repair borrow 87 has exactly one legal pattern because
4 sees 7 but not 8, giving two repair directions. This includes the genuine
d=4,a=2 case. No equal-cardinality argument is used for it.

The extra p is disjoint from all of T. Every repair keeps the same root and
replaces one of its D pairs by p, so its matching is not the unique T
deletion matching at that root. It is outside every T pool. Its two target
pairs also exclude every C7 pool. The candidate uses only original legal I
edges and does not drop a matching pair or introduce an artificial column.

The allocation gives each new direction one half at each of 9,10, so active
columns receive new mass one. Every occupied old pool edge is positive and
is withdrawn entirely. An affected old direction therefore loses exactly
d*beta/W, counted once across its actual pool outputs, and gains that same
amount split over its a designated exits. Those edges operate the same Q
and preserve the even-length list, so their raw beta agrees. Complete W
still includes every original I channel. The resulting per-edge caps are
2*beta/W at root 9 and beta/W at root 10, bounded by 2w_R and w_R using
the original K>=1 gate. Nonnegative complete unit rows are preserved.

## 2. One actual receiving block and the full column ledger

At root 9 any selected increase must have borrowed the fixed pair 87;
at root 10 it must have borrowed 79. Each pair occurs in at most one actual
circle of the complete target cover and at most one adjacent block there.
For that block the two old Q orientations are the only actual inverse rows.
The target's retained odd/even data are part of the reconstruction, so no
support label or originating pool supplies additional copies of those rows.

Root 9 misses 8 and root 10 misses 7. Thus the very same receiving circle
has a root-word zero. Its starts j+1 and j-2 are distinct for every even
length at least four and supply four absent direction slots. Consequently
the selected increments are at most 4w_R at root 9 and 2w_R at root 10.
The full identity `1-H=S0+SK+SW`, including every unchanged qualified inverse
and its complete W, gives precisely the draft's nonnegative margins.

These are actual-column budgets. There is no second missing-slot resource
per pool or support. All repairs lie outside all pools, active pools end
with old load zero and new load one, and inactive pools keep their baseline.
Together with complete row conservation this proves the full C5 table for
all actual covers, including C4 receiving circles and small q cases where
some proposed old ancestors simply do not qualify or exist.

## 3. Independent review of the C7 correction

The four C7 supports and their active roots 1,2,3 remain as in R45. Their
actual Q neighbors are ordinary, and active signature counts remain one
at roots 1,3 and at most two at root 2. The only new wholly core extra pair
for a single root-2 signature is 79; any other wholly core available edge
is another genuine closure and makes a double signature. Matching
disjointness permits the new case only with closure B or X.

Borrowing that closure leaves `{01,34,79}`, which is not any C7 deletion
matching; the corresponding root support is A plus 7,9 and is not induced
C7. The target has three pairs, so it is not a C5 pool either. Its selected
borrowed closure is still double zero. The one-common-pair double-signature
target class remains disjoint from the two-common-pair single class, even
when the latter's extra pair is 79. The missing common pair is unique.

Thus the R45 actual-block shift and unique-common-block bounds carry over,
with each row's COMPLETE normalization computed on the changed graph.
The old graph's numerical W values are not reused. The proof still obtains
`Delta<=(2/3)S0` and margin at least `(1/3)S0+SK+SW`.

C5 changes act on m=3 rows and two-pair targets; C7 changes act on m=4 rows
and three-pair targets. All I channels of one row preserve that layer.
New R25 rows partition uniquely by their actual selector. Consequently
combining these feasible tables with untouched other-m original rows
cannot spend any actual row or target column twice.

## 4. Necessary positive withdrawal: the five-C_N family

For even N>=10, q=5N-6, the displayed T source with four ordinary C_Ns
and one mixed C_N is a full legal cover. The qualification/load argument
works for every actual mixed tour on these supports.

At any of the five pool roots, an ordinary-channel inverse has L=N-1,
m=3 and r=2: its sole nonordinary vertex sees its two T-neighbors and both
borrowed ordinary endpoints. The literal degree is 12N-20. With
`A=5N/[2(N-1)]`, complete `K=W=(6N-10)/(5N)>=1`; satellites contribute
zero both to K and actual degree. Each ordinary channel has exactly 2N
qualified directions of normalized weight 1/(12N-20).

The four channels therefore give `H>=4N/(6N-10)>2/3` at every root, and
the entire five-root direct residual is below 5/3<2. This is genuinely
insufficient for two new unit rows under any direct root allocation from
that complete baseline; it does not depend on selecting roots 9,10 first.
The chosen active pools in particular have positive mass to withdraw.

## 5. Actual weak d=4,a=2 family and complete W>K

I checked the full cover and each required edge of the even-q>=4 family
with `M={0-10,8-7,3-o0}` and
`Q=(9,4,5,6,o1,1,2,o2,...,o_(q-1))`.
Its six nonordinary matching degrees are 3,3,2,2,2,2, so r=22 and L=q+5.
The literal release counts in the draft sum to 12q-16: the nine named
categories contribute 32 and the q-4 middle ordinary vertices contribute
12 each. In particular the o1 release has no legal pattern, and the two
weak/weak releases at 4 and5 each have exactly one legal pattern.

This independently yields original `K=(6q-14)/(q+6)>=1` and COMPLETE
`W=(6q-8)/(q+6)>K`. The satellite channels are separately zero. Using the
weaker degree lower bound would incorrectly lose the actual correction 12.
Root 9 has four positive active pool edges and only two selected repair
edges. Each selected edge gains 2/(12q-16); the fixed repair receives both
old orientations and no further selected row, giving exactly
`Delta=1/(3q-4)>0`.

The actual root-word zeros are `{1,2,4,5,q+4}`. Their two shifted invalid
start sets have union `{0,2,3,5,6,q+2,q+5}` for even q>=6. This proves
`S0=7/(q+6)` and the stated positive margin. At q=4 the q+2 start equals
6, so there are six unavailable starts, S0=3/5 and Delta=1/8. The special
case is necessary and correctly included; complete SK and SW remain present.

For q=4 I independently identified the four usable blocks 56,12,14-8,87.
Directly counting their legal attachment patterns gives respectively
`(r,D)=(23,30),(26,30),(21,34),(22,32)`, agreeing with the hand table.
With raw weight 1/20, the first two fail the ORIGINAL K gate despite W>1;
the unchanged qualified 14-8 inverse has W>K and must stay in H. The
resulting hand identities are H=33/272, S0=3/5, SK=1/5, SW=107/1360,
Delta=1/8 and final slack 205/272. This paragraph is analytic hand checking,
not a claim of an executed control or use of the fresh verifier's results.

## 6. Approved finite-row formalization specification and execution limits

The proposed new finite statement is appropriate for the actual C5 rule:
disjoint P,A, positive |A|, |P|<=2|A|, nonnegative full old row f, constant
pool value c>=0, and `0<=lambda<=h<=1` on the actual pool. Define the actual
loss ell and increment ell/|A|. Then

`0<=ell<=|P|hc<=2|A|hc`

derives the cap, while disjointness gives the edgewise formulas and
`|A|*increment=ell` gives complete sum conservation. No conclusion needs to
be assumed. Keep `c>=0` explicit: if P is empty it does not follow merely
from f=c on P, and otherwise the claimed upper bound can fail for c<0.
The root-10 equal-cardinality specialization retains its sharper bound.
Graph legality, qualification and the complete receiving-column ledger
remain external proof obligations, already addressed analytically above.

This report approves the mathematical specification, not an uninspected
implementation or an unrun compiler job. No Lean or CI execution was
performed by this reviewer for this proof review; no graph-order sweep or
additional programmed diagnostic was run. The first strict checkpoint was
approved and published separately before this common-flow continuation.


## 7. Final integration, new boundary witness, and inspected implementation

This is an append-only integration review. The preceding review body is
unchanged (SHA256 before this append:
`cf16b142bf315caa7547622102562b49a0f9512dd3a3ca08959f55d5cf61a934`).
The following inputs were hash-checked before being read in this step:

| Input | Exact SHA256 |
| --- | --- |
| Final `r46_integrated_candidate.md`, §§1–12 | `da1629515705423ace0eaef76663885e6270095cda2e9736e9cc82d39b47acd8` |
| New `r46_c5_next_edge_witness.md` | `9f2d01988970dbcfbfa6f1b8be9d6a429cd1721145ebf5680e4ab56023fe047b` |
| Actual `R46RowRestoration.lean` and identical repo source | `c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283` |

**Final integration PASS.** I read all twelve integrated sections. The
geometry/selector/layer checkpoint, C7 correction, C5 replacement, complete
column ledger, and both analytic positive-withdrawal families retain their
reviewed hypotheses and conclusions. The combined theorem stays on EXACTLY
the +5–8,+7–9 graph, for even q>=2 and all actual residual covers, using all
original-K-qualified R21 rows and all original R25 rows. It does not include
+6–10, arbitrary core graphs, original-K<1 rows, the k=3 layer, or the main
permanent conjecture. No mathematical omission or overextension was found.

### 7.1 Independent check of the +6–10 witness

The new support U=(4,5,6,10,9) has all five required edges and no chord;
T remains induced and T intersects U exactly in {9,10}. At q=2 the listed
residual C8 uses precisely the six core vertices outside U and both ordinary
vertices. Together with U and the four satellites it is a complete original
R25 source. The original selector chooses U among the actual odd supports;
vertex 0 in the even circle is not a competing odd support.

For even q>=6, the displayed old row has m=3, k=5, L=q+5 and covers all
q+31 vertices. Its matching M={08,56,9-10} gives the actual signatures
D^T_7={08,9-10} and D^U_4={56,9-10}. Both roots really lie on Q and have two
ordinary cyclic neighbors, so borrowing the complementary matched pair
gives four legal actual pool outputs at each root. Each output reconstructs
the correct induced support, four retained satellite directions and a legal
residual even circle. These are eight incidences of ONE actual old direction;
the reversed Q is a separate row.

I independently checked the five nonordinary matching degrees 2,2,0,0,1,
so r=25. Literal released-root counts are 12 at 7 and4, zero at o1,o2,3,2,1,
2 at o3, 4 at oq, and 12 at each of the q-4 middle ordinary vertices. At
o1, both weak neighbors only see the same endpoint 9 of pair9-10, so no
opposite-end pattern was incorrectly included. Thus D=12q-18. Each satellite
has r=29 but original positive-part K=0, and separately has literal degree
zero because only its bridge vertex meets the matching. Consequently the
COMPLETE original quantities are

`K=(6q-20)/(q+6)>=1`, `W=(6q-9)/(q+6)`, `beta/W=1/(12q-18)`.

The original gate holds for even q>=6; at q=6 the values are 4/3 and9/4.
The complete W-K gap is 11/(q+6); using 12L-4r would lose the actual degree
correction22. These are analytic identities, not conclusions of a finite
run. The integrated witness keeps the necessary limitation: roots7,4 are
inactive under the current T allocation, and9,10 are matched in this row.
It establishes actual same-layer sharing, not overload, a deficient cut,
nonexistence of another allocation, or a complete classification after+6–10.

### 7.2 Actual Lean statement and execution-claim limits

I now also read the actual new Lean source and the imported unchanged R45
definitions, rather than only approving a proposed public specification.
The theorem has explicit c>=0, disjoint P,A, positive |A|, |P|<=2|A|,
0<=h<=1, bounded nonnegative lambda on P, a nonnegative complete f and f=c
on P. Its definitions and full eight-part conclusion agree with §11.1.
The proof derives the loss bound, increment cap, pointwise update formulas,
nonnegativity and whole finite-sum conservation. No desired final column
inequality or row conservation is smuggled into the hypotheses. The graph
legality, selector and all-cover column arguments remain explicitly outside
this Lean theorem. The original equal-cardinality lemma applies to root10
and the C7 row replacements as stated.

For execution claims only, AFTER the independent mathematical checks, I
read the retained implementer execution.json and stdout/stderr, root's
local_validation/execution.json, build stdout, all three gate stdout files,
and the new exact theorem/axiom stdout. The implementer command and all nine
root validation commands record exit0. The build explicitly names four
modules under Lean4.36.0; the gates account for 23+1+1 exact declarations
with only the listed standard axioms. The preserved warnings are module
migration warnings, not failed execution. Current actual source hashes agree
with the recorded hashes, including Main and the original/R44/R45 modules.
These observations support the local-execution wording of §11; they are not
an independent compiler run by this reviewer and do not claim remote CI.

I also inspected the retained direct fresh q=4 execution status and stdout
only after completing my independent hand derivation above. They record
exit0, 20 formal slots, 8 actual inverse rows, 4 original-qualified rows,
2 affected rows, and the exact ledger already derived in §5. This verifies
that §10.2 accurately reports the retained output; it does not turn the
finite control into an all-q proof or attribute its execution to me.
No additional numerical control, compiler invocation or graph-order sweep
was performed for this integration review. No repository file was edited.

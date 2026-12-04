# R50 independent local-geometry review

Reviewer: `/root/coupling_geometry`, inherited Astra Pro, separate from the
R50 proof/spec drafter. Reviewed baseline is
`75b792cf370599aab8a231ac56c29f1f6371277c`. Input byte hashes are in
`input_hashes.json`. This report reviews the user's prescribed candidate;
it does not implement the R50 Lean file or certify the main conjecture.

## Verdict and scope

**No mathematical P0/P1 was found in the prescribed nine-type coupling
construction.** The fixed-carrier C5 replacement can be assembled from the
original normalized R21 table, with one loss account per old directed row.
The statement must use the original gate K and the complete current W.
The proof below does not assert that an arbitrary graph has suitable exits
or a sufficient missing-slot union.

The only erroneous local control assertion encountered was this reviewer's
initial count of six edges on `{10,0,8,5,6}`. The actual induced graph has
**seven** edges: the cycle `10-0-8-5-6-10` and both chords `06,68`.
The assertion failed before a successful control was reported. Original
script, stdout, stderr and receipt are preserved in `attempt1/`; the
corrected script and actual rerun are separate evidence. Either chord
alone already excludes a pool, so no capacity or legality conclusion
depends on the erroneous count. This is a corrected local evidence error,
not a new defect in R49.

## 1. Fixed identities and new masses

Use the unchanged R49 `+68` graph and its already proved complete support
classification. The eight old types and their literal deletion matchings
remain unchanged. Add

```
V10: root 10, D={56,79}, fixed singleton borrow 56, retained pair 79.
```

Each new V direction allocates `3/8,3/8,1/4` at roots `7,9,10`.
Consequently aggregate new column masses are

| Types | Aggregate h |
|---|---:|
| U9, U10, T9, T10, W6, W8 | 1 |
| V7, V9 | 3/4 |
| V10 | 1/2 |
| All other C5 roots | 0 |

These numbers refer to each **actual** group, not just its support label.
Original R36 reconstructs that group from the singleton, every matching
endpoint and every retained directed cycle. Distinct group pools are
therefore disjoint. A new V direction still has total `3/8+3/8+1/4=1`.

For every actual pool t calculate its complete old normalized load H_t
from all original-K-qualified current I rows. For H_t>0 put

```
lambda_t = max(0,H_t+h_t-1)/H_t,
```

and put lambda_t=0 for H_t=0. Since `0<=H_t<=1` and `0<=h_t<=1`,
`0<=lambda_t<=h_t`. In particular T10 has coefficient at most 1, V10
at most 1/2. At an actual T10 edge H_t>0, so its coefficient is exactly
1. The four V10 coefficients need not be equal and must not be replaced
by an assumed shared H.

The baseline is the **original normalized current I table**, not the
already modified R49 final table. This prevents withdrawing an old edge
twice or spending R49's modifications as new slack.

## 2. All 36 old-row type pairs

Each actual C5 ancestor has exactly three matching pairs. A necessary
condition for two types is that both deletion matchings lie in this one
matching and both roots lie outside it. Distinct intersecting matching
edges are impossible; a root in either deletion matching is impossible.
Those root tests exclude coexistence even on different old odd channels.

| Pair | Literal obstruction or surviving matching |
|---|---|
| U9,U10 | 10 is in D_U9 |
| U9,V7 | 9 is in D_V7 |
| U9,V9 | 45 and 57 intersect at 5 |
| U9,T9 | 6-10 and 0-10 intersect at 10 |
| U9,T10 | 10 is in D_U9 |
| U9,W6 | 6 is in D_U9 |
| U9,W8 | 9 is in D_W8 |
| U9,V10 | 10 is in D_U9 |
| U10,V7 | 10 is in D_V7 |
| U10,V9 | 9 is in D_U10 |
| U10,T9 | 9 is in D_U10 |
| U10,T10 | 49 and 79 intersect at 9 |
| U10,W6 | 6 is in D_U10 |
| U10,W8 | 10 is in D_W8 |
| U10,V10 | 49 and 79 intersect at 9 |
| V7,V9 | 9 is in D_V7 |
| V7,T9 | 9 is in D_V7 |
| V7,T10 | 10 is in D_V7 |
| V7,W6 | 6 is in D_V7 |
| V7,W8 | 7 is in D_W8 |
| V7,V10 | 10 is in D_V7 |
| V9,T9 | 6-10 and 0-10 intersect at 10 |
| V9,T10 | 10 is in D_V9 |
| V9,W6 | 6 is in D_V9 |
| V9,W8 | 9 is in D_W8 |
| V9,V10 | 10 is in D_V9 |
| T9,T10 | 10 is in D_T9 |
| T9,W6 | 9 is in D_W6 |
| T9,W8 | 8 is in D_T9 |
| T9,V10 | 10 is in D_T9 |
| T10,W6 | 10 is in D_W6 |
| T10,W8 | 8 is in D_T10 |
| T10,V10 | M is forced to be {08,56,79}; no obstruction |
| W6,W8 | 8 is in D_W6 |
| W6,V10 | 10 is in D_W6 |
| W8,V10 | 10 is in D_W8 |

The deterministic control checks exactly these 36 pairs, keeping every
full D and all root/edge obstructions. It finds only T10/V10 compatible
with the necessary tests. The following paragraph supplies actual
legality; compatibility alone is not being promoted into an existence
proof.

## 3. Coupled rows: actual legality and one loss account

If an old direction has both types, its matching is exactly
`M={08,56,79}`. Both roots are 10, hence they are on the same actual old
odd circle Q; there are not two channel choices. The complete core
neighborhood of 10 is `{0,6,9}`, and all three vertices are matched.
No satellite vertex is adjacent to 10. Its two cyclic Q-neighbors x,y
must therefore be **distinct ordinary vertices**.

The T10 pool edges borrow 56; the V10 pool edges borrow 08. Their two
matching targets differ, so their actual edge sets P_T and P_V are
disjoint. Ordinary x,y see both endpoints of every matching pair.
There are exactly two legal attachment patterns per pair and two output
directions per pattern, hence

```
|P_T|=|P_V|=|A_79|=4.
```

Here A_79 is the set of actual I edges that instead borrow 79 at the
same root on the same Q, retaining `{08,56}` and all other cycles.
Its target matching differs from both pool matchings; it is disjoint
from their union. Distinct patterns give distinct circle edge sets,
and reversal gives distinct directions, also when Q is a triangle.

Write `c=beta_Q/W_s`, with the **complete** W_s. Since all these edges
operate the same Q, they have this one old edge weight. The one row loss is

```
ell_s = sum_(t in P_T) lambda_t*c + sum_(t in P_V) lambda_t*c.
```

Subtract exactly those actual edge losses and add `ell_s/4` to each
actual edge in A_79. Then

```
0<=ell_s<=4c+2c=6c,
0<=ell_s/4<=3c/2.
```

This is one update of the complete row. Other edges/channels remain
unchanged, nonnegativity holds, and the full unit row stays a unit row.
No equal-cardinality R45 theorem is applied to the eight pool edges and
four exits. R46's factor-two cap alone would be too coarse; the sharpened
`3/2` comes from retaining the two different coefficient bounds.

For an exit creating an actual circle R in the whole physical target,
original R21 gives `beta_Q=w_R=1/[4(|R|-1)Phi(E_t)]`.
Original qualification gives `W_s>=K(s)>=1`, so each old inverse
direction contributes at most `3w_R/2`.

The target is rooted at 10 with matching `{08,56}`. Its reconstructed
support is `{10,0,8,5,6}`. The induced graph has the 5-cycle
`10-0-8-5-6-10` plus chords `06,68`, hence it fails the original induced
support test. It is not an active **or inactive** R25 pool.

## 4. Coupled receiving columns

Every coupled receiver retains exactly `{08,56}`. The selected borrowed
block is therefore uniquely 79 on one actual R. This block occurs at
most once in the physical cover, and it reconstructs at most two old Q
directions. No second copy is introduced by the two active type labels.
Thus its full selected increment is at most `3w_R`.

Root 10 misses vertex 7. If 7 has cyclic index j, the unavailable starts
`j+1,j-2` are distinct for every actual even |R|>=4. Their two inverse
directions give one four-slot resource. Therefore

```
Delta_t<=3w_R<=4w_R<=S0_R<=S0(t).
```

Neither a singleton T10/V10 receiver (which retains 79) nor U10 (which
retains 49) has matching `{08,56}`. No other selected C5 type has root
10. Thus no uncounted selected type can spend this same reserve at this
target. All unchanged I inverses still belong to its complete H_t.

## 5. Single-type T10 and V10

Rows outside the forced coupled case retain the fixed borrows 08 and
56, respectively. For T10 the old weak-neighbor proof gives `d<=a=4`.
Its coefficient bound 1 yields each exit increment at most c.

For V10 remove its D endpoints `{5,6,7,9}` from N_F(10). The only
possible weak neighbor is 0. With two ordinary neighbors, `d=a=4`.
With weak 0 and one ordinary neighbor, 0 sees exactly endpoint 6 of
the fixed borrow 56, so `a=2`, while `d<=4`. Hence `d<=2a` in all
cases, and coefficient bound 1/2 again gives increment at most c.
Positive d always has a>0. Both singleton types therefore have the
same `<=w_R` cap per old inverse direction.

If a single T10 row's extra pair were 56, its matching would be the
coupled M and its neighbors ordinary; it would possess all four V10
pool edges too. Likewise p=08 for V10 forces the coupled case. Thus
these excluded p values cannot silently remain in the single-type rule.

## 6. Single-type T10/V10 meeting one physical column

The receiving matching is `{79,p}`. Root-10 U10 cannot coexist because
its retained 49 conflicts at 9 with 79. A coupled receiver has neither
79 nor this matching form. Consequently only the two actual selected
blocks `08` and `56` can contribute here, each with at most two inverse
directions and cap w_R per direction.

If both blocks occur on the **same** actual R, root 10 misses 8 and 5.
Let Z_8 and Z_5 be their actual four-direction witnesses from R44/R49.
Their true union has cardinality at least four, whether or not they
overlap. The combined cap of both blocks is at most four:

```
Delta_R<=4w_R<=|Z_8 union Z_5| w_R<=S0_R.
```

This argument deliberately does not claim `|Z_8 union Z_5|=8`.
If the blocks occur on **different** actual circles R_1,R_2, each
has increment at most `2w_Ri` and its own actual four-slot witness.
Different physical circles have disjoint direction-slot sets and their
different weights are kept separately:

```
Delta_t<=2w_R1+2w_R2<=S0_R1+S0_R2<=S0(t).
```

One present block uses the same argument with just its own circle.
There is at most one occurrence of each fixed vertex pair in the whole
cover. No paths, columns, or circles are copied by support label.

## 7. Exhaustive new-active-pool check

At root 10 the complete core C5 pool matchings are

```
U10 {49,56}; T10 {08,79}; V10 {56,79}; W10 {68,79}.
```

An ordinary V10 fixed-borrow repair retains `{79,p}`, with p disjoint
from the full origin V support `{5,6,10,9,7}`.

* U10 is impossible because 49 conflicts with retained 79.
* T10 requires p=08 and is exactly the forced coupled matching.
* Its own V10 pool would require p=56, which meets its origin.
* W10 would require p=68, which meets its origin at 6.

The old T10-to-V10 return requires p=56 and is exactly the same
forced coupled matching. It is removed by the common 79 exit rule.
Conversely both fixed-return families are actual there because the
Q-neighbors are ordinary. Thus the two dangerous return descriptions
are precisely the two sides of the coupled rows, not an additional
class of rows left untreated.

The remaining old returns stay real and inactive:

```
U9 -> W9 at p=78;
V7 -> T7 at p=08;
W6 -> U6 at p=45.
```

Their full old H is retained. All other old root-10 repair exclusions
from R49 are unaffected. Root identity excludes different-root pools;
matching size excludes C7 pools. No prescribed repair reaches any
positive-new-mass pool after the coupled rule is applied.

## 8. Other columns, full ledger and C7 layer

U9/V9 still can meet in one physical root-9 column through adjacent
blocks 45/57 around the same missed vertex 5. U9 cap stays w_R;
V9's coefficient drops to 3/4, so its cap is now at most `3w_R/4`.
The total from their at most four directions is at most `7w_R/2`,
bounded by the same single four-slot witness. The weaker R49 `4w_R`
bound remains valid. V7's factor-two bound likewise improves from
`2w_R` to `3w_R/2`. All other old C5 receiving arguments are unchanged.

For every receiving column use the complete current identity

```
1-H_t=S0(t)+SK(t)+SW(t),
```

with all original-K-qualified inverse directions and each complete W.
The combined selected increments above are bounded by S0(t). Receivers
have h_t=0. Active pools receive no repair and finish at

```
H_t - max(0,H_t+h_t-1) + h_t <= 1.
```

Inactive pool receivers use the same H ledger as all other receivers.
There is no additional W-1 normalization reserve to spend.

The underlying graph, all original source covers, all actual I edges,
K/W, and the C7 allocation have not changed from R49. C7 rows have
m=4 and three-pair targets; C5 rows have m=3 and two-pair targets.
Therefore the R49 C7 construction remains disjoint from every new
C5 update, including the coupled row rule. Its h=2/3 withdrawal and
same-circle joint missing-start accounting are retained literally.

## 9. General boundary

The reviewed argument supplies explicit local exits on this carrier.
It establishes neither that arbitrary coupled rows have such exits
nor that arbitrary overlap clusters satisfy a union-cardinality cap.
For a general construction one must combine a row's actual withdrawn
edge set once, keep exit edges legal and deduplicated, and compare the
**whole** selected increment at every actual column with the remaining
`S0+SK+SW`. If an S0-only sufficient test fails, SK/SW may still pay;
otherwise genuine R36 residual paths may be needed. No fixed-rule
failure is a full R36 deficient cut, and no such cut is claimed here.

## Evidence boundary

`check_geometry.py` checks only the 36 prescribed matching/root pairs,
the exact root-10 neighborhood, the three local degree-four edge sets,
and the chorded coupled output support. It does not enumerate graph
orders, expand a source sweep, run maximum flow, check complete W,
or replace the symbolic column proof. Execution times and exit status
are in `execution_receipt.json`; full finite output is
`geometry_checks.json`. This review does not grade a future Lean
implementation and does not assert a formal graph theorem.

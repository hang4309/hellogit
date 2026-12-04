# Independent mathematical review: R55 two ordinary C4s

## Verdict and exact reviewed inputs

**PASS for the simultaneous double-ordinary auxiliary source union**, subject
to the inherited R21/R25/R36 setup and the exact graph and allocations
specified below. No mathematical blocker was found. This is an independent
review, not an author control or a Lean verification.

The following SHA256 values were checked before reading the drafts:

* `short_math/DOUBLE_ORDINARY_SHORT_DRAFT_V1.md`:
  `a6074cf261873e35f27a291491440c71049bd6f122c4379b957a8970ff55c6b7`.
* `long_math/DOUBLE_ORDINARY_LONG_DRAFT_V1.md`:
  `96a6aa2204afff0c265a331ac7a04d22e77e8d8d27aef5237be0dd16b3d7efd2`.

The reviewed theorem adds every original R25 source on the **exact R50+x**
graph whose actual residual cover has two different wholly ordinary C4s and
one actual even circle of length e, for every even e >= 28. It keeps every
original-K-qualified R21 row, the full original W, every actual direction,
and the original R50 allocation on its eight supports plus the R51 uniform
allocation on the additional supports. It does not assert any arbitrary-graph
Narayanan theorem.

## Independent dependency audit

Read directly: HANDOFF section 54.7; R21 sections 2--6; R25 sections 2--3
and the later correction; R36 sections 2--3.2; R50 sections 2--3; R51
sections 1, 8--9 and 14; R54 section 10.3 and the complete section 11 union.
The reviewer did not replace the original K gate by actual W or degree.

The graph was reconstructed from its 21 literal core edges, the ordinary
clique joined to all twelve core vertices, and the four singly bridged C5s.
An independent fixed-core check found exactly the eleven stated induced
odd supports. It recomputed all 38 positive root entries from the original
allocations and each actual deletion matching. The only repeated positive
matching is `{5x,9(10)}`, with roots 4 and 7 of weight 2/5 each. Thus
`sum_v h_D(v) <= 1` holds for every D. External incidence on each support
is at most three, implying Core fact I after deleting an adjacent root.

The independent computation is confined to this fixed twelve-vertex core
and the named e=28 full-cover control. It imports no author enumeration or
original-inverse implementation, and is not an extrapolation in graph order.

## Short rows and actual receiving columns

For an affected row, reconstructing an ordinary C4 pool gives
`Q=(v,a,b)` and `M=D union {p}`, with one core Q vertex, exactly one wholly
ordinary pair p, and all D endpoints core. Direct graph counting gives
`r=2m-4`, `J=0`, `D_I=4(m+4)`, and
`K=W=(m+4)/(3A)>1`. Each actual edge weighs `1/[4(m+4)]`.

Only release v and borrow p can yield an R25 support. An ordinary root or
an ordinary matching endpoint would have induced degree at least four in
the reconstructed support. Both patterns and both directions produce four
distinct actual pool targets. The two reverse Q directions are two rows,
not two source descriptions of one row. The loss sum is taken once per row.

Borrowing the canonically chosen endpoint pair of D gives four legal exits.
The retained ordinary pair p excludes all original R25 pools, irrespective
of the proposed new domain. The physical mixed C4 has one unique wholly
core adjacent block, recovering at most two modified reverse rows. The
other actual ordinary C4 gives inverse rows with two ordinary matching
pairs; none can reach an R25 pool, so that channel has no arriving repair.

The complete short baseline at this column was rederived, including the
second C4: two admitted core-block directions contribute `1/[2(m+4)]`;
two legal mixed-block directions have `K=(8-m)_+/(3A)<1`, with complete
`W=11/(6A)`, and stay rejected; four directions are structurally missing;
all eight directions through the other ordinary C4 pass their original
gate and contribute `2/(m+5)`.

Thus the draft's short table and its exact partial ledger are correct.
All long inverse slots must remain in the complete H/S0/SK/SW ledger;
the draft does this. The two arriving rows add at most `2/[4(m+4)]<=2w4`
against four actual missing slots in the one mixed physical C4. There is
no private full-column capacity for either original C4.

## Long rows and one shared complete-column estimate

For fixed actual borrowed p, the complete D=M\{p} is fixed. Each root has
at most four actual outputs and its withdrawal factor is at most its own
prescribed h_D(v). The exact allocation sum therefore gives at most
`4 c_s` loss for this p, and `ell_s<=4m c_s` for the complete actual row.
This argument does not identify different pool H values or assume a common
withdrawal factor. Repeated descriptions can only reduce the actual edge
set, and each edge determines its borrowed pair.

At least four matching endpoints are core, so the affected long Q has at
most eight core positions. Its ordinary roots with both cyclic neighbors
ordinary number at least `e-25>0`. Every matching pair and both patterns
and orientations give `4m g_s` distinct legal exits. The resulting ordinary
singleton has induced degree at least four on the root plus remaining
matching vertices, excluding every R25 pool. Uniform restoration bounds
the increment of each selected edge by its own original weight divided
by `e-25`.

At a physical long receiver both ordinary C4s contribute their complete
sixteen admitted directions, with combined baseline `4/(3m)<=4/9`.
For every actual long inverse, cross nonedges are between disjoint core
parts of total size at most twelve, so r<=36. The stated lower bound on
K is valid. At e=28 it is below one, and the draft correctly uses it only
to bound admitted directions; rejected directions remain rejected. All
formal inverses are structurally legal because the singleton is ordinary.

Summing the termwise long increment over the complete qualified inverse
set yields the stated bound

    H + Delta <= 4/9 + e(e-24)/[6(e-25)(e-13)] < 1.

The positive numerator `(e-28)(7e-112)+114` establishes this symbolically
for the entire range e>=28. The exact ledger includes both short channels
and every legal long rejection and normalization reserve.

## Union and conservation

New short repairs have a core singleton; new long repairs have an ordinary
singleton. They therefore cannot enter each other's receiving columns.
No repair enters any original R25 pool. At each active pool the new demand
and proportional old withdrawal give `min(1,H+h)`. Every old row receives
exactly its single combined loss back. The two new directions use their
unchanged original unit allocations. The original full row surplus W-1 is
not spent again after normalization.

All old inverses that have no loss are retained in H. The actual produced
length multiset `{4,4,e}` separates the affected rows and their receivers
from the inherited all-long, one-short and four-long-plus-one-short repair
profiles. Earlier empty-pool profiles contribute no old withdrawal. Source
directions already included elsewhere remain single actual rows.

## Independent exact e=28 control

`check_double_ordinary.py` and `double_ordinary_control_results.json` record
the independent reconstruction and exact rational results. Directed cycle
rotation is identified and reversal is kept; each inverse is checked by
actual forward reconstruction, and all actual outgoing targets are
deduplicated before comparing the degree with `4Lm-4r+2J`.

For the literal unbounded family's e=28 member (61 vertices):

* Old short row: `K=W=63/50`, `r=2`, `J=0`, degree 28, `f=1/28`,
  four positive pools and exact total loss 1/7.
* One short receiver: 10 qualified, 2 original-K-rejected and 4 missing
  short directions; 36 qualified and 20 missing long directions.
* Complete ledger:
  `H=42621229253/95257124760`, `S0=7/25`, `SK=9/100`,
  `SW=86953796729/476285623800`, and their sum is exactly one.
* Exactly two modified short rows arrive, with total increment 1/14 and
  final load `49425309593/95257124760 < 1`.
* A literal long receiver has all 16 short and all 56 long directions
  qualified; its short baseline is exactly 4/9. Its complete original
  `H=7036118836/10553907375`.
* The independent pool-allocation upper bound, applied separately to every
  arriving long inverse and summed once, gives final load at most
  `183699901439/274401591750 < 1`. This last value is an upper bound using
  rho<=h, not a claim to have computed every exact pool rho.

There are no severity-1 or severity-2 findings. These controls corroborate
the analytic proof; the review's unbounded conclusion relies on the stated
geometric arguments and symbolic inequalities, not the single finite member.

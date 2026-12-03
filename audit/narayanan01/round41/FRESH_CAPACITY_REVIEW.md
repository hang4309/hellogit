# ROUND41 fresh independent capacity review

Reviewer: `round41_fresh_capacity`, with no author role.
Completed: 2026-12-03 UTC (2026-12-04 UTC+8).
Assigned starting research commit: `3cbca09c21ce742ef0540a15e6acd5af7a3f8cb2`.

## Decision and severity

**PASS for the stated analytic simultaneous source-union theorems.**
The SAME global-port graph admits the common table for ALL original-K-qualified
ROUND21 rows and ALL ROUND25 rows, including arbitrary mixed/split covers
and the previously covered pure rows once. The separate two-interface-per-block
graphs with r=6 and r=7 also satisfy their all-group theorem. These are
auxiliary source-union statements, not permanent/Hamilton inequality proofs.

| Severity | Open findings | Required correction |
| --- | --- | --- |
| P0 | None | None |
| P1 | None | None |
| P2 | None in the accepted v2 text | None |

The v2 correction replacing the r=6 assertion of "more" invisible channels
by "at least one actual circle in the joined region" is valid. One invisible
actual circle is exactly what the estimate requires. The observed v1-to-v2
diff contains that correction and the added author diagnostic subsection
6.1; it does not change a theorem or capacity formula.

## Frozen input gate and independence

The requested snapshots were hashed before reading:

| Input | SHA-256 |
| --- | --- |
| `GLOBAL_STRUCTURE.md` | `860e02b6ecba736140c9992e8dee9f596968ed682bbd2a046719cb2da3f5045e` |
| `INTERFACE67.md` | `036351baa3f2a3ba3d32aa9ca93bb2dd756872a8254b3e319503fb4a4e263650` |
| Accepted manuscript v2 | `eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216` |
| Frozen manuscript v1 | `d44b884f21b79132f3ca45e839f7beb6f28476ff7b3da259c04a4575e0b67fa7` |

The original ROUND21 source/operation/inverse definitions, ROUND25 source
and selector definitions, ROUND36 common-table/deduplication rules, and
ROUND40 graph/interface definitions were read directly. Their hashes are
recorded in `FRESH_CAPACITY_EXECUTION.md`.

`FRESH_CAPACITY_CHECKS.py` was written independently and imports only Python
standard-library modules. It imports no author code, earlier diagnostic
helpers, or other fresh code. Only the requested `FRESH_CAPACITY_*` files
were written. The manuscript, git metadata, issues, external services, and
protected build files were not modified.

## Independent analytic reconstruction

### 1. Actual graph, source spectrum, and selector

The global graph agrees with ROUND40: seven q-cliques, seven ordinary ports
per clique, U=C7, each ordinary core vertex complete to U, each mark adjacent
only to its designated U vertex, and four singly bridged C5 satellites.
Marks are simplicial. After excluding them, ports are universal in the
nonsatellite part. The remaining core pieces are cliques complete to U.
These facts exclude all further induced odd supports of length at least
five. The interface graphs satisfy the same classification through their
chordal core and unchanged U/mark/satellite edges.

Every ROUND25 cover therefore uses exactly U and the four satellites. The
original order selects U. Its even family is an arbitrary actual cover of
all 7q core vertices: no pure cycle, minimum-port-count, or fixed-cycle-number
hypothesis has been introduced. Distinct pools are disjoint by reconstruction
from singleton, all matching endpoints, and retained actual directed cycles.
Reversal remains separate. A repair target has exactly four retained odd
cycles, so every ROUND21 predecessor has k=5 and is captured by choosing its
actual newly created even cycle and actual adjacent borrowed block.

### 2. Original qualification and complete normalized baseline

A pool ancestor has matching D_v plus a unique core pair p, so m=4. Its
unique operated odd cycle C contains exactly one U vertex v. Each satellite
has at most one F edge to eight matching vertices. Hence its missing-cross
count is at least 39, exceeding L_i m=20: its ORIGINAL positive-part K term
is zero, and it has no actual I operation, which needs two cross edges.
Thus K=(4-r_C/L)_+/Phi is the original gate, without substitution by degree
or an aggregate positive part.

Every finite even cycle contributes more than 1/2 to Phi. Consequently e>=8
implies Phi>4 and excludes every qualified pool ancestor. Also v misses four
endpoints of D_v, so qualification gives Phi<=4-4/L<4. Each complete old row
is normalized once by W>=K>=1. At a fixed actual target/channel R, every
baseline incoming weight is at most w_R=1/[4(|R|-1)Phi], its formal budget
is 2|R|w_R, and these budgets sum to one over ALL actual channels. There is
no additional W-1 resource after normalization.

### 3. Four legal exits, including both old-triangle cases

Choosing a mark first ensures that its two cyclic neighbors are ordinary,
except possibly v, since distinct marks are nonadjacent. If no mark exists,
choosing an ordinary nonport has the same property. With two ordinary
neighbors, a fixed D_v pair supplies both patterns and both actual directions.
If one neighbor is v, its two U-neighbors lie in different D_v pairs, each
giving one legal pattern and two directions. Different pair choices leave
different actual matchings. At a fixed pair, both patterns and directions
are distinct actual tours even when the resulting cycle is C4.

When C consists of v and ports only, D_v has a unique pair with both
endpoints nonadjacent to v. Releasing v and borrowing that pair supplies
four legal outputs even for C3 with just two ports. This branch needs no
extra port stock. Its recovered seven-vertex support contains p, so cannot
be U. The nonport-root branch likewise has a recovered support other than
U or a satellite. Every chosen exit is outside EVERY R25 pool.

### 4. Shared multiplicity across all roots and groups

A nonport-root repair target has four U matching vertices and three U
vertices in its unique created R_*. Any source whose flow may be increased
here must recover six U matching endpoints. Therefore its inverse borrowed
block is U-U and lies in R_*. Three C7 vertices span at most two edges,
and each block reconstructs at most two old directions. Hence there are
at most FOUR possible increased directions in the ENTIRE actual column.
This already includes different old U roots and different originating groups;
no extra root/group/cycle factor is allowed.

At a port-only repair target, R_* contains exactly two adjacent U vertices.
Recovering six U matching endpoints requires borrowing this unique block,
so the global bound is TWO directions. These target roots lie in U, whereas
the first branch has nonport core roots. Thus the two repair branches cannot
spend the same outside column.

### 5. Root words, C4, and the total 7q count

For the zero-position set Z_R of a root word, inverse block starts are
forbidden exactly at (Z_R+1) union (Z_R-2). This contains the injective
translate Z_R+1. Therefore at least |Z_R| actual blocks and twice as many
old-direction slots are absent. The identity holds at C4; it is about
indexed actual adjacent blocks, not shortest cyclic distance.

For a nonport root in N_i, every foreign nonport is a nonneighbor. The
even skeleton has 7q-3 core vertices plus three U vertices, hence 7q total.
Only p's two endpoints can remove foreign nonports from it. Thus at least
6q-44 zero positions remain in the global graph, and summing every actual
channel's deficit gives

    1-H_t >= (6q-44)/[2(7q-1)Phi].

All four possible increases cost at most

    4h w_R* = h/[(|R_*|-1)Phi] <= 2/(21Phi).

The channel SUM is essential. The independent nonport C3 control below has
an all-one created C4; the forced-zero reserve lies in its retained mixed
C192. A missing-block assertion restricted to R_* would be inadequate.

For the port-only branch, the even skeleton instead has 7q-2 core vertices
and two U vertices, again 7q total. Its created root word has two adjacent
zeros and every other entry one. The forbidden-block count is exactly three
at C4 and four at even length at least six. At least 6w_R* is unused in
that exact column, whereas the two possible increments cost only (4/7)w_R*.
All other channels retain their FULL original-qualified baseline.

### 6. One common flow and deduplication

For H_t<=1 and h=2/7, delta_t=(H_t+h-1)_+ and lambda_t=delta_t/H_t
(zero at H_t=0) obey 0<=lambda_t<=h. An incident row can release only its
unique U vertex v and borrow only its unique non-U pair p to reach a pool.
Its at-most-four pool outputs across ALL groups have the same beta. The
combined loss, counted once, is at most 4h beta/W. Splitting it over four
chosen exits gives at most h beta per edge, the independently proved shared
column cap.

Old rows retain mass one. Each new actual direction sends 1/7 to seven
columns and has mass one. Each pool ends at H_t-delta_t+h<=1. Each outside
column keeps all baseline competitors and fits every possible increase
together. No group receives a private copy of row loss or column slack.

The previous pure allocation is replaced by this one table; its actual
pure rows appear once among all R25 rows. R21 and R25 themselves are
disjoint by positive versus zero old matching count. Prior pure increments
and additional unspecified same-spectrum traffic are not frozen on top.

### 7. Interface cases and exact thresholds

For r=6, the component not containing the released core root retains at
least one actual even cycle. The root has no neighbor there, so that cycle's
entire budget is unused and exceeds 1/(2Phi). The global four-direction
count also applies to a released port root. Consequently

    final load <= 1-1/(2Phi)+2/(21Phi)
               = 1-17/(42Phi) < 151/168.

This needs one invisible actual cycle whether the root is in the joined
region or the separate original block.

For r=7, two ports per original block give foreign-nonneighbor stock
6(q-2)-2=6q-14. The same-root port-only branch is unchanged. The global
and r=7 margins satisfy the exact boundary identities

    (49q-460)/[21(7q-1)] - 304/1365
        = 151(q-28)/[195(7q-1)],
    (49q-145)/[21(7q-1)] - 409/1365
        = 46(q-28)/[195(7q-1)].

These are nonnegative for all q>=28. Dividing by Phi<4 yields the stated
strict bounds 1289/1365 and 5051/5460. These are algebraic all-q arguments,
not extrapolations from finite arithmetic checks.

## Executed finite checks and exact scope

One independent script execution completed with exit 0 and status PASS.
It checked 349,520 binary cyclic words of even lengths 4 through 18, the
forbidden-block shifts, adjacent-zero C4 exception, exact arithmetic, and
five named q=28 actual covers. It constructs F directly, tests actual edges
and distinct outputs, reconstructs all inverse slots at each named target,
applies the original positive-part K gate, computes complete W, and includes
every qualified normalized incoming channel.

Channel entries below are `length: usable/qualified/zero positions/invalid
blocks`. Every fixture has four legal exits. The last column includes a
maximal h*w allowance for every POTENTIAL marked direction.

| Graph and fixture | Original K=W | Actual channels | Potential marked directions | Baseline plus maximal marked cap |
| --- | --- | --- | ---: | ---: |
| Global, nonport C3 | 764/335 | 4: 8/8/0/0; 192: 116/116/126/134 | 4 | <0.431 |
| Global, port-only C3 | 764/335 | 4: 2/2/2/3; 192: 360/360/6/12 | 2 | <0.247 |
| Global, one mixed C196 at pool | 370/49 | 196: 116/116/128/138 | 2 | <0.043 |
| r=6, port-only C3 with core-root repair | 5868/3715 | 4: 8/4/0/0; 164: 328/328/0/0; 28: 0/0/28/28 | 4 | <0.347 |
| r=7, port-only C3 | 764/335 | 4: 2/2/2/3; 192: 360/360/6/12 | 2 | <0.260 |

The log has exact fractions and complete actual target/old-source identities.
Decimals here are upward-rounded presentation bounds. In total 650 old-row
profiles were computed across the five fixture caches; reversal shares a profile calculation but
retains two actual inverse identities and incoming weights.

**Potential marked directions are not positive actual increments.** This
script does not calculate pool withdrawals for these C3 controls. A
zero-withdrawal C3 control must not be reported as a positive-increment
example. Its role is testing the possible multiplicity and shared maximal
cap with all current competitors present. Positive actual withdrawals in
the separate q=36 cases belong to their separately recorded evidence; this
review does not import that code or reproduce those exact fractions.

The word enumeration is a bounded transcription check. The five actual
covers are named fixtures at one graph order, not graph-order enumeration
or an infinite proof. The all-cover decision rests on the analytic argument.
No Lean, Lake, CI, or main-conjecture proof is claimed.

## Scope boundary

The accepted opening, theorem statements, and section 9 explicitly restrict
the result to the auxiliary union. They do not claim that these rows exhaust
the negative layer or that failure of a sufficient zero-slot bound is a
deficient unrestricted Hall cut. Changing the selector, marked-block count,
or nonneighbor stock requires a new shared-capacity argument. No correction
to that scope boundary is required.

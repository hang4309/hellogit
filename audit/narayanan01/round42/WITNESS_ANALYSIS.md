# ROUND42 author witness: actual zero-slot shortage on a dense ordinary core

Date: 2026-12-04 (UTC+8). Starting research HEAD:
0d10ff732e4351c090033745587fd3d29cb30382.

This is an AUTHOR derivation and named actual-graph transcription check,
not an independent verification. The arbitrary-n symmetric 0/1 Narayanan
inequality remains open. The witness is a failure of the structural-zero
certificate at one chosen legal repair column; it is not a Hall failure.

## 1. Graph, cover and the changed ordinary edges

Start with the ROUND41 graph: U=C7, seven blocks B_i=K_q, seven ports P_i
per block, one mark y_i per block, and four single-bridge C5 satellites.
Keep every mark's neighborhood unchanged. Add EVERY edge between
ordinary nonport vertices in different blocks. The whole unmarked
ordinary core is now a clique. This adds exactly

    21 (q-8)^2

actual ordinary-nonport cross-block edges. The original ports are not
expanded or relabelled. Marks still have clique neighborhoods, and the
ordinary core is a clique complete to U. Consequently no new induced odd
support of length at least five appears: the original selector remains U.

For the named execution, q=128, n=923. There are 302400 added cross edges.
Choose the six ordinary nonports with labels 15,...,20 in B_0 as a fixed
support A. The actual even cover has lengths

    6, 38, 38, 38, 38, 738.

The C6 is the increasing tour on A. To construct the giant tour, start
with seven headers

    (B_i[1], y_i, B_i[2], B_i[14]), i=0,...,6,

so each mark has real port neighbors. Four C38s use the first 152
remaining ordinary vertices, in increasing groups of 38. Append all
remaining ordinary vertices to the headers, and close the giant tour.
All actual tours and matchings are saved in WITNESS_results.json.

In this named cover, the giant tour has the six foreign root-word zeros
at cyclic spacings four. It uses genuine new ordinary cross edges; for
example the transition 789 -> 173 joins ordinary nonports in different
original blocks. The note does not claim all four C38 supports are mixed.

## 2. Actual whole-group competition

For the symbolic family let J=7q-158. Then

    Phi = 3/5 + 4(19/37) + J/[2(J-1)]
        = 1167/370 + 1/[2(J-1)].

For every even q>=128, Phi lies strictly between 3 and 16/5. The C6 and
four mark-free C38 channels have all their pool inverses qualified. For
a mark-free actual circle of length l, the old inverse has L=l-1,
r=4 and complete degree D=16L-16. Thus their combined full normalized
pool load is exactly

    12/64 + 4(76/576) = 103/144.

The giant J has at most 24 structurally absent actual directions from
the six marks not adjacent to the pool root. Excluding at most 28 more
directions whose borrowed block meets any mark leaves at least 2J-52
actual directions with r<=54. This last bound is 4 missing edges from
the U root, at most 36 from the seven marks to D_v, and at most 14 from
the marks to the ordinary borrowed pair. Their original K is

    K >= (4-54/(J-1))/Phi >= 1

for the stated range. Satellites have zero original positive-part K
and zero actual I degree. Since the complete operated degree is at most
16(J-1), each such normalized incoming edge is at least 1/[16(J-1)].
At every actual pool root, for every tour on these supports,

    H_t >= 103/144 + (2J-52)/[16(J-1)]
        = 121/144 - 25/[8(J-1)] >= 4/5.

The last inequality already follows from J>=79. In particular the
ENTIRE seven-column group's direct residual is at most 7/5<2.
The proof does not infer whole-group failure from one overloaded column.

For the named q128 cover, the exact whole-group direct residual is

    9455847169061820952690463 / 8460119348104526103566880
    = 1.1176966636032606... < 2.

The seven loads are listed individually in the recorded output. They
are not all identical, and no symmetry equality is assumed.

## 3. One real ordinary-nonport repair with insufficient exact zero slots

In the root-v=0 pool, borrow p={15,16} from C6. The actual old circle is

    C=(0,17,18,19,20),

with matching D_0 plus p. Its exact parameters are

    L=5, r=4, D=64, K=W=16/(5 Phi)>1, f_st=1/64.

In the named run K=W=109076/107533. This old row has legal same-root
type-0 exits as well. No claim is made that changing root is its only
possible successful strategy.

For the tested repair choose the least ordinary interior vertex not
adjacent to v in C, namely z=18, and borrow the least pair {1,2} in D_0.
Both connection patterns and both output directions give four actual
legal pool-external targets. One recorded target has

    root z=18,
    R_*=(0,17,1,2,19,20),
    matching ((3,4),(5,6),(15,16)).

Its retained four C38s and giant tour are unchanged. The inserted {1,2}
is the UNIQUE actual adjacent U-U block in R_*. Therefore only its two
actual inverse directions can be increased at this target, even after
all originating pools are considered. No R41 four-direction hypothesis
is being used without reconstruction.

Each marked old direction has four pool outputs. Under minimum-overload
proportional withdrawal, lambda_t=(H_t+2/7-1)_+/H_t>=3/28 by H_t>=4/5.
Its total row loss is the sum over those four pools ONCE, then divided
over its four designated exits. Thus both actual marked directions
contribute positive flow, and their combined true increase obeys

    Delta_t >= 2(3/28)/64 = 3/896.

The root z sees every ordinary core vertex and every U vertex. It misses
exactly the other six marks. Before adding the ordinary cross edges this
same nonport would miss 6(q-7) foreign core vertices in the actual even
skeleton; afterwards it misses only six. In the named execution the
zero count drops from 726 to 6.

For each actual directed circle R, the exact usable-block count is

    b_R = sum_j epsilon_(j-1) epsilon_(j+2).

All circles except the giant one have all-one root words. The giant has
at most twelve invalid blocks from the six zeros, so the EXACT structural
slot deficit S0 obeys

    S0 = sum_R 2(|R|-b_R) w_R
       <= 24 w_J = 6/[(J-1)Phi] < 2/(J-1) < 3/896 <= Delta_t

for every even q>=128. This is an actual weighted-block shortage, not
merely failure of ROUND41's coarse 6q-44 estimate.

In the named tour there are exactly twelve invalid giant blocks, giving

    S0 = 555/215066 = 0.0025806031636799866...,
    Delta_t = 1217288088273563070509/259699972852269376470688
            = 0.004687286159117232... .

The exact deficit is strictly below the sum of the two TRUE increments.

## 4. Two separate genuine capacity certificates

Both certificates below concern the same actual column with every other
qualified baseline retained. They are alternatives; no resource is spent
twice.

### 4.1 Original K excludes ten structurally usable C6 slots

The new C6 has three U vertices. Its target matching has four U vertices
and two ordinary vertices. A non-U-U adjacent borrowed block has k=0 or
k=1 U vertices. Its inverse old C5 has 3-k U vertices and 4+k matching
U vertices. Every U vertex has at most two neighbors within U, so

    r >= (3-k)(2+k) = 6.

The original K of such an inverse is at most (14/5)/Phi<1. The actual
U-U block, in contrast, recovers precisely the two original directions
with r=4 and D=64. Hence all twelve C6 slots are structurally usable,
but ten are originally ineligible. They supply 10 w_* of real current
column deficit. Assign a different ineligible direction slot to each
marked direction. Each has capacity w_*, whereas its increase is at most
(2/7)w_*/W. This is a valid slot injection.

In the named run the exact C6 r counts are

    r=4: two directions;
    r=6: two directions;
    r=8: six directions;
    r=10: two directions.

Only the first two qualify. Their baseline totals 1/32. The ten-slot
K-exclusion deficit is 136345/860264. This is absent from S0 by definition.

### 4.2 Twenty-two already occupied C38 slots pay every marked increment

Alternatively choose one actual retained mark-free C38, and eleven of
its distinct adjacent blocks. Its inverse old circle has only ordinary
vertices, and every matching endpoint is ordinary or in U. In the dense
graph all required cross edges are present. Each of its 76 actual
directions has r=0, K=W=4/Phi>1 and normalized incoming weight 1/592.
Its actual per-slot normalization deficit is

    d = 1/(148 Phi) - 1/592
      > 1/2368,

because Phi<16/5. Assign the first reconstructed old direction of each
of the eleven blocks to the first marked source direction, and the
second to the other. All 22 donor identities are distinct.

For a marked direction the complete withdrawal sum gives the upper bound

    Delta_e <= (2/7)/64 = 1/224.

The assigned eleven occupied slots pay it with strict margin:

    11d - Delta_e > 11/2368 - 1/224 = 3/16576 > 0.

This is a genuine positive-flow normalization reserve in the current
column, not W-1 reused as a row allowance. In the q128 execution

    d=7203/15914884,
    22d=79233/7957442 > Delta_t.

Each C38's complete baseline is 19/148, and all four channels are kept.

## 5. Complete actual-column ledger from the named execution

| Actual circle | b_R | Usable directions | Original-qualified directions | Full normalized baseline |
| --- | ---: | ---: | ---: | --- |
| Modified C6 | 6 | 12 | 2 | 1/32 |
| Giant C738 | 726 | 1452 | 1444 | 14963372363893/119823412661680 |
| Each of four C38s | 38 | 76 | 76 | 19/148 |

All six actual inverse channels carry positive qualified old flow. The
complete ledger is

    H_t = 5937670877852057/8866932536964320,
    S0 = 555/215066,
    original-K exclusion deficit = 137085/860264,
    normalization deficit = 160591289356592152479/953487856497384222560.

The last three deficits sum exactly to 1-H_t. After BOTH marked rows'
true all-pool withdrawals have been restored at this target,

    H_t + Delta_t
      = 6065650691955709498067841978054055641
        /8995086480986476302676862041496022860
      = 0.6743293357742681... < 1.

Every number comes from the complete original-K-qualified inverse
inventory. The code also retains unqualified identities in its channel
histograms; formal usability never substitutes for qualification.

## 6. Placement inside one global table and exact limits

The diagnostic's deterministic special rule recognizes the fixed actual
C6 support A and the retained lengths 38,38,38,38,J with the seven marks
all on J. It applies to every actual direction and tour in that selected
subdomain, not just the displayed v=0 source. Its repair roots are ordinary
nonports. For other pool-incident rows, the hybrid rule uses root v and
the type-0 U pair if v's two old neighbors are ordinary; otherwise it
releases the unique adjacent mark y_v. The three root classes are disjoint.

The dense-family author proof establishes the all-group hybrid table.
The special branch above can replace its ordinary-neighbor branch on
this entire C6 subdomain using either certificate in section 4. At a
special target only the unique U-U block reconstructs potential increased
sources; no separate originating-group multiplier is permitted. All pool
withdrawals and all row restorations use the same current table.

The named computation verifies one actual graph and cover, including its
entire seven-column pool, all full inverse baselines at the chosen repair,
and all four withdrawal targets of each marked source. It does not
enumerate all covers or prove the all-q claim by testing. The analytic
arguments above and the separate dense-family proof supply those claims.

This work does not show that an original-R41 zero-slot strategy is the
only option, that every repair route needs normalization, or that the
unrestricted Hall network has a bad cut. The old C5 even has valid
same-root type-0 alternatives. The main conjecture remains open.

## 7. Actual execution record and artifact provenance

WITNESS_diagnostic.py adapts the operation, inverse, canonicalization,
original-K and full-W helpers from the frozen ROUND41 author diagnostic.
It is explicitly an author transcription check, not independent code.

There were two executions of the unchanged script at q=128. The first
returned exit code 0 and the result hash through the tool. The second
was a captured reproduction: exit code 0, empty stderr, 16.062090725998132
seconds. Its result bytes matched the first run exactly. No other graph
order was executed. The 19420 full old-row profiles come only from the
named pool, repair and withdrawal columns.

WITNESS_execution.json records the real command, runtime path, timestamps,
exit status, script/result/stdout/stderr hashes and the reproduction match.
WITNESS_stdout.txt and WITNESS_stderr.txt preserve the captured streams.
WITNESS_certificate.json is a read-only exact-arithmetic extraction from
those results, not another graph execution.

No Lean, Lake, CI, git write, issue write or external contact was performed
by this author. No main, CRIM, Draft PR5, historical source, or HANDOFF file
was changed. Only WITNESS-prefixed ROUND42 artifacts were written.

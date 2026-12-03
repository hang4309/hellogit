# ROUND36 fresh verification

## Verdict and reviewed versions

**P0: none found. P1: none found. P2: two scope clarifications and one notation clarification raised and resolved.**

The reviewed mathematical claims are supported within their stated domains:
the exact residual criterion; the cone partial repair for every m >= 4 and
the stated m = 3 cases; the theta family and its actual intermediate-pool
relay; the 37-vertex fixed-cap failure and full eight-row repair; and the
V-H identity. This is an independent proof review with finite diagnostics,
not a formal proof certificate and not a proof of the arbitrary-n conjecture.

The verifier had no drafting history. Before reading the manuscript, it
recomputed the supplied SHA256 and obtained

`cf2e6dd89a93a8b32d28c54d20ff1d348e971c6ba5b0a053bb255a0e9c122f3b`.

All mathematical diagnostics below ran against that version. It is preserved
byte-for-byte as `FRESH_REVIEWED_DRAFT.md`; that snapshot was reconstructed
from the scope-clarified file by reversing only the two reported wording edits, then
accepted only after its hash exactly matched the original supplied hash.

The drafter subsequently clarified §§3.2 and 4 without changing the graph
constructions, identities, inequalities, or proposed flows. The verifier
checked the new hash **before** reading those changed paragraphs:

`fda0633b20d9428fb974961185358dd717c5ac21cb96f3d39e758201854bde55`.

Those paragraphs resolve both scope findings. A final notation clarification
made the allowed-edge index in §3.1 explicit. Its hash was also checked before
that one formula was read:

`fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a`.

The analytical conclusions below apply to this final version. Mathematical
diagnostics were not rerun merely for these wording changes; the final hash
gate alone was run and exited zero.

### Explicit findings

| Severity | Finding | Disposition |
| --- | --- | --- |
| P0 | No false mathematical claim or counterexample found in the stated domains. | None outstanding. |
| P1 | No scoped-around bypass of the claimed construction found. | None outstanding. |
| P2 | Original §3.2 used the generic current baseline b in the expression b + c, although the missing-slot proof requires original ROUND21 baseline domination and resources not already spent. The exact residual network itself remained valid. | Final §3.2 now uses the original edge cap beta, requires f <= beta and unspent resources, and requires prior claims to be subtracted for a modified table. Resolved. |
| P2 | The explicit cone flow h_m(1-H_t) assumes the same-spectrum table consists of the normalized selected I rows. It cannot be used unchanged with arbitrary positive frozen same-spectrum traffic. This did not refute the selected-union theorem. | The final §4 introduction now states that table and excludes additional frozen same-spectrum load. Resolved. |
| P2 | The §3.1 sum involving 1-f should visibly run over allowed old edges; illegal edges have u = 0. The exact u-formula and neighborhood proof were sound. | The final display now sums over N(s)\\Z and explicitly equals its neighbor count minus f(s,T\\Z). Resolved. |

The original ROUND21, ROUND25, ROUND27, ROUND28, and ROUND35 definitions were
consulted directly. The author reports and their reported successes were not
accepted as proof. A separate fresh analytic reader challenged §§2–4 and 7,
with a further independent reader checking the network argument; neither
found a P0/P1 defect. The actual-graph script described below was written by
this verifier and imports no author or project diagnostic code.

## 1. Exact residual network, normalization, and actual identities

### Sufficiency and necessity

Write x for new group inflow, a for old forward flow, z for withdrawal,
and q for flow into the sink. The proposed reconstruction

\[
f'_{st}=f_{st}+a_{st}-z_{ts}
\]

satisfies 0 <= f' <= u since z <= f and a <= u-f. Conservation at an old
row preserves its total one. Conservation at each actual target gives

\[
\sum_g x_{gt}+\sum_s(f'_{st}-f_{st})=q_t\le r_t.
\]

Consequently the final combined load is at most its one actual capacity c_t.
The same equation remains valid when that column is a pool belonging to
another group and is used as an intermediate vertex.

The converse is valid. Initial and final assignments differ by a feasible
residual flow of net value D in the full assignment network. Decompose that
flow into source-sink paths and cycles, discard cycles, and choose simple
paths. Such paths do not reenter the source or leave the sink. The omitted
reverse old-source and reverse column-sink arcs are therefore unnecessary.
This establishes existence of the displayed augmenting flow; it does not
assume that an arbitrary preselected final table increases every column.

For fixed source-side actual columns Z, minimizing over each actual old row
gives precisely the two costs f(s,Z) and (u-f)(s,T\Z). A group contributes
zero to the minimized cut exactly when its complete pool lies in Z, and
otherwise contributes d_g. Hence the minimum at Z is

\[
D-\sum_{g:P_g\subseteq Z}d_g+r(Z)
+\sum_s\min\{f(s,Z),(u-f)(s,T\setminus Z)\},
\]

which proves (36.4). There is no independent row budget for a second pool.

For u = 1 on allowed edges, a row with an allowed neighbor outside Z has
(u-f)(s,T\Z) >= f(s,Z); a row wholly supported inside Z contributes zero
to the minimum. Substitution of r(Z) = c(Z)-sum_s f(s,Z) yields (36.5), and
taking unions of old neighborhoods and complete group pools gives (36.6).
The sums involving 1-f are understood over allowed edges, as required by
u = 0 on illegal edges. Completing a partially selected two-direction
group increases demand without enlarging its neighborhood, so aggregate
group subsets do not omit a stronger ordinary Hall condition.

Normalization releases W_s-1 into the actual target residuals once. That
quantity cannot then be added again to the row's withdrawal allowance.
The final §3.2 correctly distinguishes an original unused missing-slot
resource from an arbitrary already modified current baseline.

### Group uniqueness and row deduplication

A target recovers the proposed ROUND25 support from its singleton and
**all** matching endpoints. The induced-cycle, alternating-matching,
retained-odd-cycle, and lexicographic-selector tests identify at most one
group; the retained directed cycles identify the rest of its data. The
two directions of the recovered odd cycle have the same root targets.
Thus different actual groups have disjoint pools. This does not imply
that their old ancestors or replacement columns are disjoint.

The demand is the number of missing actual directions, not always two.
Previously admitted directions must be removed, and a row admitted by
multiple mechanisms remains one actual row. Even splitting of aggregate
mass two is valid because the two actual new rows have the same allowed
targets and the stated symmetric ceilings. The manuscript correctly
excludes asymmetric extra ceilings from that simplification.

## 2. All-parameter cone proof review

Only the triangle root v can collide. An operation on a different odd
cycle retains the triangle and fails ROUND25's source restrictions.
The universal triangle vertices a and b retain matching degree 2m-2 > 2
after borrowing a pair.

The two surviving neighbors of v must be the endpoints of the induced
even path and must belong to different retained matching pairs. This
forces the table in §4.1:

| d | Pair types forced by a collision | Collision bound | Globally outside choice |
| --- | --- | ---: | --- |
| 2 | Two type-1 pairs; the others type 0 | c <= 2 by the fixed-endpoint lemma | A type-1 pair |
| 3 | Three type-1 pairs; the others type 0 | c <= 3 | A type-0 pair when m >= 4 |
| 4 | One type-2 pair, two type-1 pairs; the others type 0 | c <= 1 | A type-1 pair |

In the d = 4 case, two type-2 pairs would leave both surviving neighbors
in one retained pair. The stronger bound c <= 1 is therefore justified.
For m = 3, d = 3, c <= 2, the choice of a noncollision pair must use the
complete ROUND27 test, as the manuscript states. For m = 3, d = 2,
there is only one type-0 pair, so c <= 1.

All four outputs of the selected pair are legal because a and b are
F-complete to the matching. The two cross patterns have different
undirected cycle edge sets, and reversing either creates a different
actual directed column. The choice is outside **every** ROUND25 pool,
not only the selected group list.

The strengthened C4 cap is correct. A cyclic root word 1100 has one
usable block, two exclusive missing resources, baseline 2w, and total
permitted increments 4w across the two old directions. A word 1110 has
two usable blocks, each claiming a different invalid block with claimant
count one. Each old direction receives w, giving baseline 4w and total
increments 4w. These ledgers already count multiple old inverse blocks
and both directions at the same actual target.

The needed per-edge addition is bounded by

\[
\frac{\ell_s}{4w}\le\frac{2c}{(2m-1)W_s}
\le\frac67\quad(m\ge4),
\]

and by 4/5 for the allowed m = 3 cases. The single-missing cap w is
therefore sufficient. Other odd-cycle channels are included in the
complete W_s before normalization; their mass cannot increase the
normalized loss. Other actual even cycles retain every qualified
baseline inverse, protected by

\[
\sum_{R\in E_t}2|R|\,
\frac1{4(|R|-1)\Phi(E_t)}=1.
\]

At a pool column, all I ancestors have the same m because the column
has exactly m-1 matching pairs. Hence its group value h_m agrees with
every reverse-edge reservation there. The flow decomposition
h_m = h_m H_t + h_m(1-H_t), followed by the simultaneous outside
increments above, preserves every old row and gives pool load
(1-h_m)H_t+h_m <= 1. This verifies all cuts analytically within the
final theorem's explicitly specified current table. It does not assert
the same flow for arbitrary additional frozen traffic.

## 3. Actual theta family and relay

The two hubs cannot belong to an induced core cycle of length at least
five: their universality supplies chords. Removing them leaves a theta
with two three-edge branches and the third outer branch. Its only
induced odd core cycles of eligible length are U_p and U_q; the cycle
through the two short branches is C6. Bridges cannot occur in a cycle.
Every satellite therefore has to be covered by its own cycle in a
zero-domino source. The leftover core is K4, with six directed tours
after identifying rotation. This establishes the all-b group count
12 * 2^b * 2^4 analytically.

For a pool column, a satellite C4 has at most one root adjacency, so it
has no I inverse. Exhausting the four adjacent blocks of the actual
core tour leaves either the triangle (u,a,b_0), or a cross-block triangle
at y_1 or x_2. The former has degrees (d,2m,2m) into its matching,
d in {2,3}, hence r = 2m-d and K = W = (m+d)/(m+2). The latter has
degrees (3,2,2m), giving r = 4m-5 and K = (5-m)_+/(m+2) = 0 for
m = 2b >= 6. The original gate therefore excludes every cross-block
identity, independently of its actual degree. All other odd channels
have at most one cross edge and are inactive.

The boundary row with triangle (v,a,b_0) has K = W = 1 and meets eight
actual groups across both supports. Borrowing x_2 y_2 gives four actual
outside columns. Their only qualified ancestors are the two directions
of that boundary row. Their baseline is 2w and each old direction has
cap 2w, charged to the actual column once.

The chain (36.14) uses two distinct actual old rows, two different pool
groups, and one outside column. At the intermediate pool column the
forward addition and reverse withdrawal cancel. In the full group table,
moving epsilon = w from another root of g_p preserves its total two;
both old rows have net change zero and the outside endpoint gains w.
The witnesses have ample direct pool slack, so this is a valid relay
demonstration, not a claim that a relay is necessary.

## 4. Actual 37-vertex failure and eight-row repair

The nonhub core has exactly three eligible induced C5 supports. A cycle
through v selects two arms; including the third b-vertex gives a chord
from the b-triangle. Without v, the only core cycle on b-vertices is
their triangle. Hubs again rule out induced cycles of eligible length.
Satellites are forced, giving 3 * 6 * 2^2 * 2^4 groups.

For fixed spectator directions, the complete inverse inventory identifies
exactly eight qualified rows entering any changed column: two directions
of (v,A,B) and two of each (b_i,A,B), with the matchings specified in §6.1.
They all have r = 3, K = W = 1, D = 24, and w = 1/24. The two v-rows
have twelve pool and twelve outside outputs; the six b_i-rows have eight
pool and sixteen outside outputs.

The formal pool gates in the manuscript follow directly from the
reconstructed triangle degrees. At root v, the principal triangle has
r = 3 and a cross triangle has r = 7. At a_i the hub triangle has
r = 4. At b_i the principal triangle has r = 3 and its cross triangle
has r = 6. With K = max(0,3-r/3)/2, these are exactly 1, 1/3, 5/6,
and 1/2. No satellite supplies an inverse. This accounts for formal
identities before qualification, rather than discarding unwanted rows
because they do not belong to the intended construction.

For either v-row, all outside root-adjacency words on its new C4 are
1111. There are no missing-block resources, so the fixed-cap singleton
cut is demand 12w = 1/2 against capacity zero. W = 1 releases no extra
normalization budget. This is a genuine failure of that prescribed cap
strategy. It is not an unrestricted Hall failure: the original normalized
I load plus the new uniform group load is already at most 29/60.

The full replacement deletes every pool edge of the eight rows, adds w
to each v-row outside edge, and adds w/2 to each b_i-row outside edge.
Every old row remains exactly one. Complete outside inverse ledgers are:

| Type | Actual columns per context | Formal inverse K values | Baseline | Increment | Final |
| --- | ---: | --- | ---: | ---: | ---: |
| X | 12 | Four at 1; four at 1/3 | 4w | 3w | 7/24 |
| Y | 24 | Two each at 1, 5/6, 1/2, 1/3 | 2w | w | 1/8 |
| Z | 12 | Two at 1; two at 1/3 | 2w | w | 1/8 |

The X column receives replacements from four actual rows associated with
different pool origins. Its final 7w is one shared ledger. All qualified
pool ancestors are among the eight modified rows, so cleared pools have
only the new load 2/5. Every other qualified I row is unchanged and cannot
contribute to a changed column without appearing in the exhausted inverse
inventory. The arbitrary even number of odd satellites in the stated
extension changes only the spectator data and k; the core calculations
and inactive satellite channels are unchanged. That extension is analytic,
not an extrapolation from the 37-vertex run.

## 5. Independent runtime evidence

### Method

`FRESH_diagnostic_executed.py` is the exact script used for the mathematical
run. It represents each directed cycle by its successor arcs: rotation is
absent from the identity and reversal is retained. It independently builds
F, forward I outputs, every formal adjacent-block I inverse, original K
gates, complete row masses, the full ROUND27 pool test, and fixed missing
resources. Every forward-tested source and inverse-tested target is checked
to cover every graph vertex exactly once; inverse reconstruction preserves
that cover. Arithmetic uses `fractions.Fraction`; no author script is
imported. All spectator orientations are instantiated as actual objects,
and actual column/group sets are checked for cross-context duplication.

The run used only the fixed named F37, the fixed theta example b = 3,
sixteen C4 adjacency words, fixed C3/C5 local cross-adjacency words, and
one rational four-target network. It did not enumerate graph orders or
add further graph parameters. Enumeration of induced supports occurs
only inside each of the two named cores.

### Observed totals

| Quantity | F37 | Theta b = 3, n = 47 |
| --- | ---: | ---: |
| Spectator contexts actually checked | 64 | 128 |
| Actual groups | 1,152 | 1,536 |
| Actual pool columns | 5,760 | 16,896 |
| Actual outside columns in full repair | 3,072 | Four specified exits per context |
| Affected / pool-adjacent qualified actual rows | 512 | 4,352 |
| Formal inverse incidences checked | 38,400 | 30,720 |

For F37, each context has 18 groups, 90 pool columns, 48 outside columns,
8 affected rows, and 600 formal inverse incidences. Those incidences have
K histogram: 192 at 1, 144 at 1/2, 168 at 1/3, and 96 at 5/6.
Pool baselines are 54 columns at zero and 36 at 1/12. Repaired outside
loads are 36 at 1/8 and 12 at 7/24. The fixed-cap failure, positive partial
reservation loss 1/5, row mass conservation, and shared X-column ledger
are all checked with exact rational arithmetic.

For theta, each context has 12 groups, 132 pool columns, and 34 qualified
actual rows meeting pools. Formal inverse incidences have K histogram:
64 at zero, 144 at 1, and 32 at 9/8. Normalized pool loads are 44 columns
at zero, 72 at 1/16, and 16 at 1/18. The boundary row has 32 distinct
outputs and meets 8 groups across 2 supports. The relay was checked in
all 128 actual contexts with epsilon = 1/32; its intermediate column
changes by zero, each participating old row changes by zero, and its
outside endpoint changes from 1/16 to 3/32.

The local C4 check verifies all 16 root words, including exclusive
single-missing claims and shared capacity totals. The V-H identity was
checked on all 64 C3 and 1,024 C5 binary cross-adjacency words. The
four-target rational network checks all 16 target subsets, explicitly
minimizing over all old-row and group sides and obtaining the reduced
cut value in every case. The same diagnostic checks the stated Hall
equivalence, one-time normalization release, and row deduplication.

### Author-script execution

The provided `AUGMENTATION_exception.py` was hash-verified, read, and
actually executed. It exited zero with empty stderr. Its full measured
output is preserved in `FRESH_author_exception_run.json`; it reports
37 vertices, 58 F-edges, 18 groups, 90 pool columns, 48 outside columns,
8 affected rows, and 138 checked columns in its fixed spectator context.
Its formal-inverse-count histogram is 12 columns with zero, 24 with two,
66 with four, and 36 with eight identities. Its qualifications and final
load histograms agree with the independent base-context run. The rerun
JSON is byte-identical to the author's recorded JSON by SHA256. This
agreement is supporting execution evidence, not the basis of the analytic
all-parameter proof.

## 6. Provenance, rerunnable entry point, and completion boundary

The mathematical run exited zero. Its immutable script, JSON, and log are
preserved. The current `FRESH_diagnostic.py` differs from the executed copy
only by: importing sys, updating the expected manuscript hash, and adding
the `--check-manuscript` early-return gate. No test, graph, assertion,
weight, or count was changed. The gate was run against the final manuscript,
exited zero, and printed the expected final SHA256. A later user may run
the current entry point normally against the final proof; no such second
mathematical run is claimed here.

| Artifact | SHA256 |
| --- | --- |
| `FRESH_REVIEWED_DRAFT.md` | `cf2e6dd89a93a8b32d28c54d20ff1d348e971c6ba5b0a053bb255a0e9c122f3b` |
| Final `research/NARAYANAN_01_ROUND36.md` | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| `FRESH_diagnostic_executed.py` | `1d4c7cf7b1f9ba2de234d05a60cf3b10c5ec30f3d91a33b153dfef65cf6788b7` |
| `FRESH_diagnostic.py` | `d746dfae27a6746c7ab5cf6b9211b2060a4ec227ecc9e92d706884596a9f5fd3` |
| `FRESH_diagnostic.log` | `2ce2009233125d014750b75f99228927c0a25a92aeb7a8b5a05f48a9b633aeb3` |
| `FRESH_diagnostic.json` | `0db2f09e2200af0c6a6a257bf628acbf3ec1c8b3c21ee1d6b0221a21ae89afc8` |
| `FRESH_final_hash_gate.log` | `6f98d6dacf12c294e75062de28e50ab51b2d579b023861567d34184e2ba4ad8a` |
| `FRESH_scope_hash_gate.log` | `74e0476cdb7496f0cd9108139fb1cc09e54fff66197baeb90fc57e5374cfced2` |
| `AUGMENTATION_exception.py` | `46bc747aba89512e7ae0f0d5e8c196d0e4e73ca65baf115f7677df5295f5a493` |
| `FRESH_author_exception_run.json` | `64ae18240ce5ab304f45bbb9da27733d3b17d7f7fdad9d5b08ed50b2197a5eac` |
| `FRESH_author_exception_run.stderr` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The V-H identity is analytically verified by expanding each product:
V-H = 2(e_F(C,p)-L). Each legal cross pattern produces two actual
directions, so the count is 2V. In a cone triangle H = 0 and a type-j
pair contributes 4+4j actual outputs. This explains K = W for the
boundary witnesses; it creates no second post-normalization budget.

**Completion boundary:** no proof is provided for arbitrary F, arbitrary
frozen same-spectrum traffic, every ambient realization of m = 3,
d = 3, c = 3, non-cone escape supply, all remaining negative sources,
k = 3 shared short-cycle traffic, or general nonempty residual paths.
The general joint cuts and the symmetric 0/1 inequality with directed
Hamilton vertex orderings remain open. No Lean, Lake, or CI was run,
and no formalization claim is made. The verifier made no Git/issue/ref
mutation, no change to main, CRIM, or PR #5, and no reset or force-push.

# Narayanan round 50: two active types on one actual old direction

Date: 2026-12-04 (UTC+8). Branch: `narayanan-01-20261201`.
Initial actual remote HEAD: `75b792cf370599aab8a231ac56c29f1f6371277c`.
No newer seal was present. R49 proof CI runs 47305501458 and 47305501479
were directly read as successful before this continuation.

For arbitrary n>=1 and simple undirected G, the fixed target is

    per(I+Adj(G)) >= H(G),

where H counts directed Hamilton vertex orderings, reversal separately,
with no closing-edge requirement, and F is the complement. **The main
conjecture is OPEN.** This round uses exactly the R49 added-68 graph and
changes only the new-source allocation. Its auxiliary source domain was
already covered in R49; the advance is an explicit simultaneous repair
with two genuinely active types on the SAME old direction, together with
a reusable combined-row condition. It is not new graph-domain coverage.

## 1. One physical table and a reusable combined-loss condition

Keep EVERY original R21 row satisfying its ORIGINAL gate K(s)>=1. For each
such actual directed row s, let beta_st be its original channel weight,
W_s the sum over ALL its legal I edges and ALL old odd channels, and

    f_st = beta_st / W_s,       sum_t f_st = 1.

Use one physical identity for each source, each target and each edge. The
complete old load is H_t=sum_s f_st, with 0<=H_t<=1. No previous modified
table or old-graph K/W is used. The original R21/R25 domains and R36
deduplication convention apply unchanged.

Let h_t in [0,1] be the aggregate new traffic at a physical pool. Define

    rho_t = max(0,H_t+h_t-1)/H_t  if H_t>0,
    rho_t = 0                    if H_t=0.

Then 0<=rho_t<=h_t<=1. For H_t>0, the upper bound follows from

    H_t+h_t-1 <= H_t*h_t,

which is equivalent to (1-H_t)(1-h_t)>=0. At H_t=0 the numerator is zero.
Consequently

    H_t*(1-rho_t)+h_t = min(1,H_t+h_t) <= 1.                 (50.1)

Let P_s be the SET of all actual positive-new-traffic pool targets reached
by s, with each edge included once even if it carries several descriptions.
Its ONE total loss is

    ell_s = sum_(t in P_s) rho_t*f_st.                      (50.2)

For each row with ell_s>0, choose a nonempty set A_s of actual legal exits,
disjoint from every pool with h_t>0, and a nonnegative distribution pi_st
of total one on A_s, extended by pi_st=0 outside A_s. For a zero-loss row
set pi_st=0 for every t; it is left unchanged and needs no exit choice.
On a changed row set

    f'_st = f_st - 1_(t in P_s)*rho_t*f_st + ell_s*pi_st.    (50.3)

The definition of P_s and its disjointness from A_s imply entrywise
nonnegativity; summing proves the COMPLETE old row remains one. Thus each
final old edge is automatically at most one, the R36 unrestricted legal
ceiling. A zero-loss row is unchanged. Pool labels do not create extra row
balances, exit copies or paths. With uniform pi, every selected exit gains
ell_s/|A_s|, including when the withdrawn edges have different coefficients.

The remaining column obligation is concrete. At a receiving column put

    Delta_t = sum_s ell_s*pi_st.

Because h_t=0 there, it suffices to prove Delta_t<=1-H_t using the COMPLETE
old H_t. In the R21 slot ledger, for each actual even circle R in E_t put

    w_R = 1/[4(|R|-1)Phi(E_t)],
    b_R = number of structurally usable adjacent blocks on R,
    Q_R = set of ALL original-K-qualified inverse directions on R.

Then the exact identity is

    1-H_t = S0(t)+SK(t)+SW(t),                              (50.4)
    S0(t) = sum_R 2(|R|-b_R)*w_R,
    SK(t) = sum_R (2*b_R-|Q_R|)*w_R,
    SW(t) = sum_R sum_(alpha in Q_R) w_R*(1-1/W_(s_alpha)).

All three terms are nonnegative. They include unchanged directions and
every retained circle. W_s-1 is not another budget after normalization.

Here is a reusable sufficient condition. Group the actual selected inverse
blocks on EACH physical R into disjoint block clusters. Let x_b be the
TOTAL increment from ALL selected old inverse directions of this one actual
block. Give each block a bound x_b<=c_b*w_R derived from (50.2), and actual missing-direction witnesses
Z_b. Within a cluster use Z_C=UNION_b Z_b, never a sum of witness sizes.
Require sum_(b in C)c_b<=|Z_C| and disjoint slot unions between clusters.
Then R49's cluster-union lemma gives Delta_t<=S0(t). The combined-row
condition and union-slot condition are separate: neither manufactures
legal exits nor proves arbitrary graphs meet the required cardinalities.

If this sufficient cap certificate fails, first use the actual Delta and
the unspent COMPLETE SK/SW in (50.4). If a chosen direct restoration still
exceeds full available slack, the proposed restoration fails. The remaining
option is a legal R36 residual chain with one conservation equation per
actual old row and one residual budget per actual target, possibly through
another pool. Its existence is an additional obligation. No fixed-policy
failure establishes a deficient unrestricted R36 cut.

## 2. Exact graph and new allocation

The graph is unchanged from R49: core PATH A=(0,1,2,3,4), closures 4-5-6-0,
4-7-8-0,4-9-10-0, extra edges 58,79,6-10,57,68, an even ordinary clique O
of size q>=2 joined to every core vertex, and four induced C5 satellites
singly bridged to 0. Core labels precede satellite labels.
There is NO core edge 04; in particular A alone is not a core C5.

R49's structural classification and full source/selector proof are retained:
the eight pairwise-intersecting core long odd supports are four C7s and

    T=(0,8,7,9,10), U=(4,5,6,10,9),
    V=(5,6,10,9,7), W=(6,8,7,9,10).

Every complete original R25 source consists of one core support, all four
satellites, and ANY actual residual even cover with its actual tours and
directions. In particular the U_D residual remains K4 minus 67, not a path
restriction. This round does not rerun the closed support enumeration.

Keep the old eight named types, add V10=(borrow 56,retain 79), and change only
the allocation on each directed V source:

| Selected support | Root weights on EACH new direction | Aggregate h per pool |
| --- | --- | --- |
| U | roots 9,10: 1/2,1/2 | 1,1 |
| T | roots 9,10: 1/2,1/2 | 1,1 |
| W | roots 6,8: 1/2,1/2 | 1,1 |
| V | roots 7,9,10: 3/8,3/8,1/4 | 3/4,3/4,1/2 |
| Each core C7 | roots 1,2,3: 1/3 each | 2/3 each |

All remaining roots have h=0. Each new source row sums to one. The original
selector and R36 reconstruction identify one group from one physical pool;
no pool is duplicated by its origin support or residual-cover notation.

## 3. All 36 full-matching pairs and the unique real coexistence

The nine C5 types have the following exact data:

| Type | Root | Complete D | Fixed borrow | Retain |
| --- | ---: | --- | --- | --- |
| U9 | 9 | {45,6-10} |45|6-10|
| U10 |10| {56,49} |56|49|
| V7 |7| {56,9-10} |56|9-10|
| V9 |9| {57,6-10} |57|6-10|
| T9 |9| {78,0-10} |78|0-10|
| T10 |10| {08,79} |08|79|
| W6 |6| {78,9-10} |78|9-10|
| W8 |8| {6-10,79} |6-10|79|
| V10 |10| {56,79} |56|79|

An actual ancestor has M=D union {p}, where p is disjoint from the ENTIRE
corresponding induced C5 support. A root belongs to the old odd-cycle
vertices and cannot be a matching endpoint. These necessary tests act on
the whole old source, even when two proposed descriptions name different
odd channels. The complete 36-pair obstruction table is retained in
`audit/narayanan01/round50/geometry_review/`; the old 28 pairs are those
proved in R49, and the eight new pairs are:

| Pair with V10 | Exact obstruction, or forced matching |
| --- | --- |
| U9 | root 10 is in D_U9 |
| U10 | 49 and 79 are distinct edges meeting at 9 |
| V7 | root 10 is in D_V7 |
| V9 | root 10 is in D_V9 |
| T9 | root 10 is in D_T9 |
| T10 | no obstruction; M={08,79,56} |
| W6 | root 10 is in D_W6 |
| W8 | root 10 is in D_W8 |

Thus ONLY T10/V10 can coexist. They have the same root 10; vertex-disjoint
odd channels force the SAME operated odd circle Q. Their D union already
has three disjoint pairs, so M is exactly {08,79,56}. The converse is real,
not merely matching-compatible, as shown next and in the unbounded family.

## 4. Literal pool edges, one common exit set, and heterogeneous loss

Root 10 has exact core neighbors {0,6,9}, all matched in the coupled M.
It has no satellite neighbor. Therefore both cyclic neighbors x,y on Q
are ordinary, and are distinct even if Q is a triangle. Every matching
pair consequently has two legal attachment patterns and two actual output
directions, giving four distinct actual I outputs.

For one coupled old direction let P_T be the four outputs borrowing 56,
P_V the four outputs borrowing 08, and A the four outputs borrowing 79:

| Edge set | Borrowed pair | Actual retained matching | New h |
| --- | --- | --- | ---: |
| P_T |56|{08,79}|1|
| P_V |08|{56,79}|1/2|
| A |79|{08,56}|0|

These sets are disjoint because their physical retained matchings differ.
The two pool reconstructions are precisely induced T and V, with all four
satellites and the actual even output cover, and with the original core
selector. The common exit reconstruction has support {10,0,8,5,6}; it has
seven edges, including chords 06 and 68 of the cycle 10-0-8-5-6-10. It is not
an induced C5 and hence is not any R25 pool. Matching size also excludes C7.

All twelve displayed edges operate the SAME Q with the SAME old E, so
their old normalized weight is one common c=beta_s/W_s. Every physical
pool keeps its own full H_t and its own rho_t; they need not be equal.
The one row loss and its one restoration are

    ell_s = c*sum_(t in P_T)rho_t + c*sum_(t in P_V)rho_t,
    add ell_s/4 to each t in A.                            (50.5)

The two coefficient bounds are respectively 1 and 1/2. Therefore

    0 <= ell_s <= 4c+2c = 6c,
    0 <= ell_s/4 <= 3c/2 <= 3w_R/2.                       (50.6)

The last inequality uses ORIGINAL K(s)>=1 and the COMPLETE W_s>=K(s),
and the R21 identity beta_s=w_R at this actual receiving circle. The
loss is never restored separately for the two type names. Reversing Q
is a different actual source, not another account for this source.

For a fixed common-exit target, its matching is {08,56} and its borrowed
block is the unique actual 79 on one actual circle R. Inverse reconstruction
gives at most two old Q directions, so ALL selected increments sum to at
most 3w_R. Root 10 misses 7. If 7 has index z on R, the actual unavailable starts
z+1,z-2 are distinct for every |R|>=4 and give ONE four-direction reserve:

    Delta_t <= 3w_R <= 4w_R <= S0_R.                     (50.7)

The single reserve is used once for both types and both inverse directions.

## 5. Single active T10/V10 rows and common physical receivers

If a row has only T10, retain the original fixed borrow 08. R49 gives
d<=a=4, and rho_T<=1, so its increment per exit is at most c<=w_R.

For a row having only V10, its root 10 weak-neighbor set, after removing
the endpoints of D={56,79}, is exactly {0}. With two ordinary Q-neighbors,
its pool degree d and fixed-borrow 56 exit degree a are both 4. With one
weak neighbor 0 and one ordinary neighbor, 0 sees only endpoint 6 of 56,
so a=2 while d<=4. Two weak neighbors are impossible because neighbors
are distinct. Thus d<=2a and a>0 when d>0. Since rho_V10<=1/2,

    ell_s/a <= (d/a)*(1/2)*c <= c <= w_R.               (50.8)

No R45 equal-cardinality lemma is applied when d differs from a.

Single T10 and V10 repairs may share an actual target with matching
{79,p}. Their actual borrowed blocks are 08 and 56. Each has at most two
inverse directions, hence contributes at most 2w_R on its actual circle.
If both blocks lie on the SAME actual R, root 10 misses 8 and 5. Take the
true union Z(8) union Z(5) of their missing-direction witnesses. Its
cardinality is at least 4, even if the two witness sets overlap. Both
blocks together contribute at most 4w_R, paid from this union ONCE.
If they lie on different actual circles, each circle separately supplies
four missing directions and receives at most 2w_R; (50.4) sums the two
actual circle budgets with their own w_R. No circle is copied by a label.

These single-type receiving columns are disjoint from the coupled receiving
class: the former contain retained 79; the latter have exactly {08,56}.
U10 retains 49, conflicting with 79 in a single-type column, and 49 is absent
from the coupled column. Thus root 10 has no other selected receiving type.

## 6. Active and inactive pools; retained U9/V9 and C7 layers

The old T10->V10 return requires its extra pair p=56. This is EXACTLY
M={08,79,56}, hence exactly a coupled row, now routed through 79 instead.
Conversely, a V10 fixed-borrow 56 repair enters T10 precisely when p=08;
this is the same coupled matching and is rerouted by the same rule.
No active-to-active repair remains. V10 cannot return to W10 because its
required p=68 meets the origin V at 6, or to U10 because retained 79 conflicts
with 49. Its own pool would require p=56, forbidden by disjointness.

The other three real inactive returns remain:

    U9 -> W9 at p=78,
    V7 -> T7 at p=08,
    W6 -> U6 at p=45.

They still have h=0, but their COMPLETE old H is retained in (50.4).
They receive no automatic private budget. All remaining old eight-type
pool exclusions remain valid; only the T10/V10 destinations changed status.

The U9/V9 physical merger remains real and retains 6-10. Its actual blocks
45 and 57 share missed vertex 5 on one actual circle. U9 now has cap c<=w_R,
and V9 has cap(3/4)c<=3w_R/4. At most two old directions per block give
total at most (7/2)w_R<=4w_R, using the same ONE missing-5 reserve.
V7's former factor-two cap improves to 3w_R/2 per direction, and each of
U10,T9,W6,W8 keeps its previous at-most 2w_R cap. A unique actual block
and at most two directions in each of those receiver classes are paid
by the corresponding one four-direction witness. All actual weak and
double-weak patterns from R49 remain included.

The C7 layer is unchanged from R49 §10: aggregate h=2/3, original closures
J={56,78,9-10,58}, the current extra pair 68 and U_D residual all included.
At a double root 2 signature its eight actual pool edges are merged into
one loss and restored over eight actual exits once. On a physical circle
the common injective shift budgets all selected double-zero blocks jointly;
the complete receiver increment is at most (2/3)S0(t). The m=4 old-row,
three-pair target layer is disjoint from the m=3/two-pair C5 layer.

Combining (50.1)--(50.8) with these retained proofs gives a nonnegative
unit-row, column-at-most-one table for ALL original-K-qualified R21 rows
and ALL complete original R25 sources on this exact graph, for every even
q>=2 and every actual residual cover and direction. Each old direction
has one row account, every selected exit is real, every active pool has
no incoming repair, and all unchanged inverse traffic stays in H.
This is an explicit construction; no maximum-flow computation is used.

## 7. Unbounded same-row double-positive witness

Let N>=52 be even and q=5N-6. Split O into four sets of size N, each with
one chosen directed pure C_N, and Z={z_0,...,z_(N-7)} of size N-6. Take

    M={08,79,56},
    Q=(10,z_0,z_1,1,z_2,z_3,2,z_4,z_5,3,z_6,z_7,4,
       z_8,...,z_(N-7)).

Q has length L=N-1. Its five core vertices are pairwise separated in the
cyclic order by at least two ordinary vertices. All listed edges are real.
With the four satellite C5s and four pure even circles, this is a complete
old source on n=q+31=5N+25 vertices, with k=5,m=3. Both Q directions are
separate actual sources.

The G-cross nonneighbor counts against all six matching vertices are:

| Core vertex on Q | Actual F-neighbors among matching endpoints | Missing count |
| --- | --- | ---: |
|10|0,6,9|3|
|1|0|5|
|2|none|6|
|3|none|6|
|4|5,7,9|3|

Ordinary vertices miss none. Thus r_Q=23 exactly. Every satellite has only
its one bridge to the matching vertex 0, so r_sat=29, not 30. Its original
positive-part K term and its actual I degree are separately zero.

At any release vertex of Q its two cyclic neighbors include at most one
core vertex. For a matching pair ab, the identity from R36 §7 is

    D_ab = 4(e_F(Q,{a,b})-L) + 2*H_ab,

where H_ab counts the two patterns having both required cross edges absent.
Here H_ab=0: at least one neighbor is ordinary in every pattern. Summing
over all three pairs gives the EXACT full degree

    D = 4(3L-r_Q) = 12N-104.                              (50.9)

The complete retained normalization is

    Phi(E_s)=2N/(N-1),
    A_Q=Phi(E_s)+N/[2(N-1)]=5N/[2(N-1)],
    beta_Q=1/(10N),
    K=W=(6N-52)/(5N)>=1.                                (50.10)

This proves original admission, not just a large observed actual W.
All other odd channels were explicitly included and vanish. Every actual
Q-channel edge has normalized weight c=1/(12N-104).

Root 10 has two ordinary neighbors z_(N-7),z_0. Borrowing 56 gives four
actual T10 pools; borrowing 08 gives four actual V10 pools; borrowing 79
gives four actual common exits. Each operation replaces 10 by the borrowed
pair, produces a mixed C_N, and retains the four pure C_Ns and satellites.
Every pool is therefore a FULL original R25 group, with induced T or V and
the original selected core support. All actual tours/directions are kept.

For EVERY one of these actual pools, H means its entire original old load.
At a T10 pool h=1 and H>=2c>0 from the two old Q directions, so rho=1.
At a V10 pool h=1/2, positivity requires H>1/2; it cannot be inferred from
the presence of this old row alone. The following independent pure-channel
lower bound establishes it for each actual pool.

Consume any adjacent block on any of its four pure C_Ns. The inverse Q
has length N-1, with only the pool root as a core vertex; the old matching
is the two induced-C5 deletion pairs plus the ordinary borrowed block.
The root sees exactly two of the four core matching endpoints, so r=2.
The four retained even circles all have length N. Satellite channels again
have original K contribution and actual degree zero (their r may be 29 or 30,
depending on whether 0 is matched). The exact inverse calculation is

    D_pure=12N-20,
    K_pure=W_pure=(6N-10)/(5N)>=1,
    f_pure=1/(12N-20).

There are exactly 2N distinct old directions per pure circle and four such
actual circles, with different consumed supports giving different sources.
Consequently the COMPLETE H at each actual V10 pool satisfies

    H >= 8N/(12N-20) = 4N/(6N-10) > 1/2.                (50.11)

The same bound is valid at T10 pools. It is a lower bound, not an assertion
that all other inverse directions have zero load. In particular

    0 < (N+5)/(4N) <= rho_V10 <= 1/2,
    ell_T = 4c > 0,
    c*(N+5)/N <= ell_V <= 2c,
    (5N+5)c/N <= ell_T+ell_V <= 6c.                     (50.12)

Thus the SAME actual old direction loses strictly positive mass in BOTH
types for every requested even N>=52. It is restored ONCE, over the common
four exits. Its two directions each reach the same chosen actual exit, so

    2*(ell_T+ell_V)/4 <= 3c <= 3w_R < 4w_R,
    w_R=1/(10N).                                       (50.13)

Here ell_V is the actual four-pool loss for that direction; reversing Q
preserves its actual pool set and complete W, so both directions have
the same loss. The complete receiving column still includes every other
qualified inverse. Root 10 misses 7, supplying the same four-slot reserve
used in (50.7), not a separate reserve for the T and V labels.

## 8. Named control, formalization and execution boundary

The N=52 control checks the single named unbounded witness, not a new
graph-order sweep. Its actual run exited 0 with empty stderr. Complete
actual pool H, source K/W, legal output identities and physical column
ledgers are retained in `audit/narayanan01/round50/witness/`. It covers all
eight actual pools, four common exits, 6,240 inverse direction slots and
5,528 distinct reconstructed old directions across those columns. Every
source's whole row is counted, with every old channel and both attachment
patterns at every release. At N=52 the two selected directions have

    r=23, D=520, K=W=1, c=w_R=1/520.

All twelve actual columns satisfy H+S0+SK+SW=1 exactly. At each exit,
six literal inverse directions fail the ORIGINAL K gate, giving SK=3/260.
They are not admitted by replacing that gate with W. Each actual pool
has pure-circle old load 104/151>1/2. The complete V-pool H values differ
between attachment patterns:

    H_(V,0)=H_(V,1)=2153852006789/2502721000260,
    H_(V,2)=H_(V,3)=107231084551/125136050013.

Only reversal identifies the displayed pairs. One pattern's H cannot be
copied to the other. The exact single-direction losses are

    ell_T=1/130,
    ell_V=385945526972737067545439/120099141058172788208704280,
    ell=261957014714813241522479/24019828211634557641740856.

Both are positive; one row retains mass 1 after adding ell/4 at each exit.
Every common exit receives exactly the two selected directions, gains
ell/2 and finishes strictly below 1 with its complete old H retained.
The public replay re-executed this one frozen control, exited 0, and
reproduced all six scientific files byte for byte, including both compressed
full ledgers. Original and replay receipts are separate. The proof above
is symbolic and does not extrapolate from the diagnostic. The 36 fixed
type pairs check transcription of the structural proof, not graph sizes.

The public Lean interface is
`audit/narayanan01/round50/coupled_row_public_spec.md`. It separates exact
proportional withdrawal, one finite physical-row loss sum, heterogeneous
two-pool caps and the four-exit 3/2 corollary. Graph legality, full K/W,
selectors, all-cover auxiliary flow and the unbounded family are analytical.
The exact new module actually compiled with pinned Lean 4.36.0. Root then
built all eight research targets and printed the four definitions and four
public theorem types/axiom closures; its corrected compiler-output gate
passed. Only propext, Classical.choice and Quot.sound occur in the public
closures. The initial output parser missed the literal leading @ printed
by `#check @`; that failed gate and its correction using the SAME compiler
output and unchanged source are retained.

A fresh verifier froze its independent typed wrapper BEFORE reading the
implementation. It compiled the delivered source from an initially empty
project-object directory, using only dependency objects otherwise. Its
first wrapper run failed because its adapter tactic did not assemble the
coefficient conjunctions or convert the outside-union condition. The original
failure is preserved. A separate proof-only adapter repair, with all four
theorem signatures, independent definitions and rfl checks byte-identical,
compiled successfully. All eight public/wrapper theorem closures are the
standard three axioms; recovery declarations from the failed run are not
reported as a successful certificate. See `fresh_lean/REPORT.md`.

Remote CI remains a separate actual publication check; its runs/logs are
recorded against their real SHA in the evidence index after execution.
The original conjecture statement and R44--R49 modules are unchanged.

## 9. Failed routes and the first unclosed obligation

- R49's C5 mutual-exclusion hypothesis is FALSE for this allocation:
  T10/V10 genuinely coexist and have simultaneous positive loss.
- Applying the original borrow 08/56 repair separately sends each coupled
  loss back into the other active pool. Those returns are exactly the rows
  redirected through 79; their two accounts cannot each restore a full row.
- R46 with only the uniform coefficient 1 would give a coarse 2c per exit
  for eight losses and four exits. The 3c/2 bound uses the actual second
  coefficient 1/2; it is derived from both losses, not assumed as a cap.
- The common exit's reconstructed support has seven edges. A local audit
  script initially expected six and failed; both the failed receipt and
  its correction are retained. Either count above five excludes an induced
  C5, so the analytical non-pool conclusion is unaffected.
- The first manuscript listed core 4's matching neighbors as0,5,7; the
  exact set is 5,7,9. Its missing count 3 and the derived r,D,K,W are unchanged.
  The reviewer also found an unintended 04 edge in its own local control
  input. That edge did not enter the 36 matching tests or root 10 checks,
  but the original run is not treated as an exact-graph control. The input
  correction and repeated fixed controls are recorded separately; the
  witness program used the correct 18-edge core from its first run.
- Checking only a matching signature does not prove positive pool traffic,
  original K admission, or legal exits. Sections 4 and 7 supply these facts.
- Failure of one root choice, one fixed borrow, or one union-slot cap does
  not exclude all root choices or the unrestricted R36 relation.

The FIRST unclosed general obligation is now broader than this settled
two-type carrier: for arbitrary actual coupled rows, construct a common
legal exit distribution for their one net loss and prove that the resulting
physical block clusters fit the actual union of missing slots, or the
complete unspent SK/SW, simultaneously. When the direct exits cannot do so,
one must construct genuine residual chains or verify the full R36 cuts.
No universal exit/cluster theorem, full-I deficient cut, or main-conjecture
counterexample has been proved here. All other negative-source domains
outside the admitted auxiliary union remain open.

## 10. Issue and protection boundary

Fresh direct reads of issues 20--27 include their full bodies, appended
material and all comment pages, plus the all-state later-item inventory.
Independent checks and exact hash bindings are in
`audit/narayanan01/round50/issues/`. No new item or comment was present at
the initial audit; confirmed old corrections remain in force. External
issue prose is evidence to verify, not authorization to change scope,
reply or close. No such messages or closures are made.

Only this research branch advances. Main, CRIM and Draft PR 5 are unchanged;
there is no merge, promotion, reset or force push. Final readback and CI
evidence must be associated with their actual commit SHAs.

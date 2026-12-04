# Narayanan round 51: a blocked common borrow, a shifted root, and complete-column repair

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
This resumed run independently read actual remote HEAD
`fdd33b81fcf151e9174118bbe93706e3501a25a8`. No R51 commit was present.
The interrupted local R51 work was preserved separately; its principal
eight-core graph is NOT the graph proved below.

The fixed target remains, for every n>=1 and every simple undirected G,

    per(I+Adj(G)) >= H(G),

with symmetric 0/1 weights, directed Hamilton vertex permutations, reversals
separate, no closing-edge requirement, and F the complement. **The main
conjecture remains OPEN.** Sections 1--6 are a simultaneous LOCAL restoration
certificate for a specified class of original old rows. They are not a
unit-row table for all new sources on the modified graph.
After that first publication, sections 8--14 establish an explicit joint
auxiliary table for the enlarged, precisely stated source union. Section 15
is the CURRENT first unclosed obligation; section 13 is historical.

## 1. Exact modified graph and the scope of the first checkpoint

Start with the exact R50 core on 0,...,10: path 0-1-2-3-4, closures
4-5-6-0, 4-7-8-0, 4-9-10-0, and the extra edges 58,79,6-10,57,68.
There is no edge 04. Add ONE new core vertex x with exactly the core
neighbors 0,5,10. Join a clique O of odd size q to all twelve core vertices.
Attach four disjoint induced C5 satellites, each by a single bridge to 0.
There are no other satellite cross edges. Put all core vertices, including
x, before the satellite vertices in the original fixed order.

The original induced supports

    T=(0,8,7,9,10), V=(5,6,10,9,7)

are unchanged. The R50 allocation at their root 10 has aggregate new demand
h_T=1 and h_V=1/2. Other group allocations, if made, must be accounted for
separately. Physical R25 pool reconstruction uses the root and ALL matching
endpoints, as in R25/R27/R36; a different support cannot add another copy
of a demand at this same physical target.

Start with the complete original R21 table on this actual graph, admitting
ONLY rows with the ORIGINAL K(s)>=1 and normalizing by their COMPLETE W_s.
Write f_st=beta_st/W_s and H_t=sum_s f_st. In particular 0<=H_t<=1.
Every pool uses its OWN actual H_t and

    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, otherwise 0.

R50 proves 0<=rho_t<=h_t. No old-graph K, W or H is imported.

The class C_shift consists of the originally qualified old directions with
matching M={08,79,56}, exactly four retained odd cycles (the satellite
C5s), and an operated odd
circle Q containing adjacent 10,x. All retained actual even circles and
directions are allowed. Rotation is identified; reversal is not. At this
matching, the other neighbor of 10 is ordinary, since its remaining core
neighbors 0,6,9 are matched. The other neighbor of x is ordinary, since
0,5 are matched. The two ordinary neighbors may coincide when Q is C3.

The certificate restores the losses of ALL rows in C_shift simultaneously
at the columns specified below, retaining ALL original old normalized
traffic at every receiver. It does not assert that other withdrawn old
rows have already been restored, or that every new row has a completed
joint table.

## 2. Literal pool edges and why the original common borrow fails

For the old directed Q, let c_s=beta_Q/W_s. Its cyclic neighbors at 10
are x and an ordinary vertex a. Vertex x sees only 0 and 5 among the six
matched vertices. The two cross-connection patterns and both output
directions therefore give exactly:

| Released root | Borrowed pair | Retained matching | Actual outputs |
| --- | --- | --- | ---: |
| 10 | 56 | {08,79} | 2 T10 pools |
| 10 | 08 | {56,79} | 2 V10 pools |
| 10 | 79 | {08,56} | 0 |

The two pool sets P_T(s),P_V(s) are disjoint actual target sets. Their
reconstructions are exactly the induced T and V, their four retained odd
cycles are the satellites, and the original selector chooses the core
support. The created even cycle and all retained cycles are actual F
cycles. Thus these are genuine R25 pools, with both directed source
orientations present.

These are also ALL original R25 pool edges of a row in C_shift. For the
three possible complete target matchings, {08,79} induces the path
0-8-7-9, whose endpoints 0,9 have only 10 as a chordless closing core
vertex; {56,79} induces the path 6-5-7-9, whose endpoints 6,9 likewise
have only 10. Ordinary roots see all four endpoints and cannot close an
induced C5. The third matching {08,56} already contains triangle 0-6-8.
Satellite channels have no legal I operation. Matching size excludes
every longer R25 support. Thus even newly admitted core supports cause
no additional pool loss on these same rows.

The two nonzero borrow choices at root 10 return to the opposite active
pool when used as the corresponding fixed-borrow repair. There is no
other matching pair at this root. This is a failure of that fixed-root
repair, not of unrestricted I, and not a deficient R36 cut.

## 3. Shift the root to x, with one actual combined loss

At root x, its Q-neighbors are 10 and an ordinary vertex b. Of 7,9,
vertex 10 sees exactly 9. Borrowing 79 has exactly ONE legal attachment
pattern and TWO actual directed outputs. Denote this two-element set A_s.
Both outputs retain exactly {08,56}.

An R25 inverse would have to reconstruct the support {x,0,8,5,6}.
It contains the triangle 0-6-8-0, so its induced graph is not C5.
All original R25 C5 pools are excluded, including any NEW support using x.
A C7 or longer source requires at least three target matching pairs;
these targets have exactly two. Hence A_s lies outside EVERY original
R25 pool, independently of an enumeration of the new supports.

Withdraw each actual pool edge once and define

    ell_s=c_s sum_(t in P_T(s)) rho_t
            + c_s sum_(t in P_V(s)) rho_t.

Then 0<=ell_s<=2c_s+2(1/2)c_s=3c_s. Add ell_s/2 to each t in A_s.
The complete old row remains one, with nonnegative entries. Every other
old edge of that row is retained unchanged. Reversing Q produces a different
old row, not an additional account for the same row.

The R21 inverse identity at a receiving circle R is

    beta_Q=w_R=1/[4(|R|-1) Phi(E_t)],

and ORIGINAL admission gives W_s>=K(s)>=1. Therefore each selected inverse
direction adds at most 3w_R/2.

## 4. One physical receiving column and one shared reserve

Fix any actual column reached by this policy. Its root is x, its complete
remaining matching is {08,56}, and its retained directed circles are fixed.
The pair 79 occurs as one adjacent block on exactly ONE actual even circle
R. Inverting that block reconstructs the complete old row except for the
two possible Q directions. There are at most TWO selected old inverses,
even if several pool names or source descriptions had been supplied.

Consequently the total selected increment at this one physical column is

    Delta_t<=3w_R.

Root x misses 7. If 7 has index j on R, removing the adjacent blocks
starting at j+1 and j-2 leaves 7 as one of the two path endpoints that
would have to join x. These are two distinct invalid blocks for every
even |R|>=4. With two old directions per block they supply one actual
four-direction reserve:

    S0_R>=4w_R,       Delta_t<=3w_R<4w_R.

The complete ledger remains

    1-H_t = S0(t)+SK(t)+SW(t),

with every other circle, every unchanged original qualified inverse and
every COMPLETE W included. Only one copy of the four missing directions
is spent. This proves H_t+Delta_t<=1 simultaneously for ALL C_shift rows,
with a spare amount at least w_R on the operated circle. No other selected
repair arriving at x is silently included in this bound.

This proof also yields a reusable local sufficient condition: a shifted
actual root with two legal common exits, a combined loss <=3 beta/W,
one reconstructible borrowed block per receiver, at most two inverse
directions, and four actual missing directions on that same circle admits
the same restoration. Legality, the pool exclusion, the physical-block
uniqueness and the missing-direction premise must each be established in
an application; they are not consequences of the scalar inequality.

## 5. Unbounded genuine same-direction double-positive witness

Let N>=60 be even and q=5N-7. Partition O into four sets of N vertices,
each carrying any fixed directed pure C_N, and a set
{z_0,...,z_(N-8)} of N-7 vertices. Use

    M={08,79,56},
    Q=(10,x,z_0,z_1,1,z_2,z_3,2,z_4,z_5,3,z_6,z_7,4,
       z_8,...,z_(N-8)).

Q has length N-1. It contains the six core vertices in the order 10,x,1,2,3,4.
Only 10,x are consecutive; every other pair of consecutive core occurrences
has at least two ordinary vertices between it. Together with the four
pure even circles and four satellites this is a complete old source on
n=5N+25 vertices.

The matching-cross G counts are exact:

| Core Q vertex | F-neighbors among {0,8,7,9,5,6} | Missing count |
| --- | --- | ---: |
| 10 | 0,6,9 | 3 |
| x | 0,5 | 4 |
| 1 | 0 | 5 |
| 2 | none | 6 |
| 3 | none | 6 |
| 4 | 5,7,9 | 3 |

Thus r_Q=27. Each satellite has r=29 because its bridge reaches the matched
vertex 0. Its original positive-part K term is zero, and its actual I degree
is independently zero: a legal cross pattern would need two distinct
satellite-to-matching F edges, whereas only one exists.

At every release of Q at least one cyclic neighbor is ordinary. Thus the
double-absent-pattern correction in the literal R36 degree identity is
zero, including near the adjacent pair 10,x. Summing all three pairs gives

    D=4(3(N-1)-27)=12N-120,
    Phi(E_s)=2N/(N-1),
    A_Q=5N/[2(N-1)],
    beta_Q=1/(10N),
    ORIGINAL K=COMPLETE W=(6N-60)/(5N)>=1,
    c_s=1/(12N-120).

This is original qualification, not admission inferred from W alone.

For EACH of its four actual pools separately, consume any adjacent block
on any of the four retained pure C_Ns. Each resulting old Q has only the
pool root 10 as a core vertex and has matching-cross r=2. Its satellite
channels are zero. Every one of these 8N distinct old directions satisfies

    D_pure=12N-20,
    K_pure=W_pure=(6N-10)/(5N)>=1,
    f_pure=1/(12N-20).

They are actual distinct inverses, retain the actual mixed circle and
directions, and are only a SUBSET of all old traffic. Hence every actual
pool has its own complete load bounded below by

    H_t>=8N/(12N-20)=4N/(6N-10)>1/2.

At T10 rho=1. At each V10 pool,

    (N+5)/(4N)<=rho_t<=1/2.

For the SAME directed old row,

    ell_T=2c_s>0,
    (N+5)c_s/(2N)<=ell_V<=c_s,
    5(N+1)c_s/(2N)<=ell_s<=3c_s.

Both losses are strictly positive for every even N>=60, while the original
root has zero common-borrow exits. At N=60, r=27,D=600,K=W=1,c_s=w_R=1/600.
The shifted two-output policy restores this one loss, once. The reverse Q
direction remains a second actual row and shares the same physical-column
reserve.

## 6. Scope, failed routes, and the first remaining obligation at checkpoint

Established analytically: the exact modified graph; all literal operations
for C_shift; complete matching/selector reconstruction; the all-cover local
shifted-root certificate; and the unbounded positive family of section 5.

Not established by sections 1--5: the entire modified graph's joint table,
all new induced odd supports, new weak-neighbor behavior of U10 and
single-active T10, or simultaneous capacity for other policies that also
arrive at root x. The original R50 all-cover theorem cannot simply be
transferred to a graph with this extra vertex.

The first checkpoint's next obligation is to restore ALL other actual
losses and combine their true receiving-column loads. A local fixed-policy
failure does not prove a full-I deficient cut. If complete actual slack
fails, a genuine R36 legal residual chain is needed. No such failure or
necessity is asserted here.

The interrupted run's alternate eight-core manuscript and exploratory weak-x
route concern different exact graphs. They are not substituted for the
present graph and their old PASS records do not verify the present result.

## 7. Evidence and formalization boundary

Fresh issue retrieval, independent mathematical review, literal N=60
diagnostic, exact source bindings and subsequent publication receipts are
kept under `audit/narayanan01/round51_resumed/`. The first checkpoint
separates mathematical proof from executed checks. Pending runs are not
called successful.

The existing R50 finite-row conservation theorem requires nonempty exits
and disjoint pool/exit sets, with no equal-cardinality assumption. The
separate general two-pool increment theorem applies here because both
pool sets and the repair set have cardinality two. Its old four-element
corollary is not reused with changed premises.
Graph embeddings, original K/W, exit existence and the entire unbounded
construction remain analytical unless explicitly stated otherwise.

Only the research branch may advance. Main, CRIM and Draft PR #5 are
unchanged; no reply, closure, merge, promotion, reset or force push.

## 8. Wider theorem: every large-circle R25 source on this exact graph

This continuation is made AFTER the strict checkpoint was actually published
and read back at
[342bd92dd00871d880482a2ad67ae71cb1bcff34](https://github.com/hang4309/open-math-research/commit/342bd92dd00871d880482a2ad67ae71cb1bcff34).
The graph is still exactly section 1, including N_F(x) in the core being
{0,5,10}. No graph replacement is made.

**Theorem.** For every odd q>=1, take ALL original R21 rows satisfying their
ORIGINAL K>=1 on this graph. Add ALL original R25 source directions whose
residual even cover has between one and five actual circles, each of length
at least 128. There is an explicit simultaneous nonnegative table through
the original legal relations, with every included old and new row exactly
one and every physical column at most one.

The included even circles may have unequal lengths, arbitrary actual tours,
any partition of the residual vertices, and both directions. All eligible
induced core odd supports, including new supports containing x, are included.
No size enumeration or exhaustive list of the new supports is needed for
this theorem. Short-circle covers or covers with more than five circles
are not asserted to be covered by this section; section 14 enlarges the domain.

Use the R50 allocation for its original eight core supports, and for every
other actual selected support U use weight 1/|U| on each root in each source
direction. More generally the proof permits any source-group root allocation
whose two actual directions each have row sum one and whose aggregate h_t
on each physical pool lies in [0,1]. Reconstruction makes each group unique;
this is one h_t per actual target.

This theorem uses the ordinary-root policy of sections 9--11 for EVERY
affected old row. It does not superimpose the optional x-shift of sections
1--5 on columns already budgeted by a different policy.

## 9. All source geometry and the complete original qualification bound

Every bridge lies on no cycle. Therefore each satellite in a complete
original R25 cover must be its entire C5: no 2-cycles are permitted, and
there is no other internal covering cycle. There are four retained odd
satellites.

An ordinary vertex in a main-block cycle of length >=4 sees every other
main-block vertex and creates a chord. Hence every main-block induced
long odd support lies entirely in the TWELVE core vertices. At most two
vertex-disjoint such supports can occur, as each has at least five
vertices. Their number is k-4, which is positive and odd in the original
R25 negative-source domain. It is therefore exactly ONE. Every source
has k=5, one core support U of length 5,7,9 or 11, and the four satellites.
The original selector chooses U because core labels precede satellites.

For example (x,5,7,9,10) is a new induced core C5, actually included here.
The argument covers it and every other qualifying support without claiming
that the old R50 support list is exhaustive on the new graph.

At a pool of an included source, the complete deletion matching has
m-1=(|U|-1)/2 pairs. Every original I inverse has matching size m>=3,
one operated main-block odd circle Q, exactly the four satellite odd
circles, and the other actual residual even circles. All its matching
vertices lie in the main block.

Each satellite has at most ONE F-edge to the matching vertices. Its
actual I degree is zero, and its original K term is also zero: with
length five its cross count is at least 10m-1, so
m-r_sat/5 <= -m+1/5 < 0. Thus the COMPLETE W of every relevant inverse
is supplied by its ONE main-block Q channel.

Let R be the consumed even circle and ell=|R|-1. At every relevant
pool or ordinary-root receiving column there are at most five actual
even circles and each has length at least lambda, where lambda>=128.
For EVERY original inverse, including the unchanged ones, the main-block
matching vertices and Q vertices have disjoint core parts. If their core
counts are a,b then a+b<=12 and ab<=36. All ordinary-main cross pairs
are F-edges. Therefore

    r_Q=e_G(Q,M)<=36,
    ell>=lambda-1,
    A_Q=Phi(E_t)<=5 lambda/[2(lambda-1)].

The original R21 qualification calculation, with no change of gate, is

    W_s>=K_s
       >= [3-36/(lambda-1)] / [5 lambda/(2(lambda-1))]
       = kappa(lambda)=(6lambda-78)/(5lambda)>1.           (51.1)

This applies to ALL actual inverses of a receiving column, not only to
rows that will be changed. It needs no assertion that those other inverse
matchings have four core vertices. That latter fact is used only for
the affected-row counting argument below.

The raw formal R21 inverse-slot sum at every such column is exactly one:

    sum_(actual even R) 2|R|/[4(|R|-1)Phi(E_t)] = 1.

Consequently its COMPLETE normalized old load satisfies

    H_t=sum_(ALL qualified actual inverses) w_R/W_s
        <=1/kappa(lambda).                              (51.2)

## 10. Restore the one loss over all good ordinary roots

Fix any old direction s that reaches an included positive-demand pool.
Its complete old matching contains at least four core vertices, the
endpoints of the pool's induced-support deletion matching. Thus Q contains
at most 12-4=8 core vertices. This holds even when many different pools
withdraw from s, because it is one actual old matching.

Only main-block core vertices can be roots of its selected pools:
the original selector picks the unique core support. For a fixed root
and a borrowed matching pair there are at most two cross patterns and
two output directions. Therefore, with P_s the SET of ALL actual active
pool targets of this old direction,

    |P_s|<=4m*8.                                        (51.3)

This deliberately uniform bound includes new supports, weak neighbors,
several possible roots, and all coincident descriptions. Every edge in
P_s operates the same Q and has the same normalized old weight
c_s=beta_Q/W_s. Withdraw each actual edge once:

    ell_s=sum_(t in P_s) rho_t f_st,
    0<=ell_s<=32m c_s.                                  (51.4)

Let G_s be the vertices of Q which, together with their two actual cyclic
neighbors, are ordinary. Each of at most eight core positions excludes
itself and at most its two neighboring positions. The actual cyclic-set
union bound gives

    g_s=|G_s|>=|Q|-3*8>=lambda-25>0.                     (51.5)

For each root in G_s, borrow EVERY one of the m matching pairs, use BOTH
cross patterns, and keep BOTH output directions. All these operations are
legal: the two Q-neighbors are ordinary and see every matching endpoint.
Their actual target identities are distinct. Roots differ as singleton
paths; borrowed pairs differ as remaining matchings; the two distinct
endpoint attachments and the two directions give distinct directed cycles.
Let A_s be this full actual exit set. Then

    |A_s|=4m g_s.                                       (51.6)

An output's ordinary root sees all 2m-2>=4 remaining matching endpoints.
Its reconstructed induced graph cannot be a chordless odd cycle, whose
root would have degree two. Hence A_s is disjoint from EVERY original R25
pool, including supports or residual profiles outside this theorem.

For every affected row use the one formula

    f'_st=f_st-1_(t in P_s) rho_t f_st
                  +1_(t in A_s) ell_s/|A_s|.             (51.7)

For ell_s=0 this leaves the row unchanged. The existing general finite-row
conservation theorem proves nonnegativity and the complete unit row.
There is no type-specific extra row balance. Every final old edge is at
most one since its whole row is nonnegative and sums to one, respecting
the unrestricted R36 legal ceiling.

For a selected actual receiving edge, (51.4)--(51.6) imply

    ell_s/|A_s|<=8c_s/g_s
               <=alpha(lambda)c_s,
    alpha(lambda)=8/(lambda-25).                        (51.8)

## 11. ALL actual receiving competitors fit ONE full SW account

Fix an actual receiving column t. Its residual even-circle multiset is the
same as that of an included pool reached by a contributing row: changing
the release root or borrowed pair preserves the new-circle length and
all retained actual circles. Thus it still has at most five actual even
circles, each of length at least lambda.

Every contributor in (51.8) is an actual original inverse direction of
this SAME column, with c_s=w_R/W_s for its actual consumed circle R.
There is no duplication by support, root type, recovery policy or borrowed
block label. Give unchanged directions increment zero and sum over the
COMPLETE old inverse set:

    Delta_t<=alpha(lambda) H_t,
    H_t+Delta_t<=[1+alpha(lambda)]/kappa(lambda).          (51.9)

Different circles may have different w_R and different old rows may have
different W_s. The inequality is termwise against each old normalized
edge and therefore retains those differences exactly.

The explicit slack margin is

    1-[1+alpha(lambda)]/kappa(lambda)
      =(lambda^2-143lambda+1950)/
         [(6lambda-78)(lambda-25)] > 0,                 (51.10)

because its numerator equals

    (lambda-128)(lambda-15)+30>0   for lambda>=128.

At the endpoint,

    kappa(128)=69/64, alpha(128)=8/103,
    H_t<=64/69,
    H_t+Delta_t<=2368/2369,
    remaining margin>=1/2369.                           (51.11)

This is COMPLETE normalized column slack. At these ordinary-root columns
every formal adjacent-block inverse is legal, because the root sees both
remaining path endpoints on every actual even circle. Equation (51.1)
admits every one of these inverses under the ORIGINAL K gate. Hence

    S0(t)=0, SK(t)=0,
    SW(t)=sum_(ALL actual inverses) w_R*(1-1/W_s)
         =1-H_t.

The restoration is paid entirely from actual SW. Counting only missing
slots here would give zero despite a valid positive repair. There is no
additional W_s-1 account to spend after normalization.

No repair enters an active pool. There, proportional withdrawal from ALL
its old inverses, followed by its unique new h_t, gives

    (1-rho_t)H_t+h_t=min(1,H_t+h_t)<=1.

Every included new direction has row sum one by its allocation; every old
row is restored once; every other column is unchanged. This proves the
entire auxiliary source-union theorem of section 8, and therefore its
corresponding R36 cuts, by an explicit simultaneous flow.

All relevant columns have singleton path and four retained odd cycles.
The recorded one-odd S/C/P and modern layers have at most two retained
odd cycles. The recorded R22 triangle-splitting target has no long even
cycle; the present targets have at least one. Recorded nonempty-path
extensions have path length at least two. F is connected, so the old
independent-component extension does not enter. ALL original R21
same-spectrum traffic is already in H. Any additional mechanism proposed
later must enter the actual ledger before its capacity is reused.

The family of section 5 with any even N>=128 is inside this new domain,
so the theorem contains real positive coupled rows with zero original
common-borrow exits. A newly induced support such as (x,5,7,9,10) also has
actual included sources: retain four pure C_Ns, and use the remaining
N-7 ordinary vertices to separate the other seven core vertices around
one actual mixed C_N. Thus the new-support coverage is nonvacuous.

## 12. A reusable ordinary-root sufficient condition

The argument depends on finite core size rather than the exact eighteen
old core edges. Here is a more general analytic sufficient condition.

Let an exceptional core C have c>=5 vertices and be completely F-joined
to a nonempty ordinary clique. Keep four single-bridge C5 satellites,
and take an integer t_max>=1. Select
R25 groups with ONE core induced odd support of length at least five,
the four satellites, and between one and t_max residual even circles,
each length at least lambda. The fixed order selects the core support.
Give each new source direction a nonnegative root allocation of total
one, and each actual new pool aggregate h<=1. Keep all original-qualified
R21 old rows and their complete normalization.

Put b=c-4, d=floor(c^2/4), and suppose

    lambda>1+3b,
    3(lambda-1)>d,
    kappa=2[3(lambda-1)-d]/(t_max lambda)
          >=1+b/[lambda-1-3b].                          (51.12)

Then the same ordinary-root policy gives a simultaneous legal unit-row,
column-at-most-one table for this selected source union.

Indeed every affected Q has at most b core vertices, so its actual pool
count is at most 4mb and its good-root count is at least
lambda-1-3b. Every receiving inverse has matching-cross count at most d,
so its ORIGINAL K and complete W are at least kappa. The termwise added
load is at most b/[lambda-1-3b] times the actual old edge. Sum over the
complete receiving inverse set and use (51.12). Legal exits and pool
exclusion are exactly as in section 10.

The one-core-support hypothesis is explicit here; it is not deduced for
arbitrary larger cores. On the present c=12 graph it was independently
proved in section 9, and t_max=5,lambda=128 satisfy (51.12) with strict
margin. This is a sufficient domain, not a necessary threshold, nor a
solution for arbitrary original R25 covers.

## 13. Obligation at the five-circle checkpoint (superseded by sections 14--15)

The exact modified graph is now covered for ALL original-qualified R21
rows jointly with ALL original R25 sources whose residual cover has
at most five circles, each at least 128. Within this stated domain,
new supports, U10/single-T10 weak neighbors and all actual receiving
competitors are handled by one ordinary-root policy, without listing
the new support table or sending any restoration to x.

The first remaining obligation is to admit the excluded SHORT-circle
covers or covers with more than five circles, together with this current
source union and all original old rows. Near W=1 the uniform SW certificate
may be unavailable, and there may be too few good ordinary roots. One
must compute the true losses and complete S0+SK+SW of the proposed
receivers, then use genuinely legal R36 relays if those direct columns
are actually insufficient. Merely failing (51.12) proves nothing about
the full R36 cut.

The strict N=60 two-exit certificate remains valid but its numerical
diagnostic is BELOW the lambda=128 threshold. It is not described as a
finite validation of the wider theorem. The latter is an analytic
all-length argument with separately scoped finite/real Lean contracts.
No new graph-order sweep is required or used.

## 14. Further continuation: many-circle pools have no originally qualified I traffic

The five-circle restriction can be relaxed structurally. For a selected
support U write |U|=2m-1, so m is one of 3,4,5,6, and let t be the number
of actual residual even circles. In this section p denotes a physical
column, while t denotes this circle count. There is no t=0 R25 source on the present
graph: q>=1, and an ordinary vertex cannot be in any induced odd support
of length at least five or in a matching of the original zero-matching
source. It must belong to the residual even cover.

### 14.1 All t>=2m pools: zero original-qualified old occupation

For ANY such physical pool, every I inverse has exactly the one main Q
channel and four zero-contribution satellite channels established in
section 9. Its exact original gate is

    K_s=(m-r_Q/|Q|)_+ / Phi(E_p).

Each actual even circle contributes |R|/[2(|R|-1)]>1/2. Therefore

    t>=2m  ==>  Phi(E_p)>t/2>=m  ==>  K_s<1.

No inverse passes the ORIGINAL gate. Thus the COMPLETE old load H_p is
ZERO, not just bounded by one. This holds for arbitrary actual circle
lengths, including C4; no minimum-length condition is imposed here.

Every such new source direction may consequently be inserted with its
prescribed unit-row allocation and each aggregate h_p<=1, without
withdrawing or restoring any old mass. A large actual W would not
authorize admitting these rejected inverse rows; the gate remains K>=1.

There is a sharper profile criterion that also closes some LOW-count,
SHORT-circle cases. At a true R25 pool the root v belongs to every
reconstructed Q. Among the 2m-2 endpoints of the complete deletion
matching D, it sees exactly two, because F[U] is an induced cycle.
Therefore EVERY old inverse has r_Q>=2m-4. Put B=max_(R in E_p)|R|.
The original gate of any actual inverse through R consequently satisfies

    K_s <= [m-(2m-4)/(|R|-1)]_+ / Phi(E_p)
        <= [m-(2m-4)/(B-1)] / Phi(E_p).

The last numerator is positive for m>=3 and |R|>=4. Thus the strict
actual-profile test

    Phi(E_p) > m-(2m-4)/(B-1)                            (51.14)

implies H_p=0. The t>=2m result is a special case. Equality in (51.14)
is NOT included: K=1 can then remain admissible. This is a test for actual
R25 POOLS, not an assertion that non-pool ordinary receivers have zero H.

This improvement has a concrete nonempty short-circle instance. Take
q=9, O={o_0,...,o_8}, selected support T, four satellites, and residual
circles

    (1,o_0,2,o_1), (3,o_2,4,o_3),
    (5,o_4,6,o_5), (x,o_6,o_7,o_8).

All are actual C4s. Here m=3,t=4, Phi=8/3>7/3, so every pool has zero
original-qualified old occupation. At its root-10 pool with matching
{08,79}, the adjacent block {x,o_6} on the last C4 DOES give a legal inverse
Q=(10,o_7,o_8), M={08,79,{x,o_6}}, with r=2 and exact K=W=7/8.
This explicitly distinguishes no qualified inverse from no legal inverse.

### 14.2 The remaining low-count layers, with the actual matching size

When 1<=t<=2m-1, keep the actual m in the previous estimates. The deleted
induced support already matches 2m-2 core vertices, so an affected Q has
at most

    b_m=12-(2m-2)=14-2m

core positions. For residual circles of length at least lambda, the same
one ordinary-root policy has

    g_s>=lambda-1-3b_m=lambda-43+6m,
    |P_s|<=4m b_m, |A_s|=4m g_s,
    Delta_p<=alpha_m(lambda) H_p,
    alpha_m(lambda)=b_m/(lambda-43+6m).

For ALL actual receiving inverses, including unchanged directions, retain
r_Q<=36 and t<=2m-1. ORIGINAL qualification and COMPLETE W satisfy

    W_s>=K_s>=kappa_m(lambda)
      =2[m(lambda-1)-36]/[(2m-1)lambda].

Consequently the exact same weighted-column argument gives

    H_p+Delta_p<=[1+alpha_m(lambda)]/kappa_m(lambda).

The margin numerator, after putting it over its positive denominator, is

    P_m(lambda)=(lambda-2m-72)(lambda-43+6m)
                       -(2m-1)lambda(14-2m),

and the margin is

    P_m(lambda)/
      { [2m lambda-(2m+72)] (lambda-43+6m) }.             (51.13)

The following are certified sufficient EVEN length cutoffs, with explicit
positive factorizations. They are not claimed to be necessary for the
actual graph or for the full R36 relation.

| m | Possible support length | b_m | Sufficient lambda_m | Positive expression for P_m(lambda) when lambda>=lambda_m |
| ---: | ---: | ---: | ---: | --- |
| 3 | 5 | 8 | 128 | (lambda-128)(lambda-15)+30 |
| 4 | 7 | 6 | 130 | (lambda-130)(lambda-11)+90 |
| 5 | 9 | 4 | 124 | (lambda-124)(lambda-7)+198 |
| 6 | 11 | 2 | 108 | (lambda-108)(lambda-5)+48 |

The table bounds every possible support size; it does not assert that
induced supports of every listed length occur in this particular core.

In particular, **ALL original R25 sources with every residual circle
length at least 130 are now included, with NO restriction on the number
of circles.** For t>=2m use the zero-occupation proof; for t<=2m-1 use
(51.13). At lambda=130 the exact parameters are:

| m | kappa_m(130) | alpha_m(130) | Certified receiving margin |
| ---: | --- | --- | --- |
| 3 | 27/25 | 8/105 | 2/567 |
| 4 | 96/91 | 2/37 | 1/1184 |
| 5 | 203/195 | 4/117 | 4/609 |
| 6 | 738/715 | 2/123 | 1399/90774 |

As lambda increases, kappa_m increases and alpha_m decreases. Every
ordinary-root receiver in this uniform >=130 domain therefore retains
at least 1/1184 of its total unit capacity.

The scalar certificate for the m=4,t<=7 uniform bound fails at lambda=128
(margin -9/6431) and at 129 (margin -1/3740). These are failures of THIS
coarse certificate, not complete-column failures, actual graph witnesses
of overload, or deficient R36 cuts.

### 14.3 One common policy for the UNION of the certified domains

The final joint source domain includes all original-K-qualified R21 rows,
and every original R25 source meeting at least one of:

1. the actual profile test (51.14), including every t>=2m profile,
   with no further residual-length restriction;
2. 1<=t<=5 and every residual circle length at least 128;
3. 1<=t<=2m-1 and every residual circle length at least lambda_m in the table.

There is ONE old-row formula (51.7), using the SET of all admitted active
pools, and ONE exit distribution over all good ordinary roots and all
borrowed matching pairs. No repair is added a second time when two
certificates apply.

On an actual old row, every pool edge operates the same Q and produces
the same even-circle length multiset. Changing the release root or
borrowed pair preserves that multiset and the matching size. At an
actual receiving column, all contributing inverses therefore have the
same m, t and actual target length profile. Each physical column uses a
valid bound for THIS profile: section 11 or section 14.2. The pools admitted by (51.14)
have no ORIGINAL-K-qualified old inverse, and ordinary-root repairs never enter
any R25 pool. This proves the whole UNION simultaneously, without
private budgets for the overlapping domain descriptions.

The new empty-pool fact and the matching-sensitive thresholds have their
own independent symbolic review and exact rational calculation record
in `audit/narayanan01/round51_resumed/circle_count_review/`. They are
analytical results. The seven new public Lean theorems formalize the
finite counting/weighted-column engine and the earlier >=128, at-most-five
scalar interface; they do not encode this matching-sensitive graph
classification or assert that its extra thresholds are separately
formalized.

## 15. Final remaining obligation and exact execution status

The first unclosed domain on THIS modified graph is now a source with
1<=t<=2m-1 which fails the strict empty-profile test (51.14), whose shortest
residual circle is below the applicable cutoff, and which is not already
in the at-most-five, >=128 domain. The many-circle case t>=2m and every
profile satisfying (51.14) are CLOSED by the original gate, even with
short circles; they must not be carried forward as unresolved occupation
problems.

For the remaining short-circle domain, the task is to combine exact
source losses with the actual COMPLETE S0+SK+SW at shared receivers.
Ordinary-root counts and uniform K margins alone may be insufficient.
A real R36 residual chain is required only after a proposed direct
repair is shown to exceed actual full column slack. No full-I deficient
cut, necessary relay, or universal theorem has been established.

### 15.1 A further closed short-circle receiving class

One genuine short-circle shared receiver can already be closed completely,
including ALL originally qualified inverses that could lose any R25 pool
mass. This is a partial column-family certificate; it does not assert a
joint table for every short-circle source.

For every even e>=6 take q=e-1 and O={o_0,...,o_(e-2)}. Fix the actual
target with root 10, matching {79,{o_1,o_2}}, the four satellite directions,
and the TWO actual even circles

    R=(0,8,o_0,6,5,x),
    S_e=(1,2,3,4,o_3,...,o_(e-2)).

The target covers the entire graph, of order e+31. The two relevant inverse
blocks of R are 08 and 56. Their two old directions each have

    Q_T=(10,o_0,6,5,x), M_T={08,79,{o_1,o_2}},
    Q_V=(10,x,0,8,o_0), M_V={56,79,{o_1,o_2}}.

All matching/edge/cover identities are real. The exact original
cross count is r=9 for each. The literal double-absent-pattern counts
are respectively 5 and 3, so the exact degrees are

    D_T=4(3*5-9)+2*5=34,
    D_V=4(3*5-9)+2*3=30.

Satellite channels are zero. Put

    A=Phi({R,S_e})=3/5+e/[2(e-1)]
                 =(11e-6)/[10(e-1)] <= 6/5.

Thus both rows pass the ORIGINAL gate:

    K_T=K_V=6/(5A)>=1,
    W_T=17/(10A)>=17/12,
    W_V=3/(2A)>=5/4,
    w_R=1/(20A)>=1/24,
    c_T=1/34, c_V=1/30.

Each row has exactly four pool outputs, obtained by borrowing {o_1,o_2}
at root 10, and exactly two relevant common receiving exits. In the
T row those exits borrow 08, while in the V row they borrow 56.
The same R50 demands h_T=1,h_V=1/2 imply one-row losses <=4c_T and <=2c_V,
hence per-exit increments <=2c_T and <=c_V. Actual positivity of the V
withdrawal is NOT asserted without its own complete pool H calculation.

The potential old-loss spectrum of this column is exhaustive, not a
private two-row selection. Every inverse retains {o_1,o_2} in its old
matching. Any R25 pool edge of that inverse must borrow this ordinary
pair, since an induced core C5 cannot retain an ordinary matching
endpoint. On R the complete core blocks are 08,65,5x,x0. Block x0 is
structurally invalid; 08 and 65 are exactly the two displayed types.
The 5x inverse has Q=(10,0,8,o_0,6), r=10 and ORIGINAL K=1/A<10/11,
so neither direction is admitted.

On S_e the only all-core adjacent blocks are 12,23,34. Deletion pairs
{79,12} and {79,23} have no cross edge and are not an induced P4.
The pairs {79,34} already contain triangle 4-7-9. None can reconstruct
an R25 pool for any root. Every other block contains an ordinary
vertex and likewise cannot leave two all-core deletion pairs.
This covers both actual circles, including e=6 when their lengths agree.

Consequently the only ORIGINAL-K-qualified inverse directions with any
possible R25 pool loss are the two T directions and the two V directions.
The target itself is outside every R25 pool: its retained matching
contains an ordinary pair and its reconstructed support is not induced C5.

Around R, the root-10 adjacency word is (1,0,1,1,0,1).
The two actual unusable blocks (o_0,6) and (x,0) give ONE four-direction
missing reserve shared by the 08 and 56 repairs. A missing-slot-only
estimate of the selected increment gives

    4/W_T + 2/W_V <=376/85 >4,

so that crude cap would not fit those four slots. This inequality is
a cap comparison, not an observed full-column overload.
Keep the selected old BASELINE too. The four selected baseline directions
plus all their bounded increments satisfy

    (H_selected+Delta)/w_R
       <=6/W_T+4/W_V
       <=632/85 <8.

The eight formal slots here are exactly four actual selected old
directions plus the four actual missing directions. Every OTHER qualified
old inverse on R or S_e is retained and bounded by its own raw weight.
Thus the COMPLETE repaired receiving column obeys

    H+Delta <=1-(48/85)w_R <=83/85.                       (51.15)

This spends the four missing slots together with the selected directions'
actual normalization slack ONCE. It does not discard the other old flow,
and it does not allocate a separate reserve to each borrowed block.

The independent fixed e=6 literal check and the all-e algebraic derivation
are in
[the short-profile review](../audit/narayanan01/round51_resumed/circle_count_review/NEXT_PROFILE_REVIEW.md).
This receiving class is now closed under the stated direct repair.
Do not rerun it as the next failure example. The remaining obligation
is the simultaneous accounting of the OTHER short-profile columns and
new-source losses. Any later added R36 relay traffic must enter the
current column ledger before the spare capacity is used.

### 15.2 Actual execution and preservation

Actual local formal verification compiled the seven-definition/seven-theorem
module `Narayanan51ShiftedRoot.lean`, source SHA256
`c32e7e37bcfebb070dbbabbf6624df4e3a65a483f7d0805fc54e64da397be28d`,
under pinned Lean 4.36.0. A verifier froze independent definitions and
complete typed wrappers before reading the implementation. Fresh project
objects were rebuilt for R50/R51 and those checks. All 28 final public/audit
axiom closures use only propext, Classical.choice and Quot.sound.

The first frozen-wrapper run failed because its call omitted an explicit
natural parameter. The original failed run and its detected recovery
sorryAx were preserved and rejected. A separate one-line CALL-ONLY adapter
added that parameter; all theorem types, independent definitions and
implementation bytes stayed unchanged. The second fresh run passed.
The implementation's own two compile failures and one printing-option
failure also remain in the record.

The portable replay actually reran the single N=60 control and reproduced
all four scientific files exactly after decompression. It did not enlarge
the diagnostic or test the >=128/>=130 domains by extrapolation.
Local portable CI also freshly compiled the exact modules and accepted
the 28-closure gate. Remote CI is a separate publication receipt attached
to its actual commit SHA, not inferred from these local runs.

All interrupted unpublished R51 material was archived with exact per-file
hashes, including its alternate graphs, computations and failed attempts.
That archive is evidence preservation, not certification of those other
graphs as the present result. The accepted proof, current HANDOFF and
first unclosed obligation are the present resumed files.



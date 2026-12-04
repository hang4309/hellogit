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
matching M={08,79,56}, four retained satellite C5s, and an operated odd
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

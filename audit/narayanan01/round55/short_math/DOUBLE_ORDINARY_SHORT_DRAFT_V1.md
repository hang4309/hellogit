# R55 drafter result: both actual ordinary C4 channels, one short receiver

Status: analytic drafter proof for independent review, based on exact R50+x.
This proves all short-direction restoration for the full two-ordinary-C4
domain, including an unbounded positive-loss family. The long-direction
restoration is a separate obligation in this draft. It is not a proof of
the arbitrary-graph Narayanan conjecture. No CI or Lean coverage is claimed.

Baseline tree: remote commit 805145cf9ff3cce775c50da097c60a4ea063ccda.
The original R21 gate, the complete original W, both actual directions,
the R50/R51 root allocation, and the actual R25 selector are unchanged.

## 1. Actual source domain and complete original inverse data

Use the exact twelve-core R50+x graph, an ordinary clique O joined to
every core vertex, and four singly attached C5 satellites. The core edges
are 01,12,23,34,45,56,60,47,78,80,49,9-10,10-0,58,79,6-10,57,68,x0,x5,x10.
The satellites and vertex order are exactly R51 section 1.

Admit, provisionally for this short-direction statement, every original
R25 source with two different actual ordinary C4s and an actual even
circle of length e, for every even e>=28. Both C4 vertex sets and tours
are retained as physical data. All induced core supports, all covers,
and both directions are included. If U is its selected support, put
|U|=2m-1; 3<=m<=6 is a safe range. No support existence at each size is
asserted. R51 proves that the four retained odd cycles are the satellites.

At every such target the COMPLETE normalization is

    A = 4/3 + e/[2(e-1)] = (11e-8)/[6(e-1)],
    w4 = 1/(12A), we = 1/[4(e-1)A], 16w4 + 2e we = 1.       (1)

For any structurally legal original inverse through an actual R of
length L+1, let Q be its reconstructed odd cycle, let M be its COMPLETE
m-pair matching, let r count absent F incidences between Q and V(M),
and let J count double-absent attachment patterns over all Q roots and
all actual matching pairs (one count for each of the two patterns).
Then

    D_I = 4Lm-4r+2J,
    ORIGINAL K = max(0,m-r/L)/A,
    COMPLETE W = D_I/(4LA).                                (2)

Each of the four satellites has at most its single F bridge into M.
Its I degree is zero and its positive-part K term is zero. Thus (2)
really is the COMPLETE K and W; no other odd channel was omitted.
Keep only K>=1, using f=1/(4LA W). A rejected direction remains rejected.

## 2. Every affected short row, all its actual pools, and its one loss

Invert either actual ordinary C4 at a pool with core singleton v and
complete induced-path deletion matching D. The entire old source is

    Q=(v,a,b), M=D union {p},

where a,b and both endpoints of p are ordinary, while every endpoint
of D is core. Root v has exactly two F-neighbors in D, and sees both
endpoints of p. Its cyclic Q-neighbors are ordinary. All other Q-to-M
incidences are F edges. Therefore, with J=0,

    r=2m-4, D_I=4(m+4),
    ORIGINAL K=COMPLETE W=(m+4)/(3A)>1,
    f=beta4/W=1/[4(m+4)].                                  (3)

The gate holds for all e>=28 since 3A=11/2+3/[2(e-1)]<=50/9<7<=m+4.

Only release v and borrow p can reach an original R25 pool. Releasing
an ordinary root gives root degree at least four in the reconstructed
support. Borrowing a different pair leaves the ordinary endpoints of p
inside that support, which cannot be an induced odd main-block cycle
of length at least five. Thus there are precisely four geometric pool
edges: both legal patterns and both resulting C4 directions, all with
the SAME other actual C4 and the SAME actual e-circle retained.
Zero-demand pools may be omitted from withdrawal. There are no other
pool edges through satellites or a second source description.

For the SET P_s of these actual positive-demand pools, use each pool's
own original complete load H_t and original aggregate demand h_t:

    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, else 0,
    ell_s=sum_(t in P_s)rho_t f,  0<=ell_s<=4f.             (4)

The original root allocation has h_t<=1. Formula (4) is ONE loss for
the actual old direction. The two reverse Q directions are distinct
rows and are each counted once. Different choices of which physical
C4 was consumed never create an additional account for the same row.

## 3. Four legal nonpool exits, chosen once from the complete source

Choose, using the original fixed vertex order, the least of the two
endpoint pairs d={u,b0} of the induced path U-v. Here u is the endpoint
seen by v and b0 is its mate, missed by v. This is one choice from the
complete source, not a choice repeated per pool. At root v borrow d
instead of p. Both Q-neighbors are ordinary, so both attachment patterns
and both resulting directions give four distinct legal exits. Each
retains p and D minus {d} and contains an actual C4 on d union {a,b}.

The retained ordinary pair p makes all four columns fail the R25
induced-support test. Consequently they are outside every original R25
pool, not only the currently admitted ones. Add ell_s/4 to each exit.
The row remains nonnegative and of total one. In particular the operation
does not spend an additional W_s-1 after the original normalization.

## 4. ONE physical receiving column and BOTH short-channel baselines

Fix a physical receiver t. Its root v is core. It has an actual mixed
C4 C=(u,b0,a,b), with two adjacent core vertices u,b0 and two adjacent
ordinary vertices; v sees u,a,b and misses b0. Its OTHER actual C4 R is
ordinary. Its remaining matching D'=(D minus {d}) union {p} has exactly
ONE ordinary pair p; all its other endpoints are core. Its actual long
circle and all four satellite directions are fixed.

Every modified short inverse entering t must reconstruct one-core Q and
a matching with exactly ONE ordinary pair, as in (3). On C the removed
block must therefore be its unique wholly core block d. This gives at
most TWO modified directions, the reverse Q rows. On the OTHER actual
ordinary C4 R, every inverse matching contains both p and the newly
removed ordinary pair. Such a row has TWO ordinary matching pairs and
cannot lose mass to any R25 pool in the present domain (indeed to any
R25 pool at all). Thus that entire channel has ZERO increment. Swapping
the original names of the two ordinary C4s cannot create a second pair
of arriving rows at t. The physical mixed C4 and its unique core block
recover the actual modified source.

Here is the COMPLETE original short table at this same column. No
qualified unchanged short inverse is discarded.

| Actual channel and block | Directions | Original K | Complete W | Old contribution |
| --- | ---: | --- | --- | --- |
| C, core block d | 2 | (m+4)/(3A) | (m+4)/(3A) | 1/[2(m+4)] |
| C, its unique legal mixed block | 2 | max(0,8-m)/(3A) | 11/(6A) | 0: rejected by original K |
| C, other two blocks | 4 | structurally illegal | not a legal row edge | 0 |
| R, all four ordinary blocks | 8 | (m+5)/(3A) | (m+5)/(3A) | 2/(m+5) |

To verify the second row: the reconstructed triangle is (v,u,o), with
o ordinary. In its complete matching both v and u have degree 4, and
the sum T of cross patterns for (v,u) equals 3: two from p and one from
the mixed borrowed pair {b0,o'}. The remaining core pairs contribute
zero because U was induced. The exact triangle identity is
K=max(0,4+4-m)/(3A), W=(4+4+3)/(6A). Since m>=3 and 3A>11/2, K<1.

For the last row, the reconstructed Q consists of v and two ordinary
vertices. The matching includes the original ordinary p and the removed
ordinary block. Vertex v sees those four ordinary endpoints and its
one remaining core neighbor, so d_M(v)=5, r=2m-5 and J=0. This gives
the stated complete K=W, which is strictly greater than one. Each
of the eight directions has normalized weight 1/[4(m+5)].

Writing H_e for the COMPLETE qualified long inverse load, the exact
baseline is

    C_short = 1/[2(m+4)] + 2/(m+5),
    H_t = C_short + H_e.                                 (5)

All long directions retain THEIR actual r,J,K,W from (2), including
unchanged ones and rejected ones. No lower bound asserting their
qualification is needed for this short restoration.

## 5. One complete H,S0,SK,SW identity; no private circle budget

Define S0 as the sum of formal raw slots that are structurally invalid,
SK as the sum of structurally valid raw slots rejected by ORIGINAL K,
and SW as the sum w_R(1-1/W_s) over admitted slots. All actual circles
are in the sum and every formal inverse direction occurs once. From (1),

    1-H_t = S0(t)+SK(t)+SW(t).                            (6)

The exact short parts from the table are

    S0_short=4w4,
    SK_short=2w4,
    SW_short=10w4-C_short.                               (7)

The COMPLETE quantities also include the actual S0_e,SK_e,SW_e of the
long channel. In particular no claim S0(t)=4w4 is made if the long
circle has further structurally absent slots.

Every arriving short direction adds at most f by (4), and there are
at most two of them. Therefore

    Delta_t <= 2f = 1/[2(m+4)] <= 2w4,
    H_t+Delta_t <= 1-4w4+2w4 = 1-2w4 < 1.               (8)

This spends only ONE actual four-direction missing reserve at C; all
other short and long baseline is retained. It neither gives the two
original C4 channels separate copies of the column capacity nor drops
the second ordinary channel. Any simultaneous long repair must be
checked separately; the intended long policy uses ordinary roots and
therefore does not enter these core-root receivers.

## 6. Literal unbounded T10 positive-loss witness

For EVERY even e>=28 put q=e+1, O={o0,...,o_e}. Retain the four original
C5 satellites, and take the actual original R25 cover

    T=(0,8,7,9,10),
    R1=(o0,o1,o2,o3), R2=(o4,o5,o6,o7),
    S_e=(1,o8,2,o9,3,o10,4,o11,5,o12,6,o13,x,o14,o15,...,o_e).

The seven core vertices outside T are in S_e. Its ordinary vertices
are exactly o8,...,o_e, so its length is e. All consecutive pairs and
the closing pair are actual F edges. These disjoint cycles cover all
n=12+(e+1)+20=e+33 vertices. Any actual satellite directions may be used.
The core support precedes every satellite and is selected originally.

At the T root 10 invert the adjacent block p={o0,o1} of R1. The old row
has Q=(10,o2,o3), M={08,79,p}, E={R2,S_e}. Its data are

    r=2, J=0, D_I=28,
    K=W=7/(3A)=14(e-1)/(11e-8)>1, f=1/28.              (9)

The four root-10/borrow-p outputs are ALL its R25 pools. Each recovers
T and one of the four actual ordinary C4 outputs; the other R2 and
S_e are unchanged. Both reverse Q rows are originally qualified and
provide positive old occupation at all four pools. The original T10
allocation is h=1, so each pool has rho=1 regardless of its other
qualified old traffic. Hence the ONE exact loss of each direction is

    ell_s=4/28=1/7>0.                                  (10)

The canonical endpoint pair is d=08. Each of its four nonpool exits
receives the two reverse old directions, each adding 1/28. Their total
increment is exactly 1/14. All other old traffic remains present as
in (5)--(7). This proves genuine positive loss and a strict unbounded
short-row restoration, without extrapolating a finite control.

The theorem's boundary is explicit: this draft restores all short rows
of the stated full ordinary/ordinary domain; it does not alone restore
long rows or prove a complete new source-union theorem. It asserts no
R36 deficit, relay necessity, or full-I cut failure.

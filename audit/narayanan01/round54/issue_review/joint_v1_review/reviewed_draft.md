# R54 root draft: simultaneous two-/three-core C4 source union

Status: integration draft awaiting independent review. Initial exact HEAD
0431d35c9c40e7db2587a9b116de8cc653c66a8b; first approved partial result
already published at 04dfdcdc6283b5ccee2616df3ed40877045807b5.
This is not a self-approval or a claim of new Lean execution.

## 1. Proposed main auxiliary theorem

On the EXACT R50+x graph, for every odd ordinary-clique size q>=1,
extend the certified R51 section 14.3, both R52 domains and the R53
one-core-C4 domain by EVERY original R25 source having an actual C4
with TWO or THREE core vertices and one other actual even circle of
length e>=28. Keep the original R50 allocations on its eight supports,
the R51 uniform allocations on additional supports, the original selector,
and ALL original-K-qualified R21 rows with COMPLETE original W.
There is a simultaneous legal nonnegative table with every included
actual source row one and every physical column at most one.

All actual supports, partitions, tours and both directions are included.
The claim is unbounded in e and graph order; no graph or long circle is
replaced. It is an auxiliary source-union theorem, not Narayanan01.Conjecture.

As a separate immediate corollary of the long-channel estimate, the same
union may also include the wholly-core-C4 profile at e>=28. This optional
corollary is not used instead of the genuine two-core short-loss proof.

## 2. Complete source geometry and one original table

Use the R53 geometric reduction without repeating its closed theorem:
each satellite is its whole C5 because its only external edge is a bridge;
an ordinary vertex cannot lie on an induced main odd support of length
at least five; twelve core vertices allow at most two disjoint such
supports, so the odd number of main supports is exactly one. Its order
is 2m-1, m>=3. All I inverses in the relevant columns have this matching
size, one main odd channel, and four zero-degree/zero-K satellite channels.

For one actual old direction use f_st=beta_st/W_s with its COMPLETE W.
At every included R25 pool use its complete original H_t and actual
aggregate h_t<=1, and withdraw rho_t f_st, where

    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, otherwise zero.

The included original group is reconstructed uniquely from the root,
all matching endpoints, the actual retained directed cycles and the
selector. Its two directions are not duplicated by a later theorem.
For an affected old row combine ALL its pool losses into one ell_s,
then apply exactly one policy below. No repair enters any R25 pool.

## 3. Exhaustive short cases and their actual policies

The positional classification and original all-core-Q exclusion are
R53 Theorem 53.2, used only at actual pools. They do not remove any
short receiver baselines. The remaining rows are:

* (2,0,2): one-core Q and all-core M. Use the single globally selected
  noncollision core-root block in DRAFT_202_CORE_ROOT_V1.md, SHA256
  a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c.
  Complete K=W=(m+d)/(3A); total loss is at most 4c/[4(m+d)]. All four
  selected exits receive ell_s/4. The exact seven-triangle argument
  excludes the otherwise problematic three-collision m=3,d=3 claw.

* (2,1,1): two adjacent core vertices in Q and one mixed matching pair.
  Use DRAFT_MIXED_SHORT_COLUMN_V2.md, SHA256
  051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f.
  Both possible core-root pool sets belong to the same original row.
  Original K=max(0,a+b-m)/(3A), full W=(a+b+T)/(6A). The original gate
  and fixed-core incidence lemma imply u+v>=1. Restore the entire ell_s
  uniformly over all 2(u+v) ordinary-root outputs borrowing its unique
  mixed pair. All other legal outputs remain unchanged.

* (3,1,2): use the already independently approved and published
  DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md, SHA256
  db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c.
  Its unique qualified short signature has occupied pools but rho=0
  for e>=6. Thus there is no short restoration from this class.

The three actual row classes are separated by the number of core
vertices in Q and ordinary endpoints in M. Prior R52/R53 short rows
have different counts. Long rows have Q length e-1>=27, so none is a
short row. Every actual old row is normalized and restored once.

## 4. Long rows and all actual long receiving competitors

For retained C4 core count k in {2,3,4}, an affected long row has at
most b=8-k core vertices in its actual Q. Use every ordinary root whose
two cyclic Q neighbors are ordinary, all m actual matching pairs, both
patterns and both directions. There are at least

    4m [e-1-3(8-k)]

legal exits, all outside every R25 pool, against at most 4m(8-k) pool
edges. The actual combined loss therefore gives per-edge increment at
most alpha_k beta/W, with alpha_k=(8-k)/(e-1-3(8-k)).

At every ordinary-root receiver ALL formal long inverse blocks are
legal, and each long inverse has at most 12-k core vertices split
between its Q and M. Missing cross edges are only core-to-core, hence
r<=floor((12-k)^2/4). All long original gates pass at e>=28. For k>=2,

    W>=K>=kappa_2=6(3e-28)/(7e-4),
    alpha_k<=6/(e-19),
    kappa_2-(1+6/(e-19))
      =[(e-28)(11e-107)+144]/[(7e-4)(e-19)]>0.

Thus every actual long direction, after its entire restoration, is at
most its original unnormalized beta. Its original complete W is not
changed. For k=3 a stronger complete-column estimate keeps the actual
short geometry and gives

    L<=e/[2(3e-23)],
    Delta_long<=5L/(e-16),
    L+Delta_long<=e(e-11)/[2(e-16)(3e-23)].

These are the actual channel lemmas in LONG_CHANNEL_DRAFT_V1.md,
SHA256 79febc172bcb35b8010dc41ad0ffe9219b85e54d0d04c992284bcd8eaa3ba477.
Its old conditional 49/72 discussion is superseded here by the reviewed
mixed draft's analytic 2/3 bound; it is not promoted as a separate theorem.

## 5. One complete budget at each physical receiver

Let A=(7e-4)/(6(e-1)), w4=1/(12A), we=1/[4(e-1)A]. The exact raw
mass is 8w4+2e we=1. Every physical column uses its full original

    1-H=S0+SK+SW,

with all missing, rejected and qualified inverse directions accounted for.
No separate budget is given to a source support, repair type or orientation.

### 5.1 Core-root (2,0,2) receivers

The signature is core singleton, two-core C4, and all-core remaining M.
The unique wholly-core removed block yields at most two changed rows.
A type-1 selected block has four genuinely missing directions, paying
Delta<=4w4 from the one S0_short. A type-0 selected block has six,
paying Delta<=6w4. All other original short and long W remain in H.

R52 ordinary-C4 and R53 A short receivers have respectively two and one
ordinary remaining matching endpoints. R53 B and all long receivers
have ordinary singletons. Therefore no other repair arrives here.
The actual target cannot be an R25 pool by the full selected-block test.

### 5.2 Ordinary-root, two-core-C4 receivers

These may receive the old R53 B short repairs AND new k=2 long repairs.
They must not be called disjoint. The R53 B full short ledger proves
C+Delta_B<=8w4-19/1008 whenever that short repair is present. The new
long policy proves L+Delta_long<=2e we, including ALL long inverses.
Together the same physical column has load at most 1-19/1008.
If no B short increment arrives, unchanged qualified short entries
have total at most their raw 8w4, and the full load is at most one.
No R53 B short budget is spent a second time.

### 5.3 Ordinary-root, three-core-C4 receivers

If the remaining matching is all-core, the complete short ledger is
the four actual inverse pairs in the mixed draft, with the two literal
original-K decisions, exact W, and BOTH arriving mixed row pairs. The
fixed-support geometry and ORIGINAL allocation table give one shared
h_D(a)+h_D(b)+h_D(c)<=1, implying

    C+Delta_mixed<=2/3.

Combine the complete actual long baseline and all long arrivals from
section 4 in this SAME column:

    H+Delta_mixed+Delta_long
      <=B(e)=2/3+e(e-11)/[2(e-16)(3e-23)]<=121/122<1.

The uniform comparison is the exact identity

    121/122-B(e)
      =(e-28)(87e-782)/[183(e-16)(3e-23)]>=0.

Here S0=0, SK=SK_short, and 1-H=SK_short+SW_short+SW_long. This single
sum pays all short and long increments. The shorter short-only raw
budget can fail: the positive named family has C+Delta_mixed=47/72,
larger than 8w4. It is not a complete-column deficit.

If the remaining matching has an ordinary endpoint, no mixed short
policy arrives. Retain its actual short baseline at most 8w4 and use
the long per-direction raw bound. Its total is at most one. This case
does not apply the all-core short formula to a different actual M.

### 5.4 Other columns and optional wholly-core C4

Ordinary-root four-core-C4 columns receive only long restoration: the
all-core-Q pool inverses fail original K, and (3,1,2) supplies no short
withdrawal. Their exact old short baseline stays at most 8w4, and the
complete long final load is at most 2e we. No other new increment arrives.
The inherited ordinary-/one-core-C4 receivers are otherwise unchanged.
Earlier all-long/five-circle domains are separated by the actual produced
length multiset or matching size. Any ordinary prior old inverse is
already included in the complete H, regardless of source description.

## 6. Row and pool conservation; genuine unbounded positive losses

Each pool has final old plus new load (1-rho_t)H_t+h_t
=min(1,H_t+h_t)<=1. No restoration enters a pool. Each old row gains
exactly its one combined ell_s back over legal exits; every unchanged
row remains at one. Each new direction uses its unchanged unit original
allocation. The physical-column cases above cover all receiving traffic.

For EVERY even e>=28, the literal (2,0,2) family in its draft has
Q=(10,o0,o1), M={08,79,5x}, COMPLETE K=W=2/A and exact ell=1/6>0.
The literal (2,1,1) family has Q=(5,8,o0), M={6(10),79,4o1},
COMPLETE K=W=4/(3A), and exact ell=1/4>0. Both use q=e-3 and actual
long covers of length e. Every vertex and edge is specified in those
drafts; both reverse directions and every original R21 baseline remain.
The first gives four actual nonpool exits; the second gives two.

These examples lie outside the R52 ordinary-C4 and R53 one-core domain,
fail the inherited empty-pool test, and do not satisfy all-long profile
hypotheses. They witness genuine short losses, not merely K-qualification.

## 7. Exact boundary

This argument constructs direct legal restoration with complete columns;
it needs no R36 relay. No full-I deficient cut is exhibited. All fixed-
core tables are finite geometric proofs about the one specified twelve-
core, and all dependence on e is symbolic. Named controls check actual
weights and collisions but are not an e/order extrapolation.

The new union remains a partial domain of the fixed arbitrary-n target.
Two-circle profiles with smaller long e, the ordinary-C4 e=28 gap left
by the R52 threshold, and multiple-short low-count profiles remain open
within this approach. Unrestricted G and the main conjecture remain open.
Graph legality, completeness of the pool classification, allocation facts
and the source-union interpretation are not yet formalized in Lean.

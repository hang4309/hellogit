# R55 joint proof: all actual two-C4 profiles with e >= 28

Root integration draft for independent review. Exact graph and original
selector/allocations only. This is an auxiliary source-union theorem,
not the arbitrary-G Narayanan inequality or a graph-level Lean theorem.

Component proof hashes, verified before integration:

* all short: ce4d7ceb4b00116c6652a76799a9b9044b7752d613d9a0a06a255cb85815bb17;
* all long: 68c7e4b4b8918109f7f72c72092c4d03d85a359c0b26272828365df4d884edb7;
* two-channel positive witness: 42fc853282c74c86a56e3cbe418327aa92f7d900839c72dd7e0f8239497291e3.

## 1. Theorem and the one original table

On EXACT R50+x, for every odd ordinary-clique size q, the certified
R51 section 14.3, R52, R53 and R54 source union can be enlarged by EVERY
original R25 source with residual actual directed even profile {4,4,e},
for every even e>=28. The two C4s may intersect the core in ANY possible
way, have any actual tours and form any actual partition with the long
circle. All selected induced core supports and both directions are
included. Every original R21 row passing ORIGINAL K>=1 is retained,
normalized using its COMPLETE W. There is one legal nonnegative table
in which each included actual row has mass one and each physical column
has load at most one.

The exact graph consists of the R50 core, x adjacent in the core only
to 0,5,10, the odd ordinary clique joined to all twelve core vertices,
and four original C5 satellites each attached by one bridge to 0. The
fixed order puts all core vertices before the satellites. The original
eight R50 supports keep their prescribed root allocations; the three
additional R51 supports keep uniform allocations. The canonical R25
selector and both directions are unchanged.

The R51 geometric reduction applies: every satellite in a relevant
R25 source is its whole C5. The selected main odd support is an induced
core C5 or C7. At an actual inverse, the four retained odd cycles are
exactly these satellites, and their original K terms and actual I
degrees are zero. There is one operated main odd circle. All other
original R21 rows remain in the overall table and are excluded from
these particular target columns only by the exact inverse identity.

For each physical pool t let H_t be the complete original qualified
normalized I load and h_t its original aggregate new demand. Use

    rho_t=max(0,H_t+h_t-1)/H_t if H_t>0, else 0.

Then 0<=rho_t<=h_t<=1 and (1-rho_t)H_t+h_t<=1. The actual group is
recovered uniquely from the root, ALL matching endpoints and all
retained directed cycles. No group or direction is reissued under a
second theorem. For one affected actual old row s, subtract rho_t f_st
at all its active pools and form ONE loss ell_s from that whole set.

## 2. Exhaustive affected old rows and conservation

The created even circle is either one of the two actual C4s or the
actual e-circle. The main old odd length is therefore 3 or e-1; these
are different at e>=28. The produced actual length multiset and old
matching size are invariants of every operation of this main row.

At every physical column

    A=(11e-8)/[6(e-1)], w4=1/(12A), we=1/[4(e-1)A],
    16w4+2e we=1.

For every actual inverse use its own cross count r and double-absent
pattern count J, giving complete

    K=max(0,m-r/L)/A, W=[4Lm-4r+2J]/(4LA).

No entry is admitted through W in place of K. Structurally legal
unchanged directions retain these same quantities even if a pool-only
exclusion lemma applies to a different row geometry.

All affected short rows have one-core Q=(v,a,b) with a,b ordinary.
Two-core Q pool rows have a,b degrees at most four by the exact-core
incidence lemma, and original K<=5/(3A)<1. All-core Q pool rows remain
excluded by the stronger original R53 core-triangle bounds. These
facts are applied at pools only. For the admitted one-core Q rows,

    K=W=(m+d_M(v))/(3A), m+d_M(v)>=6,
    f=1/[4(m+d_M(v))].

The all-short proof classifies the complete matching into one ordinary
pair, one mixed pair, or all-core pairs. The first two restore ell_s
over the four core-root exits using the canonical induced-path endpoint
pair. The all-core case chooses the single global noncollision pair
from (v,M), using the existing exact-core obstruction when m=3,d=3.
All four exits are legal and outside EVERY original R25 pool. Each
gets ell_s/4. The actual row regains exactly its one total loss.

For every affected long row, the original shared allocation bound
sum_v h_D(v)<=1 holds for each complete deletion matching D. For a fixed
borrowed pair there are at most four actual outcomes per root, so

    ell_s<=4m beta_Q/W_s.

This includes all active support choices and tours with their own rho.
Let g_s count ordinary Q vertices with both cyclic neighbors ordinary.
Restore the entire ell_s uniformly over all 4m g_s legal exits using
every such root, every matching pair, both patterns and both directions.
These roots cannot belong to induced R25 supports, so every exit is
outside all pools. Row conservation is exact. If the two retained C4s
contain k core vertices in total, g_s is at least e-25,e-22,e-19 for
k=0,1,>=2 respectively. All are positive at e>=28.

## 3. Core-root columns: both actual short channels share one S0

A short restoration arrives only at a core singleton. Each actual
arriving C4 has two adjacent core vertices and two ordinary vertices;
its unique wholly core block determines the old source except for its
two reverse directions. BOTH actual C4s can satisfy this reconstruction.
There can be four arriving old directions in one physical column.

The target's complete matching determines which of the three short
policies applies; it does not depend on which circle was inverted. All
arrivals through each physical C4 R satisfy the independently proved
one-circle bound Delta_R<=S0_R, with four true missing directions for
type-1 endpoint choices and six for a type-0 choice. These are actual
formal slots identified by (column, actual circle, block, direction).
The two missing sets are disjoint even when both channels have losses.

Sum all of them once. With the complete original column ledger over
all three actual circles,

    1-H=S0+SK+SW,
    Delta_short=sum_(actual C4s R)Delta_R<=sum_R S0_R<=S0,
    H+Delta_short<=1.

Every unchanged admitted short or long direction remains in H with its
complete W. Original rejects remain in SK. No separate copy of 1-H is
assigned to a channel. Long restoration uses ordinary singleton roots
and hence adds nothing to these core-root columns.

## 4. Ordinary-root columns: two short baselines remain in H

Long restoration arrives only at an ordinary singleton. Every formal
inverse block is structurally legal there. Keep the original qualified
subset of every actual circle. Let C_1,C_2 be the two COMPLETE old short
baselines and L the complete old long baseline. The exact ledger is

    H=C_1+C_2+L,
    1-H=SK_1+SK_2+SK_e+SW_1+SW_2+SW_e, S0=0.

The exhaustive short proof places every short increment at a core
singleton. Therefore no short increment enters here, but all its old
baseline stays. All long sources entering a fixed column have its same
two retained short circles and hence its same total core count k.

* k=0: all sixteen short directions have exact K=W=m/A and baseline
  C_1+C_2=4/(3m)<=4/9. Long inverses have r<=36 and, when originally
  qualified, W>=18(e-13)/(11e-8)>0. The bound is NOT an admission
  guarantee at small e; SK_e remains. Combining all actual arrivals
  gives H+Delta<=4/9+e(e-24)/[6(e-25)(e-13)]<=116/135.
* k=1: the twelve all-ordinary triangle directions and four one-core
  directions have the exact combined baseline
  1/m+1_{d>=6}/d<=1/2, d=3m-r_c>=m+2. The integer gate d>=6 is
  derived from the NEW original K; rejected slots remain rejected.
  Here all long inverses qualify with r<=30. The complete final bound
  is 1/2+e(e-21)/[6(e-22)(e-11)]<=251/306.
* k>=2: no ordinary short circle is required. All long inverses have
  r<=25 and original K>=6(3e-28)/(11e-8)>1+1/(e-19). Consequently
  each long normalized edge plus its whole increment is at most its
  own original raw weight. Retain both short baselines at their actual
  qualifications and W, bounded by 16w4. The stronger complete
  expression in the long proof is uniformly <=449/450.

All three inequalities are symbolic for every real e>=28; the graph
uses the even integer values. Each charges ALL arriving increments to
one full actual column. The component proof supplies explicit positive
factorizations. No finite e sweep or max-flow search proves this claim.

## 5. Compatibility with prior source domains and theorem conclusion

The earlier {4,e} domains have two actual even circles, and the R52
five-circle theorem has five. The earlier all-long domains exclude a
physical C4. The inherited empty-profile domain creates no original
old losses; any already included actual new row is removed from new
demand, not duplicated. In fact the present t=3, m>=3 profile fails
the old strict empty-pool test: A<=50/27, whereas
m-(2m-4)/(e-1)>=3-2/27>A. Thus no nonzero prior repair is silently added
to the new three-circle ledger. The R51 local C6 witness is a partial
two-circle column certificate and is not confused with a source union.

One old row cannot have an affected R55 main operation producing a
different length multiset in another active pool. The full inverse
reconstruction includes ALL original I competitors in each column.
Non-I row-spectrum exclusions established in R21 are unchanged, and
the exact graph remains connected. Thus the unchanged earlier table and
the new policies fit into one source-union table.

Each active pool is bounded by proportional withdrawal; every old row
regains its one combined loss at legal nonpool targets; every new R25
direction has its unchanged unit root allocation. Core-root receivers,
ordinary-root receivers and unchanged columns exhaust all possible
new destinations. This proves the stated simultaneous auxiliary theorem.

No R36 relay is needed and no deficient full-I cut is asserted. The
arbitrary-graph Narayanan conjecture remains open.

## 6. Positive unbounded cases and first remaining obligation

The T10 family q=e+1,n=e+33 has K=W=7/(3A), four actual rho=1 pools,
loss 1/7 and the complete two-short receiving ledger.

The separate T/V family has a core-root column with two actual mixed
C4s and four genuinely arriving directions. The T directions lose
1/7 each. The COMPLETE V-pool load satisfies

    H_V>=31/84+(e-8)/[6(e-4)]>1/2,
    ell_V=(1/7)(1-1/(2H_V))>0

for EVERY even e>=28. Both channels' losses are therefore actual, not
potential. Their four increments are paid by the disjoint actual
missing-slot subsets within the one complete H,S0,SK,SW account.

After this two-short theorem, the explicit next unbounded profile in
FIRST_REMAINING_PROFILE.md is {4,4,4,e}: the C7_56 root-1 family has
q=e+7,n=e+39, K=W=8/(3A_3)>1 and old short loss at least 5/72. It has
not been restored here. The two-short range e<=26 and earlier excluded
short profiles also remain outside this theorem. The exact next
normalization and original gates must be recomputed; no third short
channel may inherit a private copy of a two-short column's slack.

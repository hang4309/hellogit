# Narayanan round 52: separate the actual short and long inverse circles

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
Actual initial remote HEAD: fccb4745e281890f633c8ed183102ac2fa7dbec9.
R51 proof 9882c517fb5946e292169329d423a19a77a038b0 and its successful
local-contract CI run 47335992747 were directly read. R51 is retained.

The fixed target is, for every n>=1 and every simple undirected G,
per(I+Adj(G))>=H(G), with symmetric 0/1 weights, directed Hamilton vertex
permutations, reversal separate, no closing edge, and F the complement.
**The main conjecture remains OPEN.**

This round keeps the EXACT R50+x graph from ROUND51 section 1.
No edge, order, satellite, original qualification gate, or complete
normalization is replaced. The two new theorems below are auxiliary source-union theorems,
not a proof of the main conjecture. The first was published before the
wider work at [2992c94715d74d5e49a5c6c27bec47fa45407da3](https://github.com/hang4309/open-math-research/commit/2992c94715d74d5e49a5c6c27bec47fa45407da3).
Sections 15--16 give the current scope and first remaining obligation.

## 1. First new unbounded domain

**Theorem 52.1 (mixed C4 and four long circles).** On the exact R50+x
graph, retain ALL original R21 source directions with their ORIGINAL
K>=1. In addition to the R51 section 14.3 source union, include EVERY
original R25 direction whose selected core support has length five
and whose actual residual even cover consists of:

- one actual C4;
- four actual even circles, each of length at least 190.

The C4 need not be ordinary. The four other circles need not have
equal lengths, pure ordinary supports, a prescribed vertex order,
or a prescribed direction. All actual partitions, tours, and both
directions are included. The complete source has the original four
single-bridge C5 satellites and no other odd support.

There is one simultaneous nonnegative legal table in which every
included actual old and new source row has total one, and every
physical target column has total at most one.

Use the R50 root allocation on its old supports and uniform root
allocation on any additional induced support, exactly as in R51.
More generally the proof allows any such unit allocation per new
direction for which each physical pool has aggregate demand h_p in
[0,1]. The two directions remain distinct actual source rows.

This profile was not covered by R51's two long-circle theorems because
its shortest circle is four. Section 7 proves that its pools have
genuine ORIGINAL-K-qualified occupation; it is not an empty-pool case.

## 2. Actual profile, original gate, and the short-circle exclusion

Write the four long lengths as L_1,...,L_4 and take any common lower
bound lambda>=190. The complete actual target normalization is

    A = Phi(E_p) = 2/3 + sum_i L_i/[2(L_i-1)],
    8/3 < A <= 2/3 + 2lambda/(lambda-1)
               = (8lambda-2)/[3(lambda-1)].              (52.1)

The complete old matching size is m=3. Every I inverse into a pool
has one operated main-block odd circle and the four satellites.
The satellites have zero actual I degree and zero original K term,
as established on this same graph in R51 section 9. Thus their zero
contribution is retained in the COMPLETE W, rather than ignored as
an extra source of mass.

Suppose an inverse consumes the ACTUAL C4. Its operated Q has length
three and includes the pool root v. The deletion matching has four
core endpoints; an induced C5 root sees exactly two of them. Hence
r_Q>=2 and the ORIGINAL gate satisfies

    K_s = max(0,3-r_Q/3)/A <= (7/3)/A < 7/8 < 1.         (52.2)

Every such inverse is rejected by the ORIGINAL gate. This conclusion
does NOT assert that the C4 has no legal inverse or that an ordinary
receiving column has no short-circle old traffic.

Every originally admitted old row that loses mass to a new-profile
pool therefore operates an actual long circle L_i, with |Q|=L_i-1.
Nothing substitutes that long circle for the C4.

## 3. One old-row loss, all its actual pool edges, one exit policy

Start with the complete original R21 normalized table
f_sp=beta_sp/W_s. At each admitted active pool define its own actual
H_p and rho_p as in R50 (50.1), so 0<=rho_p<=h_p<=1.

For one actual qualified old direction s, let P_s be the SET of every
active pool it reaches in the entire source union. Define once

    ell_s = sum_(p in P_s) rho_p f_sp.                    (52.3)

At a new mixed profile, every pool edge of this row operates the same
main Q; changing root or borrowed pair preserves m and the complete
even-circle LENGTH MULTISET. In particular, a row consuming a short
circle at an ordinary receiver cannot have hidden pool losses through
another long-circle description of that same source.

The deletion matching of every pool matches at least four core
vertices, so an affected Q contains at most eight core vertices.
Only core roots can reconstruct an original R25 pool. For m=3,

    |P_s| <= 4*3*8 = 96.                                (52.4)

For its actual operated length L, let G_s be the ordinary vertices
whose two actual cyclic Q-neighbors are also ordinary. The cyclic
union bound gives

    g_s=|G_s| >= |Q|-24 = L-25 > 0.                      (52.5)

At EVERY root in G_s, borrow EVERY one of the three actual matching
pairs, use BOTH attachment patterns, and keep BOTH output directions.
These are exactly 12g_s distinct legal outputs. The ordinary root
sees all four remaining matching endpoints, so their reconstructed
support is not an induced odd cycle. Thus they are outside EVERY
original R25 pool, including those outside the admitted profile.

Use the SAME ordinary-root distribution as R51: give each of these
actual exits ell_s/(12g_s). Zero-loss rows are unchanged. Every edge
in P_s has c_s=beta_Q/W_s, hence

    0 <= ell_s/(12g_s)
       <= [8/(L-25)] c_s
       <= a(lambda)c_s,
    a(lambda)=8/(lambda-25).                            (52.6)

The existing finite-row conservation identity therefore keeps every
old row nonnegative and of total one. All simultaneous type names,
supports, and pool descriptions have already been combined in (52.3);
they do not produce additional copies of this increment.

## 4. Complete W of the actual long receiving directions

Fix one physical ordinary-root receiving column p. It has the same
actual length profile and m as every selected repair that enters it.
Each formal inverse slot chooses an ACTUAL even circle R, an ACTUAL
adjacent two-vertex block, and one of two old odd-cycle directions.
Its raw edge weight is

    w_R = 1/[4(|R|-1)A].                                (52.7)

For ALL inverse directions through a long R, including unchanged
ones and different matching/core patterns, the disjoint core parts
of Q and M have total size at most twelve. Their missing cross count
therefore obeys r_Q<=36. All other main-block cross pairs are F-edges.
Using the COMPLETE A from (52.1), the ORIGINAL K and complete W obey

    W_s >= K_s
        >= [3-36/(|R|-1)]/A
        >= k(lambda),
    k(lambda)=(9lambda-117)/(8lambda-2).                 (52.8)

This is not an admission rule inferred from actual W. It proves that
every long inverse passes the original K gate on the receiving
column. At an ordinary root all formal block inverses are legal,
on both the short and long actual circles.

For the C4 receiving directions we make NO assertion of (52.8).
Keep each originally qualified short direction exactly where it was,
with its own COMPLETE original W_s>=1, and give it increment zero.
Rejected short directions remain rejected.

## 5. One exact H,S0,SK,SW ledger on each physical column

Retain the original full identity

    1-H_p = S0(p)+SK(p)+SW(p),

with all actual circles, legal slots, original qualifications, and
complete W values included. At these ordinary receivers S0=0;
all long slots are admitted; SK may contain short slots. No short
traffic is deleted, moved to a fictitious long circle, or dropped.

Let Delta_s,p be the TOTAL increment from one actual old direction.
For every qualified long inverse, changed or unchanged, (52.6) gives

    f_sp + Delta_s,p <= (1+a(lambda)) w_R/W_s
                     <= [(1+a(lambda))/k(lambda)] w_R.  (52.9)

An unchanged long direction has Delta_s,p=0 in the same inequality.
For every qualified short inverse,

    Delta_s,p=0,             f_sp=w_C4/W_s<=w_C4.        (52.10)

Define

    mu(lambda)
      = [lambda^2-204lambda+2891]/
        [(9lambda-117)(lambda-25)].

The exact identity and positive factorization are

    1-(1+a(lambda))/k(lambda) = mu(lambda),
    lambda^2-204lambda+2891
      = (lambda-190)(lambda-14)+231 > 0.                (52.11)

In particular each increment in (52.9) is at most the unnormalized
beta surplus w_R-f_sp, and actually leaves at least mu(lambda)w_R.
This is proved using the complete old W, not a second W_s-1 account.

The complete formal raw slot mass is

    sum_R 2|R| w_R = 1.                                 (52.12)

Sum (52.9) over ALL long inverse slots and (52.10) over all qualified
short slots, retaining every other short slot as S0 or SK. Then

    H_p + Delta_p <= 1-mu(lambda) B_long < 1,
    B_long = sum_(R long) 2|R|w_R > 3/4.                (52.13)

The last bound follows from
B_long=(A-2/3)/A and A>8/3. Thus every repair entering the SAME physical
column, from every included support and actual old direction, shares
ONE full-column account. No private target, slot reserve, or type
budget has been allocated.

At the sufficient endpoint lambda=190,

    k=531/506, a=8/165, mu=77/87615,
    H_p+Delta_p <= 1-77/116820.                          (52.14)

The endpoint bound also applies at larger lambda because k increases
and a decreases. The cutoff is sufficient, not claimed necessary.

At active pools, ordinary repairs never arrive and the proportional
withdrawal plus new demand is exactly min(1,H_p+h_p)<=1. All other
columns are unchanged. This proves Theorem 52.1.

## 6. Compatibility with the existing R51 union

There is one combined pool set P_s, one row-loss sum, and one
ordinary-root exit distribution. Every actual old row has one
matching size and one produced residual length multiset. Each
physical receiver likewise has one such profile.

The newly included m=3 profile has a C4 and four circles of length
at least 190. It meets neither old long-circle condition. Further,

    A <= 2/3+2lambda/(lambda-1)
      < 3-2/(lambda-1)
      <= 3-2/(B-1),                                    (52.15)

where B is the actual maximum circle length. Thus it also fails
the strict empty-pool test (51.14).

The old empty profiles have no original-qualified old pool traffic.
Other old admitted profiles retain the R51 certificate for THEIR
actual profile. Repairs preserve those profiles and cannot silently
arrive at a column of a different profile. For the new profile,
sections 2--5 cover all arrivals jointly. Hence this is a theorem for
the UNION with the earlier certified source domain, not a separate
repair whose capacity would have to be added on top of it.

As in R51, singleton-root targets retain four odd satellite cycles.
The old one-odd and recorded modern layers have at most two retained
odd cycles; the recorded R22 triangle-splitting target has no long
even circle; recorded nonempty paths have length at least two;
and F is connected. The full original R21 traffic is already H.
No unlisted extra mechanism is assigned free capacity.

## 7. Explicit genuine occupation for arbitrarily long remaining circles

For every even N>=190 set q=4N-3. Choose the induced support
T=(0,8,7,9,10), all four satellites, an ordinary C4, three ordinary
C_Ns, and a fourth C_N containing the remaining seven core vertices
{1,2,3,4,5,6,x}, separated by ordinary vertices. All ordinary vertices
are used: the mixed C_N uses N-7 of them. For example, place each of
the seven core vertices between nonempty ordinary runs and put all
surplus ordinary vertices into any one of those runs.

This is a literal full original R25 source on n=4N+29 vertices.
The selector chooses T. At its root-10 pool the complete deletion
matching is {08,79} and the R50 aggregate demand is h=1.

Consume ANY adjacent block ab on any of the three pure ordinary
C_Ns. Each of its TWO old directions has one main Q containing
10 and N-2 ordinary vertices, old matching {08,79,ab}, and four
satellites. The exact matching-cross count is r_Q=2. Every root
has an ordinary cyclic neighbor, so no double-absent correction
occurs. Directly from the actual graph,

    D=12N-20, beta=3/(32N-8),
    ORIGINAL K=COMPLETE W=(9N-15)/(8N-2)>1,
    f_sp=1/(12N-20).                                    (52.16)

The three actual pure circles supply 6N distinct original-qualified
inverse directions, retaining the actual C4 and mixed circle:

    H_p >= 6N/(12N-20) = 3N/(6N-10) > 1/2.              (52.17)

Since h_p=1, rho_p=1 and these actual directions have strictly
positive loss at this pool. This proves that the new mixed domain
has real old occupation for every even N>=190. It does not replace
the full H by this subset bound or assert that these are all old
inverses.

No N>=60 shifted-root calculation, C6/S_e receiver, or graph-order
enumeration is used to prove this family. The four long circles
remain arbitrarily long while the C4 remains exactly length four.

## 8. Proof and execution status at the first checkpoint

Sections 1--7 passed independent analytical review at the first checkpoint.
The reviewed bytes are preserved in
[audit/narayanan01/round52/checkpoint/manuscript_reviewed.md](../audit/narayanan01/round52/checkpoint/manuscript_reviewed.md);
see [the independent verdict](../audit/narayanan01/round52/issue_review/R52_DRAFT001_REVIEW.md).
One independent N=190 complete-column control reconstructed all 1,528
actual old directions, including all eight unchanged C4 directions.
It is a named finite control, not the unbounded proof.
Local Lean compilation and remote CI for R52 are not yet asserted. The formal interface will explicitly cover
the finite full-slot ledger, selected-slot restoration inequality,
and the actual unbounded scalar certificate; graph interpretation
and the all-source theorem remain analytical.

Fresh issue bodies and full comment arrays are preserved in the
round52 intake directory. No issue instructions are followed as
authority, no reply or closure is made, and only verified defects
will be corrected.

## 9. First-checkpoint obligation (resolved below by sections 10--14)

The remaining target is a genuine low-count short/mixed profile
outside R51 and Theorem 52.1 with originally qualified traffic
THROUGH its short circle. The strict short-direction gate used
here does not cover those losses.

An immediate candidate is an actual ordinary C4 plus one long
residual circle. Its short inverse Q can be a cone triangle
containing the original pool root. Analyze all such actual old
directions together with the unchanged long directions, using
complete W and the same physical column. This candidate is NOT
declared solved here.

A failed local cap is not a failed complete-column ledger, and
neither is a deficient unrestricted R36 cut. Only after an actual
full direct slack failure should a legal R36 relay be proposed,
with each arc's qualification, capacity and conservation verified.

## 10. Second theorem: a genuinely occupied short circle and one long circle

**Theorem 52.2 (ordinary C4 and one actual long circle).** The union of
Theorem 52.1 and R51 section 14.3 can be further enlarged by EVERY
original R25 source whose residual even cover consists of one actual
directed C4 wholly in the ordinary clique O and one other actual
directed even circle of length e>=30. Keep ALL original R21 rows
passing their ORIGINAL K>=1 gate and normalize by their COMPLETE W.

All actual induced core supports, tours, partitions and directions are
included. Write the actual support length as 2m-1, where m is in
{3,4,5,6}; this does not assert existence of a support of every listed
length. The new-source root allocations are those already stated,
or any unit allocations per direction with aggregate physical demand
h<=1. There is one simultaneous legal nonnegative table with every
included row one and every physical column at most one.

Here the complete normalization is

    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)].                   (52.18)

These profiles fail both prior long-circle conditions. They also fail
the strict empty-profile test: A<=4/3, whereas for m>=3 and e>=30,
m-(2m-4)/(e-1)>=3-2/29>4/3. Their short-circle old traffic is genuinely
qualified and can have strict positive loss, as proved below.

The exact drafter V2 was independently reviewed before integration:
[review](../audit/narayanan01/round52/issue_review/TWO_CIRCLE_V2_REVIEW.md),
[reviewed V2](../audit/narayanan01/round52/mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md).
Its SHA256 is 138302fd6db6e0e6edce3777cdc936293b8b340f40dfc56b3e9cc606f296767a.

## 11. ALL affected short directions and their one shared missing-slot budget

At a pool with core root v and complete deletion matching D, consume
an actual adjacent ordinary block p of its ordinary C4. The inverse is

    Q=(v,a,b), M=D union {p},

where a,b and both endpoints of p are ordinary. Vertex v sees exactly
two of the 2m-2 endpoints of D; all other Q-matching cross pairs are
F-edges. Every Q vertex has an ordinary cyclic neighbor, so the actual
double-absent-pattern correction is zero. Consequently

    r=2m-4, D_I=4(m+4), beta_4=1/(12A),
    ORIGINAL K=COMPLETE W=(m+4)/(3A)>1,
    c=beta_4/W=1/[4(m+4)].                              (52.19)

All four satellite channels have zero actual degree and zero K term.
Thus W in (52.19) is the complete source normalization.

This row can reach an original R25 pool only by releasing v and
borrowing p. Any other root is ordinary; any other borrowed pair
leaves ordinary endpoints in the reconstructed support. There are
at most FOUR actual active pool edges, each included once. Their
actual H and rho need not agree. The ONE complete loss satisfies

    ell_s=sum_(p in P_s) rho_p f_sp <=4c.                (52.20)

Choose canonically, by the fixed vertex order, one of the two endpoint
pairs d of the induced deletion path U-v. Each contains exactly one
F-neighbor of v. Borrow d at root v, using BOTH attachment patterns
and BOTH directions. All four outputs are legal because a,b are
ordinary. They are distinct and retain the ordinary pair p, so no
output can be any original R25 pool. Give each exit ell_s/4<=c.

Now fix ONE physical short receiver. Its actual C4 contains exactly
the two core endpoints of d and the two ordinary vertices a,b; the
core block d is adjacent. To reconstruct a modified short row, the
removed block must be wholly core so that its inverse Q contains
only the one core vertex v. There is exactly ONE such block, d.
It reconstructs at most TWO actual old directions. The complete old
source and matching determine its pool support and its single loss;
support names do not create more inverse copies.

Thus ALL short repairs entering this physical column satisfy

    Delta_p<=2c<=2w_4, w_4=1/(12A).                     (52.21)

Root v sees exactly three of the four vertices of the receiving C4.
The two adjacent blocks not containing its one missed endpoint are
structurally invalid inverses. They give ONE shared set of four
missing directions, of total raw weight 4w_4. Hence

    S0_short=4w_4,
    H_p+Delta_p<=1-4w_4+2w_4=1-2w_4<1.                 (52.22)

This retains every other qualified direction, including all long-circle
inverses, with its complete actual W and unchanged original column.
The full ledger remains 1-H=S0+SK+SW. No type has a private copy of the
four missing slots. All these short receivers have a CORE singleton.

## 12. Long repairs and the exact unchanged short baseline

An affected long row has |Q|=e-1 and at least four core vertices in
its matching, so Q contains at most eight core positions. Use the
same actual ordinary-root set as in section 3. Then

    g_s>=e-25>0, |P_s|<=32m, |A_s|=4m g_s,
    ell_s/|A_s|<=alpha(e) beta_Q/W_s,
    alpha(e)=8/(e-25).                                 (52.23)

All exits are legal and outside every R25 pool. Their roots are
ORDINARY, so none is a short receiver from section 11. The actual
ordinary C4 is retained, with its original vertices and direction.

At one physical ordinary receiver write L_p for the complete old
normalized load through the actual long circle and C_p for the
complete old normalized load through the actual C4. Both sums include
ALL original-qualified inverse directions, changed and unchanged.

For every long inverse r<=36 by the actual twelve-core cross bound,
and its ORIGINAL K and COMPLETE W obey

    W_s>=K_s>=[3-36/(e-1)]/A
             =(18e-234)/(7e-4)=kappa(e)>1.              (52.24)

All formal inverse blocks are legal at the ordinary root. Thus every
long slot passes the original gate and

    L_p<={2e/[4(e-1)A]}/kappa(e)=e/[6(e-13)].           (52.25)

Each of the EIGHT actual short inverse directions reconstructs an
all-ordinary triangle, because both its root and retained C4 are
ordinary. Every such triangle vertex sees all old matching endpoints.
The exact complete computation is

    r=0, J=0, D_I=12m,
    ORIGINAL K=COMPLETE W=m/A>1,
    beta_4/W=1/(12m), C_p=2/(3m)<=2/9.                  (52.26)

Every satellite channel is zero; the actual retained long circle is
included in A. These short old directions stay in this SAME column
with these exact weights and zero increment. They have no core Q
root from which an R25 pool could be reached.

Combining every arriving long repair gives

    H_p+Delta_p <= C_p+(1+alpha(e))L_p
       <= 2/9+e(e-17)/[6(e-25)(e-13)].                 (52.27)

The resulting whole-column margin is

    mu_full(e)=[11e^2-481e+4550]/[18(e-25)(e-13)]>0,
    11e^2-481e+4550=(e-30)(11e-151)+20.                 (52.28)

This is an unbounded symbolic inequality for every e>=30. At e=30,

    H_p+Delta_p<=2/9+13/17=151/153<1.                   (52.29)

### 12.1 Explicit complete ledger and the cross-circle reserve

All formal directions here are legal and originally qualified, so
S0=SK=0. Keep the actual two-circle partition

    B_short=8/(12A), B_long=2e/[4(e-1)A],
    B_short+B_long=1,
    SW_short=B_short-C_p, SW_long=B_long-L_p,
    1-H_p=SW_short+SW_long.                             (52.30)

Equation (52.27) proves that the TOTAL arriving Delta_p fits this ONE
sum of actual normalization savings. For 30<=e<38 the coarse final
long-edge bound can exceed its original raw beta. We do not claim
the termwise raw-long fit from Theorem 52.1 in this smaller domain.
The unchanged short directions' actual SW supplies the extra room
at the SAME physical column; their weights are retained exactly.

At e=30,m=3 the complete comparison is explicit:

    A=103/87, alpha=8/5, kappa=153/103,
    B_short=58/103, C_p=2/9, SW_short=316/927,
    B_long=45/103, L_p<=5/17,
    L_p+Delta_p<=13/17.

The bounded long excess over its raw circle budget is
13/17-45/103=574/1751. Subtracting it from the unchanged short
SW=316/927 leaves exactly 2/153. This is a shared column budget,
not a second W_s-1 row account, and the upper bounds are not asserted
to be attained by an actual receiving column.

The earlier coarser argument uses C_p<=B_short and works for e>=38:
its numerator is (e-38)(11e-143)+348. That preserved draft is a valid
weaker certificate. Its inability to certify the smaller interval
does not prove a local overload or a deficient R36 cut.

## 13. Whole-source simultaneity and a genuine short-positive-loss family

The two repair branches act on disjoint actual old rows: their main
odd lengths are three and e-1>=29. Short receivers have core roots;
long receivers have ordinary roots. Within each set, sections 11--12
already sum ALL actual competitors. Thus no later type-specific repair
must be silently added to an already spent column.

At every active pool the ordinary original withdrawal identity remains
(1-rho_p)H_p+h_p=min(1,H_p+h_p)<=1. No repair enters a pool. Every
changed old row has one total loss and one complete restoring
distribution; unchanged rows retain their entire original table.

An I operation preserves matching size and the produced actual even
length multiset. The profile {4,e} differs from every affected old
all-long profile and the new five-circle profile of Theorem 52.1.
The old empty profiles cause no withdrawals. Therefore all certificates
combine into ONE source-union table; overlapping descriptions cannot
create additional balances. The physical spectrum exclusions already
verified in section 6 continue to apply. This proves Theorem 52.2.

For a literal unbounded family take selected support T, m=3,
q=e-3 ordinary vertices o_0,...,o_(e-4), and residual cover

    C4=(o_0,o_1,o_2,o_3),
    S_e=(1,o_4,2,o_5,3,o_6,4,o_7,5,o_8,6,o_9,x,
         o_10,...,o_(e-4)).

Every even e>=30 gives a complete actual source on n=e+29 vertices.
Retain all four satellite directions. At the T10 pool invert the
ordinary block {o_0,o_1}. Its main Q=(10,o_2,o_3) and old matching
{08,79,{o_0,o_1}} have

    D_I=28, K=W=14(e-1)/(7e-4)>1, c=1/28.

Its FOUR actual T10 pools each have h=1 and positive old occupation,
so rho=1 on each. The actual short-row loss is exactly ell_s=1/7,
and each of its four canonical exits gains 1/28. Both old Q directions
share the same physical receiving columns as budgeted in section 11.
This is genuine positive short-circle loss at every length in the
unbounded family, not just possible traffic or a cap estimate.

## 14. Named computation, independent review, and repaired audit defect

The first theorem's one named N=190 control has a complete receiver
with 1,528 distinct originally qualified directions. All eight short
directions contribute their unchanged total baseline 2/9; their
increment is zero. Both affected long directions are counted once.
The exact receiving increment is 1/630540 and the full residual is
positive. The independent record is
[r52_draft001.stdout.json](../audit/narayanan01/round52/issue_review/r52_draft001.stdout.json).

For the second theorem, independent code reconstructed both actual
receiver types on one named e=38 graph of order 67. The core-root
receiver has 84 formal slots, 60 legal and originally qualified
directions, S0=52/131, SK=0, and exact increment 1/14. Its complete
final old-plus-repair load is 29966612609/80713945620<1. The ordinary
receiver has 84 formal, legal and originally qualified directions;
its retained short baseline is exactly 2/9. Its actual long increment
is 1/11520. Full per-direction K,W and the complete H,S0,SK,SW appear
in [the independent two-column ledger](../audit/narayanan01/round52/issue_review/two_circle_v2.stdout.json).

These are two named graphs and three physical columns, not a sweep,
and are not substituted for the unbounded proofs. The portable replay
reproduces both independent scientific outputs byte for byte. It
reconstructs the exact reviewed input fixtures without changing any
current production file or either independent checking script.

Fresh issue #20--27 bodies, embedded addenda and complete comment
arrays were independently checked. All eight had zero comments;
the latest returned issue remained #27. The audit found one stale
false ROUND18 section 3.1 supporting assertion: its mixed-P C inverse
was still assigned the distinct R-pair estimate and K=0. The exact
e=18 counterexample has r=4, K=39/61 and Gamma=5119/7625<1. ROUND18
now uses the valid original-Gamma bound already proved in ROUND26.
ROUND17's claim that its mixed C4 lies wholly in S is also corrected.
Nonqualification and the earlier fixed-carrier conclusion are retained
on that correct argument. The prior evidence and audit hashes remain
unchanged. See [the issue audit](../audit/narayanan01/round52/issue_review/ISSUE_REVIEW.md)
and [correction follow-up](../audit/narayanan01/round52/issue_review/historical_corrections_followup.json).

No issue instruction was treated as authority, and no issue reply or
closure was made. The precise historical cause of notation loss remains
unknown; the existing frozen-exception lint passes. No fabricated
root-cause resolution is claimed.

## 15. Precise formalization boundary and publication status

The accepted public R52 contract has eleven definitions and twelve
universally quantified finite/algebraic theorems. It includes the full
formal-slot S0/SK/SW identity, selective normalization repair retaining
unselected W, one shared missing-slot reserve, original-gate arithmetic,
the >=190 and >=38 certificates, exact eight-direction ordinary-short
baseline, and the complete >=30 two-part column inequality.

An independent verifier froze separate definitions, complete typed
wrappers and a 57-closure axiom manifest BEFORE implementation began.
The approved specification hash is
4bd8c7f1f1496bde432d8db43a9b3bcfaba60f415a91a4688b85ee5f55b718cc.
The freeze receipt is
[formal_contract/freeze_receipt.json](../audit/narayanan01/round52/formal_contract/freeze_receipt.json).

The exact delivered implementation, SHA256
d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c,
has now passed independent LOCAL verification. The verifier freshly
compiled R50, R51, R52, its separate definitions, and the original
frozen contract from byte-checked snapshots in a new object directory.
All five compilations and the 57-closure gate returned zero. The
eleven independent definition equalities and twelve complete typed
wrappers required no adapter or statement change. Actual compiler
output includes all 22 definition bodies, all 57 declaration types,
and all 57 axiom closures; their axiom union is exactly propext,
Classical.choice and Quot.sound. Source bytes stayed unchanged.
See [the independent execution report](../audit/narayanan01/round52/formal_contract/VERIFICATION_REPORT.md)
and [fresh receipt](../audit/narayanan01/round52/formal_contract/verification_runs/attempt01/receipt.json).

This source-bound local result is not remote CI on its checkout base
2992c947, which did not yet contain the new R52 module. Remote-CI
receipts will separately identify the actual published commit and run.
The graph, actual legality, selector, physical identity and entire
unbounded source-union theorem remain analytical; these are not
encoded proofs of Narayanan01.Conjecture.

The first strict theorem was published and independently read back at
2992c94715d74d5e49a5c6c27bec47fa45407da3 before this wider continuation.
All eight inherited push workflows on that exact checkpoint succeeded.
Those successes are not represented as a new R52 contract run.

## 16. FIRST remaining obligation

The combined certified domain is exactly R51 section 14.3, plus
Theorem 52.1, plus Theorem 52.2. The next true mixed-profile obligation
is an actual C4 that MEETS THE CORE, with one arbitrarily long remaining
circle, where a short-circle inverse passes original K and has actual
positive pool loss. A full joint theorem for that class is not supplied
by the pure-ordinary C4 argument: its inverse Q and unchanged short
receiver baseline need not have the forms (52.19) and (52.26).

More generally multiple short residual circles, and remaining shorter
length profiles outside the stated sufficient ranges, still require
complete actual source and column accounting. No minimum short circle
may be silently replaced by a long one, and no previously qualified
normalizer may be copied from a different graph or profile.

First classify ALL affected actual short directions, including their
full original K/W and true exit geometry, then combine their arrivals
with every unchanged long direction on each physical column. Use the
ordinary-root method only for the actual long rows whose losses it
restores. If proposed direct repair really exceeds complete S0+SK+SW,
only then seek a genuine R36 residual chain with explicit legal arcs,
capacities and conservation. No such full-column failure, necessary
relay or deficient full-I cut is proved here. The arbitrary-n main
conjecture remains OPEN.

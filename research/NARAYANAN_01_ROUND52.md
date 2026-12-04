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
normalization is replaced. The new theorem below is an auxiliary
source-union theorem, not a proof of the main conjecture.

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

## 8. Current proof and execution status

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

## 9. FIRST remaining obligation after this new profile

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

# Draft V2: exact short W permits one ordinary C4 and one long circle of length at least 30

Date: 2026-12-04. Drafter/explorer note, **not independent review**.
The original e>=38 draft is preserved without change in
`DRAFT_ORDINARY_C4_ONE_LONG.md`; this distinct version strengthens the
complete-column argument using the exact unchanged short inverse W.
Starting project HEAD: `fccb4745e281890f633c8ed183102ac2fa7dbec9`.
The graph is exactly ROUND51 section 1: the R50 eleven-core graph, one
new core vertex x adjacent precisely to 0,5,10 in the core, an odd universal
ordinary clique O, and four singly bridged C5 satellites. No graph is changed.
The main Narayanan conjecture remains OPEN.

## 1. Proposed additional source domain

Keep every original ROUND21 row admitted by its **original** K>=1 gate,
normalized by its complete original W. Add every original ROUND25 source
whose residual even cover consists of:

* one actual directed C4 wholly inside O;
* exactly one other actual directed even circle S of length e>=30.

All induced core supports, all residual tours and directions, and every
odd q for which such a cover exists are included. Put |U|=2m-1; the actual
geometry gives m in {3,4,5,6}. The prescribed ROUND50 allocations for the
old supports may be retained, and uniform allocations 1/|U| per new
source direction may be used for other supports. Only aggregate h<=1
and unit new rows are used below.

For this domain

    A=Phi({C4,S})=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)].

It fails both admitted long-circle conditions because its shortest circle
is 4. It also fails the strict empty-profile test: A<=4/3 whereas
m-(2m-4)/(e-1)>=3-2/29>4/3. Thus the domain is genuinely outside the
ROUND51 section 14 union. It has original-qualified old traffic, including
the explicit positive-loss short rows below.

## 2. One current table and one row loss

Use the actual original normalized table f_st=beta_st/W_s, its complete
column loads H_t, and the existing pool rule

    rho_t=max(0,H_t+h_t-1)/H_t  (zero if H_t=0).

The set P_s of admitted active pools contains each actual edge once, and

    ell_s=sum_(t in P_s) rho_t f_st.

Apply exactly the one-row formula (50.3), using the appropriate exit set
below according to the length of that row's operated main odd circle.
Every relevant old row has exactly the four satellite odd circles plus
one main Q. Satellite degrees and K terms vanish. Consequently the complete
W is computed by the main channel, not by omitting any nonzero channel.

## 3. Inverses hitting the ordinary C4: exact K, W, and all pool losses

A pool has core singleton v and the induced deletion matching D on U-v.
Inverting an adjacent block p of the purely ordinary C4 gives

    Q=(v,a,b),  M=D union {p},

where a,b and both endpoints of p are ordinary. The root sees exactly two
vertices of D and both endpoints of p. Hence the exact matching cross count
is r=2m-4. Every Q root has at least one ordinary cyclic neighbor, so the
double-absent correction count is zero. Therefore

    D_I=4(3m-r)=4(m+4),
    beta_4=1/(12A),
    K=W=(m+4)/(3A)=2(m+4)(e-1)/(7e-4)>1,
    c=beta_4/W=1/[4(m+4)].

These are genuinely original-qualified short-circle inverses, for every
e>=30, rather than rows admitted from their actual degree alone.

The only possible R25 pool root of this row is v: the other two Q vertices
are ordinary. Its borrowed pair must be p, since otherwise at least two
ordinary matching endpoints remain in the reconstructed induced support.
Thus there are at most four active pool edges, all reconstructing the same
actual U and retaining the actual long S. Their individual pool columns
may have different H and rho; no equality of those quantities is assumed.
With h<=1,

    ell_s<=4c.

More precisely, ell_s<=4h_v c when the prescribed root allocation is h_v
on all four source covers. At any root with h_v=1 these four pool columns
have positive old load from this row, hence rho=1 and ell_s=4c>0.

## 4. Short-row exits and one complete physical receiver ledger

The induced path U-v has two endpoint pairs in D, each containing exactly
one F-neighbor of v. Choose one of these pairs d deterministically using
the fixed vertex order. Borrow d at the same root v, using both cross
patterns and both directions. Both Q neighbors a,b are ordinary, so all
four actual exits are legal and distinct. Each receives ell_s/4<=c.

Each target retains the ordinary pair p. Thus its recovered root plus all
matching endpoints cannot be an induced long odd cycle; every exit lies
outside **every** original R25 pool.

Fix one actual receiving column. Its short circle R has exactly the two
core vertices of d and two ordinary vertices a,b, with d adjacent. Its
long circle is the actual unchanged S. A modified short-row inverse must
restore an all-core borrowed block so that Q has just the one core vertex
v. The unique such block is d. It gives at most two actual Q directions,
not one copy per source type. Therefore

    Delta_t<=2c<=2w_R,  w_R=1/(12A).

The root sees precisely three of the four vertices of R: both ordinary
vertices and one endpoint of d. The two adjacent blocks not containing
the missed endpoint are structurally unusable inverses. They supply
exactly four absent directions, hence S0_R=4w_R. Thus, retaining every
other original qualified inverse at its complete normalized weight,

    H_t+Delta_t <= 1-4w_R+2w_R = 1-2w_R <1.

Equivalently this is one shared S0 account with all SK and SW retained
but not spent. It includes all unchanged long-circle inverse directions
with their own actual complete W. No all-long replacement calculation is
substituted for their weights. Any missing or K-rejected long inverses
only increase the actual remaining capacity.

Short-row receivers have a **core** singleton root.

## 5. Long inverses and the exact unchanged short W on the SAME receiver

Every affected long row has |Q|=e-1 and at least 2m-2>=4 core matching
endpoints. Its Q therefore has at most eight core positions. Let G_s
consist of ordinary vertices whose two actual cyclic neighbors are also
ordinary. Then

    g_s>=e-25>0,
    |P_s|<=4m*8,
    |A_s|=4m g_s,
    ell_s/|A_s| <= alpha(e)c_s,  alpha(e)=8/(e-25).

All these exits are legal and distinct, are outside every R25 pool, and
have ordinary singleton roots. They are disjoint from the short-row
receiving columns of section 4. The retained C4 remains precisely the
original pure-ordinary one. The complete actual loss is distributed once,
even if one old direction meets several support/root descriptions.

Fix one physical long receiver. Put L_t for its COMPLETE old normalized
load through the long circle and C_t for its COMPLETE old normalized load
through the short circle. These sums include every original-qualified
actual inverse direction, including unchanged directions; they are not
private contributions attached to proposed source types. Then

    H_t=L_t+C_t,    Delta_t<=alpha(e)L_t.

Every long inverse has r<=36, the same m>=3, and the same A. The original
gate and complete normalization satisfy

    W_s>=K_s>=[3-36/(e-1)]/A
             =(18e-234)/(7e-4)=kappa(e)>1  for e>=30.

Thus all actual long inverses pass the ORIGINAL gate, and the formal
long-circle slot budget gives

    L_t <= {2e/[4(e-1)A]}/kappa(e)
         = e/[6(e-13)].

The unchanged short inverses admit an exact calculation. The receiver root
is ordinary, its short C4 is entirely ordinary, and deleting any adjacent
block of that C4 reconstructs an all-ordinary triangle. Each ordinary
vertex sees every matching endpoint in the main block. Hence all eight
short inverse directions are legal and originally qualified, with

    r=J=0,  D_I=12m,
    K=W=m/A>1,
    beta_4/W=1/(12m),
    C_t=8/(12m)=2/(3m)<=2/9.

All satellite channels are zero in these rows as in section 2; the displayed
W is their COMPLETE W. The long circle is retained in their actual source
and appears in A. Its length is not deleted or replaced by another profile.

Combining the exact unchanged short load with the long repair yields

    H_t+Delta_t
      <= 2/9 + [1+8/(e-25)] e/[6(e-13)]
       = 2/9 + e(e-17)/[6(e-25)(e-13)].

The full remaining-column margin is therefore at least

    [11e^2-481e+4550]/[18(e-25)(e-13)],

and the numerator factors as

    11e^2-481e+4550=(e-30)(11e-151)+20>0  for e>=30.

At the actual scalar boundary e=30 the bound is exactly

    H_t+Delta_t<=2/9+13/17=151/153<1.

### 5.1 Explicit same-column S0, SK, SW accounting

The receiver's ordinary root sees every vertex of either actual circle,
so every formal adjacent-block inverse is structurally legal: S0=0.
The original gates just proved admit all those inverses: SK=0. Thus the
complete residual is exactly SW=1-H_t. Its two actual-circle parts are

    B_short=8/[12A],
    B_long=2e/[4(e-1)A],
    B_short+B_long=1,
    SW_short=B_short-C_t,
    SW_long=B_long-L_t.

The preceding complete-column inequality says precisely

    Delta_t <= SW_short+SW_long.

For 30<=e<38 the coarse cap on an individual long repaired edge can exceed
its raw beta. No termwise raw-long fit is claimed. The actual unchanged
short normalization slack supplies the excess in this SAME physical
column, together with the actual long SW. There is one unit column and
one SW account, not a separate budget for each circle or each type.

For example, at e=30,m=3,

    A=103/87,  alpha=8/5,  kappa=153/103,
    B_short=58/103,  C_t=2/9,  SW_short=316/927,
    B_long=45/103,  L_t<=5/17,
    L_t+Delta_t<=13/17.

The upper excess of this long repaired contribution over its raw circle
budget is 13/17-45/103=574/1751. It is below the exact short SW=316/927,
leaving 2/153 after that conservative comparison. These are scalar
bounds for the whole column, not claims that the actual long load reaches
the bound. The old f remains beta/W throughout; W-1 is never reissued
as an additional row resource after normalization.

## 6. Simultaneity, existing source union, and scope

The short/long branches are disjoint actual old rows because their main
odd lengths are 3 and e-1>=29. One row cannot receive two balances from
these branches. Receiver sets are disjoint by core versus ordinary root.
At every active pool the original proportional withdrawal identity gives

    (1-rho_t)H_t+h_t=min(1,H_t+h_t)<=1.

Changing an I release root or borrowed pair preserves matching size and
the actual even-circle length multiset. Thus the profile {4,e} cannot
collide with a receiving profile from the old all-long domains or with
the proposed {4,L1,L2,L3,L4} extension. The old empty-profile domain has
no losses. The new proof can therefore be united with those policies by
one actual row formula, with actual profile deciding which certificate
applies. Actual ordinary-C4 source groups are disjoint from already
admitted source groups, but source-group names are never used as private
receiver capacities.

This would prove an additional unbounded auxiliary source-union theorem
after independent verification. It is not the full short-profile joint
table, nor a proof of the main conjecture. It does not show direct slack
insufficient or claim any necessary R36 relay.

## 7. Preserved named e=38 example and one-C4/four-long nonvacuity witness

For the two-circle family take T=(0,8,7,9,10), root v=10, D={08,79},
e=38 and O={o0,...,o34}. Use C4=(o0,o1,o2,o3) and

    S=(1,o4,2,o5,3,o6,4,o7,5,o8,6,o9,x,o10,...,o34).

Invert block {o0,o1} of C4. Then Q=(10,o2,o3), M={08,79,{o0,o1}};
K=W=259/131, D_I=28, c=1/28. Its four T10 pools have h=1 and its loss is
exactly 1/7. The canonical short exit borrows 08 and retains {79,{o0,o1}}.
Both old Q directions share each of these four actual receiving columns.

For a separate proposed profile {C4, four C_L}, L even >=190, take
q=4L-3. Reserve four ordinary vertices for C4 and 3L vertices for three
pure ordinary C_L circles. Label the remaining L-7 ordinary vertices z.
Set

    Q=(10,x,z0,z1,1,z2,z3,2,z4,z5,3,z6,z7,4,z8,...,z_(L-8)),
    M={08,79,56}.

The graph is fully covered; Q has L-1 vertices and r=27. Every root has
an ordinary cyclic neighbor, so J=0 and D_I=12L-120. With

    A=2/3+4L/[2(L-1)]=(8L-2)/[3(L-1)],
    K=W=(9L-90)/(8L-2)>1,

borrowing 56 at root10 is legal via x-5 and ordinary-6. It gives a T10
pool of aggregate demand one, hence actual positive loss in the proposed
new domain. At L=190, K=W=270/253. This is a nonvacuity witness only,
not a rerun of the closed all-long shifted-root theorem.

## 8. Execution status for V2

The e=38 named full-ledger control remains the one executed graph control.
It reconstructs every inverse of one actual shared short receiver and one
actual ordinary-root long receiver, retaining all original K and complete
W values. Its full ledger and summary are in
`named_two_circle_full_ledgers.json` and `named_two_circle_summary.json`.
The short receiver has 84 formal directions, 60 legal and qualified
directions, exact added load 1/14 and

    H+Delta=29966612609/80713945620<1.

No new graph order is enumerated for V2. The e=30 boundary calculations
and the polynomial identity above are exact rational/symbolic algebra.
This note is an author draft awaiting independent review; its named
control is not an independent review of this completion.

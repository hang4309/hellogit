# R54 draft: actual long channels with two or more retained core vertices

Author: root drafter. Status: unreviewed analytic draft, 2026-12-04.
Base: 0431d35c9c40e7db2587a9b116de8cc653c66a8b. Exact R50+x graph,
original root allocations, original R21 K gate and COMPLETE original W.
This is a channel lemma, not yet a source-union theorem.

Let the actual target even-length multiset be {4,e}, e>=28 even. Write
A=(7e-4)/(6(e-1)), w4=1/(12A), we=1/(4(e-1)A), so
8w4+2e we=1. Let k in {2,3,4} be the ACTUAL number of core vertices
on the retained C4. A changed long old row has main Q of length e-1,
matching M of size m, and four retained satellite C5s. These satellites
have zero I degree and zero original positive-part K contribution.

## 1. One actual row, one loss and legal ordinary-root exits

At any pool of this row the induced core support has size 2m-1, m>=3.
Its deletion matching contributes 2m-2 core vertices to M. If the
borrowed block contributes h further core vertices, then Q contains

    b=12-k-(2m-2+h)<=8-k

core vertices. This is an actual disjoint-cover count; no circle or
core position is replaced. Ordinary vertices are complete to all main
vertices. At least

    g>=e-1-3b>=e-1-3(8-k)>0

vertices of Q are ordinary with both cyclic neighbors ordinary. At
each such root all m actual pairs, both patterns and both orientations
give 4m distinct legal exits. They lie outside ALL original R25 pools:
the ordinary root sees at least four matching vertices and cannot be
the root of an induced odd support of length at least five.

Only core roots can give pools. There are at most 4mb actual pool
outputs of this one directed row. Combine its actual losses once,

    ell_s=sum_{t in P_s} rho_t (we/W_s),
    rho_t=max(0,H_t+h_t-1)/H_t in [0,1].

Uniformly restore this ell_s over the 4mg exits. Each increment is at
most alpha_k(e) we/W_s, where

    alpha_k(e)=(8-k)/(e-1-3(8-k)).

The old reverse direction is a different row. The count above does not
replicate its budget for different pool origins. All unmodified legal
directions stay in their original columns with the same complete W.

## 2. Every long inverse in the actual receiving column

The receiving root is ordinary. Every formal adjacent-block long
inverse is legal. Of the twelve core vertices, the retained C4 occupies
exactly k; the remaining 12-k split between its reconstructed Q and M.
All missing F cross edges lie between core vertices. Therefore

    r<=c_k=floor((12-k)^2/4),
    W>=K>=kappa_k(e)=(3-c_k/(e-1))/A.

This applies to ALL original long directions in the column, not only
arriving rows. For k=2,3,4 the values c_k are 25,20,16. Thus

    kappa_2=6(3e-28)/(7e-4),
    kappa_3=6(3e-23)/(7e-4),
    kappa_4=6(3e-19)/(7e-4).

For e>=28 all are >1. Every legal long inverse passes ORIGINAL K.
For k>=2, alpha_k<=6/(e-19) and kappa_k>=kappa_2, while

    kappa_2-(1+6/(e-19))
      =[11e^2-415e+3140]/[(7e-4)(e-19)],
    11e^2-415e+3140=(e-28)(11e-107)+144>0.

Consequently EACH actual long direction, after summing that row's
entire restoration, has final weight at most its original raw we.
This uses only its actual long normalization saving we-we/W. Summing
ALL long directions in one physical column pays their aggregate once.
No short inverse is erased, and no short W or baseline is replaced.

## 3. Stronger common-column estimate when the C4 has three core vertices

For k=3 the complete original long baseline and total long increment
satisfy

    L<=e/[2(3e-23)],
    Delta_long<=[5/(e-16)] L,
    L+Delta_long<=e(e-11)/[2(e-16)(3e-23)].

This bound can share a column with short repairs. In particular, IF a
separate complete short analysis establishes C+Delta_short<=49/72,
then at e>=30 the one physical column is bounded by

    49/72+e(e-11)/[2(e-16)(3e-23)]<1.

The IF is an explicit pending obligation in this draft, not an assumed
proved cap and not a separate private short budget. At e=28 this
particular combined upper bound exceeds one; that fact is neither an
actual overloaded column nor a full-I cut. No R36 relay is inferred.

## 4. Full ledger and scope

Let F be the actual formal inverse directions, J the legal ones, and
Q the original-K-qualified ones. Set H=sum_Q beta/W,
S0=sum_{F\J} beta, SK=sum_{J\Q} beta and
SW=sum_Q beta(1-1/W). Then 1-H=S0+SK+SW, once per physical column.
The long result respects this full ledger and leaves the actual short
terms intact. Ordinary-root columns can coincide with the old R53 B
receivers (two-core C4) or new R54 short receivers (three-core C4).
Their short arrivals must be included in the same budget. No receiver
disjointness is asserted merely from different originating geometries.

This draft proves only the displayed channel statements, conditional
on independent review. A joint theorem for all two-/three-core sources
still requires the short classification and simultaneous short ledger.
The arbitrary-n Narayanan inequality remains open.

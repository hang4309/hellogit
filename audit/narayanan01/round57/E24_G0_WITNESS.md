# R57 auxiliary audit: an actual e=24 long row with g=0

This note is a real obstruction to extending the R52/R55 uniform
ordinary-root policy by simply substituting e=24 into g>=e-25.
It is NOT a counterexample to the Narayanan inequality and does NOT
prove that every possible restoration policy fails.

## Fixed graph and source row

Use the exact R50+x graph: the twelve-vertex core, the odd ordinary
clique O joined to every core vertex in F, and the four original C5
satellites, each with its one bridge to core vertex 0.

Use the selected induced core support
    T=(0,8,7,9,10),
with its actual F-cycle edges 08,87,79,9(10),(10)0. The original
selector accepts T before the satellites.

Take 21 ordinary vertices
    o_0,...,o_14,a,b,c_0,c_1,c_2,c_3.
The actual short circle is the ordinary C4
    C4=(c_0,c_1,c_2,c_3).

The actual long old odd circle Q has length 23 and is
    Q=(10,o_0,o_1,1,o_2,o_3,2,o_4,o_5,3,o_6,o_7,
       4,o_8,o_9,5,o_10,o_11,6,o_12,o_13,x,o_14).
Its eight core vertices are 10,1,2,3,4,5,6,x; its fifteen ordinary
vertices are o_0,...,o_14. Every consecutive edge is an actual F edge:
each is either core-to-ordinary or ordinary-to-ordinary. No core-core
edge is needed.

The complete old matching is
    M={08,79,ab}.
The first two pairs are actual F edges of T; ab is an actual edge of
the ordinary clique. The four satellites and C4 are retained as their
actual directed cycles. The row covers all 53 vertices:
    12 core + 21 ordinary + 20 satellite vertices = 53 = e+29
for e=24.

## Exact g=0 check

The ordinary runs between consecutive core vertices in Q have lengths
    2,2,2,2,2,2,2,1.
Thus every ordinary Q vertex has at least one core cyclic neighbor.
There is no ordinary vertex whose two cyclic Q-neighbors are both
ordinary, so the exact R52 exit count is
    g_s=0.
The lower bound g_s>=e-25 gives only -1 here and cannot supply an exit.

## Original qualification and genuine pool loss

At root 10, borrow the actual ordinary matching pair ab and retain
D={08,79}. The reconstructed support is exactly T, with the original
selector and both actual attachment patterns and both directions.
This gives the four actual T10 pool outputs with original new allocation
h=1. The long inverse has r<=36 by the exact twelve-core cross bound,
so at e=24 its original gate obeys
    K >= kappa(24)
      = (18*24-234)/(7*24-4)
      = 99/82 > 1.
Its complete W is at least K, so the old normalized edge weight
f=beta_Q/W is strictly positive. Each of the four T10 pools has H>0
and h=1, hence rho=1 there. Therefore this actual old row has strictly
positive withdrawal, at least
    4f > 0.
This is a genuine originally-qualified old row and actual R25 pool
traffic, not a synthetic capacity vector.

## A row-specific safe root for this witness

Although g_s=0, this particular row has a reusable safe root for its
actual loss channel. Choose z=o_0, whose cyclic Q-neighbors are 10
(core) and o_1 (ordinary), and borrow the same ordinary pair ab. The
two attachment patterns require respectively the cross edges
10-a, o_1-b and 10-b, o_1-a. All four are actual F edges because a,b
are ordinary and the ordinary clique is joined to the whole core.
Both directions are legal, giving four distinct exits.

Every such reconstructed support contains the ordinary root o_0,
so it cannot be any original R25 all-core induced support. Further,
p=ab is the ONLY matching pair whose deletion leaves an all-core
matching D: deleting 08 or 79 leaves ab in D, so those deletions cannot
reconstruct an R25 support. Thus every actual pool withdrawal of this
old row belongs to the single deletion matching D={08,79}. Apply the
R55 shared allocation sum_v h_D(v)<=1 and the four-outcome cap:
    ell_s <= 4 beta_Q/W_s.
Distribute this one loss over the four legal exits at z=o_0. Each
receives at most beta_Q/W_s, exactly no more than the row's original
normalized edge weight. This is a valid row-conservation repair for
the displayed g=0 witness, without any positive g_s assumption.

## Universal classification of the e=24 zero-g case

The displayed row is not an isolated accident. Consider ANY affected
long old row at e=24. Its matching size is m in {3,4,5,6}. If it has an
actual active pool, the deletion matching D=M minus {p} consists of
2(m-1) core endpoints, because the reconstructed R25 support is wholly
inside the twelve-vertex core. Therefore Q has at most
    c <= 12-2(m-1) = 14-2m
core vertices and at least
    o = 23-c >= 9+2m
ordinary vertices.

If g=0, every ordinary run between consecutive core vertices has
length at most two, so o<=2c<=28-4m. Combining gives
    9+2m <= 28-4m, hence 6m<=19.
Since m>=3, necessarily m=3. Then c<=8 and o>=15; o<=2c forces
c=8 and o=15. The matching M has six endpoints, exactly four core
and two ordinary. Since an active deletion D must be all-core, its
borrowed pair p is exactly the unique ordinary-ordinary pair in M.
Thus EVERY actual e=24 affected row with g=0 has precisely the safe
matching pattern treated above. Every other affected row has g>=1.

For a g>=1 row, retain the original R52 ordinary exits and the R55
shared loss bound. Its loss ell_s<=4m beta_Q/W_s is spread over
4m g exits, so every exit receives at most beta_Q/(g W_s)<=beta_Q/W_s.

For a g=0 row, use the unique ordinary pair p and any ordinary root z.
Both attachment patterns and both directions are legal, since each
endpoint of p is ordinary and hence F-adjacent to both Q-neighbors,
whether those neighbors are core or ordinary. The four exits are
distinct and non-pool because z is ordinary. Only this p can leave an
all-core deletion matching; all other deletions leave the ordinary
pair in D and cannot be R25 pools. By sum_v h_D(v)<=1 and the four
outcomes per root, the ONE complete loss is at most 4 beta_Q/W_s.
Spread it over these four safe exits. Again each exit receives at most
the original edge weight beta_Q/W_s.

Consequently, for EVERY affected e=24 long row, whether g is zero or
positive, every legal ordinary-root exit gets increment at most its
own original normalized edge weight. Thus the complete long-column
increment obeys Delta_p<=L_p, using the same complete set of 2e
originally-qualified long inverse slots.

At e=24 the original long gate is still strict:
    kappa(24)=(18*24-234)/(7*24-4)=99/82>1,
and the complete long baseline is
    L_p<=24/[6(24-13)]=4/11.
The unchanged short baseline is C_p<=2/9. Hence every ordinary
receiving column satisfies
    H_p+Delta_p<=2/9+2*(4/11)=94/99<1.
Core-singleton short receivers retain the R52 shared four-slot reserve
(52.21)--(52.22), which is independent of this long-row restoration.
The R52 source-union compatibility and all original K/complete-W gates
are unchanged. This closes the entire ordinary {4,24} source profile.

## Scope

The e=24 argument uses the actual twelve-core count, the actual
all-core condition for a selected R25 support, the R55 shared
deletion-matching allocation, and the four legal outputs for an
ordinary borrowed pair. It is not a finite enumeration and not a
generic claim about arbitrary matching patterns outside this source
domain.

The arbitrary-n Narayanan conjecture remains OPEN. The next boundary is
e=22; the e=24 g=0 classification does not by itself settle it.

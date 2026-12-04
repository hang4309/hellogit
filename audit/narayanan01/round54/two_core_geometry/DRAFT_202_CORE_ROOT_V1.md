# R54 drafter: complete (2,0,2) restoration through one chosen core-root block

Status: analytic draft for independent review. This is NOT its own
independent review, a Lean execution, or a proof of the main conjecture.
Base: exact R50+x graph at supplied HEAD
0431d35c9c40e7db2587a9b116de8cc653c66a8b. No graph edge or original
R50/R51 allocation is changed. The finite fixed-core calculation below
does not vary e, graph order, ordinary labels, actual long tours or directions.

## 1. Scope and complete original row

Consider all original R25 pools with actual even profile {4,e}, e>=28,
whose C4 contains two core vertices, and the positional short inverse
(k,j,h)=(2,0,2). The actual inverse triangle is Q=(v,a,b), where v is
core and a,b are ordinary. Its complete matching M has m all-core pairs.
Because an R25 support has 2m-1>=5 vertices and {v} union V(M) is in
the twelve-core, 3<=m<=5. All four satellites remain their actual C5s.

Write d=d_F(v,V(M)). A pair p is a collision pair precisely when the
full original R25 inverse test holds for U_p={v} union V(M minus {p}):
F[U_p] is the selected induced odd support, M minus {p} is the alternating
deletion matching, and the original selector is satisfied. This definition
includes geometrical pools whose assigned root weight is zero; excluding
all of them is stronger than avoiding only positive-new-traffic pools.
Let C(v,M) be the SET of these actual pairs and c its cardinality.

At root v every pair gives both legal attachment patterns and both
resulting directions, hence four distinct outputs. At either ordinary
root a or b, a pair with j neighbors of v gives 2j outputs. Thus

    r=2m-d, J=0, D_I=4m+4d,
    A=2/3+e/[2(e-1)]=(7e-4)/[6(e-1)], beta4=1/(12A),
    ORIGINAL K=COMPLETE W=(m+d)/(3A), f=beta4/W=1/[4(m+d)].    (1)

The equality is complete: every satellite has at most its one bridge
to the matching; a satellite cross pattern needs two cross edges, so its
actual degree is zero, and its positive-part K contribution is zero.
There are no other odd channels. If c>0 then d in {2,3,4}; therefore
m+d>=5, while 3A<=4 even for every actual e>=4. In particular all these
pool rows pass their ORIGINAL K gate strictly. W is not used in place of K.

No ordinary root can yield an R25 support: its reconstructed support
would have the root adjacent to all 2m-2>=4 remaining core endpoints.
Consequently the COMPLETE pool set consists exactly of the four root-v
outputs of each p in C(v,M), with any zero-allocation targets omitted from
actual withdrawal. The complete outside set consists of the 4(m-c)
other root-v outputs and all 4d ordinary-root outputs. Nothing is labelled
by an originating pool to make another copy of a source or column.

Let H_t be the complete original normalized R21 load, h_t the original
R50/R51 aggregate new allocation, and

    rho_t=max(0,H_t+h_t-1)/H_t (rho_t=0 if H_t=0).

The one actual source-row loss is

    ell_s=f * sum_(p in C(v,M)) sum_(t in four outputs at p) rho_t,
    0<=ell_s<=4c f.                                           (2)

Every pool retains its own actual H_t and rho_t. The inequality uses only
0<=rho_t<=h_t<=1. It does not assume equal pools, uniform new allocations,
positive loss at all geometric pools, or private loss accounts.

## 2. Complete pair classification and a single global choice

A type-j pair has j endpoints adjacent to v. At a collision pair p,
removing p must leave exactly two neighbors of v, in DISTINCT remaining
pairs, because they are the two endpoints of the induced even path.
This gives the following complete alternatives.

| d | Matching pair types when c>0 | Collision pairs | One chosen q |
|---|---|---|---|
| 2 | two type-1 pairs, m-2 type-0 pairs | type 0, c<=2 | least type-1 pair |
| 3, m>=4 | three type-1 pairs, m-3 type-0 pairs | type 1, c<=3 | least type-0 pair |
| 3, m=3 | three type-1 pairs | type 1, c<=2 by section 3 | least NONcollision pair |
| 4 | one type-2 pair, two type-1 pairs, m-3 type-0 pairs | unique type 2, c<=1 | least type-1 pair |

Here least uses the original fixed vertex order, and q is chosen from
the COMPLETE (v,M), once per actual source, without choosing one pool
support first. Reversal has the same q but remains a separate actual row.

The d=2 bound is the accepted R28 fixed-endpoint deletion lemma, also
used explicitly in R36 section 4.1. Briefly, three disjoint candidate
deleted pairs would leave three induced spanning paths with the same
endpoints. At a common endpoint u, the equations deg(u)-|N(u) intersect
p_i|=1 force deg(u)=1; its successor lies outside all three pairs. At
each subsequent common internal vertex x, the equations with right side
2 and a common predecessor imply 3(deg(x)-2)<=deg(x)-1, so deg(x)=2.
The three paths therefore follow one common sequence avoiding all three
deleted pairs, contradicting their different spanning vertex sets.

For d=3, the collision pair has one neighbor, and the remaining two
neighbors lie in different pairs; hence all three neighbor-containing
pairs have type 1. For d=4, the collision pair contains two neighbors;
the remaining two are in two distinct type-1 pairs. Thus there is just
one type-2 pair, so c<=1. These are actual matching constraints, not
an enlargement by formal incompatible borrowed blocks.

## 3. New exact-core lemma: m=3,d=3 cannot have three collision pairs

Suppose all three type-1 pairs a_i b_i, i=1,2,3, were collision pairs,
where v sees a_i and misses b_i. Removing pair i leaves an induced C5
on v,a_j,b_j,b_k,a_k. Therefore:

* B={b_1,b_2,b_3} is a core triangle;
* each a_i is adjacent to b_i and to neither other B vertex;
* the three a_i form an independent set;
* v misses B and sees all three distinct a_i.

The exact twelve-core edges are

    01,12,23,34,45,56,60,47,78,80,49,9-10,10-0,
    58,79,6-10,57,68,x0,x5,x10.

Its seven triangles are 068, 06(10), 0(10)x, 457, 479, 568, 578.
For a triangle B and b in B, let E_b be the external vertices seeing
exactly b of B. The following table follows by reading those edge lists;
it exhausts B independently of any long circle or ordinary set.

| B in listed order | Exclusive neighbor sets E_b | Obstruction |
|---|---|---|
| (0,6,8) | {1,x}, empty, {7} | no a for vertex 6 |
| (0,6,10) | {1}, {5}, {9} | no core vertex sees 1,5,9 simultaneously |
| (0,10,x) | {1,8}, {9}, {5} | the only possible v is 7, forcing A={8,9,5}; 58 is a chord |
| (4,5,7) | {3}, {6,x}, empty | no a for vertex 7 |
| (4,7,9) | {3}, {8}, {10} | no core vertex sees 3,8,10 simultaneously |
| (5,6,8) | {4,x}, {10}, empty | no a for vertex 8 |
| (5,7,8) | {x}, {9}, {0} | the only possible v is 10, forcing A={x,9,0}; 0x is a chord |

For the two common-neighbor claims: N(1)={0,2}, neither candidate sees
both 5 and 9; and N(3)={2,4}, neither sees both 8 and 10. For B=0(10)x,
N(9) intersect N(5)={4,7}; vertex 4 sees neither 1 nor 8, and vertex 7
sees only 8 of {1,8}. For B=578, N(x) intersect N(9)={10}, and 10 also
sees 0. The displayed chords contradict independence of A. This proves
c<=2 without an e sweep, a graph-order bound, or relying on a computer
enumeration of the old sources.

## 4. Four genuine exits and their complete shared column budget

Use root v and the single q from section 2. Both other Q vertices are
ordinary, so both attachment patterns and both output directions are
legal: exactly four exits. They are outside EVERY R25 pool. For a type-1
choice the remaining matching degree of v is 1 (d=2) or 3 (d=4), failing
the necessary degree-2 support condition. For the type-0 choice it is
3. At m=3,d=3 the chosen q explicitly fails the full collision test.

Give EACH of the four actual exits ell_s/4. This restores the one
complete old row once. It changes no other channel, and zero-loss rows
are left unchanged. In particular the ordinary-root legal exits exist
and were fully counted in (1), but the proposed restoration uses none.

At a physical receiving column t, the singleton v is core; the created
C4 has exactly two adjacent core vertices, the endpoints of q, and two
adjacent ordinary vertices. All remaining matching endpoints are core.
Every changed (2,0,2) inverse MUST remove the wholly core block of this
actual C4. It is UNIQUE. Hence there are at most TWO changed arriving
old directions in the entire physical column, independent of how many
pools each direction lost to. Removing a different actual block may
give an unchanged qualified short inverse, whose COMPLETE W remains
part of H_t; every legal long inverse also remains part of H_t.

Put w4=1/(12A). If q has type 1 then the root adjacency word around
the actual C4 has three ones and one zero. Exactly TWO adjacent blocks
have an absent closing edge, so the genuine missing-direction reserve
is S0_short=4w4. Every such chosen row has c<=2; both arrivals together
obey

    Delta_t<=2*(4c f)/4<=4f<=4w4=S0_short.                    (3)

If q has type 0, the word has two adjacent ones and two adjacent zeros.
Only the wholly core removed block is legal: exactly THREE blocks are
invalid, yielding S0_short=6w4. Here c<=3, and

    Delta_t<=2*(4c f)/4<=6f<=6w4=S0_short.                    (4)

All ancestors of the unique block have the same (v,M), f and q; equivalently
one may bound each of the at most two arrivals separately by c f. The
inequality f<=w4 is justified by the ORIGINAL K admission and complete W.
The actual complete physical ledger remains

    1-H_t=S0(t)+SK(t)+SW(t),   H_t+Delta_t<=1.                 (5)

This spends the one actual short missing-slot reserve once, not once for
each pool, pair type, reverse direction or source support. SK and SW are
not deleted from the ledger, and W-1 is not spent as a second budget.

## 5. Physical compatibility with the inherited and other new policies

These receiving columns have signature

    (core singleton; actual C4 with two core vertices;
     zero ordinary endpoints in the remaining matching).

The R52 ordinary-C4 short repair has TWO remaining ordinary endpoints;
the R53 type-A repair has ONE; the R53 type-B repair has an ordinary
singleton. The established long repairs and the proposed R54 ordinary-
root long repair have ordinary singletons. The mixed (2,1,1) ordinary-
root policy also has an ordinary singleton. Thus none of these increments
arrives at the columns in (3)--(5). The earlier all-long/five-circle domains
have different actual even-length multisets. This is a physical signature
argument; there is still only one H_t and one reserve at every receiver.

Conversely, no increment from this policy enters their receivers or any
R25 pool. Therefore the (2,0,2) part introduces no competing increment
in the ordinary-root three-core C4 ledger. It does not by itself prove
the remaining mixed or long cases; those require their own complete
shared budgets.

## 6. Named genuinely positive family for EVERY even e>=28

Let the ordinary clique be O={o_0,...,o_(e-4)}, of odd size e-3, with the
unchanged complete join to the twelve-core and the four fixed satellites.
Put x=11. Consider the actual old source

    Q=(10,o_0,o_1),  M={08,79,5x},
    E=(1,2,3,4,o_2,6,o_3,o_4,...,o_(e-4)),

with each of the four actual satellite C5 directions fixed arbitrarily.
E has five core vertices and e-5 ordinary vertices, hence length e.
Every displayed adjacency is an actual F edge, and all vertices are
covered once. Reverse Q is a different actual old source; E reversal or
satellite reversals are separate spectator contexts.

Root 10 sees exactly 0,9,x among M, so d=3,m=3. Every satellite sees
only its bridge to matching endpoint 0, and the COMPLETE values are

    r=3, J=0, D_I=24, K=W=2/A>1, f=1/24.                  (6)

The collision pairs are EXACTLY 5x and 08. Borrowing 5x gives four real
T10 pools, with induced support T=(0,8,7,9,10), actual two-core C4, and
original h=1. Their complete H is positive since both Q directions
enter with f=1/24 each. Thus each rho=1 and this row loses 4f=1/6 there.

Borrowing 08 gives four pools from the ADDITIONAL induced C5
U=(5,x,10,9,7), with original R51 uniform aggregate h=2/5. These pools
have zero actual withdrawal. To see this without replacing H by a subset:
their root 10 sees three of the four actual C4 vertices (08 and two
ordinary vertices). The core removed block gives the two rows in (6),
of total short load 1/12. The other legal adjacent block gives a two-core
triangle with matching degrees 3,3 and original K=1/A<1. Thus it is
REJECTED at the original gate; the two other blocks are structurally
absent. Every long inverse has matching size 3. Since the retained C4
uses two core vertices, at most ten core vertices split between Q_long
and M_long, and hence r_long<=25. All satellite K terms and degrees are
again zero, while

    W_long>=K_long>=[3-25/(e-1)]/A
                  =6(3e-28)/(7e-4)>1,
    H_long<=2e*we/K_bound=e/[2(3e-28)]<=1/4  (e>=28).

This includes ALL formal long directions; missing or rejected directions
only lower the load. Therefore the COMPLETE H<=1/12+1/4=1/3 and
H+2/5<=11/15<1 at each additional-C5 pool. Its actual rho is zero.
There are no other pool pairs. The complete ONE row loss is exactly

    ell_s=1/6>0.                                           (7)

The least noncollision pair is q=79. Its recovered putative support
{10,0,8,5,x} contains the core triangle 0,10,x and is not an induced C5.
Each of its four actual exit columns receives precisely the two reverse
Q rows, each adding ell_s/4=1/24; the total increment is 1/12. Root 10
misses 7 and sees 9, so S0_short=4w4 and the complete column obeys (5).
All other short and long old ancestors remain in H with their own
original qualification and complete W.

The named finite control at e=28 is supplementary evidence, to be executed
and archived separately. Equations (1)--(7), the literal e-parameterized
cover and the fixed-core triangle argument prove the unbounded statement;
no finite control is extrapolated to all e.

## 7. Preserved exploratory route and remaining proof boundary

explore_receiver_001.py/.json tried distributing over all ordinary-root
exits. Its allocation routine inadvertently treated every C7 containing
1,2,3 as an original C7; only the original four supports have that allocation.
The file is retained unchanged as a failed exploratory input, and
explore_receiver_002.py uses the correct original-four / additional-uniform
distinction. The latter proposed ordinary-root policies produce a coarse
joint short bound 49/72, exceeding 9/16; this is only a failure of that
separate short-budget certificate, NOT a complete actual column deficit.

The present policy uses one core-root block, eliminates that overlap and
has the exact direct proof (3)--(5). No original R36 relay, deficient cut,
or necessity claim is used. This is a strict proposed restoration theorem
for one entire positional class, not a completed theorem for all {4,e}
sources until the other positional and long cases are separately joined.

# Independent review: the complete mixed short column, V2

Decision: **APPROVE the exact V2 draft**, SHA256
`051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f`.
No P0, P1, or P2 mathematical defect was found. This directory retains the
hash-before-read receipt, untouched draft, independent checker, and output.
V1 remains separately frozen; approval here is for the stronger V2 statement
without a positive-arrival existence hypothesis.

## Original source and combined row loss

For a two-core triangle Q=(x,y,z), z ordinary, and its unique mixed matching
pair {c,o}, the actual short count is

    r=4m-a-b, J=2m-a-b+T, D_I=2(a+b+T),
    K=max(0,a+b-m)/(3A), W=(a+b+T)/(6A), f=1/[2(a+b+T)].

These formulas use complete original K and W. At a root-x pool, the induced
support has degree two at x, while the external core root y sees at most
two deletion-matching vertices. With u=xc, v=yc, original qualification
forces d+u+v>=m and consequently u+v>=1. Only borrowing the mixed pair can
produce a pool. Both roots' pool losses belong to the same source row;
their combined loss is at most

    2f[(1+v)h_D(x)+(1+u)h_D(y)].

There are exactly 2(u+v) ordinary-root exits. Dividing this one combined
loss by the entire exit set yields the stated paired increment factors.
The core-root policy in the approved (2,0,2) draft is essential: that policy
does not add an unaccounted ordinary-root arrival here.

## Fixed support geometry and original allocations

The fixed twelve-core has exactly eleven induced odd supports of order at
least five: five C7 and six C5. The reviewer independently enumerated core
subsets and tested induced degree-two connectedness, without importing a
drafter list. The analytic classification was also read: supports through
1,2,3 use the forced 0-1-2-3-4 path and one of five chordless returns; supports
avoiding them must use 9-10 and one of the six stated returns. No larger
induced odd support survives.

All external incidences and all 38 positive root-allocation/deletion-matching
entries were reconstructed. Every external core vertex has at most three
neighbors in a support, giving the required bound two after deleting an
adjacent pool root. The original four C7 use their original 2/3 allocation;
the added C7 containing x uses 2/7. The only deletion matching with repeated
positive roots is {5x,9-10}, whose roots 4 and 7 each have h=2/5. Every other
deletion matching has at most one positive root, of mass at most one. Thus
the actual shared allocation satisfies h_D(a)+h_D(b)+h_D(c)<=1.

## Complete short and long budget

At C4=(a,b,c,o), ordinary singleton, and all-core remaining matching D, all
eight short inverse directions are legal. The two one-core pairs have
masses 1/[2(m+d_c+1+eta)] and 1/[2(m+d_a+1+eta)]. The two mixed pairs have
denominators d_a+d_b+t_ab+4+2eta and d_b+d_c+t_bc+4+2eta, and are included
only by their original gates d_a+d_b+eta>=m+1 and d_b+d_c+eta>=m+1.

V2's scalar bound is valid for all natural parameters satisfying the stated
local degree implications. When no qualified mixed pair has a positive
endpoint allocation, its increment is zero and the total is <=1/2. For
eta=0, an active qualified pair forces m=3 and its two degrees equal two;
both gates give <=2/3 and one gate gives <=7/12. For eta=1, the bound is
1/5+4/9=29/45. The two mixed factors spend the single shared allocation sum.
No finite receiving-column maximum is used in place of this proof.

Adding the complete k=3 long baseline and every long increment gives

    H+Delta_short+Delta_long
      <= 2/3 + e(e-11)/[2(e-16)(3e-23)] <= 121/122 < 1

for all real e>=28. The uniform comparison numerator is
(e-28)(87e-782), and the one physical slack identity is
1-H=SK_short+SW_short+SW_long. No second W-1 reserve is issued.

## Named physical witness and execution

For every even e>=28, the explicit family has pool W=(6,8,7,9,10),
Q=(5,8,o0), M={6(10),79,4o1}, and complete K=W=4/(3A). Four root-8 pool
outputs have h=1 and rho=1; two root-5 outputs have h=0. Hence the actual
combined row loss is exactly 1/4, restored over two ordinary-root exits.

The reviewer independently reconstructed both e=28 receiving columns,
their eight short and 56 long directions, and every actual pool of every
arriving row. Their short baseline is 29/72, short increment 1/4, and
short final load 47/72. Their actual long increment is **zero**. All long
baseline entries remain; the full final load is
`7681195825118/8957201351805`. This is a genuine positive SHORT-loss witness,
not a claimed example with simultaneously positive short and long arrivals.

`independent_211_check.py`, SHA256
`afdb394f59037c5cd031e55c3cb700bfd15b419dd437b0c2e069211319987ff1`,
imports only reviewer-owned operation/geometry code. It also checks all
5,587 fixed-core path/matching states. Their diagnostic maximum 47/72 is
not promoted to an unbounded replacement for the analytic 2/3 bound.
Execution 001 passed with stdout SHA256
`a498dd955c2dd706d2e74e750217b680359045b36a89d49f5771fa70efc438ae`
and empty stderr. No Lean execution is claimed.

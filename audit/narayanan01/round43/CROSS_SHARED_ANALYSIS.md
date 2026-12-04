# ROUND43 additional author witness: four distinct rows share one column

Date: 2026-12-04 (UTC+8). Author work, not independent verification.
All previously frozen WITNESS_* artifacts are retained byte-for-byte.
This note uses the SAME double-C7 theta plus ordinary clique and four
single-bridge satellites. It adds one named target on the same N40 graph,
not another graph order or a graph-size sweep.

## 1. A real two-support collision distinct from dual-row aliasing

Use the unbounded graph family from WITNESS_ANALYSIS.md: every even
N>=40, ordinary clique size q=7N-2, total n=q+29. The two odd supports
are U_b=(0,1,2,3,4,5,6) and U_c=(0,1,2,3,4,7,8). All four C5 satellites
are singly bridged to0. Original selectors and zero satellite K/degree
are as proved there; no ambient triangle-free premise is introduced.

Fix an ordinary pair p={p_0,p_1}. Take an actual target t with singleton2,
matching

    N_t={(0,1),(3,4),p},

one length-N even circle R containing adjacent blocks(5,6) and(7,8),
and six all-ordinary length-N circles. R has N-4 ordinary vertices.
Choose the actual order

    R=(5,6,x_1,x_2,x_3,x_4,7,8,x_5,...,x_(N-4)).

The two branch blocks are separated by at least four ordinary vertices
in both cyclic directions. Every indicated edge is an actual F edge.
All vertices are covered exactly once, since the target uses two
ordinary matching endpoints, N-4 ordinary vertices on R and six N-sets.
The target is outside all R25 pools: its recovered support contains
the ordinary endpoints p_0,p_1.

An I inverse borrowing(5,6) has old odd circle

    C_b=2+(R minus {5,6}),
    M_b={(0,1),(3,4),(5,6),p}=D^b_2+p.

It has a unique U_b signature. An inverse borrowing(7,8) has

    C_c=2+(R minus {7,8}),
    M_c={(0,1),(3,4),(7,8),p}=D^c_2+p,

with a unique U_c signature. Both old directions are kept in each case.
The two odd supports differ: C_b contains {2,7,8}, while C_c contains
{2,5,6}. Therefore these are FOUR distinct actual rows, not one actual
row described twice by different support labels.

No other pool-incident inverse occurs at this actual column. Every
inverse old odd circle contains singleton2. Both U_b and U_c contain2,
so any pool operation from it must release2: a different pool root
would require2 to be an old matching endpoint. Completing D^b_2 from
N_t requires exactly block(5,6), and completing D^c_2 requires exactly
block(7,8). These two blocks occur once each in R, and neither exists
in a retained all-ordinary circle. This proves the global count of
four marked actual directions over all possible source groups.

## 2. Original qualification and the COMPLETE actual degree

Each of C_b,C_c has three theta vertices and L=N-1 vertices in total.
The matching has six chosen-support theta vertices plus the ordinary p.
Root2 misses four of those six theta endpoints. Each of the two
other-branch old vertices has exactly one neighbor among the six,
namely0 or4, and hence misses five. Every ordinary old vertex sees
every matching endpoint. Consequently

    r=4+5+5=14,
    K=(4-14/L)/Phi,
    Phi=7N/[2(N-1)].

The equality D=4Lm-4r requires verification, not just the R21 lower
bound. The three theta vertices in either old circle have no pair at
cyclic distance two: the two branch vertices are adjacent, and the
chosen spacing separates both from2. Thus every old root's two cyclic
neighbors include an ordinary vertex. That neighbor is F-complete to
the old matching, so every double-missing cross pattern in (36.20)
vanishes. All four satellite channels have degree zero. Hence

    D=16L-56=16N-72,
    K=W=(8N-36)/(7N)>=1,
    f=1/(16N-72).                              (CS43.1)

This holds throughout N>=40. The four rows are genuinely originally
qualified, with complete W, not merely formally reversible.

## 3. Positive actual withdrawals from both support classes

The two cyclic neighbors of root2 in each old circle are ordinary.
Borrowing p at root2 supplies four actual pool outputs per old row.
Each resulting even cover has one C_N containing the alternative
branch pair and six all-ordinary C_N circles, exactly the unbounded
subdomain in WITNESS_ANALYSIS.md§2. Its WHOLE group therefore satisfies

    H_t >=3N/[4(N-2)]>3/4 at every root,
    total direct residual <=7(N-8)/[4(N-2)]<7/4<2.

These inequalities hold for every actual tour in those groups.
Thus each actual withdrawal fraction under the common h=2/7 insertion
is strictly greater than1/21. None of these positive losses is imposed
as artificial frozen traffic.

For C_b, the unique type-0 pair in D^b_2 is(5,6). For C_c it is(7,8).
Both patterns and both output directions are legal because the old
cyclic neighbors of2 are ordinary. Each row therefore has four outside
exits, including this SAME actual target t. The current matching after
each repair contains p, so no such output enters either R25 pool.

Combine all four pool withdrawals once per actual old row, then put
one quarter of that loss on each of its four exits. At t all FOUR
distinct rows increase. Their true combined increment obeys

    Delta_t >4/[21(16N-72)]>0,
    Delta_t <=4h w_R=4/(49N),                  (CS43.2)

where w_R=1/(14N). A support label supplies no extra row or column
budget, and no W-1 term is reused.

## 4. Complete shared column budget

Root2 is nonadjacent to all four branch vertices5,6,7,8. They are
arranged as two adjacent zero pairs separated by ordinary vertices.
The four zero positions produce exactly eight distinct invalid block
starts (Z+1) union (Z-2). Every retained circle has an all-one root word.
Therefore

    S_0(t)=16w_R=8/(7N)>4/(49N)>=Delta_t.       (CS43.3)

Every other actual inverse channel remains in the current baseline.
All usable inverses here actually pass original K. In R, let k be
the number of branch vertices in the inverse borrowed block. A block
has k=0,1, or2; for k=2 it is one actual branch pair. The old theta
vertices consist of2 and the remaining4-k branch vertices; matching
theta endpoints consist of0,1,3,4 and those k borrowed vertices.
Root2 contributes2+k missing edges. Each remaining branch vertex has
one matching neighbor0 or4, plus its branch partner if that partner was
borrowed. The number of such cross-partner edges is0,1,0 respectively.
Thus the missing count is exactly

    (2+k)+(4-k)(3+k)-(0,1,0)_k=14.

This gives the original K in (CS43.1) for every usable created-channel
inverse. Its complete W may be LARGER than K for other blocks, because
the double-missing correction need not vanish there; the diagnostic
retains each actual W instead of assigning the marked rows' value.

For each retained ordinary channel, its inverse old circle contains
only theta vertex2. It misses two matching theta endpoints, giving
r=2, D=16N-24 and K=W=(8N-12)/(7N)>1. Every one of its2N directions
has positive flow, with complete channel baseline N/(8N-12).

Consequently S_K(t)=0, all seven channels have positive baseline,
and S_W(t) is the remaining nonnegative normalization deficit. The
identity1-H_t=S_0+S_K+S_W and (CS43.3) give final load strictly below1.
This is a structural common repair, not a failure cut, and no relay
is needed for this particular shared column.

## 5. Named additional execution on the unchanged N40 graph

CROSS_SHARED_diagnostic.py checks the frozen author helper's SHA256
before importing it, disables bytecode writing and does not execute
the helper's main routine. Reusing the helper is disclosed: this is
author evidence, not independent verification. All WITNESS_* bytes
are retained and their manifest is rechecked after this execution.

There was ONE run: exit0, empty stderr,0.788333943 seconds. Exact argv,
interpreter, UTC timestamps and all execution hashes are preserved in
CROSS_SHARED_execution.json. The target has root2, matching
{01,34,9-10}, and actual new circle

    (5,6,11,12,13,14,7,8,15,16,...,46).

The six retained circles partition47,...,286 into forty-vertex blocks.
The graph is the same q278,n307 graph as the frozen original witness.

| Quantity | Exact observed value |
| --- | --- |
| Marked actual rows | four, two directions for each unique support |
| Each marked row r,D | 14,568 |
| Each marked row K=W | 71/70 |
| Distinct withdrawal columns | eight, four per support |
| Load at each recorded withdrawal column | 4448213/4856400 |
| Complete repair baseline | 18253735/20468448 |
| True combined repair increment | 6855491/4421523722 |
| Final repair load | 7394333599657/8277092407584 |
| Exact S_0,S_K | 1/35,0 |
| Exact S_W | 8149501/102342240 |

The created channel has64 usable/qualified actual directions. Each of
the six retained channels has80 usable/qualified directions and
baseline10/77. Full K/W, all source identities, every unchanged
baseline, four positive withdrawals per marked row, four legal
outside exits per row and all seven channel records are preserved.
The4664 cached complete old-row profiles concern this one extra target
and its eight actual withdrawal columns, not a graph-order sweep.

The exact named computation is finite supporting evidence. The
all-N inequalities and direction bounds are proved in§§1–4.
No Lean, Lake or CI was run. No git, protected-file, issue, network,
or unrelated external action was performed by this author task.

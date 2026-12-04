# ROUND43 author witness: eight real losses across both theta supports

Date: 2026-12-04 (UTC+8). Author/coauthor work, not an independent review.
Starting research HEAD: fa73944d2d500d151fa66d23f19114366a836f60.

This note supplies an unbounded family with two actual R25 supports,
whole-group direct residual below two, a genuinely shared old row with
eight positive pool withdrawals, and an actual repair column with seven
positive inverse channels. The all-group theorem for the entire theta
carrier is a separate structural argument. This witness neither freezes
invented traffic nor exhibits a deficient full-I cut.

## 1. The fixed theta graph and actual source groups

Let T have vertices0,...,8 and edges of

    U_b=(0,1,2,3,4,5,6),
    U_c=(0,1,2,3,4,7,8).

The two cycles share the induced path0-1-2-3-4. The remaining theta
cycle is the even C6=(0,6,5,4,7,8). Join a clique O of q ordinary
vertices completely to T. Attach four disjoint C5s, each with exactly
one bridge from vertex0 to one vertex of that C5, and no other external
satellite edge. Use the natural order with all core vertices before
all satellites.

A long induced cycle cannot contain an ordinary vertex: an ordinary
vertex is adjacent to every other core vertex, producing a chord in
any core cycle of length at least four. A bridge cannot belong to a
cycle. The only induced odd supports of length at least five are U_b,
U_c and the four satellites. U_b and U_c overlap, so every R25 row
uses exactly one of them and all four satellites. The chosen core
support is lexicographically first among that row's five odd supports.
Both are actual source supports, not two labels on one source.

For a chosen U_sigma, its complement in T is the other branch pair.
That pair is an edge, and both its vertices are adjacent to all O.
Thus O plus the other branch pair is a clique. All its actual even
circle covers, tours and directions are legitimate residual covers.
The singleton and all target matching endpoints recover U_sigma
uniquely, so different-support pools cannot be the same actual column.

In every pool inverse the matching has four pairs. Each satellite has
at most one F cross edge to all eight matching endpoints, so its
missing-cross count is39 or40, its original positive K term is zero,
and its actual I degree is zero. The latter assertion follows because
every potential satellite-root operation requires two cross edges
with distinct old endpoints; the entire satellite has at most one.
K=0 alone would not have implied zero degree in a general graph.

## 2. An unbounded seven-circle subdomain with direct insertion failure

Choose every even N>=40 and q=7N-2. Partition O into a set X of N-2
vertices and six sets X_1,...,X_6 of N vertices. For the U_b source,
take an actual even cycle R_0 on {7,8} union X and one actual cycle
R_i on each X_i. Every R_i has length N. For the sibling U_c source,
replace {7,8} by {5,6} in R_0, retaining the six ordinary circles.
All satellite directions are fixed but arbitrary; the calculations
below are unchanged for each such choice.

For BOTH supports, every pool root v and every actual tour on these
supports has the same seven-circle normalization

    Phi=7N/[2(N-1)],     w_R=1/(14N).

Consider any of the six all-ordinary inverse channels. Its old odd
circle consists of v and N-2 ordinary vertices; its old matching is
D_v plus an ordinary borrowed pair. The only missing cross edges are
the four missing edges from v to the other six chosen-U vertices.
Hence, writing L=N-1,

    r=4,
    D=16L-16=16(N-2),
    K=W=(4-4/L)/Phi=(8N-16)/(7N)>=1.

For the degree equality, every old root except the two cyclic
neighbors of v has16 operations; those two roots have8 each. This
counts all four matching pairs, both patterns and both new directions.
Every satellite channel has degree zero. Thus all2N actual inverse
directions in each ordinary channel have normalized edge weight1/D,
and the channel contributes exactly N/[8(N-2)].

The six ordinary channels alone give the uniform actual-load bound

    H_t >= 3N/[4(N-2)] > 3/4.

Consequently each entire seven-column group satisfies

    sum_(v in U_sigma)(1-H_t)
      <=7(N-8)/[4(N-2)] <7/4<2.                 (W43.1)

This holds for ALL actual tours and both directions, not only for the
adjacent-branch-pair tours subsequently used to exhibit a shared row.
It is an entire-group obstruction to direct insertion into the
unchanged normalized table, not a single-column overload.

The seventh channel R_0 also has genuine qualified flow. For every
structurally usable inverse, let k be the number of other-branch
vertices in its borrowed pair. If k=0, the two other-branch vertices
remain in the old circle, and missing edges are at most4+12=16.
If k=1, one remains, and the bound is4+1+6=11. If k=2, the bound is
4+2=6. Ordinary old vertices have no missing cross edge. Therefore

    r<=16,
    K >= (4-16/(N-1))/Phi=(8N-40)/(7N)>=1.     (W43.2)

All structurally usable directions pass ORIGINAL K for N>=40, with
equality permitted. A pool root misses at most the two branch vertices
on R_0, so there are at least2N-8 usable directions, a positive number.
Thus all seven channels have positive actual old flow.

## 3. A single actual old row with eight positive pool losses

Choose the real adjacent-branch tours, and take

    C=(0,x_1,...,x_(N-2)),
    M={(1,2),(3,4),(5,6),(7,8)},
    E={R_1,...,R_6}.

The two odd orientations of C remain two distinct actual R21 rows.
The other four odd cycles are the satellites. The same row has both
matching signatures

    D^b_0={(1,2),(3,4),(5,6)}, borrowed pair(7,8);
    D^c_0={(1,2),(3,4),(7,8)}, borrowed pair(5,6).

Both old cyclic neighbors of0 are ordinary. Each borrowed branch pair
therefore gives two legal patterns and two new directions: four actual
pool columns for U_b and four different actual pool columns for U_c.
The unchanged target matching distinguishes the two support classes.
One actual row has eight outputs in their union; it is not duplicated.

Here0 has exactly three matching neighbors, namely1,6,8. All ordinary
old vertices see all eight matching endpoints. Thus

    r=5,
    D=16L-20=16N-36,
    K=W=(4-5/L)/Phi=(8N-18)/(7N)>1.            (W43.3)

The old root0 and all ordinary roots except its two cyclic neighbors
have16 operations. Those two neighboring roots have6 each, giving
16(L-2)+12=16L-20. This is complete W; no odd channel is omitted.
Each actual outgoing edge from either old direction has f=1/D.

Use the common normalized-table insertion rule h=2/7. Every one of
these eight pool targets remains in the seven-circle subdomain of§2,
so its actual overload factor obeys

    lambda_t=(H_t+h-1)/H_t >1/21.              (W43.4)

Both support classes therefore cause positive withdrawals on the SAME
actual row. Its total loss is the single sum over all eight columns,
with no extra row allowance assigned to either support.

## 4. Eight outside exits and a globally shared actual repair column

Borrow either common-path matching pair (1,2) or (3,4), keeping root0.
For each pair, both patterns and both output directions are legal,
giving eight distinct actual exits in total. Their recovered
root-plus-matching supports are respectively

    {0,3,4,5,6,7,8},   {0,1,2,5,6,7,8}.

Neither equals U_b or U_c. Thus none of these eight exits enters a
different-support R25 pool. In contrast, borrowing(5,6) or(7,8) does
enter the other/source pool; those operations are not counted as exits.

Restore the combined eight-column loss of each actual row equally on
its eight outside exits. Every increment is at most h beta/W<=h beta.
This preserves one row budget and does not reuse W-1.

Fix an actual repair t obtained by borrowing(3,4). Its current matching
is {(1,2),(5,6),(7,8)}. Its new circle contains exactly theta vertices3,4;
all retained circles are ordinary. Any pool-incident inverse old row
contains the current singleton0 in its odd circle. Because BOTH U_b and
U_c contain0, it must release0 at its pool outputs: every D^sigma_v
for v!=0 would require0 to lie in the old matching instead.

To restore either D^b_0 or D^c_0 from the current matching, the inverse
must therefore borrow precisely(3,4). That actual block occurs only
once, in the new circle. Its two old orientations are the ONLY
pool-incident incoming directions at this entire actual repair column.
They each have both pool signatures, rather than becoming four rows.
This accounts for all possible originating groups and all unchanged
inverse channels.

Both actual old directions choose the same set of eight exits. By
(W43.4), their true combined increment at t is

    Delta_t > 2/[21(16N-36)] >0.              (W43.5)

The increment is the actual combined loss divided by eight, not an
artificial maximal cap. The root0 is nonadjacent to both3,4, which are
adjacent in the new circle. For N>=40 these two zero positions forbid
exactly four distinct block starts. Every retained root word is all
one. Therefore the complete structural reserve is exactly

    S_0(t)=8w_R=4/(7N),
    Delta_t <=2h w_R=2/(49N)<S_0(t).          (W43.6)

All incoming old baselines are retained. In fact, in this subdomain all
usable repair ancestors pass original K. For a retained ordinary
channel their missing count is3. In the created circle, if an inverse
borrows two ordinary vertices, its old theta vertices0,3,4 contribute
respectively3,5,4 missing edges, total12. Borrowing(3,4) gives5; a
mixed borrowed pair gives at most9. Thus r<=12 uniformly, and
(4-12/(N-1))/Phi>=1 for N>=32. Consequently S_K(t)=0 here; existing
normalization deficits are nonnegative but not needed for (W43.6).

The complete baseline plus both actual increments is less than one.
This is a real shared-column repair across two support origins, with
seven occupied actual inverse channels. It is not a zero-stock failure
claim, does not require a relay, and is not an unrestricted Hall cut.

## 5. One named actual execution

WITNESS_diagnostic.py constructs N=40, q=278, n=307. Ordinary vertices
are9,...,286; the four C5s use287,...,306. It takes X=9,...,46 and six
successive forty-vertex ordinary circles. The author helpers for cycle
rotation, I outputs, inverse reconstruction and full K/W adapt ROUND42
code. This is explicitly an AUTHOR transcription, not an independent
verification implementation.

There was ONE execution of this script. It exited0 with empty stderr
in1.873575710 seconds. The exact interpreter/argv, working directory,
UTC timestamps, script/result/stdout/stderr hashes are preserved in
WITNESS_execution.json. Raw outputs are retained unchanged.

The named values are:

| Quantity | Exact observed value |
| --- | --- |
| Phi | 140/39 |
| Shared old-row K=W | 151/140 |
| Shared old-row r,D | 5,604 |
| Pool outputs per actual old direction | eight: four U_b and four U_c |
| Each sibling group's whole direct residual | 2349049959498239/4102090030158120 |
| Root0 pool load, each sibling context | 7748486299/8387908815 |
| Complete repair baseline | 21730589/23903904 |
| TRUE combined repair increment | 6149930009/8190150018043 |
| Final repair load | 1179627756470045513/1296533508456279072 |
| Exact S_0 | 1/70 |
| Exact S_K | 0 |
| Exact S_W | 64114073/836636640 |

The created repair channel has72 usable and72 qualified directions;
each of the six retained channels has80 usable and80 qualified ones.
Every channel's baseline is positive. Exactly two actual old directions
receive increments, and each record contains all eight real withdrawals.
All actual source/target covers, matching edges, cyclic edges, original
qualification and the identity1-H=S_0+S_K+S_W are checked.

The program evaluates11316 cached complete old-row profiles from the
named fourteen pool columns, repair column, and the actual withdrawal
columns. This is an internal profile count at ONE graph order, not an
enumeration of graph orders or a proof for all N. The infinite bounds
are proved in§§2–4 independently of this finite observation.

## 6. Limits and handoff

This note does not prove the complete carrier theorem by executing
every R25 cover. It proves the unbounded witness inequalities and the
dual-row/shared-column local repair analytically, and audits a named
instance. General single-signature rows, residual even covers splitting
the alternative branch vertices, and interaction with the chosen other
repair recipes require the separate complete common-flow proof.

The example proves that actual cross-support competition and whole-group
direct-residual insufficiency DO occur in the requested graph. A shared
row must have its eight losses restored once. It does not prove failure
of all same-root repairs: the two common-path pairs are genuine exits.
No fixed-cap failure is called Hall failure, and no auxiliary conclusion
is promoted to the permanent/Hamilton inequality.

No Lean, Lake or CI was run. No network, git, protected-file, issue or
external-contact action was performed by this author task.

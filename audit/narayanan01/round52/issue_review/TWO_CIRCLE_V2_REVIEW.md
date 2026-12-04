# Independent review: an ordinary C4 and one long circle

## Verdict

**APPROVE the proposed analytical source-union theorem for e>=30.**
No P0 or P1 defect was found. The reviewed draft is
`mixed_geometry/DRAFT_ORDINARY_C4_ONE_LONG_V2.md`, SHA256
`138302fd6db6e0e6edce3777cdc936293b8b340f40dfc56b3e9cc606f296767a`.
The hash was checked before reading. The reviewer did not draft or modify
that manuscript or import its implementation/ledger.

The accepted domain requires a **purely ordinary actual C4** and exactly
one actual other even circle of length e>=30, on the exact R50+x graph.
It includes every actual induced core support and uses the unchanged
original K gate and complete W. This is an auxiliary common-table result,
united with the stated earlier source domains. It does not prove all
short-circle profiles or the arbitrary-graph Narayanan conjecture.

## Geometry and simultaneous accounting

### Actual short directions have positive loss and a different repair

A pool inverse consuming the pure ordinary C4 reconstructs a triangle
with one core root and two ordinary vertices. The extra matching pair is
ordinary, while the deletion matching of the selected induced support is
core. The exact missing count is 2m−4. Every triangle root has an ordinary
neighbor, so no attachment pattern has both cross edges absent. Direct
counting yields degree 4(m+4), original K=W=(m+4)/(3A)>1, and normalized
edge 1/[4(m+4)]. This is original admission, not admission inferred from W.

Only the one core triangle vertex can be a pool root, and only the
ordinary matching pair can be borrowed to recover an all-core induced
support. Hence there are at most four actual pool edges in the one row
loss. Their H and rho need not agree. The proof uses only rho<=1.

The two endpoint pairs of the induced deletion path each contain one root
neighbor. Deterministically selecting one pair gives four distinct legal
exits because the two old triangle neighbors are ordinary. The retained
ordinary matching pair excludes every induced-core R25 pool.

At a physical short receiver, the mixed C4 has exactly two adjacent core
vertices: the selected pair. That is the unique all-core block that can
reconstruct a changed short source, so at most two actual old directions
arrive. The core root misses exactly one of those four circle vertices;
the two blocks leaving that missed vertex in the path give four missing
directions. One shared four-slot S0 reserve pays for both arrivals. All
unchanged long inverses retain their own complete W; no long-traffic
estimate is needed at these core-root receivers.

### Long repairs use exact unchanged short traffic at ordinary receivers

An affected long row retains the pure ordinary C4. Its matching has at
least four core vertices, so the same eight-core union bound gives
g>=e−25, at most 32m pool edges and 4mg ordinary exits. Its total loss is
distributed once. These receiver roots are ordinary and therefore cannot
be short-repair receivers.

At one such physical receiver all formal block inverses are legal. The
core cross-count bound 36 gives the original long K and full W lower bound
`(18e−234)/(7e−4)>1` for e>=30. Summing their actual weights gives the
complete long load at most e/[6(e−13)].

Every C4 inverse at this ordinary receiver has an all-ordinary triangle,
zero missing count, degree 12m, and complete K=W=m/A. The four satellite
channels vanish by the actual single-bridge geometry. Thus all eight
short directions are originally qualified and their exact baseline is
2/(3m)<=2/9. They have no pool loss and no increment. They are not dropped
or replaced by long-circle directions.

The final column bound is

    2/9 + e(e−17)/[6(e−25)(e−13)] < 1,

because the exact margin numerator is

    (e−30)(11e−151)+20.

At e=30 the bound is 151/153. For 30<=e<38 an individual long repaired
edge need not fit its raw beta; the proof correctly uses the **same
column's** exact short SW plus long SW once. There is no second W−1
resource. The new finite V2 contract explicitly reflects this distinction.

### Union and remaining scope

Short and long affected rows have different main odd lengths, and their
receiver roots are respectively core and ordinary. Their policies cannot
double-charge one row or column. Matching size and produced even-length
multiset are invariant under the main I operation. They separate this
{4,e} profile from the old all-long and newly accepted five-circle
profiles; the old empty profiles have no losses. Within the new profile,
the uniqueness of the selected short block and complete long inverse
sum handle all support/root descriptions jointly.

The pure-ordinary C4 hypothesis is material. No approval is given to
dropping it, to treating a short mixed source with positive traffic as an
empty pool, or to combining unrelated repair policies at the same column.

## Independent executed actual-graph controls

The script `check_two_circle_v2.py` constructs the one named e=38 graph
and counts every legal attachment pattern for every old inverse of two
physical receivers. It uses the reviewer's earlier graph primitives,
whose exact helper hash is in the execution receipt; it imports no
drafter code or stored result. Every satellite degree and original gate
term is explicitly checked to be zero. K and complete W are calculated
separately, and reverse old directions remain distinct.

| Quantity | Shared short receiver | Ordinary long receiver |
| --- | --- | --- |
| Graph order | 67 | 67 |
| Formal directed slots | 84 | 84 |
| Legal distinct old directions | 60 | 84 |
| Original-qualified directions | 60 | 84 |
| S0 | 52/131 | 0 |
| SK | 0 | 0 |
| Changed directions | 2 | 2 |
| Actual added load | 1/14 | 1/11520 |
| Final load | 29966612609/80713945620 | 100364772184441/240768056981760 |
| Final slack | 50747333011/80713945620 | 140403284797319/240768056981760 |

At the short receiver the four absent C4 directions are counted once,
and each changed direction has r=2, degree 28, K=W=259/131 and increment
1/28. This independently reproduces the draft's named full-column value.

The selected long direction has **K=267/131 but W=288/131**, degree 384,
and r=22. The computation uses its actual W in the edge weight and the
restoration. Both complete long inverse directions are included; the
unchanged short baseline is exactly 2/9. This is an adversarially useful
check against silently substituting K for W.

The two complete ledger identities `1−H=S0+SK+SW` hold exactly. Full
per-direction records, actual cycles, matchings, changes and outputs are
retained in `two_circle_v2.stdout.json`. The execution exited zero with
empty stderr; source/helper/output hashes and command are in
`two_circle_v2.execution.json`.

No new graph-order sweep was performed. The named e=38 control does not
prove the e>=30 theorem by extrapolation; the proof is the analytical
geometry and positive polynomial above. The e=30 scalar boundary was
separately executed in `public_spec002.stdout.json`, including a case
where the long part exceeds its raw mass while the full column remains
below one.

## Other assertions in the draft

The domain's failure of the old empty-profile test follows from
A<=4/3 and `m−(2m−4)/(e−1)>=3−2/29>4/3`; it also fails the old minimum
length tests. The separate five-circle nonvacuity row in §7 has six core
vertices whose cross deficits to its three core matching pairs sum to
27; every root has an ordinary cyclic neighbor. Thus its stated
`D=12L−120` and `K=W=(9L−90)/(8L−2)` are consistent, and its T10 operation
is legal. This additional row is not needed to substitute for the
already approved first theorem's own occupied witness.

# Independent review: R54 long channels V1

Decision: **APPROVE the exact channel lemmas and the explicitly conditional
discussion.** No P0, P1, or P2 mathematical defect was found. The initial
hash-before-read receipt and untouched input are retained here. The input
SHA256 is `79febc172bcb35b8010dc41ad0ffe9219b85e54d0d04c992284bcd8eaa3ba477`.

## Universal argument reviewed

For an affected long row retaining a C4 with k>=2 core vertices, the pool's
at least four matching core vertices leave b<=8-k core vertices in Q. At
least e-1-3b cyclic roots have ordinary center and ordinary neighbors. All
4m outputs per such root are legal and nonpool. Against at most 4mb lost
pool edges, this gives the per-edge cap alpha_k times its complete normalized
old weight, where alpha_k=(8-k)/(e-1-3(8-k)). The bound concerns affected rows;
unchanged inverse rows retain their entire original baseline without needing
this support-derived root count.

Every actual ordinary-root long inverse has only 12-k core vertices outside
its retained C4. Missing matching/Q incidences are core-to-core, so r is at
most floor((12-k)^2/4), namely 25,20,16 for k=2,3,4. With the original gate,
complete W>=K>=6(3e-28)/(7e-4). For all real e>=28,

    kappa_2 - (1+6/(e-19))
      = ((e-28)(11e-107)+144)/((7e-4)(e-19)) > 0.

Therefore every long direction, including each unchanged direction, fits
its own raw weight after its full increment. This is one normalization
saving, not a new budget per changed source.

For k=3 the complete long baseline is at most e/[2(3e-23)], and all long
increments total at most 5/(e-16) times that actual baseline. Thus their
joint bound is e(e-11)/[2(e-16)(3e-23)]. The draft's 49/72 short cap remains
explicitly conditional: at e=28 it would exceed one by 25/4392, while at
e>=30 it gives a positive margin. It is not an asserted e>=28 full-column
theorem. The later approved mixed short bound 2/3 supersedes that conditional
example in the union and public specification.

## Independent actual receiving columns

The reviewer wrote `independent_long_check.py` from the actual graph and the
reviewer's separately written literal I-operation and pool-recovery engine.
It imports no drafter checker or stored drafter output. Source SHA256:
`a7a71e59173dc08a65d2ddcf7a25bb2a1b7022d04ee4ecd3a87263f6e4c009f8`.

At e=28, both independently named receivers retain all 64 formal inverse
directions and the complete old H. All 56 long directions are legal and
originally qualified. Every arriving source has all of its actual pools
reconstructed, with complete H, h, rho, and W, before its loss is combined.

| Retained C4 | Named affected source K,W | Actual row loss | Actual column long increment | Complete long baseline plus increment |
|---|---|---|---|---|
| Two core vertices | 63/32, 137/64 | 2/137 | 1/5343 | 496152519/2437391660 |
| Three core vertices | 33/16, 141/64 | 2/141 | 1/6345 | 923896027/4654159020 |

Each final long edge is independently checked against its raw weight.
The complete unchanged short contribution remains in each H; it is not
silently dropped from a receiving-column statement.

Execution 002 passed, with stdout SHA256
`2e8eb6f5201c5a854696aed441aaf135c14d62c62478982a597aa243c0698414`
and empty stderr. Execution 001 is retained as a failed reviewer attempt:
the first checker wrongly applied the affected-row good-root lower bound
to unchanged long inverse rows. Its scope was corrected; the graph,
scientific source formulas, and target results were not changed to fit an
expected value. This was a checker error, not a draft defect.

This review is analytic plus exact named finite execution. It is not an
unbounded claim from sampled e values, and it makes no Lean execution claim.

# R62 checkpoint: an actual ordinary {C4,C14} witness

Date: 2026-12-05 (UTC+8). This is a small, exact checkpoint, not a seal of R62 and not a proof of the arbitrary-n conjecture.

## Fixed target

For every n >= 1 and every simple undirected graph G with symmetric 0/1 weights,
`per(I+Adj(G)) >= H(G)`, where H sums directed Hamilton vertex permutations, counts reversals separately, imposes no closing-edge condition, and F is the complement graph. The main conjecture remains OPEN.

## Literal witness on the unchanged R50+x 12-core

Take core order
`Q_core=(0,8,3,x,7,2,10)`, with x=11, and gaps
`(0,1,1,1,1,1,1)`. Thus Q has length 13, with six ordinary vertices, and its only zero-gap core adjacency is 0--8, which is an actual F-edge.

Take
`M={{4,9},{5,6},{1,p0}}`,
where p0 is ordinary. The Q core and the core endpoints of M partition all twelve core vertices exactly once:
`{0,2,3,7,8,10,11} union {4,9,5,6,1} = {0,...,11}`.
The residual even profile is an actual ordinary C4 together with an actual ordinary C14. Retain the four satellite C5s. The complete vertex count is n=57: 12 core + 20 satellite + 25 ordinary vertices (six in Q, one in M, and eighteen in C4 union C14). The earlier n=43 figure is arithmetically incompatible with this full profile and is withdrawn. The row count remains r=23.

The three ordinary Q attachments used as exits are exactly:
- `7-p0-1-2`;
- `2-1-p0-10`;
- `10-p0-1-0`.

Each has two directed orientations, hence six directed physical exits. The I-splice `a-z-b -> a-u-v-b` does not require the old pair a,b itself to be an F-edge when the gap has length one. The genuine zero-gap legality check remains in force for 0--8.

## Exact row arithmetic

Directly from the 21-edge core F graph and the literal Q/M:
`J=7`, `D_I=78`, and
[
K=\frac{3(3\cdot13-23)}{47}=\frac{48}{47},\qquad
W=\frac{78}{4\cdot13}\frac{39}{47}=\frac{117}{94}.
]
Thus the original K >= 1 gate and complete W >= 1 normalization both hold. With `beta=3/188`,
[
f=\frac{\beta}{W}=\frac1{78}.
]

For the selected root 10, the unique deletion matching is `D={{4,9},{5,6}}`, and the borrowed pair is `B={1,p0}`. Recompute root incidences from the actual F graph: d_D=2 and d_B=1. Both borrowed-pair attachment patterns and both source orientations are legal, giving four pool outputs. The selected allocation has h=1.

The original allocation splits the pool demand equally between its two source directions, 1/2+1/2, so the aggregate h=1. For one directed old row of weight f=1/78, the four actual pool targets each have positive old occupation; hence H_pool>0 and rho_pool=1 at each. The row therefore loses 4f=2/39. Distributing this one-row loss equally over the six distinct exits gives 1/117 per exit, exactly 2f/3. The reversed old Q is a separate row and is accounted for separately. This is an actual positive-loss calculation for this witness, not a global optimum or a bound for all row classes.

## Conditional scalar ledger, not yet a theorem

For the e=14 ordinary receiver ledger, retain the R52 short/long split and all originally K-qualified directions with complete W. The scalar values are
[
C\le\frac29,\qquad L\le\frac{21}{47},\qquad \beta=\frac3{188}.
]
If, and only if, all six specified row classes have a valid alpha <= 2/3 bound, every exit is injected into a distinct actual physical receiving slot, the R21 same-C14 borrow/old-direction uniqueness is established, and R52's short-slot spend is included in the same complete-column ledger, then
[
C+(1+\alpha)L\le\frac29+\frac53\frac{21}{47}
=\frac{409}{423}<1.
]
The conditional margin is 14/423. This statement is not established yet.

The earlier c=5,m=3 and c=6,m=3 four-exit witnesses remain local regression cases only: each misses a core vertex from Q union M. They do not certify the present all-core-covering {C4,C14} construction. The old eight-exit witness must be counted under the full original rule: its two extra paths 4-5-x-10 and 4-7-9-10 contribute four additional directed exits. No clipped numerator or denominator is substituted.

## First remaining obligations

1. Correct and execute the fixed-core checker: set operations must use sets; recompute root degrees from F adjacency; keep C5 and C7 tables separate; enumerate actual legal pool modes and never silently suppress a positive-loss pool.
2. Verify exactly the six prescribed classes, without enlarging the enumeration:
   - m=3: c=6 all-core, c=7 mixed, c=8 ordinary;
   - m=4: c=4 all-core, c=5 mixed, c=6 ordinary.
3. In the I exit enumerator, remove the spurious requirement that a length-one old gap's endpoints form an F-edge; retain the actual zero-gap Q edge check.
4. Prove injectivity into physical receiving slots across distinct old rows; close R21 same-C14 borrow/old-direction uniqueness and reconcile R52 short-slot expenditure in one complete shared-column ledger.
5. Run the corrected checker under `python3 -I`, commit its deterministic JSON, and require same-SHA CI byte comparison. Independently inspect same-SHA Lean/axiom jobs and artifacts; no skipped or historical job is a green result.

No Lean proof, global six-class bound, physical-slot injection, or arbitrary-n theorem is claimed at this checkpoint. No R63 is started.
# ROUND41 author diagnostics: all-mixed endpoint and a ports-only ancestor

This is a finite author transcription check on ONE graph, q=36, n=279.
It is not the unbounded proof, not scale enumeration, not independent
review, and not a Lean/Lake/CI result. Operation/canonical-cycle helpers
are adapted from the ROUND40 author diagnostic. The new code independently
constructs all actual inverse slots of the recorded columns, applies the
ORIGINAL K gate with a separate positive part in each odd channel, and
computes COMPLETE W over all roots/pairs/patterns/directions. It never
treats a formal reversible slot as qualified without its actual K.

The analytic endpoint is in MIXED_DOMAIN.md. The diagnostic uses the
stronger global theorem's nonport/ports-only root rule, whose derivations
are in the other ROUND41 author reports, rather than the alternative
occupied-donor port-root rule preserved in MIXED_DOMAIN §§3–4.

## 1. All seven cycles genuinely mix nonports

Number U by 0,...,6; B_i is the consecutive q-vertex block starting at
7+iq. Its first vertex is y_i, the next seven are its original ports.
Let a_i be its next ordinary nonport (block offset eight). Transfer a_i
to support S_(i-1), cyclically. The named actual tour on S_i is

    (y_i, port_1, port_2, local_nonports_except_a_i,
     port_3, a_(i+1), port_4, port_5, port_6, port_7).

Foreign a_(i+1) is actually bracketed by ports. Every one of these seven
supports has nonports from two original blocks, so none is an original
pure B_i support. All edges are checked against the actual F adjacency.

At every one of the seven U pool roots:

- 480 structurally usable directed inverse slots;
- 452 original-K-qualified directions;
- complete normalized load

    H = 1508996890746589073 / 1728930710436209280.

The whole group's actual direct residual is

    7(1-H) = 219933819689620207 / 246990101490887040 < 2.

The symbolic proof in MIXED_DOMAIN gives the all-tour bound
H_v >= (14q-52)/[16(q-1)] > 5/7 for every even q>=36.
The seven equal numerical H values above are properties of this named
symmetric tour; the unbounded proof does not require them to be equal.

## 2. A real same-root obstruction and complete competing repair column

In S_0, borrow the first two ports p=(8,9), restore root v=0, and choose
the lexicographically smaller old direction. Its old C35 ends next to
the retained mark y_0=7. Direct actual operation counts are

    r_C=10, D_C=520, K=W=65/63.

The four satellites have K=0 and degree zero. There are exactly FOUR
legal same-root outputs, and all four are genuine U pools. Thus this
old row really has no same-root outside exit. No K=W=1 claim is made.

The full theorem chooses nonport root y_0=7 and four actual different-root
outputs using the two U pairs containing the two neighbors of v. The
least actual repair column has the following full inverse inventory:

| Actual channel | Usable directions | Qualified directions | Complete baseline |
| --- | ---: | ---: | ---: |
| Modified C36 | 60 | 4 | 517/66820 |
| First retained mixed C36 | 10 | 8 | 35811/2397059 |
| Next two mixed C36s, each | 8 | 6 | 3/268 |
| Last three mixed C36s, each | 8 | 6 | 403/36046 |

All SEVEN channels have positive actual qualified flow. All six retained
cycles are genuinely mixed, so this column has no original-block-pure
donor circle. There are two actual increased directions (the analytic
full-global bound allows four). For each marked actual row, the code
finds all its actual pool outputs, reads their COMPLETE old load, and
computes each minimum proportional withdrawal. The total row loss is
formed once and divided among the four selected exits.

The complete baseline, simultaneous increment and final load are

    baseline = 12590327003 / 160171482380,
    increment = 274046383292153873 / 392339191594113158980,
    final = 9583794487914106676548065759 /
            120849134448846038375560016870 < 1.

Unchanged ancestors in every channel are included. Actual source, cycle,
matching and pool identities, every marked row's withdrawals, and all
channel qualification/degree histograms are retained in MIXED_results.json.

## 3. An original-qualified ports-only consumed circle on the same F

Use a C12 on all seven ports of B_0 and the first five ports of B_1.
Cover the remaining B_0/B_1 vertices by a C60: the two local nonport
runs are connected through the two unused B_1 ports. Retain the other
five original C36 tours. These are actual disjoint cycles covering the
entire core, with seven even cycles in total.

At pool root 0, invert the C12 through p=(8,9). The old consumed C11
contains v and ten ports, no nonport. Exact values are

    Phi = 16470/4543,
    r_C=4, D_C=160,
    K=W=1652/1647 > 1.

The original K gate is therefore genuinely met. The particular pool
column load is 397538363/498646260; this one-column value is not claimed
to prove a whole-group direct failure for this second cover.

The unique type-0 pair of D_0 is {3,4}. Releasing root 0 and borrowing
that pair gives four legal outside outputs. In the chosen one, the
actual modified C12 root word has exactly two adjacent zeros and four
invalid borrowed blocks (the proof only needs three). The full inventory
has:

- modified C12: 16 usable directions, 2 qualified, baseline 1/80;
- retained C60: 116 usable directions but ZERO qualified, kept excluded
  only after applying original K to every actual inverse;
- each of five retained C36s: 68 usable and 68 qualified directions.

The exact complete column values are

    baseline = 58742619107 / 91341330480,
    increment = 41362463 / 31803069040,
    final = 11699835459079336997 / 18155841496630602120 < 1.

There are exactly two actual marked directions. The full global rule's
ports-only and nonport-root outputs have disjoint singleton-root classes,
so no omitted increment from the first class is hidden here.

## 4. Execution and limits

MIXED_execution.json records a real execution with exit code zero and
empty stderr, at 2026-12-03T23:00:45.964629+00:00. The run evaluated
7102 distinct complete actual old-row profiles; these are generated by
the named pool/repair columns and their four-output withdrawals, not a
graph-size sweep. The script and output hashes are recorded below.

- MIXED_diagnostic.py:
  9190e19f6b5ca9b0b37f23458189892651440d9d38e08f3ef4d3dfb03c82b898
- MIXED_results.json:
  0d12aa21d4b48e210d677fcd2d54521eefc6126bb682488b5747c8f4b7bce8a7

All numerical fractions are exact Fraction arithmetic. The analytic
all-q/all-cover proof is separate. No claim of a real deficient u=1 cut
or a proof of the main permanent inequality is made.

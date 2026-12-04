# R50 public formalization specification — draft for independent review

## Scope and roles

This is a finite algebraic interface, not a graph theorem. Root drafts it;
an independent reviewer must approve its exact bytes before implementation.
The implementer receives only the approved specification and the public
R45/R46 definitions. A fresh verifier compiles the implementation and writes
its own typed wrappers against this public specification.

No graph geometry, original K admission, complete W, legal exit existence,
R25 selector, missing-slot cardinality, or main permanent inequality is
silently supplied by this interface. Those facts remain separate obligations.
The old R44--R49 source bytes must not change.

## 1. Exact proportional withdrawal

In namespace `Narayanan50CoupledRestoration`, define for real H,h

    withdrawalFraction H h =
      if H = 0 then 0 else max 0 (H + h - 1) / H.

The public theorem `withdrawal_fraction_contract` assumes only
`0 <= H`, `H <= 1`, `0 <= h`, `h <= 1`, and concludes all of:

1. `0 <= withdrawalFraction H h`;
2. `withdrawalFraction H h <= h`;
3. `H * withdrawalFraction H h = max 0 (H + h - 1)`;
4. `0 <= H * (1 - withdrawalFraction H h) + h`;
5. `H * (1 - withdrawalFraction H h) + h <= 1`.

The H=0 boundary must be proved, not omitted. H is the complete old physical
column load; its graph interpretation is not part of the formal theorem.

## 2. One actual finite row, one loss sum

For any type T with DecidableEq, define:

    totalLoss (P : Finset T) (f rho : T -> R) = sum t in P, rho t * f t
    uniformIncrement P A f rho = totalLoss P f rho / (A.card : R)
    updatedRow P A f rho t = f t
      - (if t in P then rho t * f t else 0)
      + (if t in A then uniformIncrement P A f rho else 0).

For `[Fintype T]`, theorem `finite_combined_row_restoration` assumes:

- P,A are finite SETS of actual target identities, `Disjoint P A`;
- `0 < A.card`;
- `forall t, 0 <= f t`;
- for t in P, `0 <= rho t` and `rho t <= 1`.

It concludes all of:

- the increment is nonnegative;
- `totalLoss P f rho = (A.card : R) * uniformIncrement P A f rho`;
- on P, the updated row equals `(1-rho t)*f t`;
- on A, it equals `f t + uniformIncrement P A f rho`;
- outside P union A, it equals f;
- all its entries are nonnegative;
- its COMPLETE sum over T equals the complete sum of f.

There is no uniform-weight assumption, no equal-cardinality assumption and
no final-conservation premise. The loss sum uses the physical edge set P,
so overlapping type labels cannot multiply an edge. This theorem permits
arbitrary overlaps in a descriptive family as long as P is their actual union;
it does not construct that union from a multiset of labels.

## 3. Two disjoint pools with one common exit set

Use the exact definitions above, with `P = P1 union P2`. The public theorem
`two_pool_increment_bound` has no ambient Fintype requirement. It assumes:

- P1,P2,A are Finsets of T;
- `Disjoint P1 P2`, `Disjoint (P1 union P2) A`;
- `P1.card = A.card`, `P2.card = A.card`, `0 < A.card`;
- reals c,a,b satisfy `0 <= c`, `0 <= a`, `a <= 1`, `0 <= b`, `b <= 1`;
- f t=c for t in `P1 union P2`;
- on P1, `0 <= rho t` and `rho t <= a`;
- on P2, `0 <= rho t` and `rho t <= b`.

It concludes

    0 <= uniformIncrement (P1 union P2) A f rho
    uniformIncrement (P1 union P2) A f rho <= (a+b)*c.

The proof must sum each actual pool once, derive the combined bound from
the two pointwise coefficient bounds, and divide by the one actual A.card.
It may not assume the combined-loss inequality as an input.

## 4. Exact R50 coefficient corollary

The public theorem `four_exit_three_halves_bound` specializes the preceding
theorem to `P1.card=P2.card=A.card=4`, caps `1` and `1/2`. Its assumptions
are the explicit three pairwise disjointness requirements from section 3,
`0 <= c`, `f=c` on the union, and the explicit two coefficient ranges.
It concludes nonnegative increment and increment at most `3*c/2`.
This corollary does not assert that a graph column has exactly two inverses;
the analytical inverse reconstruction must supply that separate fact.

## Execution requirements

- New module: `Narayanan50CoupledRestoration.lean`, pinned Lean 4.36.0.
- Print exact definitions, all four public theorem types and their axioms.
- No `sorry`, `admit`, new axioms, opaque assumptions, or graph-capacity
  premise equivalent to the desired conclusion.
- Finite real sums and standard mathlib facts may be used. Public theorem
  names and mathematical hypotheses must match this specification exactly;
  redundant explicitly stated disjointness/range hypotheses may be unused.
- Preserve failed attempts as failed. An implementation build is not an
  independent verification, and a local successful build is not remote CI.

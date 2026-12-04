# R50 coupled-row public specification: independent review

**Verdict: APPROVED at exact SHA256
`01bbea0e14e08aaf8bcd3622b7b825fd7b726287c1ef4a99fd801f15a15208f6`.**

Reviewer: `/root/issues_audit`, 2026-12-04.
Reviewed file: `audit/narayanan01/round50/coupled_row_public_spec.md`.
The hash was checked before reading; its bytes were not edited.
The reviewer read the full adversarial-spec-verification skill, stayed in
the reviewer seat, wrote no implementation or replacement specification,
and did not inspect an implementation. This review approves a finite
algebraic contract, not an R50 graph theorem.

## Severity

- **P0: none.** No public mathematical claim in this specification was
  found false under its stated hypotheses.
- **P1: none.** No reliable bypass of the stated finite algebraic claims
  was found; no required premise is hidden in an implementation choice.
- **P2: scoped limitation.** An arbitrary Lean type T does not itself prove
  that the caller has used a faithful representation of physical target
  identities. The graph application must supply that identification,
  literal legal edges, original K qualification, complete W, actual pool H,
  disjointness/cardinalities and column budgets. The specification
  explicitly excludes those graph claims, so this is nonblocking.
- **P2: equivalent presentation.** Section 3 gives pool-pool disjointness
  and union-exit disjointness. Section 4 calls these the three pairwise
  disjointness requirements. These are mathematically equivalent to the
  three pairwise assertions for P1, P2, A; there is no missing condition.
  The independent verifier must check the public theorem's hypotheses
  explicitly, rather than trusting its name.

The approved public specification alone may be supplied to the fresh
implementer together with the named public R45/R46 definitions. This
review and its probes are reviewer material, not an implementer test pack.

## Mathematical audit

### 1. The proportional coefficient and H=0

Let \(E=\max(0,H+h-1)\). At \(H=0\), \(h\le1\) gives \(E=0\), so the
explicit zero coefficient satisfies the mass identity and the final load
is exactly h in [0,1].

For \(H>0\), the coefficient is \(E/H\ge0\). The inequality
\[
H+h-1\le Hh
\]
is equivalent to \((1-H)(1-h)\ge0\), available from the two stated upper
bounds. Because \(Hh\ge0\), this gives \(E\le Hh\), hence
\(0\le\rho\le h\le1\). The mass identity \(H\rho=E\) follows by the
nonzero denominator. If \(H+h\le1\), final load is \(H+h\). Otherwise
it is exactly 1. Thus both nonnegativity and capacity follow without
assuming the final-column conclusion.

The upper bounds on H and h are mathematically needed. The reviewer
ran the explicit mutations \(H=2,h=1/2\), giving \(\rho=3/4>h\), and
\(H=0,h=2\), giving removed mass 0 but excess 1.

### 2. One complete finite old row

The new definitions have one finite set P of target identities. Therefore
the loss sum counts each target once even if several descriptive labels
name it. This is a precise algebraic union contract; it intentionally
does not construct P from graph data.

Nonnegative f and \(\rho\in[0,1]\) on P make every loss nonnegative and
every surviving pool entry \((1-\rho)f\) nonnegative. Since A is nonempty,
its real cardinality is positive. Dividing the one loss sum by that
cardinality yields a nonnegative increment and the exact mass balance.
Disjointness gives all three pointwise cases. Summing over the finite
ambient type subtracts the one loss and adds \(|A|\) times the increment,
which are equal. Complete-row conservation is derived; it is not an
input. There is no hidden unit-row, uniform-weight, equal-cardinality or
outside-P coefficient premise.

The reviewer independently exercised arbitrary unequal pool/exit counts,
nonuniform f, zero f, zero coefficients, an empty P, and overlapping
descriptive labels whose actual union was used. The complete row sum
remained \(3289/630\) in the nonuniform control. Conversely, summing the
same physical pool under two labels restored a row sum of 2 from an old
row sum of 1; the approved set-based definition gives 1. An empty A
lost mass, overlapping P/A broke the stated pool pointwise equation,
and a coefficient exceeding 1 gave a negative pool weight. These
mutations confirm why the public hypotheses must remain explicit.

### 3. Heterogeneous coefficients on two actual disjoint pools

Disjoint P1 and P2 allow one loss over their union to be written as the
sum of the two losses. With f=c on the union and the two separate
pointwise bounds, these losses are bounded by
\[
|P_1|ac,\qquad |P_2|bc.
\]
Both cardinalities equal the one positive \(|A|\), so division gives
\[
0\le\Delta\le(a+b)c.
\]
The sum bound is derivable from pointwise bounds. It is not smuggled in
as a combined-loss or final-capacity hypothesis.

No ambient Fintype is needed for this finite sum. Pool/exit disjointness
is redundant for this numerical inequality alone, but preserving it as
an explicit premise is permitted and aligns its later use with the row
restoration theorem.

### 4. Four exits and the three-halves coefficient

The specialization has \(|P_1|=|P_2|=|A|=4\), \(a=1\), \(b=1/2\).
It yields \(\Delta\le3c/2\), with no second copy of A and no second copy
of the old row. For the saturated independent rational control
\(c=2/7\), the increment is exactly \(3/7=3c/2\). A heterogeneous
coefficient control gives \(37/112<3/7\).

This result does not count inverse old directions into a graph column.
In particular, multiplying this cap by two, using a four-slot resource,
or joining it with R49's U9/V9 analysis still requires analytical
reconstruction of all actual contributors and their common slot budget.

## Actual independent execution

The reviewer wrote and ran `spec_probe.py` against the frozen public
definitions, with exact Fraction arithmetic. It ran 16 named coefficient
boundary controls, four finite-row controls, two combined-pool controls,
and six hypothesis-deletion mutations. Actual tool execution exited 0
at 2026-12-04 09:39:38 UTC. Exact observed values are in
`spec_probe.stdout.json`; the execution receipt is
`spec_probe_execution.json`.

These probes are not a universal proof, a hidden holdout score, a graph
enumeration, a Lean implementation check or a CI run. The symbolic
arguments above establish mathematical provability of the four public
contracts. Fresh implementation verification must separately compile
the delivered exact module, write typed wrappers for all four statements,
inspect definitions and full axiom closures, and bind those observations
to its own actual source hash. No implementation success is asserted by
this approval.


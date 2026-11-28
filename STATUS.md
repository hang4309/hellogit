# Verification status — 29 November 2026 (UTC+8)

## Confirmed result

**The complete source statement of Conjecture 4.2 has a Lean-compiled proof,
including its three per-k clauses and all six attainment witnesses.**
The claim concerns formal correctness of the statement encoded in this repository.
Originality and publication priority remain unconfirmed.

- Tested commit: `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`
- Successful run: https://github.com/hang4309/hellogit/actions/runs/46170355328
- Job: `141057133228`
- Actual commands: `lake build Main` and `lake env lean Audit.lean`
- Lean: `4.36.0`; Mathlib: `v4.36.0`
- Main.lean SHA-256: `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7`

The independent importing file restates the original rational expression,
positive natural variables, arbitrary integer k, squared gcd denominator, and
per-k conclusions. Four final theorem axiom outputs contain only
`propext`, `Classical.choice`, and `Quot.sound`.
No `sorryAx` or added axiom is in those dependencies.

## Evidence and boundaries

- [Full formalization report](FORMALIZATION.md)
- [Exact scope and theorem map](LEAN_FORMALIZATION_SCOPE.md)
- [Independent audit](audit/full_statement/REVIEW.md)
- [Successful CI excerpt](audit/lean/CI_RUN_47_EXCERPT.log)
- [Fresh bounded priority audit](audit/priority/PRIORITY_REFRESH.md)
- [Chinese verification summary](VERIFICATION_SUMMARY_ZH.md)

The first two complete-proof attempts failed and are retained in the audit.
They are not verification evidence. The proof source was frozen after the
successful run; later documentation commits do not alter its checked bytes.
No merge, journal acceptance of this proof, human peer review, author endorsement,
or worldwide priority certification is implied.

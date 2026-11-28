# Audit status — updated 29 November 2026 (UTC+8)

## Initial written-proof review

The frozen English proof in the initial research archive was reviewed by an AI
agent that did not draft it. A separate fresh verification stage replayed the
exact arithmetic checkers and inspected the statement, descent, primitive
divisibility argument, residue cases, and all six witnesses.
Those original reports remain in the companion research archive. The complete
new formalization review and executable evidence are included below.

## Complete Lean verification

The later formalization now has actual successful kernel-checked evidence:
- Commit: `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`.
- Run: https://github.com/hang4309/hellogit/actions/runs/46170355328
- Main.lean SHA-256: `97c41d8e7796901625fdc3861a4ef481d466f51ad61a018db3839b51938bc6f7`.
- `lake build Main` and `lake env lean Audit.lean` both passed.
- The source's original rational equation, positive variables, arbitrary integer k,
  squared gcd statistic, three additional per-k clauses, and six witnesses are included.
- The final axiom dependencies are only `propext, Classical.choice, Quot.sound`.

An independent AI reviewer checked hashes before reading, compared the final
statements with the primary source, ran an exact search over 6,250,000 ordered
pairs (supplementary evidence only), checked the six witnesses, tested the axiom
gate, and independently retrieved the actual successful CI logs. A fresh
context-free statement review was also used.
See [the final independent report](../../audit/full_statement/REVIEW.md),
[CI excerpt](../../audit/lean/CI_RUN_47_EXCERPT.log), and
[full verification report](../../FORMALIZATION.md).

The previous complete-proof attempts failed and are retained in the report.
Their error-recovery outputs are not counted as proofs. The original scratch
environment still did not execute Lean locally; the execution evidence is from
the pinned CI environment.

## Remaining scope limits

These are AI reviews and machine checking, not human peer review.
Novelty and global priority remain unconfirmed; see
[the refreshed audit](../../audit/priority/PRIORITY_REFRESH.md).
The source authors' journal status concerns their original paper, not this proof.

# R52 implementation evidence

The implementation is `Narayanan52MixedProfiles.lean` at repository root.
Its 11 definitions and 12 theorem statements were written from the approved
public contract alone. The implementer did not read the independent frozen
contract, issue review, or rejected drafts.

`compile_attempt.py` retains every actual Lean invocation in a numbered attempt
folder, including the full source snapshot, exact shell command and LEAN_PATH,
stdout, stderr, source SHA-256, timestamps, and exit code. Project objects come
only from fresh R50/R51/R52 compiles in this evidence directory; other LEAN_PATH
entries are the specified dependency-only package caches.

Attempts 001 and 002 compile unchanged R50 and R51 successfully. Attempt 003
is the preserved failed initial R52 compile (two proof API mismatches).
Attempt 004 compiles the final R52 source successfully. Attempt 005 successfully
prints every implementation declaration type and its transitive axiom closure.
All 23 closures use only `propext`, `Classical.choice`, and `Quot.sound`.

The finite proofs retain arbitrary index types, nonnegative and heterogeneous
weights, empty selected sets, and one shared missing-slot set. The parameter
proofs quantify over the entire stated unbounded real intervals. No theorem
assumes a final-load bound or substitutes a finite collection of numerical
checks. Exact threshold values form their own separate theorem.

`delivery_receipt.json` provides the hashes, compile outcomes, and complete
23-declaration axiom summary. Independent contract matching and production
integration are separate roles. The main conjecture remains OPEN.

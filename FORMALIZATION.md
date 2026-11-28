# Formal verification boundary

No Lean4 or Lake executable was available in the research runtime when this archive was prepared (checked 2026-11-29). The execution container also could not resolve external hosts, so Lean/Mathlib could not be installed there. No Lean code was compiled and no `#print axioms` output exists. No placeholder `Main.lean` is supplied.

The theorem is a plausible formalization target: positive naturals, an integer-valued rational equation, gcd normalization, Euclid's lemma, and finite residue cases. A faithful statement must retain positivity, integrality of k, the +2 numerator, the squared gcd denominator, the exact conditional value sets, and all attainment examples.

Python integer/rational arithmetic and symbolic checks are useful supporting evidence, but are not proof-assistant kernel checks. This repository therefore classifies the argument as an **unverified proof candidate**, not a formally verified resolution.

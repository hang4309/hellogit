# Research checkpoint — 2026-11-29

## Verified Lean baseline

The current research branch has a successful pinned Lean 4.36.0 + Mathlib v4.36.0 build.

### Run 14
- https://github.com/hang4309/hellogit/actions/runs/46166279886
- Core normalized divisibility lemma and finite filters compiled.

### Run 22
- https://github.com/hang4309/hellogit/actions/runs/46168967062
- k=3 and k=4 normalized residue/classification theorems compiled.

### Run 30
- https://github.com/hang4309/hellogit/actions/runs/46169459506
- k=6 normalized residue/classification theorem compiled.

### Run 31
- https://github.com/hang4309/hellogit/actions/runs/46169825431
- Clean build and automated axiom audit succeeded.
- Audit checked 40 declarations in Main.
- Allowed axioms: propext, Classical.choice, Quot.sound.
- No sorryAx, admit, or custom axiom.

## Mathematical status

Under the normalized hypotheses
- gcd(x,y)=1;
- g*T=2(x+y);
- T+(x+y)^2=(k+2)*x*y;

Lean now proves:
- k=3 -> T ∈ {1,5};
- k=4 -> T ∈ {2,3};
- k=6 -> T ∈ {4,8}.

This is a formally verified normalized classification, not yet a Lean proof of the original conjecture.

## Next proof obligations

1. Prove equivalence of the original rational equation and the cleared-denominator integer equation.
2. Define g=gcd(a,b), x=a/g, y=b/g, and T=2(a+b)/g^2; prove gcd(x,y)=1.
3. Derive g*T=2(x+y) and T+(x+y)^2=(k+2)xy from the original equation.
4. Compose the three normalized cases into the exact original theorem.
5. Formalize or explicitly cite the source's Vieta descent establishing k ∈ {3,4,6}.
6. Add the six attainment witnesses to the final theorem.
7. Re-run the clean build and automated axiom audit.
8. Obtain human number-theorist review and broader priority search.

## Kill criteria

- Any counterexample to the exact source statement kills the claimed proof.
- Any mismatch between the Lean statement and source quantifiers/definitions downgrades the result.
- Any sorryAx, custom axiom, or unverified external trust boundary blocks certification.
- A passing normalized theorem must never be described as a full conjecture proof.

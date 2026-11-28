# Complete formal verification report

## Result and immutable evidence

Conjecture 4.2 of Miller–Nikolakopoulos–Srinivasan,
[arXiv:2605.19083v2](https://arxiv.org/html/2605.19083v2), is formalized in
[Main.lean](Main.lean), with an independent import-time statement check in
[Audit.lean](Audit.lean).

The exact tested commit is `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`.
[GitHub Actions run 46170355328](https://github.com/hang4309/hellogit/actions/runs/46170355328)
completed successfully. Job `141057133228` ran the normal build, the explicit
`lake build Main` target, and `lake env lean Audit.lean`.
The final axiom gate also succeeded. Its output is retained in
[a dated excerpt](audit/lean/CI_RUN_47_EXCERPT.log).
The audited source and dependency hashes are in
[SHA256SUMS.txt](audit/lean/SHA256SUMS.txt).

## Exact mathematical statement

Let a,b be positive natural numbers and k an arbitrary integer. Division is in
the rational numbers. If

```text
(a+2)/b + (b+2)/a = k,
```

then

```text
T = 2(a+b)/gcd(a,b)^2 belongs to {1,2,3,4,5,8}.
```

The source's additional clauses are also proved: k=3 gives T in {1,5};
k=4 gives T in {2,3}; and k=6 gives T in {4,8}.
The coefficient classification k in {3,4,6} is derived from the original
equation by Vieta descent. No normalized equations, parity conditions, or
coefficient classification are assumed in a final theorem.

The six values are attained by the checked triples (a,b,k):
(4,4,3), (2,2,4), (2,4,4), (1,1,6), (4,6,3), (1,3,6).
They give T=1,2,3,4,5,8 respectively.

## How the proof is connected

1. Clear the two positive rational denominators.
2. Write g=gcd(a,b), x=a/g, y=b/g. Derive coprimality, a=gx, b=gy,
   and a positive natural T with gT=2(x+y).
3. Prove T+(x+y)^2=(k+2)xy and identify (T:Q) with exactly 2(a+b)/g^2.
   The natural subtraction used to define T is justified by an explicit bound.
4. Prove T divides 2(k+2), using coprimality of x+y with xy.
5. Prove k in {3,4,6} by strong induction on a+b. For a<b, the second
   Vieta root c is positive and strictly smaller than b. This makes a+c<a+b;
   ordering can be reconsidered at each induction step.
6. Derive the parity/modular conditions and the three possible T-pairs.
   The k=6 residue table uses ordinary kernel-checked `decide` over
   ZMod 16. The mapping from arbitrary natural x,y into that finite ring
   is explicitly proved; no finite search is used as an infinite-range proof.
7. Compose the original-variable theorems, the source's three additional
   clauses, and an exact-range theorem with six witnesses.

## Final declarations

| Declaration | Statement proved |
| --- | --- |
| `miller_conjecture_4_2` | The global six-value necessity statement. |
| `miller_original_cases` | The three k-specific cases for the original variables. |
| `miller_conjecture_4_2_complete` | Global necessity and all three source 'Moreover' clauses. |
| `miller_six_values_attained` | Explicit positive witnesses for every listed value. |
| `miller_exact_range` | The values obtainable from original solutions are exactly the six-value set. |

Audit.lean imports Main and restates the original raw rational expressions.
Its examples do not take normalization, coprimality, parity, or the
classification of k as extra hypotheses.

## Axiom and trust audit

The four final declarations printed by Audit.lean each depend on exactly:

```text
[propext, Classical.choice, Quot.sound]
```

These are standard Lean/Mathlib foundations. No `sorryAx`, custom axiom,
`native_decide` oracle, or external arithmetic certificate checker is used.
The source contains no `sorry` or `admit`. The finite computation proof
uses ordinary `decide`, which produces a proof checked by the kernel.

The workflow's Python gate requires an exact-name axiom line for each final
declaration and rejects any dependency outside the three-name allowlist.
A failed build cannot reach that gate. Independent review additionally checked
the statement against the paper and tested the gate's failure behavior.

Three non-fatal source linter warnings remain in the frozen successful source:
a simplification could use `simp` rather than `simpa`, and two hypotheses
are not explicitly referenced. They do not bypass a proof obligation.
No optional external kernel checker, journal review, or human referee check
is claimed.

## Fixed environment and reproduction

- Lean toolchain: `leanprover/lean4:v4.36.0`.
- Mathlib tag: `v4.36.0`.
- Mathlib exact revision: `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- All package revisions are locked in lake-manifest.json.

With Git and elan installed:

```bash
git clone https://github.com/hang4309/hellogit.git
cd hellogit
git checkout 45d4267cf037dbed18a3b62f72c5bdcc9b6f708f
lake exe cache get
lake build Main
lake env lean Audit.lean
```

Use the checked-in manifest; do not update dependencies during reproduction.
The observed successful run used GitHub's hosted Linux runner.
No local Lean execution in the original scratch environment is claimed.

## Preserved failed attempts

| Run | Commit | Observed outcome |
| --- | --- | --- |
| 33 | `27efac8b77788e2d11f97e90be6931459aa9d818` | Failed: a positivity tactic and private-import visibility. |
| 41 | `ece2f0fb33f2a6cfd7ab2216ac119888d44c0b74` | Failed: an unavailable lemma name and an unnecessary opaque gcd unfolding. |
| 47 | `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f` | Passed: complete build, exact import statements, final axiom gate. |

Error-recovery axiom output in failed compilations is not accepted as proof.
The successful source is frozen; subsequent documentation-only commits cite
the exact tested commit and preserve the source hash.

## What this establishes

The theorem statements have actual Lean kernel-checked proofs in the specified
environment. Separate AI reviewers checked source alignment and independently
inspected the exact-commit CI evidence. This is not human peer review and does
not establish that the result or method is original. See the
[bounded priority report](audit/priority/PRIORITY_REFRESH.md).

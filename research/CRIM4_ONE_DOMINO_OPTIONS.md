# CRIM Conjecture 4: one-domino reduction and exact option families

**Status:** exact move decomposition; finite child-family patterns; no infinite proof yet.
**Source:** Bašić–Gottlieb–Krnc, arXiv:2606.16828v1, Conjecture 4.

## 1. Reduction from staircases

Let `S_n=[n,n-1,...,1]`. A row deletion at top-to-bottom index `i` gives:
- `S_(n-1)` when `i=1`;
- `P(a,b)=(1^a,2,1^b)=S_a ⋄ [2] ⋄ S_b` when `2<=i<=n`, where `a=n-i`, `b=i-2`, and `a+b=n-2`.

One-column-deletion followers are conjugate to row-deletion followers, and conjugation preserves Grundy value. Thus the follower values of `S_n` are the value of `S_(n-1)` together with the values of `P(a,b)` for all `a+b=n-2`.

For odd `n`, the central decrement `2 -> 1` in `P(a,b)` gives the all-ones composition of length `a+b+1=n-1`, which is the even staircase `S_(n-1)`. The source proves even staircases are P-positions, so this supplies a follower of SG 0.

Consequently, the staircase conjecture follows from the odd-sum family formula:
- `G(P(a,b))=3` when `a+b=1` or `3`;
- for odd `a+b>=5`, `G(P(a,b))=3` if `a>b`, and `G(P(a,b))=1` if `a<b`.

For `n=3,5`, the staircase follower set is `{0,3}`, giving mex 1. For odd `n>=7`, both orientations `a>b` and `a<b` occur, giving `{0,1,3}` and mex 2. Even staircases already have SG 0 by the source theorem.

This is a reduction target, not a proof of the family formula.

## 2. Complete option taxonomy for P(a,b)

Use the increment-sequence representation. Legal moves are:
- decrement one positive increment;
- merge two adjacent increments by replacing them with their sum;
- delete the last increment.

For `P(a,b)=(1^a,2,1^b)`, all options are:

### Decrement options

1. Decrement the first left `1` (if `a>=1`): after trimming the leading zero, this is `P(a-1,b)`.
2. Decrement an internal left `1` at position `j`, `2<=j<=a`: `(1^(j-1),0,1^(a-j),2,1^b)`.
3. Decrement the central `2`: `(1^(a+b+1))`, the staircase `S_(a+b+1)`.
4. Decrement a right `1` at position `t`, `1<=t<=b`: `(1^a,2,1^(t-1),0,1^(b-t))`.

### Merge options

1. Merge two adjacent left `1`s at `j,j+1`, `1<=j<a`: `(1^(j-1),2,1^(a-j-1),2,1^b)`.
2. Merge the last left `1` with the central `2` (if `a>=1`): `(1^(a-1),3,1^b)`.
3. Merge the central `2` with the first right `1` (if `b>=1`): `(1^a,3,1^(b-1))`.
4. Merge two adjacent right `1`s at `t,t+1`, `1<=t<b`: `(1^a,2,1^(t-1),2,1^(b-t-1))`.

### Top-row deletion

- If `b>=1`, deleting the last increment gives `P(a,b-1)`.
- If `b=0`, it deletes the central `2` and gives `(1^a)`, the staircase `S_a` (empty when `a=0`).

This list is exhaustive because it enumerates every positive-increment decrement, every adjacent-pair merge, and the one last-increment deletion.

## 3. Exact mex obligations

For SG 1, the option set must contain 0 and omit 1.
For SG 3, the option set must contain 0, 1 and 2 and omit 3.

The finite verifier checks these option masks directly for every tested one-domino position, not just the resulting Grundy value.

## 4. Four child-family induction target

The options of `P(a,b)` reduce to four parameterized families. Define:
- `Z_L(u,v,w)=(1^u,0,1^v,2,1^w)`, with `u>=1`;
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`, with `u>=0`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`;
- `T(a,b)=(1^a,3,1^b)`.

The parameter totals count the number of `1`-increments, not the sum of all increments.

### Candidate family formulas

For even `m>=6`:
1. `G(Z_L(u,v,w))=2` when the middle gap `v` is even, and `0` when `v` is odd, for `u+v+w=m`.
2. `G(Z_R(u,v,w))=0` when `v` is even, and `2` when `v` is odd, for `u+v+w=m`.
3. `G(T(a,b))=2` for `a+b=m`.
4. For even-sum `P(a,b)` with `a+b=m`, `G(P(a,b))=1` if `a>b`, `=3` if `a<b`, and on the diagonal it is 5 at `m=6` and 4 for even `m>=8`.

For odd `m>=5`, the two-domino formula appears to be `G(D(a,b,c))=2` when the middle gap `b` is even and `0` when `b` is odd, for `a+b+c=m`.

These are finite-data conjectures, not theorems.

### Why these formulas would prove the odd one-domino formula

Let `P(a,b)` have odd `a+b>=7`.
- Decrementing the central `2` gives the even staircase `S_(a+b+1)`, hence SG 0.
- Every internal decrement of a `1` gives a `Z_L` or `Z_R` child, whose SG is 0 or 2.
- Every merge of two adjacent `1`s gives a `D` child, whose SG is 0 or 2.
- Every merge of the central `2` with an adjacent `1` gives a `T` child, whose SG is 2.
- The remaining end moves give even-sum one-domino positions `P(a-1,b)` and `P(a,b-1)` when those moves exist.

If `a<b`, every existing even-sum `P` child is either on the `a<b` side (SG 3) or on the diagonal (SG 4 or 5); none has SG 1. The other child families have values only 0 or 2. Thus the mex is 1.

If `a>b` and `b>=1`, `P(a,b-1)` is an even-sum off-diagonal position with SG 1. If `b=0`, then `a>=7` and the first-increment decrement gives `P(a-1,0)`, also an even-sum off-diagonal position with SG 1. A `T` child supplies SG 2, and the central decrement supplies SG 0. The family formulas exclude SG 3 from every option, so the mex is 3.

This reduces the staircase proof to four explicit family lemmas. The remaining hard work is to prove the `Z`, `D`, `T`, and even-`P` classifications by parallel/perpendicular response strategies, balanced-rectair meld results, or another structural invariant.

### Fixed odd-total base cases: totals 1, 3, and 5

The stable family induction above starts at odd total 7. The missing odd total 5 is a genuine base case for the staircase target `S_7`, and must not be silently included in the stable-range argument. Totals 1 and 3 are also recorded here for completeness.

For each fixed `(a,b)`, the following table gives the **complete set of Grundy values among all legal options** of `P(a,b)`. The witness columns give representative legal options in increment notation for each required value. Absence of 1 from a mask proves the SG-1 cases; absence of 3, together with witnesses for 0, 1, and 2, proves the SG-3 cases.

| Total | `(a,b)` | `G(P(a,b))` | Complete option-SG set | Witnesses for SG 0, 1, 2 |
|---:|---:|---:|---|---|
| 1 | `(0,1)` | 3 | `{0,1,2}` | `(1,1); (3); (2)` |
| 1 | `(1,0)` | 3 | `{0,1,2}` | `(1,1); (1); (2)` |
| 3 | `(0,3)` | 3 | `{0,1,2,4}` | `(1^4); (2,2,1); (2,1,1)` |
| 3 | `(1,2)` | 3 | `{0,1,2,4}` | `(1^4); (1,2,2); (1,2,1)` |
| 3 | `(2,1)` | 3 | `{0,1,2}` | `(1^4); (1,0,2,1); (1,1,2)` |
| 3 | `(3,0)` | 3 | `{0,1,2}` | `(1,0,1,2); (1,1,0,2); (1,1,2)` |
| 5 | `(0,5)` | 1 | `{0,2,4,5}` | `(1^6); —; (2,1,1,1,0,1)` |
| 5 | `(1,4)` | 1 | `{0,2,4,5}` | `(1^6); —; (1,2,1,0,1,1)` |
| 5 | `(2,3)` | 1 | `{0,2,4,5}` | `(1^6); —; (1,1,2,1,0,1)` |
| 5 | `(3,2)` | 3 | `{0,1,2,4,5}` | `(1,0,1,2,1,1); (1,1,1,3,1); (1,1,1,2,1)` |
| 5 | `(4,1)` | 3 | `{0,1,2,4,5}` | `(1,1,0,1,2,1); (1,1,1,1,3); (1,1,1,1,2)` |
| 5 | `(5,0)` | 3 | `{0,1,2,4}` | `(1,0,1,1,1,2); (1,1,1,1,1); (1,1,1,1,2)` |

Here `(1^k)` means `k` consecutive 1-increments; a dash means SG 1 is absent, as required for an SG-1 parent.

The exact recurrence enumerates every positive-increment decrement, every adjacent merge, and the final-increment deletion. The reproducible fixed-base checker is [`crim4_one_domino_odd_base_check.py`](crim4_one_domino_odd_base_check.py). It checks the full option masks and the displayed witness legality/Grundy values for all 12 positions. This is a finite exact base-case certificate, not an infinite proof.

In particular, for total 5 the three positions with `a<b` have SG 1, and the three with `a>b` have SG 3. This supplies the missing base case needed for `S_7`. The induction argument in the preceding subsection therefore remains explicitly restricted to odd totals at least 7.

## 5. Current finite checks

The C bit-mask DP checks every parameter split in these ranges within its length-30 table:
- `Z_L,Z_R`: even `u+v+w` equal to 6, 8, 10 or 12;
- `T`: even `a+b` equal to 6, 8, 10 or 12;
- `D`: odd `a+b+c` equal to 5, 7, 9 or 11;
- even-sum `P`: totals 6, 8, 10 and 12.

The independent Python string recursion checks the same families through the smaller total 8, and reports 219 child-family positions checked.

The strengthened exact middle-gap parity checks passed in [C run 46205562280](https://github.com/hang4309/open-math-research/actions/runs/46205562280) and [independent Python run 46205578532](https://github.com/hang4309/open-math-research/actions/runs/46205578532). Python checked 219 child-family positions.

All these results are finite exact computations, not proofs for unbounded parameters.


## 6. Proved P/N classification from the public automaton

The [automaton-based family reduction](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md) applies Raghav's public 17-state P/N DFA and proves the unrestricted SG-zero classification:
- `Z_L(u,v,w)` is P iff `u,w` have opposite parity;
- `Z_R(u,v,w)` is P iff `u,w` have the same parity;
- `D(a,b,c)` is P iff `a,c` have the same parity;
- `T(a,b)` is P iff `a,b` have opposite parity;
- `P(a,b)` is never P.

No total-parity restrictions are needed. The transition transcription passed 37,884 parameter tuples through total 40 in [CI run 46238697015](https://github.com/hang4309/open-math-research/actions/runs/46238697015). This is a finite consistency check of the symbolic derivation; it does not determine positive Grundy values.

The next positive-nimber task is tracked in [CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md). The dedicated [T-family option audit](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_T_FAMILY_OPTION_AUDIT.md) records the exhaustive move taxonomy and finite mex evidence; the infinite no-SG-2 proof remains open.

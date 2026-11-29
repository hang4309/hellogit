# CRIM Conjecture 4: proved subfamilies from OAE/EAO and balanced rectairs

**Status:** rigorous subfamily results derived from the source paper; not a proof of the staircase conjecture.

**Primary source:** Ina Bašić, Eric Gottlieb, Matjaž Krnc, *CRIM: A Natural Game on Integer Partitions*, arXiv:2606.16828v1. The results used below are Theorem 1 (OAE partitions are P-positions), Theorem 2 (an EAO partition of even rank is a P-position), and Theorem 3 (a meld of balanced rectairs is losing).

## 1. Notation

Use the increment encoding from [CRIM4_COMPOSITION_GAME.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_COMPOSITION_GAME.md). An increment sequence `c = (c_1, ..., c_r)` represents the partition whose bottom-to-top row lengths are the partial sums of `c`. Grundy value is invariant under conjugation.

Recall the child families:
- `Z_R(u,v,w) = (1^u, 2, 1^v, 0, 1^w)`.
- `T(a,b) = (1^a, 3, 1^b)`.

The source's OAE condition requires every odd-indexed row and column length to be even. Its EAO condition requires every even-indexed row and column length to be odd.

## 2. The odd-total T family is losing

**Lemma 2.1.** If `a,b >= 0` and `m = a+b` is odd, then

```
G(T(a,b)) = 0.
```

**Proof.** The increment sequence `(1^a, 3, 1^b)` has `m+1` rows and largest row length `m+3`. In decreasing order its partition is

```
lambda = (m+3, m+2, ..., a+3, a, a-1, ..., 1),
```

where the first block has `b+1` terms and the second block has `a` terms. Thus `lambda_1 - ell(lambda) = 2`, so its rank is even.

For every row index `i`, the row length has parity opposite to `i`: odd-indexed rows are even and even-indexed rows are odd. This follows from

```
lambda_i = m+4-i,  1 <= i <= b+1;
lambda_i = m+2-i,  b+2 <= i <= m+1.
```

The constant terms are odd because `m` is odd.

For the conjugate partition, the column heights are

```
lambda'_j = m+2-j,  1 <= j <= a;
lambda'_j = b+1,    a+1 <= j <= a+3;
lambda'_j = m+4-j,  a+4 <= j <= m+3.
```

If `a` is even, then `b` is odd, so `b+1` is even. The odd-indexed columns in the middle block have even height, and the first and last blocks have the same parity rule. Hence `lambda` is OAE, and Theorem 1 gives `G(lambda)=0`.

If `a` is odd, then `b` is even, so `b+1` is odd. The even-indexed columns in the middle block have odd height, and the first and last blocks again have the required parity. Hence `lambda` is EAO. Since its rank is 2, Theorem 2 gives `G(lambda)=0`. This covers both parities of `a`. QED.

This proves the complementary parity branch to the empirical even-total rule `G(T(a,b))=2` for even `a+b >= 6`. It is an exact theorem application, not a finite-data inference.

## 3. The zero-middle-gap Z_R family is losing when the outer lengths have equal parity

**Lemma 3.1.** If `u,w >= 0` have the same parity, then

```
G(Z_R(u,0,w)) = 0.
```

**Proof.** Put `m=u+w`. The represented partition has `m+2` rows and largest row length `m+2`, so its rank is zero.

If `u,w` are both even, write

```
Z_R(u,0,w) = S_u ⋄ R^0_(2,2) ⋄ S_w.
```

Every nonempty factor is a balanced rectair: even staircases are balanced rectairs, and the `2`-by-`2` rectangle is balanced. Omit an empty staircase factor when `u=0` or `w=0`. Theorem 3 therefore gives Grundy value zero.

If `u,w` are both odd, the partition in decreasing order is

```
lambda = (m+2, m+1, ..., u+3, u+2, u+2, u, u-1, ..., 1).
```

Its even-indexed rows all have odd length. Its conjugate has column heights

```
lambda'_j = m+3-j,  1 <= j <= u;
lambda'_j = w+2,    j = u+1 or u+2;
lambda'_j = m+3-j,  u+3 <= j <= m+2.
```

Because `m` is even and `u,w` are odd, every even-indexed column also has odd height. Thus `lambda` is EAO. Its rank is zero, so Theorem 2 gives Grundy value zero. QED.

**Correction to the previous proof-plan wording:** the all-even `(u,v,w)` case was already covered by Theorem 3. The additional both-odd case at `v=0` is covered by Theorem 2. This does not settle the both-odd case for general positive even `v`.

## 4. Consequences and remaining gap

These results sharpen the current induction inventory:
- `T(a,b)` is proved to have SG 0 for every odd `a+b`.
- `Z_R(u,0,w)` is proved to have SG 0 whenever `u,w` have the same parity.
- The target even-total `T` rule, the general `Z_L/Z_R` parity rules, the `D` rule, and the required off-diagonal even-sum `P` rule remain open.
- No infinite proof of the odd-sum `P(a,b)` formula or of CRIM Conjecture 4 follows from these two lemmas alone.

The next theoretical target remains a response strategy for the unproved middle-gap cases, especially `Z_R(u,v,w)` with positive even `v` and odd `u,w`. Finite verification remains a diagnostic only.
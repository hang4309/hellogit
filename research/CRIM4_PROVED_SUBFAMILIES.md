# CRIM Conjecture 4: proved subfamilies from OAE/EAO and balanced rectairs

**Status:** rigorous infinite subfamily results derived from the source paper; not a proof of the staircase conjecture.

**Primary source:** Ina Bašić, Eric Gottlieb, Matjaž Krnc, *CRIM: A Natural Game on Integer Partitions*, [arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1). We use the paper's OAE theorem (`thm:oddsareeven`), its EAO even-rank corollary (`cor:evensareodd`), and the balanced-rectair meld theorem (`thm:rectairs`).

**Stronger family-level result:** [CRIM4_AUTOMATON_FAMILY_REDUCTION.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md) now applies the public 17-state P/N automaton to all four child families. It proves the complete SG-zero branch of each family and proves that no `P(a,b)` is SG zero. The direct OAE/EAO and balanced-rectair arguments below remain independent cross-checks for selected slices.

## 1. Notation and source criteria

Use the increment encoding from [CRIM4_COMPOSITION_GAME.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_COMPOSITION_GAME.md). An increment sequence `c=(c_1,...,c_r)` represents the partition whose bottom-to-top row lengths are the partial sums of `c`. Grundy value is invariant under conjugation.

- OAE means `lambda_i` and `lambda'_i` are even for every odd index `i`; every OAE partition is a P-position.
- EAO means `lambda_i` and `lambda'_i` are odd for every even index `i`; an EAO partition with more than one row and column is a P-position exactly when its rank is even.
- A balanced rectair has even rank, at least two rows and columns, and if both dimensions are odd its rectair parameter is strictly less than `min(r,c)-1`. The empty rectair is balanced. A meld of any number of balanced rectairs is a P-position.

Recall
- `Z_R(u,v,w)=(1^u,2,1^v,0,1^w)`;
- `T(a,b)=(1^a,3,1^b)`;
- `D(a,b,c)=(1^a,2,1^b,2,1^c)`.

## 2. Odd-total T family is losing

**Lemma 2.1.** If `a,b>=0` and `m=a+b` is odd, then `G(T(a,b))=0`.

**Proof.** The increment sequence `(1^a,3,1^b)` has `m+1` rows and largest row length `m+3`. In decreasing order its partition is

```
lambda=(m+3,m+2,...,a+3,a,a-1,...,1),
```

where the first block has `b+1` terms and the second block has `a` terms. Thus `lambda_1-ell(lambda)=2`, so its rank is even.

For each row index `i`, the row length is given by `lambda_i=m+4-i` for `1<=i<=b+1` and `lambda_i=m+2-i` for `b+2<=i<=m+1`. Both constant terms are odd, so odd-indexed rows are even and even-indexed rows are odd.

The conjugate column heights are

```
lambda'_j = m+2-j,  1<=j<=a;
lambda'_j = b+1,    a+1<=j<=a+3;
lambda'_j = m+4-j,  a+4<=j<=m+3.
```

If `a` is even, then `b` is odd. Every odd-indexed column has even height: this follows from the first and last formulas and from the fact that the odd indices in the middle block have height `b+1`, which is even. Thus `lambda` is OAE, so the OAE theorem gives `G(lambda)=0`.

If `a` is odd, then `b` is even. Every even-indexed column has odd height: the first and last formulas give this directly, and the even indices in the middle block have height `b+1`, which is odd. Together with the even-indexed row condition, `lambda` is EAO. Its rank is 2, so the EAO even-rank corollary gives `G(lambda)=0`. QED.

This proves the odd-total branch of the `T` family. The conjectured even-total rule `G(T(a,b))=2` for even `a+b>=6` remains open.

## 3. A full even-outer-length Z_R subfamily is losing

**Lemma 3.1.** If `u,w` are even nonnegative integers and `v>=0` is arbitrary, then `G(Z_R(u,v,w))=0`.

**Proof.** In meld notation,

```
Z_R(u,v,w)=S_u ⋄ R^v_(v+2,v+2) ⋄ S_w.
```

The middle factor is the square rectair `R^v_(v+2,v+2)`. It has rank zero and at least two rows and columns. If `v` is odd, both dimensions `v+2` are odd and its rectair parameter `v` satisfies `v < (v+2)-1`; if `v` is even, the extra odd-dimension condition does not apply. Thus the middle rectair is balanced for every `v>=0`.

Even staircases `S_u` and `S_w` are balanced rectairs; if either length is zero, omit that empty factor, which is balanced as well. The balanced-rectair meld theorem now gives `G(Z_R(u,v,w))=0`. QED.

Within the finite-data family whose total `u+v+w` is even, this proves the entire slice with `u,w` even (and hence `v` even). It is stronger than the previously recorded all-even-parameter subcase because the middle rectair is balanced for odd `v` too, although those odd-total positions are outside the current four-family conjecture's stated range.

## 4. The zero-middle-gap Z_R subfamily with odd outer lengths is also losing

**Lemma 4.1.** If `u,w` are odd nonnegative integers, then `G(Z_R(u,0,w))=0`.

**Proof.** Put `m=u+w`, which is even. The represented partition has `m+2` rows and largest row length `m+2`, hence rank zero. In decreasing order it is

```
lambda=(m+2,m+1,...,u+3,u+2,u+2,u,u-1,...,1).
```

For every even row index `i`, the row length is odd. Outside the two repeated middle rows, the row length is `m+3-i`; since `m` is even, this is odd for even `i`. The repeated middle rows occupy indices `w+1,w+2`; because `w` is odd, the even-indexed one is the row of length `u+2`, which is odd.

The conjugate column heights are

```
lambda'_j = m+3-j,  1<=j<=u;
lambda'_j = w+2,    j=u+1 or u+2;
lambda'_j = m+3-j,  u+3<=j<=m+2.
```

Every even-indexed column has odd height. In the middle block, `u+1` is even because `u` is odd, and its height `w+2` is odd. In the first and last blocks, `m+3` is odd, so `m+3-j` is odd for even `j`. Thus `lambda` is EAO. Its rank is zero, so the EAO even-rank corollary gives `G(lambda)=0`. QED.

Combining Lemmas 3.1 and 4.1 proves `G(Z_R(u,0,w))=0` whenever `u,w` have the same parity, and Lemma 3.1 additionally proves every middle gap when both outer lengths are even.

## 5. A two-domino endpoint subfamily is losing

**Lemma 5.1.** If `b` is odd, then `G(D(0,b,0))=0`.

**Proof.** The increment sequence `(2,1^b,2)` represents

```
lambda=(b+4,b+2,b+1,...,2).
```

It has `b+2` rows and rank `(b+4)-(b+2)=2`. For every even row index `i>=2`, `lambda_i=b+4-i` is odd because `b+4` is odd.

The conjugate has column heights `lambda'_1=lambda'_2=b+2`, `lambda'_j=b+4-j` for `3<=j<=b+2`, and `lambda'_{b+3}=lambda'_{b+4}=1`. Every even-indexed column has odd height: `b+2` is odd, `b+4-j` is odd for even `j`, and if `b+3` is even its height is 1. Thus `lambda` is EAO. Since it has more than one row and column and even rank, the EAO even-rank corollary gives `G(lambda)=0`. QED.

This closes only the endpoint `a=c=0` of the conjectured two-domino family `D(a,b,c)` with odd total. The general middle-gap parity rule remains open.

## 6. What remains open

- `T(a,b)` for even `a+b>=6`: conjectured SG 2.
- `Z_L(u,v,w)`: the general middle-gap parity rule remains unproved.
- `Z_R(u,v,w)` with odd `u,w` and positive even `v`: still open; the OAE/EAO endpoint proof at `v=0` does not extend automatically.
- `D(a,b,c)` beyond the endpoint `a=c=0`: the general middle-gap parity rule remains unproved.
- The even-sum `P(a,b)` classification and therefore the odd-sum `P(a,b)` mex theorem remain unproved.
- No infinite proof of CRIM Conjecture 4 follows from these subfamily results alone.

The next theoretical target is a response strategy for `Z_R(u,v,w)` with odd outer lengths and positive even middle gap, followed by the `Z_L` and non-endpoint `D` families. Finite verification remains diagnostic only.
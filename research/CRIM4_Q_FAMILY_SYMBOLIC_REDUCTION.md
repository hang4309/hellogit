# CRIM Q-family: symbolic response reduction

**Target:** prove `G(Q(a,b))=3` for `a,b>=0`, `a+b` odd, `a+b>=5`, where `Q(a,b)=(1^a,4,1^b)`.

**Status:** the symbolic move/response geometry is derived below. This is a reduction, **not yet an infinite Grundy proof**. The remaining positive-nimber inputs are stated explicitly; no finite table is promoted to a theorem.

## 1. Single-spike notation and partition form

For `d>=1`, put

```
X_d(a,b) = (1^a, d, 1^b),       N = a+b.
```

Its bottom-to-top row lengths are

```
1, 2, ..., a, a+d, a+d+1, ..., a+d+b.
```

Equivalently, as a partition in decreasing order,

```
lambda_d(a,b) =
(N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

The empty lower tail is omitted when `a=0`. Thus

```
Q(a,b) = X_4(a,b) = S_a ⋄ [4] ⋄ S_b.
```

There are `N+1` rows, the largest part is `N+d`, and the Dyson rank is `d-1`. The canonical boundary word is

```
(EN)^a E^d N (EN)^b.
```

## 2. Exact symbolic move taxonomy for X_d(a,b)

Use the proved increment-game encoding: a column deletion decrements one positive increment; an internal row deletion merges adjacent increments; deleting the top row drops the last increment.

Every move from `X_d(a,b)` is in exactly one of these classes.

1. **Central-column deletion.** Any of the `d` columns in the central gap decrements `d` to `d-1`, giving `X_(d-1)(a,b)`.
2. **Left-staircase column deletion.** A column in the left staircase decrements one of the left-hand 1-increments. Deleting the first column trims the leading zero and gives `X_d(a-1,b)`; any other such deletion creates one zero increment.
3. **Right-staircase column deletion.** A column in the right staircase creates one zero increment among the right-hand 1-increments.
4. **Left-staircase row deletion.** Merging two adjacent left 1-increments creates a 2; deleting the row immediately below the central gap merges `1+d` to `d+1`.
5. **Right-staircase row deletion.** Merging two adjacent right 1-increments creates a 2; deleting the central row, when a right staircase exists, merges the adjacent increments `d` and `1` into `d+1`.
6. **Top-row deletion.** If `b>0`, this gives `X_d(a,b-1)`. If `b=0`, the top row is the central row and the result is the staircase `S_a`.

These cases are exhaustive because the increment encoding has only three legal move types: decrement a positive increment, merge adjacent increments, or delete the final increment.

## 3. Cross-axis response lemma with all boundary indices

Let the increment sequence be `c=(c_1,...,c_{N+1})=(1^a,d,1^b)`, where `N=a+b`. Let `s_i=c_1+...+c_i` be the bottom-to-top row lengths.

The response used below is the standard cross-axis response:
- after deleting bottom-to-top row (i), delete column (s_i) of the resulting partition;
- after deleting column (j), delete the row whose top-to-bottom index is the original height of column (j).

The exact map is as follows.

| First move | Index/range | Perpendicular response | Result |
|---|---|---|---|
| Decrement first left 1 | (c_1), if (a>0) | None needed; trim leading zero | (X_d(a-1,b)) |
| Decrement an internal left 1 | (c_i), (2\le i\le a) | Delete bottom-to-top row (i), merging the zero (c_i) with (c_{i+1}) | (X_d(a-1,b)) |
| Decrement a right 1 | (c_{a+1+k}), (1\le k\le b) | Delete bottom-to-top row (a+1+k); merge the zero with the next 1, or drop the final zero when (k=b) | (X_d(a,b-1)) |
| Merge two left 1s | (c_i,c_{i+1}), (1\le i<a) | Delete column (s_i=i), decrementing the merged 2 to 1 | (X_d(a-1,b)) |
| Merge left 1 with (d) | (c_a,c_{a+1}), if (a>0) | Delete column (s_a=a), decrementing (d+1) to (d) | (X_d(a-1,b)) |
| Merge (d) with first right 1 | (c_{a+1},c_{a+2}), if (b>0) | Delete column (s_{a+1}=a+d), decrementing (d+1) to (d) | (X_d(a,b-1)) |
| Merge two right 1s | (c_{a+1+k},c_{a+2+k}), (1\le k<b) | Delete column (s_{a+1+k}=a+d+k), decrementing the merged 2 to 1 | (X_d(a,b-1)) |
| Delete the top row | Last increment | No second move needed if (b>0) | (X_d(a,b-1)) |
| Delete the top row | (b=0) | Exceptional boundary | (S_a) |

The central decrement (d\mapsto d-1) is the separate move to (X_{d-1}(a,b)).

**Proof.** For a column deletion in the left staircase, column (j=i) has original height (N+2-i). Removing the row at that top-to-bottom index is bottom-to-top row (i), which merges the zero increment (c_i) with its successor. For a right column (j=a+d+k), its original height is (b+1-k), corresponding to bottom-to-top row (a+1+k); this merges the right zero with its successor, or drops it at the top boundary. For a row deletion at bottom-to-top index (i), the perpendicular column is the deleted row's length (s_i); it lies in the newly merged increment and reduces that increment by one. The table lists every adjacent pair, including both interfaces with the central spike. The only top-row case not returning to the single-spike family is (b=0), when the last increment is (d) and deletion leaves (S_a). This is an index proof for all (a,b\ge0), not a finite-range observation. \(\square\)

A separate transcription guard is in `research/crim4_q_base_case_check.py`. It checks the index map on (2\le d\le7), (0\le a,b\le8); that bounded sweep is only a typo/boundary check, not the proof above.

## 4. The SG-zero witness is an infinite theorem

The source definitions and hypotheses are explicit. For a partition `lambda=[lambda_1,...,lambda_r]` with conjugate `lambda'`, the paper defines OAE by requiring both `lambda_i` and `lambda'_i` to be even for every odd index `i`; EAO requires both to be odd for every even index `i` (Section 2.2, p. 4). Theorem 1 states that every OAE partition is a P-position. Theorem 2 states that an EAO partition is a P-position if and only if it has even Dyson rank, under the hypotheses `lambda_1>1` columns and `r>1` rows (Section 3.2, pp. 8-9; arXiv:2606.16828v1).

A useful source-theorem application is available for every odd spike, not just `d=3`.

**Lemma.** If `d>=3` is odd and `a+b` is odd, then `X_d(a,b)` is a P-position.

**Proof.** Put `N=a+b`. The partition is

```
lambda_d(a,b) = (N+d, N+d-1, ..., a+d, a, a-1, ..., 1).
```

There are two parity cases.

- If `a` is even and `b` is odd, then the partition is OAE: every odd-indexed row has even length, and every odd-indexed column has even height. For rows, the upper block has lengths `N+d+1-i`; since `N+d` is even, these are even at odd `i`. In the lower block, `b+1` is even, so odd row indices correspond to odd offsets `t`, and `a+1-t` is even. For columns, the heights are `N+2-j` for `j<=a`, `b+1` for `a<j<=a+d`, and `N+d+1-j` for `j>a+d`; these are all even at odd `j`.
- If `a` is odd and `b` is even, then the partition is EAO: every even-indexed row has odd length, and every even-indexed column has odd height. The same formulas show this, since `b+1` is odd, `a+1` is even, and `N+d+1` is odd.

In the second case the number of rows is `r=N+1>1`, the number of columns is `lambda_1=N+d>1`, and the Dyson rank is `|r-lambda_1|=d-1`, which is even. Thus Theorem 2 applies. In the first case Theorem 1 applies without further hypotheses. This is an application of the source's theorems, not a new P/N result. `QED`

In particular, both `X_3(a,b)` and `X_5(a,b)` are P when `a+b` is odd.

## 5. Exact first-level option closure for Q

This section records every first-level child of (Q(a,b)=X_4(a,b)), with its exact parameter map. Put (N=a+b), odd and at least 5.

Define the two zero-gap families
```
ZL4(p,q,r) = (1^p,0,1^q,4,1^r),  p>=1,
ZR4(p,q,r) = (1^p,4,1^q,0,1^r),  p>=0,
```
and the two ordered double-spike families
```
D24(p,q,r) = (1^p,2,1^q,4,1^r),
D42(p,q,r) = (1^p,4,1^q,2,1^r).
```

All Q options are exactly the following:

| Move in Q | Resulting family | Parameters |
|---|---|---|
| Decrement central 4 | (X_3(a,b)) | total (N), odd |
| Decrement first left 1, if (a>0) | (X_4(a-1,b)) | total (N-1), even |
| Decrement internal left 1 at (i=2,...,a) | (ZL4(i-1,a-i,b)) | total (N-1), even |
| Decrement right 1 at (j=1,...,b) | (ZR4(a,j-1,b-j)) | total (N-1), even |
| Merge two adjacent left 1s at (i,i+1), (1\le i<a) | (D24(i-1,a-i-1,b)) | total (N-2), odd |
| Merge last left 1 with central 4, if (a>0) | (X_5(a-1,b)) | total (N-1), even |
| Merge central 4 with first right 1, if (b>0) | (X_5(a,b-1)) | total (N-1), even |
| Merge two adjacent right 1s at (j,j+1), (1\le j<b) | (D42(a,j-1,b-j-1)) | total (N-2), odd |
| Delete top row, if (b>0) | (X_4(a,b-1)) | total (N-1), even |
| Delete top row, if (b=0) | (S_a) | (a=N), odd |

This is exhaustive: it lists every positive-increment decrement, every adjacent merge, and the final-increment deletion. In particular, the two ordered double-spike families must not be conflated; meld order matters in CRIM.

### Exact P/N fingerprints of the new child families

Raghav's already-public 17-state DFA has the transformation identity
[
delta^*(s,E^k)=delta^*(s,E^{k+2})qquad(kge2)
]
for every state (s). Hence the block (E^4N) induces exactly the same state transformation as (E^2N). Replacing each 4-spike block by a 2-spike block in the boundary word therefore preserves P/N status, even though it does not preserve Grundy value.

Applying that DFA gives the following infinite P/N classifications:

```
ZL4(p,q,r) is P  iff p,r have opposite parity;
ZR4(p,q,r) is P  iff p,r have the same parity;
D24(p,q,r) is P  iff p,r have the same parity;
D42(p,q,r) is P  iff p,r have the same parity.
```

The middle parameter (q) is unrestricted in all four statements. More explicitly, the final DFA states are:
- (ZL4): state 2 if (p) is odd and (r) even; state 8 if (p,r) are odd; state 9 if (p,r) are even; state 14 if (p) is even and (r) odd.
- (ZR4,D24,D42): state 2 if (p,r) are even; state 8 if (p) is even and (r) odd; state 9 if (p) is odd and (r) even; state 14 if (p,r) are odd.

The accepting states among these are 2 and 14. This is an application of the public DFA, not a new automaton or a positive-Grundy result. Source: [Raghav's R07 CRIM solution, Theorem 1](https://github.com/raghavs1729/Research-Math/blob/2fbe0ded702af68698f28916cbdf5a5f3521caef/2026-11-number-theory-q-series/07-other/conj-sweep/R07-crim.md).

### The exact conditional mex closure

For every odd (N=a+b\ge7), the following five positive-Grundy statements would close the Q mex:

1. (G(X_4(u,v))=1) for even (u+v\ge6).
2. (G(X_5(u,v))=2) for even (u+v\ge6).
3. (G(ZL4(p,q,r))\in\{0,2}) for even (p+q+r\ge6).
4. (G(ZR4(p,q,r))\in\{0,2}) for even (p+q+r\ge6).
5. (G(D24(p,q,r)),G(D42(p,q,r))\in\{0,2}) for odd (p+q+r\ge5).

Together with the proved odd-spike P lemma, these imply:
- (Q) has an SG-0 option (X_3(a,b));
- (Q) has an SG-1 option by decrementing the first left 1 (or, if (a=0), deleting the top row) to an even-total (X_4);
- (Q) has an SG-2 option by merging the central 4 with an adjacent 1 to an even-total (X_5);
- every other child is in one of the four new families and has value 0 or 2, so no child has value 3.

The one-sided boundary (b=0) additionally requires (G(S_a)\ne3) for odd (a\ge7), because deleting the top row gives (S_a). The exact staircase conjecture would imply this, but it cannot be assumed in this proof.

**Crucial status:** the four new ({0,2})-range statements and the even-total (X_4/X_5) positive-Grundy formulas are not proved here. The DFA above proves only which members are SG 0. It does not turn the rejecting states 8 and 9 into SG 2. This is the precise remaining positive-nimber closure, not a completed Q proof.

## 5. Exact mex status, fixed base case, and the logical gap

Take `N=a+b` odd, (N\ge5), and (Q(a,b)=X_4(a,b)).

The SG-zero option is proved: decrement a central column to obtain (X_3(a,b)), which is P by Section 4.

### Stable-range candidates and small exceptions

Finite exact recursion suggests the stable formulas
- (G(X_4(u,v))=1) for even (u+v\ge6);
- (G(X_5(u,v))=2) for even (u+v\ge6).

The lower threshold (u+v=4) has exceptions. For (u=0,1,2,3,4), the values are:

| Family | SG values at total 4 |
|---|---|
| (X_4(u,4-u)) | (1,1,1,2,2) |
| (X_5(u,4-u)) | (2,2,4,1,1) |

In particular, (X_5(2,2)) has SG 4. These stable-range formulas remain conjectural; the finite data are not an infinite proof.

### Q at total 5: exact finite base case

The six positions (Q(a,5-a)), (a=0,...,5), have the following complete option-SG sets, obtained by memoized mex recursion on the exact increment-game move set:

| ((a,b)) | (G(Q(a,b))) | SG values among all options |
|---|---:|---|
| ((0,5)) | 3 | ({0,1,2}) |
| ((1,4)) | 3 | ({0,1,2}) |
| ((2,3)) | 3 | ({0,1,2,4}) |
| ((3,2)) | 3 | ({0,1,2,4}) |
| ((4,1)) | 3 | ({0,1,2,4,5}) |
| ((5,0)) | 3 | ({0,1,2,4}) |

Thus (N=5) is a valid finite base case: every position has options of SG 0, 1, and 2, and none of its options has SG 3. The reproducible checker is `research/crim4_q_base_case_check.py`. This fixed computation handles the total-4 child exceptions, but it does not prove the general Q family.

### Critical mex correction

The cross-axis response lemma says that a non-central child (Y) has a reply to an even-total (X_4) position. If that target is SG 1, this proves only
```
G(Y) != 1.
```
It does **not** prove (G(Y)\ne3). A position of Grundy value 3 is required to have an SG-1 option, so the earlier inference was logically invalid. The response lemma is still valid as a structural move-pairing statement; its previous use as the no-SG-3 proof is withdrawn.

The actual unresolved mex obligations are:

1. Prove the stable even-total (X_4) SG-1 and (X_5) SG-2 formulas for totals at least 6.
2. Prove that **no** legal Q-option has SG 3. For each non-central child this needs a genuine SG-3 reply (or another independent certificate excluding 3), not merely an SG-1 reply.
3. Handle the one-sided top-row deletion (Q(a,0)\to S_a) without assuming the staircase conjecture.

Consequently, the odd-spike P lemma, the exact perpendicular-response map, and the finite (N=5) base case are established, but **(G(Q(a,b))=3) remains unproved**. Do not extend finite tables as a substitute.

## 7. Research hygiene

- The P/N statement for odd-spike `X_d` is an application of Theorem 1 (OAE) and Theorem 2 (EAO, requiring more than one row and column and even Dyson rank), not a new result. Source: Bašić–Gottlieb–Krnc, [CRIM: A Natural Game on Integer Partitions](https://arxiv.org/abs/2606.16828v1), Sections 2.2 and 3.2.
- The 40-parent / 840-child T audit remains finite evidence only.
- No Grundy value for `X_4`, `X_5`, or the Q family is claimed from finite recursion.
- PR #5 must remain Draft.

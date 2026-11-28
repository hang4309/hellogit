# A primitive divisibility proof of a six-value gcd classification

**Status:** the stated theorem now has a complete Lean-compiled formalization, including all source per-k clauses and attainment. The written argument has separate AI reviews. Human peer review and priority remain unconfirmed. See [verification status](../../STATUS.md).

**Source problem:** Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, arXiv:2605.19083v2, Conjecture 4.2: https://arxiv.org/html/2605.19083v2

## Theorem

Suppose a and b are positive integers and

    (a+2)/b + (b+2)/a = k

for an integer k. Put g = gcd(a,b) and T = 2(a+b)/g^2. Then k is in {3,4,6}, and:

- if k=3, T is in {1,5};
- if k=4, T is in {2,3};
- if k=6, T is in {4,8}.

Every listed value occurs.

## 1. Descent

Clearing denominators gives

    a^2 + b^2 + 2a + 2b = kab.

In particular, k>2. If a=b=u, then k=2+4/u, so the diagonal possibilities are (u,k)=(4,3),(2,4),(1,6).

Suppose a<b. Since b divides a(a+2), equality b=a+1 would imply that a+1 divides (a+1)^2-1, impossible for a+1>1. Thus b>=a+2. The other root of the quadratic in b is

    b' = ka - 2 - b = a(a+2)/b,

a positive integer satisfying b'<=a<b. The pair (a,b') is another solution with the same k, and its coordinate sum is strictly smaller. Reordering and repeating terminates at a diagonal solution. Hence k is in {3,4,6}.

This descent is already established in Remark 4.1 of the source paper and is included for completeness, not claimed as new.

## 2. Primitive divisibility lemma

Write a=gx and b=gy, where gcd(x,y)=1, and put s=x+y. Dividing the equation by g^2 yields

    T = 2s/g = kxy - x^2 - y^2 = (k+2)xy - s^2.

Thus T is a positive integer and gT=2s, so T divides 2s. Since gcd(s,xy)=1, the last identity gives gcd(T,xy)=1. Also T divides 2s^2, and therefore

    T divides 2(s^2+T) = 2(k+2)xy.

Euclid's lemma gives the key constraint:

    T divides 2(k+2).

## 3. Residue calculations

### k=3

Coprimality prevents x,y from both being even. Hence T=3xy-x^2-y^2 is odd. Since T divides 10, T is in {1,5}.

### k=4

Here T divides 12. If x,y are both odd, then T=4xy-x^2-y^2 is congruent to 2 modulo 8, leaving only divisor 2. If they have opposite parity, T is odd and congruent to 3 or 7 modulo 8, leaving only odd divisor 3. Thus T is in {2,3}.

### k=6

Here T divides 16. Opposite parity would give T congruent to 3 modulo 4, incompatible with the only odd divisor 1 of 16. Thus x,y are odd. From

    T = 4xy - (x-y)^2,

if x and y are congruent modulo 4, then T is congruent to 4 modulo 16; otherwise T is congruent to 8 modulo 16. Hence T is in {4,8}.

## 4. Attainment

| k | (a,b) | g | T |
|---:|---|---:|---:|
| 3 | (4,4) | 4 | 1 |
| 3 | (4,6) | 2 | 5 |
| 4 | (2,2) | 2 | 2 |
| 4 | (2,4) | 2 | 3 |
| 6 | (1,1) | 1 | 4 |
| 6 | (1,3) | 1 | 8 |

Direct substitution verifies all six examples. This proves the stated classification.

## Additional observation

For positive integers r,a,b satisfying (a+r)/b+(b+r)/a=k for an integer k, the same primitive argument shows that U=r(a+b)/gcd(a,b)^2 is a positive integer and divides r(k+2). No separate novelty claim is made for this elementary observation.

## Verification boundary

The written proof is an all-integer argument. Supporting Python checks were executed, but are not used as a substitute for the proof. Two AI review/verification stages found no mathematical gap. A complete Lean proof of the stated theorem subsequently passed at commit `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`; see [the full formalization report](../../FORMALIZATION.md). The prose argument and formal proof use the same normalization and divisor strategy, with an independently formalized descent. Human peer review and global priority certification are not claimed.

# A primitive divisibility proof of a six-value gcd classification

**Status:** complete informal proof draft; reviewed by two AI verification stages. Not human peer-reviewed. Priority remains unverified.

**Source problem:** Steven J. Miller, Dimitrios Nikolakopoulos, and Anitha Srinivasan, *Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation*, [arXiv:2605.19083v2](https://arxiv.org/html/2605.19083v2), Conjecture 4.2.

## Theorem

Suppose that (a,b) are positive integers and
[
rac{a+2}{b}+rac{b+2}{a}=kinmathbb Z.
]
Put (g=gcd(a,b)) and (T=2(a+b)/g^2). Then (kin{3,4,6}), and
[
Tinegin{cases}
{1,5},&k=3,\
{2,3},&k=4,\
{4,8},&k=6.
end{cases}
]
Every listed value occurs.

## 1. Descent

Clearing denominators gives
[
a^2+b^2+2a+2b=kab.
]
In particular, (k>2). If (a=b=u), then (k=2+4/u), so the diagonal possibilities are ((u,k)=(4,3),(2,4),(1,6)).

Suppose (a<b). Since (bmid a(a+2)), equality (b=a+1) would imply (a+1mid(a+1)^2-1), impossible for (a+1>1). Thus (bge a+2). The other root of the quadratic in (b) is
[
b'=ka-2-b=rac{a(a+2)}b,
]
a positive integer satisfying (b'le a<b). The pair ((a,b')) is another solution with the same (k), and its coordinate sum is strictly smaller. Reordering and repeating terminates at a diagonal solution. Hence (kin{3,4,6}).

This descent is already established in Remark 4.1 of the source paper and is included for completeness, not claimed as new.

## 2. Primitive divisibility lemma

Write (a=gx, b=gy), where (gcd(x,y)=1), and put (s=x+y). Dividing the equation by (g^2) yields
[
T=rac{2s}{g}=kxy-x^2-y^2=(k+2)xy-s^2.
]
Thus (T) is a positive integer and (gT=2s), so (Tmid 2s). Since (gcd(s,xy)=1), the last identity gives (gcd(T,xy)=1). Also (Tmid 2s^2), and therefore
[
Tmid 2(s^2+T)=2(k+2)xy.
]
Euclid's lemma gives
[
oxed{Tmid 2(k+2).}
]

## 3. Residue calculations

### (k=3)

Coprimality prevents (x,y) from both being even. Hence (T=3xy-x^2-y^2) is odd. Since (Tmid10), (Tin{1,5}).

### (k=4)

Here (Tmid12). If (x,y) are both odd, then (T=4xy-x^2-y^2equiv2pmod8), leaving only divisor (2). If they have opposite parity, (T) is odd and (Tequiv3) or (7pmod8), leaving only odd divisor (3). Thus (Tin{2,3}).

### (k=6)

Here (Tmid16). Opposite parity would give (Tequiv3pmod4), incompatible with the only odd divisor (1) of (16). Thus (x,y) are odd. From
[
T=4xy-(x-y)^2,
]
if (xequiv ypmod4), then (Tequiv4pmod{16}); otherwise (Tequiv8pmod{16}). Hence (Tin{4,8}).

## 4. Attainment

| (k) | ((a,b)) | (g) | (T) |
|---:|---|---:|---:|
| 3 | (4,4) | 4 | 1 |
| 3 | (4,6) | 2 | 5 |
| 4 | (2,2) | 2 | 2 |
| 4 | (2,4) | 2 | 3 |
| 6 | (1,1) | 1 | 4 |
| 6 | (1,3) | 1 | 8 |

Direct substitution verifies all six examples. This proves the stated classification. (square)

## Additional observation

For positive integers (r,a,b) satisfying ((a+r)/b+(b+r)/a=kinmathbb Z), the same primitive argument shows
[
U=rac{r(a+b)}{gcd(a,b)^2}inmathbb Z_{>0},qquad Umid r(k+2).
]
No separate novelty claim is made for this elementary observation.

## Verification boundary

The written proof is an all-integer argument. Supporting Python checks were executed, but are not used as a substitute for the proof. Two AI review/verification stages found no mathematical gap. No Lean compilation, human peer review, or global priority certification is claimed.

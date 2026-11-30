## 29. Both short gaps equal one; the A=1 shortcut is refuted (30 November 2026)

The interrupted Section 28 package was first published and remotely
read back at [e4f01b6](https://github.com/hang4309/open-math-research/commit/e4f01b60ba7d5db1d141c203be992667b8ca277f).
Its conditional equivalences remain valid. This continuation determines
their short-gap values; it does not close original D4.

For every odd d>=3, define

$$A_d=(1,1,0,1,1,d,1),\quad B^{gap}_d=(1,0,0,1,1,d,1),\quad
C^{gap}_d=(1,1,0,0,1,d,1).$$

The three independently reviewed new manuscripts prove

$$\boxed{G(B^{gap}_d)=G(C^{gap}_d)=1,\qquad G(A_d)\ge3.}$$

No exact value of A, original H/D4, R, the original parent, or general Q
is inferred. The earlier proposed A=1 route is false throughout the
stated odd domain, rather than merely awaiting a missing proof.

### 29.1 Both residual Bgap children avoid one

The [U1 obstruction](CRIM4_Q_D4_U1_OBSTRUCTION.md) proves four fixed
short parity families, with actual c=1 conjugate bases. In particular,

$$G(1,0,0,0,0,c,1)=1\quad(c\ge1\text{ odd}).$$

Thus the literal D4 move from U1=(1,0,0,1,0,d,1) reaches value one,
so U1 itself avoids one. The [U2 supplement](CRIM4_Q_D4_U2_OBSTRUCTION.md)
proves E(c)=(1,0,0,0,1,c) has value 2 at odd c and 0 at even c,
including its actual E0 base, and then proves

$$G(V_c)=1,\quad V_c=(1,0,0,0,1,c,1),\quad c\ge2\text{ even}.$$

The literal D4 move from U2=(1,0,0,1,1,d-1,1) reaches V_(d-1).
Hence both residual children avoid one. Substitution into the accepted
Section 28 equivalence gives Bgap=1. The logical direction matters:
these two exclusions do not prove Bgap!=1; they prove its opposite.
At d=3 the reply is the explicitly covered V2. The failed exploratory
EE extrapolation for a different U2 row is not used.

### 29.2 The second gap independently has value one

The [Cgap manuscript](CRIM4_Q_D4_CGAP_OBSTRUCTION.md) proves the complete
ten-child mex for Cgap, using its actual base

$$C^{gap}_1\cong(1,1,1,3,1)=1.$$

The right-hand side is the accepted three-left interface at parameter
3. The only same-family induction step replies from the central
even-parameter child to Cgap_(d-2), so d=3 reaches that actual base.
The other rows are discharged by exact old values and newly proved
J,L,K,N supports. In particular N_d=(1,1,0,0,0,d,0)=1 gives

$$(1,1,0,0,1,d,0)\xrightarrow{D5}N_d,$$

excluding the proposed terminal-zero reply from one. This is an
obstruction to that reply, not an exact assignment to its source.
Cgap's proof uses only the U1 manuscript's short R4/F3 formulas,
not U2 or the Bgap conclusion. The old even-L theorem is used only
at even c=d+1>=4.

### 29.3 Actual zero, one and two witnesses refute A=1

| Operation in A | Exact child | Proved value |
|---|---|---:|
| M23 | (1,1,1,1,d,1) | 0 |
| D2 | Bgap_d | 1 |
| D4 | Cgap_d | 1 |
| drop | (1,1,0,1,1,d) | 2 |

The zero row follows from its exact prefix/EEE/EE/tail identity, and
the value-two row is the accepted odd-B theorem. Therefore 0,1,2
occur in A's option set and G(A)>=3. This is not a proof of G(A)=3.
Either of the two new value-one rows suffices for the lower bound.

S_end=(1,1,0,1,1,d,1,1) drops to A, and
R=(1,1,1,0,1,1,d,1) decrements its first coordinate and trims to A.
Those moves cannot supply the proposed SG-1 reply. An option whose
value is only known to be at least three does not by itself exclude
one or two from its parent. The complete H=1 conditional equivalence
in Section 28 still holds; none of its three remaining no-one rows
is discharged merely by this obstruction.

### 29.4 The alternative R=2 route has a smaller witness set

Retain the notation of the complete R table in the
[original reduction](CRIM4_Q_ORIGINAL_D4_REDUCTION.md):

$$\begin{aligned}
C^R_d&=(1,1,1,0,1,1,d-1,1),&M^R_d&=(1,2,0,1,1,d,1),\\
I_d&=(1^5,d,1),&E^R_d&=(1,1,1,0,1,d+1,1),\\
T_d&=(1,1,1,0,1,1,d).
\end{aligned}$$

The four no-two requirements are unchanged. The new A>=3 theorem
now legitimately removes A from the possible one-witness set. Thus
the prior complete equivalence sharpens to

$$\begin{split}
G(R_d)=2\iff{}&G(C^R_d),G(M^R_d),G(I_d),G(E^R_d)\ne2,\\
&1\in\{G(C^R_d),G(M^R_d),G(E^R_d),G(T_d)\}.
\end{split}$$

The first line abbreviates four separate inequalities. The second
line remains a separate unresolved condition. T is retained: its
old value-two reply does not exclude its own value one. I was
already excluded from one by its old actual terminal-zero reply.
No R equality is claimed. If established separately, R=2 would
still close H's no-two obligation by H's actual final deletion.

### 29.5 Scope and next work

For odd d>=5, the original parent retains thirteen closed no-two
rows and exactly five open: D3,D4,D5,M23,M45. At d=3 original D7
is additionally open, giving twelve closed and six open. None was
removed in this continuation. The parent equality, general Q
exclusion, exact Q=3 and staircase formula remain unproved.

Continue Q from the direct H endpoint/O/R conditions or the precise
R equivalence above, reusing the new short supports. Do not retry
A=1, Bgap!=1 or Cgap!=1 on this odd domain: each is now refuted.
The O terminal candidate (1,1,1,0,0,1,d,1,0) remains unproved.

The [new review record](../audit/CRIM4_Q_D4_SHORT_INTERFACE_REVIEW.md)
binds the three frozen manuscripts, separate Reviewer and fresh
Verifier decisions, actual execution failures and the publication
scope. Symbolic named one-step tables, exact affine collisions,
literal conjugations and replies, exact finite-state identities and
explicit decreasing mex inductions were used. No SG evaluation,
recursive game expansion, parameter sweep, old checker/test/certificate
or CI was run. This is not CRIM Lean formalization.

The root HANDOFF and current plan are synchronized in this publication.
PR #5 remains Draft; main and the base remain unchanged.



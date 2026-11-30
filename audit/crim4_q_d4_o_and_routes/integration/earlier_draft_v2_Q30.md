## 30. O has a proved one-valued reply; the reported false routes are retired (1 December 2026)

The starting remote research head was
[629f240](https://github.com/hang4309/open-math-research/commit/629f24039300527772a9952a8ee9517f85623701).
Its preceding D4 and short-gap packages were already published and were
not submitted again. This continuation adds five separately reviewed
mathematical objects and corrects the current route navigation after
public audit issues [#16](https://github.com/hang4309/open-math-research/issues/16)
and [#17](https://github.com/hang4309/open-math-research/issues/17).

**Current direct target:** prove G(H_d)!=2 for the original D4 child
H_d=(1,1,1,0,1,1,d,1,1), for odd d>=3. The universal proposals H=1,
R=2 and the M45 reply L^{M45}=2 are retired from the work plan on the
basis of the explicitly external finite counterexample reports below.
Their accepted conditional identities are retained as diagnostic facts.
No external positive value is promoted to an independently proved
infinite theorem. Original D4 remains open.

### 30.1 A new unconditional O-terminal theorem

For every odd d>=3 put

$$O_d=(1,1,1,0,0,1,d,1,1),\qquad
T^O_d=(1,1,1,0,0,1,d,1,0).$$

The new [O-terminal proof](CRIM4_Q_D4_O_TERMINAL_REPLY.md) proves

$$\boxed{G(T^O_d)=1,\qquad G(O_d)\ne1.}$$

The actual single move is O_d --D9--> T^O_d. The five narrow supporting
families all have value one:

$$\begin{aligned}
Z_0&=(2,0,0,0,1,d,0),&Z_1&=(3,0,0,1,d,0),\\
F_0&=(2,0,0,0,1,d,1,0),&F_1&=(3,0,0,1,d,1,0),\\
E&=(2,1,0,0,d+1,1,0).
\end{aligned}$$

The six complete support/T^O tables have 68 raw operations and 48
distinct rows. Z_0 and Z_1 have only P children. The sole non-P rows
of F_0 and F_1 reply to Z_0 and Z_1, respectively; E's sole non-P row
reaches the accepted Wj=(2,1,0,0,d,1)=1. T^O's four non-P rows have
actual replies to accepted Cgap=1, F_0, F_1 and E. All other children
are zero by complete seed/EE/tail identities. The exact proof uses
neither a positive value inferred from DFA rejection nor an unproved
small-parameter base; d=3 lies in every stated source domain.

This proves O!=1, not O=2. It supplies the value-one option that any
future complete mex proof of O=2 would need. If O=2 were proved
independently, H's actual D5 child O would directly give H!=2.
No such O equality or H exclusion is asserted here.

### 30.2 R and S are now sharper conditional descriptions

The [R note](CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md) proves
E^R_d!=1 for odd d>=3 by its actual D7 reply to the accepted FiveEven
B family at c=d+1>=4. It proves C^R_d!=1 only for odd d>=5, by M34
to the accepted five-left even interface at c=d-1>=4.
At d=3 that target has c=2, outside the theorem; C^R_3 is retained.
Every inequality here refers to the displayed family's Grundy value.

With the exact tuples from Section 29.4, define the logical predicates

$$W_d:\ G(M^R_d)=1\ \lor\ G(T^R_d)=1\qquad(d\ge5\text{ odd}),$$
$$W_3:\ G(C^R_3)=1\ \lor\ G(M^R_3)=1\ \lor\ G(T^R_3)=1.$$

The complete accepted R table has an actual zero option, so

$$G(R_d)\ne1\iff W_d.$$

The separate R=2 identity still additionally requires all four
inequalities G(C^R_d),G(M^R_d),G(I_d),G(E^R_d)!=2. None is removed
by the new no-one facts. These statements do not show W_d true and
do not recommend R=2 as a universal target after issue #17.

The [S endpoint note](CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md) uses
S_d=S^{end}_d=(1,1,0,1,1,d,1,1) and

$$\begin{aligned}
P^S_d&=(1,0,1,1,d,1,1),&C^S_d&=(1,1,0,1,1,d-1,1,1),\\
E^S_d&=(1,1,0,1,d+1,1,1),&Z^S_d&=(1,1,0,1,1,d,2),\\
Q^S_d&=(1,0,0,1,d,1,1),&J^S_d&=(1,0,1,1,d,0,1).
\end{aligned}$$

The superscript S keeps its local P/Q/J distinct from the general Q
module and earlier P/Q families. Its complete two tables prove

$$G(S_d)=1\iff
G(P^S_d),G(C^S_d),G(E^S_d),G(Z^S_d)\ne1,$$
$$G(P^S_d)=1\iff G(Q^S_d)\ne1\ \land\ G(J^S_d)\ne1.$$

No remaining condition is discharged. In particular J^S!=2 does not
imply J^S!=1, and A>=3 only removes S's drop child as a one-valued
option. Seven actual replies, three exact OAE prefixes and the source
Theta at c=d+1>=4 justify the exclusions; none calls c>=4 at c=2.

Combining the independent O theorem with the old complete H table
and these conditional formulas gives only

$$G(H_d)=1\iff G(S_d)\ne1\ \land\ W_d,$$

with W_3 as defined above at d=3. Substituting the S formulas is valid
but does not establish either conjunct. This is a retained diagnostic
identity, not the current proof objective and not an equivalence for H!=2.

### 30.3 Audit reports and the three different L symbols

The following numbers are **reported by the external Claude audit**
at checkpoint 629f240. This continuation read the issues but did not
run SG recursion to reproduce their values. They are not premises of
the accepted O/R/S mathematics.

| External report | Exact tuple and finite odd parameters | Reported value | Navigation action |
|---|---|---:|---|
| #16 | L^{M45}_d=(1,1,1,2,1,d,1), d=3,5,7,9 | 5 | Retire the universal terminal-reply target L^{M45}=2 |
| #17 | R_d=(1,1,1,0,1,1,d,1), odd d=3 through 15 | 1 | Retire the universal target R=2 |
| #17 | H_d=(1,1,1,0,1,1,d,1,1), odd d=3 through 13 | 3 | Retire the universal target H=1; retain direct H!=2 |

If the reported finite values hold, even one listed parameter refutes
the corresponding universal target. The issues do not refute the
conditional equivalences: false left and right sides are consistent.
They do not establish any all-d positive formula, and #17 explicitly
did not audit the original-parent accounting.

The source-text naming ambiguity was independently confirmed and is
corrected in Sections 22.3, 24 and 27 and the companion status headers:

| Qualified symbol | Exact tuple | Current accepted mathematical status |
|---|---|---|
| L^{M45}_d | (1,1,1,2,1,d,1) | No exact value proved here; external finite report refutes the proposed universal value two |
| L^{M12}_d | (2,1^4,d,1,1) | Exactly one, every odd d>=3, accepted Section 24 |
| L^{M34}_d | (1,1,2,1,1,d,1,1) | Exactly one, every odd d>=3, accepted Section 27 |

Frozen companion mathematical bodies keep their explicitly local
notation; their new headers provide this cross-reference. Likewise
original D4's H is distinct from the already proved D6 family
(1^5,0,d,1,1)=1. That D6 theorem is not retracted.

### 30.4 Two bounded value-two investigations give explicit stopping points

The [O value-two reduction](CRIM4_Q_D4_O_TWO_REDUCTION.md) expands
only the named O table for the proposed direct H reply. Its sixteen
operations give fourteen different children, with only
M34=M45=M56 coinciding. D1 and drop are zero; D9 is the accepted
T^O=1. Thus G(O_d)>=2 for every odd d>=3.

The common zero-merge child is

$$J^O_d=(1,1,1,0,1,d,1,1)
\xrightarrow{M34}(1^4,d,1,1)=X_d(4,2)=2,$$

so that child avoids two. It is distinct from the five-left I_d
below. The ten remaining pointwise no-two atoms are the central
D7 child and the nine rows

$$D2,D3,D6,D8,M12,M23,M67,M78,M89,$$

with their exact tuples in the O note. No listed noncentral atom
has been discharged. The actual fixed base is

$$O_1=(1,1,1,0,0,1,1,1,1)\cong X_3(4,2),\qquad G(O_1)=2.$$

The central child C^O_d=(1,1,1,0,0,1,d-1,1,1) can decrement its
seventh coordinate to O_(d-2). This unconditionally excludes two
from C^O_3, but only conditionally does so for larger d. Consequently
O_3=2 is equivalent to the nine noncentral exclusions at d=3;
and the universal O_d=2 statement is equivalent to those nine
exclusions for **all** odd d>=3, using strictly decreasing induction
from the displayed O1 base. The latter global equivalence does not
remove the central condition at an arbitrary d without its smaller
O premise. Neither side of the universal equivalence is established.

A shorter right-side proposal K_d=(1,1,1,0,0,1,d) has a different
base: K1 is conjugate to (1,1,3,1,1), whose M45 child is the accepted
(1,1,3,2)=2. Hence K1!=2. This blocks that proposed value-two
starting point; it neither refutes K_d=2 on odd d>=3 nor proves
any needed K value.

The separate [five-left I reduction](CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md)
uses I_d=(1^5,d,1). Its fourteen distinct children include an actual
zero at D1 and the accepted value one (1^5,d,0) at D7, so I_d>=2.
For odd d>=5 its exact remaining criterion is

$$\begin{aligned}
G(I_d)=2\iff{}&G(U^I_d),G(V^I_d),G(W^I_d)\ne2,\\
U^I_d&=(1,0,1,1,1,d,1),\\
V^I_d&=(2,1,1,1,d,1),\\
W^I_d&=(1,1,2,1,d,1).
\end{aligned}$$

At d=3 one must additionally retain
G(1,1,1,1,1,2,1)!=2, the actual D6 child. The old even five-left
interface at c>=4 cannot be called at c=2. None of these residual
conditions is proved. An eventual I=2 proof would exclude two
from L^{M45} via its D4 and from R via its M34 or M45, but this
conditional consequence is not an established analytic refutation
of either candidate. In particular no new exact R value follows.

These bounded investigations preserve the actual next obstacles;
they do not replace external finite reports with unproved all-d
claims or close any original-parent row.

### 30.5 Exact remaining work and publication scope

For X_d(6,2), odd d>=5, the thirteen accepted no-two exclusions remain
closed and exactly D3,D4,D5,M23,M45 remain open. At d=3 original D7
is additionally open: twelve closed and six open. This continuation
closes no additional original-parent row. The parent equality, general
Q exclusion, exact Q=3 and staircase formula remain unproved.

Continue only Q. For D4, seek a complete symbolic value-two proof for
one actual H child, starting with the exact O residual in Section 30.4;
its value-one witness and true O1 base alone are insufficient. Other child candidates
listed in #17 also remain external suggestions. For original M45,
seek a direct exclusion or another rigorously supported reply; do not
resume the retired L^{M45}=2 target. The accepted short-gap values
Bgap=Cgap=1 and A>=3 remain available.

The [review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md)
binds five frozen manuscripts, separate Reviewer and fresh-context
Verifier reports, actual execution records, the external status check
and the publication-only byte checks. Conditional results remain
conditional. No SG evaluator, recursive game tree, parameter sweep,
old mathematical test/certificate or CI was run. PR #5 remains Draft;
no merge, main modification or base synchronization is part of this work.

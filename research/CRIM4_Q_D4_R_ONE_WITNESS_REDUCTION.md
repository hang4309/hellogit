# Q: the R one-witness search has two candidates, with an explicit d=3 exception

**Status:** independently reviewed and independently verified for the exact stated scope. See the [separate review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). The frozen mathematical body below is preserved. The equivalences remain conditional and do not establish any unresolved witness or original D4. External issue [#17](https://github.com/hang4309/open-math-research/issues/17) reports finite counterexamples to the universal H=1/R=2 goals; those goals are retired from current navigation. Its SG numbers were not independently recomputed here.

**Fixed accepted input:** `629f24039300527772a9952a8ee9517f85623701`
in `hang4309/open-math-research`, branch `crim4-staircase-sg-20261129`.

For odd d>=3 use the exact original-D4 notation

$$\begin{aligned}
H_d&=(1,1,1,0,1,1,d,1,1),&R_d&=(1,1,1,0,1,1,d,1),\\
S^{end}_d&=(1,1,0,1,1,d,1,1),&A_d&=(1,1,0,1,1,d,1),\\
C^R_d&=(1,1,1,0,1,1,d-1,1),&M^R_d&=(1,2,0,1,1,d,1),\\
I_d&=(1,1,1,1,1,d,1),&E^R_d&=(1,1,1,0,1,d+1,1),\\
T^R_d&=(1,1,1,0,1,1,d).
\end{aligned}$$

The superscript R distinguishes these rows from the short Cgap family
and from the different O-terminal target called T5 in its companion.

Two literal replies to existing value-one theorems give

$$\boxed{G(E^R_d)\ne1\quad(d\ge3\text{ odd}),\qquad
G(C^R_d)\ne1\quad(d\ge5\text{ odd}).}\tag{1}$$

Consequently the complete accepted R table gives the exact equivalence

$$\boxed{G(R_d)\ne1\iff G(M^R_d)=1\ \text{or}\ G(T^R_d)=1
\quad(d\ge5\text{ odd}).}\tag{2}$$

At the exceptional least parameter the exact statement retained is

$$\boxed{G(R_3)\ne1\iff G(C^R_3)=1\ \text{or}\ G(M^R_3)=1
\ \text{or}\ G(T^R_3)=1.}\tag{3}$$

These are conditional equivalences, not proofs that any remaining
candidate equals one. In particular they assign no exact value to R,
H, either remaining candidate or the original parent.

## 1. Exact accepted contracts

The fixed sources were retrieved by `git show` at the accepted commit,
matched to working bytes, and read for the following exact statements.

| Input | Exact source, statement and domain |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: positive-coordinate decrement, leading-zero trimming only, adjacent merge and final deletion; internal and trailing zeros remain. |
| Complete R table | `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Sections 2-3: fourteen different successors, eight with value zero and the six named rows A,C^R,M^R,I,E^R,T^R, for odd d>=3. |
| FiveEven interface | `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, equation (1): G(1^5,c,1)=1 for even c>=4. |
| FiveEven terminal B | The same note, Section 4.2 and equation (4): G(1,1,1,0,1,c,0)=1 for even c>=4. |
| Odd I obstruction | `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`, equation (2): G(I_d)!=1 for odd d>=3, by its actual terminal-zero reply. |
| A lower bound | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, equation (1): G(A_d)>=3 for odd d>=3. The independently accepted Cgap manuscript also supplies a separate proof. |
| Existing T exclusion | Original-D4 Sections 1-3: T^R_d has a D1 reply to (1,1,0,1,1,d)=2, so T^R_d!=2 for odd d>=3. |

The first seven contracts are already published at the fixed input.
The later application to H alone uses the separately frozen new O
manuscript, as explicitly stated in Section 5. None of (1)-(4) below
depends on that new companion.

## 2. The E row is excluded from one on the entire odd domain

The seventh coordinate of E^R_d is a positive 1. Its literal decrement is

$$
(1,1,1,0,1,d+1,1)\xrightarrow{D7}(1,1,1,0,1,d+1,0).
$$

The target is exactly the accepted FiveEven terminal B at c=d+1.
For odd d>=3, c is even and c>=4. Thus the target has value one,
which excludes value one from E^R_d. In particular d=3 reaches
the actual allowed c=4 target. No new terminal-zero rule or prefix
lifting theorem is being assumed.

This reply does not exclude E^R_d from two. Its no-two requirement
in the separate R=2 route remains open.

## 3. The C row is excluded from one for odd d>=5

Merge the third and fourth coordinates of C^R_d, namely 1 and 0:

$$
(1,1,1,0,1,1,d-1,1)\xrightarrow{M34}
(1,1,1,1,1,d-1,1).
$$

The result is the accepted FiveEven interface at c=d-1. For odd
d>=5, this is an even c>=4 and its exact value is one. Hence
G(C^R_d)!=1 on that domain.

At d=3 the same legal edge reaches `(1,1,1,1,1,2,1)`, whose
parameter is c=2. The cited interface theorem starts at c=4.
This manuscript does not extend it to c=2 or assign a value there.
Accordingly C^R_3 remains a possible one-witness in (3).

As with E, the new no-one assertion for C does not resolve its
separate no-two requirement. An option of value one can coexist
with a parent value of two.

## 4. Exact consequences for R, keeping one and two distinct

The accepted full R table already contains zero, for instance its
D2 child is `(1,0,1,0,1,1,d,1)=0`. The other seven zero rows
cannot supply a one-witness. Therefore the defining mex rule gives

$$G(R_d)=1\iff\text{none of its six named nonzero rows has value one}.$$

For all odd d>=3, A>=3 and I!=1 were already known, and Section 2
adds E^R!=1. For odd d>=5, Section 3 also adds C^R!=1. Thus

$$G(R_d)=1\iff G(M^R_d)\ne1\ \text{and}\ G(T^R_d)\ne1
\quad(d\ge5\text{ odd}).$$

Negating this equivalence gives (2). At d=3 the same argument
retains C^R_3 as a third possible one-witness and gives (3).
The zero witness is essential to these equivalences; this is not
the invalid general inference that the absence of a one option
alone forces mex one.

The previously accepted R=2 equivalence has four distinct no-two
requirements. Define their conjunction

$$\mathcal N_d:\quad
G(C^R_d)\ne2,\quad G(M^R_d)\ne2,\quad
G(I_d)\ne2,\quad G(E^R_d)\ne2.$$

The old A!=2 and T^R!=2 exclusions remain valid; eight zero options
are already present. Removing only the newly excluded one candidates
from its independent witness condition gives

$$\boxed{G(R_d)=2\iff\mathcal N_d\ \text{and}\
\bigl(G(M^R_d)=1\ \text{or}\ G(T^R_d)=1\bigr)
\quad(d\ge5\text{ odd}).}\tag{4a}$$

At d=3 the precise version is

$$\boxed{G(R_3)=2\iff\mathcal N_3\ \text{and}\
\bigl(G(C^R_3)=1\ \text{or}\ G(M^R_3)=1\ \text{or}\ G(T^R_3)=1\bigr).}\tag{4b}$$

No conjunct of the four-condition no-two requirement has been removed.
In particular I!=1 says nothing about I!=2. T^R remains in both
witness sets, because its old reply of value two excludes only two.

## 5. Conditional integration of the separately proved O reply

The new companion `CRIM4_Q_D4_O_TERMINAL_REPLY.md` is frozen at
SHA-256

`50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`.

It claims, for every odd d>=3,

$$G(1,1,1,0,0,1,d,1,0)=1,\qquad
G(O_d)\ne1,\quad O_d=(1,1,1,0,0,1,d,1,1),$$

with the actual ninth-coordinate decrement from O. Its mathematical
acceptance must be independent of this note. The O proof uses only
fixed Game/DFA, accepted Cgap and Wj inputs and its own five shorter
supports; it uses neither R, S_end nor the new assertions here.

**Conditional only on separate acceptance of that O manuscript,**
the complete old H equivalence becomes

$$G(H_d)=1\iff G(S^{end}_d)\ne1\ \text{and}\ G(R_d)\ne1.$$

Substitution of (2)-(3) therefore yields

$$\boxed{G(H_d)=1\iff G(S^{end}_d)\ne1\ \text{and}\
\bigl(G(M^R_d)=1\ \text{or}\ G(T^R_d)=1\bigr)
\quad(d\ge5\text{ odd}).}\tag{5a}$$

For the least parameter, the retained condition is

$$\boxed{G(H_3)=1\iff G(S^{end}_3)\ne1\ \text{and}\
\bigl(G(C^R_3)=1\ \text{or}\ G(M^R_3)=1\ \text{or}\ G(T^R_3)=1\bigr).}\tag{5b}$$

Neither side has been established in this note. Equations (5a)-(5b)
are equivalences for H=1, not equivalences for the weaker original
D4 target H!=2. If their conditions were later proved, H=1 would
be one sufficient way to close that original-parent obligation.
The separate sufficient H->R=2 route remains described by (4).

## 6. Execution, scope and retained exploration

The new proof-specific executable record binds the five fixed inputs
and checks exactly the two affine one-step replies of Sections 2-3.
The bounds c=d+1>=4 and c=d-1>=4 are explicitly distinct, and the
exceptional c=2 target is not assigned a positive value.

Earlier in this continuation, two new named one-step inventories were
made for T^R and M^R. They are retained as exploration only. They
determine no positive values and are not premises of this note.
Their existence does not settle either remaining one-witness question.
No additional full R table is claimed as new mathematics here: the
accepted complete table is reused with its old exact zero/exclusion
statements and the two newly supplied replies.

No SG evaluator, SG recursion, recursive game-tree expansion, parameter
sweep, old mathematical script/test/certificate execution or CI is used.
The logical substitutions are written above in full. The author is not
the independent Reviewer or fresh Verifier of this manuscript.

Original-parent accounting remains thirteen closed/five open exclusions
for odd d>=5 (open D3,D4,D5,M23,M45), and twelve closed/six open at
d=3 with original D7 additionally open. General Q and staircase
conclusions remain unproved.

## Appendix. Fixed source bindings

| Fixed mathematical source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |

The separately frozen O manuscript is the sole new mathematical
dependency and is used only for Section 5. Its hash is given there.

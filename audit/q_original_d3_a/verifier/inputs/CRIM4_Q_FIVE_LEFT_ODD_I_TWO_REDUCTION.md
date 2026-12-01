# Q: the five-left odd interface has three residual no-two rows

**Status:** independently reviewed and independently verified for I>=2 and the exact three-condition reduction, with the additional d=3 condition. I=2, L^{M45}!=2 and R!=2 are not established. See the [review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). Its local L means the M45 reply L^{M45}=(1,1,1,2,1,d,1); its I=(1^5,d,1) differs from J^O in the O reduction. The frozen mathematical body below is preserved.

**Fixed accepted input:** `629f24039300527772a9952a8ee9517f85623701`.

For odd d>=3, set

$$I_d=(1,1,1,1,1,d,1).$$

This note performs one bounded, complete one-step analysis of I. It
does not assume any positive SG value from an external finite report.
It proves the unconditional lower bound G(I_d)>=2 and reduces the
proposed equality to three explicit no-two conditions when d>=5,
with one additional actual boundary condition at d=3.

Define

$$\begin{aligned}
U_d&=(1,0,1,1,1,d,1),\\
V_d&=(2,1,1,1,d,1),\\
W_d&=(1,1,2,1,d,1),\\
K_*&=(1,1,1,1,1,2,1).
\end{aligned}$$

The exact conclusions are

$$\boxed{G(I_d)\ge2\quad(d\ge3\text{ odd}),}\tag{1}$$

$$\boxed{G(I_d)=2\iff
G(U_d)\ne2,\ G(V_d)\ne2,\ G(W_d)\ne2
\quad(d\ge5\text{ odd}),}\tag{2}$$

and the separate least-parameter statement

$$\boxed{G(I_3)=2\iff
G(U_3)\ne2,\ G(V_3)\ne2,\ G(W_3)\ne2,\ G(K_*)\ne2.}\tag{3}$$

Each comma on the right denotes conjunction. No residual condition
is proved here. In particular I=2, L!=2 and R!=2 are **not** promoted
as completed theorems by this manuscript.

## 1. Exact accepted contracts and parameter domains

All source statements below were read as actual fixed-commit blobs.
Symbols belonging to an old note are replaced by their complete tuples
to avoid confusing different families named A, K, L or H.

| Contract | Exact accepted statement used |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: decrement a positive increment, trim only leading zeros, merge an adjacent pair, or delete the final increment. Internal and final zeros remain. |
| Zero classification | Accepted 17-state P/N DFA, initial state 0, columns E,N, accepting states {0,1,2,4,10,14,16}. Only the literal transition data in `crim4_family_automaton_check.py` are parsed; the old program is not executed. |
| Odd terminal zero | `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`, equation (1): G(1,1,1,1,1,d,0)=1 for every odd d>=3. This supplies I's actual one witness. |
| Short A lower bound | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, equation (1) and Section 5: G(1,1,0,1,1,d,1)>=3 for every odd d>=3. |
| SecondZero | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, equation (1), Section 4: G(1,1,0,1,d,1)=2 for every odd d>=3. |
| D6 short interface | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 5, equation (5): G(1,1,1,1,0,d,1)=1 for every odd d>=3. |
| Even five-left interface | `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, equation (1): G(1,1,1,1,1,c,1)=1 for even c>=4. It is used only when c=d-1 and d>=5. No c=2 claim is imported. |
| M34 short interface | `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`, equation (1), Section 6: G(1,2,1,1,d,1)=1 for every odd d>=3. |
| LastLeftMerge | `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md`, equation (1): G(1,1,2,d,1)=2 for every odd d>=3. Its separate X_d(4,2) theorem has the narrower d>=5 domain, but that separate theorem is not used here. |
| FourEvenRow | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part II, Statement: G(1,1,1,1,c)=2 for every positive even c. Here c=d+1>=4. |

The two newly accepted short-interface values in the table are the
exact tuples from their sources; no generic positive-value prefix lift
is being inferred. The old D6 and M34 proofs use neither a new I=2
assertion nor this residual reduction.

## 2. All fourteen legal operations

I has seven positive coordinates, six adjacent pairs and one final
deletion. Thus it has fourteen raw operations. They all produce
different child tuples for every odd d>=3.

| Operation in I | Exact child | DFA state | Complete information excluding value two |
|---|---|---:|---|
| D1, followed by leading-zero trimming | (1,1,1,1,d,1) | 2 | P, value 0 |
| D2 | U_d=(1,0,1,1,1,d,1) | 5 | OPEN: G(U_d)!=2 |
| D3 | (1,1,0,1,1,d,1) | 12 | At least 3 by the accepted short A bound |
| D4 | (1,1,1,0,1,d,1) | 5 | Its D1 trims to the SecondZero target (1,1,0,1,d,1)=2 |
| D5 | (1,1,1,1,0,d,1) | 12 | Exactly 1 by the accepted D6 short interface |
| D6 | (1,1,1,1,1,d-1,1) | 12 | Exactly 1 for odd d>=5 by the even five-left interface; at d=3 this is the unassigned fixed K_* |
| D7 | (1,1,1,1,1,d,0) | 12 | Exactly 1 by the accepted odd terminal-zero theorem |
| M12 | V_d=(2,1,1,1,d,1) | 5 | OPEN: G(V_d)!=2 |
| M23 | (1,2,1,1,d,1) | 12 | Exactly 1 by the accepted M34 short interface |
| M34 | W_d=(1,1,2,1,d,1) | 5 | OPEN: G(W_d)!=2 |
| M45 | (1,1,1,2,d,1) | 12 | Its D1 trims to the LastLeftMerge target (1,1,2,d,1)=2 |
| M56 | (1,1,1,1,d+1,1) | 5 | Its final deletion reaches (1,1,1,1,d+1)=2 by FourEvenRow |
| M67 | (1,1,1,1,1,d+1) | 12 | Its D1 trims to the same FourEvenRow target (1,1,1,1,d+1)=2 |
| drop | (1,1,1,1,1,d) | 14 | P, value 0 |

All reply indices refer to the displayed child. For the D4 and M45
rows, decrementing the first 1 removes exactly that leading zero;
the next coordinate is still 1. For the M67 row the same operation
removes the first of five leading ones, leaving exactly four.
The M56 row deletes its final 1; it does not decrement d+1.

A position with a value-two option cannot itself have value two.
This justifies those four one-edge exclusions without asserting the
exact value of their source child.

### Completeness and exact collisions

There are no zero coordinates in I, so D1 through D7 are exactly
all positive decrements, M12 through M67 are exactly all adjacent
merges, and drop is the last operation.

D1 has length six. D2 through D7 have length seven and differ in
their changed coordinate: D2-D5 have distinct zero positions; D6
has central positive entry d-1>=2; D7 has its final entry zero.
The six merge children and drop have length six. M12 through M45
have a 2 in different positions within the first four coordinates.
The remaining three have last two coordinates `(d+1,1)`, `(1,d+1)`,
and `(1,d)` after their common initial pattern. D1 has `(d,1)` at
its end. Since d>=3, no equality between these rows is possible.

Equivalently, solve every coordinate equation
(a_i-a'_i)d+(b_i-b'_i)=0 for two equal-length affine tuples and
intersect with odd d>=3. All 91 distinct-row pairs are unequal
on the entire domain. There is no additional collision at d=3.

## 3. The exact mex reduction

The D1 row supplies an actual zero option for every odd d>=3.
The D7 row supplies the exact accepted value-one option
(1^5,d,0). Therefore 0 and 1 are in I's option-value set, proving
(1), independently of every unresolved no-two row.

For odd d>=5, every row outside U,V,W already differs from two by
Section 2. The complete option set therefore omits two exactly
when U,V,W all omit two. Since 0 and 1 are present, the mex is two
exactly under that conjunction, proving (2).

At d=3 the same proof leaves one additional row, the actual tuple
K_*=(1,1,1,1,1,2,1). All other contract calls are within their stated
domains. Keeping the K_* condition rather than replacing it with an
unsupported value proves (3).

The equivalent negative forms are

$$G(I_d)\ne2\iff 2\in\{G(U_d),G(V_d),G(W_d)\}
\quad(d\ge5\text{ odd}),$$

and

$$G(I_3)\ne2\iff
2\in\{G(U_3),G(V_3),G(W_3),G(K_*)\}.$$

If a value-two residual is present, the actual options include
0,1,2 and hence G(I)>=3. No one of those residual values is known
to be two or to avoid two in this manuscript.

## 4. The d=3 domain obstruction is a distinct fixed position

The even five-left theorem starts at c=4. In the D6 row of I3 the
parameter is c=2, so the theorem cannot be substituted there. A
rejecting DFA state 12 gives no positive nimber for K_*.

K_* is not the same position as I1=S7. It has seven coordinates and
one coordinate equal to two. Decrementing that two does reach S7,
but the accepted standalone `CRIM4_Q_SIX_LEFT_EVEN_BASE.md` proves
only S7!=1 through its move to (2,1,1,1,1,1)=1; it explicitly does
not assert an exact value of S7. That exclusion is insufficient to
certify K_*!=2. No old finite SG certificate or reported S7 value is
imported to repair this boundary.

The other least-parameter substitutions are legitimate: SecondZero
and LastLeftMerge both include odd d=3; the odd terminal-zero, D6
short interface, M34 short interface and A bound all include d=3;
the FourEvenRow parameter is d+1=4.

## 5. Uniform DFA identities, not positive-value assignments

For each child use its literal word u E^(d+b) v. The next table gives
q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r, and the final state.
Because every d in the domain is 3+2m, m>=0, these are exact
all-parameter identities. No parameter sweep or positive SG
evaluation occurs.

| I row | u | q | Seed exponent 3+b | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| D1 | ENENENEN | 10 | 3 | 4 | NEN | 2 |
| D2 | ENNENENEN | 5 | 3 | 8 | NEN | 5 |
| D3 | ENENNENEN | 12 | 3 | 15 | NEN | 12 |
| D4 | ENENENNEN | 5 | 3 | 8 | NEN | 5 |
| D5 | ENENENENN | 13 | 3 | 15 | NEN | 12 |
| D6 | ENENENENEN | 3 | 2 | 9 | NEN | 12 |
| D7 | ENENENENEN | 3 | 3 | 11 | NN | 12 |
| M12 | EENENENEN | 5 | 3 | 8 | NEN | 5 |
| M23 | ENEENENEN | 12 | 3 | 15 | NEN | 12 |
| M34 | ENENEENEN | 5 | 3 | 8 | NEN | 5 |
| M45 | ENENENEEN | 12 | 3 | 15 | NEN | 12 |
| M56 | ENENENEN | 10 | 4 | 2 | NEN | 5 |
| M67 | ENENENENEN | 3 | 4 | 9 | N | 12 |
| drop | ENENENENEN | 3 | 3 | 11 | N | 14 |

Only accepting states 2 and 14 give exact zero values. The states
5 and 12 are never interpreted as nimbers. Positive values in
Section 2 are exact old theorem calls or the stated A lower bound.

## 6. What an eventual I=2 theorem would imply

For the two reported candidates

$$L_d=(1,1,1,2,1,d,1),\qquad
R_d=(1,1,1,0,1,1,d,1),$$

the actual single moves are

$$L_d\xrightarrow{D4}I_d,$$

$$R_d\xrightarrow{M34}I_d,
\qquad R_d\xrightarrow{M45}I_d.$$

These are exact identities: L's fourth coordinate is 2 and becomes 1;
R's third/fourth or fourth/fifth coordinates contain the isolated zero,
and merging either edge removes that zero and leaves five leading ones.

Thus **if** the residual conjunction in (2), or the four conditions
in (3), were established, then I would equal two and both L and R
would differ from two at that parameter. This would refute the
corresponding L=2 and R=2 candidate routes. It would not prove R=1,
nor assign another exact value to L or R.

The external finite reports motivated this bounded investigation but
were not used as premises. This note proves no numerical agreement
with those reports and makes no claim of an analytic counterexample
to either candidate without first closing the explicit residuals.

## 7. Scope and evidence boundary

Only I's one complete symbolic successor table was expanded. The
four value-two reply edges and the three L/R-to-I edges were checked
as named literal operations; no descendants of U,V,W or K_* were
expanded. The sole complete table has 14 raw operations, 14 distinct
children and 91 exact affine pair comparisons.

The dependency order is accepted old sources -> I's complete table
and 0/1 witnesses -> (1)-(3) and the conditional L/R consequence.
No unproved I, L, R, original-parent, general Q or staircase value
is a premise. No new positive-value auxiliary family is introduced.
The three residual rows, plus the d=3 boundary, are exactly what
remains after all exclusions in this bounded table have been applied;
no claim of global logical minimality is made.

Actual fixed-source commands, source hashes, executed new code,
stdout, stderr and exit codes are retained. No SG evaluator,
recursive game tree, parameter sampling/sweep, old mathematical
program/test/certificate execution, or CI was used. The author
does not issue an independent mathematical verdict; this frozen
conditional reduction requires separate review and fresh verification.

## Appendix. Fixed source-byte bindings

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md` | `8f7bb04eebcf51448a11649c41a383479cd86728712e491ef99f0a8726316e28` |
| `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md` | `4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_SIX_LEFT_EVEN_BASE.md` (boundary warning only) | `ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26` |

# Q: original D4's S endpoint has four exact value-one candidates

**Status:** independently reviewed and independently verified for the exact stated scope. See the [separate review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). The frozen mathematical body below is preserved. The equivalences remain conditional and do not establish any unresolved witness or original D4. External issue [#17](https://github.com/hang4309/open-math-research/issues/17) reports finite counterexamples to the universal H=1/R=2 goals; those goals are retired from current navigation. Its SG numbers were not independently recomputed here.

**Fixed accepted input:** `629f24039300527772a9952a8ee9517f85623701`.

Every variable d below is an arbitrary odd integer at least three.
Let

$$S_d=(1,1,0,1,1,d,1,1).$$

This is the D1 child of original D4's
H_d=(1,1,1,0,1,1,d,1,1). It is the S_end of the current handoff,
not a staircase or another earlier family denoted S.

Define the four literal children

$$\begin{aligned}
P_d&=(1,0,1,1,d,1,1),\\
C^S_d&=(1,1,0,1,1,d-1,1,1),\\
E^S_d&=(1,1,0,1,d+1,1,1),\\
Z^S_d&=(1,1,0,1,1,d,2).
\end{aligned}$$

The complete S table proves exactly

$$\boxed{
G(S_d)=1\iff G(P_d),G(C^S_d),G(E^S_d),G(Z^S_d)\ne1.
}\tag{1}$$

The right-hand side abbreviates four separate inequalities. Equivalently,

$$\boxed{
G(S_d)\ne1\iff
1\in\{G(P_d),G(C^S_d),G(E^S_d),G(Z^S_d)\}.
}\tag{2}$$

The first candidate has a further exact two-condition reduction. Set

$$Q_d=(1,0,0,1,d,1,1),\qquad J_d=(1,0,1,1,d,0,1).$$

Its complete table proves

$$\boxed{G(P_d)=1\iff G(Q_d)\ne1\ \text{and}\ G(J_d)\ne1.}\tag{3}$$

Consequently (2) can also be written

$$\boxed{\begin{split}
G(S_d)\ne1\iff{}&
\bigl(G(Q_d)\ne1\ \text{and}\ G(J_d)\ne1\bigr)\\
&\text{or }G(C^S_d)=1\text{ or }G(E^S_d)=1\text{ or }G(Z^S_d)=1.
\end{split}}\tag{4}$$

None of the alternatives in (2) or (4) is established here. These are
complete conditional mex statements, not a positive value assigned to S
or P. In particular, original D4's S no-one obligation remains open.

## 1. Exact accepted contracts

All inputs are the actual source bytes at the fixed commit above.
The published U1/U2/Cgap conclusions are already accepted there. Only
U2's A lower bound is needed in the new tables below.

| Name | Exact accepted statement and domain used |
|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1-2: decrease a positive coordinate by one, trimming only leading zeros; merge any adjacent coordinates; or delete the final coordinate. Internal and final zeros remain. |
| OldY | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Theorem 3: G(mu meld (d,1^n,0))=1 when mu is OAE, d>=3 is odd and n>=1 is odd. Every call here uses exactly n=1 and one of three explicitly checked prefixes below. |
| A bound | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, equation (1) and Section 5: G(A_d)>=3 for A_d=(1,1,0,1,1,d,1), every odd d>=3. No exact A value is imported. |
| FirstZero | `CRIM4_Q_FIRST_ZERO_LAST_REPLY.md`, equation (1): G(1,0,1,1,d,1)=2 for every odd d>=3. |
| D6V | `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, equation (1) and Section 3: G(1,0,1,0,d,1,0)=1 for every odd d>=3. |
| D4V2 | `CRIM4_Q_D4_TERMINAL_SUPPORTS.md`, stated result and Section 3: G(1,0,2,d,1,0)=1 for every odd d>=3. |
| Theta | `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, Section 3, equation (3): G(1,0,1,1,c,0)=1 for even c>=4. The only call is c=d+1>=4. Its source explicitly restricts all Section 2-5 parameters to even c>=4. |
| DFA | The accepted 17-state P/N theorem, with transitions read from the literal data in `crim4_family_automaton_check.py`. Start state 0, columns E,N, accepting states {0,1,2,4,10,14,16}. Rejection is used only for a nonzero label, never for a positive nimber. |

### Three precise OldY calls

The OAE definition requires every odd-indexed top-to-bottom row length
and every odd-indexed left-to-right column height to be even. The three
prefixes used here satisfy that definition directly:

| Prefix mu | Top-to-bottom row lengths | Left-to-right column heights | Exact SG-1 target |
|---|---|---|---|
| (2,0,1,1) | (4,3,2,2) | (4,4,2,1) | D_d=(2,0,1,1,d,1,0) |
| (1,1,1,1) | (4,3,2,1) | (4,3,2,1) | F_d=(1,1,1,1,d,1,0) |
| (1,1) | (2,1) | (2,1) | T_d=(1,1,d,1,0) |

Thus G(D_d)=G(F_d)=G(T_d)=1 on the complete odd d>=3 domain.
The prefix check is not inferred from its DFA state. No arbitrary
positive-value preservation under an OAE prefix is claimed.

## 2. Complete S_end table

S has seven positive coordinates, seven adjacent merges, and drop:
fifteen raw operations. Only M23=M34 coincide, leaving fourteen
distinct successors.

| Operation(s) in S | Exact child | DFA state | Complete known information |
|---|---|---:|---|
| D1 | P_d=(1,0,1,1,d,1,1) | 5 | OPEN value-one candidate; exact reduction in Section 3 |
| D2 | (1,0,0,1,1,d,1,1) | 14 | P, value 0 |
| D4 | (1,1,0,0,1,d,1,1) | 14 | P, value 0 |
| D5 | (1,1,0,1,0,d,1,1) | 14 | P, value 0 |
| D6 | C^S_d=(1,1,0,1,1,d-1,1,1) | 9 | OPEN value-one candidate |
| D7 | (1,1,0,1,1,d,0,1) | 14 | P, value 0 |
| D8 | (1,1,0,1,1,d,1,0) | 9 | Its M12 reaches D_d=(2,0,1,1,d,1,0)=1 by OldY |
| M12 | (2,0,1,1,d,1,1) | 8 | Its D7 reaches the same D_d=1 by OldY |
| M23,M34 | (1,1,1,1,d,1,1) | 8 | Its D7 reaches F_d=(1,1,1,1,d,1,0)=1 by OldY |
| M45 | (1,1,0,2,d,1,1) | 14 | P, value 0 |
| M56 | E^S_d=(1,1,0,1,d+1,1,1) | 9 | OPEN value-one candidate |
| M67 | (1,1,0,1,1,d+1,1) | 14 | P, value 0 |
| M78 | Z^S_d=(1,1,0,1,1,d,2) | 9 | OPEN value-one candidate |
| drop | A_d=(1,1,0,1,1,d,1) | 12 | At least 3 by the accepted A bound, hence not 1 |

Every reply index in the final column is local to that displayed child.
In particular the D8 child has eight coordinates; M12 merges its first
two ones and leaves exactly the seven-coordinate D target. The M12
and M23/M34 children already have seven coordinates; their final
coordinate decrement is D7 and retains a final zero.

The table has six zero rows. Four other rows have complete exclusions
of value one. Exactly the four displayed candidates remain. Therefore
the option set contains zero and omits one if and only if all four
candidate values differ from one. This proves (1), and its negation
gives (2). The logical direction in (2) requires a candidate to have
value one; merely showing that it has a value-one reply would give the
opposite information about that candidate.

### Distinctness and the least parameter

The length-eight decrement children have different zero coordinates
or the distinct positive central entry d-1. The length-seven children
are distinguished successively by their first, second, third, fourth,
and fifth coordinates, except for the final three with prefix
(1,1,0,1,1). Those have respectively `(d+1,1)`, `(d,2)`, and `(d,1)`
as their last two coordinates. In these length-seven rows the parameter
entries are d or d+1, so neither collapses to one or two and no additional
equality occurs. M23=M34 is the sole
duplicate group. The exact affine equations give the same conclusion
at d=3; the unresolved C^S row retains its actual central entry 2.

## 3. Complete table for the first candidate P

P_d=(1,0,1,1,d,1,1) has six positive decrements, six merges, and
drop: thirteen raw operations. Only M12=M23 coincide, leaving twelve
different children.

| Operation(s) in P | Exact child | DFA state | Complete known information |
|---|---|---:|---|
| D1, with the two leading zeros trimmed | (1,1,d,1,1) | 8 | Its D5 reaches T_d=(1,1,d,1,0)=1 by OldY |
| D3 | Q_d=(1,0,0,1,d,1,1) | 8 | OPEN exclusion of value one |
| D4 | (1,0,1,0,d,1,1) | 8 | Its D7 reaches the accepted D6V target (1,0,1,0,d,1,0)=1 |
| D5 | (1,0,1,1,d-1,1,1) | 2 | P, value 0 |
| D6 | J_d=(1,0,1,1,d,0,1) | 8 | OPEN exclusion of value one |
| D7 | (1,0,1,1,d,1,0) | 2 | P, value 0 |
| M12,M23 | (1,1,1,d,1,1) | 14 | P, value 0 |
| M34 | (1,0,2,d,1,1) | 8 | Its D6 reaches the accepted D4V2 target (1,0,2,d,1,0)=1 |
| M45 | (1,0,1,d+1,1,1) | 2 | P, value 0 |
| M56 | (1,0,1,1,d+1,1) | 8 | Its D6 reaches Theta_(d+1)=(1,0,1,1,d+1,0)=1, with even d+1>=4 |
| M67 | (1,0,1,1,d,2) | 2 | P, value 0 |
| drop | (1,0,1,1,d,1) | 5 | Exactly 2 by the accepted FirstZero theorem |

The first child has five coordinates, so its final decrement is D5.
The D4 child has seven coordinates, and its final decrement is D7.
The M34 and M56 children have six coordinates, and their final
decrements are D6. Each indicated edge is one legal operation.

Five rows are zero. Five other rows already avoid one. Thus the
complete mex is one exactly when Q and J both avoid one, proving (3).
If either Q or J has value one, this same complete table contains
0,1,2 and proves G(P)>=3. In particular, the old no-two result for P
is consistent with both alternatives and does not decide between them.

The first-decrement child has length five. The other decrements have
length seven and are separated by their changed coordinates. Among
the length-six children, the first-three-coordinate pattern separates
the all-one-prefix and merged-two rows; M45 then has fourth entry
d+1>=4, while the remaining same-prefix rows have distinct shifted
parameter or final coordinate. Hence no extra collision occurs for
any odd d>=3, including the least parameter.

The D6 child J can merge its last internal zero with a neighbour to
reach the accepted value-two FirstZero target. That proves J!=2,
as its old source already records. It **does not** prove J!=1.
Likewise no value is supplied for Q by its rejecting DFA state.

## 4. Full-domain finite-state identities

For each row write its canonical boundary word as u E^(d+b) v.
The profiles below record q=delta(0,u), r=delta(q,E^(3+b)),
delta(r,EE)=r, and s=delta(r,v). Since d=3+2m for arbitrary m>=0,
this proves each state for the entire domain. No d is sampled as
evidence of a positive value. The accepting states relevant here are
2 and 14; all other displayed states only label nonzero positions.

### S profiles

| Row | u | q | Seed exponent 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNENEN | 5 | 3 | 8 | NENEN | 5 |
| D2 | ENNNENEN | 3 | 3 | 11 | NENEN | 14 |
| D4 | ENENNNEN | 3 | 3 | 11 | NENEN | 14 |
| D5 | ENENNENN | 9 | 3 | 11 | NENEN | 14 |
| D6 | ENENNENEN | 12 | 2 | 12 | NENEN | 9 |
| D7 | ENENNENEN | 12 | 3 | 15 | NNEN | 14 |
| D8 | ENENNENEN | 12 | 3 | 15 | NENN | 9 |
| M12 | EENNENEN | 2 | 3 | 4 | NENEN | 8 |
| M23,M34 | ENENENEN | 10 | 3 | 4 | NENEN | 8 |
| M45 | ENENNEEN | 9 | 3 | 11 | NENEN | 14 |
| M56 | ENENNEN | 12 | 4 | 12 | NENEN | 9 |
| M67 | ENENNENEN | 12 | 4 | 12 | NEN | 14 |
| M78 | ENENNENEN | 12 | 3 | 15 | NEEN | 9 |
| drop | ENENNENEN | 12 | 3 | 15 | NEN | 12 |

### P profiles

| Row | u | q | Seed exponent 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENEN | 10 | 3 | 4 | NENEN | 8 |
| D3 | ENNNEN | 10 | 3 | 4 | NENEN | 8 |
| D4 | ENNENN | 2 | 3 | 4 | NENEN | 8 |
| D5 | ENNENEN | 5 | 2 | 5 | NENEN | 2 |
| D6 | ENNENEN | 5 | 3 | 8 | NNEN | 8 |
| D7 | ENNENEN | 5 | 3 | 8 | NENN | 2 |
| M12,M23 | ENENEN | 3 | 3 | 11 | NENEN | 14 |
| M34 | ENNEEN | 2 | 3 | 4 | NENEN | 8 |
| M45 | ENNEN | 5 | 4 | 5 | NENEN | 2 |
| M56 | ENNENEN | 5 | 4 | 5 | NEN | 8 |
| M67 | ENNENEN | 5 | 3 | 8 | NEEN | 2 |
| drop | ENNENEN | 5 | 3 | 8 | NEN | 5 |

All source domains also include d=3: OldY, D6V, D4V2 and FirstZero
are used at the unchanged odd d; Theta is used only at d+1>=4.
The d-1=2 central rows in both tables are handled by their own exact
DFA seed or left explicitly unresolved, never by an out-of-domain
positive-value theorem. No induction or unproved d=1 base is needed.

## 5. Scope, dependency direction, and retained exploration

The exact proof uses only the old accepted contracts -> the two
complete tables -> equivalences (1)-(4). No value of S, P, Q, J,
C^S, E^S, Z^S, original H/D4, R, or the original parent is assumed.
The accepted A lower bound closes only S's drop row. It does not
supply a value-one reply from S.

The original accepted H equivalence still needs S!=1, O!=1 and R!=1.
This note replaces its S requirement by (2), or by the more expanded
(4). It does not discharge the S requirement or either other H row.
No original-parent open obligation is removed by this note alone.

The promoted finite objects are the S and P tables: 15+13 raw
operations, 14+12 distinct successors, and 91+66 exact distinct-row
affine comparisons. Seven literal reply edges and three exact OAE
prefix checks are separately recorded. The author additionally
inspected only one named complete even table,
(1,1,0,1,c,1,1) for even c>=4; it remains exploration and is not
assigned a value in this proof.

A possible route through J's D1 child (1,1,d,0,1) was considered but
not completed. The accepted even S2-prefix F theorem used in such a
route has c>=4; substituting the predecessor c=d-1 at d=3 would give
c=2, outside that domain. No theorem or positive value was promoted
from this suggestion. Other short support suggestions were left
unproved instead of expanding a recursive game tree or guessing a
base value. The two unresolved P rows remain explicitly unresolved.

The evidence preserves a source-navigation failure: the first guessed
Cgap filename ended in `CGAP_ONE.md`, and `git show` returned exit 128.
The current handoff identified `CGAP_OBSTRUCTION.md`; that correct
file was then read and matched to the supplied hash. No mathematical
assertion was based on the missing path. This unused source read does
not count as a mathematical validation object.

Only new, explicitly named one-step inventories, exact affine
equalities, literal DFA AST data and seed/EE identities, direct OAE
row/column checks, and one-edge reply checks were executed. There was
no SG evaluator, recursive game tree, parameter sweep, old mathematical
program/test/certificate execution, or CI. Actual commands, executed
sources, stdout, stderr and exit records are retained. Author
bookkeeping is not independent mathematical certification.

## Appendix. Source bindings at the fixed accepted commit

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_FIRST_ZERO_LAST_REPLY.md` | `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a` |
| `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` |
| `CRIM4_Q_D4_TERMINAL_SUPPORTS.md` | `4e6ac4192d119a944fd372c759c36623fffd211910c5625dd5b23393c5890031` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` (contextual H equivalence) | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |

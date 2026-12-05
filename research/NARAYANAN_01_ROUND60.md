# Narayanan round 60: ordinary C4 plus actual directed C18

Date: 2026-12-05 (UTC+8). Research branch only.

The fixed conjecture is unchanged:
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)
\]
for every simple undirected graph with symmetric 0/1 weights, where
\(H\) counts directed Hamilton vertex permutations, reversals separately,
without a closing-edge requirement, and \(F=\overline G\).
**The arbitrary-\(n\) conjecture remains OPEN.**

## 1. R60 result and exact boundary

**Theorem 60.1 (ordinary C4 plus one actual directed C18).** On the
same R50+x twelve-core graph and R51 selected-support family, with
the original \(K\ge1\) gate and complete \(W\)-normalization, the
complete actual source union with residual even profile \(\{4,18\}\)
has a simultaneous legal nonnegative unit-row, column-at-most-one
table. The C4 is an actual directed cycle wholly in the ordinary
clique \(O\), not an induced C4. The C18 is an actual directed
18-cycle. All originally qualified directions and their complete
\(W\)'s are retained.

The complete physical ordinary-root receiver obeys
\[
C\le\frac29,\qquad L\le\frac{27}{61},\qquad
\Delta\le\frac23L,
\]
and hence
\[
H+\Delta\le
\frac29+\frac53\frac{27}{61}
=\boxed{\frac{527}{549}<1}.
\]
The exact margin is \(22/549\). The inherited R52 short-row repair
remains on core-singleton receivers and retains its own actual
four-missing-direction reserve. This closes the auxiliary \(\{4,18\}\)
profile only; it does not prove the arbitrary-graph conjecture.

## 2. Fixed-core lemma for the all-core \(c=6,m=3,g=0\) case

Use the unchanged twelve-core F-edge set and the six induced core C5
supports
\[
\begin{aligned}
T&=(0,8,7,9,10),&
U&=(4,5,6,10,9),\\
V&=(5,6,10,9,7),&
W&=(6,8,7,9,10),\\
X_1&=(4,5,x,10,9),&
X_2&=(5,7,9,10,x),
\end{aligned}
\]
where \(x=11\). The exact checker verifies that these are all six
induced C5 vertex sets in the fixed core.

Let \(S\) be the six core vertices on \(Q\), and let
\(T_0=\{0,\ldots,11\}\setminus S\) be the six core matching endpoints.
If an all-core pool has positive old occupation, some selected support
\(U\) meets \(S\) in exactly one vertex \(v\); its other four vertices
are the endpoints of the two deleted core matching pairs. This is a
necessary condition, not a sufficient characterization, so checking
every six-subset satisfying it is conservative.

For \(v\in S\), put
\[
d_v=|N_F(v)\cap T_0|.
\]
In the \(g=0\) cyclic arrangement, the six gaps between consecutive
Q-core vertices have lengths
\[
(1,2,2,2,2,2).
\]
The two core vertices at the ends of the length-one gap each have
one incident length-two gap; the other four have two. For every
crossing edge \(v d\), where \(d\in T_0\), choose a length-two gap
incident to \(v\), let \(z\) be the ordinary root adjacent to \(v\)
in that gap, and let \(z'\) be its other ordinary vertex. If
\(\{d,d'\}\) is the actual matching pair containing \(d\), borrow that
pair and use the cross edges
\[
v d,\qquad z'd'.
\]
The first is the selected crossing edge and the second is present
because every ordinary vertex is F-adjacent to every core vertex.
Both directions are legal. Distinct roots have distinct singleton
columns; for a fixed root, different crossing edges in the same
matching pair give the two different attachment patterns. Thus the
number of distinct actual non-pool directed exits is at least
\[
2\left(2\sum_{v\in S}d_v
-\text{the two largest values among }(d_v)_{v\in S}\right).
\tag{60.1}
\]
Every root is ordinary, so none can be an original R25 core-supported
pool column.

The exact fixed-core subset audit ranges over all \(\binom{12}{6}=924\)
sets \(S\), with no graph-order enumeration. The condition
\(|S\cap U|=1\) for at least one of the six supports holds for 353
sets. Writing \(k=|S\cap\{1,2,3,x\}|\), the counts and minimum inner
quantity in (60.1) are:

| \(k\) | Number of qualifying \(S\) | Minimum \(2\sum d_v-\) two largest |
|---:|---:|---:|
| 0 | 0 | — |
| 1 | 21 | 12 |
| 2 | 147 | 10 |
| 3 | 158 | 9 |
| 4 | 27 | 8 |

Therefore (60.1) is always at least \(2\cdot8=16\).
This proves the needed finite-core exit lemma. It is deliberately
broader than the actual matching family: it does not require
\(T_0\) to admit the actual three-pair matching, and it does not
impose the support root-allocation selector. Those restrictions can
only remove cases, not weaken the lower bound.

## 3. Every e=18 long-row case

Write \(c\) for the number of core vertices on the actual odd Q of
length 17, \(m\) for the matching size, and \(g\) for the number of
ordinary Q vertices whose two cyclic neighbors are both ordinary.
Always
\[
g\ge17-3c.
\]
A good ordinary root supplies \(4m\) distinct legal non-pool outputs
by borrowing any actual matching pair and using both patterns and
both directions.

Let \(f_s=\beta_Q/W_s\) be the normalized original edge weight of
one actual old directed row. Every included old row has its original
\(K\ge1\) and complete \(W_s\ge1\).

### 3.1 \(c\le5\)

Here \(g\ge2\). If \(m=3\), the exact 455-matching fixed-core
classification from R59 gives at most two distinct active deletion
matchings, so the one combined row loss is at most \(8f_s\).
The \(4mg\ge24\) good-root exits give an increment at most \(f_s/3\).

If \(m\ge4\), R36 gives at most three collision pairs and
\[
\ell_s\le4\cdot3\cdot\frac{2}{2m-1}\frac{w}{W_s}
\le\frac{136}{2m-1}f_s,
\qquad
w=\frac1{12A},\quad
\beta_Q=\frac1{68A},\quad
\frac{w}{\beta_Q}=\frac{17}{3}.
\]
Use the \(4mg\) good-ordinary-root outputs. Both cyclic neighbors
of each such root are ordinary, so both attachment patterns and
both directions are legal for every matching pair. Since \(m\ge4\)
and \(g\ge2\), there are at least 32 outputs and the increment
per exit is at most
\[
\frac{(136/7)f_s}{32}=\frac{17}{28}f_s<\frac23f_s.
\]

### 3.2 \(c=8,m=3\)

A positive-loss pool deletion requires two core-core pairs on
the four core vertices outside Q. If the matching does not contain
those four endpoints, there is no active deletion and no loss. When
the deletion exists, the remaining matching pair is ordinary-ordinary.
There is one active deletion matching. All nine ordinary roots can
borrow the ordinary pair, giving 36 outputs. Thus
\[
\ell_s\le4f_s,\qquad
\text{increment per exit}\le f_s/9.
\]

### 3.3 \(c=7,m=3\)

A pool deletion must use two core-core pairs. The third matching
pair need not be mixed: one of the five core vertices outside Q may
be absent from the matching, leaving an ordinary-ordinary third pair.
There is one active deletion matching and \(\ell_s\le4f_s\).

If \(g\ge1\), the 12 outputs from one good ordinary root give
increment at most \(f_s/3\).

If \(g=0\), the ten ordinary vertices lie in seven cyclic gaps, each
of length at most two. At least three gaps have length two, giving
six ordinary roots with one core and one ordinary cyclic neighbor.
For a mixed third pair, attach the core neighbor to its ordinary
endpoint and the ordinary neighbor to its core endpoint; both
directions are legal. This gives 12 distinct non-pool outputs and
increment at most \(f_s/3\). If the third pair is ordinary-ordinary,
every one of the ten ordinary roots can borrow it with both
attachment patterns and both directions, giving 40 outputs and
increment at most \(f_s/10\).

### 3.4 \(c=6,m=3\), fewer than three core-core matching pairs

A pool deletion needs two core-core pairs, so there is at most one
active deletion matching and \(\ell_s\le4f_s\). If \(g\ge1\), 12
good-root outputs give increment at most \(f_s/3\).

If \(g=0\), the six gaps contain eleven ordinary vertices and each
has length at most two. At least five gaps have length two. If the
borrowed pair is mixed, their ten ordinary roots each have one core
and one ordinary neighbor, giving 20 directed exits. If it is
ordinary-ordinary, all eleven ordinary roots give 44 exits. The
increment is at most \(f_s/5\) in the mixed case.

### 3.5 \(c=6,m=3\), all three matching pairs core-core

R59's selector-aware fixed-core classification gives at most two
distinct active deletion matchings, so
\[
\ell_s\le8f_s.
\]
If \(g\ge1\), one good root gives 12 outputs and the increment is
at most \(2f_s/3\).

If \(g=0\), the six gaps have exactly the multiset
\((1,2,2,2,2,2)\). Section 2 gives at least 16 distinct actual
non-pool directed exits, so the increment is at most \(f_s/2\).

### 3.6 \(c=6,m=4\)

The Q core uses six vertices, so the matching contains all six
remaining core vertices. A C7 pool uses three core-core matching
pairs in its deleted support; the fourth matching pair is therefore
the unique ordinary-ordinary pair. R36 gives at most three collision
pairs and
\[
\ell_s\le\frac{136}{7}f_s.
\]
All eleven ordinary Q roots can borrow that ordinary pair. Both
patterns and both directions are legal at every such root, giving
44 distinct non-pool outputs. The increment per exit is at most
\[
\frac{(136/7)f_s}{44}=\frac{34}{77}f_s<\frac23f_s.
\]

### 3.7 \(c\ge9,m=3\); \(c\ge6,m\ge5\); or \(c\ge7,m=4\)

There is no pool loss in these cases. Every selected support of
matching size \(m\) is an induced core cycle of length \(2m-1\):
it cannot contain an ordinary vertex, since an ordinary vertex is
F-adjacent to every other vertex and would have induced degree
greater than two. Its \(2m-2\) non-root vertices must therefore be
core matching endpoints outside Q. For \(c\ge9,m=3\), Q leaves
at most three core vertices, fewer than the four endpoints needed.
For \(m\ge5,c\ge6\), at least eight endpoints are needed but Q
leaves at most six. For \(m=4,c\ge7\), six endpoints are needed
but Q leaves at most five. Hence no selected support can occur.

The case list is exhaustive for \(m\ge3\): \(c\le5\);
\(c=6\) with \(m=3\) or \(4\); \(c=7\) with \(m=3\); \(c=8,m=3\);
and the no-pool cases of section 3.7. In particular \(c\ge9,m=3\)
is explicitly excluded by the four-endpoint requirement.

Combining all cases, every affected long old row has one combined
loss and a legal restoring distribution with
\[
\boxed{\text{each selected exit receives at most }\frac23f_s.}
\tag{60.2}
\]
No pool is precleared, no pool gets a private copy of a row, and
rows with zero actual loss remain unchanged.

## 4. A genuine positive-loss \(g=0\) witness

The all-core finite-boundary case is not vacuous. On the exact
R50+x graph take the 12 core vertices and an ordinary clique \(O\)
of size 33. Its 33 vertices are exactly the eleven ordinary Q vertices
and the 22 vertices on the actual directed C4 and C18. The four
directed C5 satellites are separate five-vertex cycles outside \(O\)
(20 further vertices), each retained as its own satellite. Together
with the 12 core vertices these give 12+33+20=65 vertices. Use those
four satellites, the actual directed C4 and C18, and the old source
\[
\begin{aligned}
Q={}&(1,o_0,2,o_1,o_2,3,o_3,o_4,4,\\
& o_5,o_6,10,o_7,o_8,x,o_9,o_{10}),\\
M={}&\{08,56,79\}.
\end{aligned}
\]
These objects partition all 65 vertices. The matching \(M\)
uses six core vertices, disjoint from the six core vertices on Q.
The Q gaps are \((1,2,2,2,2,2)\), so \(g=0\).

The selected support is
\[
T=(0,8,7,9,10),
\]
with root \(10\), deletion pairs \(D=\{08,79\}\), and borrowed
pair \(56\). Root \(10\) has matching degree three and sees endpoint
6 of the borrowed pair. Its two Q-neighbors are ordinary
(\(o_6,o_7\)), so both attachment patterns and both directions
are legal, giving four distinct actual T10 pool targets. The
unchanged R50/R51 allocation gives \(h_t=1\) at each T10 pool.
The two old directed Q rows (the two orientations, counted
separately) each contribute \(f_s\) to every one of these physical
pools. Thus \(H_t\ge2f_s>0\), and the exact pool withdrawal is
\[
\rho_t=\frac{\max(0,H_t+h_t-1)}{H_t}=1.
\]
This is the strict positivity step; \(H_t>0\) and \(h_t>0\)
alone would not imply it.

The complete old-row arithmetic, recomputed from the literal F-edge
set, is
\[
r=27,\quad J=5,\quad D_I=106,\quad
A=\frac{61}{51},\quad
K=\frac{72}{61}>1,\quad W=\frac{159}{122},
\]
\[
\beta_Q=\frac3{244},\qquad f_s=\frac1{106}.
\]
The four actual T10 pool withdrawals contribute at least
\\[
\\ell_s\\ge4f_s=\\frac2{53}>0
\\]
to the complete old-row loss. This is a lower bound, not an equality
for the whole row: the same matching \\(M=\\{08,56,79\\}\\) also has
the actual V10 pools obtained by borrowing 08 and deleting \\(56,79\\).
Their possible additional loss is not needed here. The existing
\\(8f_s\\) upper bound for the complete row remains unchanged.

The exact checker recomputes the literal graph witness, Q cycle, core
partition, root degree, selected T support, both attachment patterns,
four T10 pool outputs, and \\(r,J,D_I,K,W\\). It does NOT independently
generate the R50/R51 allocation or reconstruct the complete source-union
ledger. The value \\(h_t=1\\) is inherited from the original R50/R51
allocation; \\(H_t\\ge2f_s\\) follows analytically because the two
directed Q rows (reversals separately) each contribute \\(f_s\\) to
each physical T10 pool. The checker substitutes these established
values into the defining formula and verifies the resulting exact
arithmetic \\(\\rho_t=1\\); it does not independently derive
\\(h_t,H_t,\\rho_t\\) from the graph.

## 5. Complete physical ordinary-column capacity

For the actual C18, there are 18 adjacent blocks and two directions,
hence at most 36 formal long inverse slots. Retain only directions
that pass their ORIGINAL \(K\ge1\) gate and their complete \(W\).
Since \(W_s\ge1\), each such direction has weight at most
\[
\beta_{18}=\frac1{4\cdot17 A}=\frac3{244}.
\]
Therefore the complete qualified long baseline at one ordinary
receiver satisfies
\[
L\le36\frac3{244}=\frac{27}{61}.
\]

The inherited short C4 baseline remains
\[
C=\frac{2}{3m}\le\frac29,\qquad m\ge3.
\]
The short directions retain their exact original weights and have
zero increment at ordinary-root receivers. By (60.2), the total
long restoration satisfies \(\Delta\le(2/3)L\). Hence
\[
H+\Delta\le C+\left(1+\frac23\right)L
\le\frac29+\frac53\frac{27}{61}
=\frac{527}{549}<1.
\]
The unused capacity is \(22/549\).

## 6. Inherited short-row core-singleton reserve and source union

At \(e=18\),
\[
A=\frac{61}{51},\qquad w_4=\frac1{12A}=\frac{17}{244}.
\]
For every short-row matching size \(m\ge3\), the original gate and
edge cap from R52 §11 remain valid:
\[
K_{\rm short}=\frac{m+4}{3A}\ge\frac{119}{61}>1,
\qquad
c_{\rm short}=\frac1{4(m+4)}\le\frac1{28}<w_4.
\]

At one physical core-singleton short receiver, the removed core
block is unique and reconstructs at most two actual old directions.
Thus its arriving increment is at most \(2w_4=17/122\). The root
has exactly two adjacent blocks that are structurally invalid
inverses, giving one shared set of four missing directions of total
raw reserve \(4w_4=17/61\). The remaining slack is \(2w_4=17/122\).
This is the original R52 \(S_0+S_K+S_W\) account, not four private
slots per source.

Short repairs arrive only at core-singleton receivers. The R60 long
repairs in sections 3--5 arrive only at ordinary-root receivers.
Their receiving classes are physically disjoint. The ordinary
receiver retains the complete unchanged short baseline \(C\) and
every originally qualified long inverse in \(L\). Every old row is
normalized once by its complete \(W\), every actual pool uses its
own \(H_t,\rho_t\), and R52 source-union deduplication is unchanged.
Matching size and actual even-length multiset are preserved by the
R36 operations. Thus the two repair branches combine into one
simultaneous source-union table.

## 7. Formalization and evidence boundary

The exact symbolic checker enumerates the fixed 12-core six-subsets
(924 cases), checks the six induced C5 supports, verifies the
353-subset exit lower bound, and recomputes the literal positive-loss
witness and all e=18 rational column/short-row constants. It is not
a graph-order sweep.

The R60 Lean module certifies the exact scalar column identity and
margin, the stated row-cap arithmetic, the short core-receiver reserve,
and the rational values of the explicit witness. Lean does NOT
formalize:
- the R50+x graph embedding and all F incidences;
- the R51 selected-support allocation and the six-support completeness;
- the fixed-core 924-subset enumeration or its connection to all
  actual source rows;
- R36/R55 graph-derived shared-loss identities;
- physical distinctness and non-pool status of all restoring exits;
- the complete actual \(H_t,\rho_t\) source-union ledger;
- the arbitrary-n conjecture.

The R56--R60 workflows now use set -euo pipefail for every
tee pipeline. They include positive placeholder self-tests,
negative deliberately failing Lean compilation tests, and negative
synthetic sorryAx axiom-rejection tests. A workflow is not called
successful until the exact run, logs, byte comparison, Lean compile,
axiom report, and artifact have all been read.

## 8. First remaining boundary: e=16

The actual \(\{4,18\}\) ordinary-C4 profile is closed at the
analytic source-union level. The next boundary is \(\{4,16\}\):
Q has length 15 and nine ordinary vertices. Recheck the
\(c=6,m=3,g=0\) gap geometry and fixed-core exit count with only
nine ordinary vertices, then the complete ordinary column and
short-row compatibility. No e=16 overload or counterexample is
currently asserted.

The arbitrary-n Narayanan conjecture remains OPEN.

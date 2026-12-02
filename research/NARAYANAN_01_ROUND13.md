# Narayanan round 13: exact carrier split, next overload candidate, and a stronger near-complete theorem

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-graph conjecture remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 mutation, no issue comment, and no external contact.

## 1. Exact remote baseline and corrected round-12 record

Round-13 started from remote branch head
\`eb15553c6fb1987b18d47d4162a7d7cc377e8fb3\`.
The malformed TeX delimiters and control-character/parenthesis defects in
the round-12 Markdown were repaired. See [corrected round-12 note](NARAYANAN_01_ROUND12.md).

## 2. The original round-12 Z-spaced carrier is excluded

Keep \(e=6k\), \(k\ge2\), \(F[R]=C_e\), \(F[S]=K_5\), but let
\(N_F(s)\cap R=Z=\{r_0,r_3,\ldots,r_{e-3}\}\) for every \(s\in S\).
For each formal old odd cycle \(Q_{v,i}\), the only chords are incident
with its unique S-root \(v\). The two S-splitting chords have disjoint
endpoints, so both cannot be selected from this one-root chord set:
\[
S(Q_{v,i})=0.
\]

For either a D ancestor or a V ancestor, the six matching vertices
(or the four-cycle plus the matching pair) consist of four vertices of
\(S\setminus\{v\}\) and the removed consecutive pair
\(\{r_{i+1},r_{i+2}\}\). Since neither removed R vertex belongs to \(Z\),
the G-edge counts are
\[
r_s=4\left(\frac{2e}{3}-2\right)+2(e-3)
=\frac{14e}{3}-14,\qquad u_s=8.
\]
For a D ancestor, \(L=e-1\), \(m=3\), and
\(A_s=e/[2(e-1)]\). Since \(r_s/L>3\), \(K=0\); also
\[
P=\frac{\max(0,24-4u_s)}{7e-1}=0.
\]
Thus \(\Gamma_D=0<1\): all formal D ancestors fail original
qualification.

For a V ancestor, \(m=1\), \(K=0\), \(P=0\), and the one 4-cycle
on \(S\setminus\{v\}\) is fully contractible, giving
\[
C=\frac4{D_*(e-1,3)}=\frac4{7e-1}.
\]
Therefore \(\Gamma_V=4/(7e-1)<1\). All formal V ancestors fail
original qualification as well.

No other current source family enters these local V/D spectra: the
round-8 spectrum separation excludes A and modern P/B rows from them,
and different fibers have a unique long e-cycle. Hence the complete
outside occupation of this selected local fiber is
\[
\mathcal H(S,R)=0.
\]
The round-10 mixed local budget theorem therefore covers all 44 P/B rows
of this fiber. This carrier is not a remaining B and must not be reused
as an overload example. Its high \(z=e/3\), \(\Xi=0\), and formal
ancestor count were not enough; original Gamma removes every old I
ancestor.

## 3. Replacement carrier: complete S-R join over a chordless R

Use a different actual graph:
\[
F[R]=C_e,\qquad F[S]=K_5,\qquad
E_F(S,R)=S\times R,
\]
with \(e=6k\), \(k\ge2\). Thus every vertex of \(S\) is joined in F
to every vertex of R. This is the complete join of the two induced
blocks in F. Now \(z_v=e\) for every \(v\in S\).

A genuine B source is again any directed triangle on three S-vertices,
a matching on the other two S-vertices, and R. Its actual J-degree is
zero: in the exact J inverse formula, the required R-side chords are
\(r_{i-1}r_{i+2}\) (cyclic distance three) or \(r_ir_{i+2}\)
(cyclic distance two), and neither exists in the chordless \(C_e\).
Thus \(\Xi=0\), and these B sources lie outside \(B^*\).

### 3.1 Exact old D/V qualification

For a D ancestor, \(Q_{v,i}\) has length \(L=e-1\), the matching
contains two S-S pairs and the removed consecutive R-pair, and
\[
r_s=2(e-3),\quad u_s=0,\quad
A_s=\frac{e}{2(e-1)}.
\]
The two closing chords for an S split are both incident with \(v\), so
\(S=0\). The exact terms are
\[
K=\frac{3-r_s/L}{A_s}=\frac{2(e+3)}e,\qquad
P=\frac{24}{7e-1},\qquad C=0.
\]
Consequently
\[
\Gamma_D=2+\frac6e+\frac{24}{7e-1}>1.
\]
All D ancestors are genuine old O sources.

For a V ancestor, \(m=1\), \(r_s=2(e-3)\), so \(K=0\);
\(S=P=0\), and the 4-cycle on \(S\setminus\{v\}\) contributes
\(C=4/(7e-1)\). Hence \(\Gamma_V<1\), so V ancestors are excluded.

For each D ancestor the exact I degree is
\[
d_I=2\{4(e-1)+1\}=8e-6.
\]
Each of the two S-S matching pairs contributes two reconnections at
each of the \(e-1\) vertices of Q; the removed R-pair contributes
one additional reconnection at \(v\), and the factor two counts the
two allowed directions. All 24 P outputs are legal, so \(d_P=24\).
The original row and non-I mass are
\[
i=\frac{d_I}{2e}=4-\frac3e,\qquad
\eta=P=\frac{24}{7e-1},\qquad q=i+\eta.
\]
Since \(\eta<1\), round-8 non-I priority leaves current I mass
\(1-\eta\), with each actual I edge weighted
\[
w_I=\frac{1-\eta}{d_I}.
\]

There are \(5e\cdot3\cdot2=30e\) D ancestor identities in the
fixed fiber under the established two-orientation convention, each
with one I edge into its corresponding local D target. Thus the
post-round-8 D-column occupation is
\[
\mathcal H_D
=30e\,\frac{1-\eta}{d_I}
=\frac{30e}{8e-6}\left(1-\frac{24}{7e-1}\right)>1.
\]
Even counting only one old Q orientation per \((v,i,\text{matching})\)
gives the conservative lower bound
\[
\frac{15e}{8e-6}\left(1-\frac{24}{7e-1}\right)>1
\quad(e\ge12).
\]
This is a genuine original-Gamma-qualified local overload after
round-8 non-I priority, with a real B source outside \(B^*\).

### 3.2 Round-9 transfer: exact scope of the failure

For each such D ancestor, S=C=0 and there are 24 P outputs.
Eight outputs have their singleton root in the removed R-pair; the
other sixteen have root in S. The round-9 common inverse-degree
bound (2) gives
\[
\kappa_R=2\cdot3\cdot2+3+1+3=19,\qquad
\kappa_S=D_*(3,e-1)=7e-1.
\]
The named round-9 sufficient full-row transfer certificate is therefore
\[
W_{\rm cert}=\frac8{19}+\frac{16}{7e-1}<1
\quad(e\ge12).
\]
So that sufficient whole-row clearing certificate does not apply.
This is not a proof that no more general residual flow can move the row:
\(\kappa\) is a safe common inverse-degree bound, and the exact
\(c_Z(t)/d_Z(t)\) capacities may be larger.

The round-10 partial-release formula can be evaluated conditionally.
If the actual alternative-row capacity equals \(W_{\rm cert}\), then
\(b_o=\eta\), the released amount is \(W_{\rm cert}-\eta\), and the
remaining I mass is \(1-W_{\rm cert}\). The corresponding D charge is
\[
30e\,\frac{1-W_{\rm cert}}{8e-6}>1
\quad(e\ge12).
\]
This is conditional, not an assertion about the full residual network.
The next decisive task is to compute exact \(c_Z(t)\) on all 24 P
targets, charge every shared old ancestor and current modern row once,
and solve the complete shared residual flow/cut. Do not call this a
counterexample to the original inequality.

## 4. Fixed K5 44-by-45 robustness check

The fixed local relation has 44 source rows (24 P, 20 B) and 45
actual columns (30 V, 15 D). Every column has 12 predecessors.
For any deleted column \(t\), removing it and its 12 incident rows
leaves 32 rows and 44 columns. This remaining relation satisfies
\[
|N(X)|\ge |X|+9
\]
for every nonempty subset \(X\) of those 32 rows.

This was checked on the fixed K5 incidence graph by exact min-cut:
for each of the 45 choices of \(t\), force each of the 32 rows in turn
to lie in \(X\), and minimize \(|N(X)|-|X|\). All 1,440 forced min-cut
checks return minimum 9, attained by a singleton P row of degree 10.
A reproducible checker is published at
\`audit/narayanan01/round13/k5_expansion_check.py\`.
This is a finite check of the fixed local relation, not graph-order
enumeration and not Lean/CI verification.

It implies Hall survives deletion of any further eight columns.
It does not by itself prove the proposed \(H\le1+\delta\) sufficiency
for arbitrary fractional nonlocal diversion \(\delta\); that requires
a compatible fractional flow construction and an exact definition of
diverted row mass. The total-capacity inequality \(H\le1+\delta\) is
necessary when \(\delta\) units of the 44 local source demand have
genuinely been routed elsewhere. Sufficiency remains conditional.

## 5. Near-complete strict theorem

The round-12 \(3n/7\) tail comparison used an invalid exponential-base
replacement:
\[
e^{7d/3}2^{-3n/7}
\not\le 11^d(11/24)^{3n/7}.
\]
For example, at \(d=2,n=40\), the two sides are approximately
\(7.35\times10^{-4}\) and \(1.88\times10^{-4}\). A corrected proof
uses a \(9n/20\) split and a negative-dependency coupling for forbidden
adjacency events.

### 5.1 Negative-dependency coupling

Let K have N vertices and complement maximum degree at most d.
For each forbidden edge uv, let \(A_{uv}\) be the event that u,v are
adjacent in a uniform permutation, in either order. Then
\(\Pr(A_{uv})=2/N\). The dependency graph joins forbidden edges that
share an endpoint, so its degree is at most \(2d-2\).

This is a negative-dependency graph, not merely a pairwise correlation
claim. Fix uv. Delete v and take the same uniform permutation of the
other \(N-1\) vertices. In the conditioned sample insert v uniformly
in the two slots immediately before or after u; in the unconditional
sample insert v uniformly in all N slots. For every forbidden edge xy
disjoint from uv, the conditioned insertion cannot split an existing
xy adjacency, whereas the unconditional insertion can only destroy
such an adjacency, never create one. Thus the vector of non-neighbor
bad-event indicators in the conditioned sample coordinatewise
dominates the unconditional vector. For every decreasing event E in
any collection of non-neighbor indicators,
\(\Pr(E\mid A_{uv})\le\Pr(E)\); Bayes gives
\(\Pr(A_{uv}\mid E)\le\Pr(A_{uv})\), which is the lopsided condition.

Take \(x=4/N\). Since \(N\ge12d+14\),
\[
(1-4/N)^{2d-2}
\ge \exp\!\left(-\frac{8(d-1)}{N-4}\right)
>e^{-2/3}>\frac12.
\]
Hence \(2/N\le x(1-x)^{2d-2}\), so the lopsided LLL applies. There
are \(m_K\le Nd/2\) bad events, giving
\[
\Pr(\text{no forbidden adjacent pair})
\ge(1-4/N)^{m_K}
\ge \exp\!\left(-\frac{2Nd}{N-4}\right)
\ge e^{-38d/17},
\]
where \(N\ge38\) implies \(N/(N-4)\le19/17\). Therefore
\[
H(K)\ge e^{-38d/17}N!.
\]

### 5.2 Small-support negative terms

Set \(\alpha=9/20\) and
\[
L=\frac{11n}{20}-2d,\qquad q=\frac dL.
\]
For a negative configuration of support \(k\le9n/20\), anchor its
first odd cycle at a forbidden edge ab, and reinsert the other \(k-2\)
vertices in fixed order. At every insertion at least L slots remain,
and reverse deletion recovers the full history. The anchored odd cycle
has only odd lengths, so
\[
\frac{\mathcal N_s}{T}
\le\frac{2q}{1-q^2}
\exp\!\left(\frac{m}{L(L-d)}\right).
\]
For \(n\ge12d+16\),
\[
q<\frac5{23}<\frac14,\qquad
\frac{m}{L(L-d)}
\le\frac{25(6d^2+8d)}{(23d+44)(18d+44)}
<\frac38.
\]
The right side is less than
\[
\frac8{15}e^{3/8}<\frac79.
\]

### 5.3 Large-support tail

For \(k>9n/20\), use \(1/(n)_k\le(3/n)^k\) and \(t=6/n\).
The directed complement-cycle count gives
\[
S(t)=\sum_{\ell\ge2}N_\ell t^\ell
\le\frac{mt^2}{1-dt}
\le\frac{72m}{n^2}<3.
\]
Since \(e^s-1\le7s\) for \(0\le s\le3\),
\[
\mathcal N_t
\le504\frac{m}{n^2}2^{-9n/20}.
\]
The baseline lemma gives
\[
T\ge e^{-38d/17}\frac{m}{(n)_2}.
\]
Therefore
\[
\frac{\mathcal N_t}{T}
\le504e^{38d/17}2^{-9n/20}
\le504e^{76/17}2^{-18}
<\frac15.
\]
For the last strict inequality, \(d\ge2\), \(n\ge12d+16\), and the
bound decreases with d; one may use \(e<11/4\) and
\(\sqrt e<5/3\) to verify the endpoint rationally.

Combining the two negative parts,
\[
\frac{C(G)-H(G)}{n!}
\ge T-\mathcal N_s-\mathcal N_t
>\left(1-\frac79-\frac15\right)T
=\frac1{45}T>0.
\]
Thus for every \(d\ge2\) and \(n\ge12d+16\),
\[
\operatorname{per}(I+\operatorname{Adj}(G))-H(G)
\ge \frac1{45}e^{-38d/17}m(n-2)!>0.
\]

If \(d=0\), G is complete and equality holds. If \(d=1\), F
has no cycles of length at least three; every cycle collection in
the signed complement-cycle identity consists only of 2-cycles and
has even support, so \(C(G)\ge H(G)\). This proves the requested
range, with strict inequality when \(d\ge2\).

## 6. Status and next exact obligations

Strictly proved in this note:
- the original round-12 Z-spaced carrier has all formal D/V ancestors
  excluded by original Gamma and is covered by the mixed local budget;
- the complete S-R join replacement carrier has original-Gamma-qualified
  D ancestors and post-round-8 local D charge greater than one;
- the named round-9 sufficient whole-row transfer certificate is below
  one, but the full \(c_Z\) residual flow remains unresolved;
- the fixed K5 deleted-column expansion check returns surplus nine;
- the near-complete theorem holds for \(d\ge2,n\ge12d+16\), with d=0,1
  handled separately.

Not proved:
- that the complete post-round-9 \(c_Z\) residual charge of the
  complete-join carrier remains above one under every legal nonlocal
  allocation;
- a full residual cut or recoverable flow for that carrier;
- sufficiency of \(H\le1+\delta\) for arbitrary fractional diversion;
- Lean formalization or CI verification of any new statement.

Next: compute exact \(c_Z(t)\) for the 24 P targets of the complete-join
carrier, include every shared old ancestor and current modern row once,
and solve the complete finite residual flow. If that carrier is fully
cleared, move to a different carrier; do not repeat the same local
overload calculation.

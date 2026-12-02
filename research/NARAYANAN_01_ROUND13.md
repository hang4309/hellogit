# Narayanan round 13: exact exclusion, next carrier, and a stronger near-complete theorem

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-graph conjecture remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 mutation, no issue comment, and no external contact.

## 1. Exact remote baseline and corrected round-12 record

Round-13 started from remote branch head
\`eb15553c6fb1987b18d47d4162a7d7cc377e8fb3\`.
The round-12 note had malformed TeX delimiters and the HANDOFF paragraph
had unmatched closing parentheses. Both are corrected in this commit.
The prior round-12 statements are preserved with proper mathematics
formatting; the corrected note is not represented as a new proof.

## 2. The round-12 Z-spaced carrier is completely excluded by original Gamma

Keep \(e=6k\), \(k\ge2\), \(F[R]=C_e\), \(F[S]=K_5\), and
\(N_F(s)\cap R=Z=\{r_0,r_3,\ldots,r_{e-3}\}\) for every \(s\in S\).
For every formal old I ancestor \(Q_{v,i}\), the only chords of the
odd cycle \(Q_{v,i}\) are incident with its unique S-vertex \(v\).
The two closing chords in an S-split have disjoint endpoints, so both
cannot be chosen from this one-root chord set. Therefore the exact
S-channel contribution is
\[
S(Q_{v,i})=0.
\]
The looser one-hit chord bound is unnecessary here.

For a D ancestor, \(L=e-1\), there are \(m=3\) two-cycles and no long
even cycle. Its matching consists of the two S-pairs and the removed
consecutive R-pair. The G-edge count between \(Q_{v,i}\) and those six
matching vertices is exactly
\[
r_s=2(e-3),
\]
and the G-edge count internal to the six matching vertices is \(u_s=0\).
Also
\[
A_s=\frac{L+1}{2L}=\frac{e}{2(e-1)},\qquad
K=\frac{3-r_s/L}{A_s}=\frac{2(e+3)}e,
\]
and the two-domino channel is
\[
P=\frac{4m(m-1)-4u_s}{D_*(L,3)}
=\frac{24}{7e-1}.
\]
Thus the exact original qualification is
\[
\Gamma_D=2+\frac6e+\frac{24}{7e-1}>1.
\]
So these D ancestors are genuine old O sources; they are not excluded.

For a V ancestor, the old even-cycle family consists of one 4-cycle
on \(S\setminus\{v\}\), and one 2-cycle on the removed R pair.
The same one-root argument gives \(S=0\). The four-cycle is fully
contractible, so \(C=4/D_*(e-1,3)=4/(7e-1)\). Here \(m=1\),
\(r_s=2(e-3)\), hence \(K=0\), and \(P=0\). Therefore
\[
\Gamma_V=\frac4{7e-1}<1.
\]
All formal V ancestors fail original qualification.

The current-I row of a D ancestor can be computed exactly. For each
of the \(L=e-1\) vertices of \(Q_{v,i}\), each of the two S-S matching
pairs contributes two I reconnections; the removed R-pair contributes
one additional reconnection at \(v\). Including the two directions gives
\[
d_I=2\{4(e-1)+1\}=8e-6.
\]
All 24 P outputs are legal, so \(d_P=24\). Its actual original row is
\[
i=\frac{d_I}{2e}=4-\frac3e,\quad
\eta=P=\frac{24}{7e-1},\quad
q=i+\eta.
\]
Since \(\eta<1\), round-8 non-I priority leaves current I mass
\(1-\eta\), with each actual I edge weighted
\[
w_I=\frac{1-\eta}{d_I}.
\]
There are \(5e\cdot3\cdot2=30e\) formal D ancestors in the fixed
\((S,R)\) fiber. Each has one I edge into its corresponding actual
local D target. Hence the D-column part of the post-round-8 external
occupation is exactly
\[
\mathcal H_D
=30e\,\frac{1-\eta}{d_I}
=\frac{30e}{8e-6}\left(1-\frac{24}{7e-1}\right)>1.
\]
In fact it is \(236/83>1\) at \(e=12\), and tends to \(15/4\).
This is a real overload after original-Gamma filtering and round-8
non-I priority, not a formal-slot count. The B sources still have
\(\Xi=0\), so the fiber is a genuine post-\(B^*\) overload candidate.

## 3. Round-9 transfer check: the named sufficient clearing rule does not apply

For each such D ancestor, \(S=C=0\) and it has 24 P outputs.
Among them, eight have their singleton root in the removed R-pair;
the other sixteen have root in S. The root-neighborhood bound (2) in
the round-9 manuscript gives, for these two classes, the conservative
common inverse-degree bounds
\[
\kappa_R=19,\qquad \kappa_S=D_*(3,e-1)=7e-1.
\]
Consequently the round-9 sufficient full-row transfer quantity is bounded
by the displayed certificate
\[
W_{\rm cert}=\frac8{19}+\frac{16}{7e-1}<1
\quad(e\ge12).
\]
The explicit \(W(o)\ge1\) whole-row transfer theorem therefore does not
clear these rows. This is a failure of that sufficient construction,
not a proof that no more general residual flow can move them.

For the partial-release formula, the source has pre-transfer non-I mass
\(b_o=\eta\). If the displayed \(W_{\rm cert}\) is used as the actual
alternative-row capacity, the remaining I mass would be \(1-W_{\rm cert}\),
and the corresponding local D charge would still exceed one:
\[
30e\,\frac{1-W_{\rm cert}}{8e-6}>1
\quad(e\ge12).
\]
This last inequality is conditional on the exact alternative capacity
being \(W_{\rm cert}\); it is not asserted as a bound on the full
\(c_Z(t)/d_Z(t)\) network. The unresolved issue is whether the complete
current residual capacities, including every shared old ancestor and
every legal nonlocal edge, permit a larger joint release.

Thus the next exact obligation is to compute \(c_Z(t)\) on all 24 P
targets of these ancestors, with every old and modern row charged once,
then solve the shared residual flow. Do not declare a global Hall
counterexample from the local D overload.

## 4. Fixed K5 44-by-45 robustness check

The fixed local relation has 44 source rows (24 P and 20 B) and 45
actual columns (30 V and 15 D). Every column has 12 predecessors.
For any deleted column \(t\), exactly 12 rows are incident to \(t\);
removing those rows leaves 32 rows and 44 columns. The fixed relation
satisfies
\[
|N(X)|\ge |X|+9
\]
for every nonempty subset \(X\) of those 32 rows.

This was checked on the fixed K5 incidence graph by exact min-cut:
for each of the 45 choices of \(t\), force each of the 32 rows in turn
to lie in \(X\), and minimize \(|N(X)|-|X|\). All 1,440 forced min-cut
checks return minimum 9, attained by a singleton P row of degree 10.
This is a finite certificate check on the fixed local relation, not
graph-order enumeration and not Lean/CI verification.

It implies that after deleting any set of at most eight additional
columns, those 32 rows still satisfy Hall. It does not by itself prove
the proposed \(H\le1+\delta\) criterion for arbitrary fractional
nonlocal diversion \(\delta\); that requires a compatible fractional
flow construction and an exact definition of the diverted row mass.
The total-capacity inequality \(H\le1+\delta\) is necessary when
\(\delta\) units of the 44 local source demand have genuinely been
routed elsewhere. Sufficiency remains conditional.

## 5. Near-complete theorem: repaired coupling and a valid split

The proposed \(3n/7\) tail comparison in round 12 used an invalid
algebraic replacement:
\[
e^{7d/3}2^{-3n/7}
\not\le 11^d(11/24)^{3n/7}.
\]
For example, at \(d=2,n=40\), the two sides are respectively about
\(7.35\times10^{-4}\) and \(1.88\times10^{-4}\). We use a different
split and a sharper positive-baseline lemma.

### 5.1 Negative-dependency coupling for adjacency events

Let \(K\) have \(N\) vertices and complement maximum degree at most \(d\).
For each forbidden edge \(uv\) in \(\overline K\), let \(A_{uv}\) be the
event that \(u,v\) are adjacent in a uniform permutation of \(V(K)\),
in either order. Then
\[
\Pr(A_{uv})=\frac2N.
\]
The dependency graph joins two events whose forbidden edges share an
endpoint; its degree is at most \(2d-2\).

This is a negative-dependency graph, not merely a pairwise correlation
claim. Fix \(uv\). Couple a uniform permutation conditioned on \(A_{uv}\)
and an unconditional uniform permutation as follows:
delete \(v\) and take the same uniform permutation of the other \(N-1\)
vertices. In the conditioned sample insert \(v\) uniformly in the two
slots immediately before or after \(u\); in the unconditional sample
insert \(v\) uniformly in all \(N\) slots. For every forbidden edge
\(xy\) disjoint from \(uv\), the conditioned insertion cannot split an
existing \(xy\) adjacency, whereas the unconditional insertion can only
destroy such an adjacency, never create one. Thus the vector of
non-neighbor bad-event indicators in the conditioned sample
coordinatewise dominates the unconditional vector. For every decreasing
event \(E\) in any collection of non-neighbor indicators,
\(\Pr(E\mid A_{uv})\le\Pr(E)\); Bayes gives
\(\Pr(A_{uv}\mid E)\le\Pr(A_{uv})\), which is the lopsided condition.

Take \(x=4/N\). Since \(N\ge12d+14\),
\[
(1-4/N)^{2d-2}
\ge \exp\!\left(-\frac{8(d-1)}{N-4}\right)
>e^{-2/3}>\frac12.
\]
Hence \(2/N\le x(1-x)^{2d-2}\), so the lopsided LLL applies. There are
\(m_K\le Nd/2\) bad events, giving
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
For a negative configuration of support \(k\le9n/20\), anchor its first
odd cycle at a forbidden edge \(ab\), and reinsert the other \(k-2\)
vertices in fixed order. At every insertion at least \(L\) slots remain,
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
bound decreases with \(d\); one may use \(e<11/4\) and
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

If \(d=0\), \(G\) is complete and equality holds. If \(d=1\), \(F\)
has no cycles of length at least three; every cycle collection in the
signed complement-cycle identity consists only of 2-cycles and has
even support, so every term is nonnegative and \(C(G)\ge H(G)\).
This proves the requested range, with strict inequality when \(d\ge2\).

## 6. Status and next exact obligations

Strictly proved in this note:
- the Z-spaced round-12 carrier has all formal V ancestors excluded and
  its D ancestors are original-Gamma-qualified;
- its post-round-8 local D charge exceeds one;
- the named round-9 sufficient whole-row transfer criterion fails;
- the fixed K5 deleted-column expansion check returns surplus nine;
- the near-complete theorem holds for \(d\ge2,n\ge12d+16\), with d=0,1
  handled separately.

Not proved:
- that the complete post-round-9 \(c_Z\) residual charge of the Z-spaced
  carrier remains above one under every legal nonlocal allocation;
- a full residual cut or recoverable flow for that carrier;
- sufficiency of \(H\le1+\delta\) for arbitrary fractional diversion;
- Lean formalization or CI verification of any new statement.

Next: compute exact \(c_Z(t)\) for the 24 P targets of the Z-spaced
carrier, include every shared old ancestor and current modern row once,
and solve the complete finite residual flow. If that carrier is fully
cleared, move to a different carrier; do not repeat the same local
overload calculation.

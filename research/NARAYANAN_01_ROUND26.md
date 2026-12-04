# Narayanan round 26: close the fixed R14 V columns and localize the zero-domino/I overlap

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline and issue state

Round-26 started from verified branch HEAD
`845b001e40bc1a846249695129b22c3299da6003`.
HANDOFF, ROUND25, ROUND17–19, ROUND13–14, and the original round-5 joint S/C/P/I formulas were read. Issues #20–#24 remain open; no issue was commented on or closed. PR #5 remains open, Draft, unmerged. main and CRIM are untouched.

## 2. Fixed R14 carrier: complete classification of V-column I inverses

Fix the specified Hamilton-path carrier:
\[
F[R]=C_e,\quad F[S]=K_5,\quad e=6k\ge18,
\]
with the ten G-cross-edges \(s_jr_{2j-2},s_jr_{2j}\), and no other S-R G-edges. A local V target has singleton root \(v\in S\), a directed \(C_4\) on \(S\setminus\{v\}\), and a directed \(C_e=R\).

An I inverse must designate one of the two actual even cycles \(R,C_4\) as the newly created I cycle. Thus there are exactly two source types.

### 2.1 Type V-R: the new cycle is R

The old source has:
- an odd cycle Q of length \(L=e-1\), consisting of root v and the R-path left after deleting a consecutive pair \(ab\subset R\);
- retained even skeleton \(E=\{C_4\}\);
- one old 2-cycle \(ab\), so m=1.

Each of a,b has exactly \(e-3\) G-neighbors among the remaining R-path vertices, since \(F[R]\) is precisely the chordless cycle. The root v need not be F-adjacent to both borrowed endpoints: any additional G-edges from v to a,b only increase the cross count. Hence
\[
r_s=e_G(V(Q),V(M))\ge2(e-3)>e-1=L
\quad(e\ge18).
\]
Round-53 correction of the supporting adjacency sentence: on the same
e=18 carrier, v=18 and borrowed pair {0,17} give a legal inverse even
though {18,0} is absent from F. Its actual r_s=31 still exceeds the
displayed bound 30. The inequality and the original exclusion below
are unchanged; see the [independent named counterexample](../audit/narayanan01/round53/issue_review/ISSUE_REVIEW.md).

The round-5 normalization is
\[
A_s=\Phi(C_4)+\frac{L+1}{2L}
=\frac23+\frac{e}{2(e-1)}
=\frac{7e-4}{6(e-1)}.
\]
Therefore
\[
K(s)=\frac{\max(0,1-r_s/L)}{A_s}=0.
\]

All F-chords of Q are incident with its unique S-root v: \(F[R]=C_e\) has no R-chords. Two disjoint S-splitting chords therefore cannot exist, so S(s)=0. The retained C4 is fully contractible in \(F[S]=K_5\), giving
\[
C(s)=\frac4{D_*(e-1,3)}=\frac4{7e-1}.
\]
Since m=1, P(s)=0. Thus the original fifth-round qualification value is
\[
\boxed{\Gamma(s)=K+S+C+P=\frac4{7e-1}<1.}
\]
This alone excludes every such formal inverse from the admitted old I table.

For completeness, legality is tested at the two Q-neighbors of the released vertex, because those are the endpoints of the Q-path that must reconnect to a and b. In the remaining R-path, only its two end vertices \(r_2,r_{e-1}\) are F-adjacent to an endpoint of the deleted pair \(ab\), and each is adjacent to only one of a,b (respectively b,a). For an internal R vertex, its two Q-neighbors cannot be assigned to a and b by F-edges: the only R-vertices adjacent to a or b are \(r_{e-1}\) and \(r_2\), and these are the two path ends. Releasing either path end leaves the other Q-neighbor as an internal R vertex, which is adjacent to neither a nor b. Thus only releasing v is legal; its two Q-neighbors are exactly \(r_2,r_{e-1}\), which reconnect to b,a in the unique cross-pairing, with the two orientations counted separately. Hence \(d_I(s)=2\). Each I edge has weight
\[
w_I=\frac1{4(e-1)A_s}=\frac3{2(7e-4)}.
\]
The actual row mass is consequently bounded by
\[
q(s)\le2w_I+C(s)
=\frac3{7e-4}+\frac4{7e-1}<1,
\]
because
\[
1-\left(\frac3{7e-4}+\frac4{7e-1}\right)
=\frac{49e^2-84e+23}{(7e-4)(7e-1)}>0.
\]
So both the original qualification and the actual-row test exclude this source type.

### 2.2 Type V-C4: the new cycle is C4

The old source has a triangle on three S-vertices, the retained even cycle \(C_e=R\), and one 2-cycle on the other two S-vertices. Thus L=3, m=1, and \(r_s=0\) because \(G[S]\) is empty.

Its even-skeleton normalization is
\[
A_s=\Phi(C_e)+\frac{4}{6}
=\frac{e}{2(e-1)}+\frac23
=\frac{7e-4}{6(e-1)}.
\]
The I row mass is at most \(1/A_s=6(e-1)/(7e-4)\). Also S(s)=P(s)=0. Since \(F[R]=C_e\) has no distance-two chord, h(R)=0 and C(s)=0; the weaker bound \(C(s)\le e/(7e-1)\) also suffices. Hence
\[
\Gamma(s)\le q(s)\le
\frac{6(e-1)}{7e-4}+\frac e{7e-1}<1,
\]
with exact positive gap
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac e{7e-1}\right)
=\frac{17e-2}{(7e-4)(7e-1)}>0.
\]
Thus no V-C4 inverse is admitted either.

### 2.3 Separate mixed-P-target C inverses: do not reuse the R-pair estimate

The three formal C inverse identities counted in ROUND17 §2.2 have the same broad signature \((e-1)\)-odd \(+C_4+\) one 2-cycle, but their old 2-cycle is supported in S. They are not the V-R inverse above, so \(r_s\ge2(e-3)\) is inapplicable.

For each mixed-P-target formal C identity, \(L=e-1,m=1\), and the retained C4 contributes to
\[
A_s=\frac23+\frac{e}{2(e-1)}=\frac{7e-4}{6(e-1)}.
\]
Regardless of its actual r_s,
\[
K(s)\le\frac1{A_s}=\frac{6(e-1)}{7e-4}.
\]
Its odd cycle has no two disjoint F-chords, so S(s)=0; m=1 gives P(s)=0; the C4 gives \(C(s)\le4/(7e-1)\). Therefore
\[
\Gamma(s)\le q(s)\le
\frac{6(e-1)}{7e-4}+\frac4{7e-1}<1,
\]
since
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac4{7e-1}\right)
=\frac{7e^2-15e+14}{(7e-4)(7e-1)}>0.
\]
All three formal mixed-P C inverses fail original qualification. ROUND17 §2.2 has been corrected to use this argument, not the invalid R-pair r_s estimate.

### 2.4 No other current rows enter the V columns

The local V target has one singleton root and two even cycles. Old one-odd S/C/P operations produce T2 targets with two odd cycles, so cannot enter. ROUND13 §2 records the round-8 spectrum separation excluding modern A/P/B rows from the local V/D spectra. MAIN is unavailable on this carrier: \(\Delta(G)\ge e-3\), while its parameter \(k=(n-1)/2=(e+4)/2\) satisfies \(k<\Delta(G)+2\) for \(e\ge18\). F is connected, excluding the independent-odd-component extension. The target's long R cycle and remaining five-point support S recover the fiber, so no different K5 fiber has the same V target.

Thus the actual external old-I occupation of all 30 local V columns is exactly zero.

## 3. Restored fixed-carrier K5 completion

ROUND18's other ingredients remain valid and are unchanged:
- every original-\(\Gamma\)-qualified D row has \(S=C=0\), \(K\ge2-14/e>1\), and \(\eta\le24/(7e-1)<1\);
- each fixed D row has four distinct legal P outputs, with \(1/4\) assigned to each;
- each used P target has at most 18 formal external old S/C/P inverse identities, and the source-by-source round-9 T2 audit shows no external qualified edge is amplified; hence \(h_Z(t)\le18/(7e-1)<1/4\) for e>=18;
- all selected D rows are replaced as complete unit rows, removing their old I load from the 15 D columns.

The V audit in §2 now supplies the previously missing zero external old-I load on the 30 V columns. The other row-family exclusions in §2.4 complete the external inventory. Hence the fixed K5 44-by-45 fractional Hall relation has \(\delta=0,H=0\) and completes all 24 P and 20 B rows. Its deleted-column expansion property is the fixed finite 44-by-45 kernel checked by the 1,440 min-cut script recorded in ROUND14; this is a finite local certificate, not graph-order enumeration or Lean/CI.

**Strict analytic conclusion:** for the specified R14 Hamilton-path carrier, its entire local K5 P/B pool is covered for every \(e=6k\ge18\). The earlier \(e\ge180\) round-17 result is also strict but weaker. This is not a theorem for arbitrary high-z K5 fibers or all Hamilton-path graphs.

## 4. ROUND25 boundary I rows: exact target collision test

ROUND25's uniform factor \(\alpha_m\) and this round's induced-cycle flag were safe over-approximations. The actual collision can be tested exactly, including the deterministic selected-cycle rule.

### 4.1 Canonical zero-domino source and exact inverse

ROUND25 now fixes the deterministic selector: among the actual odd-cycle supports, choose the lexicographically least sorted support tuple under the graph's fixed vertex order. This does not label or orient any cycle.

Fix an I target \(t\), with singleton root \(v\), \(m_t\) remaining dominoes, endpoint set \(M_t\), and \(U_t=\{v\}\cup M_t\). A zero-domino source from ROUND25 maps to t if and only if all of the following hold:

1. \(m_t\ge2\), and \(F[M_t]\) is an induced path on \(2m_t\) vertices;
2. the \(m_t\) target domino pairs are exactly the alternating consecutive pairs along that path;
3. \(v\) has exactly two F-neighbors in \(M_t\), and they are the two endpoints of the path. Equivalently, \(F[U_t]\) is an induced chordless cycle \(C_{2m_t+1}\);
4. every other odd cycle retained in t is an induced odd cycle of length at least five, the reconstructed family has no triangle, and F is connected;
5. \(U_t\) is the lexicographically least support among \(U_t\) and all retained odd-cycle supports.

The target's even-cycle family (including the I-created even cycle) is retained as E by the zero-domino source. Thus the five conditions are sufficient as well as necessary. The source is uniquely reconstructed from t except for the two orientations of \(C_{2m_t+1}\). Hence the exact zero-domino column load is
\[
h_0(t)=\frac{2}{2m_t+1}
\]
when these conditions hold, and zero otherwise. There is no hidden multiplicity from choosing one of the \(k\) odd cycles: the selector is deterministic and the support U_t is recovered from the target.

Let \(\chi(t)\in\{0,1\}\) be the indicator of this **full** test, not merely the induced-cycle necessary test. Set
\[
\rho(t)=\frac{2\chi(t)}{2m_t+1}.
\]
For every I edge entering t, multiply its original weight by \(1-\rho(t)\). The original I column load is at most one, so the combined I plus zero-domino load remains at most
\[
1-\rho(t)+h_0(t)\le1.
\]
For \(m_t=0,1\), \(\chi(t)=0\) automatically because the zero-domino source cycle has length at least five.

### 4.2 Exact source-side collision count

Fix an I source \(s=(Q_1,\ldots,Q_k,E,M)\) with \(m=|M|\). For channel i and root \(v\in Q_i\), let x,y be the two Q_i-neighbors of v. For a borrowed domino \(p=\{a,b\}\in M\), the I operation is legal precisely when at least one cross-pairing \(xa,yb\) or \(xb,ya\) consists of F-edges. Let
\[
\nu_i(v,p)\in\{0,2,4\}
\]
be the actual number of legal outputs, counting the two orientations of each legal cross-pairing.

The candidate zero-domino support is \(U_{v,p}=\{v\}\cup(V(M)\setminus V(p))\). It is a genuine collision only if:
- \(F[V(M)\setminus V(p)]\) is an induced path on \(2m-2\) vertices;
- the remaining matching \(M\setminus\{p\}\) alternates along this path;
- v has exactly two F-neighbors in the remaining matching vertices, and they are the path endpoints;
- the retained \(k-1\) odd cycles and the deterministic selector satisfy §4.1.

All legal I outputs for a fixed \((i,v,p)\) have the same collision status: they have the same singleton root, remaining matching, retained odd cycles and selector test; only the new even-cycle orientation/cross-pairing varies. Let \(\chi_i(v,p)\) denote this exact status.

There is an immediate degree filter. Put
\[
d_F(v,M)=|N_F(v)\cap V(M)|.
\]
A true collision leaves exactly two such neighbors after deleting the two endpoints of p. Therefore:
- \(d_F(v,M)<2\) or \(d_F(v,M)>4\): no candidate p;
- \(d_F(v,M)=3\): p must delete exactly one of the three F-neighbors, so at most three matching pairs can qualify before the path/alternation/I-legality tests;
- \(d_F(v,M)=4\): p must consist of two of those four F-neighbors, so at most two matching pairs can qualify before the remaining tests;
- \(d_F(v,M)=2\): p must avoid both F-neighbors; the induced-path, alternating-matching and actual I cross-pairing tests are decisive. No uniform bound on the number of such p has been proved.

In particular, \(d_F(v,M)>4\) is an immediate no-collision certificate. This degree filter is only necessary; it never promotes a candidate without the exact path, matching, and selector checks.

The actual original I row mass is
\[
W_I(s)=\sum_{i=1}^k\sum_{v\in Q_i}\sum_{p\in M}
\frac{\nu_i(v,p)}{4L_iA_i},
\qquad A_i=\Phi(E)+\frac{L_i+1}{2L_i}.
\]
This is the **actual** row mass from the enumerated legal I outputs. \(K_k(s)\) from ROUND21 is only a lower bound for \(W_I(s)\), not its value.

The exact mass removed by target-local reweighting is
\[
\boxed{
\ell_{\rm exact}(s)=
\frac{2}{2m-1}
\sum_{i,v,p}
\frac{\chi_i(v,p)\nu_i(v,p)}{4L_iA_i}
}
\quad(m\ge3).
\]
Thus the exact row-preservation condition is
\[
\boxed{W_I(s)-\ell_{\rm exact}(s)\ge1.}
\]
The easier \(K_k(s)\ge1+\ell_{\rm exact}(s)\) remains sufficient, but must not be described as an equality for the original I row. If no \((i,v,p)\) passes the exact test, then \(\ell_{\rm exact}=0\), and every source with \(K_k(s)\ge1\) keeps its full row. This yields a strict unbounded joint Hall theorem for the union of the ROUND25 zero-domino rows and every I source satisfying the displayed exact row condition: all columns have load at most one, and every included row has mass at least one.

### 4.3 What the degree split does and does not close

For \(d_F(v,M)=3,4\), the number of borrowed pairs to inspect is at most three or two, respectively, before the stricter tests. For \(d_F(v,M)>4\), there is no collision. The remaining difficult case is \(d_F(v,M)=2\): the borrowed pair must avoid the two root-neighbors, and the induced path must have those same two vertices as endpoints. The matching must alternate along that path, and the pair must also reconnect the two Q_i-neighbors in F. This is much stronger than merely testing \(F[U_t]\) for a cycle.

No universal estimate has yet been proved that
\[
\ell_{\rm exact}(s)\le W_I(s)-1
\]
for every ROUND25 boundary source. In particular, \(K_k(s)\ge1\) alone does not pay for a positive exact collision loss, and the lower bound \(K_k\) cannot be substituted for \(W_I\).

A verifiable rerouting condition is available. Let
\[
\delta(s)=\max\{0,1-[W_I(s)-\ell_{\rm exact}(s)]\}
\]
be the row deficit after exact target reservations. For the deficient source set Z, let \(A(s)\) be its legal alternate positive targets not already reserved by zero-domino traffic, and let \(c(t)\) be the actual residual column capacity after all retained current rows and all target reservations have been charged. A rerouting exists if the source-to-alternate-target network admits a flow \(g(s,t)\ge0\) with
\[
\sum_{t\in A(s)}g(s,t)=\delta(s),\qquad
\sum_s g(s,t)\le c(t).
\]
Equivalently, its capacitated Hall inequalities
\[
\sum_{s\in X}\delta(s)\le\sum_{t\in N_A(X)}c(t)
\]
must hold for every subset X of deficient sources. This is a checkable repair criterion on the actual residual table; no such universal flow has been established yet.
## 5. Evidence status

Strict analytic:
- both V-column I-inverse types on the fixed R14 carrier fail original \(\Gamma\ge1\);
- the three mixed-P-target formal C inverses fail original qualification using their S-supported domino placement;
- no old one-odd, modern A/P/B, MAIN, component-extension, or other-fiber current row enters the fixed V columns;
- the specified carrier's K5 local P/B pool is completely covered for all \(e=6k\ge18\);
- exact target-local I reweighting by the full zero-domino inverse test (induced path, alternating matching, root endpoints, retained-cycle restrictions, and deterministic selector) preserves every target column capacity;
- the actual I row mass \(W_I(s)\), exact loss \(\ell_{\rm exact}(s)\), and the sufficient condition \(W_I(s)-\ell_{\rm exact}(s)\ge1\).

Conditional / open:
- no universal proof yet that \(\ell_{\rm exact}(s)\le W_I(s)-1\) for all ROUND25 boundary I sources; the d=2 candidate/path structure is the first open case;
- no arbitrary high-z K5 V-survivor theorem;
- no k=3 shared short-cycle proof;
- no arbitrary-n Narayanan inequality.

Issue audit follow-up: [ISSUE22_24_V_CLOSURE.md](../audit/narayanan01/round26/ISSUE22_24_V_CLOSURE.md). Issues #20–#24 remain open with zero comments. PR #5 remains Draft/unmerged.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

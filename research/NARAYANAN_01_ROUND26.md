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

Each of a,b has exactly \(e-3\) G-neighbors among the remaining R-path vertices, since \(F[R]\) is precisely the chordless cycle. The root v is F-adjacent to a,b for this inverse. Hence
\[
r_s=e_G(V(Q),V(M))\ge2(e-3)>e-1=L
\quad(e\ge18).
\]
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

## 4. ROUND25 boundary I rows: target-local rather than uniform scaling

ROUND25 uniformly scaled every I edge from an m-domino source by \(\alpha_m=(2m-3)/(2m-1)\). That protects every potentially colliding target, but can waste capacity on I targets that have no zero-domino inverse.

Fix an I target t. Let \(m_t\) be its number of remaining 2-cycles, and let
\[
U_t=\{\text{singleton root}\}\cup
\{\text{all endpoints of the }m_t\text{ remaining 2-cycles}\}.
\]
A zero-domino inverse in ROUND25's source family requires \(m_t\ge2\) and
\[
F[U_t]\cong C_{2m_t+1}
\]
as an **induced chordless cycle**. This is necessary because the source odd cycle is induced and its support is recovered exactly from the root and all output-domino endpoints. It is not alone sufficient: the target domino pairs must also be the consecutive pairing of \(U_t-\{\text{root}\}\) along that cycle, the retained odd components must satisfy the zero-domino source conditions, and the deterministic selected-cycle rule must choose the recovered cycle. Therefore the induced-cycle test is a safe, computable over-approximation of the actual collision set.

For an I source with m>=3, \(m_t=m-1\). Define the conservative target flag
\[
\chi(t)=
\mathbf1\!\left[m_t\ge2\text{ and }F[U_t]\cong C_{2m_t+1}
\text{ induced}\right],
\qquad
\rho(t)=\frac{2\chi(t)}{2m-1}.
\]
Any actual zero-domino load is at most \(\rho(t)\): if \(\chi=0\), no zero-domino inverse exists; if \(\chi=1\), at most the two orientations of the recovered induced cycle contribute, each with weight \(1/(2m-1)\).

Now reweight **only edges entering flagged columns**:
\[
\boxed{w'_I(s,t)=(1-\rho(t))w_I(s,t).}
\]
The original ROUND21 I load at any target is at most one, so the new I load is at most \(1-\rho(t)\); adding the zero-domino load gives at most one. Unflagged columns retain their full I weights. For m=1,2 there is no overlap: \(m_t=0,1\), while a zero-domino source has an odd cycle of length at least five and therefore at least two output dominoes. No I scaling is needed.

For a fixed I source s, let \(d^{\rm cand}_i(s)\) be the number of its actual I outputs from channel \(Q_i\) whose target has \(\chi=1\). Since each edge in that channel has weight \(1/(4L_iA_i)\), the exact row loss is
\[
\ell(s)=\frac{2}{2m-1}
\sum_i\frac{d^{\rm cand}_i(s)}{4L_iA_i}.
\]
Thus a sufficient row condition is
\[
\boxed{K_k(s)\ge1+\ell(s).}
\]
If one counts candidate root/borrowed-pair choices \(c_i(s)\), each with at most four I outputs, then
\[
d^{\rm cand}_i(s)\le4c_i(s),\qquad
\ell(s)\le\frac{2}{2m-1}\sum_i\frac{c_i(s)}{L_iA_i}.
\]
This is a genuine target-local improvement: if no I output of s passes the induced-cycle test, \(\ell(s)=0\), and the full ROUND21 boundary condition \(K_k(s)\ge1\) is retained without any scaling. It also gives a direct computable certificate for intermediate boundary rows.

What remains open is a universal bound on \(c_i(s)\) or \(\ell(s)\) in terms of the surplus \(K_k(s)-1\), for every source with
\[
1\le K_k(s)<\frac{2m-1}{2m-3}.
\]
The induced-cycle test alone does not yet provide such a bound: several different omitted matching pairs may each leave a root-plus-domino support that is an induced odd cycle. No claim is made that all ROUND21 boundary rows are now covered. The exact first missing lemma is
\[
\ell(s)\le K_k(s)-1
\]
for all such boundary sources, or a structural re-routing of the excess loss into a disjoint positive target layer.

## 5. Evidence status

Strict analytic:
- both V-column I-inverse types on the fixed R14 carrier fail original \(\Gamma\ge1\);
- the three mixed-P-target formal C inverses fail original qualification using their S-supported domino placement;
- no old one-odd, modern A/P/B, MAIN, component-extension, or other-fiber current row enters the fixed V columns;
- the specified carrier's K5 local P/B pool is completely covered for all \(e=6k\ge18\);
- target-local I reweighting by the induced-cycle collision flag preserves every target column capacity;
- the source-specific row-loss formula \(\ell(s)\) and the sufficient condition \(K_k(s)\ge1+\ell(s)\).

Conditional / open:
- no universal proof yet that \(\ell(s)\le K_k(s)-1\) for all ROUND25 boundary I sources;
- no arbitrary high-z K5 V-survivor theorem;
- no k=3 shared short-cycle proof;
- no arbitrary-n Narayanan inequality.

Issue audit follow-up: [ISSUE22_24_V_CLOSURE.md](../audit/narayanan01/round26/ISSUE22_24_V_CLOSURE.md). Issues #20–#24 remain open with zero comments. PR #5 remains Draft/unmerged.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.
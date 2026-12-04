# Narayanan round 17: round-9 T2 inverse audit and a corrected large-e clearing theorem

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-17 started from verified HEAD
`82e1fd2ca84270ba0c48b2149d0112dacd7fa848`.
HANDOFF, ROUND16, the round-9 T2 transport manuscripts, and issues #20/#21
were checked. Both issues remain open; PR #5 remains Draft/unmerged.

## 2. The exact mixed target and its inverse inventory

Keep the round-14/16 Hamilton-path carrier, \(e=6k\ge18\),
\(F[R]=C_e\), \(F[S]=K_5\), and
\(E_0=\{r_0,r_2,r_4,r_6,r_8,r_{10}\}\) as the G-cross-edge endpoints.
Take a good consecutive removed pair \(\{x,y\}\), so its even endpoint
is outside \(E_0\); the odd endpoint is also outside \(E_0\).
For one fixed D source row, fix its matching
\(\{s_as_b,s_cs_d,xy\}\). A good mixed P target has:
- singleton root \(x\);
- triangle \(A=\{y,s_a,s_b\}\);
- retained 2-cycle \(s_cs_d\);
- directed odd cycle \(B=Q\) of length \(e-1\), containing the unique
  S-vertex \(v\) of the old D row and all R vertices except x,y.

Since x is a good endpoint, \(N_F(x)\cap A=A\), so \(d_A=3\).
In B, x is adjacent in F to v and to exactly one of the two R
neighbors of x (the other is y, already in A). Hence \(d_B=2\).

### 2.1 S inverse sources

The round-9 exact inverse-slot formula gives
\[
d_S(t)\le2d_A d_B=12.
\]
Every such inverse source has one odd cycle of length \(e+3\) and
one 2-cycle. It is not an I-ancestor of a K5 V/D column: the V
I-inverse spectrum is \((e-1)\)-odd + 4-cycle + 2-cycle, and the D
I-inverse spectrum is \((e-1)\)-odd + three 2-cycles. Thus these S
inverse rows are not in the round-9 T2-selected set for local V/D
pools. Their S edge is not T2-amplified.

### 2.2 C inverse sources: formal identities are not qualified

There are \(c_A=3\) insertion slots on the mixed triangle A. They give at most three formal C-inverse identities with signature
\((e-1)\)-odd \(+C_4+\) one 2-cycle. **For these mixed-P-target inverses the old 2-cycle is supported in S**, not on the removed R pair. Therefore the estimate \(r_s\ge2(e-3)\) from the separate V-column/R-pair inverse below does not apply and is not used here.

For each such formal source, \(L=e-1\), \(m=1\), and its even skeleton contains the retained \(C_4\), so
\[
A_s=\frac23+\frac{e}{2(e-1)}
=\frac{7e-4}{6(e-1)}.
\]
The original I contribution satisfies
\[
K(s)=\frac{\max(0,1-r_s/L)}{A_s}
\le\frac1{A_s}=\frac{6(e-1)}{7e-4}.
\]
The odd cycle has no two disjoint F-chords: its R-part is a path in \(F[R]=C_e\), and every possible non-cycle chord is incident with its unique S-root. Thus \(S(s)=0\). Since \(m=1\), \(P(s)=0\). The retained four-cycle may contain both R and S vertices; its C channel has at most four eligible vertex positions, so \(C(s)\le4/(7e-1)\). Consequently
\[
\Gamma(s)=K(s)+S(s)+C(s)+P(s)
\le\frac{6(e-1)}{7e-4}+\frac4{7e-1}<1
\quad(e\ge18),
\]
where
\[
1-\left(\frac{6(e-1)}{7e-4}+\frac4{7e-1}\right)
=\frac{7e^2-15e+14}{(7e-4)(7e-1)}>0.
\]
The actual I degree is at most \(4Lm=4(e-1)\), so with edge weight \(1/[4LA_s]\) its I mass is at most \(1/A_s=6(e-1)/(7e-4)\). Its only possible non-I contribution is this C channel, at most \(4/(7e-1)\). Hence the actual row mass \(q(s)\) is bounded by the same right-hand side. Hence all three formal C inverses fail original \(\Gamma\ge1\) and are not admitted old rows. This is a full qualification proof, not an inference from the R-pair estimate.

Separately, for a V-column I inverse whose new cycle is the retained \(C_e\), the old pair is the consecutive R-pair and \(r_s\ge2(e-3)\); that is a different inverse placement and is treated in the Round-26 V-column audit. Do not conflate the two cases.

There is one possible B-edge insertion slot (\(c_B=1\)). It yields the old source triangle + even \(e\)-cycle + one 2-cycle. The existing all-graph low-row lemma gives its entire old row strictly below one, so it fails original \(\Gamma\ge1\) and is not in O.

Thus the three C slots are formal identities but no qualified old C rows. Counting all three in the later 18-slot upper bound remains a conservative overcount.

### 2.3 P inverse sources

There are three ways to pair the root x with a triangle vertex and
pair the other two triangle vertices. Exactly one gives the fixed
D row with matching \(\{xy,s_as_b,s_cs_d\}\), which belongs to the
selected good-row set. The other two give mixed R-S matching pairs.
Their odd cycle is Q and every chord of Q is incident with its
unique S-root v, so S=0; they are not selected into the round-9
T2 transfer.

Hence at most two external qualified P inverse rows remain, neither
T2-amplified.

### 2.4 No modern or other-fiber source omitted

The target spectrum is root + two odd cycles + one 2-cycle.
The actual round-8/9 modern A/P/B output spectra are disjoint from
this T2 spectrum. The retained directed long cycle and the inverse
slots above account for all old S/C/P identities, including alternate
K5 supports: the two mixed P identities are precisely the possible
alternate-support D rows and are already counted among the two
external P inverses. MAIN is unavailable on this carrier, and F is
connected, so the independent odd-component extension does not enter.

## 3. Why the original \(1/D_*\) edge cap survives for this target

The round-9 T2 rule changes a selected old source's whole row only
when that source is an original-\(\Gamma\)-qualified I-ancestor of a
local V/D pool and is assigned to actual S outputs. The S inverse
sources in §2.1 have the wrong even skeleton to be such I ancestors.
The C and external P inverse sources in §§2.2–2.3 have S=0, so they
have no T2 replacement edges and are not selected.

Therefore every qualified external source that can actually send an
edge to t is unselected by T2. Its current S/C/P edge is still at most
its fifth-round weight \(1/D_*(3,e-1)\): row normalization by a
factor at least one and round-8 non-I priority can only preserve or
decrease that edge. This is a source-by-source selection audit, not
a blanket assumption that all post-T2 edges remain below their old
denominator.

For this target
\[
D_*(3,e-1)=7e-1.
\]
The total number of qualified external inverse rows is at most
\(12+3+2=17\). Thus the **actual current** residual satisfies
\[
\boxed{
c_{Z_{\rm good}}(t)
=1-\sum_{o\notin Z_{\rm good}}f(o,t)
\ge1-\frac{17}{7e-1}
=\frac{7e-18}{7e-1}>\frac18
}
\]
for every \(e\ge18\). The inequality is strict already at e=18.

This bound counts all external old identities, including the two
alternate-support P inverses. The 8-target set is private only
relative to the selected good rows of this fixed \((S,R)\) fiber,
not relative to every possible five-set decomposition in the graph.

## 4. Corrected eight-target full-row flow

For a good cutoff, both removed endpoints are F-adjacent to all S.
For the fixed matching of one D row:
- choose either of its two S-S pairs;
- release either endpoint x or y;
- orient the resulting mixed triangle in either direction.

This gives \(2\cdot2\cdot2=8\) legal P targets. The target records
its root, the other R endpoint in the triangle, the selected S-pair,
the retained S-pair, and the directed long cycle; these recover the
old D row uniquely. Hence target sets are pairwise disjoint among
good D rows in this fixed fiber.

Assign \(1/8\) to each of a good row's eight targets. Every row
sums to one; every target receives at most \(1/8\) from the selected
good rows, and §3 proves its full external residual is strictly
larger than \(1/8\). This is now a valid common full-row flow for
all good D rows. It does not rely on the invalid round-15 factor 3.

## 5. Bad rows and the large-e local completion

There are at most 12 bad cutoffs per root, hence at most
\[
5\cdot12\cdot3\cdot2=360
\]
bad D rows.

For every D source, \(S=0\), since all chords of its odd cycle
are incident with its unique S-root; consequently it is not selected
into the round-9 S/T2 transfer. Its round-8 I mass is
\(1-\eta\le1\). The I-degree lower bound is
\[
d_I\ge4(e-1)\cdot3-4(2e+4)=4e-28\ge2e
\quad(e\ge18).
\]
Thus each bad row has at most one edge into its designated local D
column, of weight at most \(1/(2e)\), and these weights are not
increased by round-9 T2. The total external load on the 15 local D
columns is at most
\[
H_{\rm bad}\le\frac{360}{2e}=\frac{180}{e}.
\]
The 30 local V columns are now closed by the exact two-type inverse audit in ROUND18 §4.1: choosing the new I cycle to be R gives \(K=0\), \(S=P=0\), \(C=4/(7e-1)\), hence \(\Gamma<1\); choosing the new I cycle to be \(C_4\) gives \(K\le6(e-1)/(7e-4)\), \(S=P=0\), \(C\le e/(7e-1)\), hence \(\Gamma<1\). No qualified old-I V ancestor remains. Other current families are spectrum-excluded as recorded in ROUND18 §4.1.

For \(e\ge180\), \(H_{\rm bad}\le1\). After the good-row flow, the external occupation of the 15 D columns is at most one, and the 30 V columns have zero qualified external old-I occupation. The fixed K5 fractional-flow theorem therefore completes all 44 local P/B rows on the 44-by-45 relation. Thus the round-17 \(e\ge180\) local-completion result is now **strict for the specified Hamilton-path carrier**. It is not a theorem for arbitrary high-degree K5 fibers or all Hamilton-path graphs.

This is a strict analytic result for the stated graph family and
parameter range. It is not a theorem for all Hamilton-path graphs,
all high-degree K5 pools, or the arbitrary-n conjecture.

## 6. Evidence status and remaining obligations

Strictly proved in this round:
- exact T2-selection exclusion for each of the 17 external inverse
  identities of a good mixed target;
- \(c_{Z_{\rm good}}(t)\ge(7e-18)/(7e-1)>1/8\);
- eight private targets per fixed good D row and the \(1/8\) full-row
  flow;
- at most 360 bad rows and their \(180/e\) D-load bound at the
  unchanged round-8 priority weights;
- local K5 completion for the specified carrier when \(e\ge180\), with the V-source gap closed by ROUND18 §4.1 / ROUND26; no general high-degree-fiber theorem follows.

Historical obligation subsequently resolved: ROUND18's four-output construction lowers the fixed-carrier threshold from \(e\ge180\) to \(e\ge18\); ROUND26 / ROUND18 §4.1 supplies the complete V-column qualification proof. This does not claim the same improvement for arbitrary fibers.

Conditional / not proved:
- extending the T2 inverse-selection audit to arbitrary high-degree
  K5 fibers;
- a universal theorem for all Hamilton-path graphs or arbitrary n.

Finite evidence inherited:
- the 1,440 fixed-K5 min-cut checks only verify the fixed local
  44-by-45 kernel.

No Lean, Lake, or CI was run. The round-15 withdrawn claim remains
withdrawn; the round-14 local overload statement is unchanged.

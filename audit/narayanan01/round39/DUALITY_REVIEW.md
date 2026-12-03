# ROUND39 missing-edge / safe-output duality and a cyclic normalization reserve

Author worksheet and analytic proof. This file does not claim an
independent verification verdict, a Lean result, or the main conjecture.
Only the symmetric \(0/1\) target
\(\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)\) is in scope:
\(F=\overline G\), and \(H\) counts directed Hamilton vertex orderings,
with reversal separate and no last-to-first condition.

## 1. Read state and exact dependencies

Starting actual HEAD was
1f1b3e2072350f69f9d57633bca91e120fc52372, on the assigned research
branch. The following files were hashed before derivation:

| File | SHA-256 |
| --- | --- |
| HANDOFF.md | f820a4170582d16939e292073dff7ac0ddb82d565e1608802c03cb716ea0d30e |
| research/NARAYANAN_01_ROUND38.md | dede86db0d5f15989fc23dac95566025185509a25a7927220243e087b52838a8 |
| research/NARAYANAN_01_ROUND37.md | b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86 |
| research/NARAYANAN_01_ROUND36.md | fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a |
| research/NARAYANAN_01_ROUND21.md | 32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c |
| research/NARAYANAN_01_ROUND25.md | fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d |

The live HANDOFF and ROUND38 §§2–3, 8–10 were read, together with
ROUND37 §§2–5, ROUND36 §§2–4 and the original ROUND21/25 source,
weight and inverse definitions. All row normalizations below are
complete original-row normalizations
\[
 f_{st}=\beta_{st}/W_s,\qquad
 W_s=\sum_{\text{all actual legal }t}\beta_{st}.
 \tag{D1}
\]
Every other root and odd-cycle channel remains in \(W_s\). Original
qualification is still \(K(s)\ge1\), not \(W_s\ge1\).

This derivation supplies a new sufficient structural domain for
ROUND38 (38.35). It does not assert that this domain is necessary.
The main conjecture and unrestricted general-\(F\) source-union problem
remain open.

## 2. Exact missing-edge versus legal-pattern identity

Fix one true collision root/channel \((s,C,v)\) of degree \(d=4\).
Let \(L=|C|\ge3\), \(M\) contain \(m\) pairs, and let \(x,y\) be the
two actual cyclic neighbors of \(v\). The unique type-2 collision
pair is \(p\). Put \(D=M\setminus\{p\}\).

There are exactly two type-1 pairs in \(D\), and its other \(m-3\)
pairs are type 0. For \(q=\{a,b\}\in D\), write
\[
 \kappa(q)=\mathbf1_{\{xa,yb\in F\}}
          +\mathbf1_{\{xb,ya\in F\}},\qquad
 P=\sum_{q\in D}\kappa(q).
 \tag{D2}
\]
This counts actual cross patterns, not matching pairs. All these
patterns give outputs outside **every** ROUND25 pool: the remaining
root degree is three or four, respectively.

The two patterns at one pair use four distinct cross edges. Each
blocked pattern therefore requires a distinct missing edge. Let
\(J\) be the number of these patterns for which both required cross
edges are missing. Pattern by pattern,
\[
 e_G(\{x,y\},V(D))=2(m-1)-P+J.
 \tag{D3}
\]
The root has exactly \(2m-4\) missing edges to \(M\). Partitioning all
old-cycle-to-matching missing edges by their endpoint in \(C\) gives
the exact identity
\[
\boxed{
r_C=4m-6-P+J
 +e_G(\{x,y\},V(p))
 +e_G(C\setminus\{v,x,y\},V(M)).
}
\tag{D4}
\]
In particular \(r_C\ge4m-6-P\). Counting only the number of pairs
with at least one legal pattern would make the correction wrong.

For \(A_C=\Phi(E)+(L+1)/(2L)\), let
\[
 K_{\rm oth}(s)=
 \sum_{Q\ne C}\frac{(|Q|m-r_Q)_+}{|Q|A_Q}.
\]
The resulting original-gate upper bound is
\[
\boxed{
 K(s)\le
 \frac{((L-4)m+6+P)_+}{L A_C}
 +K_{\rm oth}(s).
}
\tag{D5}
\]
The positive part and the complete other-channel sum are essential.
For example, \(P=0\) does not exclude a qualified row when \(L\ge5\).
It only forces the quantitative amount
\[
 K_{\rm oth}(s)\ge
 \left(1-\frac{((L-4)m+6)_+}{L A_C}\right)_+
 \quad\text{when }K(s)\ge1.
 \tag{D6}
\]
Whether that amount can be used through another channel requires its
own actual-output capacity proof. Equation (D6) does not assume one.

## 3. Exact same-root thresholds, including small \(m\)

Let \(P_1\) and \(P_0\) count the legal patterns on the type-1 and
type-0 pairs. By ROUND38's allocation of each actual missing-block
resource across all claimants and both old directions, these patterns
provide
\[
 C_\rho=w(P_1+4P_0),\qquad
 w=\frac1{4L A_C}.
 \tag{D7}
\]
Let \(n_\rho\) be the number of distinct selected pool outputs at this
root. All use \(p\), so \(n_\rho\le2\kappa(p)\le4\). For the usual
uniform insertion \(h=2/(2m-1)\), their complete allowed withdrawal is
\(n_\rho hw/W_s\). The exact test of that upper allowance against
these pattern caps is
\[
 W_s(P_1+4P_0)\ge n_\rho h.
 \tag{D8a}
\]
In particular the following sufficient bound is uniform over all
possible selected-pool families:
\[
\boxed{
 W_s(P_1+4P_0)\ge4h=\frac8{2m-1}.
}
\tag{D8}
\]
All four pool outputs share this one root/channel account.

The next table uses the worst case \(n_\rho=4\). When the collision
pair has only one legal pattern, \(n_\rho\le2\), and a single safe
type-1 pattern already suffices for every \(m\ge3\), since \(2h<1\).

| \(m\) | What one legal type-1 pattern supplies when \(n_\rho=4\) | What suffices without additional normalization information |
| --- | --- | --- |
| 3 | It suffices if \(W_s\ge8/5\) | Two type-1 patterns; there is no type-0 pair |
| 4 | It suffices if \(W_s\ge8/7\) | Two type-1 patterns, or one type-0 pattern |
| \(\ge5\) | It always suffices, since \(W_s\ge1\) | Any one legal pattern |

One pattern has two actual directed outputs. If it is type 1 and
the root loss is divided equally over them, each increment is at most
\(2hw/W_s\), which fits the **per-old-direction** cap \(w/2\)
exactly when \(W_s\ge4h\). This verifies that (D8) has not collapsed
the two old source directions or assigned either a second reserve.
Type-0 patterns use the larger cap \(2w\) per actual edge.

## 4. One actual even cycle: a structural inverse formula

Fix an actual ROUND25 pool column \(t\), singleton \(v\), induced
support \(U\) of size \(2m-1\), and remaining matching \(D\).
Fix an actual even cycle
\[
 R=(r_0,\ldots,r_{q-1})\in E_t,\qquad q\ge6,
\]
whose root word is all ones: \(vr_i\in F\) for every \(i\).
Indices in this section are cyclic.

Every adjacent borrowed block \(p_j=\{r_j,r_{j+1}\}\) is usable.
Its old cycle has length \(L=q-1\), matching \(D\cup\{p_j\}\),
root degree four, and actual cyclic neighbors
\[
 x_j=r_{j-1},\qquad y_j=r_{j+2}.
 \tag{D9}
\]
It has exactly two old directions. The two directions have the same
complete degree, \(K\), and \(W\); they remain distinct actual rows.

Define quantities from the graph and this one actual cyclic order:
\[
\begin{aligned}
 \delta_i&=e_G(\{r_i\},V(D)),&
 T&=\sum_i\delta_i,\\
 \chi_j&=e_G(\{r_j,r_{j+1}\},
                  V(R)\setminus\{r_j,r_{j+1}\}),&
 \chi_*&=\max_j\chi_j,\\
 a&=(q-1)\Phi(E_t),&
 s_j&=\delta_j+\delta_{j+1}.
\end{aligned}
\tag{D10}
\]
Thus \(0\le\delta_i\le2m-2\),
\(0\le s_j\le\min(T,4m-4)\), and \(\sum_j s_j=2T\).
No clique assumption on \(R\)'s vertex support is made.

The complete missing-edge count of its reconstructed operated channel
is exactly
\[
 r_{C_j}=2m-4+T-s_j+\chi_j.
 \tag{D11}
\]
Consequently
\[
 K_C(j)=
 \frac{((q-3)m+4-T+s_j-\chi_j)_+}{a}.
 \tag{D12}
\]
The other channels have whatever their actual original contributions
are. They have not been declared inactive.

Let \(P_j\) be the pattern count (D2) for \(x_j,y_j,D\), and put
\(\mathcal B=\{j:P_j=0\}\). By (D3), a no-exit block satisfies
\[
 \delta_{j-1}+\delta_{j+2}\ge2m-2.
 \tag{D13}
\]
Each vertex deficit \(\delta_i\) appears in this sum for at most two
indices \(j\). Therefore
\[
\boxed{|\mathcal B|\le T/(m-1).}
\tag{D14}
\]
The statement is about adjacent inverse blocks in the same actual
directed \(R\). It does not borrow capacity from another tour or pool.

## 5. Cyclic normalization-reserve lemma

Assume first the graph-theoretic budget
\[
\boxed{
 (q-3)m+4-T-\chi_*\ge a.
}
\tag{D15}
\]
Then (D12) implies
\[
 K(s_{j,\pm})\ge K_C(j)\ge1+s_j/a,
 \qquad W_{j,\pm}\ge1+s_j/a.
 \tag{D16}
\]
In particular all these formal inverse identities pass the original
gate. Every other channel is still included in the complete \(W\).

Let \(w=1/(4a)\). For the current table, define
\[
 b_j=\frac{f_{j,+}+f_{j,-}}{2w}.
 \tag{D17}
\]
If one or both inverse directions are not in the selected old family,
their weight in this formula is zero. Hence, for every selected
subfamily as well as for the complete original qualified family,
\[
0\le b_j\le\frac{a}{a+s_j}.
\tag{D18}
\]
Using both actual directions explicitly, the cycle's full current load
and its no-exit part are
\[
 H_R=2w\sum_jb_j,\qquad
 B_R^{\rm noexit}=2w\sum_{j\in\mathcal B}b_j.
 \tag{D19}
\]
Its formal total budget is \(2qw\).

The normalization deficit of the whole actual cycle, including the
slots not occupied by the selected old family, obeys
\[
\begin{aligned}
 \frac{2qw-H_R}{2w}
 &=\sum_j(1-b_j)\\
 &\ge\sum_j\frac{s_j}{a+s_j}\\
 &\ge\frac{2T}{a+\min(T,4m-4)}.
\end{aligned}
\tag{D20}
\]
Meanwhile, (D14) and \(b_j\le1\) imply
\[
 \frac{B_R^{\rm noexit}}{2w}\le\frac{T}{m-1}.
 \tag{D21}
\]
Therefore the following structural condition suffices:
\[
\boxed{
 a+\min(T,4m-4)\le(m-1)(2m-3).
}
\tag{D22}
\]
Indeed, \(h/(1-h)=2/(2m-3)\), and (D20)–(D22) give
\[
 2qw-H_R\ge\frac{h}{1-h}B_R^{\rm noexit}.
 \tag{D23}
\]
Writing \(A_R=H_R-B_R^{\rm noexit}\), this is exactly
\[
\boxed{
 A_R+\frac{B_R^{\rm noexit}}{1-h}\le2qw.
}
\tag{D24}
\]
This is a derived actual-column reserve inequality. It is not an
assumed Hall inequality or an assumption that no-exit rows can move.
Those rows are frozen.

If \(T=0\), there are no no-exit blocks and (D24) follows directly
from \(H_R\le2qw\); (D22) is then unnecessary.

### 5.1 A simple unbounded parameter domain

Under (D15),
\[
 a+\min(T,4m-4)\le a+T
 \le(q-3)m+4-\chi_*.
\]
For
\[
\boxed{m\ge5,\qquad6\le q\le2m-4,}
\tag{D25}
\]
the last expression is at most
\[
 (2m-7)m+4
 <(m-1)(2m-3).
\]
Thus (D22) is automatic throughout (D25).

The simpler but more restrictive sufficient condition
\[
 a\le(m-1)(2m-7)
 \tag{D26}
\]
also implies (D22), without a bound on \(q\). It is not the sharp
version of the lemma.

### 5.2 Keeping explicit other-channel help

Suppose a number \(0\le\nu\le1\) is independently proved to satisfy
\[
 K_{\rm oth}(s_{j,\pm})\ge\nu
 \quad\text{for every actual inverse }j,\pm.
\]
Then (D15) may be replaced by
\[
 (q-3)m+4-T-\chi_*\ge a(1-\nu).
 \tag{D27}
\]
The right side is nonnegative. Thus the positive part in (D12) is
legitimately removed, and adding the actual other-channel lower bound
again gives (D16). Condition (D22) must still be checked: the simple
automatic implication (D25) used the stronger hypothesis (D15).

This variant uses other channels only to lower the current normalized
inverse load; it does not spend their outputs or assert any
other-channel exit. Any separate other-channel rerouting must retain
its own shared actual-output ledger.

## 6. Explicit common-table consequence and (38.35)

Take the complete normalized original-qualified I table, or any selected
subfamily of it, and any family of ROUND25 groups, with both missing
directions assigned jointly and \(h=2/(2m-1)\) at each root. Include
all other current same-spectrum load if it is present; the statement
here has no unspecified frozen competitor.

Assume every actual even cycle at every selected pool column is of
one of the following types:

1. It has the ROUND37 sparse reserve \(b_R\le(1-h)|R|\); freeze all
   its incoming I edges.
2. It has all-one root word, \(m\ge5\), \(q\ge6\), and satisfies
   (D15), (D22), or the precise other-channel variant (D27), (D22).
   Freeze exactly its \(P_j=0\) inverse edges.
3. An already proved independent certificate supplies the same
   cycle inequality \(A_R+B_R/(1-h)\le2qw_R\), with a shared
   restoration certificate for its movable edges.

All certificates in item 3 must divide their restoration caps in the
same common actual-column ledger as item 2, or use separately proved
disjoint resources. Independent validity in isolation would not justify
spending the same outside-column resource twice.

In type 2, every other inverse has \(P_j>0\). Choose one of its
actual legal patterns, with a fixed deterministic ordering independent
of the old orientation, and retain both output directions. By §3,
\[
 C_\rho\ge w,\qquad
 \sum_{t\text{ at }\rho} h f_{\rho t}
 \le4hw/W_s<w
 \quad(m\ge5).
 \tag{D28}
\]
The sum is over **all** selected pool outputs of that actual root.
Its unique collision pair gives the four-output bound. These exits
are proved before selecting any withdrawal.

Sum the cycle inequalities over all actual even cycles. Their formal
budgets satisfy \(\sum_R2|R|w_R=1\), so, for movable load \(A_t\),
frozen load \(B_t\), and \(H_t=A_t+B_t\),
\[
 A_t+\frac{B_t}{1-h}\le1.
 \tag{D29}
\]
Equivalently, \((1-h)(1-H_t)\ge hB_t\), which yields
\[
 \delta_t=(H_t+h-1)_+\le hA_t.
 \tag{D30}
\]
Use the actual minimal withdrawal
\[
 x_{\rho t}=
 \begin{cases}
  (\delta_t/A_t) f_{\rho t},&A_t>0\text{ and }\rho\text{ movable},\\
  0,&\text{otherwise}.
 \end{cases}
 \tag{D31}
\]
At a root/channel sum its losses across all pools once and restore
this amount into its chosen outside outputs. Equation (D28) pays
for the combined loss. Each actual invalid-block resource is shared
across all claimants and both source directions exactly as in
ROUND38 §3. The normalized baseline from every other actual inverse
and every other actual even cycle remains protected.

Every old row is restored once, every selected new actual row has
mass one, and every column stays at most one. In particular, for
every set \(Z\) of selected pool columns,
\[
 \sum_{t\in Z}\delta_t
 =\sum_\rho\sum_{t\in Z}x_{\rho t}
 \le\sum_\rho
 \min\left\{C_\rho,\sum_{t\in Z}h f_{\rho t}\right\}.
 \tag{D32}
\]
This proves ROUND38 (38.35) on the stated domain by a concrete
simultaneous allocation, rather than assuming its cut inequalities.

The theorem allows arbitrary numbers of groups, actual tours,
spectator directions, roots, retained even cycles and participating
rows. The same actual row may participate in many groups. Its
normalization, restoration and all column resources are nevertheless
counted once.

## 7. Boundary-row realization: this is not a high-margin row filter

The reserve can freeze a no-exit row with \(K=W=1\). A concrete local
realization has
\[
 m=5,\quad q=6,\quad
 T=8,\quad\chi_*=0,\quad a=11,\quad\Phi(E_t)=11/5.
\]
Take the six vertices of \(R\) to span \(K_6\), with root \(v\)
adjacent to all of them. Let one vertex \(z\in R\) miss every
endpoint of \(D\), while every other \(R\) vertex sees all of \(D\).
The induced support \(U=\{v\}\cup V(D)\) is \(C_9\).
Realize the displayed \(\Phi\) using the actual \(C_6\) and three
retained \(C_{16}\)'s:
\[
 \frac6{2\cdot5}+3\frac{16}{2\cdot15}
 =\frac35+\frac85=\frac{11}5.
\]
Retain four induced odd satellites of length at least five. Attach
each of the three even \(C_{16}\)'s and each of the four odd satellites
to \(v\) by one individual bridge, with no other matching cross edges.
This makes \(F\) connected. The selector is fixed by putting \(v\) before the other
odd supports. Thus the other odd channels have both \(K_i=0\) and
actual degree zero for the row under discussion.

Choose either adjacent block whose old path has \(z\) as one of
the two neighbors of \(v\). Then \(s_j=0\), \(P_j=0\), and
\[
 r_C=4m-6=14,\qquad
 K_C=(25-14)/11=1.
 \tag{D33}
\]
The only cross nonneighbors in the old cycle are \(v\) and \(z\);
they are adjacent in its actual \(C_5\), so no root has these two
vertices as its cyclic neighbors. The double-G correction is zero.
Its complete I degree is \(4(25-14)=44\), and
\[
 w=1/44,\qquad W=1.
 \tag{D34}
\]
The row is not admitted by the old ROUND25 high-margin threshold
\((2m-1)/(2m-3)=9/7\), and it has no same-root escape.
Condition (D15) holds with equality:
\[
 (q-3)m+4-T-\chi_*=15+4-8=11=a.
 \tag{D35}
\]
The adjacent blocks that remove \(z\) have \(s_j=8\) and
\(K_C\ge19/11\); their smaller normalized weights provide the
same-actual-cycle reserve used in (D20).

This example establishes nonvacuity at the original boundary.
Its other retained cycles have direct slack at this particular root,
so it is **not** presented as a saturated competition witness or
as the round's main endpoint. No finite graph-order sweep was used.

## 8. Remaining gap and failed universal inferences

1. Formula (D4) alone cannot prove a same-root exit from original
   \(K\ge1\). Long \(C\) can have \(P=0\) and \(K=W=1\), as (D33)–(D34)
   and ROUND37's dense example show.
2. The cyclic lemma needs its quantitative qualification budget.
   When (D15)/(D27) fails, one cannot infer the normalized inverse
   domination (D18) from missing-edge counts alone. High other-channel
   contribution or double-G correction can help, but must be counted
   in the actual \(K\) and complete \(W\).
3. A failure of (D22) only means this particular lower estimate of
   the normalization reserve is inconclusive. It is not even a
   demonstrated failure of the exact actual-column inequality (D24).
4. The \(m=3,4\) pattern thresholds in §3 remain explicit. The
   main cyclic theorem's simple parameter domain begins at \(m=5\);
   it does not silently extrapolate a one-pattern cap to smaller \(m\).
5. The proof freezes no-exit roots and uses same-root exits for the
   remaining ones. It does not establish that other-root or
   intermediate-pool relays are unnecessary outside this domain.
6. Failure of any of these certificates would concern the chosen
   restoration recipe. No deficient unrestricted actual \(u=1\)
   Hall cut is produced, and no counterexample to the main inequality
   is claimed.

No author finite diagnostic was executed for this worksheet; the
boundary realization and reserve inequalities are analytic calculations.
No Lean, Lake or CI was run by this author. No repository main,
HANDOFF, issue, PR or remote state was modified by this worksheet.

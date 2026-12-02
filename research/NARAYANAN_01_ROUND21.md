# Narayanan round 21: arbitrary odd count k>=5, short odd cycles, and a complete I-layer column budget

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-21 started from verified branch HEAD
\`644950fd0aa8d94d83f9a2fb7b89e8a7ebf0d52d\`.
HANDOFF, ROUND20, the one-odd S/C/P and even-skeleton I proofs, and issues #20/#21 were read. Both issues remain open; no new related issue was returned. PR #5 remains open, Draft, and unmerged.

## 2. Source domain: an odd number k>=5 of arbitrary odd cycles

Let \(k\ge5\) be odd. A negative source is a full-cover object
\[
s=(Q_1,\ldots,Q_k,E,M),
\]
where the \(Q_i\) are vertex-disjoint directed odd cycles of lengths
\(L_i\ge3\), E is any family of directed even cycles of length at least
four, and M is a matching of \(m\ge1\) 2-cycles. The odd cycles are an
unlabelled family: no ordering or artificial labels are part of the
object. Their vertex supports identify the actual cycles. Long-cycle
rotation is identified, reversal is distinct, and a 2-cycle has one
orientation.

The source is negative because k is odd. The target layer has a singleton
residual path and \(k-1\) retained odd cycles, so it is positive.

For each \(i\), root \(v\in Q_i\), pair \(ab\in M\), either of the two
cross-connection patterns, and either orientation of the resulting even
cycle, apply the already established I operation to \(Q_i\) and ab.
The target contains:
- singleton path [v];
- all \(Q_j\), \(j\ne i\), unchanged;
- one new even cycle of length \(L_i+1\);
- all E and M\\{ab} unchanged.

This is the same I operation as in the earlier one-odd/even-skeleton
proof; only the number of retained odd cycles changes. It does not label
the retained cycles or multiply a target by k.

## 3. One source-row weight across all k choices

Keep
\[
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)},\qquad
A_i=\Phi(E)+\frac{L_i+1}{2L_i}.
\]
For every actual I edge in channel i use
\[
w_I(s,t)=\frac1{4L_iA_i}.
\]
Let \(r_i=e_G(V(Q_i),V(M))\), the number of G-edges between the i-th odd
cycle and all matching vertices. The established even-skeleton I-degree
estimate gives
\[
d_I(s;Q_i)\ge\max(0,4L_im-4r_i).
\]
Hence the full row weight in the single combined I relation is at least
\[
\boxed{
K_k(s)=\sum_{i=1}^k
\frac{\max(0,m-r_i/L_i)}
{\Phi(E)+(L_i+1)/(2L_i)}.
}
\]
Thus every source with \(K_k(s)\ge1\) has a full row. This is an actual
row bound, not a finite sample.

For the explicit unbounded subfamily \(E=\varnothing\), with every
Q_i-M cross pair an F-edge, one has \(r_i=0\) and
\[
A_i=\frac{L_i+1}{2L_i}\le\frac23
\quad(L_i\ge3).
\]
Consequently
\[
K_k(s)=m\sum_{i=1}^k\frac{2L_i}{L_i+1}
\ge\frac32km\ge\frac{15}{2}.
\]
This includes triangles and 5-cycles, not only long odd cycles. Edges
between different odd supports are completely unrestricted: they may
be present or absent. The complete F-join to M makes F connected, so
none of the odd cycles is an independent odd component eligible for the
old component-extension rule.

More generally, E may be nonempty and the Q_i-M cross pairs may be
missing, provided \(K_k(s)\ge1\) and F is connected. This is a
checkable conditional source domain with genuine inter-odd F edges
allowed.

## 4. Exact inverse count for a target: no factor k

Fix a target t in this layer. It contains:
- one singleton root v;
- exactly \(k-1\) actual unlabelled odd cycles;
- a family \(E_t\) of long even cycles;
- the remaining 2-cycles.

An inverse I source chooses one actual even cycle \(R\in E_t\) as the
newly created cycle. If \(|R|=2r\), the consumed old odd cycle has
length \(2r-1\). The exact even-skeleton inverse reconstruction chooses
one of the \(2r\) adjacent two-vertex blocks of R, restores that block
as the borrowed 2-cycle, and closes the remaining path with root v.
There are at most two orientations of the old odd cycle, hence at most
\[
4r=2|R|
\]
inverse identities for this particular actual R.

For every such inverse source, the old even skeleton is
\(E_t\setminus\{R\}\), so its normalization is
\[
A_s=\Phi(E_t\setminus\{R\})+\frac{|R|}{2(|R|-1)}
=\Phi(E_t).
\]
Each inverse edge therefore has weight
\[
\frac1{4(|R|-1)\Phi(E_t)}.
\]
Summing all possible actual new even cycles gives
\[
\operatorname{load}_I(t)
\le\sum_{R\in E_t}
\frac{2|R|}{4(|R|-1)\Phi(E_t)}
=\sum_{R\in E_t}
\frac{|R|}{2(|R|-1)\Phi(E_t)}
=1.
\]
If \(E_t\) is empty there is no I inverse edge.

There is no factor k. The target's \(k-1\) retained odd cycles are
actual unlabelled cycles, not a choice of which source cycle was
consumed. The consumed cycle is reconstructed from the root and the
chosen actual even cycle R. Distinct choices of R are all summed once
in the displayed column load.

This is the same all-even-skeleton inverse accounting as the earlier
I lemma, now for arbitrary odd count k.

## 5. Why old one-odd and modern rows cannot enter this target layer

The target has \(k-1\ge4\) odd cycles.

Every old one-odd source operation in the existing S/C/P table starts
with one odd cycle. S can split it into at most two odd cycles; C
preserves at most one odd cycle while changing an even cycle; P can
create a triangle while retaining the old odd cycle, again at most two.
Thus no old one-odd S/C/P row has an output with four or more odd cycles.

The modern A/B sources start from a triangle and the modern P source
from a 5-cycle. Their recorded operations likewise produce at most two
odd cycles; their J outputs have a different even/2-cycle signature.
MAIN is entirely even. Hence none enters the target spectrum.

For the explicit E-empty complete-join subfamily, F is connected because
every odd cycle is F-joined to every matching endpoint. Therefore the
old independent-odd-component extension has no eligible component and
does not add a competing row. For the broader \(K_k\ge1\) domain, require
F connected as an explicit hypothesis for this same exclusion.

All possible I sources with k odd cycles are already included in the
inverse sum of §4, whether or not their own source-row lower bound
\(K_k\ge1\) holds. Thus restricting the *selected* source subset to
\(K_k\ge1\) only decreases each target load; it does not omit
unselected I competitors.

## 6. Strict unbounded Hall theorem

For the explicit family:
- k is any odd integer at least five;
- each odd cycle may have any odd length at least three;
- E is empty;
- m is any positive integer;
- every odd-cycle/matching cross pair is an F-edge;
- edges between distinct odd supports are arbitrary.

Every selected source row has weight at least \(15/2>1\). Every target
column has total I load at most one, after accounting for every
possible k-odd I inverse and excluding all old one-odd, modern and
component-extension rows by spectrum/connectivity.

For any mixed source subset X,
\[
|X|
\le\sum_{s\in X}\sum_t w_I(s,t)
=\sum_{t\in N(X)}\sum_{s\in X}w_I(s,t)
\le |N(X)|.
\]
Hall therefore gives a common injection of this entire unbounded
negative source family into the existing positive target layer.

This extends the round-20 three-odd, pairwise-F-anticonnected, long-cycle
subfamily in two directions at once: k can be any odd number >=5, and
odd cycles can be triangles or 5-cycles with arbitrary F-edges between
their supports. It is not a K5 construction and uses no graph-order
enumeration.

## 7. Evidence status and first remaining obligation

Strict analytic:
- the combined k-channel I construction and \(K_k(s)\) row lower bound;
- the inverse count \(2|R|\) per actual new even cycle;
- the common column load at most one after summing all even-cycle choices;
- no factor k for unlabelled retained odd cycles;
- exclusion of old one-odd S/C/P and modern A/P/B rows by odd-cycle count;
- exclusion of the independent-component extension in the explicit
  connected-F subfamily;
- a common Hall proof for the stated unbounded family, including
  triangles, 5-cycles, arbitrary odd k>=5, and arbitrary cross-edges
  between distinct odd supports.

Conditional extension:
- arbitrary E and missing Q_i-M cross pairs when \(K_k(s)\ge1\) and F
  is connected. The K_k row inequality is proved, but the graph domain
  is conditional on that explicit row and connectivity check.

Not proved:
- three-odd sources (k=3) with cross-edges between odd supports, where
  one-odd S/C/P and modern rows can share the same two-odd target;
- k=3 sources with short cycles and their mixed old/modern column load;
- sources with \(K_k<1\);
- zero 2-cycles (the I operation here requires m>=1);
- nonempty residual paths;
- the arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 8. Three-odd cross-edge candidate: checked but not promoted

The proposed \(k=3\) route with \(E=\varnothing\), \(L_i\le\ell\), and
\(m\ge\Delta(G)+3\) suggests that a one-odd inverse source has at least
\(m-1\) remaining 2-cycles and odd length at most \(2\ell+1\). The
candidate P numerator bound
\[
4(m-1)(m-2-\Delta)
\]
would imply raw P row mass at least two if
\[
4(m-1)(m-2-\Delta)\ge2(14\ell+13),
\]
using \(D_*(L,3)=7L+6\le14\ell+13\). If every external S/C/P predecessor of a mixed target were such a qualified row and retained its round-5/8 edge cap, the complete old S/C/P load would be at most one half, leaving at least one half for the three-odd I layer.

This is **not proved** for the actual current table. The inequality only controls the P contribution to the raw row; the following still need exact verification before it can be used:
1. every S/C/P inverse identity really has the asserted \(m-1\) domino and odd-length bounds, including all alternate even-skeleton identities;
2. its complete original \(q\) includes all row channels and is at least two after the correct \(D_*\) normalization;
3. no such source is selected by the actual round-9 T2 transfer in a way that changes its edge to this target;
4. modern A/P/B rows and independent-component extension do not enter the same target;
5. all three-odd I rows and one-odd external rows are charged once in one column table.

In particular, the bound \(1/2\) is not an established external-load estimate for \(k=3\). The first real missing item is a full inverse-spectrum and current-row ledger for a target containing a triangle, a second odd cycle of length at most \(2\ell+1\), a singleton root, and the retained even skeleton. The k>=5 theorem above deliberately avoids this collision because its target has at least four odd cycles; it does not solve this k=3 case.

# Narayanan round 20: a three-odd-cycle I-layer with an exact shared column budget

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-20 started from verified HEAD
\`6d8195b28755947cf991087d2bf0821e8d1d89c7\`.
HANDOFF, ROUND19, the one-odd joint S/C/P proof, the even-skeleton I proof,
the actual T2 transfer record, and issues #20/#21 were read. Both issues
remain open; no new related issue was returned. PR #5 remains open, Draft,
and unmerged.

## 2. The source layer and the exact I move

Let \(F=\overline G\). A source in the selected family is a full-cover
negative object
\[
s=(Q_1,Q_2,Q_3,E,M),
\]
where:
- \(Q_1,Q_2,Q_3\) are three vertex-disjoint directed odd cycles,
  of lengths \(L_i\ge7\);
- their supports are pairwise F-anticonnected: there is no F-edge
  between \(V(Q_i)\) and \(V(Q_j)\) for \(i\ne j\);
- \(E\) is an arbitrary family of directed even cycles of length at
  least four;
- \(M\) is a matching of \(m\ge1\) 2-cycles.

Long cycles are unlabelled as a family; rotation is identified,
reverse orientation is a different directed cycle, and a 2-cycle
has no second orientation. The three \(Q_i\) are not given artificial
labels: their vertex supports identify them.

For each \(i\), each vertex \(v\in Q_i\), each pair \(ab\in M\),
and each of the two cross-connection patterns, delete v and the
2-cycle ab, close the remaining directed path \(Q_i-v\) with the
two cross edges to a,b, and take both orientations of the resulting
even cycle. The output is a positive object with:
- singleton residual path [v];
- the two retained odd cycles \(Q_j,Q_k\);
- the new even cycle of length \(L_i+1\);
- all old even cycles E and all other \(m-1\) 2-cycles.

This is exactly the established I operation; it consumes one odd
cycle and one 2-cycle, and it does not consume or label either
retained odd cycle.

For a fixed source, outputs from different choices are distinct.
The singleton identifies v; the two odd supports identify the
retained pair; the new even cycle support identifies the consumed
odd support and the borrowed matching pair; its directed orientation
identifies the selected output direction. Thus the three possible
source-side choices of consumed odd cycle do not create duplicate
targets.

## 3. One common I weight on the entire three-odd source

For a long even-cycle family E, keep the fifth-round notation
\[
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)}.
\]
For the channel consuming \(Q_i\), put
\[
A_i=\Phi(E)+\frac{L_i+1}{2L_i}
=\Phi(E\cup\{R_i\}),
\]
where \(R_i\) is the newly created even cycle of length \(L_i+1\).

Give every actual I edge in channel i the weight
\[
w_I(s,t)=\frac{1}{4L_iA_i}.
\]
Let \(r_i=e_G(V(Q_i),V(M))\). The established even-skeleton degree
estimate applies separately to each \(Q_i\):
\[
d_I(s;Q_i)\ge\max(0,4L_im-4r_i).
\]
Therefore the total row weight of the full three-channel source is at least
\[
\boxed{
K_3(s)=
\sum_{i=1}^3
\frac{\max(0,m-r_i/L_i)}{A_i}.
}
\]
In particular, every source with \(K_3(s)\ge1\) has a full I row.

This is not a sum over three copies of a labelled target pool. The three channels are one actual relation; the two retained odd cycles are always part of the target itself.

### An explicit unbounded graph subfamily

If \(r_i=0\) for all i (all Q_i-to-M pairs are F-edges), E is empty, and m≥1, then
\[
A_i=\frac{L_i+1}{2L_i}\le\frac47
\quad(L_i\ge7),
\]
so
\[
K_3(s)=m\sum_{i=1}^3\frac{2L_i}{L_i+1}
\ge\frac{21}{4}>1.
\]
Thus every such source is covered. The cycle lengths \(L_1,L_2,L_3\) are arbitrary odd integers at least seven, so this is an unbounded analytic source family, not a finite-order observation. More generally, arbitrary E and partial Q_i-M adjacency are allowed whenever the displayed \(K_3\ge1\) condition holds.

## 4. The target column load: all possible new even cycles are summed once

Fix a positive target t in this layer. It has a singleton root, two specific unlabelled directed odd cycles A,B (both length at least seven), a family \(E_t\) of long even cycles, and some remaining 2-cycles.

An inverse I source chooses **one actual even cycle** \(R\in E_t\) as the newly created cycle. If \(|R|=2r\), the old odd cycle has length \(2r-1\). The fifth-round exact inverse reconstruction gives at most \(4r=2|R|\) I inverse identities for this particular R: choose its consecutive 2-point block, restore that block as the borrowed 2-cycle, and close the remaining directed path with the singleton root, retaining both possible old odd orientations. All other cycles are fixed by t.

For every such inverse source, its normalization is the same:
\[
A_s=\Phi(E_t),
\]
because its old even skeleton is \(E_t\setminus\{R\}\) and its consumed odd cycle contributes exactly \(|R|/[2(|R|-1)]\) to A_s. Hence the total I load from all three-odd sources in the selected family is at most
\[
\begin{aligned}
\operatorname{load}_I(t)
&\le\sum_{R\in E_t}
\frac{2|R|}{4(|R|-1)\Phi(E_t)}\\
&=\sum_{R\in E_t}
\frac{|R|}{2(|R|-1)\Phi(E_t)}
=1.
\end{aligned}
\]
This sums over every possible new even cycle in the same column. There is **no extra factor 3** for the two retained odd cycles: they are the two actual target cycles, not a source label. The three choices on the source side are already represented by the different target pairs and by the inverse sum over the actual even cycle.

If \(E_t\) is empty, there is no inverse I edge and the load is zero.

## 5. Why the same target has no old one-odd or modern traffic

The column argument must include the already established source families, not just the selected three-odd sources.

### 5.1 Old one-odd S/C/P sources

The target root v belongs to the consumed odd cycle in every selected source. Since the three odd supports are pairwise F-anticonnected, v has no F-neighbor in either retained target cycle A or B.

- An old S inverse must join A and B through v, requiring F-neighbors of v on both cycles. There are none.
- An old C inverse must insert v into an edge of A or B, requiring v adjacent in F to both endpoints of that edge. There are none.
- An old P inverse requires one of A,B to be a triangle. Both have length at least seven.

Thus all old one-odd S/C/P inverse traffic into this target is exactly zero, not merely bounded by a density estimate.

### 5.2 Modern A/P/B rows

The actual modern families recorded in the existing table have odd source support of length three (A/B) or five (P). Their S operation cannot split a 3- or 5-cycle into two odd cycles of lengths at least seven; their C operation retains the original 3- or 5-cycle as one target odd cycle; and P creates a triangle. Hence none has an output in the present target spectrum with two odd cycles both of length at least seven. The J output of the B family has a different even-cycle/2-cycle spectrum.

MAIN targets are all-even and do not enter. The selected Q_i are not independent odd components of F because each has F-edges to M when r_i=0; for the more general \(K_3\) condition, the statement is applied only when the existing component-extension rule has no output in this target spectrum. This condition is automatic in the explicit r_i=0 subfamily.

Consequently, for the explicit r_i=0, E-empty family, the complete current target column load consists only of the selected three-odd I sources and is at most one. No existing one-odd S/C/P, modern A/P/B, MAIN, or independent-component row has been omitted.

## 6. Joint Hall conclusion for the unbounded three-odd subfamily

For the explicit family (three pairwise F-anticonnected odd cycles of lengths at least seven, one or more 2-cycles, no old long even cycles, and all Q_i-M cross pairs in F), every source row has weight at least \(21/4>1\), while every target column has total load at most one. The weighted Hall inequality follows for every mixed source subset X:
\[
|X|\le\sum_{s\in X}\sum_t w_I(s,t)
=\sum_{t\in N(X)}\sum_{s\in X}w_I(s,t)
\le |N(X)|.
\]
Thus this entire unbounded three-odd source family has a common injective assignment into the already defined positive target layer with a singleton path, two odd cycles, and an even skeleton.

The same proof covers the broader \(K_3(s)\ge1\) domain whenever the component-extension exclusion in §5.2 is verified. It is a genuine new source-domain result beyond the one-odd S/C/P theorem and the K5 local work.

## 7. First remaining obligation and failed overreach

This does **not** cover all three-odd sources. The first missing cases are:
1. two odd supports have F-edges between them, so old S/C inverses can enter the same target;
2. an odd cycle has length 3 or 5, allowing modern A/P/B traffic or a P inverse;
3. \(K_3(s)<1\), so the I row alone is insufficient;
4. a component-extension row can enter the same target in the more general partial-cross-edge domain;
5. four or more odd cycles, or a nonempty residual path.

The tempting shortcut “multiply the one-odd denominator by three” is invalid. The two retained odd cycles are unlabelled actual target cycles; the correct inverse accounting is by the specific even cycle selected as new, summed once over \(E_t\). Conversely, simply reusing the one-odd S/C/P denominator while ignoring I is also invalid unless the pairwise-anticonnected and length-at-least-seven conditions eliminate those old inverse rows as above.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run. The arbitrary-n Narayanan inequality remains open.
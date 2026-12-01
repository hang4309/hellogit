# Round 5 draft: direction-preserving odd-cycle splitting with a common inverse budget

This is an author draft, not an independent review or a Lean result. It concerns a specified source subdomain in the signed-object formulation of the original symmetric 0/1 Narayanan problem. It does not prove the unrestricted permanent inequality. No repository files were changed in preparing this draft.

## 1. Objects and the new channel

Let `G` be a simple graph, `F` its complement. A source is a full cover with empty residual path, exactly one directed odd `F` cycle `Q` of odd length `L >= 7`, and an arbitrary family `E` of directed even `F` cycles, including transpositions. Directed cycles are modulo rotation, with reversal different for lengths at least three. The even family is unordered. The target has singleton residual path `[v]`, exactly two directed odd cycles, and the unchanged even family.

Write the directed order of `Q`, starting at the vertex to be released, as

    Q = (v, p_1, ..., p_(L-1)).

For any odd `a` with `3 <= a <= L-4`, put `b=L-1-a`. If the two closure chords

    p_a p_1,       p_(L-1) p_(a+1)

are in `F`, replace `Q` by the two directed cycles

    (p_1, ..., p_a),       (p_(a+1), ..., p_(L-1))

and release `v`. Both output cycles have odd length at least three, and all preserved edges keep their direction. No chord is presumed to exist: a missing closure chord invalidates this candidate.

### 1.1 No repeated target from one source

The target root determines `v`. For this fixed source and `v`, precisely one of the two output supports contains `p_1`. It must be the initial segment of the directed path `Q-v`; its cardinality determines `a`. Thus different choices `(v,a)` produce different targets. This argument also applies when `a=b`; the two concrete output supports, rather than artificial labels, distinguish them. All the other cycles are even, so they cannot be confused with either newly formed odd cycle.

### 1.2 Complete inverse slots, without identifying an original order

Fix a target with root `v` and two concrete directed odd cycles `A,B` of lengths `a,b`. To recover a possible source:

1. Order the two concrete cycles: there are two choices, even when `a=b`.
2. Choose one directed cycle edge to cut in each: `a b` choices.
3. Open the cycles along those edges into directed paths `P_A,P_B`, and form

       Q = (v, P_A, P_B).

4. Require the three reconnection edges to belong to `F`; retain every even target cycle as it stands.

Every incoming split source is recovered in this way. Conversely, any legal inverse slot reconstructs one full source and a valid forward split. Given the resulting source and the target, its order after `v` and the two supports determine the slot uniquely. Hence there are at most `2ab` incoming split sources, and exactly `2ab` in a complete `F`. No direction information, two-cycle identity, or split point is discarded from this accounting.

The target determines the original odd length `L=a+b+1` and the whole original even family. All source spectra and all directions contributing to this target are therefore counted in this same inverse-slot bound.

## 2. A weight that leaves explicit room for cross-cycle operations

Define

\[
D_*(a,b)=2ab+a+b+3\mathbf1_{a=3}+3\mathbf1_{b=3}.
\]

Assign every actual split relation edge the weight `1/D_*(a,b)`. At a fixed target, the total split load is at most `2ab/D_*(a,b)`. The remaining fraction `(a+b+3[ a=3 ]+3[ b=3 ])/D_*(a,b)` is explicit capacity, not an extra copy of the target.

This reserve accounts for two other kinds of inverse operation. First, keep one odd target cycle as the original odd cycle, and insert `v` into an edge of the other to recover an existing even source cycle: the two possible target identities provide at most `a+b` slots. Second, if a target odd cycle is a triangle, its three vertices together with `v` can be repartitioned into two transpositions in precisely three ways, while the other odd cycle is retained. These give the two indicated extra terms. A separate joint certificate must prove the forward relations and account for all families at once. The present note proves split row bounds at the already reduced weight `1/D_*`, so its source guarantees remain usable in that common certificate. It does not assume that separate source-family matchings can be combined.

For a source `Q`, let

\[
W(Q)=\sum_{v\in Q}\ 
\sum_{\substack{3\le a\le L-4\\a\text{ odd}\\
\text{both closure chords legal}}}
\frac1{D_*(a,L-1-a)}.
\tag{1}
\]

For any collection of sources satisfying `W(Q)>=1`, the split relation alone has Hall: every source row is at least one and every target column at most one. This is a single certificate for the entire qualifying source union, with arbitrary even skeletons. In particular it does not require a supply of transpositions or the fourth-round spectrum inequality. The rest of this note gives structural sufficient conditions for (1), rather than leaving qualification as an unexplained numerical test.

## 3. Chord classes and exact missing-edge accounting

Let `delta` be an integer upper bound for the maximum degree of `G[ V(Q) ]`. The global bound `Delta(G)` can always be used, but edges of `G` from `Q` to other cycles do not enter this section.

For each admissible odd `a`, let `q_a` be the number of missing `F` chords whose forward directed distance along `Q` is `a-1`. A chord is counted as an undirected edge. Because `L` is odd, the two directed distances between its endpoints have opposite parity. It therefore has a unique even forward distance, so different `q_a` classes are disjoint. Also `q_a<=L`, and

\[
\sum_a q_a\le |E(G[V(Q)])|\le\frac{L\,\delta}{2}.
\tag{2}
\]

For fixed `a`, as `v` runs around `Q`, the first closure chord runs once through the `a` class and the second through the `b=L-1-a` class. If `d_a` is the number of legal releases for this split length, the union bound gives

\[
d_a\ge\max(0,L-q_a-q_b).
\tag{3}
\]

When `a=b`, (3) means `d_a>=max(0,L-2q_a)`; the two ways a missing chord is encountered need not be disjoint. This is an inequality, not an assumption of independence.

A simpler, weaker consequence, useful as a direct check on the indices, is

\[
W(Q)\ge L\sum_a\frac1{D_*(a,L-1-a)}
-2\sum_a\frac{q_a}{D_*(a,L-1-a)}.
\tag{4}
\]

The clipped version (3) gives the stronger bound below.

## 4. A linear length-versus-missing-degree guarantee

Put

\[
h=\left\lceil\frac\delta2\right\rceil,
\qquad A=2h+3.
\]

In this section assume `delta>=1` and `L>=4h+7`, so `h>=1`, there are at least `h` outer, unequal unordered length pairs, and at least one split length is left after removing them. Section 5 handles `delta=0` with the complete-support formula.

**Weighted deletion lemma.** Under these assumptions,

\[
\boxed{
W(Q)\ge
L\sum_{\substack{A\le a\le L-1-A\\a\text{ odd}}}
\frac1{2a(L-1-a)+L-1}.
}
\tag{5}
\]

### 4.1 Proof of the weighted deletion lemma

Pair the admissible lengths `a,b=L-1-a`. For an unequal pair, the complete-graph contribution is `2L/D_*(a,b)`. By (3), its loss is at most

\[
\frac{2\min(L,q_a+q_b)}{D_*(a,b)}.
\]

View `q_a+q_b` as a nonnegative budget spent on this pair. One budget unit can remove at most `2/D_*(a,b)` of row weight, and this pair can spend at most `L` effective units before its complete contribution is exhausted.

If there is a central equal pair `a=b`, its complete contribution is `L/D_*(a,a)` and its loss is at most

\[
\frac{2\min(L/2,q_a)}{D_*(a,a)}.
\]

Thus the same per-unit price `2/D_*` applies, with half the capacity. The total available budget is at most `L delta/2 <= Lh`, by (2).

For `a<=b`, the product `ab` increases as `a` moves inward toward balance. The additional triangle term does not spoil this ordering: `L>=11`, and the difference between the denominators at `a=5` and `a=3` is `4L-39>0`; thereafter the extra terms vanish. Thus `D_*` increases and the loss per budget unit decreases toward balance. The largest loss allowed by a budget of at most `hL` is attained by exhausting the `h` outer unequal pairs first; the central half-pair, if present, has the cheapest loss rate and cannot increase this upper bound. Formally, moving spent budget from an inner pair to an unexhausted outer pair cannot decrease the loss, so an optimum can be ordered from the outside inward. Because the first `h` pairs all have capacity `L`, their total capacity is `hL`.

Removing these outer pairs deletes exactly the lengths `3,5,...,2h+1` and their complements. In particular no retained length is three, so on the retained interval `D_*=2ab+a+b`. The remaining complete contribution is exactly the right side of (5). This proves (5). The argument optimizes a linear budget bound; it does not enumerate patterns of missing edges or assume that every budget allocation comes from a graph.

### 4.2 An explicit logarithmic lower bound

Write `B=L-1`. Throughout the retained interval, `a,b>=A`, so

\[
D_*(a,b)=2ab+a+b
\le2ab\left(1+\frac1A\right).
\]

The retained set of odd lengths is symmetric under `a <-> b`, and

\[
\frac1{a(B-a)}=\frac1B\left(\frac1a+\frac1{B-a}\right).
\]

Consequently (5) gives

\[
W(Q)\ge
\frac L{L-1}\frac A{A+1}
\sum_{\substack{A\le a\le L-1-A\\a\text{ odd}}}\frac1a.
\tag{6}
\]

For the decreasing function `1/x`, summing the integrals on consecutive intervals `[a,a+2]` yields

\[
\sum_{\substack{A\le a\le L-1-A\\a\text{ odd}}}\frac1a
\ge\frac12\log\frac{L+1-A}{A}.
\]

Thus

\[
\boxed{
W(Q)\ge
\frac L{L-1}\frac A{2(A+1)}
\log\frac{L+1-A}{A}.
}
\tag{7}
\]

In particular the following simple, nonoptimized condition implies `W(Q)>1` (including `delta=0`, by Section 5):

\[
\boxed{\quad L\ge17\left(2\left\lceil\frac\delta2\right\rceil+3\right).\quad}
\tag{8}
\]

For `delta>=1`, `(L+1-A)/A>16`, `A/(2(A+1))>=3/8`, and

\[
\log16=4\log2>\frac83.
\]

For the last strict inequality one may use `log2=2 atanh(1/3)>2/3`, or integrate the positive remainder of its geometric series. Thus the right side of (7) exceeds `(3/8)(8/3)=1`. Condition (8) also implies `L>=4h+7`. For `delta=0`, it gives `L>=51`, which is covered by the stronger `L>=23` complete-support result below.

This is an unbounded theorem for a genuinely new source domain: the even skeleton is arbitrary, and there may be no transpositions at all. For example, any source with `m=0` and a sufficiently internally dense `F` odd cycle satisfying (8) violates the fourth-round transposition-spectrum condition but has a full row of new two-odd target capacity at the common weight `1/D_*`.

## 5. Complete odd supports: a sharper threshold without graph enumeration

When `F[V(Q)]` is complete, all `L` releases are legal for every admissible `a`. Let

\[
\rho=\sqrt{L^2-1},\qquad
\varepsilon=\frac{\rho-L+1}{2},\qquad 0<\varepsilon<\frac12.
\]

For comparison first define `D_0(a,b)=2ab+a+b` and the complete split row at this slightly larger weight by `W_0`. A partial fraction identity, followed by the symmetry `a <-> L-1-a`, gives

\[
W_0(Q)=\frac L\rho
\sum_{\substack{3\le a\le L-4\\a\text{ odd}}}\frac1{a+\varepsilon}.
\tag{9}
\]

Since `L/rho>1` and `epsilon<1/2`,

\[
W_0(Q)>2\sum_{\substack{3\le a\le L-4\\a\text{ odd}}}\frac1{2a+1}.
\tag{10}
\]

For every odd `L>=23`, the right side contains the first nine terms, whose exact sum is

\[
2\left(\frac17+\frac1{11}+\frac1{15}+\frac1{19}
+\frac1{23}+\frac1{27}+\frac1{31}+\frac1{35}+\frac1{39}\right)
=\frac{380816990}{366134769}>1.
\]

For `L>=9`, changing from `D_0` to the actual common denominator `D_*` changes only the two endpoint lengths `a=3,b=L-4` and `a=L-4,b=3`. Their total difference is exactly

\[
W_0(Q)-W(Q)=\frac{6L}{(7L-25)(7L-22)}.
\tag{11}
\]

This expression decreases for `L>=9`, as its derivative has the sign of `550-49L^2`. At `L=23` it is `69/9452`. Therefore for every odd `L>=23`,

\[
W(Q)>
\frac{380816990}{366134769}-\frac{69}{9452}
=\frac{3574218890419}{3460705836588}>1.
\]

Hence all sources with an `F`-complete odd support of length at least 23 qualify, with any existing even cycles and any number of transpositions. These constant rational calculations are part of an analytic inequality valid for every larger odd length; they are not finite graph experiments.

The split-only inverse weight `1/(2ab)` or the intermediate weight `1/D_0` would allow more row weight, but each spends part of the reserve required by the other inverse slots. One must not substitute those larger weights into a joint certificate without accounting again for the common target load.

## 6. A strict unbounded obstruction to a split-only endpoint

Let `F` be the disjoint union of a chordless odd cycle `C_L`, `L>=7`, and any collection of disjoint chordless even cycles or edges. Use the directed `C_L` as the source odd cycle and any legal even covers of the other components.

Every candidate in Section 1 requires a non-cycle chord of `C_L`. No such chord exists, so its split degree and split row are exactly zero. More strongly, this `F` has no two vertex-disjoint odd cycles at all: every simple cycle in a cycle component is the full component, and only one component is odd. Thus the entire target space consisting of a singleton and exactly two long odd cycles is empty, regardless of which local or cross-component operation is attempted.

When the source has no transpositions and the even components have length at least four, the old borrow-a-transposition lift also has degree zero. A direction-preserving contraction of a chordless even cycle into an odd cycle fails for the same missing-chord reason. Disjoint components provide no cross edges with which to repair it.

This does not disprove the original Narayanan inequality and does not show a shortage in its full positive-object space. It proves a structural limitation of this selection of channels: a universal argument must also be able to dismantle a chordless odd cycle into smaller even components, change other structural data, or use a different positive configuration. The absent two-odd targets cannot be fabricated by attaching a source-type label.

## 7. Scope and first remaining obligation

The proven split operation has exact forward uniqueness and a full inverse reconstruction with at most `2ab` slots. Its source-row bounds (5)--(8) are uniform in the graph order and even skeleton; (9)--(11) sharpen the complete-support case. All the final row bounds use the common-budget weight `1/(2ab+a+b+3[ a=3 ]+3[ b=3 ])`, leaving explicitly counted capacity for the existing-even contractions and the two-transposition operations.

For a larger joint theorem one still must add the other actual relation edges, prove their reverse-slot count, and add all incoming weights at each real target. In particular the fourth-round all-even targets and any two-odd targets already used elsewhere cannot be silently duplicated. Low-degree or short-cycle sources not satisfying these sufficient conditions, multiple odd-cycle negative sources, and nonempty residual paths remain outside this note.

The old `K4 + bridge + triangle` benchmark has odd cycle length three and a nonempty-residual-path competitor. It is not covered by this long-odd splitting note, and no part of the present derivation should be described as resolving that benchmark.

No Lean or CI was run. The only arithmetic tool calls used in drafting were Python `Fraction` evaluations of the displayed fixed rational constants. There was no finite graph enumeration or finite-range evidence used to prove a universal statement.

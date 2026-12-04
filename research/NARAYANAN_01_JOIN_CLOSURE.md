# Structural proof proposal: join closure and a spectral sufficient condition

Status: mathematical proposal with self-contained derivations; not an independent
review, not a novelty claim. This concerns only finite simple undirected graphs,
with `C(G) = per(I + Adj(G))` and oriented Hamilton vertex orders `H(G)`.
Set `C(empty)=H(empty)=1` as an auxiliary convention.
In scalar formulas below, write `D(G)=C(G)-H(G)`; the subset series `D_G` is defined separately in Section 1.

## 1. Square-zero subset series

For a fixed finite vertex set V work in
`R = Q[x_v : v in V] / (x_v^2 : v in V)`.
Write `x^S = product_{v in S} x_v` and

* `P_G = sum_{empty != S subset V} H(G[S]) x^S`;
* `Z_G = sum_{S subset V} C(G[S]) x^S`;
* `D_G = Z_G - (1 + P_G)`.

The conjecture on every induced subgraph of G is exactly coefficientwise
nonnegativity of D_G. The constant coefficient of D_G is zero. Products of
these series enumerate disjoint vertex subsets, because intersecting supports
have product zero. A series with zero constant term is nilpotent, so the
geometric inverses below are finite polynomials.

## 2. Join identities

Let G1 and G2 have disjoint, nonempty vertex sets, and let
`J = G1 join G2` contain every edge between the two sides. Put `P_i=P_Gi`,
`Z_i=Z_Gi`, `D_i=D_Gi`, and `q=P_1 P_2`. Then

`1 + P_J = (1+P_1)(1+P_2)/(1-q)`

and

`Z_J = Z_1 Z_2/(1-q)`.

### Path identity

An oriented simple path of J has a unique decomposition into maximal
nonempty consecutive blocks in one side. Each block is an oriented simple
path of that side, and the sides alternate. Paths with an odd number of
blocks contribute `(P_1+P_2) sum_{k>=0} q^k`; paths with an even positive
number of blocks contribute `2q sum_{k>=0}q^k`. Thus

`P_J=(P_1+P_2+2q)/(1-q)`.

Adding 1 gives the stated identity. Maximal blocks are essential here:
there is no overcount by arbitrary subdivisions of a same-side path.

### Cycle-cover identity

A legal permutation of J decomposes uniquely into directed cycles, with
fixed points allowed and 2-cycles counted once as permutation cycles.
Cycles lying in one side contribute Z_1 Z_2. A cycle meeting both sides
decomposes into alternating maximal path blocks, k from each side for some
k>=1. A sequence of k ordered pairs of such blocks contributes q^k.
Every directed cycle has exactly k choices of its starting block on side 1;
the action is free because vertex labels in distinct blocks are disjoint.
Hence the series for one crossing directed cycle is

`sum_{k>=1} q^k/k`.

The exponential formula for an unordered set of disjoint directed cycles
is valid in this square-zero ring (the factorial cancels their orderings).
Consequently the crossing-cycle-cover factor is

`exp(sum_{k>=1} q^k/k) = 1/(1-q)`.

This also handles a crossing 2-cycle correctly: k=1 gives one permutation
cycle, not two orientations. Reversal of a cycle of length >=3 is a
different directed cycle and is already included through block orders.

## 3. Positive defect formula and join closure

Subtracting the two exact identities gives

`D_J = [D_1(1+P_2) + (1+P_1)D_2 + D_1D_2]/(1-P_1P_2)`.

If D_1 and D_2 have nonnegative coefficients, every factor on the right
has nonnegative coefficients. Thus the conjecture is preserved by graph
join, provided it holds on all induced subgraphs of each input graph.

For a disjoint union U=G1 disjoint-union G2,

`1+P_U=1+P_1+P_2`, `Z_U=Z_1Z_2`, so

`D_U=D_1(1+P_2)+(1+P_1)D_2+D_1D_2+P_1P_2`.

This is again coefficientwise nonnegative under the same hypothesis.

## 4. Consequences

1. Every graph constructed from single vertices by disjoint union and join
   satisfies the inequality, at every size. These are the cographs.
   This constructive definition avoids relying on the P4-free
   characterization in the proof.
2. Within this constructed class, equality for a nonempty graph holds
   exactly for complete graphs. Complete graphs have C=H=n!.
   A nontrivial disjoint union has H=0 and C>=1. For a join of two
   nonempty inputs, the full-set coefficient of the defect is at least
   `D(G1)H(G2)+H(G1)D(G2)+D(G1)D(G2)`.
   If either input is noncomplete, this lower bound is positive by
   induction: if the other input is complete its H is positive; if both
   are noncomplete their defects have positive product.
3. A smallest counterexample to the full conjecture, if any exists, is
   connected and has connected complement. Otherwise its nontrivial
   components, or the components of its complement, give a disjoint-union
   or join decomposition into smaller graphs; every induced subgraph of
   those pieces is smaller and satisfies the conjecture by minimality.
4. All complete multipartite graphs are included by joining independent
   vertex sets. All trivially perfect graphs are included as well.
   No originality claim is made for any of these consequences.

## 5. Spectral sufficient condition via Irving--Omar Proposition 2

Let B=Adj(G) and M=J_all-ones-B. Irving--Omar's walk-series identity gives

`H(G) = sum_{S subset V} det(M[S]) per(B[V\\S])`.

Also, expansion by the vertices chosen to be fixed points gives

`C(G) = sum_{S subset V} per(B[V\\S])`.

Therefore if every principal determinant det(M[S])<=1, the conjecture
follows termwise, because all permanents in the sum are nonnegative.

A sufficient spectral hypothesis is that M has at most one strictly
negative eigenvalue. Every principal submatrix then has at most one
negative eigenvalue by eigenvalue interlacing. If it has exactly one,
its determinant is nonpositive (zero eigenvalues cause determinant zero).
If it has none, it is positive semidefinite and Hadamard's inequality
gives determinant <= product of its diagonal entries =1. Empty minors
have determinant1. This is an application of the published identity and
standard linear algebra, not a claim of a new theorem.

The principal-minor hypothesis is not automatic. Take G=C5; its looped
complement M is isomorphic to I+Adj(C5), whose determinant is 3. Thus
termwise comparison fails, though C(C5)=13 and H(C5)=10, so the desired
inequality itself holds in that example. A minimum counterexample must
also have at least two negative eigenvalues in its looped complement.

## 6. First remaining condition

The join proof depends on every cross-side pair being an edge; without
this, the alternating-block series does not factor as P_1 P_2. The general
problem is therefore not closed by this argument. The spectral proof
likewise leaves the positive principal determinants larger than1
uncompensated. No assertion is made that these terms can always be paired
with a nonnegative surplus elsewhere.

## 7. Obstruction to a too-local injection

An injection whose image uses only edges of the input Hamilton path can
only produce fixed points and transpositions: a path graph contains no
cycle of length >=3. For G=K_n this restricts every image to an involution.
Already for n=3, the six oriented Hamilton orders would have to inject
into only four involutions. Hence any universal successful construction
must sometimes use edges of G outside the input path. Dependence on G
does not remove this cardinality obstruction if the image is still
required to use only input-path edges.

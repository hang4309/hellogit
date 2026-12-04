# ROUND47 independent geometry/checkpoint review

Reviewer: `/root/audit_issues`, independent REVIEWER seat. Date: 2026-12-04
(UTC+8). Repository read-only; no proof repairs authored here.

## Input and verdict

The draft `r47_geometry_draft.md` was hash-checked before reading:

`10ed956efdf51044737c8d57f3431c263dc91a5b7f689711c7b72902126045fa`.

Actual remote and local base HEAD are both
`9bc3a099ed1c1eeab9f0569287d603d32688cc92`.
Original R21/R25/R36 definitions and the actual R46 handoff/proof were read.

**PASS for §§1–3 as the first strict checkpoint.** The exact support
classification, all six actual R25 residual domains and original selectors,
and the actual originally qualified same-layer shared-row family are proved
on the specified graph. No gap or omitted graph/order hypothesis was found.
This checkpoint does not assert a simultaneous two-C5 flow or a main-target
solution. Section 4's separate C7 continuation also passes the review below;
the first checkpoint need not wait for any C5 common-flow proposal.

## 1. Complete induced-support proof

The graph is exactly R46 plus edge 6-10, with no other new core edge, an
even ordinary clique joined to the core, four singly bridged satellites,
disjoint parts and the retained vertex order. Ordinary vertices cannot lie
on an induced cycle of length at least four within core plus ordinary
vertices; no cycle can cross a satellite bridge. Thus reducing long induced
odd classification to the core and the four satellites is legitimate.

Inside the core, a cycle containing 1,2,3 contains the whole path A. Its
complementary induced path cannot use 79 or 6-10 because of a chord to 4 or 0.
After deleting those edges, any later C-side vertex creates a chord to 0
and any earlier B-side vertex a chord to 4; only the four three-edge closure
paths survive. Each resulting C7 is still induced in the full new graph.

Avoiding A's interior, an odd cycle must use a same-side edge. If it uses
79 it cannot contain 4; if it uses 6-10 it cannot contain 0. Using both leaves
the six-vertex graph consisting exactly of the even circle 5-6-10-9-7-8,
so gives no odd support. Using only 79 reduces to the displayed theta and
only T survives chordlessness; only 6-10 gives U by the stated CORE
involution. I checked that involution on all core edges. No automorphism
of the singly bridged satellite attachment is assumed or needed. T and U
both have their five required edges and no chord.

The conclusion is precisely four core C7s, T, U, and four satellite C5s.
It excludes no ambient triangle and includes no hidden induced C9 case.

## 2. Full-cover domains and original selector

Every pair of the six core supports intersects: C7s contain A, T meets
them at 0, U at 4, and T intersects U at {9,10}. Satellites must appear as
their entire C5s in an original R25 cover. With no matching pairs and
k>=5, this forces exactly one core support and all four satellites.

I checked every residual induced graph: UB leaves 8-7-9-10; UC leaves
5-6-10-9; UD leaves 6-5-8-7; UX leaves 7-9-10-6; T leaves 1-2-3-4-5-6;
U leaves3-2-1-0-8-7. There are no further residual core edges. In particular
UC and UX both become P4; importing their old R46 descriptions would be
wrong, and the draft does not do so.

The one selected core support precedes all satellites. For U its least
vertex 4 still wins: vertex 0 in an even circle is not an odd-support
candidate. The q=2 path-plus-two-ordinary constructions are legal C6/C8
covers of all remaining vertices. Inserting any further even number of
ordinary vertices on their ordinary edge preserves a legal even circle.
These witnesses prove nonemptiness for all even q>=2, while the theorem's
domain correctly retains every actual even cover, tour and direction.

## 3. One genuine shared old direction, original K and complete W

The displayed old row covers every vertex, has k=5,m=3,L=q+5 and matching
{08,56,9-10}. The actual roots 7,4 lie outside the matching and both have
two ordinary cyclic neighbors. They give the stated T and U deletion
matchings, with four actual pool outputs apiece. Root plus ALL matching
endpoints recovers the correct induced support, and the retained odd/even
data satisfy the original selector and full-cover tests. There are eight
actual incidences of ONE old direction, not eight independent row budgets.

The nonordinary matching degrees are 2,2,0,0,1, giving r=25. At release o1,
neighbors 7,4 only see the same endpoint 9 of pair 9-10, so the literal count
is zero. The remaining release counts are 12 at 7 and 4, zero at o2,3,2,1,
2 at o3, 4 at oq, and 12 at the q-4 middle ordinary vertices. Their sum is
D=12q-18. Each satellite separately has r=29, original positive-part
K term zero, and literal degree zero.

Thus complete K=(6q-20)/(q+6), W=(6q-9)/(q+6), and beta/W=1/(12q-18).
The original gate holds for even q>=6; at q=6 the values are 4/3 and 9/4.
The lower bound 12L-4r=12q-40 is correctly not substituted for actual D.
The example's roots 7,4 are inactive under the old T choice 9,10, which are
matched in this row. The draft appropriately claims no overload, failed
allocation, full-I deficient cut or permanent counterexample.

## 4. Separate C7 continuation

The active internal-root classification and equal 4/4 or 8/8 exit counts
remain valid: internal roots gain no new core neighbor, and their existing
core neighbors are matched. The only new single-root 2 wholly core extra
pair is 6-10, compatible with closure 78 or 58. Another disjoint J edge would
make the signature double. The prior 79 case is compatible with 56 or 58.

Borrowing the closure leaves {01,34,6-10}, which is not any C7 deletion
matching and has too many pairs for a C5 pool. The single class retains
both common pairs and selected double-zero closure blocks; the double
class retains exactly one common pair and its missing common pair is the
unique selected block. These actual target classes are disjoint. Roots 1,3
still use only double-zero selected blocks. Combining all selected starts
in the same actual circle therefore preserves the shift injection and the
one-zero unique-block argument without a separate resource per support.

With the complete CURRENT graph's K-qualified baseline and whole W, the
equal-cardinality row step yields the stated per-exit cap and
Delta<=(2/3)S0, margin>=(1/3)S0+SK+SW. No old numerical normalization is
imported. Matching size continues to separate this C7 layer from either
C5 layer, but does not separate T from U. No two-C5 capacity conclusion is
inferred from the C7 argument.

## Execution and scope

This review is analytic. No graph enumeration, q sweep, Lean compiler or
CI command was run for it, and no other reviewer's verdict was used in
place of these checks. The exact graph-level conclusions are not claimed
to be Lean formalized. No repository file or frozen evidence was edited.


## Published-checkpoint candidate binding (append-only)

I hash-checked and read the complete actual repository manuscript
`research/NARAYANAN_01_ROUND47.md` first at SHA256
`3e1ee550e4061cc50f554fd3a09607a900b0d3b58d2a5f5bda5a8898bae49666`.
Its mathematical §§1–3 agree with the reviewed draft; its added introduction
and open §4 correctly describe a first strict checkpoint, without claiming
a completed C5 common flow, new Lean run or new CI execution.

I identified one notation ambiguity: the core proof used an undefined graph
letter H, already used for the Hamilton count in the fixed target. Root
replaced only `H minus 4` by `the core graph minus 4`. The FINAL checkpoint
SHA256 is
`7598ad961b9cc0187e7b9b4afaf336033ee3f81e4b934c8c8eacadb0a299824b`.
I checked this hash and confirmed that reversing exactly this replacement
recovers the first actual-manuscript hash above. **Final checkpoint PASS.**
The correction is notation only; no mathematical claim or proof changes.

The original review body before this append remains byte-preserved at
SHA256 `c30f397bc7cc6dfae1d4c4c133d32fef22dbb16f84399f8420f009862f4665ee`.
No repository edit was made by this reviewer.

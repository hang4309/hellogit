# ROUND48 independent strict-checkpoint review

Reviewer: `/root/audit_issues`, independent REVIEWER seat. Date: 2026-12-04
(UTC+8). Repository read-only; no proof repairs authored here.

## Exact inputs and verdict

Actual remote/local base: `193f84e458e65ea3d7d5cbf7a4412cb7c494f8d3`.
Inputs were hash-checked before reading:

| Input | SHA256 |
| --- | --- |
| `r48_geometry_draft.md` | `08e166d25f91159441ea0928ecdd6ec44609bdb5783e066e5f72a5255b3ebf8c` |
| `r48_c5_matching_checkpoint.md`, final notation | `e79b457b25a00aa8a53790294dc9813ef1acfe9578955ffa85fb7da6fe635b59` |
| Same matching draft before one notation correction | `4cc3f867ade31f174a3928d5ea7262bb271530cde9a906090c40ee9e3d01c76e` |

The only matching-draft change was `D_k=B_k union {C_k}` to
`D_k={B_k,C_k}`: B is one edge, and D is a two-edge collection. Reversing
that exact change reproduces the earlier hash. I proposed the notation
correction; its drafter made the edit. No mathematical claim changed.

**PASS as strict first-checkpoint material:** the complete geometry,
actual original R25 domains/selectors, all-q nonemptiness, six-type literal
exit/matching exclusions, and the supplied originally qualified shared-row
family below. The separately stated current C7 continuation also passes.
No complete T/U/V common-flow theorem is inferred merely from these
structural subresults; its final restoration/column proof needs its own
review. No main-conjecture conclusion is approved.

## 1. Complete geometry and actual cover domains

The graph adds ONLY 57 to R47, with the stated ordinary join, four singly
bridged satellites and fixed core-before-satellite order. Long induced
cycles avoid ordinary vertices and bridges. Adding an edge cannot create
a new induced cycle that does not use that edge. None of the six old core
supports contains both 5 and 7, so all remain induced.

A long induced cycle using 57 excludes its two common neighbors 4 and 8.
Excluding 4 also excludes the degree-two A interior from such a core cycle.
The remaining graph is exactly the theta with paths 6-10, 6-0-10 and
6-5-7-9-10. Its only long induced odd cycle using 57 is V. Thus the exact
list is four old core C7s, T,U,V, and four satellite C5s; no new C9 case
or ambient-triangle prohibition has been inserted.

I checked V's intersection with every old core support. All seven core
supports are pairwise intersecting. Four satellite C5s are forced in any
original R25 cover, so k>=5 forces exactly one core support and all four
satellites. The original selector chooses that core support even for U
or V, whose least labels are 4 or 5; smaller labels in even circles are
not competing odd supports.

The residual graph table is exact. In particular U_D leaves edges
{56,58,78,57}, a triangle on 5,7,8 with pendant 56, and must not be replaced
by the old P4. V leaves the P6 (8,0,1,2,3,4). The other five residuals
have the stated unchanged paths. Every q=2 displayed even tour is legal;
the possible chord in the U_D even tour is allowed. Inserting any extra
even number of ordinary vertices proves nonemptiness for every even q>=2.
The full domain retains all actual covers, not just these spanning tours.

## 2. Six actual types and all matching exclusions

I checked the six D/B/C entries against the induced cycles and all exact
root neighborhoods. Possible weak Q-neighbors are 0 for U6/U10/V6, 4 for
V9/T9, and 5 for T8. Two ordinary neighbors give d=a=4. In a weak case
d is twice the number of extra-pair endpoints seen by the weak neighbor.
The weak repair count is a=2 for five types and a=4 for V9, because 4 sees
B=57 at BOTH endpoints. Thus affected rows satisfy 0<d<=2a, and V9 has
the sharper d<=a. Dead formal signatures are not counted as pool edges.

All fifteen unordered old-type pairs have the listed valid obstruction.
Different-root cases use an actual root already matched by the other D;
same-root U6/V6 uses the distinct overlapping edges 45/57, and V9/T9
uses 6-10/0-10. Crucially U6 or V6 versus T8 requires the FULL D: its
9-10 edge conflicts with T8's 79. Retained pairs alone would not prove
that case. The old hard-coded R47 retained-only theorem cannot be reused
without establishing this new hypothesis.

Each repair is outside its own pool because p is disjoint from its origin
support. Every other same-root T/U/V pool in the draft's table is excluded
by the displayed actual pair obstruction. The delicate V9-to-INACTIVE-U9
case would require p=45; its endpoint 5 belongs to V, so this cannot be the
extra matching pair. All inactive pools are included in the check, and
three-pair C7 pools are excluded by matching size.

At one actual receiving column, root 6 permits only U6/V6 and their
retained pairs 45/57 conflict; root 9 permits only V9/T9 and their retained
pairs 6-10/0-10 conflict. Roots 8 and 10 each have one selected type.
Hence type uniqueness is derived, not assumed as private capacity. A type
then determines one fixed actual borrowed block, in at most one actual
circle and with at most two inverse old orientations. The table supplies
a genuine missed root adjacency inside that block. General sufficient
matching conditions in §5 are correctly stated as sufficient, not necessary,
and do not replace the remaining literal-I or complete-capacity arguments.

## 3. Independent check of the exact user-supplied shared row

The supplied row is

`M={79,08,56}, E empty, Q=(10,o1,1,2,3,4,o2,...,oq)`,

with four satellites and even q>=6. It is a complete legal R21 source,
k=5, m=3, L=q+5. This is a DIFFERENT row from the old R47 §3 root-7
example; none of that older row's counts is reused.

The matching degrees of its five core Q vertices 10,1,2,3,4 are exactly
3,1,0,0,3, giving r=3+5+6+6+3=23. Literal directed release counts are
12 at root 10; zero at o1,1,2,3,4; 6 at o2 and oq; and 12 at each of the
q-3 remaining ordinary vertices. At o1 neither weak neighbor pair sees
opposite endpoints of a matching edge. Thus actual D=12q-12, rather than
the weaker lower bound 12L-4r=12q-32.

Each satellite has only its bridge to matched vertex 0, so r_sat=29,
its original positive-part K contribution is zero, and its literal I
degree is separately zero. Consequently the COMPLETE quantities are

`K=(6q-16)/(q+6)>=1`, `W=(6q-6)/(q+6)>K`,
`beta=1/[2(q+6)]`, `f=1/(12q-12)`.

The original gate is 5q>=22, hence holds for every even q>=6. At q=6,
K=5/3 and W=5/2. The W-K difference is 10/(q+6), not an omitted channel.

At the SAME actual root 10, D_T10={08,79} and D_V10={56,79} both occur
inside M. Ordinary cyclic neighbors make each type's extra-pair borrow
produce four actual pool outputs. Borrowing 08 leaves {79,56}, exactly
a V10 pool; borrowing 56 leaves {79,08}, exactly a T10 pool. Both recover
the appropriate induced support, original selector and actual residual
even cycle. Thus the natural two borrowed-pair repairs land in opposite
pools, and cannot be claimed disjoint from their active-pool union when
both types are activated. This is an actual local-recipe obstruction, not
a deficient full-I cut or impossibility of the new six-choice allocation.

## 4. Current C7 continuation

I checked all current extra-pair cases outside A. A single root-2 wholly
core extra pair can be 79,6-10 or57; the new 57 is disjoint from exactly
the J closure 9-10. Its repair matching {01,34,57} cannot be a C7 pool;
the recovered support has triangle 4-5-7. It also has too many pairs for
any C5 pool or repair. Internal roots 1,2,3 still have only ordinary
actual cyclic neighbors, so the original A-only 4/4 and 8/8 counts remain.

The actual target classes remain disjoint: single-root-2 outputs retain
both common pairs, whereas double-root-2 outputs retain exactly one and
select its unique missing common pair. Every selected double-zero block
from all origins in one actual circle shares the same injective shift
budget; the unique-common-block class uses four missing direction slots.
With CURRENT original K>=1 and whole W, row increments are bounded by
(2/3) w_R and the full ledger gives Delta<=(2/3)S0 and margin at least
(1/3)S0+SK+SW. No R47 numerical value or obsolete residual graph is reused.
This C7 theorem is independent of the still separately reviewed C5 flow.

## Review limits

These checks were analytic, based on original R21/R25/R36 definitions and
actual edge/matching identities. No enumeration, q sweep, compiler or CI
command was run by this reviewer. No other reviewer's verdict was used
as proof. No repository file or old evidence was edited here. The first
published manuscript requires a final exact-hash binding after integration.

## First-checkpoint integrated manuscript binding

I hash-checked and then read the complete actual repository manuscript
`research/NARAYANAN_01_ROUND48.md`, SHA256
`2b9456456ce13b32959a929ce891c35830f27cdfc6e44ba208f46a91674dc201`.
This binding appends to the earlier report without rewriting its body.

**PASS for publication as the first strict checkpoint.** Sections 1–3
faithfully retain the approved exhaustive geometry, original source/selector
domain and all actual residual graphs. Section 4 correctly integrates the
independently checked supplied row, including literal D, complete K/W and
the actual opposite-pool return. Sections 5–9 faithfully integrate the
corrected six-type structural draft and preserve its necessary distinction
between formal signatures and legal I edges. The full-D obstructions and
the V9-to-inactive-U9 exclusion remain explicit.

The introduction and §10 correctly limit this manuscript to these strict
subresults. They explicitly leave the whole common-flow proof, current C7
continuation, new Lean implementation and local/remote execution pending.
The separately reviewed C7 continuation in this report is not silently
claimed as part of that checkpoint. No universal main-conjecture conclusion,
deficient-cut claim, new compiler result or new CI success is asserted.
I found no omitted hypothesis or integration defect in this exact input.

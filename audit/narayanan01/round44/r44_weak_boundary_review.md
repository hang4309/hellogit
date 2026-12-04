# R44 §§11–12 analytic integration check

Input: `research/NARAYANAN_01_ROUND44.md`.
SHA256: `11b75fd542bdf7bd8332e562f3547841bbcc365ddf2707694796b0413b2257c3`.
An exact input copy is preserved in scratch as `r44_weak_family_review_input.md`.
Scope: §11's all-even-N double-weak family and §12's single-cross-edge
mathematical boundary. No graph-order enumeration, Lean rerun or CI operation
was used for this review. Operational/CI claims in the earlier part of §12
are outside this review.

Role precision: §11 integrates this agent's earlier proposed derivation, so
this is an integration reread, not a fresh independent authorship review of
that derivation. The `triple_flow` agent separately checked it. The cross-edge
boundary in §12 was independently reconstructed here from the literal graph.

## Verdict

The stated mathematical claims in §§11 and the cross-edge part of §12 are
correct on the reviewed input. No P0/P1 defect was found in this scope.
The statements remain auxiliary-flow facts and a qualified structural-boundary
example; neither section claims the permanent inequality or a deficient cut.

## §11: all even N≥60

Ordinary-vertex count is `(N−6)+2+6N=7N−4=q`. The old Q has N−1 vertices
and precisely the (43.28) chain shape. Its five theta vertices contribute
missing counts 4,6,5,5,6. Satellite channels have zero original K term and
zero actual I degree. Literal per-root counts give

    D=5*4+2*6+(N−8)*16=16N−96.

Since the retained six even cycles and newly created cycle all have length N,
`A=Phi=7N/[2(N−1)]`. Therefore

    K=(8N−60)/(7N)≥1, W=D/(14N)=(8N−48)/(7N).

The four actual pool operations exist because both p endpoints are ordinary.
Each sibling group has six ordinary channels. At any of its seven pool roots,
each such channel has 2N actual inverse directions, with r=4,
D=16(N−2), K=W=(8N−16)/(7N)≥1. Its contribution is exactly
N/[8(N−2)]. Thus H≥3N/[4(N−2)]>3/4. In the prescribed proportional
withdrawal, delta=H−5/7>0 and lambda=1−5/(7H)>1/21. All four pool
edges of each old direction have positive withdrawal. The complete seven-root
direct residual is ≤7(N−8)/[4(N−2)]<7/4<2.

With the fixed numeric vertex order, c2=8<d2=10, so the selected weak
neighbor really is c2, and recipe C really releases c1. Its four exits
operate the same Q and beta. Since each pool edge weighs 1/D,
`ell>4/(21D)`, so each selected exit receives `ell/4>1/(21D)`.

At the displayed actual target, the ONLY selected old directions are the two
directions of the displayed old Q:

- C: root c1, partner c2 and N=D_B0 uniquely fix the support and the block
  immediately after c2 away from 0, namely p1,p2.
- A: root c1 has only its own C-support; its only candidate block is 0,c2.
  The actual outside endpoints of that block are d2,p1, and c1 misses d2.
  This is a failed structural inverse, not a qualified weight deleted from H.
- B: the old root must be 4; each possible D matching needs 01 and 23,
  neither present in N={12,34,B}. One borrowed pair cannot supply both.
- The retained ordinary channels contain no 0,c2 edge, so they cannot hide
  an additional selected A or C inverse.

Hence `Delta>2/[21(16N−96)]` and, from the per-edge cap h*w with
h=2/7 and w=1/(14N), `Delta≤2/(49N)`.

On the created N-cycle, zeros are exactly d1,d2,0, three consecutive cyclic
positions. Their shifted forbidden-start sets are {N−1,0,1} and
{N−4,N−3,N−2}, six distinct starts for all N≥60. Every retained ordinary
circle has no root-word zeros. Consequently

    S0=12w=6/(7N), S0−Delta≥40/(49N)>0.

The marked actual row supplies positive created-channel baseline. Ordinary
repair-channel inverses also have positive qualified traffic: here root c1
has one matching-D neighbor, hence r=5 and K=(8N−18)/(7N)≥1. No claim
that every created-channel inverse qualifies is needed or made.

## §12: one actual cross-branch edge

Add only F edge 5-8. On U*={0,1,2,3,4,5,8}, the listed seven cycle edges
are present and there is no chord, so U* is genuinely induced. Existing UB
is still induced. Deleting root6 from UB or root8 from U* gives the identical
path 0,1,2,3,4,5 and the identical matching D={01,23,45}.

For Q=(6,11,8,12,13), M={01,23,45,(14,15)} and
E={(7,16,9,10,17,18)}, the graph cover is exact: 5+8+6+20=39 distinct
vertices. Every specified cycle/pair edge is present. The old Q need not be
induced under R21. The reconstructed R25 selected supports ARE induced.

Both Q vertices6 and8 see matching endpoints0,5,14,15 and miss the other
four; all three ordinary Q vertices see every matching endpoint. Thus r=8.
The root-by-root legal-output counts are 16,4,16,8,8, totaling52. Retained
C6 contributes3/5 and operated old C5 contributes3/5, so A=6/5. Therefore
K=2 and full W=52/24=13/6, with all four satellite degrees zero.

Roots6 and8 each have two ordinary cyclic neighbors, and borrowing(14,15)
gives two patterns and both output directions. These are eight distinct
actual pool columns, four at each different root. Both recovered supports
precede the retained satellite supports under the fixed original selector.
The old row is counted once. The different-root phenomenon is genuine:
the two D endpoint sets coincide on six vertices, so the former seven-vertex
union contradiction does not apply. The text correctly refrains from claiming
positive overload, missing exits, a deficient cut or failure of a full flow.

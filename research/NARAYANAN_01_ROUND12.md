# Narayanan round 12: high-z carrier candidate and the 12d+16 side bound

Date: 2026-12-02 (UTC+8). Research only; the arbitrary-graph conjecture remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

The branch head was read from the GitHub branch endpoint and is exactly
`26f19e6674171fdc42bc3301c52000016b836506`, the requested round-11 commit.
Its only change is a one-line attribution clarification in
`NARAYANAN_01_TWO_REPRESENTATIVE_CANCELLATION.md`; it is not a missed round-11 mathematical publication.
PR #5 remains open, Draft, unmerged. Issue #20 remains open with zero comments.
The current HANDOFF and STATUS were read from this branch.

The primary source remains MFO, *Oberwolfach Report 1/2022*, Problem 12,
printed pp. 69–70 / PDF pp. 65–66, as already pinned in
`audit/priority/NARAYANAN_01_PRIOR_ART.md`. A separate open-problem compilation numbers the same statement 13; this is a numbering difference between documents, not a different conjecture.

## 2. A real unbounded high-z, J-uncovered carrier

Let e=6k with k>=2, let R=(r_0,...,r_{e-1}) induce the chordless cycle C_e in F,
and let S be five further vertices inducing K5 in F. Put
Z={r_0,r_3,r_6,...,r_{e-3}} and add every F-edge from S to Z, with no other
S-R edges. Thus F is connected.

For every v in S, the number of slots i for which
vr_i and vr_{i+3} are both F-edges is exactly e/3. Hence
z_v=e/3 and z=e/3. In particular this passes the round-11 necessary high-z
screen:
[
e/3 > e(7e-4)/(39e-12).
]
The local support is K5 and all relevant edges are actual graph edges.

Choose any directed triangle on three vertices of S, a matching on the other
two vertices, and retain R. This is a genuine B(S,R) source. Every cross-edge
from S to R ends in Z, whose distinct vertices have cyclic distance at least
three. The established round-8 J/M inverse condition needs two distinct
R-side endpoints at cyclic distance one or two. Therefore this B has actual
J-degree zero, so Xi=0. F is connected and has no independent odd component
that could trigger the old independent-component coverage. This gives an
unbounded family of genuine B sources outside B*, not an artificial 329/330
occupation model.

This does **not** yet prove a post-I/D uncovered B: the local I/D replacement
may still cover it. It is a candidate carrier for the requested complete
external-budget calculation, not a counterexample to the conjecture.

## 3. Exact inventory still to be charged

For each root v in S and each slot i with i in {0,3,...,e-3}, the formal
D-ancestor inventory consists of the three perfect matchings on S\{v},
with both orientations of Q_{v,i}; there are 6 candidates per (v,i).
The formal V-ancestor inventory consists of the three undirected 4-cycles
on S\{v}, both orientations of that 4-cycle, and both orientations of
Q_{v,i}; there are 12 candidates per (v,i).

Thus before original-Gamma filtering there are 5(e/3)*6=10e D identities
and 5(e/3)*12=20e V identities. These are only formal inverse identities.
Each must still pass the original Gamma>=1 rule and have positive current I
weight after every prior transfer. A large formal count is not an occupied
capacity.

For this K5 fiber the exact post-whole-row-removal outside charge remains
[
mathcal H(S,R)=rac1{2e}sum_{v,i}A_D(v,i)
+rac3{2(7e-4)}sum_{v,i}A_V(v,i),
]
where A_D and A_V sum the actual current multipliers of only the
Gamma-qualified, positive-I ancestors, including all matching/orientation
identities. The complete-current-table definition of h(t) must still be
used; no modern row is omitted unless its entire selected P/B row is
removed as prescribed. No lower bound proving H>1 has been obtained yet.
The next decisive calculation is to recover the exact Gamma, q and current
multiplier for every one of the 30e formal candidates, then evaluate the
displayed rational sum. If H<=1, the round-10 leave-one-column construction
covers the full local fiber. If H>1, apply the shared-release formula with
full c_Z, count each shared ancestor once, and verify every residual cut or
construct a recoverable full flow.

## 4. Near-complete side branch: improved small-support estimate only

Write d=Delta(F), m=|E(F)|, L=n/2-2d, q=d/L, and T for the
single-transposition positive baseline. The round-10 insertion-history
argument and cycle-count estimate give, for small-support negative terms,
[
mathcal N_s/T le
rac{2q}{1-q}exp!left(rac{m}{L(L-d)}ight).
]
The anchored cycle is odd. Keeping that parity instead of relaxing its
length to all integers sharpens the geometric factor:
[
oxed{mathcal N_s/T le
rac{2q}{1-q^2}exp!left(rac{m}{L(L-d)}ight).}
]
For n>=12d+16, L>=4d+8, so q<=d/(4d+8)<1/4. Also
[
rac{m}{L(L-d)}
le rac{nd}{2L(L-d)}
=rac{2nd}{(n-4d)(n-6d)}
le rac{6d^2+8d}{12d^2+56d+64}<rac12.
]
Consequently
[
mathcal N_s/T < rac{8}{15}sqrt{mathrm e}<rac89.
]
This is a strict improvement for the small-support side and is valid
independently of graph-order enumeration.

It does not prove the proposed n>=12d+16 theorem. The large-support estimate
still needs a lower bound for T, and the round-10 permutation LLL lemma only
supplies H(K)>=exp(-4d)N! when N>=24d+2. At N=n-2 under the proposed
threshold, this hypothesis is not met. The existing large-tail/T comparison
therefore cannot be imported.

An attempted symmetric lopsided-LLL degree reduction does not close the gap:
for canonical events fixing an oriented forbidden edge at adjacent positions,
the domain-conflict count has three position blocks (same pair and the two
overlapping pairs), bounded by 3Nd; image conflicts contribute at most
4d(N-1). The resulting 7Nd scale is the existing bound. In particular,
the tempting 5Nd estimate incorrectly treats events sharing the same
assignment at an overlapping position as conflicting; such events can be
compatible. No negative-dependency coupling improving this count has been
proved. The d=1 case remains separate as requested.

Status: proved small-support refinement; no improved all-graph positive
baseline lemma; no n>=12d+16 theorem. Next work on this branch should either
prove a sharper permutation-avoidance bound using a genuine coupling /
cluster-expansion argument and a split tail, or leave this side theorem
explicitly open.

## 5. Exact remaining obligations

1. Finish the original-Gamma/current-multiplier ledger for the high-z Z=C_e
   carrier above; do not count formal ancestors as occupied rows.
2. If its exact H exceeds one, use full c_Z and shared-ancestor accounting
   to release at least H-1 or move real modern mass to legal nonlocal columns,
   then certify the complete residual cut/flow.
3. If it does not exceed one, prove a structural exclusion for this carrier
   family and search a different high-z carrier.
4. Keep K5's 44-row/45-column local criterion fixed. No graph-order expansion.
5. Keep PR #5 Draft; no main, CRIM, issue, email or Lean/CI changes.

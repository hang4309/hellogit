# R55 independent review: all actual two-C4 auxiliary source union

## Verdict

**PASS / APPROVED** for the exact auxiliary theorem in the joint draft:
on the exact R50+x graph, retain the certified R51 section 14.3, R52,
R53 and R54 source union and every original-K-qualified R21 direction,
and add every original R25 direction with actual residual profile
`{4,4,e}`, for every even e>=28. Both actual C4s may have any possible
core intersections, supports and tours. The original root allocations,
selector and complete W are retained.

No mathematical blocker or required proof repair was found. There is no
claim here about arbitrary G, the Narayanan conjecture, a graph-level
Lean formalization, CI success, a necessary relay or a deficient R36 cut.
This reviewer wrote review records and independent detection code only;
no author proof or production Lean file was edited and no commit or push
was performed.

## Exact approved inputs

Each input was hash-checked before its substantive review.

| Input under `audit/narayanan01/round55/` | Approved SHA256 |
| --- | --- |
| `JOINT_PROOF_DRAFT_V1.md` | `c60bd64fdcd53acb3def4fc52f57e6227dafc2b32543a2af1a97cbec82734328` |
| `short_math/ALL_TWO_SHORT_RESTORATION_DRAFT_V1.md` | `ce4d7ceb4b00116c6652a76799a9b9044b7752d613d9a0a06a255cb85815bb17` |
| `long_math/ALL_TWO_C4_LONG_DRAFT_V1.md` | `68c7e4b4b8918109f7f72c72092c4d03d85a359c0b26272828365df4d884edb7` |
| `short_math/DOUBLE_CHANNEL_WITNESS_DRAFT_V1.md` | `42fc853282c74c86a56e3cbe418327aa92f7d900839c72dd7e0f8239497291e3` |
| `short_math/DOUBLE_ORDINARY_SHORT_DRAFT_V1.md` | `a6074cf261873e35f27a291491440c71049bd6f122c4379b957a8970ff55c6b7` |
| `long_math/DOUBLE_ORDINARY_LONG_DRAFT_V1.md` | `96a6aa2204afff0c265a331ac7a04d22e77e8d8d27aef5237be0dd16b3d7efd2` |
| `PUBLIC_SPEC.md` | `7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0` |
| `FIRST_REMAINING_PROFILE.md` | `c41428bd30926d44476c22f14310454676f14db69ba7f60948adfa531eaab391` |

The public specification receives **mathematical approval for freezing**;
the next-profile note receives approval **as an unresolved positive-loss
obligation**. Neither is being reclassified as a completed graph theorem.

The earlier detailed double-ordinary review remains valid. Its complete
control numbers and dependency audit are in `DOUBLE_ORDINARY_REVIEW.md`.
The full contract review is in `PUBLIC_SPEC_MATH_APPROVAL.md`.

## 1. Original objects and exact-core dependencies

The following sources were read directly rather than accepted through an
author summary: HANDOFF section 54.7; the original R21 gate and inverse
relation; R25's actual support selector and source restrictions; R36's
one-row/one-column normalization, group reconstruction and shared-slot
requirements; R50's original allocation; R51's exact modified graph,
uniform allocation on the additional supports and source-union domains;
R53's all-core triangle exclusion; and R54's short collision classification,
noncollision choice, Core facts I/II and integrated source union.

The graph has the stated 21 core edges, an ordinary clique joined to all
twelve core vertices and four singly bridged C5 satellites. The bridge
argument forces all satellites to remain their entire C5s in any relevant
R25 cover. Ordinary vertices cannot occur in an induced main odd support
of length at least five. Parity and the twelve-core bound leave one main
support. The complete fixed-core list is eleven supports, all C5 or C7.

An independent reconstruction checked exactly those eleven supports and
all 38 positive root allocations. External incidence on a support is at
most three, giving Core fact I after deleting an adjacent root. The only
repeated positive D is `{5x,9(10)}`, with weights 2/5 at each of roots 4
and 7. Every other positive D has one root of weight at most one. Thus
Core fact II supplies `sum_v h_D(v)<=1` for every D, including D without
a positive reconstruction.

Every relevant old inverse has one main odd channel and four zero-degree,
zero-K satellite channels. A satellite has at most its one bridge into M,
so no two-cross-edge I pattern exists there, and its K positive part is
zero. Thus the displayed main-channel W is genuinely complete. Rotations
are identified, reversals are distinct, and matching pairs are unordered.

## 2. Exhaustive short restoration

### Original exclusions remain pool-specific

For a two-core triangle `(v,c,o)` at a pool, v has two neighbors in D.
The external core c is adjacent to v, so Core fact I gives at most two
neighbors in D for c as well. The borrowed pair adds at most two to
either complete degree. Hence `a,b<=4`, and original K is at most
`5/(3A)<1`. No actual W or degree is used to admit these rows. The old
R53 all-core-Q incidence proof also remains valid with the larger A and
rejects every all-core-Q pool inverse.

The draft applies these facts at pools only. A legal receiving-column
inverse with two or three core Q vertices is not removed by this argument;
its own original K and complete W remain in the receiver's full ledger.
This distinction is necessary and is respected in both component and
joint drafts.

Every changed short row therefore has `Q=(v,a,b)` with one core v and
two ordinary vertices. With d the complete matching degree of v,
`r=2m-d`, `J=0`, degree `4(m+d)`, and `K=W=(m+d)/(3A)`. The original
integer gate is exactly `m+d>=6`, since `11/2<3A<=50/9<6`.

### Complete matching classes and one global choice

Only v can be a pool root. Every ordinary matching endpoint must occur
in the single borrowed pair; otherwise an ordinary endpoint remains
inside a putative induced support and has degree at least four. This
gives exactly the O, A and C matching cases. It excludes, in particular,
two distinct mixed matching pairs from masquerading as one ordinary pair.

In O and A the potential pool-borrow pair is unique. The complete source
recovers its induced deletion path and therefore the two endpoint pairs.
Choosing the least endpoint pair once yields four legal root-v exits.
The retained ordinary endpoint or pair excludes every original R25 pool.
All pool losses for that actual row are summed before division by four.

In C, the complete `(v,M)` determines the entire geometric collision set,
including zero-demand roots. The matching-type alternatives in R54 remain
unchanged by the extra retained C4. For d=2 the fixed-endpoint deletion
lemma gives c<=2. For d=3, the three type-1 pairs give c<=3; when m=3
the seven-triangle exclusive-neighbor obstruction reduces this to c<=2.
For d=4, the unique type-2 pair is the only possible collision pair.

The stated chosen q is noncolliding in every branch: its removal leaves
root degree one or three, or in the m=3,d=3 branch q fails the complete
geometric collision test by definition. This choice depends on the whole
actual matching and root, not on an originating pool. The new gate rejects
the m=3,d=2 case; it is not silently retained from the old normalization.

### Both physical C4s share the complete column

All selected short exits use a core singleton and create a C4 with one
unique wholly core block and two ordinary vertices. That block recovers
at most two reverse old rows per actual C4. The whole column may therefore
have four arriving directions. The complete target matching determines
the source matching class, independently of which C4 is inverted.

For one physical arriving C4, a type-1 q creates exactly four missing
directions; a type-0 q creates six. O and A have increment at most 2f,
while C has at most 2cf, with c<=2 or c<=3 in the respective cases.
Original qualification implies f<=w4, so each actual circle's increment
fits its own actual missing-slot subset. The subsets for different C4s
are disjoint members of the full formal inverse set. Summing them gives

    Delta_short <= sum_R S0_R <= S0,
    H + Delta_short <= H + S0 <= 1.

Every other qualified short and long inverse remains in H; SK and SW
are preserved. No circle receives another copy of 1-H. Short repairs
never use an ordinary singleton.

## 3. Complete long restoration and all ordinary-root baselines

For fixed borrowed p, D=M\{p} is fixed. Each root has at most four actual
outputs, each with its own `rho_t<=h_D(v)`. Summing over the shared
allocation gives loss at most `4c_s` for this p, and summing actual pairs
gives the one complete loss `ell_s<=4m c_s`. This does not assume common
pool occupations or common withdrawal factors. The target root and
remaining matching identify the pair/root partition.

If the two retained C4s contain k core vertices, an affected long Q has
at most 8-k core vertices because at least four other core vertices are
matched. Ordinary roots with both cyclic neighbors ordinary number at
least e-25, e-22, e-19 for k=0,1,>=2. All m matching pairs, both patterns
and both output directions yield `4m g_s` distinct legal exits. Their
ordinary root has at least four neighbors in its remaining matching,
excluding all R25 pools. One uniform distribution restores the one loss.

At an ordinary-root receiver every formal inverse is structurally legal.
All original K decisions and complete W remain in the single ledger.
Each arriving long entry is bounded by its own normalized baseline times
the appropriate alpha. This termwise fact sums over all qualified long
inverse rows, including all unchanged ones in the baseline.

The three short-baseline and long-incidence regimes were rederived:

| Total retained short core count | Complete short baseline | Long r bound | Complete uniform upper bound |
| --- | --- | --- | --- |
| 0 | sixteen admitted directions, total `4/(3m)<=4/9` | 36 | `116/135` |
| 1 | twelve ordinary-triangle directions plus the four one-core directions only when `d>=6`; total `1/m+1_(d>=6)/d<=1/2` | 30 | `251/306` |
| >=2 | both actual qualified short channels, bounded by their combined raw `16w4` | 25 | `449/450` |

For k=0 the coarse long K bound is 9/10 at e=28, so it does not admit
every formal row. The draft correctly bounds only originally qualified
directions and retains actual rejections in SK_e. For k=1 and k>=2 the
original lower bounds exceed one. In k>=2, the stronger lower bound also
exceeds `1+1/(e-19)`, so the whole increment fits the actual long normal
slack term by term.

All complete bounds, positive margins and uniform-ceiling factorizations
were independently checked as exact symbolic identities. Their signs
hold for every real e>=28; no finite sweep is used for the theorem.
Both short channels stay in H in every regime, even though no short
restoration enters these ordinary-root columns.

## 4. Full source union and inherited policies

An affected row operates its unique main Q. Producing a C4 requires
|Q|=3; producing the long circle requires |Q|=e-1>=27. Thus it cannot
receive both policies. Every pool operation of that row has the same
produced even-length multiset and the same matching size. The active
pool set is deduplicated before computing its one loss.

Short receivers have core roots and long receivers ordinary roots.
No restoration enters any original R25 pool. Each active pool therefore
has final old-plus-new load `min(1,H+h)`. Every old row regains precisely
the withdrawn amount; zero-loss rows stay unchanged; each new direction
has its prescribed unit allocation. Original normalization does not create
an extra W-1 account.

The previous `{4,e}` policies have two actual even circles, the R52
five-circle policy has five, and the all-long policies have no C4. The
new profile has three actual circles. Its strict inherited empty-pool
test fails: the right-hand threshold is at least `3-2/27`, while its
A is at most 50/27. Thus no old nonzero repair on this profile has been
omitted from the ledger. Existing empty-pool sources add no withdrawal;
any already included actual new direction must remain a single row.
The R51 C6 example is correctly described as a separate partial two-circle
column certificate rather than an entire source-union theorem.

The connected exact graph and the unchanged R21 inverse/target-spectrum
arguments exclude other old source types from the relevant target layer.
All actual R21 inverse directions within the layer are included, regardless
of whether they will be changed. These observations justify preserving
the prior table while applying the new repairs on the new profile.

## 5. Genuine unbounded two-channel positive loss

The literal T/V target covers all e+33 vertices for every even e>=28.
The two actual mixed C4s use core blocks 08 and 56, respectively. Their
old triangles and matching sets are different actual source rows; each
has two distinct reverse directions. Both have degree 28, r=2, J=0,
original K=W=7/(3A)>1 and normalized entry 1/28.

The T row's four pools have h=1 and positive old occupation, so its
loss is exactly 1/7. For V, all three actual inverse channels were kept.
The ordinary C4 contributes 2/7. The mixed C4 contributes 1/12, with
four missing and two original-K-rejected directions. Thus its full short
baseline is exactly 31/84.

The eight invalid long blocks in the witness were checked from the two
remaining path endpoints and the literal root-10 adjacency. The legal
long blocks have r=21,19,18 and pass the original K gate strictly for
all e>=28. The r values follow from the six Q-core missing incidences
`2,4,4,4,1,3`, with the stated changes when removing 4, x or 1.

For the exact J table, the four ordinary positions between consecutive
cores `(1,2),(2,3),(3,4),(4,x)` contribute `4,4,1,0`, giving the generic
J=9. The two specified exceptional ordinary blocks put 10 at ordinary
distance two from x or 1 and add two. The three legal mixed removals
replace the endpoint core pair by `(3,10)`, `(4,10)` or `(10,2)`, giving
J=10,10,7. New mixed matching pairs have an ordinary endpoint and add
no double-absent pattern. This verifies the finite local-form table
for an arbitrary ordinary tail, not just at the controlled length.

The weaker universal `J<=r` follows since every missing incidence occurs
in exactly two patterns and each double-absent pattern uses two such
incidences. Thus the complete long baseline is at least
`(e-8)/[6(e-4)]`, giving

    H_V - 1/2 >= (3e-68)/[84(e-4)] > 0.

All four actual V pools share this H because changing the created ordinary
tour does not change any relevant matching/Q incidence or length-based
normalizer. Consequently both reverse V rows have positive loss as claimed.
The two T plus two V directions arrive at one physical receiver, and the
eight short missing slots pay their combined increment in one complete
ledger. No purely prospective loss is being presented as actual.

## 6. Independent diagnostic evidence

No author primitive or checker was imported. The literal graph engine
reconstructs forward operations and all formal inverse blocks, retains
reversals, deduplicates actual rows and columns, applies the original
K gate, calculates complete W and checks the exact degree identity.

* `check_double_ordinary.py` verifies the fixed core and the named e=28
  full cover, including complete short and long receiving columns.
* `check_short_core_cases.py` checks all 337 deduplicated `(v,M)` core
  configurations obtained from a literal support deletion plus a disjoint
  core pair. Every selected q is noncolliding and satisfies the stated
  one-circle missing-slot bound. Of these, 111 m=3,d=2 configurations
  fail the new original gate. No m=3,d=3 case has three collisions.
* The same local fixed-core attack checks 1,352 legal two-core-Q pool
  configurations and 275 legal all-core-Q configurations. The maximum
  positive K numerators before division by A are 5/3 and 2/3, respectively;
  all are rejected. These finite checks corroborate the analytic incidence
  proofs and do not replace them.
* `check_double_channel.py` independently reconstructs all 72 formal
  inverse directions at each named e=28 column and all four actual pools
  of each of the four arriving directions.
* `check_long_symbols.py` checks the exact raw mass, all long-bound and
  uniform-ceiling identities, and the positive V-pool lower margin.

The shared e=28 T/V receiver has 4 admitted, 4 rejected and 8 missing
short directions, plus 40 admitted and 16 missing long directions.
The complete exact values are

    H_V = 1478139301/2856688380,
    ell_V = 49795111/10346975107,
    Delta = 763967206/10346975107,
    H = 10407790787/37349295984,
    S0 = 11/25, SK = 9/50,
    SW = 94623542173/933732399600,
    H+Delta = 19460398498702348559/55207462258631867184 < 1.

The five long `(r,J,D)` types at the V pool independently match the
draft, with direction counts 2,2,2,4,30 at e=28. Every legal long
direction passes its original gate. All raw, legal and qualified counts
are retained in the JSON results.

These computations remain named controls on the one fixed graph family.
They are not a graph-order enumeration, an e-range proof or a substitute
for the symbolic and geometric arguments above.

## 7. Next-profile note

`FIRST_REMAINING_PROFILE.md` is correct as an **open next obligation**.
Its literal C7_56 support, three ordinary C4s and e-circle cover exactly
e+39 vertices for q=e+7. The root-1 deletion matching is `{06,23,45}`
and its original aggregate allocation is 2/3. The old row has
`m=4,d=4,r=4,J=0`, degree 32, complete `K=W=8/(3A_3)>1` for e>4,
and f=1/32.

All three ordinary C4 channels contribute eight qualified directions
each at every prospective pool. Thus H>=3/4, rho>=5/9 and the single
old-row loss is at least 5/72. The complete long traffic can only
increase that lower bound and has not been discarded. The cover fails
the old strict empty-pool criterion and has a different actual profile
from every newly closed R55 case.

The note correctly changes the normalization to `A_3=2+e/[2(e-1)]`.
It also correctly observes that an ordinary short inverse from a C5
support now has m+d=7 and is rejected, while the stated C7 row has
m+d=8 and passes. It does not claim any completed three-short repair.

## Final review disposition

There are no blocking or nonblocking mathematical correction requests
for the exact approved hashes above. The rigorous scope is the stated
fixed-graph auxiliary source union for all even e>=28, plus a genuine
unbounded four-arrival witness. The public Lean specification is approved
as finite-weight and scalar contracts with geometric input obligations.
Formal execution, exact wrapper/body/axiom verification and publication
attribution must be reported independently of this mathematical approval.

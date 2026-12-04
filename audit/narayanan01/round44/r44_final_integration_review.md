# ROUND44 final integration review

## Inputs and verdict

The integrated mathematical manuscript was hash-checked before reading at:

- research/NARAYANAN_01_ROUND44.md:
  11b75fd542bdf7bd8332e562f3547841bbcc365ddf2707694796b0413b2257c3.

The final candidate was then hash-checked at:

- a6a75780b6da6dece0c28d4699d693b988762b50a7eac0dd8dde57f21fde6643.

Reversing exactly the phrase change from
"historical vertex names $q_0/q_1$" to
"historical q0/q1 vertex names" reproduced the first hash exactly.
Thus the intervening change is one historical explanation's word order and
identifier typesetting, with no mathematical change.

APPROVE the integrated mathematical statements in sections 1–12, within
their expressly stated scope. No P0 or P1 mathematical gap was found.
The previous P2 scope wording in section 9 is resolved: it now inherits
the structural classification and repair arguments of sections 2–3 and 5,
not the fixed b=3 full-cover witness of section 4.

This review builds on my earlier independent reviews of sections 1–8 and
the finite-branch extension. For new sections 10–12, I read the integrated
manuscript itself and reconstructed the calculations below. I did not read
another agent's report as a substitute for this verification, and did not
run a new graph-order enumeration.

This is not approval of the main permanent inequality, arbitrary overlapping
supports, or a Lean formalization of the whole graph theorem. The positive
witnesses remain witnesses inside the auxiliary-union theorem.

## 1. Faithful integration of the arbitrary-b theorem

Section 9 preserves the approved fixed-N matching table. At a branch root,
A/B/C cannot provide competing exceptional blocks: the retained edges
0v_i versus 01 conflict; A retains v_i whereas C does not; and B's 01
conflicts with C's 12. At root 2 the single and double A matching classes
retain two versus one common-path pairs.

Accordingly, all selected blocks at an actual target either have two zero
endpoints, or the whole target has at most one selected block. In the first
case every actual support origin is included in the one set B_R for each
actual circle. The injective shift j -> j+1 spends distinct unavailable
slots. A second support description does not duplicate the restored old
matching/cycle/direction identity.

The stronger integrated bound is therefore valid:
Delta_t <= h S0(t), and
1-H_t-Delta_t >= (5/7)S0(t)+SK(t)+SW(t).
The graph qualification, complete W, row conservation and unchanged baseline
are the same as in the already reviewed common flow.

## 2. Section 10: all-N positive withdrawals and the six marked rows

For the seven length-N even circles,
Phi=7N/[2(N-1)] and beta=w_R=1/(14N).

An ordinary-channel pool inverse has L=N-1, r=4, complete degree
16(N-2), and K=W=(8N-16)/(7N). Its 2N actual directions contribute
N/[8(N-2)]. Six such channels imply, at every root of every stated group,

H_t >= 3N/[4(N-2)] > 3/4,
sum_v(1-H_t) <= 7(N-8)/[4(N-2)] < 7/4 < 2.

Hence lambda=1-5/(7H_t)>1/21. This argument is uniform over the legal
actual tours in the stated cover family; it is not inferred from one
overloaded target.

At the named shared repair target, each of the three branch-pair inverse
blocks gives two genuinely distinct old directions. The source for that
block has one formal/live signature. Sources from different branch pairs
have different matchings, so there are six distinct actual rows.

Their five nonordinary old vertices have missing counts 4,5,5,5,5,
giving r=24. The prescribed spacing excludes a release whose two cyclic
neighbors are both nonordinary. For such a release x, with cyclic
neighbors a,b, the exact directed operation count is

d_x = 2[deg_M(a)+deg_M(b)-2m].

Summing counts every deg_M twice and subtracts 2m at every release:
D = 4 sum_u deg_M(u) - 4mL.
For m=4 this gives D=16L-4r=16N-112. The subtraction in the integrated
equation is necessary and is present.

Consequently K=W=(8N-56)/(7N), and these values equal one precisely at
the endpoint N=56. The title's zero-surplus witness is this endpoint;
for N>56 the row surplus is positive. Each marked row nevertheless
has positive withdrawal on all four pool edges for every N>=56.

At a fixed repair column the only selected blocks are the three branch
pairs. Therefore exactly six actual old directions increase, with

6/[21(16N-112)] < Delta_t <= 6/(49N).

The six zeros form three separated adjacent pairs. Each pair forbids four
starts, and at least three ordinary vertices between pairs makes the
twelve forbidden starts distinct. Thus S0=24w_R=12/(7N).
These are actual shared slots, not six separate column allowances.

For qualification of unchanged baseline rows:
- borrowing a whole branch pair gives r=24;
- a usable ordinary-ordinary block gives r=20;
- a retained ordinary channel gives r=2;
- branch/ordinary mixed blocks are unusable because the outside branch
  partner is a root-word zero.

All actual usable rows qualify for N>=56. Complete W is allowed to differ
from K; no uniform marked-row W is assigned to the rest of the baseline.

## 3. Independent exact arithmetic for the named N=56 figures

I independently recovered the degree histograms for the displayed long
ordinary gaps. This uses the actual local pattern indicator expansion;
it does not read the author/reviewer output ledgers.

At the shared repair column the 88 created-channel directions split into:

- 6 whole-branch directions with D=784;
- 12 ordinary-block directions near a branch boundary with D=804;
- 70 remaining ordinary-block directions with D=800.

The six retained ordinary channels have 672 directions total with D=872.
The twelve exceptional D=804 directions have the added double-missing
correction 4, giving K=50/49 and W=201/196. Thus the full old load is

H_t = 6/784 + 12/804 + 70/800 + 672/872
    = 25213059/28627760.

At each associated pool, the 96 created-channel directions split into:

- 4 whole-other-branch directions with D=800;
- 8 near-boundary ordinary directions with D=792;
- 84 remaining ordinary directions with D=784.

The six ordinary channels contribute 672 directions with D=864.
The eight D=792 directions have K=1 and W=99/98. Therefore

H_pool = 4/800 + 8/792 + 84/784 + 672/864
       = 41581/46200,
lambda = (H_pool+2/7-1)/H_pool = 8581/41581.

There are twelve distinct withdrawal columns: four for each selected
support, shared by the two directions of its corresponding old row.
Each marked row's normalized current edge is 1/784, and its four equal
pool reductions are restored over four exits. At this one shared column,

Delta_t = 6 lambda/784 = 25743/16299752.

Exact rational arithmetic was actually evaluated for these identities and
also confirmed

S0=3/98,
H_t+S0+2538341/28627760=1,
H_t+Delta_t=150037745367/170052984080 < 1.

This independently checks the printed rational values and direction counts.
It does not certify how another implementation was executed or identify
two differently labelled tours as the same actual target.

## 4. Section 11: the genuine double-weak positive-withdrawal family

The full cover has L=N-1, N-6 ordinary vertices on Q, two ordinary
matching endpoints and six all-ordinary length-N circles. These use
exactly q=7N-4 ordinary vertices.

The complete degree must use the actual weak-chain counts, not section
10's no-double-missing shortcut. The five theta releases give four
outputs each; the two end ordinary releases give six each; the N-8
interior ordinary releases give sixteen each. Hence

D=5*4+2*6+(N-8)*16=16N-96,
r=26,
K=(8N-60)/(7N),
W=(8N-48)/(7N).

Original qualification holds exactly on the stated N>=60 range. In
particular at N=60, K=1 but W=36/35: complete W is not replaced by K.

The six ordinary pool channels again force lambda>1/21 on every actual
pool edge and a whole-group direct residual below two.

At the specified C repair target, only two actual old directions are
selected:
- C's fixed D matching and retained 0-c_2 edge force its original p block;
- A's only formal block 0c_2 is structurally unusable at this actual tour,
  because its outside endpoint d_2 is a nonneighbor of c_1;
- B would need both common pairs 01 and 23, neither present in N, and
  one inverse borrowed block cannot restore both missing matching pairs.

The current root c_1 misses precisely the three consecutive cyclic
positions d_1,d_2,0. They forbid six distinct starts, so S0=6/(7N).
The two positive selected increments satisfy

2/[21(16N-96)] < Delta_t <= 2/(49N),
S0-Delta_t >= 40/(49N)>0.

The created circle has positive baseline from its marked qualified row.
A retained ordinary-channel inverse has r=5 and
K=(8N-18)/(7N)>=1, so all six retained channels carry actual traffic.
No proof that every created-channel inverse qualifies is needed or claimed.

## 5. Section 12: exact formalization scope and cross-edge boundary

I directly read Narayanan44RootWord.lean, not another agent's report.
It contains twelve theorem declarations using epsilon:ZMod n->Bool,
the actual outside-endpoint conditions at k-1 and k+2, and Fin 2 for
directions. The displayed indicator-sum, unavailable-direction count,
shift injection, and one-zero/four-direction claims match sections 7–9.
The cardinality statements are derived from the actual finite sets;
they are not conclusions imported as numeric assumptions.

The module explicitly does not formalize graph legality, induced-support
classification, R25 selectors, recipes, or the full common-flow theorem.
The integrated prose states that limitation correctly. The old
Narayanan01.lean SHA-256 was directly recomputed and remains

7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.

I did not independently rerun Lean, axiom audits or CI in this integration
pass. Their execution claims must be supported by the separately preserved
actual execution records. No green CI status is inferred from source
inspection.

The one-cross-edge example is unchanged from my supplement and remains
correct. After adding only edge 5–8, U_B and
U_*=(0,1,2,3,4,5,8) have the same D={01,23,45} at distinct old roots 6
and 8. The row is a full cover of the q=8, n=39 graph. Both roots have
four legal pool outputs. Per-release counts 16,4,16,8,8 give D=52;
r=8, A=6/5, K=2 and W=13/6.

This invalidates the same-root signature lemma in the enlarged geometry.
The manuscript correctly does not call it an overload, absent-exit result,
deficient Hall cut or counterexample to the permanent inequality.

## Final limitation

The proved result is the simultaneous R21/R25 auxiliary source union on
the stated finite-short-branch carriers, plus the specified genuine
positive-withdrawal witnesses and the exact cyclic-slot formalization.
General F, different-root overlapping signatures after cross-branch edges,
original-K<1 sources, k=3 mixed layers and other negative source classes
remain outside the theorem. This limitation is consistently retained in
the integrated manuscript.


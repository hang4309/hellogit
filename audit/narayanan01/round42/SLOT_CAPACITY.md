# ROUND42 author note: weighted actual slots and a qualification window

Date: 2026-12-04 (UTC+8).
Starting research commit: 0d10ff732e4351c090033745587fd3d29cb30382.
Role: mathematical coauthor, not independent verification.

The fixed target remains the arbitrary-n symmetric 0/1 Narayanan
inequality. This note supplies structural capacity lemmas for the
original-qualified R21 / R25 auxiliary union. It proves neither the
full conjecture nor an unrestricted Hall obstruction.

The definitions are the actual ROUND21 inverse, original positive-part
K gate, ROUND25 selector and directed sources, and complete normalization
from ROUND36/39/40/41. Reversal is a different actual source direction.
No graph-size computation, Lean, Lake or CI was run for this note.

## 1. Exact weighted slot decomposition, with the actual root word

Fix an actual I target t, with singleton root z, remaining matching D,
and actual directed even circles E_t. Write |D|=m-1. For an actual
R=(a_0,...,a_(l-1)), define

    epsilon_j = 1 if z a_j is an F edge, and 0 otherwise;
    p_j = {a_j,a_(j+1)};
    u_j = epsilon_(j-1) epsilon_(j+2);
    b_R = sum_j u_j.

Indices are in the ACTUAL cyclic order. The inverse through p_j closes
the remaining path with z, and exists precisely when u_j=1. This includes
C4: its two remaining endpoints are also adjacent on the complementary
edge, but the relevant inverse still uses the actual three-edge arc.
Each usable block has two different old odd-cycle orientations.

Put w_R=1/[4(l-1)Phi(E_t)], B_R=2l w_R. Normalize every selected old
row once by its COMPLETE W_s, giving f_st=beta_st/W_s. Every unchanged
original-qualified ancestor remains in the following sums. Let Q_R be
the original-qualified actual slots among the 2b_R usable directions.
Then the full column deficit splits exactly into three disjoint terms:

    1-H_t = S_0(t) + S_K(t) + S_W(t),

    S_0(t) = sum_R 2(l-b_R) w_R,
    S_K(t) = sum_R (2b_R-|Q_R|) w_R,
    S_W(t) = sum_R sum_(alpha in Q_R) w_R(1-1/W_(s_alpha)).

The first term is exact structural missing-block reserve, with the
actual weight of each actual circle. The second uses the ORIGINAL
qualification, including all positive-part channels. The third is
already present in the current normalized column. It is not another
row budget W_s-1. Each resource is indexed by this actual target, actual
circle, borrowed block and actual old direction.

Thus a shared collection of increments fits if it can be injected into
distinct resources from these sums, possibly together with genuinely
withdrawn current flow at the same target. Such withdrawals must also
obey the actual-row conservation conditions of (36.4)/(41.22).

### 1.1 Exact inverse missing-count formula

For a usable block p_j, define

    a = e_G({z},V(D));
    d_i = e_G({a_i},V(D));  T = sum_i d_i;
    chi_j = e_G(p_j,V(R) minus p_j).

The consumed old circle is C_j=z+(R minus p_j), and its matching is
D plus p_j. Counting missing F edges by their old-circle endpoint gives
the exact identity

    r(C_j) = a + (2-epsilon_j-epsilon_(j+1))
                 + T-d_j-d_(j+1) + chi_j.

The four terms count z--D, z--p_j, (R minus p_j)--D and
(R minus p_j)--p_j. There is no overlap. In particular F edges are not
mistaken for G edges. This reduces to the earlier all-one-root-word
formula only when its extra hypotheses hold. The operated K term is
(m(l-1)-r(C_j))_+/[(l-1)Phi], and OTHER old channels must still be added.

The substantive lemmas below use these real slot resources: they force
ineligibility or normalization loss at actual slots. The decomposition
alone is not presented as a new flow theorem.

## 2. Structural qualification window on an induced C7 interface

Assume all of the following actual target facts.

1. There is an induced U=C7; every ordinary core vertex is adjacent to
   every U vertex, and the ordinary core is a clique.
2. The target root z is ordinary. Its matching consists of four U
   vertices and an ordinary core pair p. There is one actual R_* of
   even length l=L+1, containing the other three U vertices and only
   ordinary vertices otherwise. Other actual even circles have no U.
3. The four retained odd satellites contribute zero to the original K
   and have zero actual I degree for EVERY inverse considered here.
4. The only selected R25 induced support relevant to these sources is
   U, with the original selector. Therefore a row increased here from
   a pool must recover six U matching vertices.

The ordinary condition on p is essential. Being inside one old ordinary
block, across two old ordinary blocks, or on universal ordinary ports
makes no difference: all those endpoints lie in the same ordinary
clique and are U-complete. A pair containing a marked vertex is not
covered by this qualification-window statement.

All actual root words on R_* are one. Hence its structural reserve is
EXACTLY zero. For an inverse borrowed block b put k=|b intersect U|.
Its old odd circle has 3-k U vertices, while its matching has 4+k U
vertices. Every old U vertex has at most two neighbors in U, so the
missing-cross count obeys

    r(C_b) >= (3-k)(2+k)
             = 6 for k=0 or 1;
             = 4 for k=2.

This counts distinct missing edges by distinct old-U endpoints. It
does not depend on a representative direction or on a particular tour.

Consequently, throughout the qualification window

    4-6/L < Phi(E_t) <= 4-4/L,                         (SLOT.1)

EVERY structurally usable block that is not U--U fails the original
K>=1 gate. Indeed its total K is at most (4-6/L)_+/Phi<1; hypothesis 3
is what makes this a total K bound, rather than an unjustified deletion
of other positive channels.

For a U--U block the old circle has one U vertex and otherwise ordinary
vertices, and the old matching consists of the other six U vertices and
ordinary p. It has exactly r=4. Its full actual operation count is

    D=16L-16,
    K=W=(4-4/L)/Phi,
    f_st=1/[16(L-1)].                                 (SLOT.2)

To see the degree equality: only the single old U vertex misses matching
endpoints, and it misses four of them. At the two cyclic neighbors of
that vertex these remove eight directed outputs each; all other roots
have sixteen. This also holds for an old triangle. The satellites have
zero operations and no complete-W term is omitted.

Let a_* be the number of actual adjacent U--U blocks in R_*. There are
at most two because three vertices of C7 span at most two edges. The
only qualified slots in this actual channel are its 2a_* U--U directions.
Thus

    S_K(t;R_*) = 2(l-a_*)w_R*,
    L_R* = a_*/[8(L-1)].                              (SLOT.3)

Every increased pool ancestor must use one of these same blocks to
recover six U matching vertices. The marked count is at most 2a_*,
across ALL old roots and originating pools, not per group. If each
increment is at most h w_R*, h=2/7, their total is at most 2a_*h w_R*.
Since l>=4 and a_*<=2, the ineligible-slot reserve alone exceeds this:

    2(l-a_*)w_R* > 2a_*h w_R*.

This is a structural capacity certificate where the modified channel
has no missing block at all. A fixed deterministic ordering can assign
distinct ineligible slots to each actual marked direction. No baseline
through another actual circle is deleted or presumed empty.

### 2.1 The ROUND42 small-C6 specialization

In the dense-family construction, the consumed old C5 contains one U
vertex and four ordinary nonports. Choose an ordinary nonport root not
adjacent to the U vertex in the actual old tour and borrow a fixed pair
of D_v. The new C6 has a UNIQUE actual adjacent U--U block: the inserted
pair is separated from the old U vertex by ordinary vertices on both
sides. Thus a_*=1.

With four retained ordinary C38s and one giant circle J of length N,

    Phi = 3/5 + 4(19/37) + N/[2(N-1)]
        = 1167/370 + 1/[2(N-1)].

For the stated N=7q-158, q even>=100, this lies strictly between 14/5
and 16/5. Therefore exactly two of the twelve structural C6 directions
qualify, while ten fail ORIGINAL K. The real qualification reserve is

    S_K(t;C6)=10w_6,

and all simultaneous increases there total at most 2h w_6=4w_6/7.
For example, assign any one of the ten ineligible direction slots to
each of the at most two marked directions; its w_6 budget exceeds
h w_6, and the assignments are disjoint. The other eight ineligible
slots and all unchanged-channel deficits remain unused by this proof.

The global support classification and simultaneous fallback branches
are proved in the separate DENSE author note. They are necessary for
the unique-U recovery hypothesis; this bound must not be carried to
graphs with new selected odd supports without a new marked-count proof.

## 3. An alternative certificate from occupied C38 normalization slots

This is a SECOND, independently sufficient certificate for the SAME
small-C6 repair, not an additional private allowance to add to section 2.

Choose canonically one retained actual C38 consisting only of ordinary
vertices. At the repair target all its 76 inverse direction slots are
structurally usable. Every such inverse has old circle z plus 36 ordinary
vertices and matching four U plus p plus its borrowed ordinary pair.
All old-circle/matching cross edges are in F. Thus, exactly,

    r=0,  D=16*37=592,  K=W=4/Phi>5/4,
    w_38=1/(148Phi),  f=1/592.

Each already OCCUPIED direction slot has the genuine current deficit

    w_38-f = w_38(1-Phi/4) > w_38/5 = w_6/37.          (SLOT.4)

Choose eleven distinct actual adjacent blocks of this C38. Order the
two reconstructed old directions per block deterministically. Assign
the first-direction slots to the first marked C6 ancestor and the
second-direction slots to the second. All 22 donor identities are
different. If one marked direction is absent, its slots stay unused.
Each marked edge obtains more than

    11w_6/37 > 2w_6/7 = h w_6,

because 11/37-2/7=3/259. This pays both marked directions simultaneously
with all six actual inverse-cycle baselines retained. It is not a
two-direction estimate per source and not a claim that another channel
is empty. The donor rows themselves are not withdrawn or changed.

The same ordinary-clique argument treats p within an old block, across
two old blocks, or consisting of ports. If p contains a mark, r=0 need
not hold and this certificate is inapplicable. The small-C6 override
never has such a p; all other rows use the separately proved mark-root
or same-U-root fallback, with disjoint output root classes.

## 4. Earlier partial route, retained without promoting it

Before the C6 qualification window was found, a port-root route was
considered for the one-foreign-nonport supports of ROUND41. In the new
dense ordinary clique, an ordinary conflict pair p gives, in another
such actual C_q channel J, r<=6 for borrowed blocks avoiding J's foreign
ordinary vertex. There are at least q-2 such blocks. If J's mark is
retained it misses at most four U and two p endpoints; if borrowed it
can be missed only by the one retained foreign ordinary vertex.
Hence K>= (8q-20)/(7q)>=51/49, and eight distinct donor slots per marked
direction give 8*(2/51)w> (2/7)w. A borrowed block containing the foreign
vertex can instead have r=7, so it must not silently use the r<=6 claim.

If p contains the first support's mark, at least q-11 foreign ordinary
nonports remain in the other J inverse and miss that mark. This exceeds
the original eligibility threshold q/2-4, excluding that inverse.
These were useful partial donor estimates. The main ROUND42 endpoint
uses the stronger ordinary-NONPORT-root C6 construction in sections 2-3
and does not depend on this earlier route.

## 5. Scope and first gap outside these hypotheses

The exact b_R and missing-count identities in section 1 are general
actual-slot formulas. The qualification window and occupied-slot
injections require their stated structural hypotheses. In particular,
positive other old K channels, a marked conflict endpoint, additional
selected induced odd supports, or loss of the ordinary clique can
invalidate their respective bounds.

Where neither structural resource controls all marked directions,
the missing obligation remains a certificate in the COMPLETE actual
column, or a genuine common residual relay obeying (36.4)/(41.22).
Failure of either sufficient certificate is not a full legal-I Hall
failure. No deficient u=1 cut is asserted by this note.

This author note contains analytic derivations only. The separate
actual-graph witness and fresh independent reviews have their own
execution records; their results are not claimed as executions of
this note. No protected work, issue, external service, or git history
was changed by this coauthor.

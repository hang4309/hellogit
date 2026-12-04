# Independent review of the complete R50 manuscript

Reviewer: `/root/coupling_geometry`. The reviewer did not draft the root
manuscript or the independent witness note and does not implement its Lean
module. This is a mathematical and evidence-scope review, not a claim that
pending Lean/CI work has run.

## First submitted manuscript: reject until literal input corrections

Both claimed SHA256 values were recomputed **before** reading:

| Artifact | Verified SHA256 |
|---|---|
| R50 draft 1 | `434a1ded88bf4d0af62d39d17d0acf7053f0d4fe7e6b6bb7d68d79c5806303b8` |
| Independent witness note | `650030282276abf42da17c82bd1e878a20c691ae1e0c22277ea8ec73cb5c0397` |

**Verdict for that exact first manuscript: REJECT pending the corrections
below.** There is a false literal graph-neighbor assertion, although the
numeric r/D/K/W conclusions survive its correction. No failure of the
proposed flow construction was found.

### P0: the literal core-4 neighbor claim is false

Manuscript §7 listed core vertex 4's matching neighbors as `{0,5,7}`.
The exact current graph has no edge 04 and does have edge 49. The correct
set is `{5,7,9}`. This is confirmed independently against the frozen R49
`fresh_control/original_run/input.json` exact edge list, the R48/R49
induced-C7 description, and the witness note's edge list. A=(0,1,2,3,4)
is a PATH, not a closed C5. Adding 04 would chord the C7s, so it cannot be
treated as an innocent alternative graph convention.

This is P0 for the narrow existing assertion that the table gives the
**actual** F-neighbors. The conclusion `r_4=3` is unchanged: three correct
neighbors replace three incorrectly named neighbors. Therefore `r_Q=23`,
`D=12N-104`, and `K=W=(6N-52)/(5N)` are unaffected once the actual graph
identity is repaired. The independent witness note is correct here.

### P0: reviewer's earlier control used an extraneous 04 edge

Inspection during this review found that the earlier
`geometry_review/check_geometry.py` likewise added `(4,0)` to its explicit
core edge set. Its claim to use the exact +68 graph is false. The earlier
script checked only the 36 fixed matching/root pairs, the root-10 weak
neighborhood, the common root-10 local degrees, and the induced common-exit
support. None of those local predicates uses edge 04: the first checks use
the prescribed D data; the last checks concern vertex 10 and support
`{10,0,8,5,6}`. Thus its observed numerical results remain valid local
predicate results, but the old successful execution must **not** be called
a control of the exact carrier input.

Root authorized correction of this reviewer's own measurement input after
the original evidence was retained. The successful but wrong-input script
and execution are preserved in `attempt2/`; the earlier seven-versus-six
edge assertion failure remains preserved separately in `attempt1/`.
The current script removes only 04 and reruns the same 36 pairs and the
same fixed local assertions. It must add no graph-order sweep. Actual
corrected execution and byte hashes are recorded in the addendum below.

### P1

No additional P1 mathematical construction defect was found.

### P2: explicit notation for a distribution supported on exits

In §1, `pi_st` is introduced as a distribution **on A_s**, and (50.3)
then uses it for all targets. The standard reading is that it is zero
off A_s. Stating that extension explicitly would make the reusable
sufficient condition easier to apply without an implicit convention.
Similarly x_b in the slot statement is understood to be the sum of **all**
selected increments at that one physical block, including both old
directions. The existing wording and physical-identity convention support
this reading; these are clarity points, not counterexamples to the
stated intended sufficient theorem.

## Substantive independent audit of the construction

The following checks apply to the first manuscript except for the literal
neighbor/input defects above, and will be rebound to the corrected bytes
after rereading them.

1. **General row condition.** On each affected old row, P is a finite SET
   of actual incoming-to-active-pool edges; duplicate descriptions add no
   summands. Proportional coefficients are nonnegative and at most one.
   Exits are actual legal edges, disjoint from all h>0 pools. A supported
   probability distribution gives nonnegative updates and exact full-row
   conservation. The pointwise f'<=1 follows from nonnegative unit row sum;
   it is not an assumed residual edge ceiling. Zero-loss rows remain
   unchanged. These are sufficient hypotheses, not a proof that arbitrary
   rows possess such exits.
2. **Proportional formula including H=0.** For H>0,
   `(H+h-1)<=Hh` follows from `(1-H)(1-h)>=0`. Taking positive part and
   dividing proves `0<=rho<=h`. At H=0 the positive part is zero because
   h<=1. Thus `H(1-rho)+h=min(1,H+h)` is valid, including both boundaries.
3. **All 36 matching pairs.** The old 28 obstructions remain structural;
   each new pair with V10 is excluded by a root or actual intersecting
   pair except T10. The sole compatible union is exactly `{08,56,79}`.
   Two type names refer to root 10 on the same actual Q. It has ordinary
   neighbors because 0,6,9 are matched. This proves actual degree four
   for each pool and common-exit edge set, not just compatibility of D.
4. **One row loss.** Two disjoint four-edge pool sets have coefficient
   bounds 1 and 1/2, with the same complete-normalized c. Their one union
   loss is at most 6c. Sharing it over one actual four-edge A gives 3c/2
   per exit. R45's equal-cardinality hypothesis is not discarded; no
   two-pool restoration duplicates a unit row. Full W and original K
   supply `c<=w_R` without assuming W=K for arbitrary rows.
5. **Coupled column.** Matching `{08,56}` identifies the common-exit class
   and forces selected block 79. It has at most two inverse directions,
   jointly at most 3w_R. Root 10 misses 7; its ONE four-direction witness
   is enough. Single T/V receivers retain 79 and U10 retains 49, so no
   uncounted root-10 repair type shares that physical column.
6. **Single T/V receiver.** T has d<=a. V's sole weak neighbor 0 gives
   a=2,d<=4, and coefficient 1/2 restores the <=w_R per-direction cap.
   A same-column pair of blocks 08,56 contributes at most 4w_R on one
   actual circle, paid by the true witness union at 8 and 5, of size at
   least four. On two circles the weights and reserves remain separate.
   No assertion of an eight-slot union is used.
7. **Active/inactive pools.** Each dangerous fixed return T10->V10 or
   V10->T10 forces the coupled matching and therefore receives the common
   79 rule. The three other real returns remain inactive. The common
   exit support is chorded and fails every C5 pool test; C7 pool matching
   size differs. Root/matching identities exclude every other new-active
   receiving case. Therefore every positive-new-mass pool has no incoming
   repair. Inactive pool receivers retain their complete original H.
8. **Full old column and all-cover quantifiers.** Every changed old row
   is an ancestor of an actual new pool; it has four retained satellites
   and the exact m=3 or m=4 structure. Other original-qualified R21 rows
   stay in H unchanged. The proofs use local literal edges and actual
   even-circle inverse identities, not a special residual tour. Thus R49's
   complete original R25 support/selector theorem transfers with all
   actual covers and directions for each even q>=2. New proof claims only
   a different allocation on the same covered auxiliary domain, as stated.
9. **U9/V9 and C7.** U9/V9 still share one root-9 missing-5 resource; the
   smaller V9 coefficient bounds their combined increment by 7w_R/2.
   C7 m=4 rows/three-pair columns cannot meet m=3/two-pair C5 updates.
   Its old double-root-2 loss union and joint missing-start injection are
   invoked with unchanged hypotheses. Retained even circles remain part
   of each complete Phi, not private copies.

## Witness audit: all even N>=52

The core PATH and exact edge list give matching neighbors of the five Q
core vertices `10,1,2,3,4` as respectively
`{0,6,9},{0},empty,empty,{5,7,9}`. Their missing counts are `3,5,6,6,3`.
Thus r_Q=23. The placement has at least two ordinary vertices between
successive core vertices; every release has at least one ordinary cyclic
neighbor. For a matching pair, no attachment pattern can have both
required edges missing. The original R36 identity therefore has H_ab=0
and gives `D=4(3(N-1)-23)=12N-104` exactly.

Four retained pure C_Ns give `A=5N/[2(N-1)]`, beta=1/(10N), and the
original gate K=(6N-52)/(5N). Each satellite has r=29 because matched 0
supplies exactly one bridge; its positive-part K contribution and actual
I degree are both separately zero. These facts prove complete W=K for
the two named witness directions, not just a channel lower bound. N>=52
is exactly the derived original-K threshold.

Each of four actual V pools retains four pure circles plus one mixed
C_N. Removing an adjacent block from any pure circle creates an old Q
with only root 10 among core vertices and r=2. Its other four even circles
all have length N; the satellite channels vanish. Direct pattern count
gives `D=12N-20`, `K=W=(6N-10)/(5N)>=1` and normalized edge
`1/(12N-20)`. The N blocks, two old directions and four physical circles
give 8N distinct actual inverses. Consequently **each pool individually**
has complete H at least `4N/(6N-10)>1/2`. All other mixed-circle inverse
traffic is retained, not asserted zero.

This implies each V coefficient lies between `(N+5)/(4N)` and 1/2.
T coefficients equal one on each actual edge. The stated loss bounds in
(50.12) follow by summing four coefficients of each type. Reversing Q
has the same complete W and the same actual pool targets because I allows
both output orientations independently. Thus both old directions have
the same loss and each chosen actual exit receives their sum ell/2.
At that exit `ell/2<=3c<=3w_R<4w_R`. All unchanged inverses remain in H,
so the complete ledger supplies its column bound.

The witness note's explicit N=52 numbers are corroborating finite evidence,
not the proof of these all-N facts. This reviewer did not infer any
arbitrary-W equality from that control or any main-conjecture closure.

## Formalization and pending work boundary

§8 correctly treats new Lean/CI work as pending at the reviewed hash.
The algebraic interface separates proportional withdrawal, a full finite
row, heterogeneous coefficient caps, and the 3/2 corollary. Graph legality,
complete K/W, all-cover assembly and the unbounded family are not silently
assumed to be formalized. A future implementation still needs its own
exact-type/axiom/build verification; this review supplies no such result.

## Corrected-draft and corrected-control addendum

**Corrected manuscript SHA256, verified before the second review:**
`1973ff0719bac3e2c614b2564034c36b42488147b24e6210bce47c5febddcd7f`.

Its complete diff from the retained draft-1 bytes has been read. It
explicitly calls A a PATH with no edge04, corrects the actual core-4
matching neighbors to `{5,7,9}`, and records both the manuscript and
control-input defects as corrected failures rather than hiding them.
The all-N formulas and construction were not changed. The complete
construction audit above has been checked against those corrected bytes;
no remaining use of the nonexistent 04 was found.

The corrected local control SHA256 is
`bd222d932dbaba128c2fd2e3f41090d08dbc71f8b1d29d5438e4aa7a804743d3`.
It was frozen before the actual rerun, which returned **exit 0** with
empty stderr. The 36 type-pair result, all three degree-four sets and the
seven-edge common output support all passed. Its full scientific JSON
is byte-for-byte identical to the earlier local-predicate result; this
confirms that removing 04 does not affect the exact limited predicates
that were measured. It does not retroactively turn the earlier wrong
graph input into a correct one.

An additional direct AST extraction of the corrected script's edge list
was compared with the frozen R49 input JSON, without importing either
verifier. All **18** normalized core edges agree exactly. The comparison
and input/source/output hashes are in `corrected_input_binding.json`.
The earlier source and execution bytes remain available in `attempt1/`
and `attempt2/`; the earlier `REVIEW.md` is left unchanged and is
superseded on this input-fidelity point by the present explicit erratum.

**Final verdict for corrected manuscript hash 1973ff0…: APPROVED as an
analytical auxiliary construction and unbounded witness, with the
documented P2 notation conventions.** The two literal P0 findings are
resolved at these exact reviewed input/manuscript hashes. There is no
remaining P1 construction defect. This approval does not extend to a
future manuscript revision, new Lean implementation, finite verification
implementation, or remote CI result without its corresponding check.
The main Narayanan conjecture remains open.

During final evidence binding, root applied a spacing-only copy edit.
The resulting manuscript SHA256
`52171af97eb8c4e44f77fd962c9fe0e093f63c0914ebbcf69b16b36d6d985365`
was independently recomputed before reading its complete diff. Relative to
the corrected mathematical text above, changes insert spaces around prose
numbers and type/edge identifiers; the hypotheses, inequalities, graph,
quantifiers and evidence boundaries are unchanged. **Approval also applies
to this exact 52171af… revision.** It is the revision observed by
`corrected_input_binding.json` and is not being confused with the earlier
1973ff0… byte hash.

# Independent ROUND35 review: borrowed-pair missing-edge caps

Reviewer task: local inverse-slot cap and a simultaneous replacement certificate. This file is a review draft outside the repository; no existing research file, ref, issue, or PR was modified. The algebra below applies to arbitrary cycle length. The accompanying short bit-word check is only an audit of cyclic coincidences.

## 1. Fixed actual target and exact inverse slots

Fix one actual I target `t`, its singleton `v`, and one actual directed even cycle
\[
R=(r_0,r_1,\ldots,r_{q-1}),\qquad q\ge4\text{ even}.
\]
Indices are modulo `q`; rotations are identified, reversal is a different actual target. Let
\[
\epsilon_j=\mathbf1_{vr_j\in F},\qquad
a_j=\epsilon_{j-1}\epsilon_{j+2}.
\]
The borrowed block `b_j={r_j,r_{j+1}}` is structurally available exactly when `a_j=1`: removal of its two vertices leaves the inherited path whose ends are `r_{j+2},r_{j-1}`, and both must join `v`. It has exactly two old odd-cycle orientations. A structurally unavailable block has no inverse source, whether qualified or not. A structurally available block may still fail the original ROUND21 `K_k>=1` gate.

Writing
\[
\Phi_t=\sum_{C\in E_t}\frac{|C|}{2(|C|-1)},\qquad
w_R=\frac1{4(q-1)\Phi_t},
\]
each actual inverse edge through this `R` has baseline weight at most `w_R`. All `q` formal slots, with two orientation identities each, have envelope `2q w_R`. Summing this envelope over the actual even cycles gives exactly one. The envelope counts actual source identities, including their matching and retained directed cycles, without an extra odd-cycle or tour factor.

## 2. Local claims and their capacities

For `a_j=1`, make the following claims only when the indicated F-edge is absent:

* if `epsilon_j=0`, claim slot `j+1`; it is absent because `a_(j+1)=epsilon_j epsilon_(j+3)=0`;
* if `epsilon_(j+1)=0`, claim slot `j-1`; it is absent because `a_(j-1)=epsilon_(j-2) epsilon_(j+1)=0`.

An absent slot `k` can be claimed only by slots `k-1,k+1`, hence at most two structurally available claimants. Let `c_k` be this number; count all structural claimants, even ones later excluded by qualification. For each qualified inverse at slot `j`, and **for each of its two old odd-cycle orientations separately**, permit extra weight
\[
\delta_{j,t}
=w_R\sum_{k\text{ claimed by }j}\frac1{c_k}.
\tag{A}
\]
For one absent slot `k`, all claimants and both old orientations together consume at most
\[
c_k\cdot2\cdot\frac{w_R}{c_k}=2w_R.
\]
This is precisely that absent slot's unused envelope. Consequently every qualified baseline edge may be retained, every legal increment may be chosen independently within (A), and still
\[
\sum_{s:s\to t\text{ through }R}(w(s,t)+\Delta(s,t))
\le2q w_R.
\]
Summing over all actual cycles in `E_t` proves the full I-column load at most one. This protects unmodified baseline edges in all other even-cycle channels, whether or not their inverse rows happen to be qualified. It presupposes baseline weights at most the original ROUND21 cap; a different table with prior amplifications or additional non-I load must account for those explicitly.

### Double-end missing case

If `a_j=1` and `epsilon_j=epsilon_(j+1)=0`, the two claims are to distinct slots `j-1,j+1` because `q>=4`. Both claims are exclusive:

* the other potential claimant of `j+1` is `j+2`, but `a_(j+2)` contains `epsilon_(j+1)=0`;
* the other potential claimant of `j-1` is `j-2`, but `a_(j-2)` contains `epsilon_j=0`.

Thus both `c` values are one and **each old orientation may gain `2w_R` on this actual directed target edge**. The two old orientations together gain `4w_R`, paid by two absent slots of `2w_R` each. There is no duplication when `q=4`. For `q=6`, opposite three-edge arcs remain different slots because they have different borrowed internal blocks.

Sharing by `c_k` is necessary in the single-missing case. For `q=6` and root adjacency word `(1,1,0,1,1,0)`, absent slot `0` has two claimants, slots `1,5`. Giving each claimant each orientation a full `w_R` would spend `4w_R` from a `2w_R` resource. Correct splitting gives `w_R/2` per old orientation from that slot.

## 3. Exact global meaning; first general obligation

Fix the union `T_clear` of all actual columns to be cleared. For each old row `s`, count the total removed weight once,
\[
b_s=\sum_{t\in T_{\rm clear}}w(s,t),\qquad
\ell_s=(1-W_s+b_s)_+.
\]
Only increments to actual targets outside `T_clear` are eligible, and those alternative columns must have no additional unbudgeted non-I traffic (or a separately reserved allowance for it). If the cap (A) summed over such eligible edges is at least `ell_s` for every affected row, row-by-row allocation within those caps gives a simultaneous certificate. All columns are protected by the preceding proof; an old row shared by several zero-domino groups still has only one deficit `ell_s`.

A more flexible formulation uses resource nodes `(t,R,k)` for the **actual directed target**, chosen actual cycle and absent slot, with capacity `2w_R`. Join a deficient old row to a resource exactly when its actual inverse block is a legal claimant. A saturating allocation exists exactly when
\[
\sum_{s\in X}\ell_s
\le\sum_{z\in N(X)}2w_z
\quad\text{for every subset }X\text{ of deficient rows}.
\tag{B}
\]
Each allocation adds weight on the actual edge `s->t` specified by that claim. Resource nodes must be deduplicated across all pools. This is a genuine replacement network, not the ROUND32 deletion-only network. The local cap proof does **not** prove (B) universally. A row might have insufficient legal replacement weight outside the full cleared-column union, or several rows might share too little capacity.

## 4. Second simultaneous certificate for the ROUND35 K4 family

This complements the separately audited uniform `w/M` scheme; it does not require the `K<1` exclusion of unchanged K4 inverse channels.

Take `B>=4`, `M=2B-5>=3`, `N=2M+1`, the induced cycle `U=C_N`, `B` disjoint K4 blocks fully F-joined to U, no edges between distinct K4 blocks, and four induced C5s each having one bridge to a fixed U vertex. Fix the vertex order with U first. Include all six actual directed Hamilton C4 identities in every K4 and all directions of the retained C5s.

An old row incident to an original-pool target is intrinsically specified by:

* the unique triangle vertex `v` in U;
* its two triangle vertices `x,y` in one unique K4 block `i`;
* the pair `p=K4_i\{x,y}` in its matching;
* one of the two triangle directions, the `B-1` actual retained K4 tours, and the four actual retained C5 directions;
* the `M` alternating dominoes `P_v` of U-v.

This is one row identity, even though it enters four original-pool tour groups. With `w=1/(8B)`, its already specified counts are
\[
D=4M+8+12=8B,\qquad W=1,
\]
and
\[
r_T=2M-2,\quad A=2B/3,\quad
K=\frac{M+1-(2M-2)/3}{2B/3}
=\frac{M+5}{2B}=1.
\]
The C5 channels have no I moves because each has at most one F-edge to its entire matching support. The four original-pool outputs are exactly root `v`, borrowing `p`, two cross patterns, and two resulting directions; other roots or borrowed pairs cannot restore a target with singleton in U and every even cycle wholly in one K4. Remove these four edges, losing `4w` **once** from this old row.

### Deterministic alternative

The two U-neighbors of `v` lie in two distinct endpoint dominoes of `P_v`. There are `M-2>=1` internal dominoes avoiding both. Pick the lexicographically least such domino `q={c,d}`. Order `x<y`, `c<d`, and choose the cross pattern `xc,yd`; every required cross edge is present by the complete join. The alternative undirected mixed C4 is
\[
x-c-d-y-x.
\]
Keep both of its actual directions. Add `2w` to each of these two existing I edges. The total increase is `4w`, so the row returns exactly to one. Opposite old triangle directions intentionally choose the same two target columns; they are still two different source rows.

These alternative targets are outside **every** ROUND25 zero-domino pool: their remaining matching contains `p`, and `v` is F-adjacent to both endpoints of p. The recovered singleton-plus-matching support therefore contains a triangle, so it cannot be an induced odd cycle of length at least five. In particular, the alternative is outside the full union of the original pools being cleared.

### All protected columns and every tour

Fix one actual alternative target, not an orientation class. On its mixed cycle, `v` is adjacent to `x,y` and nonadjacent to `c,d`; hence only the block `{c,d}` is structurally available. Its two old odd-cycle orientations are exactly the two rows described above. The target's singleton, mixed support, remaining matching, and every retained actual directed cycle recover these identities uniquely. Thus precisely these two rows can be increased at this actual column, by `2w` each.

The mixed cycle's baseline contribution is `2w`. Each of the other `B-1` actual K4 cycles contributes at most `8w` of **unchanged baseline load**, allowing every formal inverse even if some fail qualification. Therefore the whole updated I-column load is at most
\[
2w+4w+8(B-1)w
=(8B-2)w
=1-\frac1{4B}<1.
\tag{C}
\]
Equivalently, the two adjacent absent mixed-cycle slots each pay `2w`, and the third absent slot leaves `2w` unused. No unmodified K4-channel baseline is discarded or silently set to zero. A different K4 block, a different U root, or a different retained tour assignment cannot produce the same modified target: all are recovered from the actual target. The reversed mixed tour is a second actual column and satisfies the same argument independently.

All other non-pool columns are unchanged. Original pool columns lose all their old I load, and their two zero-domino orientation rows may each send `1/N` to every root; total load there is `2/N<1`. One-odd/modern rows are excluded by the four retained odd cycles, the recorded triangle-split layer has no long even cycles, and connected F excludes the component-extension layer. The mixed alternatives admit no ROUND25 source, as proved above. Any additional, not-yet-defined operation with this target spectrum would require a new ledger.

Thus, after the full old-row and original-pool counts are incorporated into the main proof, (C) supplies a simultaneous all-tour replacement certificate for this unbounded graph family, preserving the entire original qualified I table. It uses legal I edges outside the cleared pools and raises their weights above their original caps. It is not a deletion-only flow and is not a proof of the arbitrary-graph Narayanan conjecture.

## 5. Mechanical audit and limitations

`borrow_cap_bit_audit.py` checks all root-neighborhood words for actual cycle lengths 4,6,8,10 (16,64,256,1024 words). It verifies absent-slot legality, at most two claimants, exclusive double gaps, exact rational slot charges and the `2q` per-cycle envelope. It also records the q=6 sharing counterexample. The algebraic proof above covers all even q; these finite local checks do not establish that universal claim by themselves and do not enumerate graph orders.

No Lean, Lake or CI was run. No repository files, refs, issues, comments or PR settings were changed by this review task. The first general missing assertion is the all-rows cut (B), or an equally explicit constructive allocation, outside this K4 family.

# Fresh verification of Narayanan Round 35

## Verdict and fixed artifact

**No P0 or P1 mathematical defect found in the Round 35 K4 replacement
certificate, local cap lemma, or capped-network cut formula.** The two
replacement schemes are supported by the analytic identities audited below
and by an independent actual-source/actual-target computation. This verdict
is confined to the manuscript's stated source union and does not certify the
general Narayanan inequality or the general feasibility of (35.22).

The manuscript was hashed before it was read. Its SHA256 was

`880f94064298a8f3e36108e4fc5873147aac85bfd311fd104a46ec81c9972255`.

The same hash was checked at the end of the independent program and again
after its completion. No changed manuscript hash was observed.

This was a **fresh-context, same-model agent verification**, not a human
review or a formal proof. The verifier began without the drafting/review
conversation. It did not
edit the manuscript, write a proposed repair, commit, push, or contact an
external service. The supplied review reports were not used as evidence of
correctness. ROUND21, ROUND22, ROUND25, ROUND27, ROUND29, ROUND31, and
ROUND32 were read to check definitions and the relevant inherited scope.

## Severity findings

- **P0: none found.** No tested or analytically audited assertion made an
  existing mathematical claim false.
- **P1: none found in the new mathematical certificate.** In particular,
  there is no observed extra qualified I ancestor in a replacement column,
  no observed duplicate payment for a shared old row, and no observed
  omitted unchanged I baseline contribution.
- **P2: scope limitations, already disclosed by the manuscript.** The
  finite programs validate local identity accounting; they do not prove
  arbitrary B by finite extrapolation. The all-B extension uses the
  analytic identities checked below. General replacement feasibility,
  arbitrary unqualified negative rows, k=3 shared traffic, general residual
  paths, and the main inequality remain open. No Lean/Lake/CI proof was
  run or inferred.

An initial evidence-assembly observation (the linked audit README had not
yet been written) was reported to the coordinating agent and resolved
before this report was finalized. It is not a remaining finding.

## Analytic verification

### Graph and actual zero-domino sources

The vertex count is `(4B-9)+4B+20=8B+11`. The satellite attachments are
bridges, so a simple cycle visiting a satellite cannot also visit the core.
An induced cycle of length at least five in the core cannot contain a K4
vertex: complete adjacency from that vertex to U permits at most two U
vertices, and each of the zero-, one-, and two-U cases then contradicts an
induced cycle of length at least five. Consequently the only eligible
induced odd supports are U and the four satellites. An odd number at least
five of such supports must be all five. Removing them leaves disjoint K4s;
with neither triangle nor 2-cycle source components, each K4 must carry an
actual directed Hamilton 4-cycle. There are six tours, with rotations
identified and reversal distinct.

Thus the manuscript's classification of all ROUND25 sources of this
particular graph is justified. Canonical selection of U follows from the
fixed vertex order. Actual retained cycles and the recovered U support
distinguish groups, including all spectator orientations.

### Original rows and collision pools

For an inverse row of (35.4), the matching size is M+1, and its triangle
normalization is 2B/3. The source has `4M+8+12=8B` actual outputs. Distinct
roots give distinct singleton targets, distinct borrowed pairs give
distinct remaining matchings, and the two cross patterns and directed
cycle orientations produce distinct actual tours. Each satellite has at
most one edge to the matching support, so its I degree is zero and its
qualification term is zero. The triangle has missing cross-edge count
2M-2. Therefore K=1 and W=(8B)/(8B)=1 under the original qualification gate.

The exact collision test admits the four outputs obtained by releasing v
and borrowing p. Releasing v and borrowing a U pair leaves p and at least
one U neighbor in the recovered support, giving induced degree at least
three. Releasing either K4 triangle vertex leaves at least 2M-2>=4 U
neighbors in the recovered support. These tests exclude collisions with
every ROUND25 group, not just a chosen tour. The row collision mass is
4w>0 with zero surplus, so the universal ROUND27 row condition fails.

Every original-pool column has 8B distinct qualified inverse identities,
giving original load one. Every such identity is an affected row. The
ROUND32 deletion-only singleton cut therefore has demand two and available
row surplus zero. One old row belongs to four possible actual K4 pool
tours; it is a single source identity and has one four-edge deletion.

### Both replacement schemes and the full baseline

The spread scheme adds w/M to 4M legal outputs, precisely replacing 4w.
For a fixed increased target, every inverse consuming an unchanged K4
has missing-edge count `4+2(M-1)-d'`, where d' is one for an endpoint pair
and two for an interior pair. Its qualification is
`(M+1+d')/(2B) <= 1-1/B < 1`.

For the mixed C4, its four actual adjacent borrowed blocks exhaust the
inverse options. Borrowing q gives exactly the two original triangle
orientations. Borrowing ab is impossible because q contains at most one
neighbor of v. A cross block can work only at an endpoint pair and then
gives qualification `max(0,7-M)/(2B) < 1`. Its missing-edge count is
4M-4. Satellite contributions remain zero in every such inverse.

Accordingly an increased target has exactly two admitted I ancestors.
Its complete old baseline is 2w, and its complete spread load is
`2w(1+1/M)=(M+1)/(4BM)`. This counts all actual retained even cycles;
unqualified structural identities are not silently admitted using actual
row mass instead of K.

The concentrated scheme has M-2>=1 interior choices. Its two selected
directed outputs each receive 2w per originating row. A fixed actual
mixed column has only the two possible original triangle directions as
qualified ancestors, so all increments together are at most 4w, on top
of baseline 2w. The complete load is at most 6w. Independently, retaining
all eight structural inverse slots from each other K4 gives
`6w+8(B-1)w=1-1/(4B)`, so the conservative proof also protects every old
baseline slot.

Both constructions use actual target-local identities. All original pool
columns are cleared, and uniform zero-domino rows then contribute 2/N per
column. A different spectator tour changes an actual retained cycle but
not the degree or qualification formulas. A different satellite direction
likewise changes only the visible retained directed identity. These facts
justify simultaneous treatment of all actual groups without Cartesian
enumeration. All unmodified I columns retain their original bound.

The ROUND22 split relation admits only E-empty sources, so a formal split
inverse retaining the B long even cycles is not admitted traffic. The
nonempty-path extension has at least two output path vertices. The
one-odd and modern families have at most two retained odd cycles, and F
is connected. These spectrum checks agree with the referenced definitions.

### Missing-block cap and C4/C6

For a usable block j, a missing endpoint at j makes block j+1 unusable;
a missing endpoint at j+1 makes block j-1 unusable. Each unusable block k
can be claimed only by k-1 and k+1. Dividing its 2w_R resource by the
number of structural claimants and then by the two old orientations
gives exactly w_R/c_k per claimant orientation. Qualification exclusions
can only reduce the resulting load.

When both endpoints are missing, the two claimed blocks are distinct for
all q>=4. Their alternative claimants j+2 and j-2 are unusable. On C4
these two alternative claimants refer to the same opposite block; that
does not identify the two resources. Each old orientation may therefore
receive 2w_R, with both orientations receiving 4w_R in total. Baseline
and increments stay inside the 2q w_R envelope. Summing over actual
retained cycles gives one, using the common Phi(E_t) normalization.

On C6 with adjacency word 110110, the absent block 0 has claimants 1
and 5. An unshared full-w_R increment to both directions of both
claimants would use 4w_R from a 2w_R resource. The manuscript's division
by c_k correctly avoids this failure.

### Cut (35.22)

In the finite bipartite network with source-to-row capacities delta_s,
row-to-target capacities c_st, and target-to-sink capacities r_t, fix the
source-side old-row set Y. The source-to-row cut contribution is
`sum_{s not in Y} delta_s`. For each target independently, putting it
on the source side costs r_t; putting it on the sink side costs
`sum_{s in Y} c_st`. The minimum cut for this fixed Y is therefore

`sum_{s not in Y} delta_s + sum_t min(r_t, sum_{s in Y} c_st)`.

Requiring every such cut to be at least the total demand gives exactly
(35.22), with no missing row subsets. This proves the stated necessity
and sufficiency. It does not prove that the resulting inequalities hold
for arbitrary replacement problems.

### Historical arithmetic

The restored induced-C4 calculation gives D=4(m-1)+8+6=4m+10,
r=(2m-4)+2=2m-2, K=1, W=1+1/(4b), and collision mass 2w=1/(4b).
Its equality B_s=W-1 makes the displayed all-group cut reduce to N|X|.
The 45-C4 calculation gives D=390, r=188, K=97/90, W=13/12, and the
2/189 scaling fits each shared old row. ROUND29's exceptional and
ordinary inverse qualifications are respectively 3/2 and 1, and the
two double-missing cross patterns support W>=3/2 at the ordinary roots.
These algebraic checks support the comparison statements in section 10;
they do not constitute an independent re-audit of issue histories.

## Executed evidence

### Supplied public scripts

Both scripts were executed directly with Python and exited 0. Their exact
stdout logs were preserved, not replaced by a generic PASS label.

`check_k4_local.py` reported B=4, M=3, n=43, 336 old rows, degree 32,
K=W=1, six tours per K4, 168 pool-column checks, 32 qualified inverses
per pool, and 2,016 distinct mixed columns. Mixed formal inverse counts
were two or four, but only two were qualified. Their complete baseline
was 1/16 and final spread load 1/12. Unchanged-K4 inverse K values were
5/8 and 3/4; extra mixed inverse K was 1/2.

`borrow_cap_bit_audit.py` checked all 16, 64, 256, and 1,024 binary
adjacency words for q=4,6,8,10. Its maximum total normalized loads were
8,12,16,20, matching the respective 2q envelopes. It explicitly reported
the two-claimant C6 counterexample to an unshared cap.

### Fresh independent program

`round35_fresh_verifier.py` imports no repository module. It constructs
the graph and exact rational weights, records directed cycles modulo
rotation, regenerates actual forward and inverse identities, computes
the original complete K gate, and tests the full induced-cycle,
alternating-matching, and canonical-selection collision predicate.

The program accepts `--repo /path/to/open-math-research` and otherwise
uses the current working directory as the repository root. It has no
fixed scratch-path dependency, so it can be copied into the audit package
and run from the repository root.

At B=4 it starts from every U root, every active K4, every borrowed K4
pair, and both old triangle directions, with fixed spectators: 336
distinct initial rows. Their outputs comprise 3,507 distinct actual
columns. Each tested column is reconstructed through every actual even
cycle, and every qualified inverse's original baseline is charged before
the actual deletion/increase rule is aggregated. This reconstructs 3,696
distinct affected old-row identities, including rows absent from the
initial seed list. Each affected row's four shared-pool deletion is
computed once from its actual identity.

| Column class | Distinct columns | Complete spread load | Complete concentrated load |
|---|---:|---|---|
| Original pools | 147 | 2/7 after adding new rows | 2/7 after adding new rows |
| Mixed replacements | 2,016 | 1/12 | 1/16 or 3/16 |
| Unchanged outputs | 1,344 | 1/8 or 1/4 | 1/8 or 1/4 |

Pool columns have 32 qualified inverses, mixed columns have two, and
unchanged tested columns have four or eight. Both replacement row totals
are exactly one. The 147 distinct pool columns differ from the public
script's 168 pool checks because the public loop repeats the common
reference spectator assignment.

The program also checks 32 single-coordinate spectator contexts: all six
actual tours of each K4 when retained as a spectator, and both actual
directions of each satellite. These add 384 local row checks, with
repetitions. It does not enumerate the 6^B or 6^B 2^4 Cartesian product.
The extension from these local checks to arbitrary combinations relies
on the analytic spectator-independence argument, not on this finite test.

It independently checks all bit words for q=4,6,8,10 and performs direct
cut minimization for all 256 binary-capacity two-row/two-target networks:
1,024 choices of old-row subset, each compared with all four target-side
assignments. These are local diagnostic checks; the general cut formula
is established by the analytic minimization above.

## Artifact paths and SHA256

All artifacts below are in `/workspace/scratch/e98c3f1b2b18/`.

| Artifact | SHA256 |
|---|---|
| `round35_fresh_verifier.py` | `d52b76e1e346b387b652df1aa8db48c896585ea17f287c82e182c3d350ffc91e` |
| `round35_fresh_verifier.log` | `ccbf4f1ae14d745d7e4fdd45833cf1fbb8f0f8d01daf225aa580f622686f3018` |
| `round35_fresh_public_k4.log` | `e6bc4ea857e771787989ee70f4290ffcf177d9d5b75dfcf801df806b10aa371b` |
| `round35_fresh_public_caps.log` | `b24e418b082130c9d98717d9a249b63b2c69c79b0415e3b4641f382327ef6241` |

The executed supplied script hashes were:

- `check_k4_local.py`: `3b0bf404acc38ecb300d7727840e64e19e5997dd1a30a69a0c25faef0c0e4f8b`.
- `borrow_cap_bit_audit.py`: `46bb41f0a126ebf6a8bd23f0837b5bc25c3e6a709dd78b39a62696a9ae92e237`.

The report's own hash is returned separately so it is not self-referential.

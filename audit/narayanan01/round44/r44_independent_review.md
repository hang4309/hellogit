# Independent ROUND44 review

Reviewed input: research/NARAYANAN_01_ROUND44.md, SHA-256
b9da15a2029beab758242e76ac6636adda43f7a8aef988a5974e5fb85c607f51.

The earlier checkpoint input was separately hash-checked at
364264433be7c5f5557d8de9d17f0cfdc4f8e8c5ed71631442ed1bcc4a273c9b.

## Verdict

APPROVE the mathematical statements and proofs in sections 1–8, with their
stated scope: the R21/R25 auxiliary union on the specified three-support
carrier. No P0 or P1 mathematical finding. No permanent-inequality completion,
arbitrary-overlap result, or Lean verification of the full graph theorem is
inferred. Section 9 is a pending execution/continuation record and was not
treated as a completed computational claim.

I read R21's actual I operation, K qualification, raw weights and inverse-slot
identities; R25's source-cover and selector definitions; and R43's original
double-support argument before reading the new proof. I did not read or
import the other agents' author code/results. The control implementation
below starts from the graph edge set and the original operations.

## Analytic checks

1. The core's induced odd supports of length at least five are exactly the
   three C7s. They intersect on the five-vertex path, so an R25 source uses
   exactly one and all four satellites. The residual core is a clique joined
   to two separate branch edges, not a clique.
2. For m=4, distinct formal signatures have the same root. Different roots
   would make the union of matching endpoints have odd cardinality seven.
   Shared-root compatibility forces the two branch pairs and an internal
   matching of A-v, hence v=0,2,4. Three signatures require five pairs.
3. A formal double row with a weak cyclic neighbor has zero pool edges,
   even when originally qualified. With two ordinary neighbors it has eight
   distinct pool edges. A live single weak row has an ordinary p endpoint.
4. For (43.28), the full degree is 16L-80, K=(8L-52)/(L+1), and
   W=(8L-40)/(L+1), not K. C releases a chain leaf and has four actual exits.
5. A/B/C are exhaustive for live rows. A has equal pool/exit counts 4 or 8.
   B has four exits and two or four pool edges. C with mixed p has exactly
   two pool edges and two exits: the weak neighbor sees only the ordinary
   p endpoint, while the leaf's other old neighbor is ordinary. No four-exit
   assertion is imported into this mixed case.
6. At one actual target/circle, A is bounded by one missing D pair per
   possible support (three at a common root, one at a branch root). B has
   one common endpoint and at most two other supports. C has a uniquely
   identified D and the retained actual v-x edge, fixing its block after x
   away from v. These give six/eight total actual directions, after identity
   deduplication, not counts of all qualified incoming rows.
7. Every incremented actual circle has a root-word zero, which excludes the
   two distinct block starts j+1 and j-2, and therefore four direction slots.
   Summing complete normalized incoming traffic over every actual circle
   gives exactly S0+SK+SW=1-H. The untouched ancestors and each one's complete
   W stay in this ledger.
8. Each actual old row loses one combined ell_s and gains it once on its
   a_s exits. Since a_s>=d_s, each increment is at most h beta/W<=h w_R.
   Eight directions cost at most 16w_R/7 and fit the same circle's four
   absent slots, leaving at least 12w_R/7. Actual R25 groups are deduplicated
   and their pool columns are disjoint by exact reconstruction.
9. The separate j -> j+1 lemma is valid on the stated cyclic word: the image
   block's left outside endpoint is the original zero j. Translation is
   injective, so the two absent directions at each image block are spent
   once. The text correctly avoids claiming that this isolated lemma alone
   settles arbitrary overlapping supports.

## Independent executed controls

r44_independent_review_controls.py was actually executed with the exact input
hash above. Its source SHA-256 is
f0067a38c3e307500bba221ab83f28deeee515f562c86b1b00833bbd5b377b6c.

Exit code: 0. Stderr: empty. Exact argv, UTC start/end times and hashes are in
r44_independent_review_execution.json; unmodified raw stdout is
r44_independent_review_stdout.json; raw stderr is
r44_independent_review_stderr.txt.

The script constructs actual full-cover rows, including every satellite,
and canonicalizes directed cycles by rotation without identifying reversal.
It reconstructs every inverse slot of each named repair column and computes
original K and complete W before filtering qualification.

| Named interface | K | Complete W | Pool/exit count |
| --- | ---: | ---: | ---: |
| Qualified formal double with a weak root neighbor | 2 | 5/2 | 0/0 |
| Live formal double | 2 | 21/8 | 8/8 |
| Mixed-p weak C row | 1 | 17/8 | 2/2 |
| (43.28), L=9 | 2 | 16/5 | 4/4 |
| Weak B row with a retained actual C4 | 24/13 | 24/13 | 2/4 |
| C row with a retained actual C4, L=15 | 17/9 | 20/9 | 4/4 |

Across these named interfaces: 22 actual repair columns, 244 qualified
inverse directions in their complete ledgers, and 296 complete row profiles
were computed. The retained-C4 controls include genuinely qualified,
unchanged incoming traffic in a second actual circle. Reversal controls
confirm that old opposite directions are distinct rows with the same recipe.

These are fixed interface checks, not a graph-order sweep or the proof of
the all-q/all-cover theorem. The largest selected count observed in one
circle is two, so the executed controls do not attain the analytic
six/eight bound. All actual withdrawal increments here are zero; these
controls do not establish a positive-overload witness. Any later positive
witness needs its own stated input and actual execution.

## Evidence and protected content

At the checkpoint review, git diff against the R43 head showed no changes
to existing audit/narayanan01 evidence, Main.lean or Narayanan01.lean.
The later lake-manifest working change from environment preparation was
reported separately; no approval of an unrelated dependency change was
implied by the mathematical verdict. No repository file, issue or external
message was edited by this reviewer. Lean/CI execution was not performed
by this reviewer and is not certified here.


# Fresh independent verification: paired interface and the r=2 through 5 region theorem

## Verdict and ownership

**No P0 or P1 defect found on the reviewed interface source-union theorem.**
No new P2 mathematical defect was identified. The finite execution reproduces
the stated genuine two-channel replacement, including every unchanged
qualified competitor, and the analytic argument covers arbitrary actual
mixed even covers for every even q>=28 and 2<=r<=5.

This is a fresh verifier review, with no prior conversational research
history. The verifier wrote and executed its own actual-F program before
reading or importing any author's program. No author program was read or
imported at any point. The verifier did not draft or alter either theorem,
did not edit author/main files, and used only files whose names start with
`FRESH_INTERFACE_` for its output. No git, remote, issue, Lean, Lake or CI
operation was performed by this verifier.

The global-port theorem in main sections 3–5 belongs to a different fresh
reviewer and is not certified here. The main arbitrary-n permanent versus
directed-Hamilton-vertex-ordering inequality remains open. These results
concern the stated R21/R25 auxiliary source union, not every negative source.

## 1. Hash gates and reviewed statements

Both author handoffs were SHA-256 verified **before their contents were
read**. The canonical definition files supplied afterward were likewise
verified before read. The main integration was read only after the
independent actual-F execution completed, and its supplied hash was
verified before read.

| Input | Verified SHA-256 |
| --- | --- |
| `INTERFACE_REVIEW.md` | `6ddad3e5b59cf75f46d109c78a91b3cf2135f9c583225aeb3ee7442e418b73e3` |
| `INTERFACE_REGION_EXTENSION.md` | `2f714e3b272ac4fe8f79b2f9fce70bb6f54d20aa420b74bdfb71209ca9505647` |
| `research/NARAYANAN_01_ROUND21.md` | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| `research/NARAYANAN_01_ROUND25.md` | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
| `research/NARAYANAN_01_ROUND36.md` | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| `research/NARAYANAN_01_ROUND39.md` | `3efe0b177df997dec6a586fbeeb52b00d830e922a98775a6b51729697d1aaf04` |
| Main integration, first supplied version | `2c79cbd740f776c4cd64503974ee75306567184051f637c81f4310f406dbf5f5` |
| Main integration, quantifier-corrected version | `9bd3cfe2cfc6036261826a540fc943d170219c0f7cd608cf699646cf384d1f93` |
| Main integration, final evidence-qualified version | `827c4b43dcb01abb617156dca1a8a3f94e097613284bf73f04974a1180bfe664` |

The first two hash commands were:

```text
sha256sum audit/narayanan01/round40/INTERFACE_REVIEW.md audit/narayanan01/round40/INTERFACE_REGION_EXTENSION.md
sha256sum research/NARAYANAN_01_ROUND21.md research/NARAYANAN_01_ROUND25.md research/NARAYANAN_01_ROUND36.md research/NARAYANAN_01_ROUND39.md
```

Both returned exit code 0 and exactly the six corresponding hashes above.
The independent executable also rechecks those six immutable input hashes.

## 2. Independent executable method

`FRESH_INTERFACE_check.py` constructs the entire named q=28 graph from its
edge rules. It has 223 vertices and 4,115 undirected edges; 108 edges are
added by the two interface pairs. The graph is represented by actual
adjacency sets, not a root-word or degree-formula oracle.

Actual directed long cycles are identified only under cyclic rotation.
Reversals remain distinct. Families of cycles and matchings are canonicalized
without adding artificial cycle labels. An actual target identity includes
the singleton root, all retained directed odd/even cycles, and its matching.

For every examined old row, the program computes original R21 qualification
from every odd channel, using missing F cross incidences:

\[
K(s)=\sum_i\frac{(m-r_i/L_i)_+}
 {\Phi(E_s)+(L_i+1)/(2L_i)}.
\]

It independently enumerates every actual legal I output over all roots,
matching pairs, both cross patterns and both output directions. The complete
row normalization is the weighted sum of those **actual deduplicated
outputs**, channel by channel. The program never substitutes the author's
missing-edge degree identity for this enumeration. It verifies W>=K and
computes each qualifying incoming edge as w/W.

Each target inverse inventory examines every actual even cycle, every
adjacent pair in that cycle, and both reconstructed old directions. It
checks actual closing edges and confirms the claimed target can be produced
by the reconstructed source. Qualification is decided by original K>=1,
not by W>=1 or structural reversibility. All four satellite channels are
computed and checked to have both zero positive-part K and zero actual degree.

Pool exclusion is tested against original R25 recovery: the singleton plus
matching endpoints must induce a connected odd cycle, and its sorted support
must precede every retained odd support. It is not a test against one frozen
pool, a fixed cap, or a particular directed tour.

In total, **2,518 distinct actual old rows** receive this full profile in
one fixed graph. This does not enumerate graph orders, all graph members,
or all possible covers of this graph.

### Actual execution and preservation

The executed command was:

```text
python3 audit/narayanan01/round40/FRESH_INTERFACE_run.py
```

The runner records its exact child interpreter/argv, working directory,
start/end UTC times, raw stdout, raw stderr, source snapshot and child exit
code in `FRESH_INTERFACE_EXECUTION_1.json`. Its child command executes
`audit/narayanan01/round40/FRESH_INTERFACE_check.py`. There was one attempt,
**exit code 0**, and empty stderr. The script did not require a correction
after an executed failure.

| Executed evidence | SHA-256 |
| --- | --- |
| Independent program and frozen run-1 source snapshot | `4554b3643bfc3aed3d210d4f6765431799248a9b9349bc568e15e99715ff7fed` |
| Execution wrapper | `d882cfdb7dc0625222257675b24fff4f6e6dacf65f6519b118b9e0e1af2c8843` |
| Exact run-1 execution record | `ebc2ca8f09b8b8ef1b6e6438749c9aa85d3fe4c0a0ca0c5f77c78e31a690769a` |
| Full numerical/inverse inventory | `f8cd51e0727dec588070784694e2aa066d486d7334208f34864993cc088bb7a9` |

The execution stdout prints observed counts and exact fractions, rather
than only a success marker. The full result retains each inverse cycle,
borrowed pair, source direction, r vector, full degree vector, K, W and flow.

## 3. Named actual q=28 findings

### Pure pool and the obstructed row

For the named pool rooted at 0, the full actual inventory contains 368
usable old directions, all original-qualified. Its complete normalized
load is

\[
H=\frac{246836864497}{266393782200}.
\]

Consequently the seven-root group residual is

\[
7(1-H)=\frac{19556917703}{38056254600}<\frac78<2.
\]

The selected actual old row has
C=(0,10,11,...,34,7), matching D_0 plus (8,9), and the named remaining
directed pure tours. Direct enumeration gives

\[
r_C=10,\quad D_C=392,\quad K=W=1.
\]

All of its legal outputs at root 0 are exactly four actual pool columns.
There is no same-root outside output. Its least good ordinary root is 11;
borrowing (1,2) gives four distinct legal targets, all outside every
original-selector R25 pool. Reversal is a second old row, with the same
four chosen replacement columns.

### Complete two-channel replacement inventory

The audited replacement has root 11, matching ((3,4),(5,6),(8,9)), and
mixed directed cycle (0,10,1,2,12,...,34,7). Its retained B1 cycle is
(36,38,39,37,35,40,...,62), with rotation identified.

| Actual channel | Usable old directions | Original-qualified directions | Complete normalized baseline |
| --- | ---: | ---: | ---: |
| Mixed C28 | 56 | 4 | 1/98 |
| Retained B1 C28 | 2 | 2 | 1/204 |
| Each of the five other C28s | 0 | 0 | 0 |

The mixed-cycle root word is all ones. Exactly two of its qualified
directions are the modified ancestors borrowing (1,2); each has r=10,
D=392, K=W=1 and flow 1/392. Two other mixed-cycle ancestors borrow
(0,7), have the same r/D/K/W/flow, and remain unchanged. These two
unchanged directions are explicitly present in the complete baseline.

In B1 the sole usable adjacent block is (38,39). Both old directions
qualify. One actual old cycle is (11,37,35,40,...,62,36). Direct
enumeration gives r=6, D=408, K=W=51/49 and flow 1/408 for each
direction. Both are unchanged competitors, not restoration claimants.

Thus the complete column contains **six qualified incoming directions:
two increased and four unchanged**. Its baseline is

\[
H_{\mathrm{outside}}=\frac1{98}+\frac1{204}=\frac{151}{9996}.
\]

For each increased direction, the executable enumerates all of that row's
pool outputs, computes the complete H and minimal withdrawal there,
combines its row loss once, and divides it over its four actual exits.
It does not assign a separate allowance to each originating group.
The total increase and final full column load are

\[
\Delta=\frac{56555591497}{48380025441412},\qquad
H_{\mathrm{outside}}+\Delta
=\frac{20078350852697}{1233690648756006}<\frac{72}{161}.
\]

### Mixed-cover and zero-qualified controls

The independent program constructs two explicit, genuine mixed covers
without reading the author's tour-construction code. One has a single
mixed C56 and five other C28s; the other has mixed C4 and C52 plus five
C28s. The exact cycles are retained in the result JSON.

The first has **270** original-qualified actual inverse directions, and
the second has **20**. Every qualified direction independently passes:
complete original K/W calculation; the r_C>=4+5d and r_C<L inequalities;
existence of the ordinary-three-run root; four distinct actual legal exits;
original-selector exclusion of every exit; and at most four actual pool
outputs for the old row. Both actual old directions are retained.

A further split control on the same graph has e=8, Phi>4 and 368 usable
inverse directions, but **zero original-qualified load**. This tests the
difference between an actual reversible source and an eligible source.

## 4. Analytic review of every paired cover and the r=2 through 5 extension

### Induced supports and exact source domain

The joined region is the join of its interface clique with disjoint
within-block cliques. Any cycle that traverses more than one such clique
through the separator has a chord; the region is chordal. A marked vertex's
neighbors consist of its own other block vertices, the other interfaces
in the region, and its unique U neighbor. These form a clique, so a mark
cannot lie on an induced cycle of length at least four.

After deleting marks, each remaining block vertex sees every U vertex.
No-U cycles lie in a chordal core component. One-U cycles of length at
least four have a chord from U. With exactly two U vertices each block
vertex must have both as its cycle neighbors, permitting at most four
vertices. Three or more U vertices give a chord at every block vertex.
Satellite bridges belong to no cycle. The only eligible odd induced
supports are therefore U and the four C5 satellites.

Every R25 source uses all five supports, its original selector is U, and
its remaining even cover can be **any actual even cover** in the core
components. This reasoning includes interblock mixed cycles. It does not
replace them by seven independent Hamilton tours. The graph is connected,
and the original old-source/new-source signatures remain distinct.

### Original qualification, full normalization and four exits

At a pool inverse only the operated old cycle can have positive K or
actual degree. Satellites have at most one matching F edge, whereas a
legal operation needs two distinct cross incidences. Thus the claimed
one-channel K and complete W=D_C w_C formulas apply. An e>=8 target has
Phi>4; its sole numerator is at most four, so it has no qualified incoming
row. The all-cover theorem only needs withdrawals at e<=7.

For r=2 there are at least six even cycles, hence Phi>3. The root's
four missing matching incidences and the retained marks' at least five
each occur on different old vertices. Therefore r_C>=4+5d. Qualification
gives L>r_C. Without three consecutive ordinary vertices the d+1
exceptional positions would force L<=3(d+1), contradicting
L>4+5d>3(d+1). The two ordinary neighbors of the chosen root are
U-complete, giving two patterns and two directions on any D_v pair.

For r=3,4,5 the extension correctly does not reuse Phi>3. Its four-case
recipe is valid even for a short C:

1. An ordinary root with two ordinary neighbors gives four exits from
   one D_v pair.
2. A mark not adjacent to the unique U vertex v has two ordinary neighbors,
   since marks are pairwise nonadjacent. The same four-exit construction
   works even though the released root itself is not U-complete.
3. A mark adjacent to v has an ordinary other neighbor. The two U-neighbors
   of v belong to different consecutive pairs of D_v; each allows one
   stitch pattern and two output directions. The pair choices give
   different residual matchings, so all four columns are distinct.
4. If C has no mark, a block neighbor of v has an ordinary other neighbor,
   including when C is a triangle. The preceding two-pair argument applies.

These cases are exhaustive. Every released root is outside U, which
excludes its target from **every** R25 pool by the exact selector proof.
No matching-degree assumption is needed for the mark-root cases.

An old row incident to a pool has exactly one U vertex in its operated
cycle and exactly one non-U matching pair. Any pool output must release
that vertex and borrow that pair. Therefore its total number of actual
pool columns is at most four, irrespective of how many tour groups
contain those outputs. The two source directions remain distinct.

### One actual-column budget and simultaneous flow

A replacement's released root lies in one core component J. Every other
component retains an even cycle with no root neighbor. Hence those channels
have no usable inverse. With c=8-r components and e<=7, at most r actual
even cycles can have any usable inverse.

For each such actual cycle R, at most 2|R| source directions enter, their
complete normalized baseline is at most B_R=2|R|w_R, and a per-edge
increment cap h w_R totals at most h B_R. All possible competing rows and
all simultaneous restorations are inside this one inventory. No row gets
its own copy of a cycle budget.

Each even-cycle Phi term is in (1/2,2/3]. There are at least 7-r rigorously
inactive cycles. Consequently the active-budget fraction is at most
4r/(21+r), giving the full baseline-plus-increase bounds

| r | Bound |
| ---: | ---: |
| 2 | 72/161 |
| 3 | 9/14 |
| 4 | 144/175 |
| 5 | 90/91 |

These strict subunit bounds hold without omitting an occupied second
channel, without requiring a missing block in the mixed channel, and
without spending an unnormalized W-1 again.

The minimal withdrawal rate satisfies 0<=lambda_t<=h because H_t<=1.
Combining an incident row's at-most-four pool losses gives at most
4h w_C/W_s. Its four-exit restoration therefore puts at most h w_C on
each selected actual edge, since W_s>=1. At that target w_C=w_R,
so the shared column estimate applies to every claimant jointly.
Old rows remain one; each pool ends at min(H_t+h,1); and both actual
new source directions each send 1/7 at the seven roots. Unaffected old
rows remain unchanged. This proves the stated all-group fractional table.

### Analytic five-occupied-channel construction

The proposed r=5 witness is analytically valid. Retain p as the two B0
interfaces, and use the ordinary B0 repair root. In each other joined
block, a tour with its two interfaces separated by the two borrowed
ordinary vertices gives a legal inverse through that adjacent pair.
The root misses only those two borrowed ordinary vertices. A retained
mark misses at most the four U matching endpoints; every other relevant
matching incidence is present. Thus r_C<=6 and

\[
K\ge\frac{8q-20}{7q}>1\quad(q\ge28).
\]

Both actual old directions have positive normalized flow. Together with
the mixed channel there are r positive channels. **No r=5 graph was
executed by this verifier**; this conclusion is from the actual edge
construction and the displayed original-K bound. The scalar r=2,...,6
fractions were checked exactly, which is not a graph execution.

## 5. Final main integration gate and severity disposition

Main sections 6–7 faithfully integrate the paired proof and the full
r=2 through 5 theorem. The all-mixed-cover scope is retained explicitly,
and section 7's numbers match independent execution. Interface-related
scope in sections 1 and 8–10 keeps the distinct graph families separate,
does not assert all-group insertion for the global-port graph, and leaves
the original permanent inequality open.

After the first integration read, the primary agent supplied a corrected
main hash following the other fresh reviewer's quantifier finding. This
verifier checked the new hash before read and verified the **exact** change
by reversing the two reported textual replacements and reproducing the
previously reviewed full-file SHA-256. The only replacements restrict
the four-output loss discussion to pool-incident rows and explicitly
leave other old rows unchanged, in sections 5 and 6.3. This verifier does
not claim to have discovered the other reviewer's finding or to grade
section 5's global-port proof.

The gate is saved in `FRESH_INTERFACE_INTEGRATION_GATE.json`, SHA-256
`de10fd52a04d24df0da45261637bb8d28535d5e07665fe5bad50bfe3c4de7eb6`.

One subsequent evidence-only change was also hash-gated before read.
The final main SHA-256 is
`827c4b43dcb01abb617156dca1a8a3f94e097613284bf73f04974a1180bfe664`.
Reversing its one reported replacement exactly reproduces the
`9bd3cfe2...` full-file hash above. The replacement clarifies that the
separate global-port fresh diagnostic has the same counts and weights
on a different recorded permitted tour, rather than asserting identical
actual target identities. No interface mathematical or evidence text
changed. `FRESH_INTERFACE_FINAL_GATE.json` records that exact final gate;
the earlier gate remains preserved. No graph tests were repeated for
this editorial change, and the global-port diagnostic is not regraded here.

- **P0:** none found in the reviewed interface claims.
- **P1:** none found in the reviewed interface claims.
- **P2:** no new mathematical defect found. The externally reported main
  quantifier correction was verified as the exact two stated replacements.
- **Retained limitations:** finite evidence is one q=28 two-block graph;
  r=3,4,5 and all-q/all-tour claims use the analytic proof; r=6's 8/7
  is failure of this coarse bound, not an actual deficient column or Hall
  cut; the main inequality and remaining source classes are open.

This review certifies the stated reasoning and recorded finite execution
on those scopes. It claims neither a complete graph-order search nor a
formalized theorem. The companion `FRESH_INTERFACE_SHA256SUMS.txt`
records the final verifier artifacts.

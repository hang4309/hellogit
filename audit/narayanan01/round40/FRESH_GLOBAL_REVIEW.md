# ROUND40 fresh independent review: global ports and ten actual donor slots

## Verdict and exact scope

**APPROVE the reviewed global-port theorem and the applicable slot-capacity
argument. No P0 or P1 defect found.** This verdict is for the immutable hashes
below, for every even q >= 28, and for the source union consisting of:

1. ALL original-K-qualified ROUND21 rows on the global-port graph, with each
   complete I row normalized once; and
2. ALL ROUND25 groups having one actual directed Hamilton C_q tour on EACH
   of the seven fixed block supports, all satellite directions, and both
   actual U directions.

Mixed-block and split ROUND25 even covers are **not inserted** by this theorem.
Their possible old ROUND21 competitors at examined replacement columns are
included through the complete actual inverse inventory. The verdict does
not extend to arbitrary F, k=3, nonempty residual paths, the main
per(I+Adj(G)) >= H inequality, or the separate paired-interface theorem in
CAPACITY_REVIEW Section 6. Directed reversal remains a distinct source.

The unbounded conclusion is an analytic review of the graph, identities,
qualification, and shared ledger. The independent execution is restricted
to the one named q=28 graph and three named columns; it is not an
extrapolation from a graph census.

## Provenance and role separation

This reviewer was assigned as a fresh mathematical verifier, not an author.
The full adversarial-spec-verification skill was read. The two handoff
hashes were checked **before either file was read**:

| Reviewed file | SHA-256 |
| --- | --- |
| GLOBAL_PORT_REVIEW.md | 00ceb2c59893d71f3bf6e886768986a5060a9f6d9032b2d0ec6835dee0d5f60e |
| CAPACITY_REVIEW.md | cf39a17720116db96811a0e37397c6d2f604beebc785d3dc41fb8aa636bf7f6e |

The original ROUND21 and ROUND25 definitions were also hash-checked against
their previously recorded values and read. The ROUND39 multicenter proof
was consulted for the transferred table, whose local combinatorial
derivation was checked independently below. No author diagnostic script
was read, imported, adapted, or executed. The independent checker imports
only Python standard-library modules. Only FRESH_GLOBAL_* files were
written; no author/main file, git state, remote, or issue was changed.

## Severity findings

| Severity | Finding |
| --- | --- |
| P0 | None found: the stated global-port source-union claim survives the structural and actual-F checks. |
| P1 | None found: no omitted actual qualified competing channel, repeated row reserve, or duplicated donor identity was found. |
| P2 | The mixed/split ROUND25 exclusion is material and must remain explicit. It is already stated repeatedly in the reviewed text. This is a recorded limitation, not a newly discovered defect. |
| P2 | The q=28 execution is evidence for the local identities and implementation of the ledger. It does not certify all q or all tours by enumeration; those are supported by the analytic argument reviewed here. |

The global and capacity notes use the respective valid nonport lower
bounds r >= q-9 and r >= q-10. The stronger bound counts the marked
nonport too; the weaker one counts only ordinary nonports. Both imply
original-K exclusion. This difference is not a contradiction.

## 1. Graph, induced supports, selector, and selected groups

The graph is connected. A marked vertex y_i has neighborhood consisting
of its local ordinary vertices, all ports, and u_i. All those vertices
are pairwise adjacent, including the port/u_i edges, so y_i is
simplicial. An induced cycle of length at least four cannot contain it.

Satellite bridges cannot belong to any cycle. After the marks are
excluded, a port is universal within the remaining core, so a long
induced core cycle cannot contain a port either. The remaining block
pieces are separate cliques complete to U. An induced cycle meeting a
block and at least three U vertices has a chord. Zero or one U vertex
forces the other vertices into one clique. With exactly two U vertices,
each intervening block segment has at most one vertex. Hence no induced
odd cycle of length at least five is gained by the global port edges.

The only eligible induced odd supports are U and the four satellites.
An R25 cover requires at least five disjoint eligible odd cycles, so it
uses all five, and the specified order makes U the ORIGINAL
lexicographic selector. Pure block tours give exactly
((q-1)!)^7 * 16 groups. Rotations are identified; reversal is not.
Mixed and split even covers exist but are outside the new-source domain.

## 2. Transfer of K, complete W, and the real pool deficit

A pure-pool inverse has one old cycle C=v+(B_i-p), matching D_v+p,
the six other pure block tours, and the four satellites. Every edge
used by any old odd channel in its K calculation or complete I degree
lies within U union B_i, or at a satellite. Added cross-block port edges
therefore change neither calculation, including roots other than v.

Each satellite has at most one F edge to the matching, so its degree
and positive-part K contribution vanish. For the main old cycle,
only v and possibly y_i have missing matching edges. Thus r is 4, 5,
9, or 10. Counting illegal cross-patterns directly gives

    D = 4((q-1)m-r) + 2u_GG,       m=4.

The double-missing correction can occur only when v and the retained
mark are two old cyclic steps apart. It is 8 in the center case and
8 or 6 in the other cases according to the actual C7 partner of u_i.
The resulting seven r/D signatures and their positional multiplicities
are precisely the transferred table. Their derivation is invariant
under arbitrary actual Hamilton tours: it depends on a marked position
on that tour, not on a chosen natural ordering of ordinary vertices.

In particular, the original gate is at least (8q-28)/(7q) >= 1,
and complete W is D/(14q). Summing all actual inverse directions yields
the stated H(q). The lower bound

    H(q) >= (14q-24)/(16q-32) > 7/8

uses the complete degree upper bound D <= 16q-32. The ordinary R21
column bound supplies H(q) <= 1. Therefore 7(1-H(q)) < 7/8 < 2
is a whole-group direct deficit after actual normalization. It does
not depend on choosing a uniform new placement.

If y_i is an old cyclic neighbor of v=u_i and p excludes y_i, every
cross-pattern borrowing a U pair is blocked at this root. Exactly four
same-root outputs remain, all selected pools. At q=28 this actual row
has r=10, D=392, and K=W=1.

## 3. Exits, uniqueness, and the whole-row accounting

A selected-pool ancestor contains exactly one U vertex v in its main
old cycle. The selector is U, so any pool operation must release that
v and consume its unique block matching pair p. Both patterns and
both resulting directions are legal. Thus the row has exactly four
selected-pool outputs, even though they belong to four tour groups.

At least five of the seven ports remain in the old cycle. At most
four of them neighbor the exceptional v or retained mark. A port z
with two ordinary block neighbors therefore always exists. Borrowing
the chosen U pair at z gives four distinct legal actual outputs. The
new singleton sees all six remaining matching endpoints, so the exact
R25 induced-cycle inverse test fails. These are outside ALL R25 pools,
not only the selected pure pools.

The mixed replacement tour contains the old v and the two inserted U
vertices. The inserted pair is consecutive, while its two external
neighbors are ordinary block vertices. It is the unique adjacent U-U
pair. Any ancestor eligible for an increment must have six U matching
vertices and therefore must borrow this pair in the inverse. Its
remaining actual path gives only two old directions. This is a
column-wide count across all groups; pure-channel ancestors cannot
be incremented by this construction.

The common pool withdrawal factor is lambda=(H+h-1)/H, h=2/7,
with 0 < lambda <= h. The four losses of each actual row sum once to
4 lambda w/W. Distributing this total equally over its four exits
restores the row exactly and adds lambda w/W <= h w to each marked
edge. The reverse old direction is a separate row with the same
unoriented repair choices. No extra copy of W-1 or of a group's
private reserve is introduced.

## 4. Occupied donors and the complete shared ledger

Every replacement root is a global port, so all seven actual even
cycles have all-one root words. There is no invalid-block reserve
at any of the seven channels. Every channel has 2q structural inverse
directions, all with weight w=1/(14q).

For any other pure cycle J, the old inverse cycle is z+(J-b), and its
matching is p plus four U vertices plus b. If both p endpoints are
ports, all ordinary old vertices are matching-complete. A retained
mark misses at most four U endpoints, giving

    W >= K >= (8q-16)/(7q) >= 52/49.

Thus all 2q inverse directions in EACH of the six pure channels are
genuine qualified positive-flow competitors. Their individual
deficits are at least 3w/52. The mixed channel contains the marked
qualified parents, so all seven channels really are occupied.

If p has a nonport endpoint, at least q-9 old nonports of J miss it.
The original gate would require r <= q/2-4. Thus these pure-channel
inverses are excluded by the ORIGINAL K gate, regardless of what a
larger complete degree could imply. Their full slot deficits are w.

Five distinct actual adjacent pairs of the one selected J provide
ten distinct inverse slots, two actual old directions per pair.
Assigning the five first directions to one marked source and the
five second directions to the other uses each donor identity once.
In the occupied case each reserve is at least

    15w/52 = (2/7 + 1/364)w > h w.

The exact capacity identity sums ALL qualified inverse baselines L_R
and bounds the increments by these disjoint deficits, a subset of
1-sum L_R. It includes unchanged mixed-channel rows and all six
unchanged pure-channel tables. Donor rows are not themselves modified.
This is sufficient at every actual replacement column independently
of how many originating groups share it.

## 5. Independent actual-F execution

Command: `python audit/narayanan01/round40/FRESH_GLOBAL_check.py`.
Execution completed with exit code **0**, empty stderr, in 4.324 seconds.
It built the q=28, n=223 graph with 11,210 actual F edges. It represented
all cycles modulo rotation while retaining both directions, reconstructed
every actual inverse of the three named columns, verified every source
as an F-edge full cover, and counted distinct actual outputs over ALL
odd channels, ALL roots, ALL matching pairs, both patterns, and both
new directions before computing complete W. Original K was calculated
separately with the positive part applied per odd channel.

The named obstructed source has v=0, y_0=7, p=(8,9),
C=(0,7,10,11,...,34), and matching (1,2),(3,4),(5,6),(8,9).
Its chosen repair root is z=11 and its borrowed U pair is (1,2).

### Pure pool

All 368 usable inverse directions qualify. The actual measured values are

    H = 246836864497/266393782200,
    group residual = 19556917703/38056254600,
    lambda = 56555591497/246836864497.

The seven distinct (r,D,K,W) signatures were recovered, including both
K=W=1 and W>K rows. The bad source has no same-root output outside its
four selected pools. Its whole-row withdrawal and restoration are both
56555591497/24190012720706.

### Actual seven-channel replacement

| Actual channel | Structural directions | Qualified directions | Complete normalized baseline |
| --- | ---: | ---: | ---: |
| Mixed R* | 56 | 4 | 1/98 |
| B_1 tour | 56 | 56 | 29/216 |
| B_2 tour | 56 | 56 | 29/216 |
| B_3 tour | 56 | 56 | 503/3780 |
| B_4 tour | 56 | 56 | 503/3780 |
| B_5 tour | 56 | 56 | 503/3780 |
| B_6 tour | 56 | 56 | 503/3780 |
| TOTAL | 392 | 340 | 7153/8820 |

The mixed channel's two directions borrowing (1,2) are marked. Its
two other qualified directions, borrowing (0,7), remain unchanged and
are retained in the baseline. Every root word is all ones.

There are exactly two actual marked increments, each equal to
56555591497/96760050882824. Consequently the complete final load is

    884084546682203/1088550572431770 < 1.

The ten actual occupied donor slots are:

| Actual J pair | Directions | K=W for each direction | Actual f for each | Actual deficit for each |
| --- | --- | ---: | ---: | ---: |
| (35,36) | 0 and 1 | 54/49 | 1/432 | 5/21168 |
| (35,62) | 0 and 1 | 54/49 | 1/432 | 5/21168 |
| (36,37) | 0 and 1 | 52/49 | 1/416 | 3/20384 |
| (37,38) | 0 and 1 | 52/49 | 1/416 | 3/20384 |
| (38,39) | 0 and 1 | 52/49 | 1/416 | 3/20384 |

All ten source identities are distinct at this same target. Each of
the two assigned five-slot sets has reserve 503/550368, exceeding
its actual marked increment. The combined assigned deficit is
503/275184. No donor slot is a marked mixed-channel slot.

### Nonport control

Replacing p by (8,15) gives another named valid bad source and a
replacement at z=10. It still has 392 structural inverse directions,
but all 336 pure-channel directions fail original K. Only the same
four mixed-channel directions qualify, giving complete baseline 1/98.
The final load is 550229320491/48380025441412 < 1. Each five-slot donor
set now has its full reserve 5/392. This checks the gate-excluded
branch without confusing structural reversibility with current flow.

## 6. Preserved execution and hashes

| Artifact | SHA-256 |
| --- | --- |
| FRESH_GLOBAL_check.py | 20b510f0d251e80fcb8aeda8311a28a2d976ceb23b775846b3cc5fe39e984398 |
| FRESH_GLOBAL_results.json | 082deae8c35cd05d0e7bf45561f74a8fc88f0e5de77e457ec0ae871d8422ab05 |
| FRESH_GLOBAL_stdout.txt | 8cf8ca256fda8258d0f9cf7c9d8a81e474ae7d9551e7890291c2086efefe26cd |
| FRESH_GLOBAL_stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| FRESH_GLOBAL_exitcode.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa |
| FRESH_GLOBAL_execution.json | b4813cd9477feef90e6da5733a14c6e18354fb2bd22c03dcc1305d6b3e3ab034 |

The complete JSON retains every actual inverse source identity and cycle,
all channelwise r/K/degree/W calculations, actual normalized baseline,
ten donor identities, two assignments, and the exact increments. Input
hashes were rechecked within the execution and again after it; both
reviewed handoff files remained byte-identical. No Lean, Lake, CI, author
script, all-tour sweep, graph-order sweep, or main-conjecture verification
was performed or claimed.

# ROUND41 fresh independent global-port review

Reviewer: independent agent `round41_fresh_global`, which did not author
the theorem or read/import the author diagnostic or prior mathematical
diagnostic code. Date: 2026-12-04 (UTC+8).

## Verdict and exact reviewed inputs

**PASS for the stated global-port auxiliary source-union theorem.** I found
no P0 or P1 mathematical defect. The argument supplies one simultaneous
table for all original-K-qualified R21 rows and all R25 rows on the
specified graph, including mixed/split covers and the earlier pure groups
once. It does not prove the permanent/Hamilton inequality or an
unrestricted Hall obstruction. The finite checks below support the proof;
they do not establish its all-parameter or all-tour quantifiers.

The first action was the requested SHA-256 gate, before reading:

| Input | SHA-256 |
| --- | --- |
| `GLOBAL_STRUCTURE.md` | `860e02b6ecba736140c9992e8dee9f596968ed682bbd2a046719cb2da3f5045e` |
| Manuscript v1, subsequently archived by the primary agent | `d44b884f21b79132f3ca45e839f7beb6f28476ff7b3da259c04a4575e0b67fa7` |
| Manuscript v2 accepted in this review | `eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216` |

I read the original `research/NARAYANAN_01_ROUND21.md` and
`research/NARAYANAN_01_ROUND25.md`, and the relevant R40 graph, inverse-slot,
normalization, and R36 network material. The later manuscript was separately
hash-gated. A read-only `git diff --no-index` between the archived v1 and v2
showed exactly the new author-evidence subsection 6.1 and the P2 correction
below. Exit 1 on that command means differences found, not a failed test.
Exact commands, stdout, stderr and status are in
`FRESH_GLOBAL_integration_gate.json`.

### One P2 finding, corrected before acceptance

Manuscript v1 section 7 said that roots in the separate component of the
six-interface-block graph have “more such channels” invisible. There need
not be more than one actual invisible channel: the joined six-block region
can itself have one mixed Hamilton circle. The primary agent accepted the
finding and changed this to “at least one actual circle in the joined
region is invisible.” That is exactly what the estimate requires. No
theorem, constant or inequality changed. The global-port proof was
unaffected. There are no unresolved P0/P1/P2 findings from this review.

## Independent analytic falsification attempts

### 1. Source domain, induced supports, and selector

The stated graph is the R40 graph, not an interface substitute. A mark's
neighbors are its own ordinary block vertices, all global ports and its
single U neighbor. These form a clique. After excluding marks, a port is
universal on core plus U. Removing those possibilities leaves disjoint
core cliques complete to U. A core vertex and three U vertices force a
chord; with at most two U vertices, the clique segments limit an induced
cycle involving core to length at most four. The single satellite bridges
cannot occur in any cycle. Thus the only induced odd supports of length at
least five are U and the four satellite C5s.

Since original R25 requires at least five such odd cycles, every R25 row
uses precisely those supports. There is no hidden ambient triangle-free
assumption. Putting U first in the fixed vertex order gives the original
lexicographic selector. The remaining core is an arbitrary actual even
cover. Neither purity nor a minimum number of ports in one circle enters
this deduction.

An actual pool target determines its entire directed even cover and all
retained satellite directions. Root plus matching endpoints recover U,
and its alternating matching determines the deleted-cycle operation.
Consequently different groups have disjoint pools, while their old rows
and replacement columns can still overlap. The two U directions and every
retained direction remain actual distinct rows. R21 and R25 sources have
positive and zero matching size respectively, so they are disjoint.

### 2. Original qualification and complete normalization

Every pool inverse has C equal to the root U vertex plus the actual
remaining path after deleting an adjacent core pair from one actual R.
Its old matching is D_v plus that pair and has size four. The four
satellite channels have at most one matching cross edge each: their
missing-edge counts are at least 39, their original positive K terms are
zero, and they have no legal I operation. Therefore

\[
K(s)=(4-r_C/L)_+/\Phi(E_t).
\]

For e at least eight, Phi is strictly greater than e/2 and hence greater
than four. Such an inverse cannot pass the original K gate. This excludes
actual old occupation, not merely one proposed route. All old rows
entering any other target remain included in its complete inverse table.

The proof starts from beta/W for the whole original qualified row, not
beta divided by a selected channel or by K. All old roots, matching
pairs, both legal cross patterns, both output directions and all odd
channels occur in W. The inequality W at least K at least one makes every
qualified incoming baseline at most its formal slot weight. No second
budget W minus one is introduced after normalization.

### 3. Four legal exits, including both short-cycle branches

For a nonport-containing old C, the least mark, or the least ordinary
nonport when there is no mark, has ordinary cyclic neighbors apart from
possibly the unique U vertex. If neither neighbor is that U vertex,
borrowing one D_v pair gives both patterns and both actual directions.
If one neighbor is v, the two U neighbors of v lie in different D_v
pairs; each gives one pattern and two directions. Their remaining
matchings differ, so these are four distinct actual columns even for an
old triangle. The output matching has four U vertices, its created R has
three, and its root is a nonport. It cannot be an R25 pool.

If C consists of v and ports, the unique D_v pair with neither endpoint
adjacent to v supplies four legal outputs with root v itself. This works
with only two ports in an old C3. Its recovered seven-vertex support
contains a core pair and omits the borrowed U pair, so it is outside every
pool. Its U root also separates this class from the nonport-root class.

I explicitly checked that reversal is not being used to manufacture four
copies of two columns: each old source produces two different underlying
cross patterns and two actual output directions, or two different
remaining matchings and two directions. Rotation alone is identified.

### 4. Shared multiplicities do not attach a group label

At a nonport-root replacement, any increased old source must have six U
matching vertices. The current target has four. Its inverse borrowed
block therefore has to be a U-U block in the only actual even circle
containing U. Three vertices of C7 have at most two U-U edges. At most
two actual adjacent U-U blocks, with two old directions each, give the
global bound of four. It applies across every originating pool and every
old direction, not separately for each group.

At a U-root ports-only replacement there are only two U vertices in all
even circles. They form one adjacent block. That gives at most two actual
old directions globally. Other usable/qualified inverses, including
inverses in the very same created circle, remain unchanged baseline
traffic. The code below includes them rather than discarding them.

### 5. Real structural deficit, across every actual R

For nonport root z in N_i, the foreign N_j give 6(q-7) nonneighbors.
The even circles omit only z and the two core vertices of p; hence at
least 6q-44 of those foreign nonneighbors occur in their actual root
words. This does not require any pure circle.

On a directed R=(a_j), a zero at j forbids borrowing the adjacent block
(a_(j+1),a_(j+2)), since inversion needs both endpoint edges to the root.
The map from a zero position to that actual block is injective, including
on C4. Both old-direction slots are absent. Summing their real weights
over every R and using |R| at most 7q yields the claimed deficit
(6q-44)/(2(7q-1)Phi). The at-most-four increased edges cost at most
2/(21Phi), and subtraction gives exactly
(49q-460)/(21(7q-1)Phi), positive for the stated q.

For the ports-only branch the two consecutive root-word zeros forbid
three actual blocks in C4 and four in every even length at least six.
Thus the same created channel alone has at least six missing slots,
while the at-most-two increases cost at most (4/7)w. Other channels are
retained completely, including all their actual original-qualified
competitors. This establishes a shared column resource, not one private
allowance per old row.

The ordinary-nonport C3 diagnostic is a useful adverse control: its
created C4 has an all-one root word and no missing block at all, and it
has four potential marked directions. The required structural deficit
is in the other actual channel, as the global proof permits.

### 6. Row conservation and one all-group table

An old row with a pool output has a unique U vertex in C and a unique
non-U matching pair. Every pool output must release that same vertex and
borrow that pair. Hence there are at most four actual pool outputs over
all groups, all with the same beta. The column-specific minimum
withdrawal has 0 at most lambda_t at most 2/7. Adding all its losses once
therefore gives ell_s at most 4h beta/W; distributing ell_s/4 to each
of the four exits restores exactly the lost row mass and obeys the
shared column caps proved above.

Each new directed R25 row has seven weights 1/7. Each pool column ends
at H minus its minimum withdrawal plus 2/7, at most one. Every outside
column keeps its complete baseline and receives all relevant old-row
increments jointly. Every unaffected old row stays normalized. This is
one constructive flow on the full union. Earlier pure rows are members
of that union once; no frozen previous repair flow or extra demand is
added. Thus all cuts for the stated source union follow from the table.

### 7. Uniform all-tour mixed strictness in manuscript section 6

The S_i witness transfers an actual ordinary nonport from the next block;
it is not merely a permutation of twin port labels. At a pool root, the
six missed marks remove at most 24 direction slots. Removing all slots
whose borrowed block meets a foreign vertex discards at most 28 more.
For every remaining actual inverse, retaining the mark gives at most
four misses at v, six at the mark and two at the foreign vertex. If the
mark is borrowed, v can have one additional miss, but the removed mark's
six-miss term is gone; the total still stays below 12. Thus the asserted
uniform r_C at most 12 and original K lower bound are valid.

The satellite channels vanish and the operated degree is at most
16(q-1), so f equals 1/D and is at least 1/[16(q-1)] for every selected
qualified slot. The count 14q-52 therefore proves the stated H lower
bound and the total direct residual below two for every stated tour and
even q at least 36. This is an analytic direct-insertion obstruction,
not a claim that unrestricted Hall fails.

## Independent actual-F implementation and executed evidence

`FRESH_GLOBAL_check.py` was written from scratch using only Python standard
library modules. It builds actual adjacency sets from the graph definition.
It imports no project code. Directed cycles are canonicalized only by
rotation. A numerical cache reuses K/W under reversal, but actual source
keys, slots, targets and flow sums keep both directions separately.

For each recorded replacement target the program enumerates every actual
even circle, every adjacent borrowed block and both old directions. Every
usable identity gets its original K test and complete W, including all
five old odd channels. It retains every qualified baseline. For each
potentially increased actual source it reconstructs all actual pool
outputs, computes each pool's full old load over all its inverse channels,
and adds that source's losses across every pool once. It then combines
every such source at the common replacement target. Named source W values
are also checked against a separately constructed set of all distinct
forward outputs, so output multiplicity is checked as actual identity.

The seven recorded complete replacement-column ledgers are:

| Named fixture | Source K | Source W | Potential marked directions | Directions actually increased | Final column load, approximately |
| --- | ---: | ---: | ---: | ---: | ---: |
| q28, all seven circles genuinely cross-block, mark root and two structural U-U blocks | 1 | 1 | 2 | 0 | 0.098973 |
| q28, pure boundary row using the same new nonport recipe | 1 | 1 | 2 | 2 | 0.124993 |
| q28, mixed and split lengths 12,16,56,28,28,28,28 | 5535/5438 | 11151/10876 | 2 | 0 | 0.101066 |
| q28, ports-only old C3 | 764/335 | 764/335 | 2 | 0 | 0.207222 |
| q28, ordinary-nonport old C3, two usable U-U blocks | 764/335 | 764/335 | 4 | 0 | 0.342460 |
| q36, all seven circles genuinely cross-block | 65/63 | 65/63 | 2 | 2 | 0.083629 |
| q36, ports-only old C11, lengths 12,62,34,36,36,36,36 | 128100/127733 | 128100/127733 | 2 | 2 | 0.646611 |

The zero-increment cases are explicitly controls of legal exits,
qualification, identities and budgets; I do not call their withdrawals
necessary. In particular the q28 all-crossed pool load in my named tour
is only 313713402713/1277324032600. The proof's uniform overloaded
all-crossed witness starts at q36, and my separate q36 fixture has
positive withdrawal.

For the q28 pure boundary row the pool load is
246836864497/266393782200 and the complete shared outside increment is
56555591497/48380025441412. This verifies positive repair at the q28
boundary while keeping the earlier pure row in the same recipe.

For the q36 all-crossed replacement, the complete baseline is
6283009113299/75761111165740 and the combined increment from both actual
marked directions is 12058964343129571/17297348715839454860. All seven
actual channels carry positive original-qualified traffic. Its created
circle has two structural U-U blocks; the alternative block fails the
root adjacency test at the mark, so it does not create two extra marked
old directions. That absence was tested, not inferred from the older
R40 two-direction result.

My q36 ports-only C11 deliberately uses different tours/support sizes
from the author's named C12/C60/five-C36 cover. Its C62 channel has 120
usable and TWO qualified directions. The C34 has 64 qualified directions,
and each of the four retained C36s has 68. The modified C12 has 16 usable,
two qualified and two increased directions. Its full baseline is
121024389102017801/187554442162481280 and the simultaneous increment is
1269414877019831/950963613536986480. Thus a formally usable large channel
is not assumed empty or fully occupied without its original K test.

Further focused controls checked an actual e=8 split pool: 368 usable
directions, zero qualified directions, maximum K=396/445, and zero old
load. Reversing a retained actual even circle or a satellite produces
distinct group/target identities. Pure membership is deduplicated. No
graph-size sweep, cover-size sweep or subset-cut enumeration was used.

## Execution record, compaction, and freeze

The actual executable command was:

```
python3 audit/narayanan01/round41/FRESH_GLOBAL_check.py
```

Both recorded executions exited 0 with empty stderr. Run 1 had the first
five ledgers; run 2 added the already-requested positive q28 pure and q36
all-crossed cases. The run-1 executed source is retained as
`FRESH_GLOBAL_check_v1.py`; its stdout/stderr and script hash remain in the
run-1 record. It did not record a results-file hash, and its result object
was superseded by run 2 before any result freeze. No failed assertion or
mathematical correction to an executed check was hidden between these
two runs. Run 2 also removed unused preliminary fixture-setup code and
comments; that preliminary setup was never a tested witness.

| Executed artifact | SHA-256 |
| --- | --- |
| Final executed `FRESH_GLOBAL_check.py` | `f266e65f0988416a079d4ebe45969f602c369e17bbf5d7571b6aede21ae3d1d8` |
| Run-2 stdout | `8accffb8942568716f6eec1d1d5973095fc1731b4ae52e90730a962b10e857bf` |
| Run-2 stderr, empty | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Exact executed pretty JSON bytes | `d6a4a5364c7ce4da696f65c0fe7c041d67005167fcb63b22b0c50a5a728ca831` |
| Deterministic gzip archive of those exact bytes | `58ad330820af48deb85d0145e956b1a8377c092b139425ef333f6ad5f9b49bea` |
| Published compact JSON, all records retained | `987d28c5e8baf9f7293fc58c3b175833663f4861708ab874b47373b32a4d15c5` |

The exact 5,894,607-byte executed JSON is preserved in
`FRESH_GLOBAL_results.execution-original.json.gz`. Publication uses
1,335,189-byte compact JSON. I checked parsed equality and exact
decompression; the transformation changes whitespace only. Metadata and
hashes are in `FRESH_GLOBAL_results_storage.json`. Re-running the script
at its current path writes pretty JSON again, so reproduction should
preserve this compact publication copy or compare the parsed objects and
the archived execution bytes explicitly.

The full ledgers record actual directed cycles, every formal slot,
structural usability, original qualification, complete K/W, all baseline
weights, every originating pool withdrawal and the combined increment.
The freeze manifest includes the review, scripts, run records, integration
gate, compact results and exact-byte archive.

**Lean, Lake and CI were not run.** This review used mathematical reasoning
and standard-library Python only. No author snapshot, manuscript, HANDOFF,
Git history, issue, external message or external service was modified by this
reviewer. Only `FRESH_GLOBAL_*` audit files were written. The main
inequality, other source classes and general-graph replacement problem
remain open.

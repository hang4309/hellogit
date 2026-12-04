# ROUND43 fresh independent witness review

Date: 2026-12-04 UTC. Role: fresh independent reviewer/verifier, not an author.
Requested research base: `fa73944d2d500d151fa66d23f19114366a836f60`.
Scope: the frozen `WITNESS_ANALYSIS.md` unbounded double-C7 witness and one
named graph, N=40, q=278, n=307. This report does not certify a separate
all-cover theta-carrier theorem or a later integration document.

## 1. Verdict and severity

**Approve the frozen witness within its stated scope. P0: none found.
P1: none found. P2: the explicitly acknowledged scope limitations remain.**

The analytic estimates in sections 1–4 are supported by the original
R21/R25 definitions and the complete normalized-table convention. The
independently reconstructed named instance agrees with the quantitative
claims, including eight real withdrawals on each actual shared row and
exactly two marked actual incoming directions at the chosen repair column.

The P2 limitations are substantive boundaries, not new counterexamples:

- This named execution is not proof for every N or every actual cover.
- The witness alone does not construct a simultaneous repair for all R25
  groups on the entire theta carrier.
- Insufficient direct residual is not a deficient unrestricted legal-I Hall
  cut. The named common-path exits actually repair the displayed loss.
- The auxiliary source union does not exhaust all negative sources and does
  not prove the permanent/Hamilton inequality.

No conclusion here relies on an author diagnostic, author result file,
other-review implementation, Lean, Lake, CI, or a graph-order sweep.

## 2. Hash gate and independent source boundary

The first tool command was:

```text
sha256sum audit/narayanan01/round43/WITNESS_ANALYSIS.md
```

It returned the expected hash, before the handoff was read:

```text
77df0314d2001118fb555929dd3267236604ced37557884850863c14fd9bbf0b
```

I read the proof claim and original R21/R25 definitions, R36 sections 2–3.2
and its earlier theta witness, and the pertinent R42 current-slot ledger,
source conventions, and remaining-obligation text. I did not read or import
the author's diagnostic program or result files, or any other review code.
The numerical observations printed inside the proof handoff were treated as
claims to reproduce, not independent evidence.

`FRESH_WITNESS_reconstruct.py` was written from those definitions. Its only
non-code input is `FRESH_WITNESS_input.json`; it imports Python standard
library modules only. All author and original-definition hashes are recorded
in `FRESH_WITNESS_execution.json`.

## 3. Analytic audit

### Actual sources and support recovery

The theta graph has three simple cycles: the two induced C7s and the third
even C6. A clique vertex is adjacent to every other core vertex, so it
cannot occur on an induced core cycle of length at least four. A bridge
cannot be part of a cycle. Thus the only induced long odd supports are the
two overlapping C7s and four satellite C5s. An R25 source must select one
of the C7s and all four satellites. The fixed vertex order selects the
chosen C7, and singleton plus all matching endpoints recovers that support
uniquely. The two support pools are genuinely different actual groups.

All relevant R21 inverses have four matching pairs and five actual odd
cycles. A satellite has at most one F-edge to all eight matching endpoints.
Its original positive K term is zero. Separately, an I operation would
need two cross edges with distinct satellite endpoints, so its actual
degree is zero. This supplies the needed degree argument; K=0 by itself
would not justify deleting a channel.

### Uniform whole-group obstruction for every even N>=40

For seven actual even circles of length N,

```text
Phi = 7N/[2(N-1)],     beta = 1/(14N).
```

In each of the six ordinary inverse channels, the consumed old circle is
v plus N-2 ordinary vertices. Its missing count is exactly four. The two
old cyclic neighbors of v have eight outgoing operations apiece; all other
old roots have sixteen. Therefore, with L=N-1,

```text
D = 16L-16 = 16(N-2),
K = W = (4-4/L)/Phi = (8N-16)/(7N) >= 1,
channel load = 2N/D = N/[8(N-2)].
```

All four satellite K terms and degrees vanish, so this is the complete W.
The six ordinary channels already give H >= 3N/[4(N-2)] > 3/4 at every
root and every actual tour in the stated seven-circle subdomain. Summing
over all seven roots yields the stated whole-group residual bound below
7/4, hence below two. The argument does not depend on the two branch
vertices being adjacent in the seventh tour.

For that seventh channel, splitting according to whether the borrowed
block contains zero, one, or two other-branch vertices gives missing-count
bounds 16, 11, and 6. Consequently original K is at least
(8N-40)/(7N), which is at least one for N>=40. At most two root-word zeros
invalidate at most four block starts, leaving at least 2N-8 usable actual
directions. Thus all seven channels have positive qualified old flow.

### Shared row, conservation, and repair-column multiplicity

For C=(0,x1,...,x(N-2)) and matching {12,34,56,78}, root 0 has three
matching neighbors. Its missing count is five. The two cyclic neighbors of
0 have six outgoing operations each; the other L-2 roots have sixteen.
Hence D=16N-36 and K=W=(8N-18)/(7N)>1. Both actual old orientations have
four pool outputs from borrowing 56 and four from borrowing 78. These are
eight different actual columns on one row, not two copies of that row.

The uniform lower bound on H implies lambda=1-5/(7H)>1/21. All eight
withdrawals are positive and must be summed before restoring the row.
Borrowing 12 or 34 supplies eight actual outputs outside both R25 supports.
Restoring the single combined loss equally on these eight outputs preserves
one row budget, without adding W-1 again.

For the actual repair borrowing 34, current matching is {12,56,78} and
singleton is 0. Any pool-incident incoming row has 0 in its old odd circle.
A pool output releasing v!=0 would need 0 in its old matching, which is
impossible. At root 0, either support signature requires the inverse
borrowed block to be 34. That block occurs once in the created circle, so
there are exactly two actual marked directions. Each already has both
support signatures. Counting four rows here would double-count actual
sources.

The created root word has exactly two adjacent zeros, yielding four
different invalid block starts for N>=40; all retained root words are all
ones. Thus S0=8 beta=4/(7N). Combining both actual rows gives
Delta<=2h beta=2/(49N)<S0. The full original-K bounds for every unchanged
inverse channel are also valid: r=3 on a retained ordinary channel, and
r<=12 in the created channel. Therefore SK=0 in this subdomain. Every
unchanged qualified baseline remains in H throughout this argument.

## 4. Independent executable reconstruction

The program builds all 307 vertices and 41,039 F-edges from the supplied
graph specification. Long cycles are canonicalized only by rotation;
reversal remains distinct. Odd and even cycle families are unlabelled;
matching pairs are unoriented. Every source and target is checked to be
a full legal vertex cover with the required cycle/matching edges.

For every actual target, the program examines every adjacent block of every
actual even circle, reconstructs both old directions for each usable block,
and verifies the forward I operation returns the same actual directed
target. It rejects duplicate actual inverse identities. Each old profile
computes the original positive part separately for all five odd channels,
counts both legal cross patterns and both output directions at every old
root and matching pair, and normalizes by the complete W. The four
satellite terms are retained explicitly even when zero.

The two shared rows are additionally reconstructed as complete actual
forward-output sets. All 604 edges per direction are deduplicated, and
their raw weights are checked to sum to W. R25 pool recognition uses the
induced-support test, exact consecutive path matching, and original
lexicographic selector. The eight outside exits are actual legal outputs
and fail the complete R25 pool test.

The run reconstructs 21 actual columns: the named fourteen group columns,
the additional actual withdrawal columns reached by the shared row, and
one actual repair column. It contains 11,632 actual inverse slots and
11,632 successful forward/inverse identity checks, with 11,316 distinct
full old-row profiles. It is one graph, not a count of graph orders.
No optional orientation/tour control was needed for this original witness;
both actual shared-row directions and all their actual outputs were already
mandatory parts of the claim.

### Exact finite observations

| Quantity | Independently reconstructed value |
| --- | --- |
| N, q, n | 40, 278, 307 |
| Phi for each actual pool/repair column | 140/39 |
| Shared-row original K and complete W | 151/140 |
| Shared-row r and D | 5 and 604 |
| Pool outputs per actual shared row | 4 for U_b, 4 for U_c |
| Whole direct residual, each named sibling group | 2349049959498239/4102090030158120 |
| True combined loss of each actual shared row | 24599720036/8190150018043 |
| Increment per outside exit per actual row | 6149930009/16380300036086 |
| Complete repair baseline H | 21730589/23903904 |
| Globally deduplicated marked directions at repair | 2 |
| True combined repair increment | 6149930009/8190150018043 |
| Final repair load | 1179627756470045513/1296533508456279072 |
| S0, SK, SW | 1/70, 0, 64114073/836636640 |

The repair's created channel has 72 usable and 72 original-qualified
directions and baseline 58479/468704. Each of the six retained ordinary
channels has 80 usable and 80 original-qualified directions, with baseline
20/153. Every channel is positive. The exact identity H+S0+SK+SW=1 is
checked separately for every reconstructed actual column.

The source identities of the two marked old rows are
`af22562f54043a9c32a28afef6e3bf6080c4172bf5e5d523a20880aaf2ae3860`
and `ad1c5d0a57f8fa409b4006d3f4070e6ec502f0af7b56151897b013fc66c8b03e`.
These hash complete canonical actual objects, including every retained
direction. The independently selected actual repair target identity is
`1605c69116004b5c62982687814ef3ab4ab12312bd6d738715e942e18f024ddd`.
The raw ledger preserves all target data, restored directed cycles, block
identities, source identities, complete profiles, and current edge weights.

## 5. Execution and frozen evidence

Executed once from the repository root:

```text
python3 -I -B audit/narayanan01/round43/FRESH_WITNESS_run.py
```

The wrapper records the actual absolute interpreter, argv, cwd, Python
version, UTC start/end, code/input hashes, exact stdout/stderr, raw-result
hash, and exit code. It exited 0, with empty stderr, in 7.817312522001885
seconds. The full source paths and exact command are in the execution JSON.

| Artifact | SHA-256 |
| --- | --- |
| Input JSON | c2f7a82fa27a1593f4c15937d3359f7307e896a843516b59155d2b5227f201c9 |
| Reconstruction code | 81061e638a75c55df02a48f1399371495adbd25d72f0d60a7ea55787461cf9b1 |
| Runner code | 5f504c4eec18a9897dca9a926b8a266cf62e0dad963255780803cf2b5c9ae876 |
| Raw result bytes | b253e18801402247e021823e3e71a6ff4674584cac483e87311c0d865f2323ea |
| Stdout | 944d02163116f3894cb040feebe7f8633f9f7f951ae128e26b76a8adb010b556 |
| Empty stderr | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

The complete 122,468,647-byte JSON ledger is retained byte-for-byte in
`FRESH_WITNESS_results.json.gz` (3,001,272 bytes). Deterministic gzip
packaging was verified by exact decompression equality before the redundant
uncompressed copy was removed. Its gzip hash is
`5e11b50f029f183e35b92dc2558724c599e285b6085048c03440b84c160f2869`;
the raw-result hash above is unchanged. `FRESH_WITNESS_packaging.json`
records this lossless packaging explicitly. The execution's original raw
output path consequently names the archived member's logical path.

All artifacts from this original witness pass are sealed in
`FRESH_WITNESS_SHA256SUMS.txt`. A later distinct-source control or integration
review, if requested, must use separate files and must not alter these
frozen bytes. No author, main, git, issue, network, or protected file was
written by this review.

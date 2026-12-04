# Independent review of the first R52 mathematical draft

## Verdict and binding

**APPROVE the analytical auxiliary source-union theorem in sections 1–7.**
No P0 or P1 defect was found in the specified statement and argument. This
approval is bound to `research/NARAYANAN_01_ROUND52.md`, SHA256
`c79cb2e6e9b9e72b37ff7e812dab53c24fcdc3c4ed8ec681261d971a28ae0294`.
The supplied hash was recomputed before the manuscript was read. The
reviewer did not draft or edit the manuscript or its mathematical proof.

The accepted scope is the exact R50+x graph, all original-K-qualified R21
rows, and the union of the previously specified R51 domains with all
original R25 core-C5 groups having one actual C4 and four actual even
circles of length at least 190. The C4, long-circle supports, partitions,
tours and directions are unrestricted within the stated actual graph.
The arbitrary-graph permanent conjecture remains OPEN. This is not a Lean
certification of the graph theorem, a new theorem on all graphs, or an
approval of any later second-profile proposal.

## Analytical checks

1. **Actual short and long circles remain distinct.** At a genuine new
   pool, a C4 inverse has main odd length three and at least two missing
   cross edges from its root to the four deletion-matching endpoints.
   Its original K is at most `(7/3)/A < 7/8`. The four satellite channels
   have zero actual degree and zero original K term on this graph. Thus
   no short inverse can lose admitted old traffic to such a pool. This
   does not exclude short inverses at ordinary receivers.

2. **The row account covers all affected sources and supports.** One
   actual old row has one main odd channel, one matching size and one
   produced even-length multiset. An affected matching has at least four
   core vertices, leaving at most eight core vertices in Q. This proves
   the 96-edge pool bound and the `g >= L-25` good-root bound. Ordinary
   roots with ordinary neighbors have all 12 operations legal, and their
   reconstructed support has root degree four, so it is no original R25
   pool. Root, remaining matching, attachment and directed cycle recover
   the distinct exits. One combined loss is divided by `12g` once.

3. **The long-inverse gate is original and complete.** At every receiving
   column, disjoint core parts of Q and M have cross product at most 36;
   all cross pairs involving an ordinary vertex are F-edges. This bounds
   the original K of every long inverse, changed or unchanged, by
   `(9 lambda-117)/(8 lambda-2)`. The numerator used in dividing by the
   upper bound for A is positive in the stated domain. The proof uses
   complete W at each individual inverse, and `W >= K` rather than an
   invented W-based admission rule.

4. **There is one full physical-column budget.** Every formal block is
   legal at an ordinary root. Every long direction is admitted; every
   qualified short direction retains its own `w/W` with zero increment.
   The complete raw slot sum is one. Termwise long restoration is at
   most `(1+a) w/W <= (1-mu) w`, so it fits the same original normalized
   surplus. No second `W-1`, private-support account, discarded short
   baseline, or duplicate direction is used. Long raw mass is greater
   than 3/4, giving the stated positive total margin.

5. **The union argument is valid.** Main-channel operations preserve
   matching size and the produced even-length multiset. Satellite
   operations have degree zero. The old empty profiles have no loss;
   the other old profiles use the same ordinary-root policy. A new-profile
   receiver cannot get an additional old-profile repair omitted from
   its account. The displayed profile inequality also correctly shows
   that the new profile fails the old strict empty-pool sufficient test.
   It has a C4, so it fails the old all-long tests as well.

6. **The occupied unbounded witness is genuine.** The indicated vertex
   partition has order `4N+29`, with one ordinary C4, three pure ordinary
   C_Ns, and a fourth C_N containing the remaining seven core vertices
   separated by ordinary vertices. The core support T is induced and
   selected. Each pure-circle inverse has `r=2`, no double-absent
   pattern, `D=12N-20`, and the stated exact K=W. All 6N such directed
   identities are distinct. Their lower bound on H is positive; with
   aggregate demand one this gives genuine positive loss. This subset
   is correctly not substituted for the complete H.

## Executed adversarial control

The independent script `check_r52_draft001.py` imports no author numerical
code or stored ledger. It constructs the exact graph from its edge list,
the literal N=190 witness, and one ordinary receiving target. It counts
actual attachment patterns directly for every inverse, including all
four satellite channels, and separately computes original K and complete
W. Directed old identities are deduplicated mechanically.

The execution exited zero. Its observed values include:

| Quantity | Independent result |
| --- | --- |
| N, q, graph order | 190, 757, 789 |
| Actual even lengths | 4, 190, 190, 190, 190 |
| Pure pool inverse | r=2, D=2260, beta=1/2024, K=W=565/506 |
| Genuine pool-occupation lower bound | 57/113 > 1/2 |
| Complete receiver directions | 1528, all distinct and originally qualified |
| Raw formal slot sum | 1 |
| S0 and SK | both zero |
| Qualified C4 directions | 8 |
| Actual retained C4 baseline | 2/9 |
| C4 restoration increment | 0 |
| Affected long directions | 2 |
| Pool edges and good roots per affected direction | 4 and 186 |
| Total actual restoration | 1/630540 |
| Minimum original long K in this complete column | 12/11 |
| Complete final slack | 64035122943150514537336039 / 614447091121178420296010820 > 0 |

This is an adversarially relevant control: the receiver has positive,
qualified short-circle traffic, which is retained and charged. A test
that dropped those eight directions would not verify the theorem's
central distinction.

The same script independently multiplies the scalar polynomials, verifies
the positive factorization, checks the derivative signs used in extending
the endpoint, and evaluates all endpoint constants exactly. The printed
fractions `7/7965` and `7/10620` are the reduced forms of the manuscript's
`77/87615` and `77/116820`.

The finite control verifies implementation-sensitive identities; it is
not the proof for arbitrary lengths or arbitrary actual tours. That proof
is the analytical argument reviewed above. No graph-order enumeration,
larger family search, or new Lean/CI execution is represented by this
review.

## Evidence

- `check_r52_draft001.py`: independent source.
- `r52_draft001.stdout.json`: exact observed values.
- `r52_draft001.stderr.txt`: empty on the accepted run.
- `r52_draft001.execution.json`: command, exit code and source/output hashes.

P2 limitations retained explicitly: the cutoff is sufficient; the
arbitrary-graph target remains open; graph interpretation is analytical;
the formal contract must be reviewed independently before implementation.

# Narayanan 0/1 inequality: source and prior-art check

Checked 2026-12-01 (UTC+8). Read-only research. No author contacted; no issue or remote repository edited by this researcher.

## Conclusion and limits

The requested target is exactly the graph specialization stated in the 2022 problem. I did not locate a proof of the arbitrary-size graph specialization in the searches and pages below. This is a bounded negative search result, not evidence establishing that no proof exists. Search engines omit material; GitHub code search covers indexed/default-branch files, and returned-result caps were finite.

## Exact mathematical source

- MFO, *Oberwolfach Report 1/2022*, problem 12, printed pp. 69–70 / PDF pp. 65–66: <https://publications.mfo.de/bitstream/handle/mfo/3924/OWR_2022_01.pdf>.
- Independent problem list, problem 13, p. 6: <https://www.ucw.cz/~kral/ow22-openproblems.pdf>.

Both specify nonnegative weights on **undirected** edges, extend by `w(j,j)=1`, and compare the sums of `cyc(pi)=prod_i w(i,pi(i))` and `ord(pi)=prod_{i<n} w(pi(i),pi(i+1))`. The cycle product retains multiplicity. Thus a transposition contributes an edge weight squared; fixed points contribute one. The inequality is non-strict `>=` (PDF text extraction incorrectly drops the lower bar in several places). The graph specialization explicitly counts each Hamilton path in both orientations and allows a permutation to send a vertex to itself or a neighbor. The author's 2022 statement says this graph case was also not proved in general then. Its comments about all weights at least one and equal weights do not settle arbitrary graphs with missing edges.

For 0/1 weights, the matrix is `I+Adj(G)`, and both products are indicators. For `n=1`, both totals are one by empty-product convention. This agrees with the fixed target, including isolated vertices and 2-cycles.

## REU attempt and the different squared expression

Read the entire nine-week log: <https://archive.reu.dimacs.rutgers.edu/2021/ar1899/public_html/>. Week 4 discusses precisely the requested injection from directed Hamilton paths to permutations satisfying `pi(v) in N(v) union {v}`. It does not provide a completed injection. Subsequent discussion largely concerns Ehrenborg's bipartite spanning-tree conjecture; references to known trees/even cycles or Ferrers graphs there must not be silently transferred to the permanent-versus-path target.

Week 2 also displays

`ord_prime(sigma) = alpha(sigma(1),sigma(1)) alpha(sigma(n),sigma(n)) prod_{i<n} [alpha(sigma(i),sigma(i+1)) alpha(sigma(i+1),sigma(i))]`.

With symmetry and diagonal one this is `prod_{i<n} alpha(edge_i)^2`. It equals `ord` for 0/1 weights. The log does not state the complete other inequality's left side or normalization; it is not a license to replace the RHS in the general real-weight conjecture. Indeed, retaining the original LHS while making that replacement fails for `n=2`, edge weight `2`: `1+2^2=5 < 2*2^2=8`.

## Nearby papers checked, and why they do not solve this target

1. Khaitan–Mata–Narayanan, *Elementary symmetric polynomials under the fixed point measure*, author PDF dated 8 April 2025: <https://sites.math.rutgers.edu/~narayanan/pdf/fixed_point_measures.pdf>. Read abstract, Theorem 1.1 and its permanent interpretation, and conclusion; searched text for `Hamilton` and `Conjecture` (no matches). It bounds `per(M(a))/n!` by the average of `sqrt(a_i a_j)`, where `M(a)` has arbitrary nonnegative diagonal and **all off-diagonal entries one**. It supplies no direct theorem for `I+Adj(G)` with arbitrary missing edges. Author publication list also read: <https://sites.math.rutgers.edu/~narayanan/pub.html>.

2. Klee–Narayanan–Sauermann, *Sharp estimates for spanning trees*, <https://arxiv.org/abs/2102.01669>. Current arXiv record says withdrawn 12 April 2022 because a stronger spanning-tree bound had already been proved by Grone–Merris (1988). Read the archived v3 PDF at <https://www.ias.edu/sites/default/files/KleeNaSa_Sharp.pdf>: it concerns spanning trees and degree products. Its theorem is not the permanent-versus-Hamilton-path inequality. The withdrawal does not establish either a solution or a counterexample to this target.

3. Irving–Omar, current arXiv v3 title *Revisiting the Redei-Berge Symmetric Functions via Matrix Algebra*, 23 October 2025, <https://arxiv.org/pdf/2412.10572>. Read definitions, Lemma 1 and Proposition 2. For a digraph with adjacency `B`, Proposition 2 gives the exact identity

   `H(B) = sum_{S subset V} det((J-B)[S]) per(B[V\S])`.

   The complement includes loops; PDF text extraction can lose the complement overbar. This is useful existing machinery, not a proof of the desired inequality. For undirected graphs one could compare it with `per(I+B)=sum_S per(B[V\S])`, but the necessary signed sum still needs a proof; individual complement principal determinants need not be bounded above by one.

4. Open-source neighboring work actually opened: <https://github.com/LStar404/tournament-hamiltonian-paths/blob/6144fe396da98debdf31baa10fd7388312189d9f/materials/sections/section_2_en.md> (read via raw GitHub connector after search-web fetch was disabled) and <https://github.com/eliottcassidy2000/math/blob/main/06-writeups/research-document-for-mathematicians.md>. Both inspected material is about **tournaments**. No solution to the symmetric graph target was found in those inspected files; their other claims were not audited.

## Exact search log

All entries executed on 2026-12-01. No recency filter unless stated (none below). Queries are literal. Results were read from the returned batches; unrelated hits were discarded, not counted as mathematical evidence. Direct URL opens and cited-paper followups are listed above.

### Web search engine `system1_search_query`

| Batch | Exact queries | Batch outcome |
|---|---|---|
| S1-1 | `"Narayanan" "inequality" "symmetric group"`; `"cyc" "ord" "Narayanan" permanent Hamiltonian`; `"Hamiltonian paths" "permanent" "Narayanan"` | 2022 problem, REU log, 2025 fixed-point paper, author's homepage. No located exact-target solution. |
| S1-2 | `"An inequality for the symmetric group" proof`; `site:github.com "Narayanan" "Hamilton"`; `site:arxiv.org Narayanan permanent Hamiltonian inequality`; `"cycle-weight" "order-weight"` | Original problem and REU repeated; unrelated symmetric-group results. No located exact-target solution. |
| S1-3 | `"Sharp estimates for spanning trees" permanent`; `"Narayanan" "permanent" inequality 2025 2026`; `"Narayanan" "Hamiltonian paths" conjecture proof` | Spanning-tree paper and withdrawal located; unrelated Hamiltonian-graph papers. |
| S1-4 | `site:github.com "cycle-weight" "order-weight"`; `site:github.com "Narayanan" "permanent"`; `site:github.com "Hamilton" "per(I"`; `"Hamilton paths" "itself or one of its neighbours"` | Original target and unrelated GitHub hits. No located exact-target solution. |
| S1-5 | `"permanent" "Hamiltonian paths" "symmetric"`; `"permanent" "Hamilton paths" "loops"`; `"Narayanan" "cycle-weight" conjecture solved` | Cover-polynomial and Redei-Berge machinery, original target, REU; no located exact-target solution. |

### Web search engine `system2_search_query`

| Batch | Exact queries | Batch outcome |
|---|---|---|
| S2-1 | `"Hamilton paths" "permutations" "Narayanan"`; `"cycle-weight" "order-weight" inequality proof`; `"permanent" "Hamiltonian paths" inequality graph loops`; `site:github.com "Narayanan" "symmetric group"` | Original target, REU, tournament permanent bounds, tournament GitHub project; no exact-target solution. |
| S2-2 | `Irving Omar "Survey" "Rédei-Berge" arxiv` | Located arXiv:2412.10572; current full PDF opened and relevant identity checked. |

### GitHub connector code search

Tool: `mcp__codex_apps__github_search`; no repository or organization filter; default-branch code search. Counts below mean returned hits, not an exhaustive global count.

| Exact query | topn | Result |
|---|---:|---|
| `"cycle-weight" "order-weight"` | 10 | 0 returned hits. |
| `"An inequality for the symmetric group"` | 10 | 0 returned hits. |
| `"Narayanan" "permanent"` | 10 | 10 returned hits; inspected excerpts unrelated to this mathematics. |
| `"Hamiltonian" "permanent" "inequality"` | 10 | 10 returned hits; mostly dictionaries/software; no exact target. |
| `"Bhargav" "permanent"` | 6 | 6 returned hits; inspected excerpts unrelated. |
| `"Narayanan" "cycle" "weight"` | 6 | 6 returned hits; inspected excerpts unrelated. |
| `"Hamiltonian paths" "cycle covers" "inequality"` | 6 | 6 returned hits; two tournament repositories investigated as above. |
| `"Narayanan" "inequality"` | 6 | 6 returned hits; inspected excerpts unrelated. |

## Root-agent follow-up searches and repository check

All executed on 2026-12-01. No author contacted or issue/comment posted.

- Read the repository main tree, README, HANDOFF, and research protocol at
  `f82d7321cad795548e12c22adcfe503092250e91`. The recursive tree response was not truncated.
- GitHub issue search: repository `hang4309/open-math-research`, query empty, `topn=30`;
  returned issues #6–#19, covering previous research and verification infrastructure.
  Then query `Narayanan`, `topn=20`: no returned issues. No existing target-specific issue was found.
- GitHub branch search: `query=narayanan`, `page_size=100`: no returned branches before this work.
- Read PR #5: open, Draft, unmerged, head `e9800af1bcff47dffb8afcf181f580f859370f96`.
  It is a separate project line; neither its branch nor PR metadata was changed.
- Created local independent branch `narayanan-01-20261201` from the pinned main commit.

### Additional web queries

| Engine | Exact queries | Outcome / limits |
|---|---|---|
| system2_search_query | `"Hamiltonian paths" "permanent" "inequality"`; `"cycle covers" "Hamiltonian paths" "Narayanan"`; `"An inequality for the symmetric group"` | Recovered original source and REU; other hits primarily tournaments. No exact arbitrary-graph proof located. |
| system1_search_query | `"Hamiltonian paths" "cographs" "permanent"`; `"Hamiltonian paths" "complement" "odd cycles"`; `"cycle covers" "co-bipartite"`; `"Narayanan" "Hamilton" "cograph"` | Returned cograph Hamiltonian algorithms, tournament formulas, and a neighboring odd-cycle/perfect-matching preprint. No proof of these exact subclass inequalities was located. This does not establish novelty. |

The neighboring title *Odd-cycle defects in the Alon–Friedland bound*
(arXiv:2607.14134) appeared in a search-result abstract about ordinary adjacency
permanents and squares of perfect-matching counts. Attempts to open
`https://arxiv.org/abs/2607.14134` and
`https://arxiv.org/html/2607.14134v1` returned `DisabledError`.
**Its full text was not read**, and no theorem from it is used here.

Root also read Irving–Omar's actual HTML:
<https://arxiv.org/html/2412.10572v3>, definitions and Lemma 1 / Proposition 2.
The returned HTML displays an arXiv header dated 23 October 2025 and an internal
document date 24 August 2026. These dates are reported as displayed, not reconciled
into an asserted publication chronology. The mathematical attribution is to the
identified v3 text and exact numbered formulas.

### Novelty status of the current partial results

The signed identity is a direct corollary of existing walk-series machinery,
with an elementary inclusion–exclusion reproof supplied in this branch.
The spectral criterion is an application of that machinery and standard
linear algebra. The odd-cycle cancellation construction and join argument
are worked out here, but **no priority or original-discovery claim is made**:
the targeted subclass searches above are bounded and may miss equivalent results.
The fixed arbitrary-graph conjecture is still unproved in this checkpoint.

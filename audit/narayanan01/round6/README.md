# Narayanan 0/1 — round 6 evidence index

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `be77b0319971dd60082dd3390b81e31191ef9334`.

**The original target for every n>=1 and every simple undirected G remains unfinished.** This checkpoint adds a genuinely unbounded triangle-plus-long-even source union to the old actual Hall allocation, using residual column capacities. It proves merge recovery and strict information/capacity obstructions, shows compatibility of a known isolated-odd-component operation with the current allocation and arbitrarily many positive odd cycles, and independently verifies exact complement-degree-zero/one defect recurrences. The vertex reduction supplements the main capacity work; it does not replace it.

## 1. Frozen manuscripts and accepted mathematical scope

The three research files are byte-exact copies of the author manuscripts supplied for fresh-context independent review. Their original drafting-status sentences are retained to preserve those hashes; the completed review status is recorded here and in the separate reports, not retroactively attributed to the author.

| Published manuscript | SHA256 |
|---|---|
| [Triangle/long-even residual Hall](../../../research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md) | `7e32c82e61a6fba81f394080c0d8e8e26dce85d48627cff5f02e602ce55f8d6b` |
| [Merge, matching and pressure compatibility](../../../research/NARAYANAN_01_MERGE_AND_MATCHING.md) | `28a97152f45a707cacbfa71af34dd6b470376d2ccc1b7b2629fe251d5b07e316` |
| [Near-universal-vertex reduction](../../../research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md) | `16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5` |

The old source domain O is U5, or S0 union U5 under the original fourth-round MAIN hypotheses and the already proved exclusion of overlapping target spectra. The new source A_e has one directed triangle, one directed even e-cycle, no transpositions and an empty residual path. Its old row is at most e/(7e−1)<1. The new certificate normalizes each old actual row q_s to one, computes the actual residual ρ(t), and shares it among the exact legal new inverses of three disjoint target spectra D/C/M. Thus O union every A_e source with exact row Θ>=1 has one common Hall certificate.

For Δ(G)<=Δ and e>=max(6,5Δ+2), two analytically bounded all-even channels already give Θ>1 for **every** A_e source. A positive-coefficient polynomial after e=5Δ+2+x proves this for the whole unbounded parameter range. Complete F consequently covers every requested r>=3, e=2r, while retaining O. If F has no (e−1)-cycle, the direct-release residual row is 3/2 without a degree bound. The old split theorem supplies a separate explicit range in which all three other bare T_(3,e−1) source families are eligible too; no smaller ineligible old sources are silently included.

The merge note proves reversible direction-preserving slots and their exact information burden. Fixed original lengths cost at most 2c inverse slots per concrete target c-cycle; all odd original lengths cost c(c−4). In complete F, the all-length source/single-even-target ratio is a harmonic sum exceeding one at every even c>=10 and growing without bound. Matching replacement of a long odd cycle has factorial inverse burden. A separate compatibility argument uses a previously known identifiable odd-component map without claiming it was discovered this round, and allows unbounded even numbers of exterior odd cycles.

The vertex note proves both exact defect recurrences, the full path-pair swap inverse and its unique singleton exception, and the hereditary complement 2-core reduction. It also derives the general signed correction and shows on the minimal P5 example that the correction may be −2 with two nonneighbors. This does not refute the original inequality or solve the degree-two core.

## 2. Independent mathematical review

Three role-separated reviewers began from fresh contexts and verified the frozen input hashes before reading the manuscripts. They reasoned independently, used old lemmas only within their published scope, wrote independent diagnostic programs, actually ran them, and did not edit the manuscripts. These are same-model internal reviews, not external peer review, priority certification, Lean proof or CI.

- [Main capacity review](review_main/review.md), [code](review_main/check.py), [actual stdout](review_main/stdout.txt): actual normalization and residual columns, D/C/M inverse recovery, old-source eligibility, all four T_(3,e−1) origins, the polynomial identity and sufficient ranges.
- [Merge/pressure review](review_merge/review.md), [code](review_merge/check.py), [actual stdout](review_merge/stdout.txt): fixed-length and all-length inverse slots, missing-edge accounting, harmonic and factorial ratios, isolated-component recovery and actual old/new target separation including higher odd layers.
- [Vertex reduction review](review_vertex/review.md), [code](review_vertex/check.py), [actual stdout](review_vertex/stdout.txt): cycle cutting, both directions of the swap, empty/singleton boundaries, internal occurrence of x, hereditary peeling, signed correction and its minimal negative example.

No P0 or P1 was found in the frozen manuscripts' stated claims. The recorded conclusions apply only to these partial theorems. P2 entries retain the dependence on old certificates, actual-row qualification, global matching-table recovery and the isolated-component/empty-path scope. They do not certify the all-graph inequality, the remaining low-row source domain, arbitrary nonempty residual paths, or the old bridge benchmark. The complete review reports, rather than an author's claimed success, determine what was checked.

## 3. What computation does and does not establish

The main proof is a common-column double count plus a polynomial with strictly positive coefficients; the merge proof is explicit reconstruction and structural counting; the vertex proof is a pair bijection and induced-subgraph induction. None is inferred from testing graph orders.

Reviewer computations are deliberately confined to fixed local objects and prescribed graph templates, exact symbolic arithmetic implemented with the Python standard library, and the boundaries of the new maps. They are diagnostic evidence against bookkeeping mistakes. The vertex script, for example, checks the explicitly named P5 correction and empty/singleton path cases, including instances where x is internal to the first path. It does not enumerate all graphs of a growing order. The main and merge scripts similarly test the new relations, not a new table of conjecture values.

No earlier round's verification suite was rerun. The author main draft records one SymPy check of the displayed rational-polynomial identity; this is separate from the independent review and is not a formal proof claim. No new Lean, Lake, workflow or CI execution occurred.

## 4. Public reproduction and byte verification

From a checkout root, using Python 3 and its standard library:

```bash
python3 audit/narayanan01/round6/review_main/check.py \
  --draft research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md \
  --merge research/NARAYANAN_01_MERGE_AND_MATCHING.md

python3 audit/narayanan01/round6/review_merge/check.py \
  --draft research/NARAYANAN_01_MERGE_AND_MATCHING.md \
  --main research/NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md \
  --repository-root .

python3 audit/narayanan01/round6/review_vertex/check.py \
  --draft research/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md
```

The path arguments check frozen proof hashes. No diagnostic requires the original scratch filesystem. Commands write to stdout; redirects are optional and should not overwrite archived reviewer logs. Reviewer-directory manifests are provenance records relative to their respective directories.

A separate fresh-context [publication verifier](verify_bundle/report.md) checks the frozen [review input manifest](REVIEW_INPUT_SHA256SUMS.txt) before reading, actually runs these public commands, compares stdout bytes, and checks the release scope, exact target, protected files and historical HANDOFF tail. The final [publication manifest](PUBLICATION_SHA256SUMS.txt) binds the delivered files including these verification outputs and unchanged Lean source, excluding itself. Historical manifests continue to bind their own historical commits, not the new HANDOFF/STATUS.

## 5. Repository, issue and Lean evidence

[initial_state.json](initial_state.json) records the exact initial branch, HANDOFF, main, PR #5 and issue queries. The remote head was the given fifth-round SHA; the latest-issue query returned 20 records, with #20 still the latest relevant issue and no comments on it. No issue comment, issue closure or external contact was made.

The original Lean obligation remains

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

It is a definition of the unrestricted open proposition, not a theorem. `Narayanan01.lean` remains at SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. Actual compilation evidence is still the round-1 interpretation/counting and n=1 result. No round-6 structure proof is Lean-verified, and #20 is still an unfilled CI evidence gap.

Only HANDOFF, Narayanan STATUS, the three new proof files and round6 evidence are changed. Main, CRIM, Draft PR #5, Lean source, Lake, workflows and all earlier proof/evidence files are excluded from mutations. Main is protected at `f82d7321cad795548e12c22adcfe503092250e91`; PR #5 is open/draft/unmerged at head `e9800af1bcff47dffb8afcf181f580f859370f96`. The preserved historical HANDOFF tail remains exactly 16619 bytes with SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

## 6. Exact next obligation

At total order n=e+5, start from Q5 plus one even R_e, e>=6, no transpositions, retaining O union the already admitted A_(e+2). Its old row is e/(11e−6)<1. Directly replacing the pentagon by two transpositions has exact inverse degree eight and the full target pool is too small by source/target ratio 8/5. Pentagon merge uses the same singleton+(e+4)-cycle columns as triangle+(e+2)-cycle merge.

Normalize the admitted triangle actual rows too, compute the next real residual columns, and seek one mixed-source Hall bound or an alternating-path rule with recovery that pays for old I and both original odd lengths. Do not reserve 2c separately per family; the all-length harmonic obstruction excludes a single-even-pool endpoint.

General Θ<1 triangle sources, multiple odd negative cycles, unrestricted positive layers, nonempty residual paths and the K4–bridge–triangle benchmark remain explicit gaps. The complement 2-core reduction is a supplementary structural tool, and its signed correction is not nonnegative at degree two. The original mathematical objective remains unfinished; this checkpoint is a continuation point, not a decision to stop research.

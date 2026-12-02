# Narayanan 0/1 — round 9 evidence index

Continuation baseline: `5bfe060ba72d72768568b8346b54cbfa8b2e35f0`, research branch `narayanan-01-20261201`, 2026-12-02 (UTC+8).

**The original all-n, all-graph inequality is unfinished.** This checkpoint proves an actual-inverse-slot transfer theorem, a nonempty unbounded domain with genuinely eligible old eta<2/3 rows, a restricted-channel obstruction, and the module-nonneighbor recurrence. It does not show that the explicit carrier's B rows fail every prior actual-Lambda test, so it is not advertised as a strict enlargement of the final B coverage. None of these results is a new Lean theorem, CI result, external review, or originality certification.

## 1. Frozen manuscripts and contribution boundaries

| Manuscript | Frozen SHA256 | Scope |
|---|---|---|
| [Actual T2 amplification and residual flow](../../../research/NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md) | `1f87e3ada9098f3c93f3fb11f7a2424a0fe0a6c3c15df708121378d1e348ad9e` | Complete current table; exact residual cut; actual S/C/P joint inverse bounds; safe amplification beyond raw weights; eta=0 boundary. |
| [Hub near-bipartite transport](../../../research/NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.md) | `7d03c74b21428013f98087335bf85264ab3680cfe71771c3aa40546ae1d17d16` | All e divisible by six with e>=432; original Gamma eligibility, eta<2/3, complete old-row clearing and local P/B load 44/45. |
| [Module nonneighbors](../../../research/NARAYANAN_01_MODULE_NONNEIGHBORS.md) | `f75a1a9259d8fda262a186fc96cebbb0de893bbcaa508739982474c86adeb3d9` | Whole nonneighbor set is a module with arbitrary internal edges; maximal directed blocks, direct demarking, exact nonnegative correction and hereditary deletion. |

The final technical carrier manuscript was frozen under the scratch name `NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.author.md`. It is published as `research/NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.md` with **identical bytes**. The final main manuscript names that published file and binds its final hash. Earlier author-name/hash references remain only in the explicitly preserved amendment snapshots.

The capacity sources remain empty-path, full-cover single-odd sources in F=complement(G); long cycles are directed modulo rotation only, reversal is distinct, and a transposition counts once. Auxiliary fractional allocations do not alter the symmetric 0/1 weights of the original problem. O retains its original eligibility; actual q>=1 alone is not used to admit new old sources. Every covered new and old row is normalized to one before subsequent residual calculations.

New joint inverse bounds count all old S/C/P source identities in each real column. Different fibers may share those columns, but never get private capacity copies. Modern P/B and outside old rows are retained in the precise current-table formulation. The explicit carrier gives an unbounded transfer domain beyond the eta>=1 clearing rule; no unproved statement about final B novelty is imported.

## 2. Separate mathematical review

Each author manuscript was frozen and hash-checked before a different-context reviewer read it. Reviewers independently checked the displayed mathematics and wrote new targeted diagnostics without importing author implementations. The capacity reviewer treats the main and technical drafts together; the module reviewer treats the independent short branch.

| Review | Report | Executed program and raw evidence |
|---|---|---|
| Actual transport and hub carrier | [review](review_transport/review.md) | [script](review_transport/check.py), [stdout](review_transport/stdout.txt), [hashes](review_transport/SHA256SUMS.txt) |
| Module nonneighbors | [review](review_module/review.md) | [script](review_module/check.py), [stdout](review_module/stdout.txt), [hashes](review_module/SHA256SUMS.txt) |

These are **same-model internal reviews**, not external or independent-model certification. The task is a mathematical manuscript check, not a detector benchmark; there is no claim of a hidden holdout or an all-graph computational certificate. The finite diagnostics supplement the structural proofs and do not establish their unbounded conclusions by extrapolation.

The initial transport review found one P1 boundary error: the bounded-root sufficient condition permitted d=0, making its required output count floor(d^2/2)+d equal zero and admitting an empty S-neighborhood vacuously. The author restricted that sufficient condition to integer d>=1. The initial frozen draft, exact diff and hashes are retained in [amendment evidence](amendment/README.md); review then binds the corrected draft. The e>=432 carrier theorem and module theorem do not depend on this faulty zero boundary. The first draft is not described as defect-free.

The authors' new rational-algebra self-check is preserved separately as [code](author_structure/check_new_structure_algebra.py), [raw stdout](author_structure/new_structure_algebra.stdout) and [hashes](author_structure/SHA256SUMS.txt). It uses Sympy, checks only new rational identities, and is **not** an independent review. Publication verification does not rerun it. The structural author corrected a preliminary nonhub qualification shortcut before the final freeze: nonhub V K need not vanish. The frozen theorem instead processes all actually eligible ancestors using the same S lower bound. No final qualification claim relies on that shortcut.

## 3. Actual diagnostic scope

The transport review analyzes the full residual cut, all S/C/P identities, current-weight compatibility, original Gamma qualification and the eta=0 strategy boundary. Its new diagnostic uses the single carrier parameter e=432 with selected actual ancestors and targets, exact rational identities, the local K5 shared allocation and a mixed residual-chain control. See its report and raw stdout for precisely which slots were enumerated. It does not rerun the old M65/e>=6804 periodic family, the first eight rounds' programs, or a sequence of graph orders. It does not certify all targets or all e by finite computation.

At e=432 the anchor has 850 actual S outputs of each of the two short spectra and raw S row 130475/280332; the selected conservative subsets and the complete inverse identities on eight chosen target controls meet the analytic bounds. The joint K5 allocation has 24 P rows, 20 B rows and 45 real columns, with all rows one and all columns 44/45. The eta=0 control uses L=7 and verifies the actual shared old-I/B-D target. The small residual-chain control tests generic network accounting, including a row labelled as modern P; it is not an additional signed-graph source-domain theorem.

The transport diagnostic ran against the initial frozen draft, again after the P1 positive-threshold correction, and a third time with final hash bindings after the two-phrase F/G terminology correction and one-line dependency synchronization. All three actual processes exited 0 with empty stderr. The second run added the zero-threshold negative control; the third run changed no diagnostic cases. The initial [script and stdout](review_transport_initial/) and [post-P1 package](review_transport_post_p1/) are retained. A finite diagnostic's initial successful exit did not establish the missing d>0 hypothesis. Publication verification reruns only the final public command once.

The module review executes ten named module/boundary templates, with internal X examples P4, C4, P3 plus isolate, paw and two disjoint edges. It checks actual covering path pairs, fixed directed block layers, both inverse maps and the original-graph correction. Across these cases there are 38,541 covering path pairs and 136 directed layers. The same 6,537 A objects are checked at multiple stages; they are not multiplied into independent sample counts. The actual image is T0 minus R, of size 9,509−2,972. Exceptional counts satisfy 4,644−1,672=2,972. A separate four-true-twin control checks 144 direct-demarking objects.

Active negative controls reject the wrong last anchor, vertexwise reversal of a directed block, and retention of an atom-to-atom edge that destroys maximality. A nonmodule C6 example has correction −4 while R=0, demonstrating that the module assumption cannot be silently dropped. A false-twin blow-up of C5 checks the narrower minimal-counterexample quantifier: every complete neighborhood can be nonmodular even when another nontrivial module exists.

The module review records one failed tool launch, `exec-server transport disconnected`, before a process or stdout was created. The subsequent single actual diagnostic process exited 0 with empty stderr. This infrastructure event was not a failed mathematical assertion and was not hidden by editing the diagnostic. Each reviewer report records its exact actual command, exit and stderr scope. Raw stdout files have no added command/exit wrappers.

## 4. Public reproduction and publication checks

From a checkout of this research commit, using Python 3 and Git:

```bash
python3 audit/narayanan01/round9/review_transport/check.py --draft research/NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md --technical research/NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.md --repository-root .
python3 audit/narayanan01/round9/review_module/check.py --draft research/NARAYANAN_01_MODULE_NONNEIGHBORS.md --repository-root .
```

The programs bind manuscript and old-input hashes and allow the continuation baseline or a descendant HEAD. Their stdout avoids machine-specific absolute paths. Hash gates establish input identity; they do not establish mathematical truth.

The separate publication verifier has the public interface:

```bash
python3 audit/narayanan01/round9/verify_bundle/verify_bundle.py --repository-root . --output-dir /tmp/narayanan-round9-publication
```

The output directory must be outside the repository. Before reading candidate release inputs, the verifier checks an independently supplied SHA256 and entry count for [REVIEW_INPUT_SHA256SUMS.txt](REVIEW_INPUT_SHA256SUMS.txt). It executes exactly the two new public commands once, records command/exit/stdout/stderr, and compares their stdout bytes against the frozen reviewer outputs. It protects the exact original target, unchanged Lean source, HANDOFF historical tail, other baseline files and modes, and new relative links. Only three pre-existing missing CRIM links in the immutable historical tail are permitted; no CRIM file is restored.

See the [publication report](verify_bundle/report.md), [verifier](verify_bundle/verify_bundle.py) and [publication manifest](PUBLICATION_SHA256SUMS.txt). The final manifest binds this release and required old inputs, excluding itself to avoid a circular hash. Previous manifests bind their historical commits. The actual new remote SHA and content readback are reported after publication, rather than self-referenced by a commit that does not yet exist.

## 5. Repository and Lean boundaries

[Initial state](initial_state.json) records the exact branch/HANDOFF/main/PR/issue query URLs. Remote and local research HEAD matched the user's eighth-round baseline, HANDOFF bytes agreed, and the initial worktree was clean. The issue query returned 20 entries without a newer relevant item; #20 remained latest and had no comments. No issue comment/closure, PR change or external contact was made.

Only HANDOFF, Narayanan STATUS, three new research manuscripts and this round's evidence change. The root STATUS, all previous proof/evidence bytes, main, CRIM, Draft PR #5, Lean, Lake and workflows are untouched. The HANDOFF historical tail remains exactly 16,619 bytes with SHA256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`.

`Narayanan01.lean` remains SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`. The compiled scope is still the historical round-1 count/weight/matrix correspondence and n=1 boundary. The exact all-n conjecture is a Prop definition, not a theorem. No Lean/Lake compilation or CI run occurred in round 9; #20's evidence gap remains explicit.

First-round original-source verification, the squared-weight distinction, exact public literature/GitHub searches and negative-search limits remain retained. No new broad search or priority claim is made; not finding an answer is not evidence that none exists.

## 6. First remaining obligation

Normalize every newly admitted row and retain the full joint domain. After the round-8 operations and all applicable round-9 actual T2 transfers, first locate a B whose **actual** row remains below one. Then prove the main draft's full residual cuts using other actual I/all-even columns, modern rows and shared two-odd columns, or construct a recoverable full alternating flow. If external old edges were previously amplified, use the complete current c_Z rather than silently reusing the raw bound.

The eta=0 source proves that universal clearing exclusively through original S/C/P cannot work. It does not establish a deficient final B or a global Hall obstruction. Its alternative I exits are a concrete next probe only after the neighboring B's actual status is established. The new eta<1 transfer domain and the repaired round-8 periodic family should not be recycled as gaps.

General low Psi/Theta, other odd lengths, multiple odd sources, nonempty paths, K4–bridge–triangle and general nonmodule corrections remain separate open obligations. This is a continuation checkpoint for the original problem.

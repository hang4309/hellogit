# Narayanan 0/1 — round 10 evidence

Date: 2026-12-02 (UTC+8). Research branch: narayanan-01-20261201.
Read/continuation parent: 3364154a936ea237b5edb4309e5bc7293f2cc3a7.

## 1. Result and scope

The arbitrary-graph inequality is still unfinished. This bundle supports four paper manuscripts:

| Manuscript | Exact accepted scope | SHA256 |
|---|---|---|
| [Eta-zero D carrier](../../../research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md) | Every odd L>=5 belongs to the specified eighth-round covered domain; pre-insertion reference table only | b83cdb161e7c73e31001245ad50d287101a8ce7caa57adfd12c71514eee355e4 |
| [Eta-zero J bookkeeping](../../../research/NARAYANAN_01_ETA_ZERO_J_BOUND.md) | Complete inverse identities; original Xi>1 for every odd L>=35 | eb8244c077cff896168df6521fa1252cb7bf00cb1f9dad7b2c99a5811f066304 |
| [Mixed fiber budget](../../../research/NARAYANAN_01_FIBER_RESIDUAL_BUDGET.md) | K5 local coverage iff full outside occupation <=1; arbitrary-support sufficiency and conditional partial release | 32296ac3214287e0f096e330fe75f03aa16dbbd3628e6ab7a805130334cbe128 |
| [Near-complete theorem](../../../research/NARAYANAN_01_NEAR_COMPLETE.md) | n>=24 Delta(complement G)+4 gives strict inequality for noncomplete G, with a quantitative positive gap | 3e2d0241142cf7267326d4607d8d57b1c4b697e9277d1a856fb3d61fdd079d32 |

The mixed-budget theorem does not supply an ambient graph with a genuinely post-all-rules deficient B source, nor a full unrestricted residual-cut proof. The single-column occupation model with Lambda=329/330 is explicitly artificial, although its local incidence relation is real. The bridge carrier is already covered, not a conjecture counterexample. The near-complete theorem covers every cycle/path type inside its graph-degree hypothesis, not just empty residual paths.

## 2. Role-separated review and actual amendments

Authors, fresh-context mathematical reviewers, and the final publication verifier are separate roles. All are internal same-model agents, not external peer review or independent-model certification. Author diagnostics are never substituted for independent review or Lean verification.

### Carrier

The original D draft hash was e695ec5f5cd9d0f72b1d901e9951b35736cafcf8e782d4da8cb30dacaaa9d4a2. [Initial review](reviews/bridge/REVIEW.initial.md) found P1: a pre-insertion D surplus was described as if it applied after some same-fiber B-D rows were already present. Reducing the remaining inverse degree does not remove those existing charges.

The [author revision](bridge/D_revision_v1_to_v2.zero-context.diff) fixes f7 -> once-priority f_ref -> simultaneous whole-fiber insertion, confines ell/tau to the reference table, and removes the unsupported arbitrary-current-table shortcut. The original full author freeze remains under bridge/frozen-v1. The J manuscript was mathematically unchanged.

[Final carrier review](reviews/bridge/REVIEW.final.md), SHA256
1d997468f91ec085e981e661fd0ae5f79c9ef7a495b373e6775f830f5a2952be,
accepts the corrected scope with no remaining P0/P1. Its independently reconstructed operations use only the named boundary witnesses L=5,7,9 and threshold witness L=35, not a graph-order sweep. The Xi values at the three small witnesses are calculation evidence only.

A revision byte-check initially demanded that GNU diff and the author's diff have identical hunk grouping. That checker failed; the code and error are preserved. The corrected checker applies the author's exact patch to v1 and recovers v2 byte-for-byte, then verifies unchanged mathematical sections. This was a mechanical-check assumption error, not a mathematical counterexample. No mathematical diagnostic was rerun after the scope-only revision.

### Near-complete theorem

The [combinatorial author draft](dense/DENSE_COMPLEMENT_COMBINATORIAL_DRAFT.md) was frozen as conditional on Lemma L, with hash 1adf607d9f5d39efc3d9fa85401cdc812eb495c7e537167b197f48f71e32f8ab. The separately derived [probability lemma](lll/LLL_TECHNICAL_REVIEW.md), hash 0ade0d20ec9e9b5b59345e4ed98b2c14fa48acb5bf9fc66f9dd02022e639f17d, supplies that dependency. Its title reflects an independent check of the user-supplied probability candidate, not a certification of the entire author's proof.

[Joined review](reviews/dense/DENSE_JOINED_INDEPENDENT_REVIEW.md), hash
83c501044761822f12cdae11d00b788420de29cf8928a1e1de15b4316de2e931,
independently accepts the complete chain. [Integrated-artifact review](reviews/dense/INTEGRATED_REVIEW_ADDENDUM.md), hash
b66320651674a389084796f336ee0240405dfb69b730c4811b600abda06145b9,
checks the actual final manuscript and source mapping. A P2 closing-scope ambiguity was fixed; integration/frozen-v1 and the exact scope diff are retained. It was only that paragraph, not the proof or constants.

The independent diagnostic checks seven fixed signed-identity constructions, insertion-history recovery, and a fixed canonical-event negative-dependency model. It catches the intended failures of dropping H(empty)=1 and ignoring image conflicts. It is not a graph-order table, an all-graph proof by computation, or a rerun of prior-round suites.

### Mixed budget and partial release

[Independent budget review](reviews/cut/REVIEW.md), hash
36104bb3794871460f1e51c3208e5a42da920ad280a50588ce9324b1c7701768,
accepts the stated conditional local theorem. The initial empty-source-fiber ambiguity was P2 and is resolved by omitting such fibers; the original author version is retained in cut_extension/frozen-v1.

Independent code checks exactly one fixed K5 incidence relation, its 45 leave-one-column matchings, concentrated/nonuniform artificial occupations, a deficient local-only capacity control, and an abstract partial-release control with shared old alternatives and retained modern mass. These are diagnostics of the new identities, not ambient graph enumeration or proof of original-Gamma realization.

## 3. Reproduction and record boundaries

From the repository root, the publication verifier executes these three public commands and preserves its own raw stdout, stderr and exit status:

    python audit/narayanan01/round10/bridge/arithmetic_diagnostic.py
    python audit/narayanan01/round10/dense/arithmetic_diagnostic.py
    python audit/narayanan01/round10/cut_extension/local_capacity_diagnostic.py

The first two are exact rational transcription checks. Their publication stdout must byte-match the frozen author stdout. The third constructs one fixed five-point K5 relation and checks three artificial occupation patterns; the publication verifier records a fresh execution. The cut author's first raw stdout was in its tool transcript, not an on-disk raw-output file; it is not reconstructed or presented as an original file here. Its source and factual scope note are preserved.

Additional author/reviewer commands, outputs and metadata are retained under their respective directories. No previous-round diagnostic suite is rerun. None of these commands runs Lean, Lake or CI. The near-complete proof, the unbounded carrier argument and the mixed-cut proof are analytic, not conclusions extrapolated from those commands.

The initial root tool invocation after a context handoff had an exec-server transport disconnect, before creating its intended processes; the ordinary retry succeeded. This failed tool startup is not counted as a successful command or a mathematical test. A later README-writing call had a JavaScript syntax error before its shell process started; the corrected call wrote the intended text. Neither is recorded as mathematical verification.

## 4. Sources and targeted search

[Targeted prior-art record](lll/TARGETED_PRIOR_ART.md), web_search_log.json and github_search_log.json preserve 16 exact Web query strings and 8 GitHub queries, result URLs, reading ranges and limitations. The Lu–Székely canonical-event method and product bound are explicit prior art. A precise existing near-complete Narayanan comparison was not located in that bounded search; this is not an originality claim or evidence that nobody has solved it. The original MFO/REU audit is retained from round 1 and not repeated.

The author PDF and rendered source pages were inspected locally. Their full bytes are not republished. The URL/version/hash data remain in lll/source_manifest.json and packaging_map.json. Files named SOURCE_LOCAL_CHECKSUMS preserve exact original local manifests, including omitted third-party inspection artifacts; they are historical scope records, not assertions that all those source files are included in this repository. The current repository publication manifest covers only files actually delivered here.

## 5. Publication and protected state

Only HANDOFF.md, research/NARAYANAN_01_STATUS.md, the four new manuscripts and this round-10 evidence directory are changed. Initial remote state and exact read-only query URLs are in initial_state.json.

Protected baselines:

- main: f82d7321cad795548e12c22adcfe503092250e91.
- Draft PR #5 head: e9800af1bcff47dffb8afcf181f580f859370f96; open, draft, unmerged.
- Narayanan01.lean SHA256: 7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.
- Exact target section SHA256: 412cf135f604887d8a17df259c55d8373bdd1a1290cd89d3c7ca920970d81588.
- Historical main HANDOFF tail: 16619 bytes, SHA256 1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4.

No CRIM restoration, issue comment/closure, external contact, PR mutation, Lean/Lake execution or CI execution is part of this round. Issue #20 remains an evidence/configuration gap; no new Narayanan CI success is asserted. All four new manuscripts remain unformalized.

The fresh publication verifier is bound to REVIEW_INPUT_SHA256SUMS.txt. Its report and actual command records are delivered under verify_bundle. PUBLICATION_SHA256SUMS.txt then binds the final delivered files, including the verifier's evidence. The final remote commit is read back and reported after publication; this file does not invent its future SHA.

## 6. Direct continuation

For a truly remaining B, first measure the complete actual pool charge after whole-row removal of selected modern sources and original eligibility filtering. If it is at most one, use the mixed matching construction. Otherwise seek a shared release of at least H_pool-1 or genuine nonlocal modern capacity, using full c_Z and current I proportions. The arbitrary-graph conjecture and the complete mixed residual-cut obligation remain unfinished.

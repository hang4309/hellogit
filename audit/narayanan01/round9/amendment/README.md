# Transport manuscript amendments: positive threshold and graph notation

The first frozen main draft had SHA256 `864abff5b1809527716467b2a732e0b18b387acc97bb0f9348838b2abc6998d9`. It is retained verbatim as [flow_initial.md](flow_initial.md), solely as the historical review input; its bounded-root sufficient condition is superseded.

Independent-context review identified one P1 error in section 4.3. If d=0 is permitted, D_d=floor(d^2/2)+d=0. A genuinely eligible old source with no S output then satisfies the stated output-count hypothesis vacuously but has replacement row zero, not at least one. The chordless-cycle-plus-three-transpositions construction in section 7.1 supplies such a source. This is an actual logical boundary defect in the initial statement, not an infrastructure failure or merely a finite diagnostic discrepancy.

The author first amended only three lines in section 4.3: explicitly take an integer d>=1, explain that D_d>=1, and repeat the same positive-integer parameter in the source-count sufficient condition. The exact change is [positive_degree.patch](positive_degree.patch), giving the preserved [post-P1 manuscript](flow_after_p1.md), SHA256 `f27680391cd36424f5433d8a908fdb142d79208ba0fc61cb38851bc78b24dcfc`. All other bytes were unchanged in this first amendment.

The e>=432 theorem never used the invalid d=0 boundary. The module manuscript is unchanged throughout.

The transport reviewer independently checked the new hash and exact diff, added a zero-threshold control and executed the corrected diagnostic. The [initial diagnostic evidence](../review_transport_initial/) and [post-P1 four-file package](../review_transport_post_p1/) are both retained. A successful finite diagnostic on the initial input did not erase the independently discovered P1 error.

A subsequent root reading found two imprecise graph labels in the technical manuscript: the eight hub-to-S pairs are **missing F edges, equivalently existing G edges**, the quantity used in the original P lower bound. The technical author changed only those two phrases; formulas, counts and arguments were unchanged. [technical_initial.md](technical_initial.md) retains the prior SHA256 `036c81272dc8c1c23ea2b6d33e6a02ba33e05518b713edfa8fb9e6c458a49b9e`. The exact [terminology diff](F_missing_terminology.patch) gives the published technical SHA256 `7d03c74b21428013f98087335bf85264ab3680cfe71771c3aa40546ae1d17d16`.

The main manuscript then synchronized its technical dependency hash and published filename in one line, as shown in [dependency_sync.patch](dependency_sync.patch). The final [published main manuscript](../../../../research/NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md) has SHA256 `1f87e3ada9098f3c93f3fb11f7a2424a0fe0a6c3c15df708121378d1e348ad9e`.

The reviewer limited this last review to the exact differences and the F/G interpretation, then reran the unchanged diagnostic cases once with the final hash bindings. See [the final review](../review_transport/review.md) for all three actual executions and their outcomes. The final public diagnostic is the version executed once more by the separate publication verifier. No additional graph parameters or old tests were introduced.

The root HANDOFF, Narayanan STATUS and evidence index use the corrected positive-integer condition and disclose the amendment. This is same-model internal review, not external certification or Lean verification.

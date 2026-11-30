# Independent review: direct M6,7 merge

## Scope and source binding

Role: independent mathematical Reviewer; no repository edits or drafting of the correction.

Repository HEAD was verified as `58318f773fc9d1d340ce6a120122b224ab9d7089`. Each source hash below was computed before that source's contents were read. Subsequent `git diff --exit-code` calls against that HEAD for these exact files returned exit code 0 and no output.

| Source in `research/` | SHA-256 |
|---|---|
| `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md` | `4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1` |
| `CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| `CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md` | `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd` |
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |

The mathematical review used the three Q notes and the cited basic composition move rule. No SG evaluator, recursive game search, parameter sweep, old test, or reproof of an input lemma was used.

## Mathematical conclusion

The proposed one-step exclusion is sound. In the eight-coordinate child

\[
M_{6,7}=(1,1,1,1,d,2,1,1),
\]

coordinates 5 and 6 are adjacent. Their legal adjacent merge gives exactly

\[
(1,1,1,1,d,2,1,1)\longrightarrow
(1,1,1,1,d+2,1,1)=X_{d+2}(4,2).
\]

Here `M6,7` names the first move from the original nine-coordinate parent; the reply merges positions 5 and 6 of the resulting child. There is no decrement, deletion, normalization, or intervening move in this reply. The adjacent-merge rule is explicitly stated in Section 2 of `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md`.

The old base theorem, Section 4 of that same note, states `G(X_t(4,2))=2` for odd `t>=5`. Substitution `t=d+2` therefore proves the exclusion for odd `d>=3`, including every parameter in the original reduction's odd `d>=5` domain. The endpoint theorem in `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1), combines its `t=3` case with the old theorem to give the target value for odd `t>=3`; it extends this isolated direct-merge exclusion to every odd `d>=1`.

Thus the maximal domain supplied by these cited target theorems is positive odd `d`, with the old theorem alone already sufficient for odd `d>=3`. The endpoint theorem is not needed for the ledger correction. No even-`d` claim follows from these inputs. Since an option has SG 2, the child's SG cannot be 2. No exact SG value for the child is established.

## Ledger consequence and original-record defect

For the original reduction domain, odd `d>=5`, the complete eighteen-child list and the other established rows are unchanged. One previously listed obstruction closes: the tally becomes **15 closed / 3 open**. The remaining exclusions are exactly the three previously listed rows

\[
G(2,1,1,d,1,1,1,1)\ne2,\quad
G(1,2,1,d,1,1,1,1)\ne2,\quad
G(1,1,1,1,d,1,2,1)\ne2.
\]

They are `M1,2`, `M2,3`, and `M7,8`, respectively. The existing zero and one witnesses remain available, so the conditional mex equivalence reduces to these three exclusions on the same odd `d>=5` domain. This does not prove the parent value.

**P2 reporting defect in the original record:** its 14/4 progress account omitted an elementary edge already supported by its own v=2 base input. Its statement that this particular child remained unresolved was therefore too conservative. The recorded candidate reply through `A meld J_d(0,0)` is unnecessary; no J value has to be proved. Neither a general J theorem nor an E/R theorem follows from the direct merge. The old 11-child elementary/old-input subtotal increases to 12 if that subtotal is restated.

The stronger isolated-child domain does not extend the full eighteen-child reduction to `d=3` or `d=1`; its other inputs retain their existing domains. The full `u=4` strip, general even-even X5, general Q exclusion, exact Q=3, staircase result, and the separate even-`u>=6,v=0` witness gap are not settled.

## Review status

The frozen draft `/workspace/scratch/261f044369bd/q_m67_correction_draft.md` was hashed before reading. Its actual SHA-256 matched the supplied value:

`045a79072ae127149fe7a77ac4df335294aeb353c9fac3d69070305fd89bbe74`.

**Verdict: approve this exact frozen correction draft.** Its symbolic move, odd-`d>=1` isolated-family theorem, old-theorem-only odd-`d>=3` support, unchanged odd-`d>=5` ledger domain, old subtotal 12, total 15, three remaining rows, and stated research boundary agree with the independently checked sources. No P0 or P1 finding was found in the correction draft. The historical P2 reporting defect is identified above.

This verdict binds the frozen proof draft; repository edits implementing it are outside this review.

## Final artifact binding

Without reopening the mathematical review, the final artifact `/workspace/scratch/261f044369bd/q_m67_correction_final.md` and its public copy `research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md` were hashed before comparison. Both match the supplied SHA-256:

`ea15228d5ef25c17dc8f8ffde8f9797dc8173fea3d9c8fb65db2ac6bdcc0fb9d`.

The approved draft was also rehashed and still matches `045a79072ae127149fe7a77ac4df335294aeb353c9fac3d69070305fd89bbe74`. An exact unified diff from that draft to the final artifact shows precisely one changed line:

```diff
-**Status:** symbolic proof draft for independent review.
+**Status:** proved by one legal merge and the established v=2 base.
```

The prior approval therefore binds this final note and its byte-identical public copy. No further mathematical checks were performed. The previously recorded P2 finding about the original reporting omission remains in force; this binding does not replace it with a zero-findings claim or certify other repository edits.

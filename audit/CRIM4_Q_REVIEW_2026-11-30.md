# Q-only audit before resuming the four-left-one base

**Date:** 30 November 2026 (UTC+8).  
**Reviewed research head:** `06c127f867f866950712377ec5a25139c9a8f7f0`.  
**Branch:** `crim4-staircase-sg-20261129`.  
**Scope:** verify the current handoff and applicable audit findings, repair the
confirmed CRIM issues, then continue only the Q proof. No changes to `main`,
other research branches, verification programs, or workflows.

## 1. Live repository and notification evidence

- [PR #5](https://github.com/hang4309/open-math-research/pull/5) was read at the
  stated head: open, Draft, unmerged, and not mergeable. No base synchronization
  or merge is part of this work.
- The latest public audit overview,
  [issue #14](https://github.com/hang4309/open-math-research/issues/14), reviewed
  CRIM at `7777355`. It does not independently certify the later two-left-one
  and four-left-one proof notes. Its finite SG checks are not infinite proofs.
- The connected personal mailbox was checked read-only, including archived,
  spam and trash search scope. The project search returned 15 GitHub Actions
  failure notices (13 CRIM, 2 OEIS), and no audit-issue message body. No work
  mailbox was accessed. The mathematical audit findings below come from the
  public issues, not from an invented email audit.
- The latest such email corresponds to historical
  [run 46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849)
  at `2f51b49`. Its job log fails on
  `assert set(WITNESSES[(a, b)]) == {0, 1, 2}` in the odd one-domino base
  checker. This is the already documented overly strong witness-key assertion;
  no fresh mathematical counterexample is supplied by that notice.
- The latest completed research-branch finite-check run found in GitHub,
  [46291772192](https://github.com/hang4309/open-math-research/actions/runs/46291772192),
  succeeded at `6316eec00f5549f25352acb47615f04d34289a6a`.
  All its finite-check steps completed successfully. The reviewed head
  `06c127f` itself had zero check runs. These statements must not be shortened
  to "the latest mathematical proof passed CI."

## 2. Confirmed corrections in this branch

### Issue #12: a restricted sufficient condition was written too narrowly

[Issue #12](https://github.com/hang4309/open-math-research/issues/12) is correct.
The source is Bašić, Gottlieb and Krnc,
[*CRIM: A Natural Game on Integer Partitions*, arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1),
Definition 3 and Theorem 3. The definition was read in the
[available full text of the original paper](https://www.researchgate.net/publication/407114819_CRIM_A_Natural_Game_on_Integer_Partitions).

For `R^v_(v+2,v+2)`, the rank is zero, both dimensions are at least two,
and at odd `v` the additional condition is `v < v+1`. Thus the middle
square is balanced for every `v>=0`. The source theorem covers the
displayed decomposition of `Z_R` when `u,w` are even and `v` is arbitrary.
The four affected statements in Section 8 of the staircase proof plan
are corrected; Section 9 already had the right domain.

**Classification: P2, scope/documentation correction.** The older assertion
was a true restricted subcase, not a false positive-nimber theorem. This
repair claims no new P/N result and does not solve a positive SG obligation.

### Issue #9: mathematical delimiters and raw commands

The formatting defects in
[issue #9 and its follow-up](https://github.com/hang4309/open-math-research/issues/9#issuecomment-7260689524)
are present at the reviewed head. The affected old sections of the Q note,
positive-nimber plan and one-domino base table now use inline code and ASCII
operators. Six later display formulas in Q Section 8 also had standalone
single-dollar delimiters; these are normalized to double-dollar display
delimiters without changing their mathematics.

**Classification: P2, presentation correction.** After delimiter/operator
normalization, all three complete files have the same identifiers, numbers,
operators and prose as before. The issue's residual-command check now finds
zero lines, and `git diff --check` reports no whitespace errors. None of the
finite SG programs was rerun for this formatting change.

## 3. Independent review of the current symbolic dependency

Before reading the four-left-one note, its SHA-256 was recomputed and
matched the handoff:

```text
2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e
```

A separate reviewer, not the author of the current follow-up draft, checked
Parts I--IV and their necessary prior inputs. The review covered the prefix
contractions and even spill, the actual `U_2`, `V_2`, `W_3` boundary replies,
the independent `S_5` row base, the `c=2` row witness, the `d=3` rectangle
argument, and the `q=1` suffix response. It found no P0/P1 defect in those
claims. A separate mechanical transcription check verified 26 symbolic
complete-option tables, 12 prefix-contraction identities in both deletion
orders, and 18 explicit reply moves; it did not compute SG values or sweep
parameter values.

The accepted conclusion remains exactly the existing equivalence

$$
[\forall q\ge0,\ G(1^4,4,1^q,0,1)=2]
\iff G(1^4,3,0,1)\ne2.
$$

At this audit checkpoint the right-hand side is still unproved. The review
does not certify it, the full even-even `X_5` lemma, or exact `Q=3`.

## 4. Findings deliberately left open outside this task

- Issues [#6](https://github.com/hang4309/open-math-research/issues/6) and
  [#7](https://github.com/hang4309/open-math-research/issues/7) are closed;
  the current texts retain the corrected threshold and separate total-five
  base. Their existing computations are not repeated.
- Issue #9's repository-name and MNS CI-reference cleanup remains outside
  this Q-only correction. This partial repair is not a basis for closing
  the whole issue or issue #8.
- [#10](https://github.com/hang4309/open-math-research/issues/10) concerns
  Gupta coefficients; [#11](https://github.com/hang4309/open-math-research/issues/11)
  concerns Lean CI hardening; [#13](https://github.com/hang4309/open-math-research/issues/13)
  concerns an old OEIS branch. Their requested changes to `main` or other
  branches are not authorized by the present Q-only instruction and are not
  represented as fixed here.

No issue was closed or commented on. The documentation-only correction
commit skips the existing finite-SG workflows; no new CI certification is
claimed. New Q proof results, if obtained, must be stated and reviewed
separately from this audit.

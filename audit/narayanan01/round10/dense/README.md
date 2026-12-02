# Round 10 dense-complement author branch

This directory contains a conditional paper-style proof for the strict inequality

\[
 \operatorname{per}(I+\operatorname{Adj}(G))>H(G)
 \quad\text{when}\quad
 d=\Delta(\overline G)\ge1,\quad n\ge24d+4.
\]

The signed identity, anchored cycle counts, insertion recovery, small-support estimate, and full-support tail estimate are proved in the draft. The uniform Hamilton-list lower bound

\[
 H(\overline{F_0})/N!\ge\exp(-4d)
 \quad(N\ge24d+2,\ \Delta(F_0)\le d)
\]

is explicitly unproved here and assigned to a separate branch. The final theorem must not be presented as unconditional on the strength of this file alone.

The combination leaves the exact positive relative margin \(1265/39936\). Complete graphs have equality directly.

## Files

- DENSE_COMPLEMENT_COMBINATORIAL_DRAFT.md: full author-side derivation with the unproved dependency isolated.
- arithmetic_diagnostic.py: exact rational transcription diagnostic only.
- run_arithmetic_diagnostic.py: runner preserving raw stdout, stderr, command, timestamps, and exit code.
- arithmetic_diagnostic.rawstdout.txt and arithmetic_diagnostic.rawstderr.txt: the actual run output.
- arithmetic_diagnostic.run.json: actual-run metadata.
- SHA256SUMS.txt: frozen hashes of the draft and evidence files.

## Public reproduction

From this directory, run python3 arithmetic_diagnostic.py. This prints exact rational values only. It does not enumerate graphs or verify a local-lemma argument.

For a new recorded run, run python3 run_arithmetic_diagnostic.py; this replaces the run-specific stdout, stderr, and metadata, so a reviewer should preserve the original frozen evidence before doing so.

## Provenance and limits

Source HEAD: 3364154a936ea237b5edb4309e5bc7293f2cc3a7.

Source reads: the latest HANDOFF.md prefix and the exact identity/conventions in research/NARAYANAN_01_COMPLEMENT_CANCELLATION.md; necessary context from research/NARAYANAN_01_ODD_SPLIT.md was read without rerunning prior results.

Only the assigned scratch directory was written. No repository file, remote, issue, pull request, main branch, CRIM file, Lean file, CI configuration, or external message was changed. This is an author artifact and not an independent-review verdict.

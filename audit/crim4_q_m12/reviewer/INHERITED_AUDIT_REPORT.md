# Q / M12 continuation: inherited audit boundary

Fixed public input: `e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.
Reviewer role: independent review only; no proof drafting, repository edits,
publication, old-checker execution, SG evaluation, parameter sweep, or CI run.

## Findings

### P1 — root HANDOFF publication/continuation gap

At the fixed commit the actual root `HANDOFF.md` still describes the older
eight-closed/ten-open checkpoint and treats `I_d=(1^5,d,1)=1` as a possible
sufficient input. In the same commit, Q Section 23 and the accepted central
application prove D7 closed for odd `d>=5` and refute `I_d=1` for odd `d>=3`.
The updated handoff exists only as
`audit/crim4_q_five_left_even/HANDOFF.template.md`; its commit placeholders
are not substituted into the root restart file.

This is a concrete continuation hazard, not a new mathematical counterexample.
The new root handoff must report the accepted D7 domain correctly, preserve the
`d=3` exception, identify `I_d!=1`, and accurately state any newly accepted M12
progress. The historical tail must remain byte-identical to its accepted
17,004-byte object. An accurate root handoff is required before publication
can be called complete.

### Existing public document issues in Q scope

* Issue #9's Q-note, positive-nimber-plan and one-domino formatting requests
  are already reflected at this HEAD. The early prose and tables use the
  required code/ASCII notation. A block-aware prose scan finds no remaining
  raw LaTeX command or duplicate-parenthesis defect outside code/math.
* Issue #12 is already reflected: the middle square is balanced for every
  `v>=0`, the outer staircases need even `u,w`, and the odd-side restriction
  is explicitly `v<v+1`.
* Issue #15 is already reflected in the research-branch root handoff:
  198 inline backticks, even total, no odd-count lines outside fenced code.
  This does not certify repairs on `main`; that branch is outside this task.
* The public issue #11 comment concerns the separate Lean CI validation
  mechanism. It supplies no new Q proof defect. No Lean work is included here.

No inherited P0 mathematical defect was identified in this scoped review.
This is not a new review of every old theorem: the already accepted proof
boundary was reused and its byte bindings checked.

## Accepted source identity and domains

The four frozen and four published manuscripts in
`audit/crim4_q_five_left_even/proof_bindings.json` match their claimed SHA-256
values exactly. In particular the accepted interface and central-application
objects are unchanged. Reading their domains confirms:

* `G(X_c(5,1))=1`, `G(X_c(5,2))>=3`, and `G(X_c(6,2))=1` use even `c>=4`.
* Original D7 closes for odd `d>=5`; `d=3` would require `c=2` and is not
  included.
* For the selected parent `X5(6,2)`, the remaining exclusions at the input
  checkpoint are `D3,D4,D5,D6,D8,M12,M23,M34,M45`.
* The first-merge equivalence remains an accepted independent conditional
  theorem: `G(2,1^4,d,1,1)=1` iff `G(2,1^4,d,1)!=1`, odd `d>=3`.
* The refutation `G(I_d)!=1` by itself proves neither side of that equivalence.

The actual root and reviewed-template historical tails agree exactly:

```text
bytes: 17004
sha256: a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45
```

## Actual new checker execution and retained diagnostic correction

`check_inherited_documents.py` reads only fixed git blobs and standard-library
text/hash operations. It does not import any repository mathematical program.
The successful v3 execution had process exit 0 and empty stderr; its complete
observations are in `inherited_documents_observations_v3.jsonl`.

The first checker version ended with process exit 1. Its line-start-only
display-math parser, following the structure of issue #9's diagnostic,
misclassified two valid `\\qquad` lines inside the displayed formula at
Q Section 23.2. Version 2 retained this observation while allowing the remaining
byte/document checks to run. Direct inspection showed that preceding valid
multiline equations close with `$$` after text, which that simplistic parser
does not recognize. Version 3 masks complete `$$...$$` blocks across lines
before scanning prose and reports no defect. No manuscript was changed to
make the diagnostic pass. Versions 1 and 2 and their actual observations are
preserved; the initial exit-1 tool output was:

```text
Traceback (most recent call last):
  File ".../m12_review/check_inherited_documents.py", line 61, in <module>
    assert not defects
AssertionError
```

The v1 output file was empty because the script printed its aggregate only at
the end. Later versions print observations immediately as well. This is a
checker diagnostic failure, not evidence against an inherited mathematical
claim and not an old certificate rerun.

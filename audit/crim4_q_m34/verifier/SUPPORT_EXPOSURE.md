# Auxiliary-verification exposure and provenance record

## Role and inputs

This verifier was a separate fresh-context agent. It received the parent
task naming the four exact auxiliary families, T exclusion, fixed accepted
commit, allowed one-step/affine/DFA methods, prohibitions, and the expected
auxiliary-manuscript hash. It read the adversarial-spec-verification skill.
The task-specific prohibition on old program execution overrides that
skill's generic suggestion to rerun an author's public self-test.

The new mathematical input was only:

`/workspace/scratch/ed9e1de5dec9/m34_support_author/frozen/CRIM4_Q_M34_TERMINAL_SUPPORTS.md`

Its SHA-256 was checked as
`4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25`
before reading. The verifier then kept a byte-identical local snapshot.
The manuscript itself contains its proposed tables, source hashes,
dependency statements and proof claims; those were treated as claims to
check, not as machine evidence.

## Accepted-source access

Five files were fetched by `git show` only at
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`. Hashes matched the manuscript's
accepted-source list before content inspection. `accepted/source_hashes.json`
records the names, commit and verified hashes.

Static Markdown exposure included the composition rules; the positive
auxiliary lemma document (the directly relevant Lemma 1, Corollary 1.1,
Theorem 3 and some adjacent accepted text); the first-left-merge document
(including its §2 exact B2 proof and adjacent accepted text); and the
six-left first-merge document, including its §7.2 exact H proof and that
document's historical context. A batched tool display was truncated, so
only the directly needed first-left-merge section was subsequently
displayed again. No claim here rests on an unseen truncated section.

The old Python file was processed with AST parsing only. Access was limited
to the data values of its two top-level assignments TRANSITIONS and
ACCEPTING; no old definitions, assertions, verification logic, outputs or
test routines were run or used as evidence. The accepted program's bytes
are retained solely as the hash-checked source of those two constants.

## Excluded exposures and actions

The verifier did not read another new author file, author checker, author
execution output, author provenance package, or any new Reviewer file or
verdict. It did not read a new original-M34 main manuscript during this
auxiliary pass. The parent was sent progress messages stating scope and
observed counts; no new author/reviewer result was received before this
report was sealed.

The verifier wrote only below
`/workspace/scratch/ed9e1de5dec9/m34_fresh_verification`.
It did not edit the repository, issue a review comment, send email, publish,
start CI, call a network research tool, or execute old mathematical code.

## Execution accounting

The frozen mathematical/AST programs were executed three times in total:
one failed constant-extractor attempt, the successful revised extractor,
and one complete support-verifier run. Each has its own immutable raw
stdout, raw stderr and metadata with source and output hashes. There was
no rerun of the successful support checker and no hidden parameter sweep.

Routine infrastructure operations were the initial hash read; directory
creation; `git show` source acquisition and hash comparison; copying the
already verified manuscript into this verifier's area; static text display;
writing new verifier/report files; and freezing/sealing them. These are
filesystem/integrity operations, not SG or game exploration.

The failed extractor v1 and its logs remain preserved. A new v2 source was
created rather than changing the frozen v1 bytes. The mathematical verifier
v1 was frozen before execution and produced its ledger on its only run.

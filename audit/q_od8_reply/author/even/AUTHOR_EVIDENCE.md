# Author evidence for the O-D8 even left reply

This is the author's execution record. It does not provide independent review or acceptance.

## Frozen mathematical result

`CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md` has 7,725 bytes and SHA-256
`a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4`.

The manuscript proves `G(2,0,0,0,c,0,1)=2` for even `c>=4`. Hence, for odd `d>=3`, the actual move
`(2,0,0,0,1,d,0,1) --M56--> (2,0,0,0,d+1,0,1)` excludes value two from that source. This source is the D2 child of `(2,1,0,0,1,d,0,1)`.

The note makes no assertion at `c=2`, for odd `c`, about the exact value of E, or about closure of O-D8. It does not depend on another current author's R2 or V result.

## Actual manuscript-bound run

Exactly one manuscript-bound author run was executed for this frozen mathematical file. The run completed on 2026-11-30 from 21:52:09.325704 UTC to 21:52:09.393187 UTC, with exit code 0. `author_run01/execution.json` records the actual command and timestamps; `stdout.txt`, `stderr.txt`, and `observations.json` preserve the actual streams and observations. Standard error is empty. No failed manuscript-bound run preceded this one.

The actual command, using the then-selected interpreter, was:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python /workspace/scratch/41e6a1a96562/draft_od8_left/author_check.py --repo /workspace/scratch/41e6a1a96562/open-math-research --manuscript /workspace/scratch/41e6a1a96562/draft_od8_left/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md --output-dir /workspace/scratch/41e6a1a96562/draft_od8_left/author_run01
```

The execution wrapper measured the mathematical file, `author_check.py`, and `affine_author.py` before and after execution. All three byte hashes were unchanged. Subsequent packaging reread those hashes and checked them against the recorded before/after values; it also checked both captured stream hashes. The program itself binds to the frozen manuscript SHA above.

| Input | SHA-256 |
|---|---|
| `author_check.py` | `9e7496f7eac0f87c5b23fe14364d65efb3f2cfc308c7b372051e727fb451ec2f` |
| `affine_author.py` | `cab24eeaa035be8f38374d3ab2393ef3a7d2d678f8991349252882fb3b9539c2` |
| mathematical manuscript | `a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4` |

The program hashes and reads seven repository sources using explicit `git show` at accepted pin `e223fab2ac62853f5fba48fcc040e4f5ea14294a`. Actual source commands, byte counts, and hashes appear in both `r_even_source_hashes.json` and the run's `observations.json`. Repository HEAD need not equal that pin. The literal automaton transition dictionary is parsed as data with AST; the old repository program is neither imported nor executed.

## Scope and observed counts

| Item | Actual current count |
|---|---:|
| Complete named one-layer source tables | 1 |
| Raw legal source operations | 10 |
| Distinct child rows | 6 |
| Exact full-domain child-row collision comparisons | 15 |
| Child DFA seed / EE / suffix profiles | 6 |
| Imported exact old positive contracts | 5 |
| Actual value-two proof reply edges | 4 |
| Orientation plus derived source-exclusion edges | 2 |

The six child rows, in manuscript order, produced final DFA states `[5,5,5,5,5,2]`. These DFA observations classify only the final drop row as P0. The corresponding mathematical certificates are `[not 2, not 2, 1, not 2, not 2, 0]`. The four exclusion rows use actual legal replies to exact old value-two families. D7 uses the exact old S value-one contract, and drop supplies zero. Together these give the manuscript's mex certificate of two.

The actual lower seed is `c=4`; the D5 row's variable exponent starts at `c-1=3`. Each profile records its literal prefix state, actual seed, EE fixed identity, suffix, and final state. The collision check uses affine coordinate equations and checks their possible solution against the full parameter domain, rather than comparing sample tuples. Old-contract substitutions are guarded by exact source hashes and recorded minimum/parity data. Mathematical legitimacy of those contracts remains a reviewer obligation, not an inference from a rejected DFA state or from program termination.

No SG solver, recursive game tree, numerical parameter sweep, repository checker/certificate execution, or CI was used. The local helper was copied from the author's own earlier helper into this new scratch package, with the accepted input pin updated; the old sealed package was not changed.

## Portable author replay

Keep `author_check.py` and `affine_author.py` adjacent. Supply a repository containing the accepted pin, the exact frozen manuscript, and a fresh output path:

```text
python /absolute/path/to/author_check.py --repo /absolute/path/to/open-math-research --manuscript /absolute/path/to/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md --output-dir /absolute/path/to/a_fresh_output_directory
```

This prints the observations and writes `observations.json`. The archival `execution.json` and captured stream files were created by the execution wrapper for the actual run above; the replay command does not claim to regenerate its historical timestamps or wrapper record. An independent verifier should use separate code rather than treating this author replay as independent acceptance.

## Earlier unused exploration

The initial L=1 author route had five proposed support tables. The parent requested a smaller direct R reply and left that route unused. Its complete draft was retained byte-for-byte under `history/CRIM4_Q_O_D8_L_VALUE_ONE_UNUSED.md`, SHA-256 `f14febef55a6d1fa10b3fb862e19cae05e401b9a1086b50f6cdf6139be127b10`. No manuscript-bound run or independent acceptance is claimed for that draft.

`EXPLORATION_HISTORY.json` records the hashes of that unused draft and the actual exploratory files retained in scratch. None of those exploratory tables contributes to the current proof, current counts, or acceptance claims. Their complete payload is intentionally outside the curated active delivery manifest; the provenance index is included.

## Delivery inventory

`SHA256SUMS.txt` lists the frozen mathematical file, two author code files, pinned source ledger, this evidence note, the small exploration provenance index, and four actual run files. It excludes itself and the unused exploratory payload. It is a byte-integrity inventory, not a mathematical verdict.

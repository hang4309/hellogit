# Preserved publication-framework preflight failure

The first static publication preflight returned exit 1 before any diagnostic ran. Its two failed checks were preserved by one further **read-only static preflight capture before the framework was corrected**. This is not a repeated mathematical test or a public-diagnostic invocation. Both final public diagnostics still had invocation count 0 at this point.

1. `hashes/embedded_manifests`: the basename `README.md` in `amendment/SHA256SUMS.txt` was searched both from the repository root and the manifest's parent. Both files existed, so the verifier incorrectly reported an ambiguous target. All 54 outer anchored hashes matched.
2. `links/repository_relative_targets`: the exact future publication file `audit/narayanan01/round9/verify_bundle/verify_bundle.py` was not yet installed and was absent from the initial prospective-target list.

The coordinator authorized two precise framework corrections while retaining the same 54-entry frozen input anchor: basename manifest entries resolve only from their manifest parent; and the exact verifier source path joins the prospective publication targets. No candidate or evidence file was changed. Absolute paths, parent traversal, duplicates, and hash mismatches remain rejected. No mathematical failure is implied by this packaging preflight.

The adjacent command, stdout JSON, stderr and exit files are the actual records of the preservation capture; the stdout includes every measured check, all input hashes, and `diagnostic_invocations: 0`.

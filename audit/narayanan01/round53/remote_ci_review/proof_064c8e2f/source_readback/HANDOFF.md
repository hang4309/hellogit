# R53 immutable-source readback handoff

## Result

All **349 source-identity and metadata checks passed; 0 failed**.

- Repository: `hang4309/open-math-research`.
- Commit: `064c8e2f821043d7bd9194bf02550b9a534144db`.
- Parent: `c46bdddfd922fe3d41bb88e7efead29a0cce4806`.
- Tree: `47b97396ab15c359e5930f11ce185a1fae256be7`.
- Source files read back: **33**.
- Public GET envelopes retained: **38** (33 base64 file responses, 4 initial normalized content responses, 1 immutable commit response).
- Frozen contract artifacts: **7 of 7**, plus their manifest.
- Control FROZEN inputs: **10 of 10**, including all 3 checker scripts, 3 expected scientific outputs, the full drafter ledger, and 3 opaque draft dependencies.

Every selected file was compared against the exact local bytes from `git show 064c8e2f821043d7bd9194bf02550b9a534144db:<path>`, not working-tree source files. Every reported remote Git blob SHA was checked both against `git rev-parse <commit>:<path>` and against the SHA-1 of the Git blob header plus the complete retrieved bytes.

The committed `audit/narayanan01/round53/PROOF_SHA256SUMS.txt` is the prepared hash table. It contains 334 entries; 31 of these 33 readback paths occur in that table and all 31 match. The table itself and `audit/narayanan01/round44/notation_lint.py` were still fully checked against exact target-commit bytes and Git blob IDs. This handoff does not claim that all 334 manifest entries were remotely retrieved.

## Evidence layout

- `source_bindings.json`: complete per-file byte counts, SHA-256 values, Git blob bindings, pinned/manifest hash comparisons, public source URLs, and raw envelope hashes.
- `SOURCE_BINDING_TABLE.md`: compact source-binding table.
- `control_input_bindings.json`: all ten reproduction-driver FROZEN inputs.
- `commit_binding.json`: immutable public commit metadata and the local raw commit object's binding.
- `checks.json`: all 349 individual checks.
- `summary.json`: machine-readable scope and counts.
- `published/<repository path>`: complete decoded immutable published bytes for downstream artifact comparison.
- `raw/`: connector-returned public GET envelopes serialized as JSON.
- `requests_complete.json`: authoritative index of all 33 file requests. `requests.json` is the earlier 31-file index before adding the prepared manifest and prepublication metadata.
- `verify_source_bindings.py`: mechanical source-binding verifier. It parses a literal Python dictionary but does not import or execute project code.
- `SHA256SUMS.txt` and `HANDOFF_SEAL.json`: handoff payload integrity manifest and seal.

Connector responses are normalized public GET envelopes; these files do not purport to preserve raw HTTP headers. No signed URL or token is saved.

## Independently supplied pinned source hashes

| Artifact | SHA-256 |
|---|---|
| `Narayanan53CoreC4.lean` | `03c60aba943dd8363663c4d1bef77eb97d3403c439e801127b83d650e93dfd18` |
| `PUBLIC_SPEC.md` and `formal_contract/public_spec_approved.md` | `7bdbb7b6457d5943c68984f9e855c16f2b53b36c2606e0e19ba08c8ec58a205d` |
| `formal_contract/freeze_receipt.json` | `31c8991f3a1eba6033f27bbc093e59541e5adf20464c697af1c2b0c3f4ca0d43` |
| `formal_contract/run_ci.py` | `92ee1285a50558bb314fca18df75db42603c6d43ac93a0fe37b2105a35816abe` |

## Workflow and control expectations from the immutable source

The workflow job is `actual-core-c4-column`, guarded by `refs/heads/narayanan-01-20261201`. It builds `Narayanan53CoreC4`, then invokes the fresh formal driver, the named-control reproduction driver, and the notation lint. Its artifact name is `narayanan-r53-${{ github.sha }}`. Its upload paths include both `/tmp/narayanan-r53-fresh` and `/tmp/narayanan-r53-controls`, with fresh `objects` excluded.

The formal driver requires Lean 4.36.0, six fresh successful module compilations (R50, R51, R52, R53, independent definitions, frozen contract), exactly six fresh project objects, 37 accepted axiom closures, stable HEAD, and unchanged source and frozen-input hashes. The freeze inventory is nine public definitions and five complete typed theorem wrappers. The workflow does not supply the optional `--expected-implementation-sha256`; this source readback separately checks the independently supplied R53 source digest.

| Control | Expected stdout SHA-256 |
|---|---|
| `independent_e28_complete_columns` | `2ecc2c58b7b9ac7a2456c348f13afb0b411125d4c34f565f4b178b1bd8633ce5` |
| `drafter_e28_complete_columns` | `240a5afdac96b88882bd77c456f17b721e645c71a06c41ca3f33134ab66c8a07` |
| `independent_fixed_twelve_core` | `fe5797beb787107f5fdb6a252fb813edd75a7cdf9db41ef695312f007b96e125` |

The complete drafter ledger must match `e0c133bc85835e0d50d6239eda345e61ba4548656a936ac3c41f24435747ea67` (775896 bytes). The complete independent graph-control expected stdout is 794321 bytes. Both complete payloads are retained. The driver records named long length 28 and three complete receivers per graph control.

## Boundary

This is a source-identity and provenance check, not a mathematical review or an execution verdict. The three Markdown draft dependencies were only fetched as base64, mechanically decoded, hashed, compared and saved; their text was not printed or interpreted. No Lean compilation, scientific control, notation lint, workflow, CI/job/log/artifact retrieval, commit, repository source mutation, or remote write was performed by this checker. Writes were confined to this `source_readback` directory.


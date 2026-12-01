# Early source-acquisition failure: preserved, not promoted to a recorded run

Before the recorded runner existed, the fresh verifier invoked the exact
stdin source preserved as `acquire_sources_failed_v1.py` with `python3 -`.
The real tool result was chunk `fb6d73`, exit code 1. It reported wall time
0.000054624 seconds. The failure was `ast.literal_eval` encountering the
`frozenset(...)` literal-data wrapper of `ACCEPTING`; no old Python was
executed. Acquisition had copied the manuscript and the rules document,
and it stopped before reading either positive theorem document.

`tool_result.json` preserves the tool's actual combined output and metadata.
The source above is the exact submitted source, reconstructed from the
tool-call transcript. It is not represented as a contemporaneous pre-run
or post-run filesystem snapshot. `source_snapshot_before` and
`source_snapshot_after` are therefore null. Native stdout/stderr capture
and absolute UTC start/end were not recorded by this early invocation;
those fields are null. The ordering of stderr and stdout in the combined
tool output is retained. No time is inferred from file modification time
or substituted from a later run.

The later `inspect_sources_v2.py` run handles only the permitted set or
frozenset wrapper around a literal. That real run has its own new UTC run
directory and complete snapshots. The mathematical verifier
`verify_terminal_d2_v1.py` was written afterward and had exactly one local
actual run, fully instrumented. The failed acquisition is not a failed
mathematical proof check, and it is not relabelled as either later run.

The missing early acquisition fields are a P2 provenance boundary of this
verification package. They prevent an assertion that *every preparatory
tool invocation* has complete process metadata. They do not invalidate the
separate fully recorded mathematical run or either proved mathematical
claim. The root coordinator explicitly accepted this disclosed boundary
without requiring a restart.

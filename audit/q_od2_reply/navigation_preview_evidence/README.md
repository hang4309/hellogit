# Independent navigation preview evidence archive

This byte-exact archive preserves the source files named in the independent
preview report, including real harness failures, snapshots, raw streams and
final results. The root only archived bytes; it did not change the review.

`FILE_INDEX.json` maps each original relative path under `navigation_od2/`
to its exact object. Identical content is stored once under `objects/`,
with the SHA-256 as filename. Decode each object as UTF-8 for its original
text. No timestamps, argv, streams or script snapshots were reconstructed.

The mathematical acceptance is separately defined by `../acceptance_gate.json`.
This archive concerns navigation and evidence binding only. A subsequent
postassembly inspection is recorded separately, outside this frozen snapshot.

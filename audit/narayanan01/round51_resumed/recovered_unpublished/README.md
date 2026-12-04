# Recovered interrupted R51 work — unreviewed archival snapshot

This archive preserves the interrupted local work that had NOT been committed
at the start of this resumed run. Its Git base was
`fdd33b81fcf151e9174118bbe93706e3501a25a8`. It is not the accepted proof
of the current R50+x graph.

Three different graphs must remain distinct:

1. Current accepted resumed graph: x has exactly core neighbors {0,5,10}.
2. An older exploratory graph: x was ordinary except the edges x7,x9 were
   deleted. This retains many more core neighbors than graph 1.
3. The stopped draft's principal graph: the eight exceptional vertices
   {v,u,p,z1,z2,x,b1,b2} and its six induced C5 supports.

Old successful control or Lean records apply only to their own frozen
inputs and explicitly stated interfaces. Archival preservation does not
independently certify those mathematical claims or transfer them to graph 1.
The old HANDOFF/status/lakefile are included AS UNPUBLISHED DRAFT BYTES inside
the archive, never substituted for the current repository files.

The archive includes all 395 selected source, manuscript, numerical and
review/evidence files, with their original relative paths. Compiled project
objects, Python caches and dependency trees are omitted. The original
stopped worktree remains unchanged.

Reassemble from this directory:

```sh
cat recovered_r51.tar.gz.part* > recovered_r51.tar.gz
sha256sum recovered_r51.tar.gz
mkdir recovered_round51
tar -xzf recovered_r51.tar.gz -C recovered_round51
```

Expected archive SHA256:

```text
d2f4ee1e55f44dfafe9d9a26f932aabc80259d14975a433b681f2381ed5db198
```

The complete file and part hashes are in [MANIFEST.json](MANIFEST.json).
The archive was reread and every extracted file was checked against that
manifest before publication. Deterministic archive headers have mtime zero;
the original individual evidence bytes are unchanged.

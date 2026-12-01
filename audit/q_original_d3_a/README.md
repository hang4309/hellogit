# Original D3: A conditional-reduction evidence

Start with [the aggregate audit](../CRIM4_Q_ORIGINAL_D3_A_REVIEW.md) and the
independent reports linked there. The accepted scope is A>=2 and two exact
conditional equivalences. A=2 and original D3 remain open.

`reviewer/` and `verifier/` retain the separate programs, actual run histories,
reports and frozen manifests. `author/` is author-only provenance.
`provenance/` contains the exact reviewed aggregate body/navigation manifest,
the actual prior O publication confirmation and the sanitized external snapshot.
`publication_replay/` is one assembly replay of the unchanged fresh program;
it is not another independent review. The gate and root-relative SHA256SUMS
record the prepared package, not its own future commit success.

## Portable replay

From a checkout containing fixed commit ee122279bf7c7bce1fcaefb3719df269100e0562:

```bash
python -B audit/q_original_d3_a/verifier/verify_a.py \
  --repo . --proof-dir research --output /tmp/d3-a-new-evidence.json
```

Use a new output filename. Only Python standard-library symbolic checks and
fixed-pin git reads are needed. Evidence contains actual paths and timestamps;
compare mathematical observations and input digests, not a path-dependent
whole-file digest. The recorded publication replay explains its exact metadata
differences. No SG program, parameter sweep or CI is required.

Archived execution paths remain their original actual paths. Input snapshots
inside the fresh package document exactly what that independent reader used;
they are not later replacements of the fixed old contracts.

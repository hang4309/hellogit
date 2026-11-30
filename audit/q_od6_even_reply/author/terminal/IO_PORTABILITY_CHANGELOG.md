# Author checker I/O portability revision

This revision adds required `--repo` and `--output-dir` CLI arguments,
expands/resolves those paths, and creates the specified output directory.
The pinned accepted commit, source-byte comparisons, all mathematical
assertions, and all generated observation/source records are unchanged.
No mathematical review verdict is supplied by this revision.

The former hardcoded-path script SHA-256 was `634d96576806a2dbf71b3acba79377082e8cea649f924d5ad38db38013cfe5cb`.
Replacing only the new CLI setup with the exact former path assignments
and removing only `import argparse` reconstructs those original bytes
and that hash. This check was performed before the recorded execution.

The proof SHA-256 remains `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c`.
The new script SHA-256 is `541e822c809a9db509da384736afb6bb46679d1a96476d978fae8396fd871fdc`.
The observations SHA-256 remains `82096d63e53442a4b9b3a507d3dde12b3c0b4f4ad1b0af789ba216119c87a973`.
The source-hashes SHA-256 remains `8ac768f2a8e17179022259d763446452b28864b3c07b32e0c8a10e6639f5a3b0`.

One explicit-argument execution of the revised script was recorded in
`author_cli_run.json`, including the exact argument vector, working
directory, actual stdout, actual stderr and actual exit code 0.
No old SG checker, recursive game tree or parameter sweep was run.

Portable invocation (substitute the two filesystem paths):

```sh
python author_check.py --repo /path/to/open-math-research --output-dir /path/to/author-output
```

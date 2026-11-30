# Author checker I/O portability revision

This revision adds required `--repo` and `--output-dir` CLI arguments,
expands/resolves those paths, and creates the specified output directory.
The pinned accepted commit, source-byte comparisons, all mathematical
assertions, and all generated observation/source records are unchanged.
No mathematical review verdict is supplied by this revision.

The former hardcoded-path script SHA-256 was `71fb9c447e15ccd259285c8eb55731f046e44da3be66309b3269d260c2a39bad`.
Replacing only the new CLI setup with the exact former path assignments
and removing only `import argparse` reconstructs those original bytes
and that hash. This check was performed before the recorded execution.

The proof SHA-256 remains `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055`.
The new script SHA-256 is `5fba7ec95fd96f9ace20e95e8927bebd279d7f619e2279a877b92c89ccfeeced`.
The observations SHA-256 remains `ec3a940c9ec3ef0b32b7134201101678d4e8f54d5982870ce2a6014f6b70f221`.
The source-hashes SHA-256 remains `bfb2483d1cb6ce1f5c5191618374a338cd1614ed88729d87232e66e2ec65ef14`.

One explicit-argument execution of the revised script was recorded in
`author_cli_run.json`, including the exact argument vector, working
directory, actual stdout, actual stderr and actual exit code 0.
No old SG checker, recursive game tree or parameter sweep was run.

Portable invocation (substitute the two filesystem paths):

```sh
python author_check.py --repo /path/to/open-math-research --output-dir /path/to/author-output
```

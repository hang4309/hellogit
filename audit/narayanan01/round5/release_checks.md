# Post-assembly release checks

The 21 frozen review inputs and their manifest remain unchanged after the separate publication verifier's three actual reproduction runs. The final assembly adds the verifier's four output files, this note and the root-relative publication manifest. No mathematical manuscript was edited after its review.

## Staged whitespace diagnostic

The command `git diff --cached --check` returned exit code 2 with exactly one diagnostic:

```text
research/NARAYANAN_01_ODD_SPLIT.md:58: trailing whitespace.
```

The displayed formula line ends with byte sequence `5c 20 0a`: a backslash, an ASCII space and a newline. The backslash-space is a TeX control-space between the outer summation and the following inner summation. The independent publication verifier checked the exact staged and working-tree bytes and confirmed that this is the only diagnostic. It is retained as a nonblocking formatting diagnostic so that the published manuscript remains byte-identical to the reviewed artifact.

Both the staged and working-tree split note retain SHA256 `70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c`. The command is not represented as a clean whitespace-check result. This spacing has no effect on the mathematical claims or the three already-verified public reproduction commands. No proof, existing review report or verification output was changed, and no further diagnostic scripts were rerun for this narrow check.

## Scope

The final source-domain theorems remain partial; the unrestricted original Narayanan target is unfinished. No new Lean/Lake or CI run occurred. Publication is restricted to the existing `narayanan-01-20261201` branch with parent `f0b4e7074e90e1d1d0e66e43ea56c4e147850555` and a non-forced expected-head update. Main, CRIM, Draft PR #5 and issue states/comments remain outside the mutation scope.

# Actual independent mathematical execution commands

These are the exact component Python commands actually invoked by the
reviewer's subprocess capture harnesses. Every command exited 0; its
stdout and `EXIT_CODE=0` are preserved in the matching `execution.txt`.
The source repository was clean at HEAD
`223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899` during each execution.

## Boundary: 125 assertions, exit 0

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/check_boundary.py
```

## Central: 53 assertions, exit 0

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/central_review/check_central.py
```

## Endpoint: 128 assertions, exit 0

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/endpoint_review/check_endpoint.py
```

## Direct D3: 133 assertions, exit 0

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/d3_review/check_d3.py --repo /workspace/scratch/261f044369bd/open-math-research --input /workspace/scratch/261f044369bd/six_one_alternatives/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md --out /workspace/scratch/261f044369bd/six_boundary_reviewer/d3_review
```

## B6: 71 assertions, exit 0

```bash
python /workspace/scratch/261f044369bd/six_boundary_reviewer/b6_review/check_b6.py --repo /workspace/scratch/261f044369bd/open-math-research --input /workspace/scratch/261f044369bd/six_one_alternatives/CRIM4_Q_SIX_LEFT_B6_CONDITIONAL_SUPPLEMENT.md --d3-input /workspace/scratch/261f044369bd/six_one_alternatives/CRIM4_Q_SIX_LEFT_D3_WITNESS_REDUCTION.md --out /workspace/scratch/261f044369bd/six_boundary_reviewer/b6_review
```

The first three raw checkers retain their original absolute input/output
path bindings. The final two expose explicit `--repo`, `--input`, and
`--out` arguments, with `--d3-input` for B6. These raw files are preserved
as executed; no relocation edits or new portable launcher have been
applied. Hash verification of the frozen evidence is separate from, and
does not rerun, these mathematical executions.

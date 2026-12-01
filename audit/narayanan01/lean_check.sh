#!/usr/bin/env bash
# Run from the repository root after installing the pinned Lean toolchain and
# obtaining Mathlib's dependencies/cache. No Main target or CRIM file is built.
set -euo pipefail

mkdir -p .lake/build/lib/lean
lake env lean -o .lake/build/lib/lean/Narayanan01.olean Narayanan01.lean
lake env lean audit/narayanan01/lean_axioms.lean

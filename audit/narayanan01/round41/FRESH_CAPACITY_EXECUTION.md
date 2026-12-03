# ROUND41 fresh capacity execution record

Working directory: `/workspace/scratch/e98c3f1b2b18/open-math-research`.

## Independent check execution

Exactly one execution of the independently written script was run:

```sh
python3 audit/narayanan01/round41/FRESH_CAPACITY_CHECKS.py > audit/narayanan01/round41/FRESH_CAPACITY_RUN.log 2>&1
```

The process initially returned session ID `36650`; completion was collected
with `write_stdin` and exit code **0**. Standard output and standard error
were deliberately combined by `2>&1`. The entire log parsed as JSON, has
`status: PASS`, and contains no stderr diagnostic or traceback. Internally
measured duration: 1.534 seconds.

The scope is 349,520 binary cyclic words at even lengths 4..18 and five named
q=28, n=223 actual-cover fixtures. Arithmetic was checked at q=28,30,36,100
without constructing more graphs; the review gives separate all-q identities.

A read-only Python summary extracted counts/fractions from this log; it was
not a second test execution. `diff -u` between frozen manuscript v1 and v2
returned 1, the expected status for the two observed text differences: new
section 6.1 and the corrected r=6 invisible-cycle wording. A first attempt
to add the review/record with `apply_patch` was rejected for a missing patch
line prefix, before writing either file. The corrected patch succeeded.

No graph-size sweep, author-helper import, other-fresh-helper import, Lean,
Lake, CI, git write, issue write, or external contact was performed.

## Input hashes at completion

```text
860e02b6ecba736140c9992e8dee9f596968ed682bbd2a046719cb2da3f5045e  audit/narayanan01/round41/GLOBAL_STRUCTURE.md
036351baa3f2a3ba3d32aa9ca93bb2dd756872a8254b3e319503fb4a4e263650  audit/narayanan01/round41/INTERFACE67.md
eabf5ca56abac195a0f892ba3815f2f57e06f43dd434571d821f1c736f3ca216  research/NARAYANAN_01_ROUND41.md
32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c  research/NARAYANAN_01_ROUND21.md
fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d  research/NARAYANAN_01_ROUND25.md
fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a  research/NARAYANAN_01_ROUND36.md
827c4b43dcb01abb617156dca1a8a3f94e097613284bf73f04974a1180bfe664  research/NARAYANAN_01_ROUND40.md
```

The two author snapshots matched assigned hashes before reading. Manuscript
v2 matched its supplied hash before reading and was not edited by this reviewer.

## Evidence hashes before final freeze

```text
3c9ad63d4eaf02677a6acda6ceb76121e7d19fe168633721a23c497b1aa670c4  audit/narayanan01/round41/FRESH_CAPACITY_CHECKS.py
43eb5b3f29f8d67c5972691e90d4e4fab127d413c82591a8b09a05fc428af73c  audit/narayanan01/round41/FRESH_CAPACITY_RUN.log
```

`FRESH_CAPACITY_SHA256SUMS.txt` records the script, log, review, and this
execution record. Those files and the manifest are made read-only after
writing the manifest. Its own hash is reported separately to the primary
agent, avoiding a self-referential hash entry.

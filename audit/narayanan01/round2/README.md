# Narayanan 0/1, round 2: recovery, scope and verification

Date: 2026-12-01 (UTC+8). Continuation of research branch
`narayanan-01-20261201` from verified head
`62f27e2956b7d030751cbc0ae9c78a2b880706aa`.
**The all-graph conjecture remains unproved in this work.**

## 1. Accepted mathematical scope

| Artifact | Accepted scope | Explicit limit |
|---|---|---|
| [Rooted block recovery](../../../research/NARAYANAN_01_BLOCK_RECOVERY.md) | Every complement block is bipartite or one simple odd cycle; a full negative-to-nonempty-positive injection with an explicit left inverse | General nonbipartite blocks, including K4, are excluded from this theorem |
| [K4 block certificate](../../../research/NARAYANAN_01_K4_BLOCK_CERTIFICATE.md) | A K3/K4 nonbipartite block with arbitrary bipartite attachments; hereditary join closure permits at most one such nonbipartite block per complement component | A grouped count proof, not a uniform reversible release/absorb map on arbitrary block trees |
| [Local switching and obstructions](../../../research/NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md) | K4 external-endpoint release/recovery; known-block eight-code decoder; unbounded pure-absorption capacity obstruction; seven-vertex all-nine-code composition obstruction | Does not prohibit a larger operation that reassigns release images, changes external state, or uses a terminating chain |
| [Existing Lean target](../../../Narayanan01.lean) | Source exactly matches the actually compiled round-1 target/interpretation module | No round-2 structural theorem has been formalized or compiled |

The mathematical acceptance rests on the proofs, not on the size of a finite
test set. Both reviewers had fresh conversational contexts and did not draft
the files they reviewed. They are instances of the same model family. These
are role-separated internal checks, **not human or external peer review** and
not evidence of originality or a complete formal solution.

## 2. Frozen inputs and publication binding

Each reviewer recomputed the relevant hashes before reading. The original
bytes are retained under `frozen/`.

| Frozen draft | SHA256 |
|---|---|
| [Block recovery](frozen/block_recovery.author.md) | `ae463c30741fa49f427baeae58511419ffd51591ebc3c64eac58957e5e3ea563` |
| [K4 certificate](frozen/k4_certificate.author.md) | `be517e9a051fe75602c5b4a9628940753c1f82779822fa218e6996e856d8147c` |
| [Local switching](frozen/local_switching.author.md) | `b08be0bc6a270201dab28070a068099c9399d15148f85b8aacaada9ff69408ae` |

Published versions change titles/status prose and filesystem references to
repository links. Mathematical arguments and assumptions are unchanged; the
exact changes are in [publication_edits.diff](publication_edits.diff).
The reviewers' publication addenda bind their acceptance to the published
versions, not merely to a similar draft.

| Published proof | SHA256 |
|---|---|
| `NARAYANAN_01_BLOCK_RECOVERY.md` | `0807694c79c71ffac0ab21ea8eb7234b42fe07c1d8db8366b57c4773d7c17e08` |
| `NARAYANAN_01_K4_BLOCK_CERTIFICATE.md` | `2903cd90653287fdcf8eb3d19884e8bc30ea0c752de9ed5f7bf541a05ae65d7a` |
| `NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md` | `015331ee8bec35709fcd7b034f3b8b934e20a0dd756c8a57cb6633e895dba81e` |

The new `PUBLICATION_SHA256SUMS.txt` in this directory covers this round's
published documents and evidence. Run it from the repository root. The parent
directory's first-round manifest remains a **historical manifest at commit
62f27e2**: in particular, its old HANDOFF/status hashes are not current-tree
claims. The old complement proof, join proof and Lean source remain unchanged.

## 3. Separate mathematical reviews and actual diagnostics

### Rooted block proof

- [Review report](review_block/REVIEW.md), SHA256
  `b0554587487a5012fcf200c3a8543e64e98be853f198d34475f4d5404a09486c`.
- [Publication addendum](review_block/publication_addendum.md).
- [Independent program](review_block/independent_checks.py) and
  [actual run log](review_block/run.log): six deliberately chosen constructions,
  16 selected configurations, legal nonempty positive images and exact recovery.
  The checks include all four butterfly directions, changing the root with the
  path tail, a released cut vertex with several children, and a K3,3 block.
- The author separately supplied [14 selected checks](author_block/targeted_checks.py)
  and their [observed output](author_block/targeted_results.txt). The reviewer
  did not use or run this script as independent evidence.
- No P0/P1 defect was found within the stated theorem. The publication addendum
  recorded that this README was not yet present during its early check; the
  file is now supplied, and final bundle verification checks the link.

### K4 certificate and local switching

- [Review report](review_k4/REVIEW.md), SHA256
  `a5b3dd083ebc1caa164303e75785f41b2fdff5759bf2a336488d86c1039b3abe`.
- [Publication addendum](review_k4/publication_addendum.md).
- [Independent program](review_k4/targeted_review.py) and
  [actual run log](review_k4/targeted_review.log): 12 prescribed `(D,sigma)` groups,
  comparing raw path counts against slot counts, including bad gaps and cut
  vertices covered by external cycles; known-block code recovery; all nine
  obstructed absorption targets; and the odd external-sign reversal.
- No P0/P1 defect was found within the stated scopes. The all-nine-code no-go
  is explicitly conditional on keeping those release images and the specified
  outside cycles/path suffix unchanged.

These are targeted controls against concrete errors, not graph-order sweeps,
blind tests, statistical success rates, or proofs by extrapolation. No first-
round source search or broad table of graph counts was repeated.

## 4. Reproduction and source portability

Run from the repository root:

```sh
python3 audit/narayanan01/round2/reproduce.py
sha256sum -c audit/narayanan01/round2/PUBLICATION_SHA256SUMS.txt
```

The raw reviewer scripts retain their original absolute input paths as
evidence. The [reproduction wrapper](reproduce.py) checks their original hashes,
then changes only those source-file locators in memory to this repository's
frozen inputs. It leaves all mathematical checks and input hashes intact.
The raw files are not modified. Individual suites can be selected with
`author_block`, `review_block`, or `review_k4`.

Final mechanical publication checking is recorded separately in
[BUNDLE_VERIFICATION.md](BUNDLE_VERIFICATION.md), with the actual rerun output
under `bundle/`. That check verifies the delivered artifacts; it is not another
claim of an infinite proof or a Lean compilation.

## 5. Exact continuation state and issue check

[initial_state.json](initial_state.json) records the starting heads and exact
queries. The branch head was still `62f27e2`, so the work continued from the
actual latest checkpoint. A repository issue query for `Narayanan` returned
zero items; the latest-30 all-state collection returned 19 issue/PR items,
none identified as a new Narayanan item. This is a bounded check, not a claim
that no relevant discussion can exist elsewhere. No issue or comment was sent.

The original source texts, squared-weight distinction and broader public-paper/
GitHub searches remain in the first-round prior-art audit. No originality claim
is made for the new partial results. No new GitHub Actions or external-review
success is asserted.

The Lean source SHA256 remains
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`,
the same bytes actually compiled in round 1. This round did not recompile it.
The global `Conjecture` is a `Prop` definition; it is not a theorem or an axiom.

## 6. First unresolved mathematical obligation

The butterfly collision is closed for the rooted-block class. Bare K4 and a
single K4 block with arbitrary bipartite attachments have a separate unbounded
count proof. Their combination on general nonbipartite block trees remains open
in this work.

The next construction must recover which block changed, and distinguish an
absorbed path head from an already-covered block beside a release elsewhere.
It must account for external odd signs, preserve the whole ordered path and
cycle directions, land in the nonempty positive class, and prove no collisions
and termination if chain reassignments are used. The seven-vertex bridge
example and the two-K4 odd-sign example are exact minimum controls for that
specific extension. Neither example refutes the original inequality.

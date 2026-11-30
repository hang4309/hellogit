# Author handoff: two O-D2 / C support manuscripts

Role: author only. Independent mathematical review and fresh verification
are separate. Accepted source pin:
`ad41ccec394051a4014da064dd8f3180041d728f`.

## Frozen mathematics

### Even zero-gap reply

`CRIM4_Q_O_D2_EVEN_ZERO_REPLY.md`, 9489 bytes, SHA-256
`9372f88dfb1516cec7349852c307e02362d61035a25fa73fbd771ee4819d8622`.

For every even c>=4 it proves

```text
G(1,0,1,0,c)=2
G(1,0,1,0,c,0,0)=1
G(1,0,1,0,c,0,1)=2.
```

Consequently the actual M56 reply from
`G_d=(1,0,1,0,1,d,0,1)` reaches the last family at c=d+1>=4,
so G_d avoids two for odd d>=3. This manuscript has no new companion
premise and no induction. Its three tables contain 29 raw operations,
20 rows summed within tables, 58 pair comparisons, 19 EE profiles,
one fixed child word and nine actual edges.

### Terminal and drop supports

`CRIM4_Q_O_D2_C_TERMINAL_SUPPORTS.md`, 9725 bytes, SHA-256
`ed8c80556cfb3ccb4a1163ad4457cb6c964fc349ec29ea0469248e17d1b96d15`.

For every odd d>=3 it proves

```text
G(T1_d)=1, T1_d=(1,0,1,0,0,1,d,0,0)
G(J0_d)=2, J0_d=(1,0,0,1,d,0)
G(J4_d)=2, J4_d=(1,0,0,0,0,1,d,0).
```

Only J4 has a new companion premise: root's frozen
`/workspace/scratch/41e6a1a96562/draft_od2_root/CRIM4_Q_O_D2_SHORT_SUPPORT.md`,
SHA-256 `010a6b0f083f142b83b39054c09d0133a617c84b51c1d75964efdbf08ade5255`,
contract `G(1,0,0,0,0,1,d)=1` for positive odd d, used only at d>=3.
Its hash was checked before reading its mathematical text. No other
author's checker was read. This manuscript's three tables contain
33 raw operations, 20 rows summed within tables, 58 pair comparisons,
20 EE profiles, no fixed child words and four actual edges.

Neither manuscript claims C=2 or closes O-local D2 by itself.

## Actual final author runs

| Run | UTC start | UTC end | Exit | Raw stderr |
|---|---|---|---:|---|
| even_author | 2026-11-30T22:54:33.972860+00:00 | 2026-11-30T22:54:34.057832+00:00 | 0 | empty |
| c_support_author | 2026-11-30T22:56:30.898618+00:00 | 2026-11-30T22:56:30.967535+00:00 | 0 | empty |

Actual argv, cwd, UTC timestamps, exit codes, pre-execution snapshots,
script hashes and raw stdout/stderr hashes are recorded in the two
`runs/.../execution.json` files. Their pre-execution directories contain
the exact executed author script and `proof_layers.py` bytes.

Script hashes:

- `author_even.py`:
  `8f4d6714bd72d7ae62e77f9dbf0214aa905bfb76074e25071df9604fb5f0dabb`.
- `author_c_supports.py`:
  `393fb68a1e887545ed73b4fa8664cfdfca0fcb44ee7bef131ab50c75a75e6da7`.
- Shared `proof_layers.py`:
  `5838171f3bbf6d85fd5cbe607ca667961f1b1ccf9c929546786b520d3bc84ad2`.

The exact observations are `even_observations.json` and
`c_support_final_observations.json`, each identical to that run's raw
stdout. Their hashes are respectively
`69b38933ad7e9b67588a0a71911f23ff4766fe23139889355df4ccf3778d51cc` and
`cf283c022c8cdee2a05810975772cb61cb3551cfe092713d4d82773cf8d4a72a`.

The script computes no nimber. It checks manually specified complete
one-layer tables, exact affine collisions, actual seed/EE/suffix
identities, fixed words, source hashes and actual single edges.

## Complete C ledger for root's later integration

For `C_d=(1,0,1,0,0,1,d,0,1)`, odd d>=3, the original explicit
one-layer exploration records 14 raw operations, ten distinct rows,
45 affine row-pair comparisons, nine N rows and one P row. Its
`c_observations.json` and `runs/c_table/` are retained. The structural
table is complete, but the entries below involving left T remain
conditional on the separately assigned left-author proof.

| C operations | Complete child | Actual information for the root proof |
|---|---|---|
| D1 | (1,0,0,1,d,0,1) | Drop -> J0_d=2, second frozen manuscript |
| D3 | (1,0,0,0,0,1,d,0,1) | Drop -> J4_d=2, second frozen manuscript |
| D6 | (1,0,1,0,0,0,d,0,1) | D7 -> left T_(d-1)=(1,0,1,0,0,0,d-1,0,1); its value two remains conditional here |
| D7 | (1,0,1,0,0,1,d-1,0,1) | D6 -> the same left T_(d-1), conditional here |
| D9 | (1,0,1,0,0,1,d,0,0) | T1_d=1, second frozen manuscript |
| M12,M23 | (1,1,0,0,1,d,0,1) | M56 -> (1,1,0,0,d+1,0,1)=2, old Four I.7 at even d+1>=4 |
| M34,M45,M56 | (1,0,1,0,1,d,0,1) | M56 -> (1,0,1,0,d+1,0,1)=2, first frozen manuscript |
| M67 | (1,0,1,0,0,d+1,0,1) | M12 -> (1,1,0,0,d+1,0,1)=2, old Four I.7 |
| M78,M89 | (1,0,1,0,0,1,d,1) | Drop -> root K_d=(1,0,1,0,0,1,d)=2, root frozen companion |
| drop | (1,0,1,0,0,1,d,0) | P, exact final DFA state 2 |

The initial five-table `explore_supports.py` run is retained separately
under `runs/c_support_explore/`. Its G/drop-Y explorations are not
promoted to positive-value claims or included in the final two-paper
proof-object totals. No failed tool execution was hidden or replaced;
all four saved Python runs in this task exited zero.

This author wrote only this new scratch directory. Repository contents,
previously frozen packages, main and PR state were not changed.

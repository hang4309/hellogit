# Author handoff: O-D8 three-zero support

This is author evidence only. Independent mathematical review and fresh
verification are separate. Accepted input pin:
`e223fab2ac62853f5fba48fcc040e4f5ea14294a`.

## Frozen mathematical object

`CRIM4_Q_O_D8_THREE_ZERO_REPLY.md`

SHA-256: `742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd`

Claims:

- `G(2,0,0,0,2,0,1)=2`, proved from its complete fixed table.
- `G(3,0,0,0,d,0,1)=2` for every odd `d>=3`, proved from its
  complete affine table, with no induction.
- Consequently the local D5 and M12 children of
  `E_d=(2,1,0,0,1,d,0,1)` each avoid two via their literal one-step
  replies to that value-two family. No E or O equality is claimed here.

The only new companion dependency is the frozen mathematical file
`/workspace/scratch/41e6a1a96562/draft_od8_left/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md`,
SHA-256 `a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4`.
Its bytes were hash-checked before its text was read; its author checker
was not read. The exact imported contract is
`G(2,0,0,0,c,0,1)=2` for even `c>=4`. It is used at `c=d-1` only for
`d>=5`. The actual `d=3` endpoint uses the independently proved fixed R2.

## Actual author execution

The successful execution is recorded in `runs/v_boundary_author/`.
The pre-execution directory snapshots preserve both source scripts and
the same frozen mathematics bytes.

- Start UTC: `2026-11-30T21:51:15.731898+00:00`.
- End UTC: `2026-11-30T21:51:15.785206+00:00`.
- Exit code: `0`.
- `bookkeep_v.py` SHA-256:
  `c9c576fbf992b42f2d36bf452b557bf3571ea24aff4a00e3736fea936c51651b`.
- `affine_tools.py` SHA-256:
  `69e3a8038039dc624b6406a2716d0dfc530e25f465c33dcd1685cc6a49532250`.
- Raw stdout SHA-256:
  `00cc14ffdfa30a719487f9e3d9ba938a7a47c20f25bf72f8bbabfe1571e4fea0`.
- Raw stderr is empty; SHA-256:
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

Actual argv:

```text
python /workspace/scratch/41e6a1a96562/draft_od8_e/bookkeep_v.py /workspace/scratch/41e6a1a96562/draft_od8_left/CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4
```

The complete observed object is `v_boundary_observations.json` and is
also the raw stdout. It records two tables, 20 raw operations, 12 rows
summed within tables, 15 fixed row-pair comparisons and 15 affine ones,
six fixed child words and six variable seed/EE/suffix profiles, three
literal fixed conjugacies, and nine actual reply/application edges.
It never calculates a nimber. Positive statements come from the
manuscript's complete mex argument and exact source contracts.

## Retained exploration, outside the frozen proof counts

`explore01.py` and `runs/explore01/` retain the earlier named-table
exploration. That run also exited zero and is not counted in the final
proof-object totals. It generated literal P/N data, not nimbers.

An early hand idea that `C0=(1,1,0,0,1,d,0)` might equal two was never
proved. Its mistaken hand P/N classification was corrected from the
actual table before any mathematical freeze; no C0 equality is used.
The E-D1 child has the simpler exact reply
`(1,1,0,0,1,d,0,1) --M56--> (1,1,0,0,d+1,0,1)=2`
from the old Four Part I Section 7 contract, for even `d+1>=4`.

All files written by this author are under this scratch directory.
The repository, previously frozen O-M12 work, main branch, PR state,
and external communications were not changed by this author.

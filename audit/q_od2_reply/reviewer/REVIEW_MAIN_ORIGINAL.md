# Retained original main review and resolved naming finding

Original manuscript `CRIM4_Q_O_D2_REPLY_TWO.md` had SHA-256
`4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696`.
It was verified before reading and independently checked in
`runs/main_001`, whose actual mathematical execution exited 0.

The mathematical decision was acceptance of its exact C=2 theorem,
A!=2 consequence, one O-local D2 closure, and correctly conditional
remaining-scope statements. **P0: none. P1: none. P2: one naming
cross-reference.**

The exact defective phrase in Section 1 was:

> its J4 ending in 2 is not the J4 ending in 0 used here

The cited separate frozen D3-obstruction manuscript defines
`J_d=(1,0,0,0,0,1,d,2)`, not a symbol J4. That manuscript is
explicitly not a premise of the main C proof, and the end-coordinate
distinction identifies the intended position, so this was an advisory
naming defect with no effect on a tuple, legal move, domain, value,
dependency, or quantifier. The reviewer reported the defect and did
not edit the author manuscript or supply a rewritten proof.

The author subsequently supplied a revision with SHA-256
`1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16`.
After hash verification, `runs/main_revision_delta_001` proved that
its only byte change is replacing `its J4 ending in 2` by
`its J_d=(1,0,0,0,0,1,d,2)`. Every other byte is identical.
The revised manuscript was actually rerun in the final portable
replay. The P2 finding is resolved; final acceptance is recorded in
`REVIEW_MAIN.md`.

The original input, run, script snapshot, exact output/error streams,
and finding record remain retained. No historical run was rewritten
or removed, and no failed execution was relabeled as successful.

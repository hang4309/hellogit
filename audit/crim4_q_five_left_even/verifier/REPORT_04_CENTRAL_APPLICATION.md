# Fresh-context Verifier — central application and parent ledger update

## Verdict

**ACCEPT in the exact scope of the fourth frozen manuscript.** For every
even integer c >= 4:

- G(X_c(5,2)) >= 3;
- G(X_c(6,2)) = 1.

For every odd d >= 5, the original parent X_d(6,2)'s D7 child consequently
has value 1, closing its exclusion of 2. No P0, P1, or P2 defect was found.
The conclusion does not give an exact value of X_c(5,2), X5(6,2), general
Q, or the staircase family, and does not extend to c=2 or parent d=3.

## Frozen input and real execution

The fourth manuscript was hashed before its body was read. The sole object
reviewed was:

`/workspace/scratch/261f044369bd/even5_assembly_author/CRIM4_Q_SIX_LEFT_EVEN_CENTRAL_CLOSURE.md`

SHA-256:
`66d5e15d77e59de15301e439119119ac0eb523fe40c3d271f84b4b8c1e9ce278`.

No earlier author revision, diff, checker, JSON, or log was read. The fixed
source hashes match afe4b9966ab4cc5b2ae1cc478ef231bd405a7205; the additional
parent-ledger source was independently checked byte-for-byte against that
commit, with SHA-256
`2912c29f671820f02df65211a4445c10a92996a7e451b64e590ac26c0d0a797f`.

`check_04_central_application.py` was actually executed once. Its true exit
code is **0** and its raw log records **42 assertions, 0 failures**. The
command, UTC times, source-code hashes, raw log, and exit file are retained.
There was no failed execution at this stage.

## Restricted new check

Exactly these three witness edges were checked from A_c=X_c(5,2):

| Move | Literal target | Value source and domain |
|---|---|---|
| D6 | X_(c-1)(5,2) | 0: accepted odd-spike theorem, c-1 odd >=3 and outer count 7 |
| drop | X_c(5,1) | 1: newly verified even interface, c even >=4 |
| M56 | X_(c+1)(4,2) | 2: accepted four-left theorem, c+1 odd >=5 inside its >=3 domain |

The three affine tuples are distinct on c=4+2h, h>=0. The two shorter
targets differ at their fifth coordinates, respectively 1 and c+1, exactly
as stated in the frozen text. Having actual options of values 0, 1, and 2
proves the lower bound >=3; no complete new A_c table is needed and none
was expanded.

The accepted R2 source states the equivalence

G(X_c(6,2))=1 iff G(X_c(5,2))!=1, for even c>=4.

Its source explicitly distinguishes its sufficient odd-I candidate from
the premises of this equivalence. The new lower bound gives the needed
right-hand condition, so R2 applies directly. Its old helper arguments and
complete option table were not rechecked or executed.

The sole parent edge checked was D7:

(1^6,d,1,1) -> (1^6,d-1,1,1).

For d=5+2h, its parameter d-1=4+2h lies exactly in the new central theorem's
domain. At d=3, d-1=2 falls outside it; the check records that boundary
without assigning a new value there.

## Exact inherited obligation update

The old parent table was read as an accepted ledger, not reconstructed.
Its 18 labels partition into 8 already closed and 10 open exclusions. Only
D7 is added to the closed set in the new odd d>=5 domain:

- Closed: D1, D2, D7, D9, M56, M67, M78, M89, drop.
- Remaining: D3, D4, D5, D6, D8, M12, M23, M34, M45.

The sets are disjoint and exhaust all 18 inherited labels. M12 remains
open. The earlier odd I_d=1 candidate being false does not determine that
first-merge residual. At d=3, the original eight closed and ten open
statuses remain unchanged by this application.

No previous-stage mathematics, old R2 proof, old parent-table mathematics,
DFA analysis, SG evaluation, recursive expansion, parameter sweep, old
test/certificate, or CI was rerun in this stage.

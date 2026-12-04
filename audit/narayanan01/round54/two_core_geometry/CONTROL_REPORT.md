# R54 (2,0,2) drafter evidence

## Analytic draft and review boundary

`DRAFT_202_CORE_ROOT_V1.md` has SHA256
`a539c4ba879bb014d2a7c0c091bb9d874bcaaf05cf35937045104048f5c8840c`.
It was sent to the root for separate independent review before the named
control ran. The draft is unchanged by this report. Its proof gives one
combined loss per actual source, a single deterministic borrowed-pair
choice from the complete matching, and one actual missing-slot budget per
physical receiver. The new fixed-core fact excludes three simultaneous
collision pairs by the explicit seven-triangle incidence table.

This directory is the DRAFTER's work. A successful script is not independent
review and is not a proof of an e-unbounded assertion. No Lean, Lake or CI
was run here; no HANDOFF, main research manuscript, or prior audit was edited.

## Actual named execution

Command in `named_e28/attempt01/execution_receipt.json`:

    python audit/narayanan01/round54/two_core_geometry/check_named_202_e28.py <attempt01 directory>

It actually ran on the one named e=28 graph, returned 0, and had empty
stderr. `control_support.py` copies only pure graph/original inverse
machinery from the retained R53 drafter control, records its exact source
hash, and does not import or execute the old script. The R53 allocation and
repair routines were not copied. The new driver uses the literal R50
allocation on the four original C5s and four original C7s; additional
supports receive the R51 uniform allocation.

The actual control graph has 57 vertices and 25 ordinary vertices. It
checks all EIGHT physical pools of the named source and all FOUR exits.
Each column has 64 formal inverse directions: 768 formal direction slots
in total. All complete original channels, K decisions, W values and the
full H,S0,SK,SW ledgers are retained in `full_ledgers.json`.

| Quantity | Actual exact result |
|---|---|
| Source main channel r,J,D | 3,0,24 |
| Complete original K and W | 27/16,27/16 |
| Every original source edge | 1/24 |
| One actual complete source loss | 1/6 |
| Restoring pair, chosen once | 79 |
| Actual exit count | 4 |
| Changed old directions at each exit | 2 |
| Total increment at each physical exit | 1/12 |
| Complete old exit H | 112961/470340 |
| Complete final exit load | 38039/117585 |

The four additional-C5 pools (borrow 08) have h=2/5, complete
H=3308713/13589940 and rho=0. The four T10 pools (borrow 5x) have h=1,
complete H=1677101/6950580 and rho=1. These exact loads were independently
computed at every actual target; no equality between patterns was assumed.

Every column has 46 legal directions and 44 original-K-qualified
directions. The remaining directions are explicitly classified in its
ledger. At each exit, the complete ledger is

    H=112961/470340,
    S0=25/64, SK=9/64, SW=860087/3762720,
    H+S0+SK+SW=1,
    H+Delta=38039/117585<1.

The actual source's four satellite channels were counted and have degree
and positive-part K contribution zero. Complete W is not replaced by the
triangle-only value without this check. Every other inverse source retains
its own full old row metrics.

The pool field `full_pool_load_after_proportional_withdrawal` describes the
full proportional withdrawal identity `(1-rho)H+h`; it is not an assertion
that this (2,0,2)-only driver restores every other withdrawn source type.
That source-union obligation belongs to the separately combined theorem.

### Execution hashes

| File | SHA256 |
|---|---|
| `named_e28/attempt01/full_ledgers.json` | `a14ce60ae1f1edacad9fe35e7353e3d62ba5ae465eb01610d8c5018137a332e0` |
| `named_e28/attempt01/summary.json` | `5f096d7078032b9b7a20e82d701825c907e81f2d03bd416cb7b4e05d860500d1` |
| `named_e28/attempt01/stdout.json` | `5f096d7078032b9b7a20e82d701825c907e81f2d03bd416cb7b4e05d860500d1` |
| `named_e28/attempt01/stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## Preserved explorations and why the selected policy changed

`explore_receiver_001.py/.json` explored splitting each combined loss over
all 4d ordinary-root exits. It incorrectly copied the blanket rule that a
C7 containing 1,2,3 has the old allocation. The actual R51 allocation keeps
that rule only on the four original supports, so this input is preserved
as a failed exploratory allocation. Its result is not used as evidence for
the final policy or the full source union.

`explore_receiver_002.py/.json` corrects that distinction and tests the
joint ordinary-root policy proposed with the mixed drafter. Its coarse
complete short load bound is 49/72 at core path 4-5-8 and matching
{6-10,79}. This exceeds a separate raw short budget 9/16, but it does NOT
exceed the complete physical column residual: that latter question also
includes all long normalization savings and actual rho values. No complete
direct-column deficit was established, and no R36 relay is warranted by
this exploratory comparison.

The selected core-root policy avoids these ordinary-root receivers. It
does not pick an endpoint pair separately for every borrowed collision
pair: such a choice can route one old row toward another pool and can
mistakenly duplicate a receiver reserve. Instead q is a function of the
entire actual (v,M), and each source's loss is restored once. All 4d
ordinary-root exits still exist and enter the complete original W count,
but the selected repair uses the four core-root q exits.

The prior original pool pair p and the new q are distinct: every p in the
loss sum passes the full collision test, while q fails it. This distinction
is geometric and does not rely on a pool having zero actual rho.

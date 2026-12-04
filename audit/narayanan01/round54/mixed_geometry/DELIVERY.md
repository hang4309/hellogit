# R54 mixed-geometry drafter delivery

Base repository HEAD: 0431d35c9c40e7db2587a9b116de8cc653c66a8b.
All work by this drafter is confined to this directory. No git operation,
main research edit, Lean edit, HANDOFF edit, or external publication was
performed. Mathematical review and formal verification are separate tasks.

## Authoritative draft inputs

1. `DRAFT_ALLCORE_MATCHING_ZERO_LOSS_V1.md`
   SHA256 `db0601f87265468e25236fd784db3eaa79933bf59eec1b27daf88a54dc15702c`.
   Positional cell (3,1,2): exact core degree and matching classification
   leaves one original-K-qualified signature, Q=(5,7,z), M={49,68,10x}.
   Its complete pool short baseline is 1/9, h=2/5, and the COMPLETE
   original old-plus-new column is at most
   1-(19e-88)/(45(7e-4))<1 for every even e>=6. Its actual rho and loss
   are zero. The draft includes an actual occupied family for each e.

2. `DRAFT_MIXED_SHORT_COLUMN_V2.md`
   SHA256 `051613a1f1c161d5ab55b56270e08badef3e8032dbcbbdd71b15c24a9b99ee7f`.
   Positional cell (2,1,1): exact original K/full W, every legal output,
   both possible core-root pool sets combined once, nonempty ordinary-root
   policy, complete four-inverse-pair receiver expression, original gates,
   and shared root-allocation bound. The whole short baseline plus every
   mixed increment is at most 2/3. With all actual long baseline and
   arrivals on that SAME column, the complete bound is
   2/3+e(e-11)/(2(e-16)(3e-23))<1 for even e>=28, equaling 121/122 at 28.
   The literal W8 family has loss 1/4 for every such e and exact short
   receiver load 29/72+1/4=47/72.

The V1 mixed draft remains frozen. V2 improves only the zero-coefficient
scalar branch and one wording line; it does not change the graph domain.
`PROGRESS_001.md` and the exploratory classification files are historical
progress, superseded where appropriate by these full drafts.

## Reproduce the drafter controls

From the repository root, run these commands separately:

```sh
python audit/narayanan01/round54/mixed_geometry/check_allcore_matching_zero_loss.py
python audit/narayanan01/round54/mixed_geometry/check_mixed_core_facts.py
python audit/narayanan01/round54/mixed_geometry/check_named_mixed_e28.py
```

The first replays the fixed seven core-edge candidate types, six full
matchings, all 36 root/borrow support tests, all eighteen legal outputs,
and the exact eight-slot short pool ledger. It does not enumerate n or e.

The second replays all eleven fixed-core induced supports, 56 deletion
matchings, 38 positive root-allocation entries and the unique repeated
positive D. It reconstructs all 63 qualifying mixed core signatures and
88 complete short receiving columns. The finite-core maximum 47/72 is
supporting evidence only; the proof uses the analytic 2/3 bound.

The third reconstructs one NAMED full e=28 graph with n=57. Its chosen
physical receiver has all 64 formal original inverse directions legal
and original-K-qualified. Exact values:

    C_short = 29/72,
    L_long = 14673070652629/71657610814440,
    H = 21767581948667/35828805407220,
    S0 = SK = 0,
    SW = 14061223458553/35828805407220,
    Delta = 1/4,
    H+Delta = 7681195825118/8957201351805.

Exactly two mixed old directions arrive; each has combined loss 1/4 and
increment 1/8. All four h=1 W8 pools and the two geometric h=0 V5 pools
are recorded. The actual long-arrival count at this receiver is ZERO;
all long original baseline traffic is still retained. No positive joint
long arrival is manufactured. The complete ledger contains every slot,
its own K/W, every actual active pool loss and the sole physical budget.

All three controls have already executed successfully as drafter checks.
The per-deliverable SHA256 manifests and `DELIVERY_SHA256.json` bind the
written scripts and outputs. These executions are not independent review.

## Policy overlap, failed route and boundaries

The complete mixed receiving-column theorem assumes the independently
handled (2,0,2) policy sends repairs to CORE-root receivers. Such columns
are disjoint from the ordinary-root three-core columns here. R52/R53
short receiving signatures are also separate, while the actual three-core
long repairs are explicitly included on this SAME ordinary-root column.

`FAILED_POLICY_BOUND.md` preserves why combining the earlier ordinary-root
(2,0,2) proposal with the mixed policy did not yield the desired sufficient
capacity bound. It asserts neither an actual full-column deficit nor a
necessary relay nor a deficient full-I cut.

No mathematical gap is known in these two delivered local drafts at the
stated thresholds. Independent review may still find one. The overall
source-union theorem additionally depends on the (2,0,2) policy proof,
the all-core-triangle exclusion already accepted in R53, and compatible
whole-union assembly. Smaller e in the mixed case, other multi-short
profiles, and the arbitrary-n main conjecture are not solved here.
No Lean implementation, exact Lean verification or new remote CI is
claimed by this drafter.

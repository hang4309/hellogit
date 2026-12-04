# Independent review: simultaneous R54 source union

Decision: **APPROVE the exact union draft**, SHA256
`86c51deafd29cb4486e16def551b391202d31b3a75002bd640e016b90e65175e`.
No P0, P1, or P2 defect was found. The draft was hashed before reading and
is retained unchanged beside its first-read receipt. Approval is for the
stated exact R50+x graph and auxiliary source domain; the main conjecture
remains open.

## Exhaustiveness and row identity

The R25 pool geometry forces whole satellite C5 supports, no ordinary vertex
on an induced main odd support of order >=5, and exactly one such main
support. The R53 positional classification is exhaustive at actual short
pools. Its all-core-Q exclusion concerns original admission at pools only;
it is not used to erase unrelated short receiver baselines.

The three surviving new short classes are covered by the separately approved
(2,0,2), (2,1,1), and zero-loss (3,1,2) drafts. Core-vertex count in Q and
ordinary-endpoint count in M are invariants of an actual directed source,
so their policies do not restore one row twice. The same counts separate
them from prior ordinary-/one-core-C4 short rows. Long rows have Q order
e-1>=27 and retain their actual C4, separating them from every short row
and separating long policies by retained C4 core count.

Every actual row uses its original complete W, and every actual pool uses
its full original H. All losses of one row are combined before its one exit
policy is applied. The selected (2,0,2) core block is globally noncollision;
all mixed and long exits have ordinary singleton. Consequently none of the
new restoration enters an R25 pool, including pools from an older domain.

## Physical receiving-column cases

| Physical receiver | Complete joint accounting checked |
|---|---|
| Core singleton, two-core C4, all-core remaining matching | At most two changed short directions. Four or six genuinely missing short directions fund the full increment. Actual unchanged short and long baselines remain in H. Prior R52/R53 A signatures have different remaining ordinary endpoints; all other new/old restoration singletons are ordinary. |
| Ordinary singleton, two-core C4 | Old R53 B short repairs can overlap NEW k=2 long repairs. R53 section 5 supplies complete short final mass <=8w4-19/1008 whenever B traffic is present. The new long lemma supplies complete long final mass <=2e we. They therefore share one total <=1-19/1008. Without B traffic, raw short mass plus raw long mass gives <=1. |
| Ordinary singleton, three-core C4, all-core remaining matching | The approved mixed proof supplies the entire short baseline plus all short arrivals <=2/3. The approved long proof supplies all long baseline plus arrivals <=e(e-11)/[2(e-16)(3e-23)]. Their sum is <=121/122 uniformly for e>=28. |
| Ordinary singleton, three-core C4, some ordinary matching endpoint | No mixed-short policy arrives. Keep its actual short baseline <=8w4 and use the full long raw cap. Do not apply the all-core matching formula here. |
| Ordinary singleton, four-core C4 | Only long restoration arrives; all-core-Q pool inverses fail original K and the (3,1,2) class loses zero. The complete old short baseline remains, so the optional wholly-core-C4 corollary follows from the same raw partition. |

The reviewer re-read the inherited R53 B estimate directly: its complete
short bound is C<=9/28, its total short increment <=2/9, and
9/16-137/252=19/1008. The R53 sentence excluding long increments applied
to that earlier union. The present draft correctly replaces that earlier
separation claim with the explicit shared short-plus-long budget above.

The raw partition 8w4+2e we=1 is exact. At the common three-core receiver,
the single slack is SK_short+SW_short+SW_long (S0=0), and

    121/122 - [2/3+e(e-11)/(2(e-16)(3e-23))]
      = (e-28)(87e-782)/[183(e-16)(3e-23)] >= 0.

The named 47/72 short final mass exceeds its raw short share. The draft
correctly uses the complete column rather than incorrectly requiring that
short share to contain every mixed increment.

## Conservation, strictness, and evidence scope

Each new direction retains its original unit allocation. Each old row has
its one combined loss restored over legal exits. At a pool, the old-plus-new
load is min(1,H+h); no restoration re-enters it. Previous disjoint length
profiles remain unchanged, while original inverses from any description
are already present in H. These observations establish the simultaneous
union rather than separately feasible tables with incompatible traffic.

The two independently checked explicit families have exact positive short
losses 1/6 and 1/4 for every even e>=28. They lie outside the prior R52/R53
short domains and fail the empty-pool test. The mixed e=28 named receiver
has actual long increment zero; the draft does not claim otherwise.

The four component reports and their independent exact controls supply
the named physical checks. This union review checks their compatibility,
not a new graph-order or e sweep. The exact proposed real-weight public
contracts have a separate approval. Graph legality, completeness and the
source-union interpretation remain analytic; no Lean verification of the
graph theorem or arbitrary-n conjecture is claimed here.

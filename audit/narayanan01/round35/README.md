# ROUND35 evidence and issue audit

Date: 2026-12-04 (UTC+8). Research branch only:
narayanan-01-20261201. Verified starting remote/local commit:
1c8d25b8d7532f6b45b98682cac70b80bb433514.

The general Narayanan symmetric 0/1 conjecture is unfinished.
The [ROUND35 manuscript](../../../research/NARAYANAN_01_ROUND35.md)
proves a joint weighted Hall certificate for two stated source
families in an unbounded graph construction, not the graph inequality
itself and not an arbitrary-graph theorem.

## 1. Analytic result, separately from computation

For every \(B\ge4,\ M=2B-5\), the U-plus-K4 construction has actual
qualified I rows with \(K_5=W_I=1\) and four genuine collision
edges of total mass \(1/(2B)\). Their ROUND27 loss is positive and
their ROUND32 deletion budget is zero. The singleton group cut
already fails.

Two explicit legal replacements preserve all original qualified I
rows and add all the graph's ROUND25 zero-domino rows, over every
actual tour and direction. The first distributes \(4w\) over
\(4M\) mixed edges. The second uses a borrowed pair with two missing
root adjacencies, adding \(2w\) to each of two mixed targets.

The manuscript proves all-parameter counts, inverse identities,
qualification gates, column loads and the general missing-block
cap lemma directly. The finite programs below audit indexing and
identity bookkeeping only. There was no graph-order sweep for the
main conjecture.

## 2. Role-separated mathematical reviews

Two parallel review tasks examined different parts independently
of the primary drafter:

- [K4 review](INDEPENDENT_K4_REVIEW.md): full row and inverse counts,
  actual mixed-column qualification, all-tour source classification,
  both replacement schemes, and re-audits of ROUND29/31/32.
- [Borrowed-block review](BORROW_CAP_REVIEW.md): arbitrary even-length
  cyclic claim rule, shared caps, C4/C6 coincidences, the concentrated
  second replacement, and the remaining general resource cut.

These files were copied from the reviewers' scratch work only after
their reported SHA256 values were recomputed and matched. The
original wording describing work outside the repository is retained
as a record of the review task, not a description of the present
file location.

The reviewers use the same model family and are not human or
external peer reviewers. A separate fresh-context verification
task then checked the frozen manuscript and executable claims.
The [fresh report](ROUND35_FRESH_VERIFICATION.md) records no P0/P1
mathematical defect found, with the finite-scope limitations retained.
Its input and final manuscript SHA256 both equal
880f94064298a8f3e36108e4fc5873147aac85bfd311fd104a46ec81c9972255.
These are observed verification results, not an inference from a
drafter's self-reported pass.

## 3. Local executable evidence

### K4 actual identities

[check_k4_local.py](check_k4_local.py) constructs the single \(B=4\),
\(M=3\), \(n=43\) instance and checks local identities, using exact
rational arithmetic:

| Observation | Value |
|---|---:|
| Actual affected old rows checked | 336 |
| Degree, qualification and mass of each | \(32,1,1\) |
| Actual directed C4 tours seen per K4 | 6 |
| Original-pool inverse checks | 168 |
| Inverses in every checked pool column | 32, all \(K=1\) |
| Distinct increased mixed columns | 2016 |
| Mixed-cycle structural inverse counts | 2 or 4 |
| Qualified inverses per mixed column | exactly 2 |
| K of unchanged-K4 inverses | \(5/8,\ 3/4\) |
| K of extra mixed-cycle inverses | \(1/2\) |
| Baseline and first-scheme mixed load | \(1/16,\ 1/12\) |

The fresh verifier directly executed this script and preserved its
[structured stdout](round35_fresh_public_k4.log), with exit code zero.
The 168 pool checks include coincident baseline columns when the
varied local tour equals the fixed spectator tour. They are not
claimed to be 168 distinct columns. The script varies each block's
six tours locally; it does not enumerate the Cartesian product
of spectator tours and satellite directions. The analytic proof
preserves those data and covers every such assignment.

### Cyclic missing-block caps

[borrow_cap_bit_audit.py](borrow_cap_bit_audit.py) checks all local
root-neighborhood words for actual cycle lengths \(4,6,8,10\),
respectively \(16,64,256,1024\) words. It verifies the absent-slot
claims, at-most-two claimants, exclusive double gaps, exact rational
charges and the full \(2q\) envelope with \(w_R=1\).

The [observed output](borrow_cap_bit_audit.json) includes the
failure of an unsplit cap on C6 root word 110110: two claimants
would charge four units to a two-unit absent-slot resource.
Dividing by the actual claimant count fixes precisely that
overcharge. This is a local cap counterexample, not a new
counterexample to Narayanan's inequality.

### Reproduction of the existing Issue #26 example

[reproduce_issue26.py](reproduce_issue26.py) and
[its output](issue26_results.json) distinguish the old and new
source identities. The old row has five C5's and three dominoes,
degrees \(52,60,60,60,60\), \(W_I=K_5=73/3\), and four true
collision edges of mass \(1/3\). Its ROUND25 inverse has no
dominoes and retains one actual C6.
The loss \(2/15\) is below the old surplus \(70/3\), so this
older example does not fail ROUND27. The new K4 example does.

This reproduction is a primary-drafter diagnostic of the already
known example, not an independent discovery or the main result.

### Fresh full-column aggregation

The separate [fresh program](round35_fresh_verifier.py) imports no
repository module. Its [exact log](round35_fresh_verifier.log)
records every baseline qualified inverse before applying either
replacement rule on the sampled actual columns.

| Distinct actual columns at B=4 | Count | First-scheme complete load | Second-scheme complete load |
|---|---:|---:|---:|
| Original pools | 147 | \(2/7\) | \(2/7\) |
| Mixed columns | 2016 | \(1/12\) | \(1/16\) or \(3/16\) |
| Other old-row outputs | 1344 | \(1/8\) or \(1/4\) | \(1/8\) or \(1/4\) |

It checked 3507 distinct columns, reconstructing 3696 distinct
affected old-row identities from their inverses. Both replacement
row totals were exactly one. An additional 32 single-coordinate
spectator contexts gave 384 local row checks with repetitions;
this was not a Cartesian spectator enumeration.
The cyclic caps were independently checked on the same four local
lengths. Direct cut minimization on 256 binary two-row/two-target
networks checked all 1024 old-row subsets against the formula.
The all-parameter theorems remain analytic arguments.

## 4. Direct GitHub issue audit

The full issue collection was read in updated order, including
current bodies and appended audit text. The latest issue was #26.
All comment pages for #20–#26 were fetched directly and returned
empty collections. The complete relevant source snapshot is
[issues_20_26_snapshot.json](issues_20_26_snapshot.json).
Issue text was treated as evidence to verify, not as authorization
to comment, close issues, or perform unrelated actions.

| Issue | Independent check against current files | Action and limit |
|---|---|---|
| #20 | Lake still declares only Main; the existing workflow does not build Narayanan01 or trigger on this branch push | Evidence gap remains explicitly open. No Lean/Lake/CI run or success claim; no workflow change |
| #21 | Mutable research/HANDOFF formatting is repaired; four documented frozen snapshots retain original control characters | Frozen bytes left unchanged; fresh mutable scan recorded |
| #22 | In-place R15 withdrawal, original qualification distinctions, R22 combination hypothesis, R19 retained-C4 normalization and full-current-load assumptions checked | Historical R17/R18 open-item remnants updated to refer to their already recorded later fixed-carrier proofs |
| #23 | I output length is \(L_i+1\ge4\), including triangle sources | Current research and HANDOFF agree |
| #24 | E-safe uses actual three-edge arcs, including C4/C6; fixed-carrier V proof and conditional generalization are separated | Remaining historical status contradictions and three math delimiters corrected |
| #25 | K-only bound is subsumed by ROUND25; the W comparison and its nonempty parameter example are recorded | Existing comparison retained; no false novelty claim restored |
| #26 | Cover-level triangle ban differs from graph-level ban; the old five-C5/three-domino row is ROUND21, while each reconstructed zero-domino inverse is a different ROUND25 row | Corrected R25/27/29/30/31/32/33/34, HANDOFF and STATUS; reproduced the counterexample and separately rechecked all three C4 witnesses |

The additional local no-matching-triangle assumption in ROUND33
forces \(K_k=0\), so its qualified-row corollary is vacuous.
It cannot restore the unrestricted closure claim.
The general ROUND30/ROUND27 source-domain comparison remains open.
ROUND35's explicit replacement result is stated separately.

No issue was commented on, closed, or otherwise changed.

## 5. Reproduction commands

From the repository root, with Python 3 and its standard library:

    python3 audit/narayanan01/round35/check_k4_local.py
    python3 audit/narayanan01/round35/borrow_cap_bit_audit.py
    python3 audit/narayanan01/round35/reproduce_issue26.py
    python3 audit/narayanan01/round35/round35_fresh_verifier.py --repo .
    sha256sum -c audit/narayanan01/round35/SHA256SUMS.txt

File hashes in SHA256SUMS.txt bind the
main manuscript and audit evidence to the published bytes.
No compiled artifacts or downloaded dependencies are included.

## 6. Protected state and limitations

Before this round:

- main: f82d7321cad795548e12c22adcfe503092250e91;
- CRIM / Draft PR #5 head: e9800af1bcff47dffb8afcf181f580f859370f96;
- PR #5: open, draft, unmerged.

Only the named research branch is a publication target. The
HANDOFF main-history block is preserved byte for byte. Main.lean,
Narayanan01.lean, Lake configuration, workflows and all frozen
prior evidence are unchanged. The Narayanan01.lean SHA256 remains
7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.

[Integrity observations](integrity_checks.json) bind the unchanged
16943-byte main-history block, protected source/configuration files
and clean mutable-text scans. A final pre-publication GitHub read
again returned the same research base, protected main/CRIM refs,
and Draft PR state. Issues #20–#26 bodies and updated timestamps
were unchanged on that second read; the latest issue remained #26
with zero comments on all seven audited issues.

Lean, Lake and CI were **not run**. None of the new all-parameter
paper proofs is a Lean theorem. No reset, force-push, PR change,
issue mutation or external contact is part of this round.

The first unfinished mathematical obligation is the general
replacement cut (35.22), with actual outside residuals, safe caps,
all cleared pools taken together and every shared old row charged
once. The local cap lemma and this successful family do not prove
that cut for arbitrary F.

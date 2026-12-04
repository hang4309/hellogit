# R51 resumed: independent review of issues 20–27

Date: 2026-12-04, UTC+8. Audited research baseline:
`fdd33b81fcf151e9174118bbe93706e3501a25a8`.

This review freshly retrieved the complete issue bodies, including their
in-body appendices, and every available comment page from GitHub. The repository
issue inventory returned 27 entries on page 1 and zero on page 2; the latest
actual issue remains #27. Issues #20–27 each have zero comments. No issue,
comment, label, state, PR or remote ref was changed by this reviewer.

All local source checks use `git show` at the exact baseline above. They do not
silently inspect a mixture of R50 and concurrent R51 edits. The source bindings
are included in `independent_checks.stdout.json`. No result from the stopped
R51 working tree was accepted as this review's execution result.

## Verdict and present scope

**No new mathematical defect in the disputed current text was confirmed.**
The reported historical defects in #21–27 are either corrected in the current
author text or retained only as explicitly withdrawn/frozen history. Two
important restrictions remain visible: R26's V-column closure is for the fixed
R14 carrier, and R33's extra matching-triangle prohibition is not an original
R25 assumption and forces `K_k=0`.

There is one current **P2 documentation item**: #20 requested the later
successful run number in `audit/narayanan01/REVIEW.md`. That file still ends
with the original checkpoint's historically correct local-only statement and
has no later CI link. The successful evidence is present in later round files.
Append a dated follow-up to the original review rather than rewriting its
historical checkpoint. The root agent has been notified; this reviewer writes
only inside this new audit directory.

The specific content-generation step that originally deleted equals signs and
spaces in #27 is **still unestablished**. The source bytes prove the defects
existed, and the retained process shows the old gates did not detect them.
The R44 lint closes that demonstrated integrity gap. It does not identify an
otherwise unrecorded generator/serializer as the cause.

This is targeted independent verification of the issues' disputed claims and
current corrections. It is not a fresh audit of every lemma in rounds 1–50,
does not rerun earlier graph-order sweeps, and does not prove the main
Narayanan inequality.

## Item-by-item disposition

| Issue / item | Historical finding | Baseline disposition |
| --- | --- | --- |
| [20](https://github.com/hang4309/open-math-research/issues/20), Lake target | `Narayanan01` absent from the build targets | Fixed: explicit `lean_lib Narayanan01` exists; `Main` is unchanged by this review. |
| 20, branch-specific CI and 11 axiom outputs | Research branch was not covered | Fixed operationally. Exact baseline run/job checked directly below. The observed run replays the cached module; it is not described as a fresh compilation. |
| 20, original review file link | Run number requested in the original `REVIEW.md` | P2 cross-reference remains missing there; dated append-only follow-up recommended. |
| [21](https://github.com/hang4309/open-math-research/issues/21), control characters and delimiters | Author text contained interpreted escape sequences | Current author text is clean; the four frozen original copies deliberately retain their single control character, with adjacent R25 annotation. |
| 21, R12 HANDOFF inline code | Three delimiters incorrectly closed with `)` | Corrected current text, with no escaped-backtick recurrence in the mutable source scope. |
| [22](https://github.com/hang4309/open-math-research/issues/22), 1–3 and 5/9/C/D | Escaped backticks, premature “fixed” claims, unmarked R15 withdrawal | Corrected. Both HANDOFF §15.1 and §15.2 carry immediate bold withdrawal notices. Historical R16 status is explicitly superseded. |
| 22, item 4 and later V discussion | Unsupported citation to R14 for empty V columns | The original citation was invalid. R26 subsequently supplied a different, complete two-type argument, now in R18 §4.1 and R16's retrospective. It only proves the fixed-carrier case. |
| 22, items 6–8 | Contradictory historical flow status and three allegedly qualified C inverses | Current history is marked as superseded. All three C identities are formal and fail complete original qualification; the old count of 17 remains only a conservative overcount. |
| 22, appendix A | Missing retained C4 from normalization | Corrected: `A=(7e−4)/(6(e−1))`, edge weight `3/(2(7e−4))`, at most `1/(2e)`. |
| 22, appendix B | Old-only count used as if it bounded all current external traffic; “private” versus shared | Corrected: R19 assumes the complete external load at most `1/4` directly and says four outputs are distinct within each row. The old-only sub-bound is separately scoped. |
| 22, appendix E | Isolated triangle-splitting Hall relation confused with its union with prior traffic | Corrected: R22 §3 states the relation alone works for arbitrary F; the union additionally needs connectedness or direct component-extension exclusion. |
| [23](https://github.com/hang4309/open-math-research/issues/23) | I-created even circle incorrectly bounded below by six | Corrected to `L_i+1≥4`. Triangle plus borrowed pair gives a C4, and the spectrum-separation argument still holds. |
| [24](https://github.com/hang4309/open-math-research/issues/24), 1 | Shortest cyclic distance excludes too few C4 inverses | Corrected actual three-edge-arc definition is present in R24 and HANDOFF, explicitly including C4/C6. Fresh literal control gives old load `1/4` and overloaded total `5/4` under the former rule. |
| 24, 2–3 | Unproved V-zero-load conclusions and unconditional completion | Valid historical objection; subsequently resolved only for the fixed R14 carrier by R26. It would be incorrect now to reclassify that fixed-carrier result as still unproved merely by quoting the old issue. |
| 24, 4 | Literal backslash-n bullet separators | No recurrence in the mutable research/HANDOFF files. |
| [25](https://github.com/hang4309/open-math-research/issues/25), 1 | R28 K threshold claimed as new coverage though already contained in R25 | Corrected. Fresh symbolic comparison below confirms strict containment. |
| 25, 2 | W condition lacked a uniform-scaling comparison and nonempty region | Comparison and thirteen-C4 scalar example are present. Current text correctly does not claim an actual new source domain from that example. |
| 25, 3 | Missing math delimiters in R25 | Corrected current R25 expressions. |
| [26](https://github.com/hang4309/open-math-research/issues/26), 1–3 | Source-cover triangle restriction confused with ambient triangle-freeness; false unrestricted closure | Corrected and withdrawn in R33/R34/HANDOFF. Independent literal pattern count reproduces the surplus-lemma counterexample below. |
| 26, 4–6 | C4 examples wrongly rejected; source-domain comparison overstated | Admissibility restored, with separate R35 coverage re-audit cited. R29/30 comparison remains restricted; R32 explicitly distinguishes its row/group criterion from broader replacement. |
| [27](https://github.com/hang4309/open-math-research/issues/27), 1 | `Phi` incorrectly written where complete `A` was required | Corrected in R40 and cross-references. Recalculation gives threshold 10 at q=28; the literal old expression gives 24. |
| 27, 2 | Glued scalars/words | Frozen-baseline lint contract independently replayed on 113 files: 103 exact reviewed exceptions, zero unresolved hits and zero stale exceptions. Frozen exception file hashes were verified. |
| 27, 3 | Missing root-cause investigation and gate | Gate implemented. Exact originating edit/serializer remains unknown; current text accurately says so. |

## 1. Exact CI evidence for issue 20

Fresh GETs returned all seven R50 push workflows as completed/success at the
exact baseline SHA. For the original statement, the observed run is
[47313344339](https://github.com/hang4309/open-math-research/actions/runs/47313344339),
job `144974024243`. All job steps completed successfully.

The raw job log contains the exact commit and the unchanged source SHA256:

`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.

It prints all eleven original axiom declarations; each contains only
`propext`, `Classical.choice`, and `Quot.sound`. The newly fetched complete
log is preserved in `retrieved/issue20_logs.envelope.json`.

The actual Lake line is `Replayed Narayanan01`. The workflow built its target
successfully using a cached object, then really ran the statement/axiom audit.
This review therefore does **not** call this run a new source compilation.
Its exact output verifies the fixed contract and foundations, not a proof of
`Narayanan01.Conjecture`, which remains a `Prop` definition.

The fresh checker initially required the literal line `Built Narayanan01` and
failed. The first source, stderr and execution classification are retained in
`attempt001/`. The correction changes the evidence description to the
observed cached replay; it does not hide that first result or turn cached
execution into a fresh build.

## 2. V normalization and fixed-carrier closure

For the R14 carrier with `e=6k≥18`, a V target has singleton v, one C4, and
one actual chordless C_e. Its new I-created circle must be one of those two
actual circles, so the two cases exhaust the old-I inverse spectrum.

If C_e is new, the operated odd length is `e−1`, the retained C4 contributes
`2/3`, and

    A = 2/3 + e/(2(e−1)) = (7e−4)/(6(e−1)),
    beta = 1/(4(e−1)A) = 3/(2(7e−4)).

Thus the old `1/(2e)` value was not the exact weight, although it remains a
valid upper bound. The two removed C_e vertices have at least `2(e−3)`
missing F cross-edges into the remaining path. Hence the original K term is
zero, and the carrier's other contributions satisfy `S=P=0`,
`C=4/(7e−1)`. The actual I degree is two: only releasing v reconnects both
path endpoints to the deleted consecutive pair. Consequently

    q ≤ 3/(7e−4) + 4/(7e−1) < 1.

After clearing the positive denominator, the margin numerator is
`49e²−84e+23`. At `e=18+t`, this is
`49t²+1680t+14387>0` for every `t≥0`.

If C4 is new, the old odd circle is a triangle, the retained circle is C_e,
and the same complete A applies. The weaker sufficient bound is

    Gamma ≤ q ≤ 6(e−1)/(7e−4) + e/(7e−1) < 1,

whose positive margin numerator is `17e−2`. In this particular chordless
carrier the C contraction term is actually zero, so the bound is conservative.
These are complete qualification exclusions; `K=0` alone was never enough.
Their explicit current location is R18 §4.1, with R26's sidecar recording
the restricted restoration of the local completion claim.

## 3. C4 safety control

Take actual circle `(x,y,a,b)` and a root seeing exactly x,y on this circle.
The consecutive borrowed block `(a,b)` has complementary three-edge arc
endpoints `(y,x)`, both seen by the root. It yields two actual old directions.
No other block has both required endpoint adjacencies. Since
`Phi(C4)=2/3`, each inverse edge has weight `1/(4·3·Phi)=1/8`, giving old
I load `1/4`. Two selected zero-domino source directions at weight `1/2`
each then give `1+1/4=5/4` under the former incorrect safety definition.

Shortest cyclic distance on C4 never equals three, so it cannot detect this
case. The literal three-edge-arc condition does. The current R24 and HANDOFF
definitions both make this distinction and explicitly include C4/C6.

## 4. R28 threshold comparison

For `m≥3,k≥5`, the K-only R28 surplus `12k/(2m−1)` exceeds R25's
`2/(2m−3)`. Write `m=3+a,k=5+b` with `a,b≥0`; the difference of the
cross-multiplied sides is

    6k(2m−3) − (2m−1) = 85 + 58a + 18b + 12ab > 0.

At `m=31,k=5`, the complete thresholds are `121/61` and `61/59`.
The W version improves the scalar sufficient bound precisely when

    sum_i 1/A_i < (2m−1)/(3(2m−3)).

Five odd lengths L=5, m=3, and thirteen retained C4s give `Phi=26/3`,
`A_i=139/15`, reciprocal sum `75/139<5/9`, and R28 surplus
`90/139<2/3`. This is a nonempty scalar-parameter region. It supplies no
actual source with W in the gap, and the current text correctly says so.

## 5. Issue 26: exact graph reconstruction and scope

The checker constructs the issue's graph from its stated edge set, without
importing a prior script. For each original odd channel it tests every
root, every actual matching pair, and both literal cross patterns; it then
checks induced-cycle reconstruction on the root plus all remaining matching
endpoints. Both output directions remain distinct.

The first C5 channel gives

    r=2, z=4, u=0, D=52, lower degree=52.

The other four C5 channels each give `r=z=u=0`, `D=60`. With beta `1/12`,
the complete original mass and lower bound agree:

    W=K=(52+4·60)/12=73/3.

At root 0, borrowing `{5,6}` admits both patterns. The remaining matching
endpoints with root 0 induce exactly the selected C5
`0–7–8–9–10–0`. There are four actual collision directions, so
`B=4/12=1/3`. Hence `W−K=0<B`, which really refutes unrestricted (33.1).

Two distinctions are essential. First, the displayed old source has three
matching pairs and is an R21 source. It is **not** an R25 zero-domino source;
the R25 sources are different inverse rows reconstructed at its collision
targets. Second, `h_0B=2/15<W−1=70/3`, so this example alone does not
violate R27's actual row-slack condition. Later R35 has a different example
for that task. The current R33/R34/HANDOFF text preserves both distinctions.

Under R33's added local ban on an F triangle x–a–b–x with x on an operated
odd cycle and ab matched, each x sees at most one endpoint of each pair.
Therefore `r_i≥L_i m` and every K term is zero. Its qualified-row corollary
has an empty domain. That added condition cannot be smuggled into R25's
source-cover restriction.

## 6. Issue 27: gate and byte-level integrity

For the actual R40 inverse, `L=q−1`, `m=4`, and six retained C_qs give

    Phi(E_s)=3q/(q−1),
    A=Phi(E_s)+q/(2(q−1))=7q/(2(q−1)).

Original K admission is therefore `r≤4(q−1)−(q−1)A=q/2−4`.
At q=28 this is `108−98=10`. Substituting Phi alone yields 24, as the
issue reported. The nonport lower bound `q−10` still exceeds the correct
threshold by `q/2−6≥8` for q≥28; no numerical exclusion conclusion needs
to be changed. At r=4 the lower bound is `52/49`, agreeing with (40.12).

The mutable author scope contains 77 files. Direct byte scans (splitting
only on LF so a CR cannot disappear during scanning) found zero U+0008,
U+000C or U+000D controls, zero escaped backticks, and zero literal newline
bullet separators. The four frozen R10 author snapshots each retain their
one original control byte and are all named in the R25 annotation.

The public notation contract was separately applied to all 113 baseline
files in its scope. The 103 candidate lines each match a reviewed exact
line hash and token list; frozen entries additionally match full file hashes
and contain a distinct corrected reading. No candidate is unresolved and
no exception is stale. This checks the published lint contract, not every
possible notation defect outside that contract.

## Evidence and reproduction

- `retrieved/`: fresh issue, comment, inventory, workflow and raw log responses.
- `bodies/`: complete current issue bodies, including their appendices.
- `retrieval_index.json`: exact issue/comment URLs and retrieval times.
- `independent_checks.py`: fresh targeted graph/rational/source checker.
- `independent_checks.stdout.json`: actual successful result, measured values
  and frozen source bindings.
- `independent_checks.stderr.txt`: empty on the accepted execution.
- `attempt001/`: preserved initial failed evidence-classification assertion.
- `execution.json` and `SHA256SUMS.txt`: actual final command/exit and file seals.

From the repository root, run:

```sh
python3 audit/narayanan01/round51_resumed/issues/independent_checks.py
```

This command is pinned internally to the baseline commit. Its retrieved log
input is the preserved public GitHub log above. No issue replies or closures,
source edits outside this directory, commit, push, reset or force-push were
performed by this reviewer.

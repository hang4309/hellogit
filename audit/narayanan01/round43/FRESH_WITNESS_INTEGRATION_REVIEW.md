# ROUND43 main integration review: witnesses and next obligation

Date: 2026-12-04 UTC. Role: fresh independent witness reviewer/verifier.
Reviewed frozen main note:

```text
research/NARAYANAN_01_ROUND43.md
63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2
```

The SHA-256 was verified before reading. I read the full main note after
finishing the additional distinct-source execution, with this integration
pass focused on sections 8–9 and the qualified three-branch example in
section 11. This sidecar does not replace the separately assigned fresh
review of the main all-cover repair theorem.

## Verdict

**Approve this numerical and next-obligation integration. P0: none found.
P1: none found. P2: the documented theorem and finite-evidence boundaries
remain.** No change to a frozen author or review artifact was needed.

## Sections 8–9: exact numerical and analytic integration

Section 8 faithfully carries the original witness into the main note.
Equations (43.18)–(43.22) preserve the unbounded normalization, six-channel
load bound, whole-group residual bound, seventh-channel qualification,
eight real losses per actual old row, and shared two-direction repair.
The two actual source directions remain distinct, while each direction's
two support descriptions are combined into one row account.

Every numerical statement in (43.23) agrees with the independently executed
original pass: K=W=151/140, D=604, both named group residuals, complete H,
true combined Delta, final load, 72+6*80 qualified inverse counts, each
channel baseline, and S0/SK/SW. These comparisons use my execution evidence,
not an author result file.

Section 9 correctly separates genuinely different single-support rows from
that dual-signature example. Its four marked rows have different full
actual source identities, and their combined losses are computed once per
row. Equations (43.24)–(43.26), all eight withdrawal-column loads, channel
counts, and all three reserve terms agree with the separate independent
focused reconstruction recorded in `FRESH_WITNESS_CROSS_REVIEW.md`.

The main statement permits at least THREE ordinary vertices in each gap,
whereas the author analysis chose at least four and the named execution
uses four in the short gap. The main's slightly broader bound is still
valid analytically. For zero-pair positions 0,1, the forbidden starts are
{-2,-1,1,2} modulo N. A second adjacent pair separated by at least three
ordinary vertices in both directions has a disjoint four-start set. Thus
there are still exactly eight forbidden starts. After either whole branch
pair is removed and root 2 inserted, the remaining branch vertices are
adjacent and have cyclic distance at least four from 2 along either
ordinary gap. Therefore no old root has two theta cyclic neighbors, and
the marked-row double-missing correction still vanishes. This checks the
broader prose condition without an optional tour sweep.

The main note correctly avoids asserting K=W for every unchanged created-
channel ancestor. The independent focused ledger actually contains
complete W values 71/70, 143/140, and 36/35, although every such ancestor
has the same original K=71/70. Its reported complete H uses all those
values. Omitting this variation would change the claimed exact baseline.

## Section 11: the three-branch example is originally qualified

This section proposes a larger carrier with three length-three closures
and explicitly leaves its common-table theorem open. No third graph was
executed. The following is an analytic check for every odd L>=9.

The proposed old circle is

```text
(a0,c2,c1,o1,...,o(L-5),d1,d2),
```

with matching D_B_a0 plus the remaining ordinary pair pOO and empty old
even skeleton. All consecutive circle edges exist: each branch edge is
present, a0 is adjacent to c2 and d2, and ordinary vertices are adjacent to
the whole core. The old circle uses L vertices. The ordinary clique has
L-3 vertices, of which L-5 are on the old circle and two are in pOO.
Together with the six chosen-support matching vertices and four satellites,
this is a full cover. The main odd circle has odd length L, the four
satellites give five odd cycles in total, and the old matching has four
pairs, as required by original R21.

The exact missing Q--M count is:

| Old theta vertex | Missing matching edges | Reason |
| --- | ---: | --- |
| a0 | 4 | Sees a1 and b2 among the six theta matching endpoints |
| c2 | 6 | Its theta neighbors a0 and c1 are both on the old circle |
| c1 | 5 | Only a4 is a theta matching neighbor |
| d1 | 5 | Only a4 is a theta matching neighbor |
| d2 | 6 | Its theta neighbors d1 and a0 are both on the old circle |

All ordinary old vertices see every matching endpoint. The total is
26. The matching does not contain a0, so every satellite has zero cross
edges to it, zero original positive K term, and zero actual I degree.
The complete original K is consequently

```text
(4-26/L) / ((L+1)/(2L)) = (8L-52)/(L+1)
                               = 8-60/(L+1) >= 2 > 1.
```

Thus the main note's weaker displayed K>=1 is valid throughout odd L>=9.
It does not substitute an actual degree for the original K gate and does
not claim an unverified equality K=W.

The pool operation at a0 borrowing pOO is legal because both old neighbors
c2 and d2 are joined to both ordinary pair endpoints. Both of those old
neighbors are nonordinary. The earlier double-theta classification relied
on there being at most two other-branch vertices, which this old circle
does not satisfy. This is a valid reason that the previous proof does not
automatically cover the larger carrier.

This example does not prove that all earlier recipes fail or that no legal
exit exists. The main text explicitly declines those claims, as well as
positive overload, a deficient cut, or impossibility of an extension.
That limitation is appropriate: original qualification and a failure of a
previous exhaustiveness hypothesis are all that this example establishes.

## Evidence limits and preservation

The two finite executions concern only the same N=40 double-theta graph.
Section 11 was checked algebraically, without another graph order or sweep.
The original and additional raw results, commands, inputs, code hashes,
stdout, stderr, exits, and seals are separately preserved. This integration
review is sealed alongside the additional cross-sharing pass and does not
edit any previously frozen artifact.

The main note's scoped auxiliary-union conclusion and explicit statement
that the main conjecture remains open are retained. This review does not
certify historical issue or remote-branch status, which are outside its
assigned mathematical integration scope.

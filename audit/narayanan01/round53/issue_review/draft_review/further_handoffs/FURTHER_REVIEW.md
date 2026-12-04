# R53 supplementary review: historical correction and all-core exclusion

## R26 correction accepted

The corrected `research/NARAYANAN_01_ROUND26.md` was hashed before reading:
SHA256 `1e9a11442766761d22f266bcab2329ffce5113266299d8099416b1bf10f30d93`.
**F53-I1 is repaired by the drafter and independently accepted.**

The new sentence does not assume that the root is adjacent to both borrowed
endpoints; it observes that additional missing cross edges only increase r.
The added transparent note gives the exact executed e=18 witness with
missing F edge {18,0} and r=31. The prefix before this paragraph, the entire
tail from the original normalization onward, and the displayed r lower
bound were compared mechanically with the initial Git source. The only
tail byte difference is the addition of a terminal newline. The original
inequality, gate and exclusion are unchanged. See
`ROUND26_correction_check.json` and `ROUND26_correction.diff`.

The initial issue review and its old source hashes remain sealed as the
record of the pre-correction state; they were not overwritten.

## All-core short-pool exclusion accepted

Reviewed draft:
`audit/narayanan01/round53/root_classification/DRAFT_GENERAL_SHORT_CLASSIFICATION.md`,
SHA256 `63238ee48cd3afa58cefbc928f58286eb3b439906d78ce2d2ff26aaca4ed2acb`.
The preread hash gate and a byte-identical snapshot are preserved here.

**The positional classification and the all-core original-K exclusion
are mathematically accepted. No P0 or P1 defect was found.** They are a
partial classification, not a complete source-union repair for the other
C4 core patterns.

The legal short inverse has root v in the selected core support, an
actual adjacent borrowed block with h core vertices, and j=k−h remaining
core vertices. Thus Q has 1+j core vertices and M has 2m−2+h core endpoints.
The nine listed cells exhaust j,h in {0,1,2} with j+h=k. The draft correctly
keeps adjacency, source legality and original qualification separate from
this positional list.

The literal fixed core has exactly the seven claimed triangles. An
independent checker, importing no author code, reconstructed the twelve
vertices and the prescribed core edges. It found:

| Core triangle | Total external F incidences | Largest incidence count on any four external core vertices |
| --- | ---: | ---: |
| 068 | 7 | 6 |
| 06(10) | 7 | 6 |
| 0(10)x | 6 | 5 |
| 457 | 7 | 6 |
| 479 | 5 | 5 |
| 568 | 7 | 6 |
| 578 | 7 | 6 |

Every total-seven row has exactly the five external vertices displayed
in the draft. Thus any four external vertices omit at least one positive
incidence and meet at most six. The remaining two triangles have total
incidence at most six already. This verifies the finite-core premise of
the proof; the core graph does not depend on q or e.

For a pool inverse with an all-core triangle, all ordinary matching
endpoints are F-adjacent to every Q vertex. Hence r=3b−e_F(Q,B), with
b=2m−2+h. If m=3,b=4, r>=6 and K<=1/A<1. If m=3,b>=5, r>=8 and
K<=1/(3A)<1. If m>=4, r>=6m−13 and the positive-part numerator is at
most 1/3, again giving K<=1/(3A)<1. The extra satellite terms are exactly
zero. Since A=2/3+e/[2(e−1)]>1 for every actual even circle length e>=4,
the result is uniform in the long-circle length and tour.

The argument specifically uses the matching-endpoint count forced by
a **pool**. It does not discard legal all-core short receiver inverses
elsewhere. A wholly-core C4 has no originally qualified short pool inverse,
but its long-channel occupation and whole-profile repair remain open.
The three remaining mixed positional cells are explicitly left without
a completed common table. The j=0 formulas also follow directly from
d_M(v)=4−h+xi; the draft does not import the one-core B policy into the
different j=1 matching geometry.

## P2 notation scope and agreed integration treatment

The draft table's k=0 reference to the R52 ordinary-C4 domain is shorthand;
the actual theorem requires e>=30. The completed k=1 domain requires
e>=28. The positional classification and all-core exclusion do not require
those same thresholds. To avoid interpreting the shorthand as a theorem
extension, the drafter agreed to preserve this original proposal unchanged
and place the explicit e>=30/e>=28 restrictions in the integrated ROUND53
table. **That treatment is accepted.** Verification of the eventual
integrated table remains bound to its own exact manuscript hash; this
report does not assert that an unseen future integration is already fixed.

## Actual execution and boundary

`check_fixed_core_independently.py` exited zero with empty stderr. It
checked the fixed core's 220 three-vertex subsets and, for each of its
seven triangles, all 126 four-vertex external subsets. These are exactly
the fixed incidence statements used above; it varied no graph order,
ordinary-clique size or long-circle length.

Checker SHA256:
`a09d7da646a3d0e53bf0934376b293451d48aa55298608e50929e2cdd888f31f`.
Scientific stdout SHA256:
`fe5797beb787107f5fdb6a252fb813edd75a7cdf9db41ef695312f007b96e125`.
The actual command and all output are retained under `core_execution001/`.
The unbounded gate exclusion uses the displayed analytic case split, not
extrapolation from the finite core table. No Lean or future frozen verifier
package was read or executed by this supplementary review.

# O-D6 review: exact imported positive contracts

This is a read-only contract/domain subreview for the independent O-D6
Reviewer. It does not grade the complete new manuscript or draft any repair.

## Source identity

The observed repository HEAD is
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
Each of the five files below was compared byte-for-byte against
`git show <that commit>:<path>`; all comparisons were equal.

| Source under `research/` | SHA-256 at the pinned commit |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |

No author checker, old mathematical checker, SG evaluator, SG recursion,
recursive game tree, parameter sweep, or CI was run. The only executed
Python was read-only byte hashing and source comparison.

## Exact statements and permitted substitutions

The symbol `t` below merely renames the corresponding source parameter.

| Draft label | Exact accepted statement | Exact source | Requested use | Domain result |
|---|---|---|---|---|
| Jold | `G(2,0,0,0,t)=1` for every odd integer `t>=1` | Cgap Section 2, equation (5), displayed at line 118; family defined at line 95 | `t=d`, odd `d>=3` | Inside the stated domain |
| Lold | `G(1,1,0,0,0,t)=2` for every odd integer `t>=1` | Cgap Section 3, equation (6), line 146; family defined at line 122 | `t=d`, odd `d>=3` | Inside the stated domain |
| Kold | `G(2,0,0,0,t,0)=2` for odd integers `t>=3` | Cgap Section 4, equation (7), line 165; domain and family at line 150 | `t=d`, odd `d>=3` | Includes the smallest use `d=3`; no claim at `t=1` or even `t` is supplied |
| F3 | `G(1,0,0,0,t,1)=2` for every odd integer `t>=1` | U1 obstruction Section 4, equation (4), lines 139-140 | `t=d`, odd `d>=3` | Inside the stated odd domain |
| Dold | `G(2,0,0,t,1)=2` for odd integers `t>=3` | Second-zero-last-reply Section 2, equation (2), lines 54-61 | `t=d`, odd `d>=3` | Includes `d=3`; no even-parameter formula is imported |
| Actual M1 source | `G(1,1,c,1^q,0,1)=2` for even integers `c>=4` and integers `q>=0` | Two-left-ones Section 3, equation (3.1), lines 190-194, using its hat definition at lines 16-17 | `c=4,q=0`, giving `(1,1,4,0,1)` | Exactly in the stated domain and explicitly covered by the source's `q=0` base argument |

F3's full source equation also gives value 1 at every positive even
parameter. The requested O-D6 applications use only its odd half. The
S2 family definition is `F_{d,k}(q)=(d,1^q,0^k,1)` and
`hat(W)=(1,1,W)`, so the tuple in the last row is an exact expansion of
the source notation, not an inferred extension.

## Dependency boundary

The inspected bodies support the following limited dependency statements.

- Jold uses the actual `t=1` conjugate `(1,4,0)`, the old hook and row
  statements, the P drop, and a call at `t-2`. It does not depend on the
  new O-D6 families or on Cgap's final conclusion.
- Lold uses the actual `t=1` conjugate `(1,4,1)`, Jold, the old row and
  hook contracts, its fixed drop, and a call at `t-2`. It does not
  depend on the new O-D6 families or on Cgap's final conclusion.
- Kold uses Jold and its three full-domain zero rows. Its proof is
  nonrecursive and explicitly includes the `t-1=2` endpoint.
- F3 is proved in the U1 source from its actual `c=1` conjugate
  `(1,1,4)`, the earlier R3 recurrence, old F2 and hooks, and a call at
  `c-1`. The U1 source is an earlier input; it does not call the new
  O-D6 support families.
- Dold uses the positive odd/even F2 contract from the earlier
  terminal-two support and old P/row facts. Its boundary use is
  `t-1=2`, explicitly inside F2's positive even domain.
- S2 equation (3.1) uses the older bare F theorem, its prefix reply
  lemma, its all-P suffix lift, and the already proved small-width
  equations (2.2)-(2.3). The actual `c=4,q=0` case is covered before
  the induction on `q`; there is no required `q=-1` call.

The Cgap and U1 documents retain historical frozen-companion language
in their preserved mathematical bodies. Their current status headers
explicitly state acceptance of the stated companion premises. More
specifically, the three J/L/K formulas imported here do not depend on
the later Cgap conclusion. The accepted-input assumption is not being
re-proved by this subreview.

## Conjugation rule

`CRIM4_COMPOSITION_GAME.md` Sections 1-2 specify the exact encoding
`E^(c1) N ... E^(cr) N` and identify moves with row or column deletion.
Ferrers transpose exchanges those two deletion operations, including
the empty position. It is therefore an isomorphism of these finite
impartial game graphs and preserves the SG value.

For this bottom-to-top boundary orientation, transpose is reversal
followed by exchanging `E` and `N`. That exact operation and SG
invariance are explicitly stated in Cgap Section 1, lines 62-65.
U1 Section 1, line 40, also identifies conjugation as an established
input; it supplies explicit row-length conjugations in Section 2.
The word involution sends canonical words (initial `E`, final `N`) to
canonical words and exchanges boundary deletion and its normalization.

The separate O-D6 review must still verify the actual two concrete
words for its claimed M1 conjugation; this source-contract subreview
does not treat a cited conjugation identity as a computed observation.

## Severity and scope verdict

- **P0: none found in the six imported statements, their cited numbering,
  or their requested parameter substitutions.**
- **P1: none found in this contract/domain subreview.**
- **P2: keep the domain restrictions visible.** In particular, neither
  Kold nor Dold supplies an odd-parameter theorem below 3, and S2
  equation (3.1) supplies no `c=2` case. No such extrapolation occurs
  in the requested calls.

This accepts only the source-to-call contract mapping. It is not a
verdict about the full O-D6 manuscript, U-D6's exact value, an O-D6
exclusion, or any larger parent statement.

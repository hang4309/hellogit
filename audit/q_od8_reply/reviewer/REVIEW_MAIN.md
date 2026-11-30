# Independent review: E=2 closes exactly O-local D8

## Verdict and exact input

**ACCEPT. P0: none. P1: none. P2: the pointwise/global, boundary and local-index guards below, all respected.** No mathematical repair or replacement proof was written.

Manuscript: `CRIM4_Q_O_D8_REPLY_TWO.md`, SHA256
`07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db`.

Old-source pin: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`. The three companion hashes in the text were checked and all three companions were independently accepted by this Reviewer before the combined main verdict. Hashes and source identities are recorded in the actual execution evidence.

The accepted result is

\[
G(E_d)=G(2,1,0,0,1,d,0,1)=2\quad(d\ge3\text{ odd}).
\]

With the two actual edges O_d D8 -> S_d and S_d M12 -> E_d, where
S_d=(1,1,1,0,0,1,d,0,1), this proves S_d!=2 and closes exactly O-local D8. It does not supply an exact S or O value.

## Complete mex and exact sources

The Reviewer independently reconstructed 13 legal operations and 10 different E children. Every operation and complete affine child was compared with the frozen table. All 45 unordered row-pair equations were solved on odd d>=3. The only duplicate groups are M23=M34=M45 and M67=M78.

All ten canonical-word profiles were regenerated with actual minimum exponents. Their final states, in table order, are

`12, 5, 5, 5, 5, 5, 5, 5, 5, 2`.

Each actual seed is EE-fixed; the central d-1 minimum is 2 and the merged d+1 minimum is 4. The drop child retains its final zero and its accepting state 2 holds throughout the domain.

The eight proof replies were independently checked as single legal moves from the displayed child:

| E child | Actual reply | Exact target theorem |
|---|---|---|
| D1 | M56 | CF_(d+1)=2, Four I.7, even d+1>=4 |
| D2 | M56 | New R_(d+1)=2, even d+1>=4 |
| D5 | M12 | New V_d=2, odd d>=3 |
| D6 | M56 | New F_d=2, odd d>=3; 1+(d-1)=d |
| M12 | D4 | New V_d=2; the isolated coordinate becomes a retained zero |
| M23/M34/M45 | D4 | New F_d=2; the isolated coordinate becomes a retained zero |
| M56 | D1 | CF_(d+1)=2, even d+1>=4 |
| M67/M78 | drop | Old B_d=(2,1,0,0,1,d)=2, Short-K Section 4 / (1), odd d>=3 |

The D8 child is exactly the old U_d=(2,1,0,0,1,d,0,0)=1 from O-M12 Right Section 3 (6), odd d>=3. Its rejecting DFA state was not used as evidence of value one. Drop supplies zero. These ten certificates cover the entire option set and give mex 2.

No no-one statement was promoted to an exact value-two theorem. No E or O induction is used in this new mex proof. The smaller even parameters inside F and V are discharged by their separate, actually reviewed CF2 and R2 endpoints.

## Independent scope reconstruction

The Reviewer read the exact pinned Q Section 34 and current header of the old O reduction. Both leave D2,D8,M89 as the current universal noncentral residuals. Preserved historical four/six/eight/nine-row lists were not used as current state.

As a supplemental check, the old complete O table was regenerated: 16 raw operations, 14 different children and 91 all-domain pairs, with all 14 DFA profiles matched. Only the old table's explanatory D1 label and local aliases were normalized for parsing; the source bytes and mathematical tuples were unchanged. The exact current Q residual tuples were compared with these generated O children.

After removing only D8, the noncentral residuals are

\[
(1,0,1,0,0,1,d,1,1)\quad(D2),\qquad
(1,1,1,0,0,1,d,2)\quad(M89).
\]

The central child remains
\(C_d=(1,1,1,0,0,1,d-1,1,1)\).
Its actual D7 move reaches O_(d-2), with a strict rank decrease of one. The old fixed O1 conjugacy was separately checked by full word reversal/exchange and Ferrers transpose:

\[
(1,1,1,0,0,1,1,1,1)\cong(1,1,1,1,3,1,1).
\]

The old accepted O theorem supplies exact value 2 for this actual base. Consequently the pointwise criterion has three conditions in general, and only two at d=3. For d>=5 the central exclusion still needs the smaller-O premise. The all-odd O=2 statement is equivalent to the two universal noncentral exclusions; neither side is proved by this package.

The Reviewer also regenerated the original X_d(6,2) operations: 18 different children, with 153 all-domain pair checks, and verified the original D4 -> H -> O coordinate identification. The accepted current scope stays 13/18 closed for odd d>=5, with D3,D4,D5,M23,M45 open; at d=3 original D7 is additionally open and the count stays 12/18. O-local D8 is distinct from the original parent's already closed D8.

These old-context reconstructions, the accepted O1 check and original-parent checks are supplemental scope verification. They are not added to the manuscript package's six new complete tables or three new conjugacies.

## Evidence and actual execution

`commands/main_01/` ran once and exited 0, with empty stderr.

- UTC start: `2026-11-30T21:59:12.185415+00:00`.
- UTC finish: `2026-11-30T21:59:12.262690+00:00`.
- Executing script SHA256: `ac056d85020709bab785ee49f7161384328771c1319f9212f6d685173aa60a22`.
- Exact pre-execution script, core, contract-module and runner snapshots are retained.

`main/observations.json` contains the full generated E proof objects and the separately labelled scope checks. The evidence index retains real argv, UTC, exit codes and raw streams. No author checker/output, recursive SG computation, game tree, parameter sweep, old mathematical checker or CI was used.

P2 guards: the new result closes one O row; three general pointwise conditions differ from two universal noncentral conditions; d=3 is discharged by the real old O1 base; old positive contracts keep their exact parity and lower bounds; no O=2, original D4 closure, original-parent equality, general Q=3 or staircase result follows yet.

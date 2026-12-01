# Narayanan round 5 — independent publication verification

## Verdict

**PASS for the frozen publication-input bundle and exact public-command reproducibility.** No new P0, P1, or P2 bundle defect was found. Two inherited P2 editorial/link items are recorded below and are not release blockers. The original conjecture remains open. This is internal mechanical release verification, **not mathematical proof certification, external peer review, priority certification, Lean verification, or a claim that the conjecture is solved**.

This pass began with fresh context and no proof-drafter/reviewer role. A second fresh, read-only subagent checked wording and scope after independently verifying the same frozen inputs; it ran no diagnostics and wrote no files. Neither verifier altered the repository or manuscripts.

The release assembler still needs to copy these verification artifacts into the anticipated `audit/narayanan01/round5/verify_bundle/` directory and create the repository-root-relative final `PUBLICATION_SHA256SUMS.txt`. Those two anticipated destinations were explicitly excluded from missing-link defects for this input-stage review.

## 1. Frozen inputs and deliverable identity

Before any supplied manuscript or publication content was read, the input manifest was checked against the independently supplied SHA-256:

`4b8d367ca56847ff11fa6fbd628b591825f7b7cea145a77cf0b616f3b864ece2`

All **21** entries matched. The manifest and all 21 inputs matched again after all public commands and inspections. The manifest itself was never rewritten. The per-file before/after values are in [results.json](results.json).

The three proof files also match the explicit README table values:

| File | Recomputed SHA-256 |
|---|---|
| `research/NARAYANAN_01_ODD_SPLIT.md` | `70eeb3ecc09261f56efe1497397b7e506eaa21e5320f991a6194a28cfd9c536c` |
| `research/NARAYANAN_01_TWO_ODD_JOINT_HALL.md` | `c2b55f3dfabdabb49eabf9631075bb30bb257e85d38402ca01642938010b87c2` |
| `research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md` | `5b3094911bfbaa6fa9a1b6720dad1a9f5815016a2831fa077a77b933cc3924cd` |

Sixteen further reviewer-provenance hash records were recomputed successfully: split/capacity directory checksums, joint manuscript/dependency/artifact records, and capacity input records. Historical scratch paths were treated as provenance; the capacity draft record was checked against the published equivalent proof file, as the README explains.

## 2. Actual public command execution

The following commands were extracted from the README bash block and **actually executed once each**, unchanged, from the checkout root. No extra graph cases or old-round diagnostic programs were run.

```bash
python3 audit/narayanan01/round5/review_split/check.py \
  --draft research/NARAYANAN_01_ODD_SPLIT.md \
  --baseline research/NARAYANAN_01_EVEN_SKELETON_HALL.md

python3 audit/narayanan01/round5/review_joint/check.py

python3 audit/narayanan01/round5/review_capacity/check.py \
  --draft research/NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md
```

| Command | Exit code | Stdout bytes | Stderr bytes | Exact archived stdout comparison |
|---|---:|---:|---:|---|
| Split | 0 | 4,149 | 0 | byte-for-byte identical |
| Joint | 0 | 3,164 | 0 | byte-for-byte identical |
| Capacity | 0 | 2,021 | 0 | byte-for-byte identical |

| Command | Actual stdout SHA-256 |
|---|---|
| Split | `ba261ae360a631c55b5d0c910d8a71439b5a81a593ff6d3e6919086ca59b5a8c` |
| Joint | `e4c7a83727ff9a084d56f3681515dcb24292751f82bb7b939e3c176d24416a26` |
| Capacity | `a7532a1ece63f641d339aed76968c804c74a76d79da150c5929ec15bdc506c3b` |

Full, unabridged stdout and stderr, the literal commands, exit codes, and output hashes are preserved in [raw_run.log](raw_run.log) and [results.json](results.json). The execution output supplies observed counts and rational values; it is not merely a printed PASS. In particular, it reproduces the advertised equal-length split inverses, joint T33/T35/T55 loads, the complete-support L=23 fractions, and the n=7/n=13 complete-F capacity differences. These remain diagnostics of explicitly scoped arguments, not proof of universal claims by finite testing.

## 3. Repository scope and byte preservation

The checked-out branch is `narayanan-01-20261201`; HEAD remains the supplied continuation baseline `f0b4e7074e90e1d1d0e66e43ea56c4e147850555`.

A direct byte/mode comparison against every one of the baseline's **208 tracked files** found exactly two changed old files:

- `HANDOFF.md`
- `research/NARAYANAN_01_STATUS.md`

The other 206 tracked files retain their baseline bytes and modes. In particular, Lean, Lake, workflow, CRIM, and prior proof/evidence files are unchanged. The index has no staged difference from the baseline. All 19 present additions fall within the three permitted new proof-note paths or `audit/narayanan01/round5/`; no unexpected addition was found.

The last **16,619 bytes** of HANDOFF are identical to the continuation-baseline tail and have the required SHA-256:

`1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`

This checks the supplied historical-tail identity exactly. The referenced main commit object is not available in the local checkout, so this verifier did not independently fetch that object or query protected remote refs.

`Narayanan01.lean` is byte-identical to its baseline and has SHA-256:

`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`

Its unchanged open obligation is exactly:

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

No Lean/Lake command or CI job was run by this verifier. Publication wording correctly limits historical compilation evidence to interpretation and boundary lemmas and explicitly denies new round-5 structural Lean/CI evidence.

## 4. Target and mathematical-scope publication checks

The original target remains **every integer n≥1 and every simple undirected graph G**, with `C(G)=per(I+Adj(G))`. Hamilton objects are vertex orders with consecutive adjacency, no last-to-first closure, reversal counted separately, and the one-vertex count equal to one. The matrix remains symmetric 0/1 with diagonal one. Auxiliary density/source-domain hypotheses and fractional Hall weights do not replace that target. Evidence: HANDOFF lines 3–6, STATUS lines 10–24, and the unchanged Lean definitions.

The wrapper and manuscripts keep these distinct scopes clear:

- The joint certificate concerns empty residual path, exactly one odd cycle, and sources meeting `K+S+C+P≥1`. Its old-main union preserves the old parameter hypotheses; the separate Δ=4,k=6 T33 reservation is not silently merged.
- Complete-F total capacity and the deterministic global rank injection concern all one-odd full-cover sources. That injection is not advertised as direction preserving or as arbitrary-F local Hall.
- Enlarging to all-negative sources is a different domain; the positive-layer cutoff obstruction is not confused with failure of one-odd total capacity.
- Same-model, role-separated internal review is not represented as external peer review, priority evidence, or formal proof.

The original all-graph conjecture, sources below the new row criterion, common T0 allocation for chordless odd-cycle sources, multiple-odd negative sources, nonempty residual paths, the K4–bridge–triangle collision, and the stated low-Δ/exceptional boundaries remain openly unfinished. These are acknowledged research limitations, not newly discovered publication defects. This verifier did not recertify the manuscripts' mathematical proofs.

## 5. Link checks and severity findings

All nine Markdown files in the delivered content scope were checked, including the full preserved HANDOFF tail: 41 relative-link occurrences, no relative fragment links. Of these, 36 resolve now; two are the authorized future verification directory and publication manifest; three are inherited missing historical targets. No new Narayanan relative-link target is missing. The 32 external-link occurrences were not network-checked because network access was prohibited for this verification.

| ID | Severity | Origin and evidence | Effect |
|---|---|---|---|
| P2-EXISTING-01 | P2 | STATUS line 22 says “left-hand permanent count” after displaying `H(G)≤C(G)`. The exact phrase is also present at baseline line 22. | Positional wording slip only; no altered quantity, quantifier, or theorem. |
| P2-EXISTING-02 | P2 | HANDOFF lines 252, 272, 324 link to absent `research/CRIM4_COMPOSITION_GAME.md`, `research/CRIM4_ONE_DOMINO_OPTIONS.md`, and `research/CRIM4_T_FAMILY_OPTION_AUDIT.md`. All three links lie in the byte-preserved tail; all three files were already absent at the continuation baseline. | Historical navigation limitations only. No restoration or tail edit was performed. |

**New bundle defects:** P0=0, P1=0, P2=0. **Inherited advisory items:** P2=2. No blocker was found.

## 6. Limits and retained evidence

Remote issue/protected-ref claims were checked for consistency with the frozen `initial_state.json`; this pass made no new network requests and cannot independently establish later remote state. It made no repository/frozen-input mutation, proof fix, additional graph enumeration, previous-round diagnostic rerun, Lean execution, or CI claim.

The final publication manifest and copied verification directory are still to be assembled by the parent task, as authorized in advance. This report covers the frozen 21 inputs and their manifest, the permitted current checkout, and the recorded actual public executions. The final assembler should bind the delivered bytes; this report does not pretend to have checked a publication manifest that did not yet exist.

The verifier output set is [report.md](report.md), [results.json](results.json), [raw_run.log](raw_run.log), and [SHA256SUMS.txt](SHA256SUMS.txt). The verifier checksum file binds the first three and excludes itself.

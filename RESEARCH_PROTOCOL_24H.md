# 24-hour Pro research protocol

**Purpose:** replace a short, single-pass chat attempt with a persistent, evidence-driven research sprint. This is a research budget and execution specification, not a promise that one model can solve an open problem in 24 hours.

## Operating rule

Use GPT Pro / Astra Pro in Work mode when available, with code execution, persistent files, internet research, and GitHub access. The target is a **24-hour research window** with checkpoints and resumable state. Do not burn tokens merely to keep a session active: time must be spent on new derivations, counterexample search, source verification, formalization, independent review, or reproducibility. If the platform ends a session or imposes a quota, save a checkpoint and resume in a later session without losing state. Never claim continuous 24-hour model execution unless the runtime actually proves it.

The model must not claim that it can control its own subscription tier, quota, or hidden compute. If the selected model is not Pro, report that before work begins.

## Hard acceptance gates

A result cannot be called a solved open problem unless all applicable gates pass:

1. **Source gate:** archive the exact original statement, version, date, definitions, quantifiers, and all assumptions. Check later versions and errata.
2. **Independent mathematics gate:** derive the proof from a clean context, not by paraphrasing the drafting transcript. Include a line-by-line proof obligation list.
3. **Counterexample gate:** test boundary cases, degenerate cases, parity classes, small parameters, and adversarially generated examples. Use computation to falsify, not to replace, proof.
4. **Lean gate:** encode the exact original proposition in Lean 4 + Mathlib, not a weakened surrogate. No `sorry`, `admit`, custom axioms, unsafe escape hatches, opaque oracle, or unreviewed external theorem.
5. **Kernel/build gate:** pin the Lean toolchain and Mathlib revision; run `lake exe cache get` and `lake build`; preserve full logs and exit codes. Run the target file and full project build. Inspect theorem dependencies with `#print axioms` and inspect all imported axioms or trust boundaries.
6. **Statement correspondence gate:** compare the Lean theorem against the source statement item-by-item: domains, positivity, integer/rational casts, denominator nonzero, quantifiers, hypotheses, conclusion, and all exceptional cases.
7. **Independent audit gate:** a second researcher/model receives only the source statement, proof files, and explicit audit checklist, not the drafting chain of thought. Prefer a genuinely different model family or a human mathematician. Same-model subagents are not independent evidence.
8. **Novelty gate:** search exact statement, equivalent formulations, stronger generalizations, cited papers, MathOverflow, arXiv, zbMATH/MathSciNet when accessible, OEIS cross-references, and author pages. Record search strings, databases, dates, and gaps. Contact authors only with user approval.
9. **Reproducibility gate:** a clean clone on a fresh runner must pass the pinned build and verification commands. GitHub Actions is the default independent machine check.
10. **Release gate:** only after gates 1–9 may the repository use "formally verified proof of an open conjecture". Before then use "proof candidate; formalization/review pending".

Lean compilation verifies the formalized theorem relative to Lean's kernel and declared axioms. It does **not** establish that the formalized statement matches the intended conjecture, that the result is novel, or that the original source remains open.

## 24-hour schedule

### 00:00–02:00 — environment and source freeze

- Confirm the selected model and mode; record model name as exposed by the UI, not guessed.
- Create a persistent work directory and Git branch.
- Capture the exact paper version, source PDF/HTML, OEIS snapshots, and source checksums.
- Install/initialize Lean 4 + Mathlib using a pinned stable toolchain. Do not follow an unpinned `master` toolchain.
- Verify `lean --version`, `lake --version`, Mathlib dependency revision, and a minimal theorem build.
- If network or installation fails, move formalization to GitHub Actions or another authorized online runner. Do not mark Lean unavailable forever after one failed local attempt.

### 02:00–05:00 — re-audit the previous lead

- Re-derive the Miller et al. Conjecture 4.2 proof from the source, independently of the previous assistant's prose.
- Verify the Vieta descent is correctly attributed to the source and prove only the claimed new gcd classification.
- Search for exact and equivalent formulations; inspect the latest source version and citations.
- Generate adversarial examples and test every parity branch.
- Write a proof obligation table before Lean coding.
- Kill or downgrade the lead immediately if a counterexample, source mismatch, known proof, or hidden assumption appears.

### 05:00–10:00 — formalize the exact theorem

- Create a pinned Lean project using stable Lean 4 + Mathlib.
- Define the original rational equation faithfully; prove an equivalent integer equation only after proving equivalence.
- Formalize gcd normalization and the divisibility lemma.
- Formalize each of the k=3,4,6 residue cases and the six attainment examples.
- Build after every lemma. Never accumulate hundreds of lines before the first compile.
- Use `#print axioms` on the final theorem and relevant helper theorems.
- Preserve complete compiler output.

### 10:00–14:00 — independent proof and formalization attack

Assign separate tasks:
- Reviewer A: attack the informal proof, find a missing case or invalid cancellation.
- Reviewer B: attack the Lean statement correspondence and hidden assumptions.
- Reviewer C: search literature for equivalent/stronger prior results.
- Reviewer D: attempt a counterexample or alternative derivation.
Each reviewer must report methods and evidence, not merely "looks correct".

### 14:00–19:00 — broaden the attack surface

- Revalidate the highest-ranked candidates from the 32-item pool; do not assume old status labels are current.
- Select at most 3 additional problems with explicit reasons.
- Spend a bounded block on each: source audit, known-results map, small counterexample search, one theoretical route, one adversarial route.
- Prefer a short exact theorem, counterexample, or formally verified sub-result over vague progress.
- Record failed routes and kill criteria.

### 19:00–22:00 — clean-room replication

- Start a fresh worktree or runner from a clean clone.
- Reinstall from pinned files and run the entire verification workflow.
- Verify the SHA-256 manifest, all tests, the target theorem, and the dependency/axiom report.
- Ask an independent reviewer to reproduce at least the central lemma without access to the original derivation transcript.
- Resolve every discrepancy. If unresolved, downgrade the result.

### 22:00–24:00 — final audit and release decision

Produce:
- exact source statement and version;
- complete human-readable proof;
- complete Lean project with pinned `lean-toolchain` and `lake-manifest.json`;
- compiler logs and `#print axioms` output;
- counterexample and computation scripts with bounded ranges clearly labelled;
- independent review reports;
- novelty search log with dates and exact queries;
- AI disclosure and author-contribution statement;
- final status decision: solved candidate / formalized but not novel / partial result / counterexample / unresolved.

Do not publish a "solved" claim if any hard gate is pending. It is acceptable to publish a carefully labelled research note or keep the repository private pending review.

## Resource allocation

Use the first 3 hours to determine whether the lead is worth formalizing. After that, allocate:
- 35% to proof development and formalization;
- 25% to adversarial review and counterexamples;
- 20% to novelty/source audit;
- 15% to clean-room replication;
- 5% to packaging and reporting.

Do not interpret 24 hours as permission to waste compute. If the result is killed, pivot immediately. If all gates pass early, use remaining time to attack a second candidate rather than inflate the report.

## Lean/Mathlib setup references

Use official installation and project instructions:
- https://lean-lang.org/install/manual/
- https://leanprover-community.github.io/install/project
- https://github.com/leanprover-community/mathlib4
- https://github.com/leanprover/lean-action

The Mathlib cache command is `lake exe cache get`; then run `lake build`. Pin the exact toolchain and dependency manifest in the repository. A clean GitHub Actions run with `leanprover/lean-action@v1` is required before release.

## Mandatory checkpoint format

Every checkpoint must include:
- timestamp and elapsed research window;
- model and mode as actually reported by the UI;
- active candidate and exact source version;
- completed proof obligations;
- compiler status and exact command/output;
- counterexamples tested and their finite bounds;
- literature queries and sources checked;
- current blockers;
- kill/continue decision;
- next concrete task;
- commit SHA and artifact paths.

No generic "still working" updates. Every checkpoint must preserve state and provide evidence.

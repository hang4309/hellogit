## Current live state — 29 November 2026

- The latest `main` contains the README, STATUS, HANDOFF, direct source-theorem note, and [unrestricted automaton family reduction](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md). Re-fetch the branch head on restart rather than relying on a recorded SHA.
- CRIM branch `crim4-staircase-sg-20261129` head: `7ffade82b790acf7a45413c058a20b6daf4e9ae3`. It includes the all-parity P/N checker, the updated [staircase proof plan](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_STAIRCASE_SG_PROOF_PLAN.md), the [positive-nimber mex plan](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md), and the updated one-domino option note.
- Draft PR #5 remains open and unmerged. GitHub reports `mergeable_state=clean`; it remains Draft. Do not merge without user approval.
- Expanded CRIM P/N automaton transcription audit: [run 46238697015](https://github.com/hang4309/open-math-research/actions/runs/46238697015), successful. It checked 37,884 parameter tuples through total 40 across every parity class. Latest branch Lean CI: [run 46240199656](https://github.com/hang4309/open-math-research/actions/runs/46240199656), in progress at last check. Latest main Lean CI: [run 46239754297](https://github.com/hang4309/open-math-research/actions/runs/46239754297), successful. These repository Lean builds are not CRIM formal proofs.
- The unrestricted symbolic P/N criteria are: `Z_L` is P iff outer lengths `u,w` have opposite parity; `Z_R` is P iff `u,w` have the same parity; `D` is P iff outer lengths `a,c` have the same parity; `T` is P iff `a,b` have opposite parity; `P(a,b)` is never P. These follow from Raghav's public 17-state automaton, not from the finite checker. The first positive-nimber attack is now recorded in [CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md](https://github.com/hang4309/open-math-research/blob/crim4-staircase-sg-20261129/research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md): T-family SG-0 options are explicit, and a candidate SG-1 option pattern passed 40 C and 16 independent Python parameter checks; the no-SG-2 response map remains open.
- A Gmail search for new CRIM notices after 29 November returned no new messages; older failed-run notifications refer to historical commits.
- The C/Python CRIM SG verifier sources were not changed. Their last strict successful runs remain [C run 46205562280](https://github.com/hang4309/open-math-research/actions/runs/46205562280) and [Python run 46205578532](https://github.com/hang4309/open-math-research/actions/runs/46205578532).

# Research handoff — 2026-11-29

Canonical public repository: https://github.com/hang4309/open-math-research

This file is the restart point for a fresh ChatGPT conversation. Fetch current GitHub state before acting; SHAs and Actions statuses can change.

## Operating rule: prior-art gate

The user requires this order for every candidate:
1. Read the exact latest primary statement and version history.
2. Search GitHub first: repositories, code, issues, PRs, commits, releases, and equivalent formulations.
3. Search papers and cited-paper chains: arXiv, Crossref, Google Scholar/OpenAlex/Semantic Scholar where accessible, plus conventional literature.
4. Inspect apparent solutions rather than trusting titles or README claims.
5. Check connected Gmail for correspondence and GitHub notices.
6. Record search scope and positive prior art in a durable audit.
7. If the same result already has a public proof, kill the candidate. Do not duplicate it.
8. Only admitted candidates proceed to proof, exact computation, Lean formalization where appropriate, and public GitHub publication.

Keep these categories separate: infinite theorem, fixed-parameter certificate, finite computation, conjectural pattern, and application of an existing theorem. Finite checks are never an infinite proof. Do not merge a draft PR without user approval.

## Active target: CRIM staircase Grundy conjecture

Source: Bašić, Gottlieb, Krnc, *CRIM: A Natural Game on Integer Partitions*, [arXiv:2606.16828v1](https://arxiv.org/abs/2606.16828v1), Section 5.

For the staircase partition S_n=[n,n-1,...,1], the conjecture is:
- G(S_n)=0 for even n;
- G(S_n)=1 for n=1,3,5;
- G(S_n)=2 for odd n>=7.

The paper already proves the P/N status of staircases. The even case is known; the target is the exact positive Grundy values for odd staircases.

### Prior art

The staircase formula is the k=r-1 slice of the paper's square-rectair conjecture because R^(r-1)_(r,r)=S_r.

The bounded GitHub-first search found:
- a Lean refutation of the broader square-rectair formula only at the unrelated boundary r=1,k=0; this does not refute the staircase slice r>=2;
- Raghav's public finite boundary-word computation, confirming staircases through n=15, but not an infinite proof;
- no public infinite proof or Lean theorem of the exact staircase formula in the bounded search;
- Omega Institute issue #34411 is about padded staircases, not this ordinary staircase target;
- near-square rectair counterexamples concern a different family.

Full record: [CRIM4_STAIRCASE_SG_PRIOR_ART.md](audit/priority/CRIM4_STAIRCASE_SG_PRIOR_ART.md).

### Structural reduction

Encode a partition by bottom-to-top row-length increments c_1=s_1 and c_i=s_i-s_(i-1). The legal CRIM moves become:
1. decrement a positive increment by one (trim leading zero increments if the first becomes zero);
2. merge adjacent increments by replacing them with their sum;
3. delete the last increment.

This is a merge-and-decrement composition game, not a disjunctive sum.

The staircase is the all-ones sequence. Deleting a row gives S_(n-1) for the top row, and otherwise gives
P(a,b)=(1^a,2,1^b)=S_a ⋄ [2] ⋄ S_b,
where a=n-i, b=i-2 and a+b=n-2.

It is sufficient to prove the odd-sum formula:
- G(P(a,b))=3 when a+b=1 or 3;
- for odd a+b>=5, G(P(a,b))=3 if a>b and G(P(a,b))=1 if a<b.

Then the staircase follower set is {0,3} for n=3,5 (mex 1), and {0,1,3} for odd n>=7 (mex 2). The central decrement 2->1 gives an even staircase, hence SG 0.

### Four child-family conjectures

The options of P(a,b) split into:
- Z_L(u,v,w)=(1^u,0,1^v,2,1^w), u>=1;
- Z_R(u,v,w)=(1^u,2,1^v,0,1^w), u>=0;
- D(a,b,c)=(1^a,2,1^b,2,1^c);
- T(a,b)=(1^a,3,1^b);
- even-sum P children.

Finite exact data suggest:
- for even u+v+w>=6, Z_L has SG 2 iff middle gap v is even; Z_R has the reverse parity;
- T has SG 2 for even a+b>=6;
- for odd a+b+c>=5, D has SG 2 iff middle gap b is even;
- for even-sum P of total m>=6, SG is 1 if a>b, 3 if a<b, and diagonal value 5 at m=6 / 4 for even m>=8.

These are conjectural formulas, not theorems.

If all four family statements are proved, the mex argument gives the odd-sum P formula. For a>b and b=0, use P(a-1,0) to supply SG 1; for b>=1 use P(a,b-1). For a<b, even-sum P children avoid SG 1. Z and D children avoid SG 1 and 3; T supplies SG 2.

Full option taxonomy: [CRIM4_ONE_DOMINO_OPTIONS.md](research/CRIM4_ONE_DOMINO_OPTIONS.md). Composition encoding: [CRIM4_COMPOSITION_GAME.md](research/CRIM4_COMPOSITION_GAME.md). Proof plan: [CRIM4_STAIRCASE_SG_PROOF_PLAN.md](research/CRIM4_STAIRCASE_SG_PROOF_PLAN.md).

### Proven subfamilies from the source

A direct source-theorem proof note, [CRIM4_PROVED_SUBFAMILIES.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_PROVED_SUBFAMILIES.md), records four infinite subfamily derivations from the source paper's OAE, EAO even-rank, and balanced-rectair meld results:

1. **Odd-total T family:** (G(T(a,b))=0) for every odd (a+b). If (a) is even, the represented partition is OAE and the OAE theorem applies. If (a) is odd, it is EAO of rank 2 and the EAO even-rank corollary applies.
2. **Even-outer Z_R family:** (G(Z_R(u,v,w))=0) for every (v\ge0) when (u,w) are even. The exact meld is (S_u\diamond R^v_{v+2,v+2}\diamond S_w); all three factors are balanced rectairs for every (v).
3. **Odd-outer, zero-gap Z_R family:** (G(Z_R(u,0,w))=0) when (u,w) are odd, by the EAO even-rank corollary. Together, the two Z_R results prove the full (v=0) slice whenever (u,w) have the same parity.
4. **Two-domino endpoint:** (G(D(0,b,0))=0) for every odd (b), by the EAO even-rank corollary; the represented partition has rank 2.

A stronger follow-up, [CRIM4_AUTOMATON_FAMILY_REDUCTION.md](https://github.com/hang4309/open-math-research/blob/main/research/CRIM4_AUTOMATON_FAMILY_REDUCTION.md), applies Raghav's public 17-state P/N automaton to all four child families. It proves the complete SG-zero branches: Z_L iff its middle gap is odd (even total), Z_R iff its middle gap is even (even total), D iff its middle gap is odd (odd total), and T iff its total is odd. It also proves P(a,b) is never SG zero. This is an application of prior public work, not a new automaton or priority claim.

The remaining work is no longer P/N classification. It is positive-nimber control: prove SG=2 on the complementary nonzero branches of Z_L, Z_R, D, and T, and prove the exact SG 1/3/4/5 values for even-sum P(a,b).

### Finite verification and exact SHA scope

Exact middle-gap parity checks passed:
- C bit-mask DP: [run 46205562280](https://github.com/hang4309/open-math-research/actions/runs/46205562280)
- Independent Python recursion: [run 46205578532](https://github.com/hang4309/open-math-research/actions/runs/46205578532)

C tests canonical boundary words through length 30 and all parameter splits fitting its table: Z_L/Z_R and T at even totals 6,8,10,12; D at odd totals 5,7,9,11; even-sum P at totals 6,8,10,12. Python independently checks the smaller range and reports 219 child-family positions.

These two CI runs tested code at SHA 15c62e200527c86a47f99884eedacbed65ab4dd6. Later commits through the inspected branch head were documentation/proof-note updates, not C/Python verifier changes. Re-fetch current branch state before proceeding.

Repository-wide Lean CI [run 46206729336](https://github.com/hang4309/open-math-research/actions/runs/46206729336) passed, but it builds the existing MNS formalization. It is not a Lean proof of CRIM.

### Next CRIM work

1. Re-fetch current branch, PR, and Actions state.
2. Prove the four child-family lemmas; do not merely extend finite tables.
3. Do not spend effort reproving P/N status: the public 17-state automaton now proves the SG-zero branches of all four child families.
4. Attack the positive Grundy values: establish SG=2 for the complementary nonzero branches of Z_L, Z_R, D, and T; then determine the exact even-sum P(a,b) values. Seek a mex induction, response pairing, or refined meld/Conway-pair invariant.
5. Check all edge cases against the option taxonomy.
6. After the combinatorial proof is stable, formalize it in Lean and add a CRIM-specific Lean CI target.
7. Keep PR #5 Draft until a genuinely useful review-ready result exists. Do not merge without approval.

## Other research lines

### MNS Conjecture 4.2
Source: [arXiv:2605.19083v2](https://arxiv.org/abs/2605.19083v2). The elementary proof and Lean formalization are in Main.lean. Latest repository-wide Lean CI run 46206729336 passed; theorem axiom closures contain only propext, Classical.choice, and Quot.sound. This is a formal proof candidate, not a global priority or peer-review claim.

### Gupta Conjecture 5.18
Source: [arXiv:2606.22614v3](https://arxiv.org/pdf/2606.22614v3). The exact fixed case (d,s)=(10,5) certificate was merged in [PR #4](https://github.com/hang4309/open-math-research/pull/4). Three transfer engines agreed; beta_4=2896 and beta_5=beta_6=beta_7=0, with hold-outs. Strict CI: [run 46197059543](https://github.com/hang4309/open-math-research/actions/runs/46197059543). This is one fixed-case computational certificate, not a proof of the uniform conjecture. A printed Appendix-B p_10 coefficient / interpolation-code affine discrepancy is disclosed in the result note and still merits author clarification.

### Killed duplicates
- OEIS A343368 Conjecture 1: already disproved in public Python/C and Lean repositories: [disproof](https://github.com/guirguispierre/oeis-a343368-disproof), [Lean proof](https://github.com/guirguispierre/oeis-a343368-lean). Draft PR #3 was closed. Do not duplicate.
- OEIS A397434: complete paper proof and multiple public Lean proofs found in [HorneSci/oeis-proofs](https://github.com/HorneSci/oeis-proofs), [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents), and [trureturing](https://github.com/the-omega-institute/trureturing). See [audit](audit/priority/OEIS_A397434_PRIOR_ART.md). Do not duplicate.

## GitHub mail monitoring

Hourly automation **Math GitHub Watch** is enabled:
- ID: Automation_5d8191847f2081919122cff2b215157f
- Timezone: Asia/Shanghai
- It checks Gmail for GitHub Actions, CI annotations, PR reviews/comments, merge conflicts, security notices, issues/releases, and cross-checks live GitHub status/commit SHA.
- Reuse it; do not create a duplicate.

The latest Gmail search surfaced a cluster of old CRIM failure notifications for earlier commits through fb3cb23. The exact parity C/Python runs above succeeded. Treat those emails as historical unless a live run at the current SHA is failing. No PR #5 review comments were present at the last check.

## GitHub state at handoff preparation

- Main SHA before this handoff file: 0c58068560a1d2454a35ebb047c83e6856448ff2.
- CRIM branch: crim4-staircase-sg-20261129; inspected SHA 09f28e1e2ae5678911dce1968e98e92800bc18f3, followed by proof-plan documentation commit f2ba812832eea82bc71a9df10404992cb856b7b1. Fetch latest head again.
- PR #5 is open and Draft, reported mergeable, with no review comments at last check. Its base SHA was older than main; compare/rebase before considering merge.
- Root STATUS.md is the short index. This file is the detailed restart note.

Fresh-chat startup: read this file, fetch latest GitHub refs and Actions, check Gmail, then resume the CRIM four-family proof obligations. Do not repeat the prior-art work already recorded here.

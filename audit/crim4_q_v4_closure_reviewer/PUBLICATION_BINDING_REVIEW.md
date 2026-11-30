# Publication binding of the approved Q v4 proof chain

## Verdict

**APPROVE the transfer of the independent mathematical review to the following
three publication candidates, identified by exact SHA-256.**

| Note | Reviewed author SHA-256 | Approved publication SHA-256 |
|---|---|---|
| H/K replacements | `95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668` | `0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91` |
| R four-right-one theorem | `1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67` | `61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d` |
| A/v4 closure | `f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43` | `bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6` |

The manifest SHA-256 is
`2af1e39ad725358d73b55a02f109357b98343c4e9c58952a9bb4b74175cd883f`.
Every candidate hash was recomputed before the updated artifact was read.
The earlier proposed R/A publication hashes are superseded and are not
approved publication identities by this report.

This is a binding of the already completed independent mathematical review,
not a new mathematical proof or a repeated test run. It is limited to these
three proof documents. Other repository status pages and the eventual
implementation package are outside this byte-binding check.

## Observed changes

The reviewer generated diffs directly from the actual author and publication
bytes, then read the complete diffs after normalizing display delimiters.
The changes are:

- author/pending-review headers become final note status and provenance;
- scratch paths become relative links to the corresponding proof notes;
- R binds the exact final H/K hash, and A binds the exact final R and H/K hashes;
- the H/K table's `t=0` is corrected to the source's parameter name `q=0`;
- R/A display-math delimiters change from `\[ ... \]` to `$$ ... $$`;
- obsolete author-only statements about no publication or review still
  pending are replaced with the audit provenance reference.

No mathematical assertion, domain, immediate-child table, reply, induction
rank, or dependency is broadened or altered. The H/K P2 notation finding is
resolved. No P0, P1, or residual P2 issue was found in these publication edits.

## Executed binding check

```text
python3 /workspace/scratch/261f044369bd/r_reviewer_bM4Cvl/check_publication_binding.py --manifest /workspace/scratch/261f044369bd/q_v4_final/note_bindings.json --out /workspace/scratch/261f044369bd/r_reviewer_bM4Cvl/publication
```

The command exited 0. It checked all six draft/final hashes, the manifest
hash, and the downstream hash references. It produced independent raw and
delimiter-normalized diffs plus `publication_binding_observations.json`.

| Artifact | Unchanged display-math contents | Unchanged mathematical tables |
|---|---:|---:|
| H/K | 4 blocks | 8 tables, after the documented q-name correction |
| R | 15 blocks | 6 tables |
| A/v4 | 18 blocks | 4 tables |

After only display-delimiter normalization, these complete proof sections
are byte-identical to the approved author versions:

- H/K Sections 2 through 6;
- R Sections 3 through 6;
- A Sections 2 through 4;
- A Section 5 after removing only its obsolete authorship/review disclaimer.

The exact new H/K hash occurs in both of R's binding locations and both of
A's binding locations. The exact new R hash occurs in both of A's binding
locations. The old author hashes and the superseded R publication hash do
not remain as dependency identities in those final notes.

The mathematical checkers were not rerun for these editorial changes.
No repository file was modified by the reviewer. The principal approved
conclusion remains `G(X_d(4,4))=2` only for odd d>=5, with the documented
even-c>=4 exclusion corollary and restricted auxiliary families.

# Independent fresh-context verification

**Verdict: PASS relative to the fixed accepted inputs. No P0, P1, or P2 mathematical finding was identified in the four frozen drafts.**

The verifier was independent of the authors and sibling reviewer. Every handed-off draft hash was checked before content was read. No author checker, observations file, or sibling review report was read. The proof inputs were read directly from Git objects at `51e8d15167099ac50de40762d6ab717c0592960a`; the checker is independent of the current checkout state.

| Frozen proof | SHA-256 |
|---|---|
| L / terminal-two V | `66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b` |
| R general strip | `c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb` |
| C3 replacement | `17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8` |
| A general strip | `64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5` |

Checker SHA-256: `c8f41803ada3c5e810bc7ba0da25827c9591dd8eb531aaf01e1b8bf9ee9d03a4`.

## Actual verification

The standard-library checker hashed 18 fixed source blobs, matched exact theorem anchors, and read only the fixed `TRANSITIONS` literal from the old automaton script. It neither imported nor executed that script. It completed **425 symbolic obligations**, with counts by stage recorded in `result.json`, and rejected **9 invalid control obligations**. These counts describe symbolic classes, not parameter samples or an SG enumeration.

All free variables range over the nonnegative integers. Central parameters are affine expressions of the form minimum + 2h. Runs remain compressed. A run decrement splits into arbitrary left/right lengths; a run merge exposes an arbitrary adjacent pair. Empty/nonempty run boundaries are explicit. X further partitions the remaining right length into 0, 1, and at least 2; A also partitions the left length into 0 and positive. The only discarded A-X classes have inconsistent constant length constraints. Thus no upper bound on a parameter is used.

### L and R

V and L each have eight raw legal operations and six children, with uniform noncoincidence checks. Finite DFA orbit closures certify every P row for all odd d>=3. V has exact option values 0 and 2. L has zero and one options, while each remaining child has one legal SG-2 reply. Bare old M is a fixed source for L and is distinct from new R M.

The R generator includes all four prefix operations, including its right interface. Paired replies reach S, D, or the bare family with central shift +4. The M(0) base uses L and K; no SG-1 R row or odd rectangle is used as an SG-2 input. The NN witness is treated separately from the NNN-only corollary. M and E lower one run length by exactly one; J lowers p+s by exactly one; X lowers n by exactly two and starts from fixed n=4. Every shifted source domain is checked.

### C3

The elementary last-three formula, I parity induction with fixed I(1), U/V/odd-K/M chain, P lower bound and value-one support, and terminal-two C2 support were independently checked through their full one-step move lists. C2 and C3 each have twelve raw operations and ten children, including the two duplicate zero-edge merge pairs; uniform noncoincidence is checked symbolically. C3 has exact zero/one witnesses and a legal SG-2 reply from every remaining child. Its DC M target is d-1>=4, so the proved endpoint is d>=5. No C3(3) claim is accepted. The chain depends only on frozen L/V and fixed inputs, never new R M/E/J/X or A M/E/J/X.

### A

All eight A-prefix operations are generated and checked, including leading-zero trimming, partner survival, and the suffix interface. Their targets are S/C/R or S at central shift +2. New B/M/W/E use even c>=6. The checker rejects A M at c=4 and E_4(p>0). The J s=0,p>0 branch reaches E_(d+1)(p-1), with d+1>=6; only p=0 uses the separate fixed E_(d-1)(0) input, allowing d-1=4. The J zero-run base is fully covered, without an assumed new J value.

Both A-X induction replies lower n by exactly two; the first tail-pair class also shifts d to d+2. No same-n A-X call is accepted. The E tail-merge target uses d+1>=6. The resulting new domain is odd d>=5 and even n>=6. Fixed n=2 and n=4 then extend it to positive even n. The one-step fifth-left interface merge proves X_c(5,n) != 2 for even c>=4 and positive even n, including Q(5,n) != 2.

## Dependency and scope limits

The explicit dependency graph is acyclic; recursive calls separately satisfy the exact rank decreases above. Fixed old positive theorems, old n=2/n=4 results, and the P/N automaton are accepted inputs and were not reproved. No SG evaluator, SG recursion, game tree, numerical parameter grid, old certificate/test, or CI was used. The verification does not assert arbitrary positive-nimber OAE preservation, E_4(p>0), C3(3), a general larger-left X strip, general Q != 2, exact Q=3, or the staircase formula.

Publication edits are outside these frozen mathematical hashes. A separate exact-diff binding is required for final status/link and summary changes; that binding needs no mathematical rerun.

## Reproduction

```sh
python check_v6.py --repo REPO --proof-l PROOF_L --proof-r PROOF_R --proof-c3 PROOF_C3 --proof-a PROOF_A --out OUT_DIR
```

The command exits nonzero on a failed hash, source anchor, algebraic identity, move legality, source domain, DFA certificate, structural case dispatch, induction decrease, or dependency-cycle check. All four explicit proof paths must identify the frozen bytes above. The output is one compact `result.json` and this report.

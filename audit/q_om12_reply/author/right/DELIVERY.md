# Frozen author delivery: O-M12 right supports

This is an author package, not an independent acceptance verdict.
Mathematics is in CRIM4_Q_O_M12_RIGHT_SUPPORT.md, frozen at
2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b.

The two new value-one families are (2,0,0,1,d,0,0) and
(2,1,0,0,1,d,0,0), only odd d>=3. They yield the actual final-coordinate
reply from E=(2,1,0,0,1,d,0,1). The even F=(2,1,0,0,1,c,1) reply
uses M56 to the accepted Wj_(c+1), odd c+1>=5. Only E!=1 and F!=1
are claimed for those two sources. No parent P or O conclusion is graded
by this author package.

The complete mathematical tables have 22 raw operations, 14 within-table
rows, 43 exact affine row pairs and 14 whole-domain DFA identities. U's
first decrement is genuinely non-P (final state 9); its M12 reply to the
proved shorter support supplies the required exclusion of one.

The final author execution is recorded in author_execution.json, with
actual argv, start/end time, exit, script hashes and unmodified stdout/
stderr. It exited 0; stderr is empty. No SG evaluator, game-tree recursion,
parameter sweep, old checker or CI was run. Source programs were parsed
only for literal automaton data, never imported or executed.

Portable command after copying the script and manuscript:

```sh
python AUTHOR_DIR/author_check.py --repo REPOSITORY_DIR \
  --manuscript REPOSITORY_DIR/research/CRIM4_Q_O_M12_RIGHT_SUPPORT.md \
  --output-dir NEW_OUTPUT_DIR
```

The output directory must not already exist. Old mathematical sources
are read at pinned commit 30f25b37b1f39a9080e8f2e5ce915bb01853c821;
current HEAD is recorded only. This delivery does not require execution
again by the parent if separate independent review/verification is used.

SHA256SUMS covers only the necessary frozen delivery below, excluding
itself. Earlier exploratory symbolic_author.py / initial_tables.json are
outside the delivery and its denominators; their E/F inventories did not
supply a positive theorem or independent acceptance.

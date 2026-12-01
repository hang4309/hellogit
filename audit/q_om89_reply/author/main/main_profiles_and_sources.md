
## Appendix A. Complete literal DFA profiles
Each table has domain odd d=3+2n, n>=0. Every displayed r equals EE(r).

### S=(3,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D4 | `EEENNNN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D5 | `EEENNNEN` | 8 | 2 | 8 | 8 | `NEEN` | 2 |
| D6 | `EEENNNEN` | 8 | 3 | 5 | 5 | `NEN` | 8 |
| M12,M23,M34 | `EEENNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M45 | `EEENNN` | 2 | 4 | 2 | 2 | `NEEN` | 2 |
| M56 | `EEENNNEN` | 8 | 5 | 5 | 5 | `N` | 2 |
| drop | `EEENNNEN` | 8 | 3 | 5 | 5 | `N` | 2 |

### W=(1,2,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `EENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D2 | `ENENNNEN` | 3 | 3 | 11 | 11 | `NEEN` | 12 |
| D5 | `ENEENNNN` | 9 | 3 | 11 | 11 | `NEEN` | 12 |
| D6 | `ENEENNNEN` | 12 | 2 | 12 | 12 | `NEEN` | 12 |
| D7 | `ENEENNNEN` | 12 | 3 | 15 | 15 | `NEN` | 12 |
| M12 | `EEENNNEN` | 8 | 3 | 5 | 5 | `NEEN` | 5 |
| M23,M34,M45 | `ENEENNEN` | 14 | 3 | 16 | 16 | `NEEN` | 12 |
| M56 | `ENEENNN` | 12 | 4 | 12 | 12 | `NEEN` | 12 |
| M67 | `ENEENNNEN` | 12 | 5 | 15 | 15 | `N` | 12 |
| drop | `ENEENNNEN` | 12 | 3 | 15 | 15 | `N` | 12 |

### V=(1,1,1,0,0,1,d,2)
| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENENNNEN` | 3 | 3 | 11 | 11 | `NEEN` | 12 |
| D2 | `ENNENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D3 | `ENENNNNEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| D6 | `ENENENNNN` | 7 | 3 | 8 | 8 | `NEEN` | 2 |
| D7 | `ENENENNNEN` | 10 | 2 | 2 | 2 | `NEEN` | 2 |
| D8 | `ENENENNNEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |
| M12 | `EENENNNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M23 | `ENEENNNEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| M34,M45,M56 | `ENENENNEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M67 | `ENENENNN` | 3 | 4 | 9 | 9 | `NEEN` | 9 |
| M78 | `ENENENNNEN` | 10 | 5 | 4 | 4 | `N` | 8 |
| drop | `ENENENNNEN` | 10 | 3 | 4 | 4 | `N` | 8 |

## Appendix B. Read-only accepted-source byte bindings
The source files were read as text from the repository snapshot. Their complete
bytes have the following SHA-256 values; no old source program was executed.

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md` | `c58f029904a4273b02b73f19ad64a0c8dc6e7c36f4b8edcca884a40c03225440` |
| `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md` | `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d` |
| `CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md` | `55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c` |
| `CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md` | `3c63d9276a74f053d163947fcc8d65c0947c6c1414685396b6ac4750c5995048` |
| `CRIM4_Q_O_M23_M67_SHARED_REPLY.md` | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |
| `CRIM4_Q_D4_O_TERMINAL_REPLY.md` | `ed14a885ddf22fa95110ae30090cef35efcd51c7f27f572bf36b67375d7f85be` |
| `CRIM4_Q_D4_O_D3_REPLY.md` | `cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806` |
| `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md` | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` |
| `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| `CRIM4_Q_D4_O_TWO_REDUCTION.md` | `677b7b115756bb0030b0b85274245712b0b8a8e4fa3093a42daf6afe7e41723f` |
| `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `9aa3e389dd27f6f5a28d270a2f99e4c7bd8d3c42d37be908f1ee88e628a82f50` |
| `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `b701958f85d7bbf4980d3ef35658f7e1e9bedf7ec72fb4bf3d88021795ea53da` |

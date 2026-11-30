# Exploratory domain check retained

Before the frozen draft, an exploratory exact-DFA script attempted a uniform
single-state E-orbit at even c>=2 for one internal row of X_c(5,2).
Its intermediate orbit assertion rejected that broad uniformity:

```
AssertionError: (3, 1, 1, [3, 6, 9, 11], 2, 2, {11, 6})
```

This is an exact finite automaton orbit discrepancy, not an SG evaluation
or a counterexample to a claimed positive formula. The accepted author
scope is even c>=4 throughout; the proof also needs c-1>=3 for the fixed
Old terminal-zero theorem. No claim at c=2 is made or used. The final
named-table checker is `check_central_symbolic.py`; the exploratory
`inspect_symbolic.py` is not a proof input and is not an independent audit.

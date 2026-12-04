import Lake
open Lake DSL

package «math-open-problem-sweep» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.36.0"

@[default_target] lean_lib Main

-- Research-only targets; the existing Main target is unchanged.
lean_lib Narayanan01
lean_lib Narayanan44RootWord
lean_lib Narayanan45RowRestoration
lean_lib Narayanan46RowRestoration

lean_lib Narayanan47MatchingExclusivity
lean_lib Narayanan48MatchingConflicts
lean_lib Narayanan49MissingSlotUnion
lean_lib Narayanan50CoupledRestoration
lean_lib Narayanan51ShiftedRoot
lean_lib Narayanan52MixedProfiles
lean_lib Narayanan53CoreC4
lean_lib Narayanan54SharedCoreC4
lean_lib Narayanan55TwoShort

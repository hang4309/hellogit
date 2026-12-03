#!/usr/bin/env python3
"""Focused ROUND38 rational identities; analytic proofs are in the manuscript.
This is not a graph-order search, a Hall counterexample search, or a Lean proof.
"""
import json
from fractions import Fraction
import sympy as sp

S,r=sp.symbols("S r", positive=True)
N=(2*S-13)/5
h=2/N
B=(S-5)/4
Hg=1-5/S+r*(5*S-3)/(S*(S-1)*(2*S-1))
He=1-5/S+3*r/(S*(S-1))
H0=1-5/S-r*(S-2)/(S*(S-1))
R=(N-3)*(1-Hg)+2*(1-He)+1-H0
claimed=2-13/S+r*(61*S-44)/(5*S*(S-1)*(2*S-1))
assert sp.simplify(R-claimed)==0
gap1=sp.factor((2-R).subs(r,B))
guard1=sp.factor((1-(1-h)*He-h*r/(S-1)-h).subs(r,B))
assert sp.simplify(gap1-(459*S*S-431*S+40)/(20*S*(S-1)*(2*S-1)))==0
assert sp.simplify(guard1-(24*S*S-351*S+115)/(4*S*(S-1)*(2*S-13)))==0
R4=1+(N-3)*3/(2*S-5)+2/(S-3)
gap4=sp.factor(2-R4)
assert sp.simplify(gap4-(4*S*S+27*S-127)/(5*(S-3)*(2*S-5)))==0
e=sp.symbols("e")
old_mixed=sp.factor(1-6*(e-1)/(7*e-4)-4/(7*e-1))
old_V=sp.factor(1-6*(e-1)/(7*e-4)-e/(7*e-1))
assert sp.simplify(old_mixed-(7*e*e-15*e+14)/((7*e-4)*(7*e-1)))==0
assert sp.simplify(old_V-(17*e-2)/((7*e-4)*(7*e-1)))==0
result={
 "scope":"Algebraic identity diagnostics only; not a proof of graph assertions or general Hall.",
 "one_fault_group_residual":str(sp.factor(R)),
 "one_fault_residual_identity":True,
 "one_fault_all_blocks_gap":str(gap1),
 "one_fault_all_blocks_selective_guard":str(guard1),
 "four_fault_group_gap":str(gap4),
 "four_fault_generic_uniform_overload":str(sp.factor((S-4)/(S-sp.Rational(5,2))+h-1)),
 "four_fault_exceptional_uniform_overload":str(sp.factor((S-4)/(S-3)+h-1)),
 "named_four_fault_t1":{
  "n":67,"m":4,"B":5,"N":7,
  "generic_H":str(Fraction(40,43)),
  "exceptional_H":str(Fraction(20,21)),
  "center_H":"0",
  "whole_group_direct_residual":str(Fraction(1241,903)),
  "deficit_to_two":str(Fraction(565,903))
 },
 "issue22_mixed_C_gap":str(old_mixed),
 "issue24_V_gap":str(old_V),
 "Lean_Lake_CI_run":False
}
print(json.dumps(result,indent=2,ensure_ascii=False))

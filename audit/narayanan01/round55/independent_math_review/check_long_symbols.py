#!/usr/bin/env python3
"""Independent exact symbolic identity checks for all three long regimes."""
import json
from pathlib import Path
import sympy as s

e=s.symbols('e')
A=s.Rational(4,3)+e/(2*(e-1))
B0=s.Rational(4,9)+e*(e-24)/(6*(e-25)*(e-13))
B1=s.Rational(1,2)+e*(e-21)/(6*(e-22)*(e-11))
B2=8*(e-1)/(11*e-8)+e*(e-18)/(2*(e-19)*(3*e-28))
identities={
    'A':A-(11*e-8)/(6*(e-1)),
    'raw_mass':16/(12*A)+2*e/(4*(e-1)*A)-1,
    'k0_margin':1-B0-(7*e**2-308*e+3250)/(18*(e-25)*(e-13)),
    'k0_positive':7*e**2-308*e+3250-((e-28)*(7*e-112)+114),
    'k0_uniform':s.Rational(116,135)-B0-(e-28)*(67*e-1300)/(270*(e-25)*(e-13)),
    'k1_margin':1-B1-(2*e**2-78*e+726)/(6*(e-22)*(e-11)),
    'k1_positive':2*e**2-78*e+726-((e-28)*(2*e-22)+110),
    'k1_uniform':s.Rational(251,306)-B1-(e-28)*(47*e-847)/(306*(e-22)*(e-11)),
    'k1_gate':18*(e-11)/(11*e-8)-1-(7*e-190)/(11*e-8),
    'k2_kappa':6*(3*e-28)/(11*e-8)-(1+1/(e-19))-(7*e**2-304*e+3048)/((11*e-8)*(e-19)),
    'k2_margin':1-B2-e*(7*e**2-304*e+3048)/(2*(e-19)*(3*e-28)*(11*e-8)),
    'k2_positive':7*e**2-304*e+3048-((e-28)*(7*e-108)+24),
    'k2_uniform':s.Rational(449,450)-B2-(e-28)*(1542*e**2-24265*e-152)/(450*(e-19)*(3*e-28)*(11*e-8)),
    'k2_uniform_positive':1542*e**2-24265*e-152-((e-28)*(1542*e+18911)+529356),
    'V_positive_lower':s.Rational(31,84)+(e-8)/(6*(e-4))-s.Rational(1,2)-(3*e-68)/(84*(e-4))
}
result={}
for name,z in identities.items():
    value=s.factor(z)
    assert value==0,(name,value)
    result[name]='exact zero'
result['boundary_ceilings_e28']=[str(s.factor(B.subs(e,28))) for B in (B0,B1,B2)]
out=Path(__file__).resolve().parent/'long_symbol_results.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

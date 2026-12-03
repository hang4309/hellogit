#!/usr/bin/env python3
"""ROUND39 root algebra/issue checks; not a graph census or formal proof."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json
import shutil
import subprocess
import sympy as s

ROOT=Path(__file__).resolve().parents[3]
BASE="1f1b3e2072350f69f9d57633bca91e120fc52372"
q,m,a,T,chi,P,L=s.symbols("q m a T chi P L")
phi=s.symbols("phi",nonnegative=True)
Dmax=16*q-32
Hcenter=4/Dmax+2*(q-4)/(16*q-56)+4/(16*q-48)
Heta0=4/(16*q-36)+2*(q-6)/(16*q-52)+4/(16*q-44)
Heta1=4/(16*q-36)+2*(q-6)/(16*q-52)+4/(16*q-46)
H=Hcenter+2*Heta0+4*Heta1
N=7
h=Q(2,7)
H28=s.factor(H.subs(q,28))
R28=s.factor(7*(1-H28))
lam28=s.factor((H28+s.Rational(2,7)-1)/H28)
assert H28==s.Rational(246836864497,266393782200)
assert R28==s.Rational(19556917703,38056254600)
assert lam28==s.Rational(56555591497,246836864497)
lower=(14*q-24)/(16*q-32)
lower_gap=s.factor(lower-s.Rational(7,8))
assert s.simplify(lower_gap-1/(4*(q-2)))==0
assert s.limit(H,q,s.oo)==s.Rational(7,8)
Kmin=(8*q-28)/(7*q)
assert s.simplify(Kmin-1-(q-28)/(7*q))==0
# K_C bound from r_C >= 4m-6-P, before taking its positive part.
duality_numerator=s.expand(L*m-(4*m-6-P))
assert s.simplify(duality_numerator-((L-4)*m+6+P))==0
# Sufficient dimension bound for the normalized adjacent-slot charge.
cyclic_margin=s.expand((m-1)*(2*m-3)-((q-3)*m+4-chi))
assert s.expand(cyclic_margin.subs(q,2*m-4))==2*m+chi-1
# Positive other-channel integrality: use A_C > phi+1/2.
other5_margin=s.expand((2*m-1)*(phi+s.Rational(1,2))-5*(phi+s.Rational(3,5)))
assert s.expand(other5_margin.subs(m,4))==2*phi+s.Rational(1,2)
otherlong_margin=s.expand(5*(phi+s.Rational(1,2))-2*(phi+s.Rational(4,7)))
assert otherlong_margin==3*phi+s.Rational(19,14)
# Exact named m=3 exception: channel-cap schedule, not Hall.
Ac=s.Rational(3,5)+(L+1)/(2*L)
m3_loss=s.Rational(2,5)/(1+Ac/6)
m3_gap=s.factor(m3_loss-s.Rational(1,3))
assert s.simplify(m3_gap-(L-5)/(3*(71*L+5)))==0
assert m3_gap.subs(L,7)>0
# Previously reported issue arithmetic, independently expanded again.
e,k=s.symbols("e k")
mixed=s.factor(1-6*(e-1)/(7*e-4)-4/(7*e-1))
V=s.factor(1-6*(e-1)/(7*e-4)-e/(7*e-1))
assert s.simplify(mixed-(7*e*e-15*e+14)/((7*e-4)*(7*e-1)))==0
assert s.simplify(V-(17*e-2)/((7*e-4)*(7*e-1)))==0
threshold_margin=s.expand(6*k*(2*m-3)-(2*m-1))
assert s.expand(threshold_margin.subs(k,5))==58*m-89

def gitbytes(path):
    return subprocess.check_output(["git","show",BASE+":"+path],cwd=ROOT)

mutable=[ROOT/"HANDOFF.md",*sorted((ROOT/"research").glob("*.md"))]
bad=[]
for p in mutable:
    b=p.read_bytes()
    if any(x<32 and x not in (9,10) for x in b) or bytes([92,96]) in b or b"\\n- " in b:
        bad.append(str(p.relative_to(ROOT)))
assert not bad,bad
frozen=[
"audit/narayanan01/round10/bridge/j/frozen-v1/ETA_ZERO_J_BOUND.author.md",
"audit/narayanan01/round10/bridge/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/ETA_ZERO_D_COVERAGE.author.md",
"audit/narayanan01/round10/bridge/frozen-v1/j/frozen-v1/ETA_ZERO_J_BOUND.author.md"]
for name in frozen:
    assert (ROOT/name).read_bytes()==gitbytes(name)
lean_sha=sha256((ROOT/"Narayanan01.lean").read_bytes()).hexdigest()
assert lean_sha=="7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9"
out={
 "scope":"Exact symbolic identities, one named rational specialization, and issue-text integrity; not a graph theorem or Lean proof.",
 "base_head":BASE,
 "multicenter_exact_H_q":str(H),
 "multicenter_q28":{"n":223,"H":str(H28),"group_direct_residual":str(R28),"lambda":str(lam28),"mixed_full_column_bound":"9/49"},
 "multicenter_lower_gap_above_7_8":str(lower_gap),
 "multicenter_limit_H":"7/8",
 "multicenter_Kmin_minus_1":str(s.factor(Kmin-1)),
 "duality_original_channel_numerator_bound":str(duality_numerator),
 "cyclic_condition_margin_at_q_2m_minus_4":str(cyclic_margin.subs(q,2*m-4).expand()),
 "positive_C5_channel_margin_at_m4":str(other5_margin.subs(m,4).expand()),
 "positive_long_channel_margin_at_m3":str(otherlong_margin),
 "m3_chosen_cap_schedule_gap":str(m3_gap),
 "issue22_mixed_C_gap":str(mixed),
 "issue24_V_gap":str(V),
 "issue25_threshold_margin_at_k5":str(threshold_margin.subs(k,5).expand()),
 "mutable_format_findings":bad,
 "frozen_snapshots_unchanged":frozen,
 "Narayanan01_lean_sha256":lean_sha,
 "lean_path":shutil.which("lean"),
 "lake_path":shutil.which("lake"),
 "Lean_Lake_CI_run":False
}
print(json.dumps(out,indent=2,ensure_ascii=False))

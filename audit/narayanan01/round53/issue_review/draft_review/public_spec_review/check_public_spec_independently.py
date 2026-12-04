#!/usr/bin/env python3
"""Independent public-contract inventory and exact scalar adversarial controls.

This is not a Lean execution or a substitute for the fresh frozen verifier.
No implementation or future verifier file is read.
"""
from fractions import Fraction as R
from pathlib import Path
import hashlib
import json
import re

HERE=Path(__file__).resolve().parent
EXPECTED="5411307bfe7ed7ee7a7af65c15e5e57fac28ae0668bff511241aefaf1372748b"


def phi(x):
    return R(2,3)+x/(2*(x-1))


def original_k(x,m,d):
    return max(R(0),m-(4*m-6-d)/R(3))/phi(x)


def b_column(x,m,d,t):
    w=1/(12*phi(x))
    W=((d+t+8)/(6*phi(x)),m/phi(x),(m+2+d)/(3*phi(x)),(m+4)/(3*phi(x)))
    short=sum((2*w/z for z in W),R(0))
    raw=8*w
    delta=4*w/W[0]
    long_raw=x/(2*(x-1)*phi(x))
    return {'K':original_k(x,m,d),'W_by_group':W,'raw_short':raw,'baseline_short':short,
            'delta':delta,'normalSlack_short':raw-short,'long_raw':long_raw,
            'final_with_Wrest_one':short+delta+long_raw}


def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def main():
    p=HERE/'public_spec_v1_reviewed.md'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==EXPECTED
    text=p.read_text()
    blocks=re.findall(r'```lean\n(.*?)\n```',text,re.S)
    definitions=[];statements=[]
    for block in blocks:
        for m in re.finditer(r'(?m)^(?:noncomputable )?def (\w+)\b',block):
            definitions.append(m.group(1))
        if block.startswith('theorem '):
            name=re.match(r'theorem (\w+)',block).group(1)
            assert ':=' not in block
            assert not re.search(r'\b(?:sorry|admit|axiom|native_decide)\b',block)
            statements.append({'name':name,'complete_signature_sha256':hashlib.sha256(block.encode()).hexdigest(),
                               'complete_signature':block})
    expected_defs=['Phi','typeBOriginalK','typeBNormalizer','typeBSlots','typeBShortBaseline',
                   'actualLongK','ordinaryAlpha','completeColumnBound','completeColumnMargin']
    expected_theorems=['typeB_original_gate_nat','typeB_complete_column','one_core_long_original_gate',
                       'one_core_parameter_certificate','one_core_complete_column']
    assert definitions==expected_defs
    assert [x['name'] for x in statements]==expected_theorems
    byname={x['name']:x['complete_signature'] for x in statements}
    assert '(1 ≤ typeBOriginalK x m d ↔ m - 2 ≤ d)' in byname['typeB_original_gate_nat']
    assert '(hgate : 1 ≤ typeBOriginalK x m d)' in byname['typeB_complete_column']
    assert '(hcard : ∀ j : Fin 4, (B j).card = 2)' in byname['typeB_complete_column']
    assert '(hshort : Q \\ L = SOrd ∪ SCore)' in byname['one_core_complete_column']
    assert '(hcardOrd : SOrd.card = 4)' in byname['one_core_complete_column']
    assert '(hcardCore : SCore.card = 4)' in byname['one_core_complete_column']
    x=R(28)
    B=b_column(x,R(3),R(1),R(0))
    assert B['K']==R(9,8)
    assert B['baseline_short']==R(9,28)
    assert B['delta']==R(2,9)
    assert B['raw_short']==R(9,16)
    assert B['normalSlack_short']-B['delta']==R(19,1008)
    assert B['final_with_Wrest_one']==1-R(19,1008)
    rejected=b_column(x,R(3),R(0),R(0))
    assert rejected['K']==R(27,32)<1
    assert rejected['W_by_group'][0]==R(9,8)>1
    assert rejected['final_with_Wrest_one']==R(5239,5040)>1
    # This exact abstract column would refute the final bound if original
    # qualification were replaced by W>=1 or omitted. The public hgate excludes it.
    Klong=18*(x-11)/(7*x-4)
    alpha=7/(x-22)
    rawlong=x/(2*(x-1)*phi(x))
    long_old=rawlong/Klong
    short=R(1,9)+R(1,5)
    added=alpha*long_old
    final=short+long_old+added
    assert Klong==R(51,32) and alpha==R(7,6)
    assert short==R(14,45) and long_old==R(14,51)
    assert final==R(77,85) and 1-final==R(8,85)
    assert short-R(2,9)==R(4,45)>0
    # Exact polynomial coefficient verification, not finite x sampling.
    D=mul([-22,1],[-11,1])
    numerator=[62*v for v in D]
    product=mul([0,1],[-15,1])
    numerator=[a-15*b for a,b in zip(numerator,product)]
    factor=mul([-28,1],[-505,47]);factor[0]+=864
    assert numerator==factor==[15004,-1821,47]
    uniform=[182*a-51*b for a,b in zip(D,product)]
    assert uniform==mul([-28,1],[-1573,131])==[44044,-5241,131]
    # Large matching sizes are still part of the Nat contract; a boundary
    # example checks that no natural subtraction is silently used inside K.
    assert original_k(x,R(1000),R(998))>=1
    assert original_k(x,R(1000),R(997))<1
    result={'spec_sha256':EXPECTED,'definition_count':len(definitions),'definitions':definitions,
            'theorem_count':len(statements),'complete_theorem_signatures':statements,
            'typeB_bound_attaining_abstract_column':B,
            'adversarial_W_qualified_but_original_K_rejected_column':rejected,
            'long_bound_attaining_abstract_column':{'m':3,'r':4,'Klong':Klong,'alpha':alpha,
                'short_baseline':short,'raw_long':rawlong,'complete_long_baseline':long_old,
                'increment':added,'final':final,'margin':1-final,
                'underestimate_if_pure_ordinary_baseline_used':short-R(2,9)},
            'symbolic_margin_polynomial_ascending_coefficients':numerator,
            'symbolic_uniform_comparison_ascending_coefficients':uniform,
            'Lean_executed':False,'implementation_read':False,'future_verifier_package_read':False,
            'scope':'Public declaration inventory, exact boundary controls and algebraic identities; fresh Lean compilation is separate.'}
    print(json.dumps(result,default=lambda z:str(z) if isinstance(z,R) else None,indent=2))


if __name__=='__main__':
    main()

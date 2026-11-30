"""Two new literal edges, exact source-domain arithmetic, and propositional scope.

This does not rebuild the old R table, evaluate SG values, run a DFA, enumerate
parameters, import project code, or execute any old/author checker.
"""
from pathlib import Path
import hashlib,json

BASE=Path('/workspace/scratch/e844b1884790/q30_r_review')
PINNED={
'inputs/frozen/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md':'31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48',
'inputs/accepted/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
'inputs/accepted/CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
'inputs/accepted/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
'inputs/accepted/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
'inputs/accepted/CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
'inputs/new_companion/CRIM4_Q_D4_O_TERMINAL_REPLY.md':'50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206',
'inputs/new_companion/REPORT_O.md':'da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50',
}
for rel,expected in PINNED.items():assert hashlib.sha256((BASE/rel).read_bytes()).hexdigest()==expected

# Affine pairs below are (coefficient of d, constant), with d odd.
zero=(0,0);one=(0,1)
E=(one,one,one,zero,one,(1,1),one)
B_at_dplus1=(one,one,one,zero,one,(1,1),zero)
assert E[6]==one  # D7 is a decrement at a positive last coordinate.
e_reply=E[:6]+((E[6][0],E[6][1]-1),)
assert e_reply==B_at_dplus1

C=(one,one,one,zero,one,one,(1,-1),one)
assert C[2]==one and C[3]==zero
c_reply=C[:2]+((C[2][0]+C[3][0],C[2][1]+C[3][1]),)+C[4:]
I_even_at_dminus1=(one,one,one,one,one,(1,-1),one)
assert c_reply==I_even_at_dminus1

# Symbolic substitution d=base+2k with arbitrary k>=0, not a parameter test.
def as_k(coordinate,base):
    a,b=coordinate
    return (2*a,base*a+b)
e_domain=as_k((1,1),3)
c_full_odd_domain=as_k((1,-1),3)
c_restricted_domain=as_k((1,-1),5)
assert e_domain==(2,4) and c_full_odd_domain==(2,2) and c_restricted_domain==(2,4)
def every_even_at_least_four(k_form):
    a,b=k_form
    return a>=0 and a%2==0 and b%2==0 and b>=4
assert every_even_at_least_four(e_domain)
assert not every_even_at_least_four(c_full_odd_domain)
assert every_even_at_least_four(c_restricted_domain)
# k=0 is the explicitly retained d=3 endpoint; no SG value is assigned to it.
c_endpoint=tuple(a*3+b for a,b in c_reply)
e_endpoint=tuple(a*3+b for a,b in e_reply)
assert c_endpoint==(1,1,1,1,1,2,1)
assert e_endpoint==(1,1,1,0,1,4,0)

# The accepted complete R table supplies zero and exactly these nonzero rows.
# These are fixed contracts read in the source, not a new R table computation.
all_possible_one=frozenset({'A','C^R','M^R','I','E^R','T^R'})
old_no_one=frozenset({'A','I'})  # A>=3 and accepted odd-I obstruction.
no_one_d3=old_no_one|{'E^R'}
no_one_d5=no_one_d3|{'C^R'}
remaining_d3=all_possible_one-no_one_d3
remaining_d5=all_possible_one-no_one_d5
assert remaining_d3=={'C^R','M^R','T^R'}
assert remaining_d5=={'M^R','T^R'}

old_R2_one_witness=frozenset({'A','C^R','M^R','E^R','T^R'})
no_two=frozenset({'C^R','M^R','I','E^R'})
assert old_R2_one_witness-no_one_d3==remaining_d3
assert old_R2_one_witness-no_one_d5==remaining_d5
assert no_two=={'C^R','M^R','I','E^R'}
assert 'I' not in remaining_d3 and 'I' in no_two
assert 'T^R' in remaining_d3 and 'T^R' in remaining_d5

old_H_conditions=frozenset({'S_end!=1','O!=1','R!=1'})
H_after_separate_O=old_H_conditions-{'O!=1'}
assert H_after_separate_O=={'S_end!=1','R!=1'}
def disjunction(candidates):return {'or':[{'G_equals':1,'family':name} for name in sorted(candidates)]}
logic={}
for label,candidates in [('odd_d>=5',remaining_d5),('d=3',remaining_d3)]:
    witness=disjunction(candidates)
    logic[label]={
      'R_not_one_iff':witness,
      'R_one_iff':{'not':witness},
      'R_two_iff':{'and':[{'all_G_not_equal':2,'families':sorted(no_two)},witness]},
      'H_one_iff_conditional_on_independent_O_acceptance':{'and':[{'G_not_equal':1,'family':'S_end'},witness]},
    }
result={
 'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701',
 'pinned_inputs':PINNED,
 'literal_edges':[
   {'source':'E^R=(1,1,1,0,1,d+1,1)','operation':'D7','target':'B_(d+1)=(1,1,1,0,1,d+1,0)','source_target_equal':True,'parameter_form_on_d=3+2k':e_domain,'accepted_target_domain':'even c>=4','conclusion':'E^R!=1 for every odd d>=3','d3_target':e_endpoint},
   {'source':'C^R=(1,1,1,0,1,1,d-1,1)','operation':'M34','target':'I_even(d-1)=(1,1,1,1,1,d-1,1)','source_target_equal':True,'parameter_form_on_d=3+2k':c_full_odd_domain,'parameter_form_on_d=5+2k':c_restricted_domain,'accepted_target_domain':'even c>=4','conclusion':'C^R!=1 for every odd d>=5','d3_target':c_endpoint,'target_theorem_applies_at_d3':False,'d3_target_value_assigned':False},
 ],
 'logical_premises':{
   'accepted_zero_witness':'R D2 child (1,0,1,0,1,1,d,1)=0 for odd d>=3',
   'accepted_full_R_table_reused_not_rebuilt':True,
   'zero_rows':8,
   'remaining_six_rows':sorted(all_possible_one),
   'old_A_lower_bound':'>=3, so A!=1 and A!=2',
   'old_I_fact':'I!=1; not I!=2',
   'old_T_fact':'T^R!=2; not T^R!=1',
   'mex_one_rule':'given zero present: R=1 iff no option equals 1; negate to obtain R!=1 iff an option equals 1',
   'no_two_conjunction_preserved':sorted(no_two),
 },
 'derived_logic':logic,
 'separate_O_verdict_sealed_before_R_read':True,
 'scope':{'no_exact_R_or_H_or_remaining_candidate_value':True,'H_one_equivalences_are_not_H_not_two_equivalences':True,'original_D4_not_closed':True,'author_program_or_output_read':False,'new_Verifier_verdict_read':False,'old_mathematical_program_run':False,'full_R_table_recomputed':False,'DFA_run':False,'SG_evaluation':False,'parameter_sweep':False},
}
(BASE/'EVIDENCE_R_LOGIC.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'literal_edges_checked':2,'E_domain':'odd d>=3','C_domain':'odd d>=5','C_d3_target_unassigned':True,'remaining_one_candidates_d5':sorted(remaining_d5),'remaining_one_candidates_d3':sorted(remaining_d3),'no_two_requirements':sorted(no_two),'old_R_table_recomputed':False,'SG_evaluation':False,'DFA_run':False,'parameter_sweep':False},indent=2))
print('The two literal replies, their distinct domains, and the exact residual substitutions are verified.')

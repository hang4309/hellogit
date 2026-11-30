#!/usr/bin/env python3
"""Check exactly two new affine edges and substitutions into accepted formulas.

No SG routine, option enumeration, automaton, parameter loop, recursion, or
execution of another party's program occurs here. The old R table is an input.
"""
import hashlib
import json
import pathlib
import re

ROOT=pathlib.Path(__file__).resolve().parent
INPUT=ROOT/'inputs'
DOC=INPUT/'CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(DOC)=='31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48'
target=DOC.read_text()
old=(INPUT/'CRIM4_Q_ORIGINAL_D4_REDUCTION.md').read_text()
even=(INPUT/'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md').read_text()
odd=(INPUT/'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md').read_text()
u2=(INPUT/'CRIM4_Q_D4_U2_OBSTRUCTION.md').read_text()
assert 'G(E_c)=1\\qquad(c\\ge4\\text{ even})' in even
assert 'B_c&=(1,1,1,0,1,c,0)' in even
assert 'G(A_c)=G(B_c)=G(C_c)=1' in even
assert 'Every parameter in Sections 2--5 is the same arbitrary even c>=4.' in even
assert 'G(I_d)\\ne1\\qquad(d\\ge3\\text{ odd})' in odd
assert 'G(A_d)\\ge3\\quad(d\\ge3\\text{ odd})' in u2

# The affine pair (a,b) denotes a*d+b; all operations below are literal.
def c(n): return (0,n)
def tup(items): return tuple(c(x) if isinstance(x,int) else x for x in items)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def coord(x):
    a,b=x
    if a==0: return str(b)
    assert a==1
    return 'd'+('+'+str(b) if b>0 else str(b) if b<0 else '')
def show(t): return '('+','.join(map(coord,t))+')'

ER=tup([1,1,1,0,1,(1,1),1])
CR=tup([1,1,1,0,1,1,(1,-1),1])
assert len(ER)==7 and ER[6]==c(1)
E_reply=ER[:6]+(c(0),)
B_at_dplus1=tup([1,1,1,0,1,(1,1),0])
assert E_reply==B_at_dplus1
assert len(CR)==8 and CR[2]==c(1) and CR[3]==c(0)
C_reply=CR[:2]+(add(CR[2],CR[3]),)+CR[4:]
FiveEven_at_dminus1=tup([1,1,1,1,1,(1,-1),1])
assert C_reply==FiveEven_at_dminus1

# Exact domain substitutions, with k an arbitrary nonnegative integer.
# Each pair denotes coefficient of k and constant; there is no k loop.
E_domain_d=(2,3)
E_domain_c=(E_domain_d[0],E_domain_d[1]+1)
C_domain_d=(2,5)
C_domain_c=(C_domain_d[0],C_domain_d[1]-1)
assert E_domain_c==C_domain_c==(2,4)
assert 3-1==2 and 2<4
domain_records={
 'E':{'edge':show(ER)+' --D7--> '+show(E_reply),'parameter':'c=d+1','d_domain':'d=3+2k, k>=0','c_domain':'c=4+2k, k>=0','d3_target_c':4,'deduction':'E^R_d != 1 for every odd d>=3'},
 'C':{'edge':show(CR)+' --M34--> '+show(C_reply),'parameter':'c=d-1','d_domain':'d=5+2k, k>=0','c_domain':'c=4+2k, k>=0','d3_target_c':2,'d3_source_contract_applies':False,'deduction':'C^R_d != 1 for every odd d>=5; no conclusion at d=3'},
}
for record in domain_records.values(): print('EDGE_DOMAIN',json.dumps(record,ensure_ascii=False))

# Read the existing witness condition, not the old option-generation code.
match=re.search(r'1\\in\\\{(.*?)\\\}',old,re.S)
assert match
old_one=set(re.findall(r'G\(([A-Z])_d\)',match.group(1)))
assert old_one=={'A','C','M','E','T'}
assert 'G(C_d),G(M_d),G(I_d),G(E_d)\\ne2' in old
no_two={'C','M','I','E'}
assert '| D2 | (1,0,1,0,1,1,d,1) | 2 | P, value 0 |' in old
zero_witness='accepted R D2=(1,0,1,0,1,1,d,1), value 0'

endpoint_one=old_one-{'A','E'}
general_one=endpoint_one-{'C'}
assert endpoint_one=={'C','M','T'}
assert general_one=={'M','T'}
assert no_two=={'C','M','I','E'}

# Check that the manuscript's displayed formulas retain exactly these atoms.
blocks=re.findall(r'\$\$(.*?)\$\$',target,re.S)
tagged={}
for block in blocks:
    tag=re.search(r'\\tag\{([^}]+)\}',block)
    if tag: tagged[tag.group(1)]=block
def one_atoms(tag):
    names=set(re.findall(r'G\(([^)]+)\)=1',tagged[tag]))
    return names-{'H_d','H_3'}
expected_general={'M^R_d','T^R_d'}
expected_endpoint={'C^R_3','M^R_3','T^R_3'}
for tag in ('2','4a','5a'):
    assert one_atoms(tag)==expected_general,(tag,one_atoms(tag))
    assert 'd\\ge5\\text{ odd}' in tagged[tag],tag
for tag in ('3','4b','5b'):
    assert one_atoms(tag)==expected_endpoint,(tag,one_atoms(tag))
for tag in ('4a','4b'):
    assert '\\mathcal N_' in tagged[tag]
for tag in ('5a','5b'):
    assert 'G(S^{end}_' in tagged[tag] and '\\ne1' in tagged[tag]
Nblock=next(block for block in blocks if '\\mathcal N_d:' in block)
assert set(re.findall(r'G\(([^)]+)\)\\ne2',Nblock))=={'C^R_d','M^R_d','I_d','E^R_d'}

logic={
 'zero_witness':zero_witness,
 'accepted_nonzero_named_rows':['A','C','M','I','E','T'],
 'accepted_R2_one_witness_set':sorted(old_one),
 'already_not_one':['A from accepted A>=3','I from accepted odd terminal-zero theorem'],
 'new_not_one_all_odd_ge3':['E'],
 'new_not_one_odd_ge5':['C'],
 'R_not_one_odd_ge5_iff_any_one':sorted(general_one),
 'R3_not_one_iff_any_one':sorted(endpoint_one),
 'R2_no_two_conjunction_unchanged':sorted(no_two),
 'R2_general':'C!=2 and M!=2 and I!=2 and E!=2 and (M=1 or T=1)',
 'R2_d3':'C!=2 and M!=2 and I!=2 and E!=2 and (C=1 or M=1 or T=1)',
 'T_remains_one_candidate_because':'its accepted value-two reply excludes two, not one',
 'mex_logic':'with a known zero option: R=1 iff no option is one; R!=1 iff some option is one; R=2 iff some option is one and no option is two',
 'section5_only_dependency':'separately sealed O!=1 theorem; no dependence of Sections1-4 on O',
 'H_general':'S_end!=1 and (M=1 or T=1)',
 'H_d3':'S_end!=1 and (C=1 or M=1 or T=1)',
 'H_scope':'these are equivalences for H=1; they do not characterize H!=2 and do not prove a witness exists',
}
print('LOGIC',json.dumps(logic,ensure_ascii=False,indent=2))
evidence={'target_sha256':digest(DOC),'edge_domains':domain_records,'logic':logic,'checks':'exactly two new single edges, source-domain substitutions, accepted formula atom substitution, and comparison with manuscript formulas; no full-table or SG computation'}
path=ROOT/'r_edges_and_logic_evidence.json'
path.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print('EVIDENCE_SHA256',digest(path))

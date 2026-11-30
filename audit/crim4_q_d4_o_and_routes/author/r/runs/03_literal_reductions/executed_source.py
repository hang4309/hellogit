"""Two new literal replies and exact input binding; no SG evaluation."""
from pathlib import Path
import hashlib,json,subprocess

R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
W=Path('/workspace/scratch/e844b1884790/q30_r_author')
base='629f24039300527772a9952a8ee9517f85623701'
expected={
 'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58',
 'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
 'CRIM4_Q_D4_U2_OBSTRUCTION.md':'20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975',
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
}
bindings=[]
for name,h in expected.items():
 path='research/'+name
 b=subprocess.check_output(['git','show',base+':'+path],cwd=R)
 assert hashlib.sha256(b).hexdigest()==h
 assert b==(R/path).read_bytes()
 (W/'inputs'/name).write_bytes(b)
 bindings.append({'path':path,'sha256':h,'working_byte_match':True})
o=Path('/workspace/scratch/e844b1884790/q30_o_author/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md')
oh='50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
assert hashlib.sha256(o.read_bytes()).hexdigest()==oh
(W/'inputs/CRIM4_Q_D4_O_TERMINAL_REPLY_FROZEN.md').write_bytes(o.read_bytes())
c=lambda n:(0,n)
CR=tuple(map(c,(1,1,1,0,1,1)))+((1,-1),c(1))
CR_child=CR[:2]+((CR[2][0]+CR[3][0],CR[2][1]+CR[3][1]),)+CR[4:]
I_even=tuple(map(c,(1,1,1,1,1)))+((1,-1),c(1))
assert CR_child==I_even
ER=tuple(map(c,(1,1,1,0,1)))+((1,1),c(1))
ER_child=ER[:-1]+(c(0),)
B_even=tuple(map(c,(1,1,1,0,1)))+((1,1),c(0))
assert ER_child==B_even
edges=[
 {'source':CR,'operation':'M34','target':CR_child,'target_contract':'FiveEven Eq(1), c=d-1 even >=4','source_domain':'odd d>=5','minimum_target_parameter':4,'d3_target_parameter':2,'d3_contract_applies':False},
 {'source':ER,'operation':'D7','target':ER_child,'target_contract':'FiveEven Section4.2 Eq(4), c=d+1 even >=4','source_domain':'odd d>=3','minimum_target_parameter':4},
]
result={'base':base,'bindings':bindings,'conditional_new_O_frozen_sha256':oh,'new_literal_edges':edges,
        'scope':'No positive values assigned by this script. The O consequence remains conditional on separate mathematical acceptance.'}
(W/'literal_reduction_evidence.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))

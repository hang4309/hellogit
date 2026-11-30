from inventory_v1 import C,d,inventory
import json,pathlib
c=(1,-1)
cases={'K_even':(C(2),c,C(1)), 'R_even':(C(2),C(0),C(0),c,C(1))}
data=[inventory(n,x) for n,x in cases.items()]
pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/inventory_v5.json').write_text(json.dumps(data,indent=2)+'\n')

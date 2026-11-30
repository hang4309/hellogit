from inventory_v1 import C,d,inventory
import json,pathlib
cases={
 'X':(C(2),C(0),C(0),C(1),d,C(1)),
 'Y':(C(2),C(0),C(2),d,C(1)),
 'A_D2':(C(1),C(0),C(0),C(1),C(1),d,C(1))
}
data=[inventory(n,x) for n,x in cases.items()]
pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/inventory_v2.json').write_text(json.dumps(data,indent=2)+'\n')

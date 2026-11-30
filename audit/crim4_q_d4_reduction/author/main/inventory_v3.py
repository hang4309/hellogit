from inventory_v1 import C,d,inventory
import json,pathlib
c=(1,-1)
cases={
 'EX':(C(2),C(0),C(0),C(1),c,C(0)),
 'EY':(C(2),C(0),C(2),c,C(0)),
 'EZ':(C(2),C(0),C(0),c,C(0)),
 'Z':(C(1),C(0),C(0),C(2),d,C(1))
}
data=[inventory(n,x) for n,x in cases.items()]
pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/inventory_v3.json').write_text(json.dumps(data,indent=2)+'\n')

from inventory_v1 import C,d,inventory
import json,pathlib
x=(C(1),C(1),C(1),C(0),C(1),C(1),d,C(1))
data=inventory('R',x)
pathlib.Path('/workspace/scratch/ed9e1de5dec9/q_d4_author/inventory_v4.json').write_text(json.dumps(data,indent=2)+'\n')

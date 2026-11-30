"""One expressly named M^R table; current-turn helper only."""
from pathlib import Path
import hashlib,json,sys
sys.dont_write_bytecode=True
p=Path(__file__).with_name('symbolic_inventory.py')
source=p.read_bytes()
from symbolic_inventory import const,inventory,WORK
d=(1,0)
a=tuple(map(const,(1,2,0,1,1)))+(d,const(1))
r=inventory('M_R',a)
(WORK/'M_R_inventory.json').write_text(json.dumps(r,indent=2)+'\n')
print('current_helper_sha256',hashlib.sha256(source).hexdigest())
print('operations',r['raw_operations'],'rows',r['distinct_affine_rows'],'collisions',r['unexpected_collisions'])
for row in r['rows']:
 print('/'.join(row['moves']),row['tuple'],json.dumps(row['profile']))

#!/usr/bin/env python3
"""Two explicitly named candidate one-step tables, not recursive expansion."""
import hashlib
from pathlib import Path
from inventory_send import show,form
base=Path(__file__).resolve().parent
print('NEW_HELPER_SHA256',hashlib.sha256((base/'inventory_send.py').read_bytes()).hexdigest())
show('P_firstzero_odd',form(1,0,1,1,(1,0),1,1),3,1)
show('L_secondzero_even',form(1,1,0,1,(1,0),1,1),4,0)

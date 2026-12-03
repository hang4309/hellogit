#!/usr/bin/env python3
"""Named exact algebra check for the ROUND40 author worksheet.
No graph enumeration, actual inverse inventory, Lean, or independent proof.
"""
from fractions import Fraction as F
from pathlib import Path
import json
q, c = 28, 7
h=F(2,7)
w=F(1,14*q)
k0=F(8*q-16,7*q)
per_slot=1-1/k0
five=5*per_slot-h
four=4*per_slot-h
full_reserve=F(1,7)*per_slot
marked_demand=2*h*w
assert k0==F(52,49)
assert per_slot==F(3,52)
assert five==F(1,364)
assert four==F(-5,91)
assert full_reserve==F(3,364)
assert marked_demand==F(1,686)
assert 2*w*five==F(1,71344)
assert 1-6*full_reserve+marked_demand==F(4245,4459)
assert F(q-c-3)>F(q,2)-4
assert (1+h)*F(8,23)==F(72,161)
# Exact coefficient identities for the uniform claims, not a finite q sweep.
# 35(q-16)-16(q-2) = 19q-528 = 4+19(q-28).
assert (35-16,-35*16+16*2)==(19,-528)
assert (19,4-19*28)==(19,-528)
# One-full-channel domination: 7q(q-16)-16(q-2)>0.
# At q=28+t this equals 7t^2+264t+1936, with positive coefficients.
assert 14*28-128==264
assert 7*28**2-128*28+32==1936
out={
 'scope':'Exact named q28 rational arithmetic and symbolic coefficient identities only; no actual graph inventory.',
 'q':q,'ports_per_block':c,'k0':str(k0),
 'per_actual_donor_slot_reserve_over_w':str(per_slot),
 'five_donor_margin_over_w':str(five),'four_donor_margin_over_w':str(four),
 'full_one_channel_reserve':str(full_reserve),
 'whole_marked_demand_bound':str(marked_demand),
 'ten_donor_margin':str(2*w*five),
 'one_channel_final_bound':str(1-full_reserve+marked_demand),
 'all_six_occupied_pure_channels_final_bound':str(1-6*full_reserve+marked_demand),
 'nonport_missing_lower':q-c-3,'qualification_missing_upper':str(F(q,2)-4),
 'paired_region_final_bound':str((1+h)*F(8,23)),
 'symbolic_certificates':{
  'five_donor_margin_numerator':'4+19(q-28)',
  'one_channel_margin_numerator_at_q28_plus_t':[7,264,1936]
 }
}
path=Path(__file__).with_name('CAPACITY_rational_results.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

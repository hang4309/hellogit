#!/usr/bin/env python3
"""One exact static DFA orbit witnessing the false R1 zero assertion."""
import ast, hashlib, json, subprocess, sys
commit="f03275461ca53370cce7fc7686566c8dbeb6a59d"
name="research/crim4_family_automaton_check.py"
data=subprocess.check_output(["git","-C",sys.argv[1],"show",commit+":"+name])
assert hashlib.sha256(data).hexdigest()=="74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66"
nodes={}
for node in ast.parse(data.decode()).body:
 if isinstance(node,ast.Assign):
  for target in node.targets:
   if isinstance(target,ast.Name):nodes[target.id]=node.value
tr=ast.literal_eval(nodes["TRANSITIONS"])
accept=ast.literal_eval(nodes["ACCEPTING"].args[0])
def read(word,state=0):
 for letter in word:state=tr[state][0 if letter=="E" else 1]
 return state
prefix=read("ENEEENN")
base=read("EEE",prefix)
period=read("EE",base)
final=read("N",base)
assert (prefix,base,period,final)==(12,15,15,12)
assert final not in accept
print(json.dumps({"frozen_R1_sha256":"709b9a4a2b361413ee918c92fffc6199d3080127bf1721f5f3eda922557f088e","position":"(1,3,0,3+2h), h>=0","prefix":"ENEEENN","prefix_state":prefix,"after_E3":base,"after_additional_EE":period,"final_N_state":final,"accepting":False,"R1_claimed_state":14,"finding":"R1 K_odd M23 zero assertion is false for the entire stated odd domain; no exact positive SG value inferred."},indent=2))

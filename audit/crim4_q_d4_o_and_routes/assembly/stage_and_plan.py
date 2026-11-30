from pathlib import Path
import hashlib,json,subprocess,sys
R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
A=R/'audit/crim4_q_d4_o_and_routes'
W=Path('/workspace/scratch/e844b1884790/q30_publication')
PARENT='629f24039300527772a9952a8ee9517f85623701'
BASE_TREE='ec0d42a8021c30fbcbf54e6cbdb35d661759d25d'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==PARENT
assert subprocess.check_output(['git','branch','--show-current'],cwd=R,text=True).strip()=='crim4-staircase-sg-20261129'
assert len(sys.argv)==3,'supply independent publication dir and its seal manifest SHA256'
proof=Path(sys.argv[1]);seal=proof/'SHA256SUMS.txt';sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(seal.read_bytes())==sys.argv[2]
for line in seal.read_text().splitlines():
 h,p=line.split(maxsplit=1);p=p.lstrip('*');assert sha((proof/p).read_bytes())==h,p
inputs=A/'PUBLICATION_INPUT_SHA256SUMS.txt'
for line in inputs.read_text().splitlines():
 h,p=line.split(maxsplit=1);p=p.lstrip('*');assert sha((R/p).read_bytes())==h,p
# Copy an already sealed administrative byte-check verdict; do not execute it.
copied=[]
for p in sorted(proof.rglob('*')):
 if not p.is_file():continue
 assert not p.is_symlink() and '__pycache__' not in p.parts and p.suffix!='.pyc'
 dest=A/'publication/final_check'/p.relative_to(proof);assert not dest.exists()
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes());copied.append(str(dest.relative_to(R)))
allowed={'HANDOFF.md','research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md','research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md','research/CRIM4_Q_D4_O_TERMINAL_REPLY.md','research/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md','research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md','research/CRIM4_Q_D4_O_TWO_REDUCTION.md','research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md','audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md'}
def changed():
 return sorted(set(subprocess.check_output(['git','diff','--name-only','HEAD'],cwd=R,text=True).splitlines())|set(subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=R,text=True).splitlines()))
files=changed();assert all(p in allowed or p.startswith('audit/crim4_q_d4_o_and_routes/') for p in files)
assert all((R/p).is_file() and not (R/p).is_symlink() for p in files)
finalmanifest=A/'FINAL_PUBLICATION_SHA256SUMS.txt';assert not finalmanifest.exists()
finalmanifest.write_text(''.join(sha((R/p).read_bytes())+'  '+p+'\n' for p in files))
files=changed();pathspec=W/'final_pathspec.nul';pathspec.write_bytes(b'\0'.join(p.encode() for p in files)+b'\0')
subprocess.run(['git','add','--pathspec-from-file='+str(pathspec),'--pathspec-file-nul'],cwd=R,check=True)
subprocess.run(['git','diff','--cached','--check'],cwd=R,check=True)
assert not subprocess.check_output(['git','diff','--name-only'],cwd=R,text=True).strip()
tree=subprocess.check_output(['git','write-tree'],cwd=R,text=True).strip()
known=set()
for line in subprocess.check_output(['git','ls-tree','-r',PARENT],cwd=R,text=True).splitlines():
 meta,_=line.split('\t',1);mode,typ,h=meta.split()
 if typ=='blob':known.add(h)
modes={}
for line in subprocess.check_output(['git','ls-files','--stage'],cwd=R,text=True).splitlines():
 meta,name=line.split('\t',1);mode,blob,stage=meta.split();assert stage=='0';modes[name]=(mode,blob)
entries=[];new={}
for name in files:
 b=(R/name).read_bytes();blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();mode,indexblob=modes[name]
 assert blob==indexblob and mode in ('100644','100755')
 entries.append({'path':name,'mode':mode,'type':'blob','sha':blob})
 if blob not in known:new.setdefault(blob,{'path':name,'mode':mode,'type':'blob','content':b.decode('utf-8')})
(W/'final_paths.json').write_text(json.dumps(entries,ensure_ascii=False))
batches=[];current=[];size=0
for entry in sorted(new.values(),key=lambda e:len(e['content']),reverse=True):
 n=len(json.dumps(entry,ensure_ascii=False))
 if current and size+n>350000:batches.append(current);current=[];size=0
 current.append(entry);size+=n
 if size>350000:batches.append(current);current=[];size=0
if current:batches.append(current)
meta=[]
for i,batch in enumerate(batches):
 p=W/('blob_batch_%02d.json'%i);p.write_text(json.dumps(batch,ensure_ascii=False));meta.append({'path':str(p),'entries':len(batch),'chars':len(p.read_text())})
plan={'repository':'hang4309/open-math-research','branch':'crim4-staircase-sg-20261129','parent':PARENT,'base_tree':BASE_TREE,'tree':tree,'changed_files':len(files),'new_unique_blobs':len(new),'reused_or_duplicate_blobs':len(files)-len(new),'main_expected':'f82d7321cad795548e12c22adcfe503092250e91','publication_input_manifest_sha256':sha(inputs.read_bytes()),'independent_publication_manifest_sha256':sys.argv[2],'final_manifest_sha256':sha(finalmanifest.read_bytes()),'copied_publication_check_files':len(copied),'batches':meta}
(W/'plan.json').write_text(json.dumps(plan,indent=2)+'\n');print(json.dumps(plan,indent=2))

from pathlib import Path
import hashlib,re,subprocess
base=Path('/workspace/scratch/ed9e1de5dec9');repo=base/'open-math-research'
head='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
main=(base/'q_d4_author/frozen/CRIM4_Q_ORIGINAL_D4_REDUCTION.md').read_bytes()
assert hashlib.sha256(main).hexdigest()=='c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75'
odd=(base/'q_d4_odd_gap_author/frozen/CRIM4_Q_D4_ODD_GAP_REPLIES.md').read_bytes()
print('ODD_INPUT_SHA256',hashlib.sha256(odd).hexdigest())
assert hashlib.sha256(odd).hexdigest()=='c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b'
print('ODD_MANUSCRIPT\n'+odd.decode())
needed={
 'CRIM4_Q_SIX_LEFT_D4_ODD_B.md':['## 1.'],
 'CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':['## 1.'],
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':['### 3.1','### 4.1'],
 'CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':['### 5.1'],
 'CRIM4_Q_TERMINAL_TWO_SUPPORT.md':['## 2.'],
 'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md':['## 2.','## 4.'],
 'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':['## 1.'],
 'CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md':['## 1.'],
 'CRIM4_Q_SIX_LEFT_EVEN_ROW.md':['## 2.'],
 'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':['## 8.'],
 'CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md':['## 5.'],
 'CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':['## 2.'],
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':['## 1.'],
 'CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md':['## 2.'],
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':['### 6.','## Part II.'],
}
for name,headers in needed.items():
 data=subprocess.check_output(['git','-C',str(repo),'show',head+':research/'+name])
 digest=hashlib.sha256(data).hexdigest()
 declared=re.findall(r'`research/'+re.escape(name)+r'`\s*\|\s*`([0-9a-f]{64})`',main.decode()+'\n'+odd.decode())
 assert declared and all(x==digest for x in declared),(name,digest,declared)
 text=data.decode();print('\nSOURCE',name,'SHA256',digest)
 print('HEADER\n'+text[:min(len(text),2200)])
 for header in headers:
  if header not in text:print('SECTION_NOT_LITERAL',header);continue
  start=text.index(header);following=re.search(r'\n'+re.escape(header.split(' ')[0])+r' [0-9]',text[start+len(header):])
  end=start+len(header)+following.start() if following else len(text)
  print('SECTION',header,'\n'+text[start:min(end,start+6500)])

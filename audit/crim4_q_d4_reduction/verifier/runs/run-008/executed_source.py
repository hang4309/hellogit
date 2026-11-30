from pathlib import Path
import hashlib,re,subprocess
repo=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
head='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
needed={
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':['### 3.1','### 4.1'],
 'CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':['### 5.1'],
 'CRIM4_Q_TERMINAL_TWO_SUPPORT.md':['## 2.'],
 'CRIM4_Q_SECOND_ZERO_LAST_REPLY.md':['## 2.','## 4.'],
 'CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md':['START'],
 'CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md':['START'],
 'CRIM4_Q_SIX_LEFT_EVEN_ROW.md':['## 2.'],
 'CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md':['## 8.'],
 'CRIM4_Q_SIX_LEFT_D8_ODD_SUPPORT.md':['## 5.'],
 'CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':['## 2.'],
 'CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':['START'],
}
for name,headers in needed.items():
 data=subprocess.check_output(['git','-C',str(repo),'show',head+':research/'+name]);text=data.decode()
 print('\nSOURCE',name,'SHA256',hashlib.sha256(data).hexdigest())
 for h in headers:
  start=0 if h=='START' else text.index(h)
  print('SECTION',h,'\n'+text[start:start+2100])

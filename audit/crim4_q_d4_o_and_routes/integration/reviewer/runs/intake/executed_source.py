from pathlib import Path
from hashlib import sha256
import json

root=Path(__file__).resolve().parent
workspace=Path('/workspace/scratch/e844b1884790')
inputs=[
 ('draft/Q30.md','q30_integration/draft/Q30.md','65c57a11a27b091315a07d4a48b14e00fcd591d49b598476c5f72d8fa47f45ad'),
 ('draft/HANDOFF_CURRENT.md','q30_integration/draft/HANDOFF_CURRENT.md','2e0c82f28c52ac8cdb1e1a16b7fe20e0e85d605b148bc10df07d5550e299c9bc'),
 ('draft/PLAN_CURRENT.md','q30_integration/draft/PLAN_CURRENT.md','e70d94dcf53de59ca27b2b9100cffa344ba56600df4aa2fdb6127936d9b6f774'),
 ('public/PUBLIC_ISSUES_16_17.json','q30_integration/PUBLIC_ISSUES_16_17.json','b1041d8377d2c12d733c76a5e4f7870e5c34ec19e6ff32e437184ff0e3bd25a8'),
 ('public/FINAL_EXTERNAL_STATUS.json','q30_final_external_refresh/status.json','577b6b4d7be5680a754f53bd1e03d30a28a22e1c360f8929de30a319db57d7fc'),
 ('accepted/REPORT_O.md','q30_o_review/REPORT_O.md','da85adc64576f0d0fc7117e2ea9582cab39bd7dcce7155e655e4784ccdfb5c50'),
 ('accepted/REPORT_R.md','q30_r_review/REPORT_R.md','e2753b65b909ba73d0b8616268179913adf53431de2d5cbd9e6b1f12998efefa'),
 ('accepted/REPORT_SEND.md','q30_send_review/REPORT_SEND.md','cb8e33dd04eff54c5aa5541c5f67a23db29f173871783979b209094d1849a721'),
 ('accepted/REPORT_I_TWO.md','q30_iodd_two_review/REPORT_I_TWO.md','20e85bdd6377e7b8d9e8c0dc9955d88521ded462bfa9793facf8c410a98589df'),
 ('accepted/REPORT_O_TWO.md','q30_o_two_review/REPORT_O_TWO.md','d3d41ce63162a45890936ba4d37f5f3538c45b79e44e0953189d1f23c822a4fc'),
]
bound=[]
for dst,src,expected in inputs:
    data=(workspace/src).read_bytes()
    actual=sha256(data).hexdigest()
    assert actual==expected,(src,actual,expected)
    target=root/'inputs'/dst
    target.parent.mkdir(parents=True,exist_ok=True)
    assert not target.exists()
    target.write_bytes(data)
    bound.append({'source':str(workspace/src),'copy':str(target.relative_to(root)), 'sha256':actual,'bytes':len(data)})
result={'scope':'byte intake before logical review; no mathematical execution', 'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701','inputs':bound}
(root/'INPUT_BINDINGS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))

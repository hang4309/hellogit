from pathlib import Path
import shutil,hashlib,json
W=Path('/workspace/scratch/e844b1884790/q30_integration');R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research');A=R/'audit/crim4_q_d4_o_and_routes'
shutil.copytree(W/'draft',W/'draft_v1_before_frontiers')
shutil.copy2(W/'INTEGRATION_INPUTS.json',W/'INTEGRATION_INPUTS_v1.json')
new=r'''### 30.4 Two bounded value-two investigations give explicit stopping points

The [O value-two reduction](CRIM4_Q_D4_O_TWO_REDUCTION.md) expands
only the named O table for the proposed direct H reply. Its sixteen
operations give fourteen different children, with only
M34=M45=M56 coinciding. D1 and drop are zero; D9 is the accepted
T^O=1. Thus G(O_d)>=2 for every odd d>=3.

The common zero-merge child is

$$J^O_d=(1,1,1,0,1,d,1,1)
\xrightarrow{M34}(1^4,d,1,1)=X_d(4,2)=2,$$

so that child avoids two. It is distinct from the five-left I_d
below. The ten remaining pointwise no-two atoms are the central
D7 child and the nine rows

$$D2,D3,D6,D8,M12,M23,M67,M78,M89,$$

with their exact tuples in the O note. No listed noncentral atom
has been discharged. The actual fixed base is

$$O_1=(1,1,1,0,0,1,1,1,1)\cong X_3(4,2),\qquad G(O_1)=2.$$

The central child C^O_d=(1,1,1,0,0,1,d-1,1,1) can decrement its
seventh coordinate to O_(d-2). This unconditionally excludes two
from C^O_3, but only conditionally does so for larger d. Consequently
O_3=2 is equivalent to the nine noncentral exclusions at d=3;
and the universal O_d=2 statement is equivalent to those nine
exclusions for **all** odd d>=3, using strictly decreasing induction
from the displayed O1 base. The latter global equivalence does not
remove the central condition at an arbitrary d without its smaller
O premise. Neither side of the universal equivalence is established.

A shorter right-side proposal K_d=(1,1,1,0,0,1,d) has a different
base: K1 is conjugate to (1,1,3,1,1), whose M45 child is the accepted
(1,1,3,2)=2. Hence K1!=2. This blocks that proposed value-two
starting point; it neither refutes K_d=2 on odd d>=3 nor proves
any needed K value.

The separate [five-left I reduction](CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md)
uses I_d=(1^5,d,1). Its fourteen distinct children include an actual
zero at D1 and the accepted value one (1^5,d,0) at D7, so I_d>=2.
For odd d>=5 its exact remaining criterion is

$$\begin{aligned}
G(I_d)=2\iff{}&G(U^I_d),G(V^I_d),G(W^I_d)\ne2,\\
U^I_d&=(1,0,1,1,1,d,1),\\
V^I_d&=(2,1,1,1,d,1),\\
W^I_d&=(1,1,2,1,d,1).
\end{aligned}$$

At d=3 one must additionally retain
G(1,1,1,1,1,2,1)!=2, the actual D6 child. The old even five-left
interface at c>=4 cannot be called at c=2. None of these residual
conditions is proved. An eventual I=2 proof would exclude two
from L^{M45} via its D4 and from R via its M34 or M45, but this
conditional consequence is not an established analytic refutation
of either candidate. In particular no new exact R value follows.

These bounded investigations preserve the actual next obstacles;
they do not replace external finite reports with unproved all-d
claims or close any original-parent row.

'''
p=W/'draft/Q30.md';s=p.read_text();s=s.replace('This continuation adds three separately reviewed','This continuation adds five separately reviewed');s=s.replace('### 30.4 Exact remaining work and publication scope',new+'### 30.5 Exact remaining work and publication scope');s=s.replace('binds three frozen manuscripts, separate Reviewer and fresh-context','binds five frozen manuscripts, separate Reviewer and fresh-context');s=s.replace('starting with the already supported O candidate;\nits value-one witness alone is insufficient.','starting with the exact O residual in Section 30.4;\nits value-one witness and true O1 base alone are insufficient.');p.write_text(s)
p=W/'draft/PLAN_CURRENT.md';s=p.read_text();needle='**Next D4 target:** directly prove H!=2.';extra=r'''The [O value-two residual](CRIM4_Q_D4_O_TWO_REDUCTION.md) now
records the complete 16-operation/14-row table, O>=2, the actual
O1 conjugate X3(4,2)=2, and the zero-merge child's reply to
X_d(4,2)=2. Its pointwise criterion has ten no-two atoms; at d=3
the central one is closed by O1. The universal O=2 assertion is
exactly equivalent to the nine noncentral rows D2,D3,D6,D8,M12,
M23,M67,M78,M89 avoiding two for all odd d>=3, by conditional
decreasing induction. None of those nine global conditions is proved.
The shorter K=(1,1,1,0,0,1,d) has K1!=2, so its analogous base
cannot be borrowed from O1.

The [five-left I residual](CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md)
proves I=(1^5,d,1)>=2 and reduces I=2, for odd d>=5, to the
three no-two rows (1,0,1,1,1,d,1), (2,1,1,1,d,1),
(1,1,2,1,d,1). At d=3 retain the additional (1^5,2,1)!=2
condition. This is not an I=2 theorem and does not yet establish
L^{M45}!=2 or R!=2 analytically.

''';assert needle in s;s=s.replace(needle,extra+needle,1);s=s.replace('only its one-witness is presently\nproved. Supply a complete child table, a zero witness, every no-two\nrow, and the actual d=3 boundary before making that assertion.','its full table, both mex witnesses and O1 base are now recorded,\nbut all nine noncentral no-two families remain. Prove those\nconditions with the stated induction boundary before asserting O=2.');p.write_text(s)
p=W/'draft/HANDOFF_CURRENT.md';s=p.read_text();needle='| 独立审查、冻结哈希、执行记录与外部核对 |';s=s.replace(needle,'| O 值二的九项全域残差与实际 O1 基例 | [O 值二条件稿](research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |\n| 五左 I 值二的三项残差与 d=3 例外 | [I 值二条件稿](research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md) |\n'+needle,1);old='现在只已有 O 的值一见证；还必须给零见证、全部子局面排二和准确的小参数基例。#17 提到的其他 H 子局面仍只是外部候选。';newtext='''新的 O 条件稿已有完整十六操作/十四不同子表、实际零和一见证，故 O>=2；合零子 J^O=(1,1,1,0,1,d,1,1) 回复到已证 X_d(4,2)=2，故该子排二。
真实 O1 共轭 X3(4,2)，恰为二；中央子可减到 O_(d-2)。逐参数仍有十项排二条件，d=3 的中央项由 O1 闭合；全域 O=2 则恰等价于另外九行 D2、D3、D6、D8、M12、M23、M67、M78、M89 对所有奇 d>=3 均排二。
这只是有真实基例的条件归纳，没有证明其中任何一个全域排二条件；不能在单个较大 d 上无条件删除中央项。
短候选 K=(1,1,1,0,0,1,d) 的 K1 另有实际值二回复，因此 K1!=2，不能借用 O1 的归纳起点。

另一份 I=(1^5,d,1) 一层稿已证 I>=2。奇 d>=5 的 I=2 恰剩 (1,0,1,1,1,d,1)、(2,1,1,1,d,1)、(1,1,2,1,d,1) 三项排二；d=3 额外保留 (1^5,2,1)!=2，不能把旧 c>=4 定理套到 c=2。
尚未证明 I=2，也没有因此解析地反证 L^{M45}=2 或 R=2。这里 I 与 O 合零子的 J^O 明确分开。#17 提到的其他 H 子局面仍只是外部候选。''';assert old in s;s=s.replace(old,newtext,1);p.write_text(s)
# Replace only the initial three current-entry insertions; other earlier edits remain.
p=R/'HANDOFF.md';s=p.read_text();tail=s[s.index('## 以下完整保留原有总交接（历史快照）'):];p.write_text((W/'draft/HANDOFF_CURRENT.md').read_text()+tail)
p=R/'research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md';s=p.read_text();s=s[:s.index('### Current Q checkpoint:')]+(W/'draft/PLAN_CURRENT.md').read_text();p.write_text(s)
p=R/'research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md';s=p.read_text();i=s.index('## 30. O has');j=s.index('## 31. Research hygiene',i);s=s[:i]+(W/'draft/Q30.md').read_text()+'\n\n'+s[j:];p.write_text(s)
shutil.move(str(A/'integration/frozen'),str(A/'integration/earlier_draft_v1'))
shutil.copytree(W/'draft',A/'integration/frozen')
shutil.copy2(W/'INTEGRATION_INPUTS_v1.json',A/'integration/INTEGRATION_INPUTS_v1.json')
items=[{'file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted((W/'draft').glob('*.md'))]
issues=W/'PUBLIC_ISSUES_16_17.json';items.append({'file':str(issues),'sha256':hashlib.sha256(issues.read_bytes()).hexdigest(),'bytes':issues.stat().st_size})
manifest={'scope':'Final current-entry integration with O/R/S and bounded O/I residuals; positive candidate equalities remain unproved','files':items}
(W/'INTEGRATION_INPUTS.json').write_text(json.dumps(manifest,indent=2)+'\n');shutil.copy2(W/'INTEGRATION_INPUTS.json',A/'integration/INTEGRATION_INPUTS.json')
print(json.dumps(manifest,indent=2))

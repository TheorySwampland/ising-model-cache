# 精细源标签与完整删除历史：互斥、信息费用和普通 pin 标记

日期：2026-10-29 UTC（2026-10-28 America/Los_Angeles）。
第十一批，起点 `main@0b0279a3e709174b94e363dde490f7096df736fb`。
完整重读本单元 ENTRY。本稿为作者推导；原题的统一正 Binder
幅度与非高斯共形联合命题仍未解决。

## 1. 本批结果与采用的新输入

上一批 [CO] 的方差损失选择恢复原电流完整内部记录边缘，
[SO] 进一步支付粗源标签与完整未选历史的解耦。本批 [NI]
得到另一种全时间资源：实际删除链上每个分量的原源质量
\(s_j=\sum_{x\in C_j}w_x\) 满足

\[
 \mathcal E_H:=E\sum_j s_j^2\le C_f\eta_R\longrightarrow0
 \tag{SI1}
\]

于原三维临界源族，统一于固定源尺度下的有限自由外盒。
NI 的证明使用实际双 current 两点访问界、单 pin 正回归分解，
以及 CD26 在每个真实删域上的磁化 forcing；不是从假定的
Binder 正幅度或源簇独立性推出。本稿采用这一同批作者结果，
把它用于两个确切的联合实验。

首先，按方差损失从完整历史中选择的**精细源对**，与独立原
源对在完整历史上渐近互斥：联合 TV 趋一，互信息至少发散如
\(\log(1/\eta_R)\)。这里仍然保留 CO 的精确原边缘；互斥
发生在与历史的耦合中。SO 的固定粗分辨率解耦及弱空间输运
集中均保留，且下面量化了要识别该耦合差异所需的分辨率。

其次，把普通原源 Poisson pins 与同一完整历史独立耦合。
直到时间 T，出现两个 pins 落入同一历史分量的概率至多
\(T^2\mathcal E_H/2\)。可以在保留完整历史、全部留下的精细
位置及到达时间时，将原记录耦合为每个分量只保留第一次到达。
与此同时，被所有 pins 标记的分量只占至多 \(TM_R\) 的平均
方差时钟质量。这两种小量支付不同问题，不能互相替代。

## 2. 有限实验及真正的随机源划分

固定有限零场自由铁磁图 H 与有限非负源 w，令

\[
 X_D=\sum_{x\in D}w_x\sigma_x,\qquad
 v_D=\mu_DX_D^2,\quad v_0=v_H>0,\quad
 c_x=\mu_H(X_H\sigma_x),\quad
 W=\sum_xw_x,\quad M=\max_{w_x>0}c_x.
 \tag{SI2}
\]

运行 CO2 的真正 sourced-plus-vacuum 删除链。第 j 步记录
\(\rho_j\) 包含源对 \(e_j=(a_j,b_j)\)、完整分量 \(C_j\)
和两个内部整数 currents；余图为 \(D_j=D_{j-1}\setminus C_j\)。
置 \(\delta_j=v_{j-1}-v_j\)、\(\omega_j=\delta_j/v_0\)。
源耗尽后补墓地至确定的有限步数 m，则
\(\sum_j\omega_j=1\)。令 \(\mathcal H\) 表示全部内部历史。

各 \(C_j\) 两两不交，其并集包含所有正源顶点，但不必包含
H 的每个顶点。故它们在正源支撑上给一个实际随机划分
\(\mathcal P_{\mathcal H}\)，并且 \(\sum_js_j=W\)。
没有把它们替换为独立原分量，也没有声称它们是同一份原
双 current 样本的所有分量。

原有序源对概率与单条历史的方差选择概率分别为

\[
 p_H(a,b)=\frac{w_aw_bG_H(a,b)}{v_0},\qquad
 \Pi_{\mathcal H}=\sum_j\omega_j\delta_{e_j}.
 \tag{SI3}
\]

CO10 给 \(E\Pi_{\mathcal H}=p_H\)。给定历史，选 J 的概率为
\(\omega_j\)，并保留 \(e=e_J\)，所得到的联合律记为
\(P(d\mathcal H,de)=P_0(d\mathcal H)\Pi_{\mathcal H}(de)\)。
比较律为 \(Q=P_0\otimes p_H\)，其中 p_H 是实际原图上的
两点概率，不是独立的两个单端概率。

## 3. 精细源对的联合 TV 趋一

对给定历史定义源对事件

\[
 E_{\mathcal H}
 =\{(a,b):a,b\text{ 属于同一个 }C_j\}.
 \tag{SI4}
\]

真实选择必有 \(\Pi_{\mathcal H}(E_{\mathcal H})=1\)。另一方面，
原图两点关联在 \([0,1]\) 内，所以逐历史

\[
 p_H(E_{\mathcal H})
 =\frac1{v_0}\sum_j\sum_{a,b\in C_j}w_aw_bG_H(a,b)
 \le\frac1{v_0}\sum_js_j^2.
 \tag{SI5}
\]

这是 [NI] 的独立原 native 双端分散估计所用的同一个正量。
本稿的新用途是将它作为可读取完整历史的检验。设
\(\alpha_H=E p_H(E_{\mathcal H})\)，则

\[
 \boxed{
 d_{\rm TV}(P,Q)
 =E\,d_{\rm TV}(\Pi_{\mathcal H},p_H)
 \ge1-\alpha_H\ge1-\mathcal E_H/v_0.}
 \tag{SI6}
\]

第一式是具有同一历史边缘的条件概率分解。第二式可逐历史用
SI4，或在联合空间中直接测试 \(\{(\mathcal H,e):e\in E_{\mathcal H}\}\)。
在原方差一临界族中，先耗尽外盒再令 R 增大，SI1 给

\[
 d_{\rm TV}(P_R,Q_R)\longrightarrow1.
 \tag{SI7}
\]

这个结论不要求 \(B_R\to0\)。它也不否定两个实验具有相同的
精细源对边缘：互斥是完整历史和源对之间的关系。选择编号 J
在 SI6 中已经丢掉，故不能将差异仅归因于额外保留 J。

### 精细信息及重复方差选择

由于 \(E\Pi=p_H\)，两者的联合相对熵就是互信息。数据处理
到 SI4 的二元事件，或逐历史使用支持约束，得到

\[
 \begin{split}
 I(\mathcal H;e)
 &=E D(\Pi_{\mathcal H}\Vert p_H)\\
 &\ge E\log\frac1{p_H(E_{\mathcal H})}
 \ge\log\frac1{\alpha_H}
 \ge\log\frac{v_0}{\mathcal E_H}.
 \end{split}
 \tag{SI8}
\]

可将最后的下界与零取最大值。零原概率的源对在真实选择中
也无质量；有限图上不会出现未声明的绝对连续性缺口。
在临界族中，\(I(\mathcal H;e)\ge\log(1/\eta_R)-C_f\)。

若给定同一历史独立抽 r 个方差级别，得到精细对
\(e^{(1)},\ldots,e^{(r)}\)，则条件概率是 \(\Pi_{\mathcal H}^{\otimes r}\)。
相对于 \(P_0\otimes p_H^{\otimes r}\) 的 KL 恰为

\[
 D\bigl(P_0\Pi_{\mathcal H}^{\otimes r}
       \Vert P_0p_H^{\otimes r}\bigr)
 =rE D(\Pi_{\mathcal H}\Vert p_H)
 \ge r\log(v_0/\mathcal E_H).
 \tag{SI9}
\]

这里没有把真实 r 个精细源对的未条件边缘假设为乘积。

## 4. 与 SO 的粗标签集中如何并存

令 \(L=\ell(e)\) 是任意确定的 q-cell 源对分区标签；分区可随
R 改变，但在看历史之前固定。SO8–SO10 已证明

\[
 d_{\rm TV}\bigl(\operatorname{Law}(\mathcal H,L),
                 P_0\otimes p_H^\ell\bigr)
 \le\sqrt{qB_H/3},\qquad B_H=-\kappa_{4,H}(X_H)/v_0^2.
 \tag{SI10}
\]

因此当 \(qB_H\to0\) 时，粗标签仍与完整历史解耦，尽管精细
源对的联合 TV 趋一。链式法则给一个定量定位：

\[
 \boxed{
 I(\mathcal H;e\mid L)
 \ge\log(v_0/\mathcal E_H)-\log q.}
 \tag{SI11}
\]

若各非零原 cell 概率至少 \(\beta>0\)，可用 SO11 将右端的
\(\log q\) 改成 \(4B_H/(3\beta)\)。这个 beta 前提不被省略。
特别是固定粗格子的剩余细位置能携带发散信息，故弱空间
输运收敛不提供精细历史的独立性。

还可直接量化“从粗标签识别同分量关系”的分辨率费用。
设某个可读取完整历史的判别事件 \(\widetilde E(\mathcal H,L)\)
与 SI4 的真正事件在 P、Q 两个联合实验下的误判概率都至多
\(\varepsilon\)。那么
\(P(\widetilde E)\ge1-\varepsilon\)，且
\(Q(\widetilde E)\le\alpha_H+\varepsilon\)。由 SI10，

\[
 \boxed{
 qB_H\ge3(1-\alpha_H-2\varepsilon)_+^2.}
 \tag{SI12}
\]

这允许判别器任意使用完整历史，而没有允许分区本身事后变化。
若用每个空间坐标边长 hR 的确定性格子，源对格数为
\(q\le C_fh^{-6}\)，则固定小误判要求
\(h\le C_fB_H^{1/6}\)。该后果是一个可辨识分辨率约束，
不是原分量直径、边界厚度或 Binder 幅度的下界。

## 5. 同一完整历史上的普通 Poisson pins

在生成 \(\mathcal H\) 后，独立于它对每个正源点运行速率
\(w_x\) 的 Poisson 流。保留全部到达时间、精细位置和重复
访问，不先取 pin 集合。条件于历史，第 j 个分量内的计数流
\(N_j(t)\) 相互独立，速率为 \(s_j\)。定义事件
\(\mathsf{Coll}_T=\{\exists j:N_j(T)\ge2\}\)。

因为 \(\mathbf1_{\{N\ge2\}}\le N(N-1)/2\)，有逐历史上界
\(P(\mathsf{Coll}_T\mid\mathcal H)\le T^2\sum_js_j^2/2\)。
所以

\[
 \boxed{P(\mathsf{Coll}_T)\le\frac{T^2}{2}\mathcal E_H.}
 \tag{SI13}
\]

这一事件包含重复访问同一个顶点，也包含两个不同顶点落在
同一完整历史分量中，严格强于只排除顶点重复。

### 保留完整记录的第一次到达耦合

从原记录中删掉每个分量的第二次及以后到达，只留下该分量的
第一次到达和原精细位置。给定历史，第 j 个保留时刻独立服从
\(\operatorname{Exp}(s_j)\)，保留位置的条件概率为
\(w_x\mathbf1_{\{x\in C_j\}}/s_j\)，且位置与时刻独立。
对 \(s_j=0\) 的墓地不生成事件。

把这些首次记录按真实时间合并，即给一个无需近似的参考过程。
它保留原历史边缘，并与原 Poisson 记录在
\(\mathsf{Coll}_T^c\) 上完全一致。因此两种**完整联合记录**
在 \([0,T]\) 上满足

\[
 \boxed{
 d_{\rm TV}\bigl(\operatorname{Law}(\mathcal H,\text{全部到达}),
       \operatorname{Law}(\mathcal H,\text{分量首次到达})\bigr)
 \le T^2\mathcal E_H/2.}
 \tag{SI14}
\]

对临界源族，任意 \(T_R^2\eta_R\to0\) 的增长窗口均可用。
这是普通输入记录的绝对误差；若随后按一个总质量
\(\Theta(B_R)\) 的固定时间响应重加权，必须另付相对费用。
不能将 SI14 的小 TV 数值自动改成响应偏置的小 TV。

给定历史，这些首次到达相互独立，但无条件历史分量仍相依。
参考过程也不是把已选分量删除后重新抽取新的 current 核。
它始终只标记最初生成的同一份完整历史划分。

### 原 iid 列表的有限计数版本

若 \(I_1,\ldots,I_N\) 是独立原源位置，概率 \(w_x/W\)，
则给定历史，其分量编号是 iid，概率 \(s_j/W\)。成对并合界给

\[
 \boxed{
 P\{\text{前 N 个位置有两个落在同一历史分量}\}
 \le\frac{N(N-1)}{2W^2}\mathcal E_H.}
 \tag{SI15}
\]

可逐次拒绝已访问分量中的新位置，形成依条件原源权抽取的
分量不放回列表；如果已无足够正源分量，则补墓地。用同一串
原 iid 提议耦合，前 N 次没有碰撞时两列表完全相同，故同一
右端支付完整历史—精细位置列表的 TV。墓地失败已包含在碰撞
事件中，不假定每条历史都至少有 N 个非空分量。

## 6. 所有 pin 标记分量的方差时钟很小

定义两个同路径量

\[
 A_t=\sum_j\omega_j\mathbf1_{\{N_j(t)>0\}},\qquad
 B_t^{\rm count}=\sum_j\omega_jN_j(t).
 \tag{SI16}
\]

前者是在方差时钟 \((0,1]\) 中所有已被 pins 标记的区间的
总长度；后者允许同一区间按到达次数重复计数。这里的“长度”
是准确的 \(\delta_j/v_0\)，不是分量体积或删除步骤计数。

令原完整分量 \(C\sim Q_H\) 的源质量为 \(s(C)\)，并置

\[
 r_H=E_{Q_H}s(C)
 =\frac1{v_0}\sum_xw_xc_x^2,
 \qquad \frac{v_0}{W}\le r_H\le M.
 \tag{SI17}
\]

等式来自原单点 visit，两个不等式分别是加权 Cauchy–Schwarz
及 \(c_x\le M\)。应用 CO3 于固定记录函数
\(1-e^{-ts(C)}\) 与 \(s(C)\)，得到准确公式

\[
 \boxed{
 E A_t=E_{Q_H}(1-e^{-ts(C)}),\qquad
 E B_t^{\rm count}=t r_H\le tM.}
 \tag{SI18}
\]

因此同时对全部 \(t\le T\)，\(A_t\le A_T\)，并有
\(P(\sup_{t\le T}A_t>u)\le TM/u\)。该支付不要求无碰撞。
原临界族的 \(MW\le A_f\) 给

\[
 T_R=o(W_R)\quad\Longrightarrow\quad A_{T_R}\to0
 \quad\text{于 }L^1\text{ 及概率中}.
 \tag{SI19}
\]

NI 的原单分量二阶质量界给 \(E_{Q_H}s(C)^2\le2M^2\)。
利用 \(0\le x-(1-e^{-x})\le x^2/2\)，可进一步写成

\[
 0\le t r_H-E A_t\le t^2M^2.
 \tag{SI20}
\]

当 \(v_0\) 有正下界、\(MW\) 有统一上界且 \(tM\to0\)，
SI17–SI20 给 \(E A_t=t r_H[1+O_f(tM)]\)。所以固定 T 的
平均覆盖是 \(\Theta_f(T/W)\)，没有把它与 SI13 的
\(O_f(T^2\eta)\) 碰撞费用混同。

对恰好 N 次 iid 访问，同一论证给

\[
 E A_N^{\rm iid}
 =E_{Q_H}\left[1-\left(1-\frac{s(C)}W\right)^N\right]
 \le\frac{N r_H}{W}\le\frac{NM}{W}.
 \tag{SI21}
\]

## 7. 从 pin 标记分量中输出一个候选的必付信息

现允许算法在读完历史和 pin 记录后任意选择一个已被 pins
标记的分量；不要求预测选择，也不限制它使用几何。
把原输入条件于至少一个 Poisson 到达，概率为
\(1-e^{-TW}\)，故实际历史边缘仍为 \(P_0\)。

令算法的条件输出概率为 \(\pi_j(\mathcal H,\text{pins})\)，
参考选择仍为同一历史上的 \(\omega_j\)。它们保留完全相同的
历史和 pin 边缘。逐记录支持只在已标记集合上，所以

\[
 D(\pi\Vert\omega)\ge\log(1/A_T).
\]

对条件输入取平均并用 Jensen 与 SI18，得到

\[
 \boxed{
 E[D(\pi\Vert\omega)\mid N(T)\ge1]
 \ge\log\frac{1-e^{-TW}}{E A_T}
 \ge\log\frac{1-e^{-TW}}{T r_H}.}
 \tag{SI22}
\]

对固定 T，在原临界源族中该费用至少
\(\log(W_R/T)-C_f\)。固定 N 次 iid 访问不需条件化；相应
费用至少 \(\log[W/(N r_H)]\)。这些界的参考是已付的方差
选择律，未把输出分量的一个正确边缘等同于完整联合律近似。

如果算法仅以概率 p 输出已标记分量，同一联合实验的二元数据
处理给 \(D\ge d(p\Vert\alpha)\)，其中参考标记概率
\(\alpha=E A_T/(1-e^{-TW})\)。这里记录了确定参考及事件，
不把 KL 当作未经计算的额外假设。

## 8. 与全时间实际纯响应的连接及尚未支付的相对量

IP31 已给普通 pin 全时间三源响应的前两个真实源的正边缘
分解；在有限图同一源归一化下可写为

\[
 v_0p_H(i,j)
 =\mathcal I_H(i,j)+\mathcal A_H(i,j),\qquad
 \mathcal A_H\ge0,
 \quad n_H:=\mathcal I_H(\mathbf1)=v_0-E R_{\rm total}.
 \tag{SI23}
\]

取一份与这个全时间响应实验独立的真实删除历史。由于
归一化响应边缘 \(\mathcal I_H/n_H\le(v_0/n_H)p_H\)，SI5 给

\[
 \boxed{
 P\{\text{全时间响应的两个原源落入同一历史分量}\}
 \le\frac{\mathcal E_H}{n_H}.}
 \tag{SI24}
\]

原临界族在外盒耗尽后有 \(n_R\ge1-O_f(\eta_R)\)，所以两个响应源以
\(1-O_f(\eta_R)\) 的概率属于不同历史分量。这是独立耦合
实验的精确结论；ML 的响应耦合原分量则按构造同时含这两个
源，不能在保留完整历史时将它无成本替换成其中一步。

对截至 T 的响应也有 SI24 的正子测度推论，但分母须换成
真实质量 \(I_H(T)\)。固定正 T 下目前仅有
\(I_H(T)=\Theta(B_R)\)，于是上界为
\(O_f(\eta_R/B_R)\)，不保证消失。这个相对尺度缺口没有因
全时间的趋一质量或 SI14 的普通记录 TV 而消失。

同样，SI19 在 \(T_R=o(W_R)\) 的整个增长范围内说明被所有
普通 pins 直接标记的历史分量只占消失的方差时钟。
它不能推出同时删除这些分量在原全图中只有相同的小方差代价：
\(\delta_j\) 是顺序中的实际余域损失，不是回到原全图后
对第 j 个集合单独删除的损失。未证明的集合次可加性不能被
默认为成立。

因此本批给出了两个实际观测窗口之间的完整标记比较和严格
信息边界，仍未把集体屏蔽压缩为有界个原分量，也未给正 Binder
幅度。允许舍弃哪些标签、需要多细的空间分辨率，以及何时
必须支付响应分母，现在都有明确量化。

## 9. 有限外盒次序、来源和新旧结果归属

所有概率、随机划分、相对熵及耦合首先在固定有限自由 H 中
定义。原临界应用保持原无限态方差一的 w_R，再先固定 R
耗尽 H；此时 \(v_H\to1\)，M_H 被原 M_R 支配。
NI 的 SI1 输入以及本稿所有误差统一于 H。所述渐近陈述采用
有序外盒 \(\limsup/\liminf\) 后再令 R 增大，不预先构造一个
无限全电流历史或假设它具有已证唯一法则。

- [CO] [current-occupation-law.md](current-occupation-law.md)，
  第九批发布 `48c9ff93dc64f880e7aa12d64d5528021dff930c`；
  CO3–CO12 的真实内部记录 occupation、方差选择与单点 visit。
  本批重读直接使用的完整证明。SI18 是其新 pin 标记应用，
  不是新的 activity 交换恒等式。
- [SO] [source-occupation-concentration.md](source-occupation-concentration.md)，
  第十批发布 `1561a78047895d1c7b1fb505cf9f956014ef1dc8`；
  SO8–SO12 的分区 trace、完整历史粗标签 TV 和 KL。
  SI6–SI12 量化本批发现的精细标签边界，不撤回已有粗标签结果。
- [NI] [native-intermediate-geometry.md](native-intermediate-geometry.md)，
  本批作者推导 NI1、NI7、NI16 的全史源质量平方预算、
  原单步二阶质量界及原双端分散；
  其对原 current 二点访问、MC、CD26 的来源归属保留。
  本稿不将同批结果标成先前已发表结论。
- [IP] [independent-pin-flow.md](independent-pin-flow.md)，
  IP15–IP17 的普通历史总回归支付与 IP30–IP31 的真正三源
  全时间正边缘分解。只使用后者实际包含的两个初始源槽位，
  未假设第三到达位置具有完全相同的无分母对称性。

没有为这些有限恒等式安排独立审查或算例。已有证明未变化的
部分直接作为明确版本的输入；本稿的新推导与条件范围均如上。

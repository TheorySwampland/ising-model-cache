# 在共同质量截断下，小簇的协方差可以取成确定量

令 $R=1/a$，使用[原光滑窗 $\psi$ 的方差归一化](../input/foundation.md)。以下估计同时适用于原无限自由态及其有限自由诱导图 $D$，在后者仍用原 $b_R=b(1/R)$。取固定严格正高斯窗 $h$，对每个 FK 簇写
$$
 m_C(f)=b_R\sum_{x\in C}f(x/R),\quad u_C=m_C(h),\quad Q_h=\sum_C u_C^2 .
$$
固定有限组实紧支光滑源均被 $Bh$ 控制。由正源自旋高斯配对界、条件 Jensen 和共同窗方差界，有 $\sup_{R,D}\mathbb E_D e^{\eta Q_h}<\infty$ 对某个 $\eta>0$ 成立。具体地，$Q_h$ 是颜色和平方的条件均值，该和在自由诱导图上仍由无限态的正源高斯矩控制。

上轮[有限盒公式](finite-box-comparison.md)保留了尾部与大簇相关的随机协方差。本节在同一簇上把少量质量平方连续地移入高斯项，以一个与几何独立的高斯场同时处理全部有符号测试。其协方差由普通二点函数和保留簇的平均二次贡献完全给出。

## 一个自由 FK 的方差不等式

在有限自由图上，令每个顶点带一份确定的质量向量，合簇时相加。对簇的向量取非负超可加函数 $A(C)$，即对两个不相交集 $C_1,C_2$ 有 $A(C_1\cup C_2)\ge A(C_1)+A(C_2)$。置 $Z=\sum_C A(C)$，$\ell_D=\mathbb E_D Z$。自由 FK 的域单调性及超可加性给出 $\ell_{D\setminus C}\le\ell_D$：可在大图嵌入小图，新增顶点先当作孤点，再单调开边。在事件“$C$ 是一个完整簇”下，补图上的边取其自由 FK 律。逐个对可能的顶点集使用此事实后求和，得到
$$
 \operatorname{Var}_D Z
 =\mathbb E_D\sum_C A(C)\big[A(C)-(\ell_D-\ell_{D\setminus C})\big]
 \le\mathbb E_D\sum_C A(C)^2.                                      \tag{1}
$$
这里用到的是原自由域的精确权重。相邻单元的[删簇公式 (1)、(4)](../../critical-3d-ising-uniqueness-fk-geometry/work/palm-deletion.md)引入了标量超可加截断并估计删域损失。[Poisson 探索](../../critical-3d-ising-uniqueness-fk-geometry/work/marked-remainder.md)则在已知随机删域时预测协方差。式 (1) 直接估计其所适用的簇函数在整个自由律下的方差。

## 同一阈值处理有符号磁源

对 $\delta>0$，写
$$
 d_C=\min(1,\delta/u_C),\qquad c_C=\sqrt{1-d_C},\qquad
 W_\delta(f,g)=\sum_C d_C m_C(f)m_C(g).
$$
零质量簇的项置零。正半定型 $\mathbb E_D W_\delta$ 是确定的。下式包括非正的交叉项：
$$
 \big\|W_\delta(f,g)-\mathbb E_D W_\delta(f,g)\big\|_{L^2}
 \le C\|f/h\|_\infty\|g/h\|_\infty\,\delta(\mathbb E_D Q_h)^{1/2}. \tag{2}
$$
为证它，先缩放到 $|f|\le h$。令 $v=m_C(f)$、$u=u_C>0$。对区间 $[-1,1]$ 上非负凹函数 $\Phi$，
$$
 A(C)=u\min(u,\delta)\,\Phi(v/u)
$$
是超可加的。合并后比例 $v/u$ 是两个原比例的质量加权均值，可用凹性；每个原簇的 $\min(u,\delta)$ 又都不超过合并后的值。分别取 $\Phi=1$ 与 $\Phi(z)=1-z^2$。两种 $A$ 均不超过 $\delta u$，其和之差恰为 $W_\delta(f,f)$。式 (1) 和三角不等式证明对角估计。先把两个探针各自缩放，再以 $f\pm g$ 极化即得 (2)。所有源均使用同一 $d_C$。

固定格距时，绝对可和的 $h$ 允许先截断顶点权，再送截断至无穷。自由盒单调穷尽中，固定有限组点的连通分划收敛到无限自由 FK 分划。固定格距下 $\sum_C u_C$ 有确定有限上界，故上述估计也适用于原无限态。其常数用的是 $\sup_{R,D}\mathbb E_D Q_h$，无需让这个确定总质量对格距一致有界。

## 原场与两个起点

记 $V_D(f,g)=\mathbb E_D\sum_Cm_C(f)m_C(g)$，并取确定的协方差
$$
 B_{\delta,D}(f,g)=V_D(f,g)-\mathbb E_D\sum_C c_C^2m_C(f)m_C(g)
                  =\mathbb E_D W_\delta(f,g).
$$
对任意实频率 $t$，
$$
 \left|\mathbb E_D e^{itX(f)}
 - e^{-t^2 B_{\delta,D}(f,f)/2}\,
        \mathbb E_D\prod_{u_C>\delta}\cos(t c_Cm_C(f))\right|
 \le C_{f,t}\delta .                                                \tag{3}
$$
$X$ 是相应图的着色场，归一化不变。条件于 FK，把 $\cos(t v)$ 替成 $e^{-t^2 d_C v^2/2}\cos(t c_C v)$。令 $U=t^2 v^2$；对 $0\le s\le d_C U$ 微分 $e^{-s/2}\cos\sqrt{U-s}$，其导数为 $e^{-s/2}[\operatorname{sinc}\sqrt{U-s}-\cos\sqrt{U-s}]/2$，模至多 $C U$。单簇误差至多 $C t^4 d_C v^4$。因 $d_C u_C^4\le\delta u_C^3$，颜色乘积的逐项误差期望至多 $C_{f,t}\delta\,\mathbb E Q_h^{3/2}$。随机二次型换成均值再由 (2) 付 $C_{f,t}\delta$。大簇的期望个数至多 $\mathbb E Q_h/\delta^2$。

还可预先固定保留个数。使用[有限盒中的排序](finite-box-comparison.md)，在半径 $LR$ 的自由盒中只取前 $K$ 个簇，令 $\delta_K=A\sqrt{\log(K+2)/(K+1)}$，其中 $A$ 是足够大的固定常数。比较特征函数时，二次项可以使用**原无限态**的方差写成
$$
 B_{R,L,K}(f,g)=V_{\infty,R}(f,g)
       -\mathbb E^{\rm f}_{\Lambda_{LR}}\sum_{j\le K}c_j^2m_j(f)m_j(g).
                                                                    \tag{4}
$$
(4) 在单个有符号源上未必为非负，因为域单调性只逐项控制正源或协方差核。为了得到对所有联合测试均为正半定的实际高斯模型，先取盒内的 $V_D$ 定义 $B^{\rm box}_{R,L,K}$，它是未保留方差的期望。对比较两个原场的特征函数，可以在数值表达式中用 (4) 代替它，需另支付 $O_{f,t}(L^{-1})$，并不对 (4) 强加正半定性。

具体地，$u_{K+1}>\delta_K$ 蕴含 $Q_h>(K+1)\delta_K^2$，该事件的概率及其上的 $\mathbb E[Q_h\mathbf1]$ 都至多 $C/(K+1)^2$，由统一指数矩选 $A$。从 (3) 删除多余余弦因子并把其平均二次项还给高斯协方差，只付上述误差。对源支于盒中央，原态到自由盒的特征函数代价为 $O_{f,t}(L^{-1})$，原态与盒内的有符号方差差由正包络的方差损失控制在 $C_f/L$，均见[自由盒估计](finite-box-comparison.md)。因两种方差均有统一模上界，在指数内作相应替换的代价也是 $O_{f,t}(L^{-1})$。故
$$
 \left|\mathbb E_\infty e^{itX_{1/R}(f)}
 -e^{-t^2 B_{R,L,K}(f,f)/2}
       \mathbb E^{\rm f}_{\Lambda_{LR}}\prod_{j\le K}\cos(t c_jm_j(f))\right|
 \le C_{f,t}\left[L^{-1}+\sqrt{\frac{\log(K+2)}{K+1}}\right].       \tag{5}
$$
若用 $B^{\rm box}$，误差阶同式 (5)，给出真正的独立高斯场。无盒截断时可直接用 (3)。

这把任意两个真实起点的比较压到原二点函数与大簇空间质量上。对单窗 $f=\psi$，(4) 中第一项在所有起点都恰为一。此时全频率单窗比较只需大簇质量的余弦乘积期望和平均二次质量。对联合磁源取 $f=\sum_i s_i f_i$，(2)–(5) 仍使用同一族保留簇。结果没有要求小簇的协方差与大簇几何分别收敛。

对于第一个未由归一化固定的单窗矩，也可以直接展开。令 $Q(f)=\sum_Cm_C(f)^2,\ Q_{\rm ret}(f)=\sum_C c_C^2 m_C(f)^2$。条件于 FK 的四阶公式给出
$$
 \kappa_4(X(f))=3\operatorname{Var}Q(f)-2\mathbb E\sum_Cm_C(f)^4.
$$
由 (2) 和 $Q(f)-Q_{\rm ret}(f)=W_\delta(f,f)$，用方差差的 Cauchy–Schwarz 界，以及 $(1-c_C^4)m_C(f)^4\le 2d_Cm_C(f)^4$，得到一致估计
$$
 \left|\kappa_4(X(f))
 -3\operatorname{Var}Q_{\rm ret}(f)+2\mathbb E\sum_C c_C^4m_C(f)^4\right|
 \le C_f\delta .                                                     \tag{6}
$$
这里大簇的二次质量涨落与单簇四次质量都保留。单独控制其中之一不足以比较该矩。

## 任一场切线上的分解

在原无限态中，取任意一条场律收敛子列。使用 $h$-加权的有限正测度
$\nu_{R,j}=b_R\sum_{x\in C_j}h(x/R)\delta_{x/R}$，按总质量降序排列。沿进一步子列，可联合抽取所有固定排名的 $\nu_{R,j}$ 和正的随机对测度 $\mathcal Q_R=\sum_j\nu_{R,j}^{\otimes2}$。总质量分别由 $\sqrt{Q_h}$ 和 $Q_h$ 控制。尾部紧性如下：记 $Q_{h,\mathrm{out}}=\sum_Cm_C(h\mathbf1_{\{|x|/R>A\}})^2$。其期望由较宽的固定高斯的方差乘 $Ce^{-cA^2}$ 控制；每个 $\nu_{R,j}$ 的外部质量至多 $\sqrt{Q_{h,\mathrm{out}}}$，$\mathcal Q_R$ 的外部质量至多 $2\sqrt{Q_{h,\mathrm{out}}Q_h}$。因而可按有限测度的弱拓扑联合抽取，保有总质量。平手时的任意可测排序只影响标号。

记 $\nu_j,\mathcal Q$ 为联合极限。在紧支源上置 $\mu_j(f)=\nu_j(f/h)$。每个有限和 $\mathcal Q-\sum_{j\le K}\nu_j^{\otimes2}$ 既是正测度，又是正半定型，两者分别由有限格距传递。取单调极限后，令
$$
 D_h=\mathcal Q-\sum_{j\ge1}\nu_j^{\otimes2}.
$$
这个随机测度实际上是**确定的**。对一个紧支 $f$，用 $F=f/h$ 测试。固定 $\delta$ 时，(2) 中的
$\mathcal Q_R(F,F)-\sum_j(1-\delta/u_j)_+\nu_{R,j}(F)^2$
在取联合极限后仍有同一方差界。确切地，每个有限已排序项连续（在零质量时取零），其后只可能在 $Q_h>(K+1)\delta^2$ 上有贡献，尾部在二阶均值下一致消失。各量有共同四阶矩。令 $\delta\downarrow0$，测试所得极限在二阶均值下收敛到 $D_h(F,F)$，方差因此为零。极化及一个可数稠密测试族给出整份测度的确定性。去掉 $h$ 权后写成 $D(f,g)=D_h(f/h,g/h)$。它由原切线协方差支配为二次型，故在 Schwartz 空间连续。

于是每条场切线均有以下联合表示（几何可以进一步抽取）
$$
                 X(f)= G_D(f)+\sum_{j\ge1}\epsilon_j\mu_j(f) \quad\text{依律}, \tag{7}
$$
其中 $\epsilon_j$ 独立公平且独立于质量测度，中心高斯场 $G_D$ 独立于它们全部。给定几何，级数在每个紧支探针上按均方收敛。为验证联合表示，可在上轮排名尾的条件余弦乘积估计中乘上任意有界连续的联合几何测试。第 $K$ 名后的高斯替换在期望下误差至多 $C_{f,t}\mathbb E Q_h^2/(K+1)$。先取原格距极限，再取 $K\to\infty$，得到 $\exp[-t^2D(f,f)/2]\prod_j\cos(t\mu_j(f))$ 的条件特征函数。共同矩接口及二次型的连续性把全部紧支探针的表示接回原分布场。

旧稿已证明[任何正质量簇在极限中不携带接触项](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/fk-gaussian-dust.md)，以及[切线条件二点测度的对角部分是确定的](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/fk-contact-splitting.md)。所以已知对角项整个落在 (7) 的 $D$ 中。本次确定性还包括质量消失的簇可能留在**分离区域**的协方差。$\mu_j$ 的空间分布与 $D$ 仍可随联合子列改变，且 $D$ 不必由现有论证支于对角线。

# 原 FK 小质量簇的确定协方差

在每个实尺度 $R=1/a$ 与每个自由诱导域 $D$ 上使用原点权 $h_x=b(a)h(ax)\ge0$，记 $u_C=\sum_{x\in C}h_x$、$H=\mathbb E_D\sum_C u_C^2$。$h$ 可取固定紧支包络，亦可取严格正的 Schwartz 包络以同时覆盖全部紧支探针。后者的 $H$ 由原场共同矩估计控制。对任何阈值 $\delta>0$ 和确定的双点探针 $|k(x,y)|\le1$，置
$$
 T_\delta(k)=\sum_{C:\,u_C\le\delta}\ \sum_{x,y\in C}h_xh_y k(x,y).
$$
则对原始、未作任何额外抽样的 FK 键，
$$
 \left\|T_\delta(k)-\mathbb E_D T_\delta(k)\right\|_2
 \le 4\delta\sqrt H .
 \tag{1}
$$
若 $0\le k\le1$，常数 $4$ 可取 $\sqrt2$。$k$ 可随格距及阈值变化，允许空间近对角、两个分离盒、跨窗混合协方差及不光滑指示量。此式同时容许直径为宏观量但窗质量很小的簇。

## 用两个增函数表示硬截尾

设 $w(C)\ge0$ 是簇顶点集的确定超可加权，且随集合增大而不减。例如在不交簇合并时 $w(C\cup C')\ge w(C)+w(C')$。令 $W=\sum_C w(C)$。给定指定完整簇后余域服从自由 FK 律；[双点选簇的删域证明](palm-deletion.md)同样适用于任意可积的簇权。记 $U_D=\mathbb E_D W$，将 $W^2$ 分为同簇项及余域项即得
$$
 \operatorname{Var}_D W
  =\mathbb E_D\sum_C w(C)^2
   -\mathbb E_D\sum_C w(C)(U_D-U_{D\setminus C})
  \le \mathbb E_D\sum_C w(C)^2.
 \tag{2}
$$
自由单调耦合中，大域的连通分划由小域分划添加顶点和合并簇得到，所以 $U_D\ge U_{D\setminus C}$。对无限自由域及可和点权，可先在有限图证明，或直接按指定有限原簇的记录条件化。原临界 FK 几乎处处无无限簇。本节的 $w(C)$ 均以 $\delta u_C$ 支配，故固定格距下 $W\le\delta\sum_xh_x<\infty$。

先取 $0\le k\le1$，为每个簇引入
$$
 w_+(C)=\sum_{x\in C}h_x
    \min\!\left(\delta,\sum_{y\in C}h_y k(x,y)\right),\qquad
 w_-(C)=w_+(C)\mathbf1_{\{u_C>\delta\}} .
$$
合并时，每一个旧 $x$ 所见的行和只增；质量超过阈值也是向上事件。因此两权均超可加，且 $0\le w_\pm(C)\le\delta u_C$。在 $u_C\le\delta$ 上行和已小于等于 $\delta$，故 $T_\delta(k)=W_+-W_-$ 恰好，包括阈值等号。在 FK 律下两项均随开边递增，正关联给 $\operatorname{Cov}(W_+,W_-)\ge0$。代入 (2) 得 $\operatorname{Var}T_\delta(k)\le2\delta^2H$；将一般 $k$ 拆成正负部即得 (1)，亦可取 $2\sqrt2$。整个证明不需阈值附近的簇质量分布连续。

## 真正的终端颜色与泊松余域

固定有限源及实线性组合，把源的格点权记作 $g_x$，取 $|g_x|\le B h_x$，记 $m_C(g)=\sum_{x\in C}g_x$ 与 $K_\delta(g,g)=\mathbb E_D\sum_{u_C\le\delta}m_C(g)^2$。不同探针的 $K_\delta(f,g)$ 同样定义，矩阵为正半定。以 $\mathcal H_\delta$ 表示全部键和所有 $u_C>\delta$ 簇的颜色。独立着色和 (1) 给
$$
 \mathbb E_D\left|
 \mathbb E\!\left[e^{i\sum_{u_C\le\delta}\varepsilon_Cm_C(g)}
      \,\middle|\,\mathcal H_\delta\right]
       -e^{-K_\delta(g,g)/2}\right|
 \le C(B^2\delta\sqrt H+B^4\delta^2 H).
 \tag{3}
$$
事实上 $|\cos z-e^{-z^2/2}|\le C z^4$，而同簇四次幂的总期望至多 $B^4\delta^2H$；协方差代入误差由 (1) 和指数函数在非负半轴的 Lipschitz 界控制。若只考察终端颜色自身的退火特征函数，二阶 Taylor 和 (1) 使右端成为 $C B^4\delta^2H$。对联合相邻窗，可把各窗精确的 $b$ 比吸收到源中，取共同包络。(3) 允许乘入任意有界、可依格距变化的 $\mathcal H_\delta$ 观测，故可以直接把大簇状态与独立确定协方差高斯拼接。

[泊松标记](marked-remainder.md)中，每个簇以条件概率 $e^{-tu_C}$ 逃逸，彼此条件独立。给定键时，未标记双点量 $T_t^{\rm un}(k)$ 的均值是 $\int_0^\infty t e^{-t\delta}T_\delta(k)\,d\delta$，其附加的标记方差期望至多 $\mathbb E\sum_Cu_C^4e^{-tu_C}\le4e^{-2}H/t^2$。在 (1) 中对 $\delta$ 积分，得到
$$
 \operatorname{Var}\,T_t^{\rm un}(k)\le C H/t^2,\qquad
 \operatorname{Var}\,\mathbb E[T_t^{\rm un}(k)\mid\mathcal F_t]\le C H/t^2 .
 \tag{4}
$$
特别地，给定各已命中簇后形成的随机自由域核 $K_t(f,g)$，其无条件均方偏差也由此控制。共同中心是原两点簇核按真实簇质量乘 $e^{-tu_C}$ 后的确定均值。

## 任一联合切线的簇尘是确定高斯场

取同一子列，对严格正的 Schwartz 包络 $h$ 同时提取全窗条件协方差的加权双点测度 $\mathsf Q$、按 $u_C$ 排序的加权簇测度 $\nu_i$，及各紧支探针。总质量 $\mathsf Q(1)$ 全阶有界，均值测度的紧性来自原二点矩收敛；有限簇保留的紧性及严格正包络的构造可参见[大小簇与接触质量](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/fk-gaussian-dust.md)。记
$$
 \mathsf D=\mathsf Q-\sum_i\nu_i^{\otimes2}\ge0 .
$$
此差为正的双点测度，也为正半定协方差型。选确定的 $\delta_l\downarrow0$ 避开极限排序质量原子的可数并。对每个固定 $\delta_l$，阈值以上几乎处处仅有限簇；由坐标及总平方质量的联合收敛，在有界连续双点探针上 $T_{\delta_l}$ 收敛到 $\mathsf Q-\sum_{\nu_i(1)>\delta_l}\nu_i^{\otimes2}$。可先限制 $\mathsf Q(1)\le M$ 使项数至多 $M/\delta_l^2$，再令 $M\uparrow\infty$。全阶矩的一致性使 (1) 传至极限，再令 $l\to\infty$，右端趋零。因此 $\mathsf D$ 在一个可数决定测试族上同时几乎处处等于其确定均值，是确定测度。卸去正包络后即得全体紧支探针上的确定协方差型 $D$。该型受原场共同 Schwartz 半范数控制，由稠密性延至 Schwartz 空间。

在此同一联合切线上，场可表示为保留簇的独立公平符号和，加一个与全部保留几何及其符号独立的中心高斯场，后者协方差为 $D$。先固定上述非原子阈值，由 (3) 在联合特征函数中换入独立高斯，再令阈值趋零；留下的色和在每个探针上条件 $L^2$ 收敛，因平方质量总和有限。这里的 $\mathsf D$ 包含大直径小质量簇在分离空间位置之间的全部剩余协方差。它的对角部分等于该场切线原二点函数的接触量 $c\,dx\,\delta_x(dy)$（已卸包络），因为固定正质量的簇从不承担接触，见上述原稿式 (4)。从而 $\mathsf D$ 在无接触切线上只可能通过非局域协方差出现；纯接触切线上全部场协方差都由确定高斯尘承担。混合情形下独立白噪声的 Gibbs 分解已有证明；从 FK 尘中选出恰好这份白噪声所需的形状条件仍见上述原稿式 (16)。

确定性是对每条联合记录切线分别成立。跨格距仍须比较确定的 $K_\delta(f,g)$ 与大质量簇向量的分布。对固定有限源，(3) 将原场特征响应近似为 $e^{-K_\delta(g,g)/2}\,\mathbb E\prod_{u_C>\delta}\cos m_C(g)$，误差在原尺度上一致为 $O(\delta)$。这使比较两条子列时可以分别跟踪一个确定矩阵和一个大簇名录的退火余弦乘积。

## 一整张尾测度及原磁源上的界

若 $h$ 支撑在固定紧立方体，记 $\mathsf T_\delta$ 为 (1) 的随机双点测度，坐标取 $x/R,y/R$。在这张六维紧立方体上，
$$
 \mathbb E\,d_{\rm BL}(\mathsf T_\delta,\mathbb E\mathsf T_\delta)
 \le C\min\{H,\,H^{5/6}\delta^{1/3}\}.
 \tag{5}
$$
设 $\zeta=\mathsf T_\delta-\mathbb E\mathsf T_\delta$。对边长 $2^{-j}$ 的分格，将每格赋独立公平符号并用所得有界阶梯探针测试 (1)。对符号再平均，得到 $\mathbb E\sum_B\zeta(B)^2\le C\delta^2H$，继而 $\mathbb E\sum_B|\zeta(B)|\le C2^{3j}\delta\sqrt H$。任一测试满足 $|k|\le1$、$\operatorname{Lip} k\le1$ 时，取各格一点，用相邻两层的阶梯近似差展开到 $L$ 层，每层系数至多 $C2^{-j}$。最后近似余项的平均绝对值至多 $C2^{-L}H$，且上述界对测试同时成立。因此左端至多 $C(2^{2L}\delta\sqrt H+2^{-L}H)$；取 $2^L\asymp(\sqrt H/\delta)^{1/3}$ 或使用平凡界即得 (5)。

(2) 的超可加权还有指数矩界。在指定簇的 Palm 律中其余 $W$ 可单调耦合为不超过新取的全域 $W$。故对 $\theta\ge0$，$\partial_\theta\log\mathbb Ee^{\theta W}\le\mathbb E\sum_Cw(C)e^{\theta w(C)}$；$\theta\le0$ 时不等号反向。两侧从零积分均得
$$
 \log\mathbb Ee^{\theta(W-\mathbb EW)}
 \le\mathbb E\sum_C(e^{\theta w(C)}-1-\theta w(C)).
$$
若 $w(C)\le\delta u_C$，取 $|\theta|=(\delta\sqrt H)^{-1}$。按幂展开，$\mathbb E\sum_C u_C^{2l}\le(2l-1)!!H^l$，奇次幂用相邻偶次幂的几何平均（从三次开始）。于是右端有绝对常数界。将此估计分别用于 $W_\pm$ 和 $k$ 的正负部，得到 $\mathbb P(|T_\delta(k)-\mathbb E T_\delta(k)|>s)\le C\exp[-c s/(\delta\sqrt H)]$。特别地，任意固定阶 $L^p$ 中都有 (1) 的同阶界，且对任意一列确定探针和格距，若 $\delta_j\log(j+1)\to0$ 且 $H_j$ 有界，则该中心化尾核沿此列几乎处处趋零。

在两个严格正包络下同时提取联合切线时，它们对原紧支探针给出相同尘核。对 $0\le f,g\le B h_1$，在 $u_C^{(1)}\le\delta$ 但 $u_C^{(2)}>\tau$ 的簇上，其总混合平方质量至多 $B^2\delta^2\tau^{-2}\sum_C(u_C^{(2)})^2$。先对原格距取极限，再依次令 $\delta\downarrow0$、$\tau\downarrow0$，得到单侧比较；交换包络即可。原格点平移同理给卸包络后 $D$ 的连续平移不变性：可选 $h(x)=\exp(-\sqrt{1+|x|^2})$，有界距离的平移使 $h$ 至多变一个有界倍数。用 $n_R/R\to v$ 的格点平移近似位移 $v$，紧支探针的误差由原二点型 Cauchy–Schwarz 控制。原晶格的立方对称性亦传给 $D$。

对任一场切线 $\mu$ 和其几何联合提升，$D$ 的大小还由同一探针的强磁源响应控制：
$$
 D(f,f)\ \le\ \liminf_{s\to\infty}\frac{2}{s^2}
                  \log\mathbb E_\mu e^{sX(f)} .
 \tag{6}
$$
这由独立分解和零均值剩余场的 Jensen 不等式得到。原格点上也可直接用 $\log\mathbb Ee^{sX(f)}\ge\mathbb E\sum_C\log\cosh(s m_C(f))$：保留 $u_C\le\delta$ 的非负项，再用 $\log\cosh z\ge z^2/2-z^4/12$，当 $sB\delta<1$ 即定量控制 $K_\delta(f,f)$。若某严格正包络在该切线满足 $\log\mathbb E_\mu e^{sX(h)}=o(s^2)$，则 $D(h,h)=0$，因正的双点测度 $\mathsf D$ 的总质量为此值，所有尘均消失；真实大簇对该切线实现完整协方差捕获。此项为条件判据，未证明原模型的每条切线均满足强磁源前提。

## 终端完整簇的质量形状

对 $u_C>0$ 记 $\nu_C=u_C^{-1}\sum_{x\in C}h_x\delta_{x/R}$ 为其概率形状。本节 $\nu_C$ 是概率测度，上一节的排序极限 $\nu_i$ 则保留簇质量。任取 $m\ge2$ 和 $|k(x_1,\ldots,x_m)|\le1$，置
$$
 S_{\delta,m}(k)=\sum_{0<u_C\le\delta}u_C^2\,\nu_C^{\otimes m}(k).
$$
在任意原格距及自由域都有
$$
 \|S_{\delta,m}(k)-\mathbb E S_{\delta,m}(k)\|_2
 \le 2\sqrt2\,(m-1)\delta\sqrt H .
 \tag{7}
$$
先不除簇质量，即对 $R_{s,m}=\sum_{0<u_C\le s}u_C^m\nu_C^{\otimes m}(k)$ 应用 (1) 的行和证明。对 $k\ge0$，固定首点，余下 $m-1$ 个点的行和用 $s^{m-1}$ 截顶，所得正、负两权都受 $s^{m-1}u_C$ 支配，而且都超可加。因此 $\|R_{s,m}-\mathbb E R_{s,m}\|_2\le2\sqrt2\,s^{m-1}\sqrt H$，常数允许带符号 $k$。当 $m>2$，
$$
 S_{\delta,m}(k)=\delta^{2-m}R_{\delta,m}
          +(m-2)\int_0^\delta s^{1-m} R_{s,m}\,ds.
$$
这是对每个 $0<u_C\le\delta$ 展开 $u_C^{2-m}$ 所得。两项中心化后使用上界即得 (7)，$m=2$ 已在 (1)。例如用 $m=4$ 可以在同一小质量簇上独立取两对质量点，同时读取第一对是否很近、第二对是否很远。

联合提取有限测度 $\mathcal N=\lim\sum_Cu_C^2\delta_{(u_C,\nu_C)}$，其中第一坐标把零包括在内。紧支包络时形状空间 $\mathcal P(\operatorname{supp}h)$ 紧；严格正 Schwartz 包络时，平方加权形状的平均空间边际在无穷远一致紧，因为 $\mathbb E\sum_Cu_C^2\nu_C(B^c)\le\sqrt{H\mathbb E\sum_Cm_C(h\mathbf1_{B^c})^2}$，末项可用光滑 Schwartz 尾部支配并趋零。取一串紧球并用 Markov，得概率测度空间上形状强度的紧性。排序质量的上尾由总平方质量的矩界控制。记
$$
 \Lambda(d\nu)=\mathcal N(\{0\},d\nu).
$$
这个边界上**整份**按平方质量加权的形状强度都是确定测度。事实上，对固定 $m$ 及有界连续 $k$，沿可用的门槛先取格距极限，再令 $\delta\downarrow0$，(7) 给 $\int \nu^{\otimes m}(k)\,\Lambda(d\nu)$ 方差为零。取可数决定族上的积型 $k=f_1\otimes\cdots\otimes f_m$ 即可识别 $\Lambda$：有限组 $\nu(f_i)$ 处于紧区间，全部联合矩决定其分布，常数槽补足 $m\ge2$。特别地 $\mathsf D=\int\nu^{\otimes2}\Lambda(d\nu)$。更一般地，按概率形状的连续性集合分组，每组的终端协方差均是确定量；按各组分着色，在极限中得到独立高斯分量。

令 $E=\{\delta_z:z\in\mathbb R^3\}$ 为 Dirac 概率形状组成的闭集。原完整 FK 簇可提取的最大纯接触协方差（加权坐标）恰为
$$
 \mathsf D_{\rm pt}=\int_E \nu^{\otimes2}\,\Lambda(d\nu).
 \tag{8}
$$
为实现它，以 $u_C\le\delta$ 且形状到 $E$ 的弱距离不超过 $\eta$ 选择整个簇。对门槛和邻域半径选连续值，依次取格距极限、$\delta\downarrow0$、$\eta\downarrow0$，其条件协方差趋于 (8)。沿原几何子列对一可数探针族取确定的对角序列；最大所选质量趋零，独立颜色的余弦乘积遂给与补集独立的确定高斯。反过来，任意几何选簇法若产生纯对角退火协方差，沿联合极限提取其标记强度 $\mathcal S\le\mathcal N$。非负性迫使 $\mathcal S$ 几乎处处只给满足 $\nu^{\otimes2}$ 支撑在对角上的形状赋权，即只能给 Dirac 形状赋权。正质量排序簇的质量测度无原子，故不能有 Dirac 形状；因此 $\mathcal S\le\mathbf1_E\Lambda$，这给出所称最大性。

用严格正包络 $h(x)=\exp(-\sqrt{1+|x|^2})$ 时，卸包络后的 (8) 具有形式 $c_{\rm FK}\,dx\,\delta_x(dy)$。确实，改用平移后的包络 $\tilde h$ 时，令 $q=\tilde h/h$，其有界且有正下界；形状变为 $q\nu/\nu(q)$，平方强度乘 $\nu(q)^2$。这是在每个格距已成立的连续变换，保留零质量边界并双向保持 Dirac 性。格点平移近似实平移时相应 $q$ 一致收敛。因此卸包络的 (8) 平移不变，局部有限即给常系数。若原场接触系数为 $c$，则 $0\le c_{\rm FK}\le c$。差额正好是 $\Lambda$ 中非 Dirac 形状的原子平方和所承载的对角部分，因为 $\nu^{\otimes2}$ 的对角质量是 $\sum_z\nu(\{z\})^2$。所以 $c_{\rm FK}=c$ 当且仅当 $\Lambda$ 几乎每个带点原子的形状本身就是 Dirac 形状。这个条件保留了旧稿形状判据的未证内容，同时给出每条几何切线上能由完整簇实现的最大白噪声系数，包括可能取零的情况。

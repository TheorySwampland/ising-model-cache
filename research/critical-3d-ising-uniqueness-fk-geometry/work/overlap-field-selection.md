# 由一对独立原副本的重叠场识别原磁场

取两份独立的原三维最近邻精确临界自由态 $\sigma,\tau$。令 $B_R^{\rm Euc}$ 表示半径 $R$ 的欧氏球，置
\[
 H_R=\sum_{z\in B_R^{\rm Euc}}G(z),\quad B_R=\sum_{z\in B_R^{\rm Euc}}G(z)^2,\quad
 \omega=4\pi/3,\quad c_R=\frac{H_R^2}{\omega R^3B_R}.
\]
$H_R$ 是原点 FK 簇的期望球质量，$B_R$ 是两份独立 FK 原点簇之交的期望球质量。下式采用同一对副本，无需人为调整其耦合：
\[
 P_R(f)=(R^3H_R)^{-1/2}\sum_x f(x/R)\sigma_x,\qquad
 Y_R(h)=(R^3B_R)^{-1/2}\sum_x h(x/R)\sigma_x\tau_x.
\]
$P_R$ 的球质量规范便于保留振幅。题面磁场是 $P_R/\sqrt{E P_R(\psi)^2}$，分母有统一正上下界。[原场的实格距紧性、分离点收敛、矩确定性](../input/foundation.md)

## 非白重叠极限的反演

给定任意一列 $R\to\infty$。若 $Y_R$ 的场律在此列收敛，且极限不是单位高斯白噪声，则下列结论成立。

1. 该列全部原磁场及固定混合矩收敛，且极限由这一份 $Y$ 的律唯一确定。任意两列若有相同的非白重叠极限，其题面磁场极限必相同。特别地，实际 $Y_R$ 沿全实格距收敛到一个非白极限，即足以证明原目标中的全场及混合矩唯一。
2. 该列 $c_R\to c>0$。设 $k(z)$ 是 $Y$ 的位移协方差在 $z\ne0$ 上的密度，$J=\int_{|z|\le1}\sqrt{k(z)}\,d^3z$，则 $c=J^2/\omega$。球归一磁场的位移协方差为 $K(z)=\sqrt{k(z)}/J$，没有原点原子。
3. 记 $m_n^Y$ 为重叠极限的 $n$ 点矩测度在全部点互异的集合上的密度。球归一的磁场在该集合的偶阶矩密度为
\[
                 S_n(z_1,\dots,z_n)=J^{-n/2}\sqrt{m_n^Y(z_1,\dots,z_n)}
                      \qquad(n\text{ 偶}).                                  \tag{1}
\]
奇阶磁矩为零。全部磁矩都不给任何碰撞对角质量，所以 (1) 也确定分布意义下的完整磁矩；最后用固定 $\psi$ 定标即可。本反演允许重叠协方差自身有接触项。

先说明紧性所需的矩。对固定紧支窗 $|h|\le C$，两副本独立，$Y_R$ 的偶阶矩在正包络上受两套原 Ising Wick 配对之积的总和上盖。每一项是互不相交的配对叠成的偶环，用窗所在大盒内的矩阵 $A_{xy}=G(x-y)$。有 $\|A\|_{\rm op}\le C H_R$（行和），$\operatorname{Tr} A^2\le C R^3B_R$，$H_R/\sqrt{R^3B_R}\le C$。长度 $2l$ 的环至多 $\|A\|_{\rm op}^{2l-2}\operatorname{Tr}A^2$，除去各点的重叠规范后，每个 $2n$ 阶矩遂至多 $C_h^{2n}[(2n-1)!!]^2$。特别有共同邻零指数矩，有限维律收敛保持各阶矩。Schwartz 源可按单位立方分割并对其平移包络的衰减求和，各立方的界平移一致；共同二阶 Schwartz 半范数也给 $\mathcal S'$ 紧性。[更一般副本阵列及原有限格距矩界](https://github.com/TheorySwampland/ising-model-cache/blob/83b55f921701dceb94bec7b2797b804cd2b8f675/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-quantitative-wick.md)

若 $c_R$ 有趋零子列，旧稿同一有限格距 Wick 误差及协方差白噪声判据，已使 $Y_R$ 沿它趋单位高斯白噪声。旧稿用立方泡图，零判据由固定倍数比较保持。两种窗口间相差的固定环带，其平方质量至多 $CH_R^2/R^3=o(B_R)$，所以在零分支两种归一化亦渐近相同；在本文欧氏归一化下，[参与比的零端判据](https://github.com/TheorySwampland/ising-model-cache/blob/91f359d0730ed5ad3b612ea61b947801a9017d80d/research/critical-3d-ising-uniqueness-scale-path/work/participation-ratio.md)使位移协方差确切趋 $\delta_0$，因此白噪声强度为一。故本节非白假设迫使 $\liminf c_R>0$。反之，任一 $c_R\to c>0$ 的子列上，按原场紧性进一步抽取。对每个穿孔环带，格胞延拓 $K_R(z)=R^3G(\lfloor Rz\rceil)/H_R$ 局部一致趋于 $K(z)$；固定正半径的球面无质量。$c_R$ 的下界给局部 $L^2$ 上盖，因为 $R^3 B_{AR}/H_R^2\le C_A$。原磁二点于原点无接触，且 $\int_{|z|\le1}K(z)dz=1$。格胞边沿误差可用固定环上的一致界直接去掉。原重叠协方差在穿孔环带的密度趋 $\omega c K(z)^2$，故必有非零非接触协方差且 $J=\sqrt{\omega c}$。从同一重叠极限所得 $J$ 唯一，故 $c$ 也唯一。这同时说明原重叠的白协方差与其完整单位白噪声律的收敛等价，零分支的完整律由上述旧稿给出。

令 $m_n^{P,R}$ 表 $P_R$ 的矩测度格胞密度。各格点元组上由两份副本独立，精确有
\[
       m_n^{Y,R}=(\omega c_R)^{n/2}\,(m_n^{P,R})^2 .                       \tag{2}
\]
此处一个共同格胞体积因子取在每个坐标上；也可直接把点自旋密度分别写成 $(R^3/H_R)^{1/2}\sigma_x$ 与 $(R^3/B_R)^{1/2}\sigma_x\tau_x$。分离区的关联在所抽子列局部一致收敛，格胞逼近紧支测试的误差趋零。故 (2) 在该区留下实际极限密度恒等式。原零场 GKS 保证 $S_n\ge0$，因此可取同一个正平方根。原 Ising 的全偶矩测度由正的两点配对积上盖，各二点核都是局部可积密度；每个配对积对全部点的 Lebesgue 测度绝对连续，故在任何碰撞对角上的质量均为零。由此 (1) 识别每条磁聚点的完整矩，矩确定性及紧性识别整列场律。该证明不用重叠高阶碰撞的分类。正 $c$ 时，碰撞部分本身可由[点乘场的独立接触分解](overlap-contact-product.md)确定。

在全实格距上，若原磁二点唯一且指数 $d>3/2$，原点簇球质量正则变化。已证的[超临界平方可积指数下的实际副本乘积定理](https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-product-identification.md)给出反向：原全场唯一时，完整重叠场也唯一且非白。该稿的立方归一化与这里的欧氏归一化由强局部 $L^2$ 极限明确换算。因此在 $d>3/2$ 的二点唯一分支，单一重叠场与原场的全律唯一等价；边缘 $d=3/2$ 时，白重叠极限本身无法在不同磁律间作此反演。

## 原簇三球与两份原簇交集的精确半径响应

令 $U_R=[8H_{2R}-3H_{3R}-5H_R]/H_R$。取一列 $U_R\to0,\ c_R\to c>0$。它本身的题面原场趋于纯 Coulomb 高斯场。在所有固定 $s>0$，两份原 FK 簇交集满足
\[
 \frac{B_{sR}}{B_R}\longrightarrow 1+\frac{4c}3(s-1),\qquad
 c_{sR}\longrightarrow \frac{cs}{1+4c(s-1)/3},\qquad 0<c\le3/4.            \tag{3}
\]
因此若有一个正的参与比下界与 $U_R\to0$ 同列发生，则原模型一定有 $\limsup c_R=3/4$，且有较大实际半径沿一列同时实现纯 Coulomb 磁场和最大参与比。若某个聚点 $0<c<3/4$，还可选出较小实半径趋无穷，使磁场为同一 Coulomb 极限而重叠场趋单位白噪声。这样单一磁场切线可对应两个不同的原重叠极限。若另采用已有待独立复核的[反泡四点下界](https://github.com/TheorySwampland/ising-model-cache/blob/ee48ad593b293d1f62366131df5bb90e7b41cd94/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)，它与纯 Coulomb 四阶矩排除本节的正 $c$ 前提；(1)–(3) 自身不采用该输入。

事实上单尺度 $U_R\to0$ 时，原磁场各切线具有接触加 Coulomb 的高斯协方差。[三球谱判据及高斯性](fk-spectral-transition.md) 正 $c$ 已排除磁二点的接触，故必为纯 Coulomb。球单位质量给 $K(z)=1/(2\pi|z|)$，单位球内平方积分为 $1/\pi$。相应的重叠位移协方差穿孔密度为 $\omega c K^2$，单位球有质量一，所以原点原子大小为 $1-4c/3\ge0$。在半径 $s$ 球积分即得第一式；用 $H_{sR}/H_R\to s^2$ 再得第二式。固定倍率后的磁场仍为同一个齐次 Coulomb 场。依次取固定 $s\to\infty$ 或 $s\downarrow0$，以对角抽取选真半径，趋零倍率时同时要求 $sR\to\infty$。再用[所有实半径的上端参与比](https://github.com/TheorySwampland/ising-model-cache/blob/91f359d0730ed5ad3b612ea61b947801a9017d80d/research/critical-3d-ising-uniqueness-scale-path/work/participation-ratio.md)，即得上极限等号。(3) 还给有限区间可排除的组合：若 $\limsup c_R<3/4$，则在每个充分晚的 $c_R\ge\epsilon>0$ 半径，三球曲率 $U_R$ 有只依赖该模型与 $\epsilon$ 的严格正下界。否则一条反例子列将实现上述最大参与比。这里未决定原模型实际是否有正参与比的低曲率半径。

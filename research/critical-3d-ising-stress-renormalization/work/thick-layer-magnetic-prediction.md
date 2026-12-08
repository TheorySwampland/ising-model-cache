# 从一只内磁窗的整层预测检验单质量应力

对[原磁场的任一实际子列](../input/foundation.md)，不预设高斯性。取 $B=\{-d<x_3<0\}$、$d>0$，$B_R$ 为包含第零格层的相应原格厚层（例如 $-\lfloor dR\rfloor\le x_3\le0$），$\theta$ 为第零平面反射，在上侧预定开盒中取任一非零非负光滑窗 $f$。在真实临界格上用厚层所有自旋预测 $X_R(f)$，记
$$
             M_R(f)=\mathbb E[X_R(f)\mid \sigma_{B_R}].
$$
给定第零格层后最近邻上下两半独立，所以上式恰是给定第零层的条件均值；也可先在反射对称有限自由盒或周期柱再穷尽。[原格两侧的平面预测及反射读数](boundary-translation-spectrum.md)

令 $\Pi_B$ 为极限普通磁二点空间到所有 $X(q)$、$q\in C_c^\infty(B)$ 的**闭线性张成**的投影。在同一子列有以下可由二点全部测定的量
$$
 \begin{aligned}
 {\cal L}_B(f)
 &:=\inf_{q\in C_c^\infty(B)}
       \lim_{R\to\infty}\|M_R(f)-X_R(q)\|_2^2\\
 &= C(f,\theta f)-\|\Pi_B X(f)\|_2^2.                                  \tag{1}
 \end{aligned}
$$
首先对每个固定 $q$ 的有限格交叉矩恰为 $\mathbb E X_R(f)X_R(q)$；反射对称及条件独立又给 $\mathbb E M_R(f)^2=C_R(f,\theta f)$。取矩极限再完成平方即得 (1)。这里允许用整个正物理厚度的宏观磁数据来拟合原层条件均值。逐次细化拟合时先固定测试再取原磁极限。

有精确判据
$$
       {\cal L}_B(f)=0
       \quad\Longleftrightarrow\quad
       C\text{ 为纯白，或无白且其传播谱集中于单质量}.                  \tag{2}
$$
于是仅一只正内磁窗的此项拟合差为零，就足以在同一子列得到[白应力](white-ward-stability.md)或[单质量刚性与原应力](spectral-rigidity.md)的含接触平移 Ward。它补足了[单格面任意线性滤波的必要下界](boundary-magnetic-prediction.md)：(1) 允许整片固定物理厚度并给两个端点上的反向充分性。

## 对任何实际磁律的严格原格差额

在厚层以外的预定深处开盒中另取任一非零非负光滑窗 $g$。对每个真实 $R$，$X_R(f)$ 与 $X_R(g)$ 给定厚层独立，故 $\mathbb E M_R(f)X_R(g)=C_R(f,g)$。将两条磁腿分别减去任意固定厚层线性窗，使用 Schwarz 并让拟合窗依次逼近连续层线性投影，得
$$
 {\cal L}_B(f)\ge
 \frac{|\langle (1-\Pi_B)X(f),(1-\Pi_B)X(g)\rangle|^2}
                      {\|(1-\Pi_B)X(g)\|_2^2}.                         \tag{3}
$$
分母严格正，由 $\widehat C\ge c/(1+|\xi|^2)$ 的全空间嵌入和闭支撑分离即得。分子只用二点，与以同协方差高斯场计算的条件二点平方**逐字相等**。可直接用[厚层势能量的推导 (2)–(3)](thick-layer-translation-information.md)：设 $u_f$ 是 $Cf$ 在 $1/\widehat C$ 能量中投到于 $B$ 为零的势，分子为 $(\int g u_f)^2$。只要逆谱有非零跳跃核，$u_f\ge0$ 且 $\int g u_f>0$。此处没有把真实场的条件律假设为高斯，也没有把普通条件期望和最佳线性预测等同。故 (3) 在所有其余协方差上给严格正的显式差额。

在纯白情形 $C(f,\theta f)=0$，(1) 为零。无白单质量时，在二点空间里平面磁迹可用 $B$ 内薄层逼近，$\Pi_B X(f)$ 是内窗到上边界迹的线性 Dirichlet 预测；内区残余的势支在正半空间，遂与 $B$ 正交。反射窗有同一个平面投影，两侧残余也正交，因此 $\|\Pi_B X(f)\|^2=C(f,\theta f)$。这里亦只用了二点；参见[平面迹的单质量核](plane-translation-sufficiency.md)。这证明 (2) 的充分方向。

## 真实高斯切线的额外微观层信息

沿任一进一步子列使 $M_R(f)$ 连同原磁场联合收敛到 $(M_f,X)$；其固定高矩由条件 Jensen 控制，取收敛子列无需律外假设。令 $\mathcal B$ 为 $B$ 内全磁读数的 $\sigma$ 域。对任意有界连续厚层柱函数 $H$，原条件期望恒等式给 $\mathbb E[M_f H]=\mathbb E[X(f)H]$。由稠密性，
$$
             \mathbb E[M_f\mid\mathcal B]=\mathbb E[X(f)\mid\mathcal B].
$$
所以在任一实际磁律中，(1) 分成
$$
 {\cal L}_B(f)
  =\mathbb E\operatorname{Var}(M_f\mid\mathcal B)
      +\|\mathbb E[X(f)\mid\mathcal B]-\Pi_B X(f)\|_2^2.               \tag{4}
$$
两项分别读出丢掉原厚层微观资料后的损失、以及保留真实连续层后非线性预测相对线性预测的增益。若实际极限磁律高斯，第二项必为零。因此每一个非局部逆谱的高斯切线上，任意固定厚度、即使保留该层连续磁场的**全部可测数据**，每只上侧正磁窗仍有至少 (3) 的真实微观预测方差无法读出。

还可从原厚层同时取深处外窗的条件均值 $M_R(g)$。给定厚层，两侧原测量独立，故对任意上述 $H$ 有 $\mathbb E[M_R(f)M_R(g)H]=\mathbb E[X_R(f)X_R(g)H]$。联合取极限后，得到
$$
 \operatorname{Cov}(M_f,M_g\mid\mathcal B)
                  =\operatorname{Cov}(X(f),X(g)\mid\mathcal B)
                  \quad\text{几乎处处}.
$$
在高斯且逆谱非局部分支，这个隐藏条件协方差对上述每对正窗都是严格正的确定数 $\int g u_f$。它定位了双侧刚体测量从原格边界压到磁切线时仍需跟踪的共同随机量。一般实际切线上 (3)–(4) 保留两项真实可能的来源，已有原模型结论尚未使 (1) 对某条未分类子列趋零。

# 高斯子列会让原重叠对单份磁平方的预测达到二分之一上限

从原自旋 $\sigma$ 出发，另抽独立原副本 $\tau$，形成 $q=\sigma\tau$；在同一 $q$ 上独立重抽一对副本，取其中第一份 $\sigma'$。这个转移在精确临界无限自由态也有[两域自由核的构造](infinite-overlap-domain.md)。记 $Kf(\sigma)=E[f(\sigma')\mid\sigma]$。转移保持原律，且 $K=P^*P\ge0$，其中 $Pf(q)=E[f(\sigma)\mid q]$。对任意实的中心化 $F\in L^2$ 有

$$
 0\le\langle F,KF\rangle\le\tfrac12\|F\|_2^2,\qquad
 \tfrac12\|F\|_2^2-\langle F,KF\rangle
       =\tfrac14 E\operatorname{Var}(F(\sigma)+F(\tau)\mid q). \tag{1}
$$

事实上，两个副本可交换，所以和的条件均值为 $2PF$；独立性给和的方差 $2\|F\|_2^2$。奇的 $F$ 甚至有 $PF=0$，因为同翻两个副本保留 $q$。这里检验的是原自旋的偶观测量。

令 $F_{R,\epsilon}(\sigma)=\int f[X_{1,\epsilon}^2-E X_{1,\epsilon}^2]$，取 $f\ge0$ 光滑紧支撑且非零。在 $p_*<3/2$ 的严格记录上，两份单场的平滑平方和等于旋转后 $U,V$ 的平滑平方和。给定 $q$ 时两域独立，和与差的条件方差相等，[局部平方估计](overlap-square-screen.md)因此给

$$
 0\le \tfrac12\operatorname{Var}F_{R,\epsilon}
       -\langle F_{R,\epsilon},KF_{R,\epsilon}\rangle
       \le C_f(\epsilon+R^{-1})^{3-2p'}. \tag{2}
$$

若一条原磁场子列高斯，先令 $R\to\infty$、再令 $\epsilon\downarrow0$，$\operatorname{Var}F_{R,\epsilon}$ 趋于 $2\iint f(x)C(x,y)^2f(y)\,dx\,dy>0$。严格正性可在 $f$ 的正开集内由[原两点的内区下界](interior-point-correlation.md)得到。因此存在一组越来越大的尺度和逐渐变窄的平滑宽度，使这些中心化磁平方的 Rayleigh 商趋于 $1/2$。由于 $0\le K\le I/2$ 在中心化子空间成立，归一化后的 $F$ 还满足 $\|(I/2-K)F\|_2\to0$。只需证明同一族读数在严格记录上有一致的严格收缩 $\langle F,KF\rangle\le (1/2-\delta)\operatorname{Var}F$，即可由 (2) 排除高斯。也可只对一列先固定再趋零的平滑宽度验证。

## 树及经割点相连的有限块

有限图上相对配置律 $\mu$ 的每个原子都为正；可固定一个根的全局符号，仅保留相对自旋。对任何偶 $F$，取 $q$ 的相对符号全部为正的事件。此时两个相对配置相同。用它在 (1) 的条件方差中保留的量，得到

$$
  E\operatorname{Var}(F(\sigma)+F(\tau)\mid q)
      \ge 4\inf_a\sum_s \mu(s)^2(F(s)-a)^2
      \ge 4\min_s\mu(s)\operatorname{Var}F .
$$

所以任一固定有限块都有严格收缩，常数取决于其相对配置概率。树上可精确求出全部特征值。根符号独立公平，各键变量 $\eta_e=\sigma_x\sigma_y$ 独立，均值 $t_e=\tanh J_e$。观察 $q$ 在这些坐标上恰是观察各独立的 $s_e=\eta_e^{(1)}\eta_e^{(2)}$ 及无信息的根积。每个键的中心化一维子空间的特征值是

$$
 \frac{\operatorname{Cov}(\eta_e,s_e)^2}{\operatorname{Var}\eta_e\operatorname{Var}s_e}
     =\frac{t_e^2}{1+t_e^2}.
$$

多键中心化正交基上取相应特征值之积，含根符号的模式取零。因此整棵树的中心化谱上界恰是各键上述数值的最大值，树可以任意大。同理，对经割点接合的块图，先定根符号，在每块用该块入口割点定相对符号。此坐标变换可逆并保留逐点乘积，零场能量按块相加，故各块相对配置独立，重叠转移按块张量分解。若每块至多固定个顶点，原模型耦合与度数有界，则上述最小原子界在各块一致，整图保持统一严格收缩。

临界三维整格有任意大的无割点块。树与小块的计算给出了 (2) 所需比较成立的一类机制；对原格的大块，仿射界 (2) 与任何固定盒中的严格不等式之间仍隔着尺度一致性。

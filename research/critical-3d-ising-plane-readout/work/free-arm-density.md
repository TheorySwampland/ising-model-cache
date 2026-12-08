# 自由 FK 长臂点的体积大偏差控制磁窗缺口

在原无限体零场 FK 图上固定 $\theta=1/32$、$k=\lfloor\theta r\rfloor$，令 $I_x=\mathbf1_{\{x\leftrightarrow\partial(x+Q_k)\}}$，$H_B=b_r\sum_{x\in B} I_x$。这里 $Q_n=[-n,n]^3\cap\mathbb Z^3$，$b_r$ 是入口正磁窗的原格系数，$b_r^2\asymp(r^3\chi_r)^{-1}$；$d_r=3-E X_r^4$。对整数 $L\ge L_0$ 写 $q=\chi_{Lr}/\chi_r$、$B=Q_{Lr}$。有只依赖固定窗与格点模型的正常数，使每个充分大的 $r$、每个 $a\ge1$ 均满足
\[
 d_r\le c\frac{q^3}{a^2 L^9}
 \quad\Longrightarrow\quad
 \phi\{H_B\ge aL^3\}\ge \tfrac14\exp[-C a^2 L^3/q].              \tag{1}
\]
这是自由态原图出现大密度上偏差的概率下界。特别是，高斯化的磁窗要求原间距长臂点密度具有至少 (1) 那么重的尾。可以固定 $L,a$；实测概率严格低于右端即给同宽静态 Binder 下界，继而由入口的 $G_\eta(r)\ge c_\eta d_r^2$ 得到一档固定噪声下的增益下界。

## 删去接触格墙的原簇

取间隔为 $r$ 的三向坐标格墙（至少一个坐标取指定的模 $r$ 余数），每个胞腔只取与墙格距至少 $k$ 的内核。均匀平移格墙后每站被保留的概率为同一 $p_r$；所有晚宽都有 $p_r\ge p_{\rm core}>1/2$。对任意两站，被同时保留的概率至少 $2p_r-1$。将 $S=b_r\sum_{x\in B\cap\mathrm{core}}\sigma_x$ 对墙的平移平均其方差，二点核非负，可选一确定平移使
\[
       c V\le E S^2\le C V,\qquad V=L^3q .                         \tag{2}
\]
全立方的方差可由内半立方逐点求和下盖，由 $\chi_{2Lr}$ 上盖。这里 $\chi_{2n}\le C\chi_n$ 也可只用协方差推得：较大盒总磁化的 $L^2$ 范数由有限个平移小盒的范数之和控制，再用内半盒求和。类似地分成 $O(L^3)$ 小盒有 $q\le C L^3$。

只需探明包住上述全部核的有限面片（完整胞腔墙）所碰到的所有原 FK 簇，包括其出 $B$ 的部分，以及围住这些簇的闭边。再赋这些簇独立公平符号。记它们对 $S$ 的带号贡献为 $T$。余图由 FK 空间 Markov 性在各剩余分量上给自由边界 FK，含核的余分量各自位于一个胞腔内。先在有限自由宿主中逐簇探索亦给相同结论，然后取临界耗尽。原点簇在精确临界自由态几乎必然有限。每个计入 $T$ 的点都连到距它至少 $k$ 的墙点，故逐样本 $|T|\le H_B$。条件于已探索的几何与符号，$S-T$ 是各胞腔余域中独立零场磁化之和。自由域比较及二点截断半径给其条件方差至多 $b_r^2 |B|\chi_{2r}\le C L^3$。零场正磁源的 Wick 上盖于是对所有实 $t$ 给
\[
     E[e^{t(S-T)}\mid\mathrm{exploration}]\le e^{C t^2 L^3}.       \tag{3}
\]
另一方面，给全图逐簇着色的 $\cosh$ 乘积表明 $E e^{uT}\le E e^{uS}\le\exp(Cu^2 V)$。这里用到了核系数非负以及 $T$ 只保留原图的一部分簇。

## 同宽的尾判据

非负核由 $O(L^3)$ 枚同宽正窗的平移盖住，故四点截断核定号及[四槽 Hölder 不等式](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md)给 $-\kappa_4(S)\le C L^{12} d_r$。Lee–Yang 乘积的二项下界于是给 $\log E e^{t S}\ge t^2 E S^2/2-Ct^4 L^{12}d_r$。结合 (2)、(3) 以及[平面删键定理](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)的 $q\ge c L^\gamma$，可固定 $L_0$ 使 $L\ge L_0$ 时
\[
 \log E e^{tT}\ge c_1 t^2 V
 \qquad\text{只要}\quad t^2 L^{12} d_r\le c_2 V .                  \tag{4}
\]
对 $e^{tT}$ 用 Paley–Zygmund，不等式 $E e^{2tT}\le e^{C t^2 V}$ 给
\[
    \phi\{H_B\ge c_1 t V/2\}\ge\tfrac14e^{-C t^2 V}
     \qquad(t>0,\ c_1 t^2 V\ge2\log2).                             \tag{5}
\]
符号已在左边积分掉。取 $t=C_1 a/q$，常数 $C_1$ 充分大使阈值至少为 $a L^3$；由 $q\le C L^3$ 同时可付掉 $2\log2$。式 (4) 的条件成为 (1) 的缺口条件。这也给一个只用多尺度偏差的充分条件：若沿宽列，某个 $a\ge1,\zeta>0$ 对任意充分大的固定 $L$ 有 $\limsup_r\phi\{H_B\ge a L^3\}\le e^{-\zeta L^3}$，取一个使 $Ca^2/q<\zeta/2$ 且足以吸收 $1/4$ 的固定 $L$ 即有 $\liminf_r d_r>0$。$q\ge c L^\gamma$ 保证这个选择与 $r$ 无关。

还可只用一个固定大小比例的盒及一种超二次尾标度。固定 $L=L_0$，令 $D=H_{Q_{Lr}}/L^3$。给定 $p>2$，令 $K_p=\inf\{K>0:E_\phi\exp[(D/K)^p]\le2\}$。则
\[
                  d_r\ge c_{L,p}(1+K_p)^{-2p/(p-2)}.               \tag{5a}
\]
因为 $q$ 在此固定 $L$ 下有统一上下界，(1) 使 $\phi\{D\ge a\}\ge \frac14e^{-C_L a^2}$ 对 $1\le a\le c_L/\sqrt{d_r}$ 成立。另一方面此概率至多 $2e^{-(a/K_p)^p}$。若 $d_r$ 足够小，取 $a=c_L/\sqrt{d_r}$ 比较两项指数得 (5a)，其余由改小常数处理。特别地，一档固定盒的归一化长臂点密度若有一致的四次指数矩标度，则 $d_r\ge c_L(1+K_4)^{-4}$。这项判据不要求估计热力学极限。

## 零场长臂密度的指数矩

不改变任何原模型参数，定义固定剂量 $s\ge0$ 的几何量
\[
   \mathcal A_r(s)=\sup_{n\ge1}\frac{r^3}{|Q_n|}
                         \log E_\phi e^{sH_{Q_n}} .
\]
在固定 $r$ 上它有限。也可将上确界换为 $n\to\infty$ 的极限；被积量对应的原事件单调，故不交立方上的指数积由 FKG 下盖，平铺大盒即可，对未平铺部分使用 $H\ge0$。对每个 $s\ge0$，
\[
               r^3 P(s b_r)\le C s^2+\mathcal A_r(C_2s),           \tag{6}
\]
其中 $P$ 是原无限体每站的相对磁压强，$C_2=1/p_{\rm core}$ 即可。为证，在任意立方 $B$ 将上节所有 $r^3$ 个平移都保留。全窗 $b_r\sum_{x\in B}\sigma_x$ 恰为这些核窗之平均除以 $p_r$。在各平移间用 Hölder；(3) 的方差控制对任意 $B$ 都可写成 $C b_r^2 |B|\chi_r$，对每个平移又有 $T\le H_B$。故
\[
 \log E e^{s b_r\sum_{x\in B}\sigma_x}
      \le C s^2 b_r^2 |B|\chi_r +\log E_\phi e^{(s/p_r)H_B}.
\]
取热力学极限即得 (6)。由[同宽磁压强判据 (7)](bubble-clock-spectrum.md)，对任一可用的磁化率下增长指数 $\gamma=1+\epsilon_0$，
\[
      d_r\ge c\,[1+\mathcal A_r(C_2)]^{-(9-\gamma)/\gamma},
      \qquad G_\eta(r)\ge c'\,[1+\mathcal A_r(C_2)]^{-2(9-\gamma)/\gamma}. \tag{7}
\]
所以一个剂量的原零场自由 FK 长臂密度指数矩压力沿子列有界，就足以推出正常数的磁缺口及固定精度增益。单独的长臂密度均值上界没有给出 (1) 的尾上界或 (7) 的指数矩上界；这些几何估计在三维临界原模型仍需另证。

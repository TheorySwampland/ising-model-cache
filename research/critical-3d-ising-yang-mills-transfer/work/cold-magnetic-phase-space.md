# 齐次冷却保留的临界磁谱与面片穿出

在三维最近邻零场无限自由态记 $G_c=G_{\beta_c}$、$u_R=\sum_{Q_R}G_c$、$H_R=u_R/R^{3/2}$。$d_R$ 是入口所定非负光滑磁窗在临界端按方差平方归一的负四阶。给定真实齐次逆温 $\beta\in[\beta_c/2,\beta_c]$，令
$$
 e_R=(\beta_c-\beta)u_R\,d_R^{1/4}/\sqrt{H_R}.
$$
温度可以随 $R$ 变化。对任意固定 $A>0$，有与温度及尺度无关的 $C_A$，使充分大 $R$、$e_R\le1$ 时
$$
 0\le \frac1{u_R}\sum_{x\in Q_{\lfloor AR\rfloor}}(G_c(x)-G_\beta(x))
              \le C_A e_R^{4/9}.                                    \tag{1}
$$
若 $q_c(r)=G_c(\lfloor r\rfloor e_1)\asymp r^{-3/2}\ell(r)$，$\ell$ 正且慢变，(1) 的指数可换成任意固定 $0<\alpha<2/3$。特别地，$e_R\to0$ 就使两温在所有固定宏观窗中有相同的协方差切核。两点结论自身允许 $d_R$ 有正下界。

## 从真实热导数读取两温之差

取一枚非负光滑窗 $f$，在 $Q_{2A+2}$ 上等于一，支撑在固定更大立方。记 $V_{\beta,B}$ 是有限自由立方 $B=Q_{\lceil MR\rceil}$ 中 $M_R(f)$ 的方差，$M\ge C_A$。在临界无限态有限次平移原正平台覆盖 $f$；负四阶核逐点非负，四槽 Hölder 及平移不变性给 $D_{c,\infty}(f^4)\le C_A d_R (R^3u_R)^2$。设 $F_i=\sum_x f(x/R)G_{\beta,B}(x,i)$。对每个真实温度应用本色电流首次命中下盖，按边作 Hölder，
$$
 (\partial_\beta V_{\beta,B})^4
   \le C D_{c,\infty}(f^4)
           \left(\sum_{ij\in E(B)}F_i F_j^{1/3}\right)^3 .            \tag{2}
$$
热迹线段上的微观耦合有统一正下界。这里已用温度与自由图上的未归一负四阶单调性。$i,j$ 按每个轴的正向取边。[同温首次命中和任意温度处的方差导数 (11)、(13)](current-encounter.md#从普通-fk-割键到四磁源首次命中) · [四槽 Hölder (2)](../../critical-3d-ising-lorentzian/work/linearized-fourpoint-spectrum.md#铁磁二次型给出的四线性-hölder-界) · [铁磁单调性的勘误](https://arxiv.org/abs/2611.09151)

近区用原临界行和，远区以 MMS 与滑动红外上盖 $G_c(z)\le C (u_R/R^3) R/|z|_\infty$，故 $F_i\le C_A u_R(1+|i|_\infty/R)^{-1}$。从半径 $R$ 至 $MR$ 的格壳把 (2) 中的边和上盖于 $C_A R^3u_R^{4/3}M^{5/3}$。临界自由盒的六面镜像给 $V_{c,\infty}-V_{c,B}\le C_A R^3u_R/M$，冷端的无限方差从上支配冷自由盒方差。沿真实温段积分 (2)，得到
$$
 \frac{V_{c,\infty}-V_{\beta,\infty}}{R^3u_R}
       \le C_A(M^{-1}+e_R M^{5/4}).                                  \tag{3}
$$
对 $|z|_\infty\le AR$，同窗自卷积 $\sum_x f(x/R)f((x+z)/R)\ge c_A R^3$，且每项 $G_c(z)-G_\beta(z)\ge0$。取 $M\asymp_A e_R^{-4/9}$ 即得 (1)。$e_R=0$ 时直接用两温相同。若有双侧慢变包络，Potter 界将这里的远势和镜像分别改为 $C_{A,\epsilon}u_R(1+|i|_\infty/R)^{-3/2+\epsilon}$ 与 $C_{A,\epsilon}M^{-3/2+\epsilon}R^3u_R$。边和改为 $C_{A,\epsilon}R^3u_R^{4/3}M^{1+4\epsilon/3}$，同一个 $M$ 给 $2/3-4\epsilon/9$ 的指数。[自由盒六面镜像 (2)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md#两点的镜像费用)

将 $u_R^{-1}\sum_xG_\beta(x)\delta_{x/R}$ 作为协方差测度。(1) 是冷、热两温在每个紧窗上的全变差比较，原盒质量的滑动上盖又统一控制远处的 Schwartz 尾。接触质量若存在，一并保留。用原场的同一光滑窗归一，或分别用各自方差归一，得到相同极限。沿 $d_R\to0$ 的尺度，冷图中任何有限组固定体磁源的四阶均由临界同形正包络及四槽平移覆盖支付。高阶的 Wick 比较取每个固定阶，随后才放大源的个数。[子图中固定阶 Wick 比较](../../critical-3d-ising-lorentzian/work/embedded-cylinder-transfer.md)

## 较冷的自由圆柱及单盒检验

设有上述双侧慢变包络。取任意 $R\to\infty$、$e_R\to0$，任意固定 $t>0$，$n=\lfloor tR\rfloor$。在**所有键同一 $\beta=\beta_R$**、横截面 $\Gamma=Q_{\lfloor MR\rfloor}^{(2)}$ 自由的圆柱，以该温圆柱自身的 Perron 值归一转移，得 $H_{\beta,\Gamma}$。有固定正紧能带 $I_t$，使对所有充分大的固定 $M$，
$$
 \begin{aligned}
 \liminf_R \operatorname{rank}{\bf1}_{I_t}(RH_{\beta,\Gamma})_{\rm odd}
      &\ge c_tM^2\sqrt{\log M},\\
 \liminf_R\log\operatorname{Tr} e^{-nH_{\beta,\Gamma}}
      &\ge c_tM^2\sqrt{\log M}\qquad(d_R\to0).                       \tag{4}
 \end{aligned}
$$
由 (1)，任一子列先取临界协方差切核，再沿同列取冷体磁源，得到同一个 $F(|p|^2)$，$F(v)\asymp v^{-3/4}$。在磁谱分带证明中可用支撑在正时间 $[1,2]$ 的固定光滑概率脉冲抹平各个时间插入；它在固定能带上的 Laplace 变换有一致正下盖。于是 (1) 直接给全格 Gram 的极限。重新在冷图用六面镜像，单项边界费用至多 $C q_c(cMR)/(u_R/R^3)$，固定 $M$ 后的上极限为 $C M^{-3/2}$。磁态制备、截面中丢去的少数方向及固定阶 Wick 乘积逐项使用冷图自己的二点，如此得 (4)。取极限先固定 $M$，因而无需对 $e_R$ 与增长的矩阵维数作额外配准。[有限能带制备、边界费用及体时间脉冲 (1)–(4)](separated-magnetic-mass-count.md)

用 $a_{\beta,\eta}(n)$ 表全接线 $Q_{\lfloor n/4\rfloor}$ 中，中心格面半宽 $\lfloor\eta n\rfloor$ 的方片未连到盒边的普通 FK 概率，$0<\eta<1/16$。用 $b_\beta(n)$ 表 $n$ 周薄膜同号与反号时间接缝的横向热力学压强差，按每个横向微观站计。同温的 FK 覆盖及横向超可加性分别给
$$
 \log\operatorname{Tr}e^{-nH_{\beta,\Gamma}}
 \le C_{t,\eta}M^2\log(1/a_{\beta,\eta}(n)),\qquad
 \log\operatorname{Tr}e^{-nH_{\beta,\Gamma}}\le |\Gamma|b_\beta(n).
$$
这两条有限图推理对温度没有临界点要求。于是 (4) 在 $d_R\to0$ 时迫出
$$
        a_{\beta,\eta}(\lfloor tR\rfloor)\to0,\qquad
        \lfloor tR\rfloor^2 b_\beta(\lfloor tR\rfloor)\to\infty.    \tag{5}
$$
每个 $\beta$ 的横向压强先按通常的固定周长热力学极限定义。这里正、反号配分的比较用的是普通铁磁 FK 中无奇绕圈的概率。[接线面片覆盖 (6)–(8)](../../critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md#一枚固定接线盒的后果) · [接缝压强的横向极限 (9)](../../critical-3d-ising-lorentzian/work/film-pressure-bound.md#横向热力学极限的接缝压强)

具体地，给定 $\epsilon>0$ 或有限 $K$，若某实际温度有 $a_{\beta,\eta}(R)\ge\epsilon$ 或 $R^2 b_\beta(R)\le K$，原临界窗满足
$$
     d_R\left[1+\frac{((\beta_c-\beta)u_R)^4}{H_R^2}\right]
                   \ge c_{\eta,\epsilon,K}>0                         \tag{6}
$$
于全部充分大 $R$，常数还可依赖两点包络。在任何违反统一下盖的序列上同时有 $d_R\to0$ 与 $e_R\to0$，与 (5) 矛盾。于是可按**面片的真实温度阈值**选冷端。例如取最小降温使 $a_{\beta,\eta}(R)\ge\epsilon$，有限盒连续且随降温单调；若临界自身已满足，则降温为零。$\beta<\beta_c/2$ 也不会成为此阈值的必要选择，因为在固定 $\beta_c/2$，盒内任一点的正边界磁化由从内点到边界邻点的冷二点之和上盖，指数尾支配方片的多项式站数。上盖可由自由盒中把外一层正自旋写成相邻点的有界正场，再沿场积分 GHS 得到。(6) 用一次面片试验便能回传四阶，那里磁方差可以仍超过临界值的一半。

在 $\ell(r)=(\log r)^a$、$a>0$ 的双侧可比分支，令 $s_\delta=\delta^{-2/3}[\log(1/\delta)]^{-a/3}$，$\delta=\beta_c-\beta$。若所有临界切向高斯，每个固定 $t>0$ 都有 (5) 于 $R=\lfloor s_\delta\rfloor$，遍及所有充分晚的真实亚临界温度，因为 $\delta u_R/\sqrt{H_R}\asymp1$。任一固定倍数处的面片避让率有正上极限，或接缝压强乘周长平方有有限下极限，即给原精确临界非高斯子列。另一端的齐次格点几何仍须供给这种上盖或避让。[真实热谱在同一温标上的已有质量界 (10)](spectral-width-thermal-flow.md#每个亚临界温度去掉谱底以后)

一般振荡的平方边际可用长二幂窗。若全部临界切向高斯，取任意温度族满足 $e_{2^j}\to0$（也可只在下述标记集合上要求）。满足 $1+\epsilon\le u_{2^{j+1}}/u_{2^j}\le4-\epsilon$ 且 $a_{\beta_{2^j},\eta}(2^j)\ge\epsilon'$ 的二幂指数集，其上 Banach 密度必为零；最后一条件也可换成 $2^{2j}b_{\beta_{2^j}}(2^j)\le K$。若有正密度，按临界协方差的尺度平稳律抽到一枚没有零质量原子、在有限能带有无限正质量支撑的切核，并来自同一批标记尺度。式 (1) 传递这枚核；有限自由圆柱的镜像费用始终可用热端的 $q_c(cMR)$ 支付。固定任意多个质量带后再放大 $M$，得到冷柱每宏观面积热迹对数的下极限为无穷，与标记条件冲突。[尺度平稳选择、定性热迹与面片判据 (4)–(5)](separated-magnetic-mass-count.md#允许振荡时用尺度驻留选物理面片)

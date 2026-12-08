# 跨过弱键层的长键何时恢复自发磁化

设三维最近邻 Ising 格处于纯临界逆温。按[弱键格层的构造](weak-thermal-grid.md)，在周期为整数 $s$、半厚度为 $\lfloor\sqrt{s}\rfloor$ 的三组格层中，将逆温降低 $s^{-1/8}$。记 $G_c$ 为未扰动无限自由态的两点函数，$\chi_s=\sum_{|x|_\infty\le s}G_c(x)$。固定 $\alpha>0$，对所有格点另加平移不变的无量纲耦合
$$
 K_{xy}=\lambda |x-y|_\infty^{-3-\alpha}
     {\bf1}_{\{s/2\le |x-y|_\infty\le2s\}} .
$$
在每个固定周期先取热力学极限，再令均匀正场趋于零。将出现正自发磁化的幅度的下确界记为 $\lambda_c(s)$。存在只依赖模型及 $\alpha$ 的常数，使所有充分大 $s$ 均满足
$$
             c\,s^\alpha/\chi_s\le\lambda_c(s)\le C\,s^\alpha/\chi_s . \tag{1}
$$
因此每个站为恢复有序所需的新增总耦合量与 $1/\chi_s$ 同阶。下界利用最近邻格层对全部出胞路径的抑制，上界则由一层距离与胞宽同阶的跳跃实现。

## 小耦合下的磁化率

记 $D=\sup_x\sum_yK_{xy}\asymp\lambda s^{-\alpha}$。在任意有限自由盒内，以 $tK$ 加键，置 $L(t)=\max_x\sum_yG_t(x,y)$。未加长键时，上引格层估计先把跨层传输压到 $Cs^4\exp(-cs^{1/4})$，再逐胞求和，给 $L(0)\le C_0\chi_s$，与容器无关。零场 Lebowitz 四点不等式给
$$
 \partial_t G_t(x,y)\le\sum_{\{u,v\}}K_{uv}
       [G_t(x,u)G_t(v,y)+G_t(x,v)G_t(u,y)] .
$$
右侧对 $y$ 求和不超过 $D L(t)^2$，故 $L$ 的右上导数亦满足此界。若 $DC_0\chi_s\le1/2$，积分到 $t=1$ 得 $L(1)\le2C_0\chi_s$。在该有限盒用 GHS 从零场积到 $h>0$，各站磁化至多 $2hC_0\chi_s$。耗尽盒，再取 $h\downarrow0$，由正场唯一性得零自发磁化。

## 有序的格胞比较

在每胞中央取一枚边长 $\lfloor s/4\rfloor$ 的核盒，删去其外的自旋，保留盒内原临界键。在粗格上相邻的两盒间，每对点的距离介于 $s/2$ 和 $2s$ 之间，故可将这些长键一律降至 $k=\lambda(2s)^{-3-\alpha}$，并删去其余长键。单个孤立自由核盒的自旋和 $M$ 满足 $V=E M^2\asymp s^3\chi_s$。上界由 GKS，下界由[有限自由盒镜像界](finite-square-screen.md)应用于盒中央一个足够小、尺度与盒宽成固定比的正窗，再用 $G_c\ge0$ 及固定倍宽的磁化率比较。

令 $X_i=M_i/\sqrt V$。孤立核盒给出的共同先验律 $\mu_s$ 对称、紧支撑、二矩为一。加入保留的长键后，粗格哈密顿量的耦合项精确为 $-j\sum_{i\sim l}X_iX_l$（各边计一次），其中 $j=kV$。该先验在 Wells 比较下支配等概率自旋 $\pm1/\sqrt2$。事实上，其判据是 $E(X^2-1/2)^n\ge0$ 对所有正整数 $n$ 成立。对奇数 $n$，正部的 $n$ 次矩由 Jensen 至少为 $(E(X^2-1/2)_+)^n\ge 2^{-n}$，负部的 $n$ 次矩至多 $2^{-n}$。偶数情形直接成立。[Madrid–Simon–Wells，定理 3.1 与推论 2.6](https://arxiv.org/pdf/2201.10128)

在有限粗盒加微观正场 $h$，对应粗场 $h\sqrt V$。Wells 比较给 $E_hX_i\ge 2^{-1/2}\langle\sigma_i\rangle_{j/2,\,h\sqrt{V/2}}$，右侧为普通粗格 Ising 磁化。若 $j>2\beta_c$，耗尽粗盒后再取零场，右侧严格为正。原周期模型由 GKS 支配删减模型，故胞平均自发磁化为正。结合 $V$ 的估计即得 (1)。

## 边际长键与原两点指数

令 $p_*=\liminf_{r\to\infty}-\log G_c(re_1)/\log r$。MMS 轴值比较给 $\chi_s\le C\sum_{r\le s}(1+r)^2G_c(re_1)$，并由内接的 $\ell^1$ 球得 $\chi_s\ge c s^3G_c(se_1)$。因 $p_*\le3/2$，这两式给 $\limsup_s\log\chi_s/\log s=3-p_*$。于是取 $\alpha=3/2$ 有
$$
           \liminf_s \frac{\log\lambda_c(s)}{\log s}=p_*-3/2 . \tag{2}
$$
原模型满足 $p_*<3/2$，当且仅当存在 $\varepsilon>0$，使幅度 $\lambda=s^{-\varepsilon}$ 的单壳长键在无穷多个周期恢复有序。式 (2) 对端点与亚幂振幅变化均适用。[MMS 比较及折叠不等式，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

本单元的[分隔面磁化率估计](separator-scale-rigidity.md)给 $\chi_s\ge c s^{3/2}$，故在边际幂次，一个充分大的固定幅度对每个充分大周期都恢复有序。若进一步采用该文调用的[边际折叠壳轮廓](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)，则 $\chi_s/s^{3/2}\to\infty$，从而每个固定 $\lambda>0$ 最终都足够。后一结论继承折叠壳研究稿的复核状态；严格幂次增益仍取决于 (2)。

# 磁化率增长的两个端点与高斯切线

设 $\mathcal T$ 为原晶格入口方差一的全部场律切线，$V(r)=b_r^{-2}/r^3\asymp\chi_r$。令 $q_-,q_+$ 是[伸缩余循环](axial-current-window.md)的最小、最大不变平均。它们由实际连续半径上的方差增长确定，$0\le q_-\le q_+\le2$。在此有两个精确的端点识别：
$$
 q_-=0\quad\Longleftrightarrow\quad\mathcal T\text{ 含入口归一化白噪声},
 \qquad
 q_+=2\quad\Longleftrightarrow\quad\mathcal T\text{ 含入口归一化无质量高斯自由场}.
 \tag{1}
$$
达到端点的不变分布只能集中在相应的那个场律上。

证明。写 $v_\mu(s)=E_\mu X(\psi(\cdot/s))^2$。每个实际切线的协方差由接触系数 $c_\mu\ge0$ 及非接触 Yukawa 质量测度 $\rho_\mu$ 给出（含 $m=0$）。按与方差一一致的傅里叶约定，
$$
 W_\mu(s):=s^{-3}v_\mu(s)=\int |\widehat\psi(k)|^2
 \left[c_\mu+\int \frac{s^2}{|k|^2+s^2m^2}\,\rho_\mu(dm)\right]\frac{dk}{(2\pi)^3}.
$$
$W_\mu(1)=1$。逐项比较给出 $1\le W_\mu(e)\le e^2$。第一处取等当且仅当非接触质量测度为零。第二处取等当且仅当接触系数为零且全部非接触谱位于 $m=0$。严格性只需 $\widehat\psi$ 在一块非零动量集上非零。相应的协方差均由参考方差唯一确定；空谱和单个零质量谱的场律由已有的[有限谱刚性](../../critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)确定为高斯场。$\log W_\mu(e)$ 连续，落在闭区间 $[0,2]$。端点期望只能由几乎处处取等的分布达到，反向取该高斯不动点的点质量即可。

(1) 也给出原尺度上的严格幂次。若无无质量高斯自由场切线，紧性使 $\sup_{\mathcal T}W_\mu(e)<e^2$。传回原格所有晚半径，得到 $V(er)/V(r)\le e^{2-\eta}$，其中 $\eta>0$。沿整步迭代再控制尾段，即
$$
 \chi_R/\chi_r\le C(R/r)^{2-\eta}\qquad(R\ge r\gg1).               \tag{2}
$$
若无白噪声切线，同理有 $\chi_R/\chi_r\ge c(R/r)^\eta$（可取另一正 $\eta$）。反过来任何这种全晚尺度严格幂界都排除相应的端点场：在该不动点的实现列令 $R=Lr$，用任意大的固定 $L$ 即与端点增长相矛盾。特别地，上端点场缺席还给出 $\chi_n\gtrsim n^{4/3+\epsilon}$，因[反射电流的有限半径界 (2)](axial-current-window.md) 可取 $q=2-\min(\eta,1/4)<2$，其 $L_n(q)$ 有界，而 $2q/(2q-1)>4/3$。

## 有界压强迫使异常衰减

设原格相对压强满足 $M=\sup_{r\gg1}r^3P(b_r)<\infty$。这已经排除所有无接触高斯切线：对这样的切线任一非零正窗的二次指数矩增长，与[磁窗平铺界 (4)](magnetic-pressure-scale.md) 及 $v_\mu(s)/s^3\to0$ 矛盾。故在此分支 (2) 成立。特别地
$$
 G_n\lesssim n^{-1-\eta}.
$$
这里用 $n^3G_n\lesssim\chi_n$。因此如果原格轴向二点对每个 $\eta>0$ 都不能满足这个幂上界，原模型必有无质量高斯自由场切线，同时 $r^3P(b_r)$ 在它的每一条原格实现列上都趋于无穷。后一句可直接核实：若 $K_{r_i}\le M'$，则固定 $L>1$，在 $R_i=Lr_i$ 仍收敛到同一高斯不动点，且 $b_{r_i}/b_{R_i}\to L^{5/2}$。在原场平铺界中取 $t=b_{r_i}/b_{R_i}$，取极限得 $L^5/2\le C M'L^3$，让固定 $L$ 任意大即矛盾。

有界压强分支还满足
$$
 \chi_n\gtrsim_M n^{3/2},\qquad G_n\gtrsim_M n^{-1}\chi_n^{-1/3}.
 \tag{3}
$$
第一式可由磁化率低谷会给出无接触高斯切线直接推出。也有定量的同尺度解释：原格临界磁化满足 $m(h)\ge c h^{1/3}$（小正场），故 $K_r\gtrsim(\chi_r/r^{3/2})^{-2/3}$。[临界等温线的均场下界](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf)

为证第二式，令 $h_n=nG_n$。前篇的轴向拉普拉斯比较 $h_n=H(n)+O(n^{-2})$、$H$ 非增，加上 $h_n\gtrsim1/n$，给出 $h_j\le C h_n$ 对一切 $j\ge n$ 成立。壳层上界遂给 $\chi_m\le C(\chi_n+m^2 h_n)$ 对 $m\ge n$ 成立（亦可用 $G(x)\le G_{|x|_\infty}$ 直接逐壳求和）。取 $m\asymp\sqrt{\chi_n/h_n}$ 且 $m\ge n$，这两个要求由 $h_n\lesssim\chi_n/n^2$ 相容。(3) 第一式给 $m^{3/2}\lesssim_M\chi_m\lesssim\chi_n$，解得 $h_n\gtrsim_M\chi_n^{-1/3}$。于是存在 $\eta'>0$，所有充分大的 $n$ 满足 $G_n\gtrsim_M n^{-5/3+\eta'}$。若再排除白噪声切线，则 $n^3G_n/\chi_n$ 一致有正下界（否则正距谱为空），下界提高为 $c_M n^{-3/2}$，常数亦可依赖此模型的切线族。

最后，在同一有界压强分支，
$$
 \liminf_{r\to\infty} B_r=0\quad\Longleftrightarrow\quad
   \mathcal T\text{ 含白噪声}.
$$
零缺口子列给出高斯切线。它必须有正接触系数，否则已被平铺界排除。将此高斯切线向紫外伸缩，非接触协方差在 $s^3$ 的尺度单位下消失，故归一化场趋于纯白噪声，轨道闭性把它保留在实际切线集中。反向由四阶矩收敛立即成立。原三维模型中压强是否有界，以及哪一种端点场实际出现，仍待判定。

采用源流单元的较强平面删键定理时，原模型已有 $\chi_R/\chi_r\gtrsim(R/r)^{1+\epsilon_0}$、$n^3G_n\asymp\chi_n$，从而 (1) 的白噪声端点被排除。在这组输入下，有界压强直接强制全晚尺度 $\inf B_r>0$。任一 $a_n\to0$ 的原格列由[斜率端点分析](axial-binder-bound.md) 只可给纯无质量高斯自由场，故此时 $q_+=2$ 也等价于 $\liminf a_n=0$（$a_n\ge-o(1)$ 由轴拉普拉斯差分误差和 $h_n\gtrsim1/n$）。如再采用边际折叠壳轮廓，$\chi_R/R^{3/2}$ 与 $R^{3/2}G_R$ 在全晚尺度都趋于无穷，前两篇所列低谷替代均被排除，固定 $\Delta=3/4$ 的原场方差趋于无穷。严格二点指数仍由[同票率和完整四阶缺口](majority-decay-exponent.md) 给出新的检验。[源流单元的平面删键定理 (1) 及折叠壳推论 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/2467757261e98671404edc2fefc2df05cc296e83/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

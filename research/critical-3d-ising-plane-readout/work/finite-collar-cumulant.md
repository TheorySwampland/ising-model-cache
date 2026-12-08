# 用有限自由盒与接线盒检验原窗的四阶缺口

在原自旋窗处固定非负格权 $w_x=f(x/r)$，令 $S=\sum w_x\sigma_x$。在包含窗及其邻点的有限盒 $B$ 内保留原铁磁内部耦合。自由盒删去所有穿出 $B$ 的边；接线盒保留这些边并将外邻点合为一枚可翻转的自旋。下标 $\mathrm f,\mathrm w,\infty$ 分别表示两种有限零场态与原无限态。写 $V_j=E_j S^2$、$A_j=-\kappa_{4,j}(S)$、$d_j=A_j/V_j^2$、$t=V_{\mathrm w}/V_{\mathrm f}$。在每一个盒和宽上有
\[
 \frac{A_{\mathrm f}}{V_{\mathrm w}^2}\le d_\infty\le\frac{A_{\mathrm w}}{V_{\mathrm f}^2},\qquad
 |d_\infty-d_{\mathrm f}|\le3(1-t^{-2}).                             \tag{1}
\]
这里的 $d_\infty$ 就是入口的 $d_r$。尤其，若有无界宽列在有限盒上测得 $d_{\mathrm f}/t^2\ge c>0$，则同列有 $d_r\ge c$ 和[全宽单档镜像比较](record-scale-pairing.md)给出的 $G_\eta(r)\gtrsim c^2$。自由与接线盒的 $V$ 只需同一个磁窗的二阶矩。

## 接线保留全局自旋翻转

在更大有限自由盒中删去穿出 $B$ 的键得到自由下界；向所有外邻点之间增添耦合并令其趋于无穷，得到接线上界。给定合并点的符号后外部的配分函数由翻转对称而与该符号无关。在每一项非负窗权下，GKS 给 $V_{\mathrm f}\le V_\infty\le V_{\mathrm w}$ 及 $E_{\mathrm f}S^4\le E_\infty S^4\le E_{\mathrm w}S^4$。Camia–Jiang–Newman 的耦合单调性还给 $0\le A_{\mathrm f}\le A_\infty\le A_{\mathrm w}$；其定理容许重合标号。先应用于大有限盒，再耗尽即可。[Ursell 单调性原定理](https://arxiv.org/abs/2207.12247) · [定理一的修订证明](https://arxiv.org/html/2611.09151v1)

因此 $A_\infty-A_{\mathrm f}\le3(V_\infty^2-V_{\mathrm f}^2)$，并有 $d_\infty\ge d_{\mathrm f}(V_{\mathrm f}/V_\infty)^2$。除以 $V_\infty^2$，用 $0\le d_{\mathrm f}\le 2$ 得 (1)。随外盒按包含关系增大，$A_{\rm f},V_{\rm f}$ 递增，$A_{\rm w},V_{\rm w}$ 递减（可在较大接线盒内再合并较小盒的外邻点）。故 (1) 的首对上下界是嵌套的；固定 $r$ 时由临界零自发磁化和自由、加边界的弱收敛，两端均趋于原窗值。

若 $m_B=E_{B,+} S$ 是把合并点固定为正后所得的一阶矩，则
\[
    0\le V_{\mathrm w}-V_{\mathrm f}\le m_B^2,\qquad
    |d_r-d_{\mathrm f}|\le6m_B^2/V_{\mathrm f}.                      \tag{2}
\]
确实 $V_{\mathrm w}=\operatorname{Var}_{B,+} S+m_B^2$。GHS 在有限自由图内加入非负边界场，逐对给 $\operatorname{Cov}_{B,+}(\sigma_x,\sigma_y)\le\langle\sigma_x\sigma_y\rangle_{B,\mathrm f}$，故正权和的方差至多为 $V_{\mathrm f}$。再用 $1-t^{-2}\le2(t-1)$。若窗各站距外界至少 $\ell$（用使平移的 $Q_\ell$ 包含在 $B$ 的约定），则 $m_B\le\sum w_x\,\pi^+(\ell)$；这是正边界域单调性。因此只要 $\pi^+(\ell)\ll\sqrt{\chi_r/r^3}$，即有 $m_B^2=o(V_\infty)$ 和 $V_{\mathrm f}\sim V_\infty$，式 (2) 在增长的窗口上也使自由盒缺口逼近原值。检验 $m_B^2/V_{\rm f}$ 本身完全在同一有限盒内。[正边界一臂的原模型约定](boundary-arm-readout.md)

## 虚磁场的单个零点

写 $\tau_{\mathrm f}$ 为正方向 $t\mapsto E_{\mathrm f}\exp(itS)$ 的第一个正零点，$w_x\ge0$。有限零场 Lee–Yang 乘积给 $A_{\mathrm f}=12\sum_{k}\tau_k^{-4}\ge12\tau_{\mathrm f}^{-4}$，每对正负零点只取正者并计重数。因此
\[
       d_r\ge\frac{12}{(\tau_{\mathrm f}\sqrt{V_{\mathrm w}})^4},\qquad
       G_\eta(r)\ge\frac{c_\eta}{(\tau_{\mathrm f}\sqrt{V_{\mathrm w}})^8}.             \tag{3}
\]
这将固定磁噪声的正常数读出转化为同一有限图的自由窗零点上盖及接线窗方差上盖。若沿某原宽 $d_r\to0$，则无论外围盒怎样选择，$\tau_{\mathrm f}\sqrt{V_{\mathrm w}}\to\infty$。允许在零点计算中把内部耦合再削弱到任一 $\beta\le\beta_c$：只对 $A_{\mathrm f}$ 用单调性，$V_{\mathrm w}$ 的上盖仍在 $\beta_c$ 计算。此检验的正常数条件尚待在无界原宽上建立。

优化外围盒后还能得到充要条件。记 $F_r=\inf_{B\supset\operatorname{supp}w}\tau_{\mathrm f,B}\sqrt{V_{\mathrm w,B}}$，只取前述容纳窗邻点的盒。则
\[
 F_r=\tau_\infty\sqrt{V_\infty},\qquad
 \frac{12}{F_r^4}\le d_r\le\frac{6}{F_r^2},\qquad
 c_\eta F_r^{-8}\le G_\eta(r)\le C_\eta F_r^{-4}.                  \tag{4}
\]
固定宽上，$S$ 是有限多个自旋的有界对称非恒定和，各个生成函数是有限指数型整函数。零场 Lee–Yang 性质及正负零点配对给 Hadamard 乘积，其中没有纯高斯指数因子；无零点将使这个偶整函数为常数。第 $2k$ 阶交替累积量除以 $2(2k-1)!$ 等于 $\sum_j\tau_j^{-2k}$。取 $2k$ 次根再令 $k\to\infty$ 得 $1/\tau_1$。因此前述逐耦合 Ursell 单调性对全部 $2k$ 的结论，给自由首零点随盒增大递减。固定窗的有限支撑和自旋矩收敛使特征函数在复平面紧集上一致收敛；Hurwitz 定理及实零点性质将首零点极限识别为 $\tau_\infty$。同时 $V_{\mathrm w,B}\downarrow V_\infty$，故乘积下确界正是 (4) 的首式。从 $V_\infty=2\sum_j\tau_j^{-2}$ 及 $A_\infty=12\sum_j\tau_j^{-4}\le6V_\infty/\tau_\infty^2$ 得上盖；原镜像增益在同一预定噪声下与 $d_r^2$ 一致可比。于是 $\liminf_{r\to\infty}F_r<\infty$ 与原固定噪声正常数增益子列等价，每次验证 $F_r$ 的有限上界只需某一有限外围盒。

## 只算一枚固定比例的自由盒

在原模型还可去掉接线盒和对任意远边界的优化。令窗支持在 $Q_{C_f r}$ 内，取 $B=Q_{\lceil Lr\rceil}$、$L\ge L_0(f)$。有与 $r,L$ 无关的 $C_f$ 使
\[
  V_{\mathrm f,B}\ge(1-C_f/L)V_\infty,\qquad
  (1-C_f/L)^2d_{\mathrm f,B}\le d_r\le d_{\mathrm f,B}+C_f'/L .       \tag{5}
\]
的确，[自由盒逐面反射的二点估计](../../critical-3d-ising-uniqueness-fk-geometry/work/free-box-screen.md)在窗内将原协方差与自由盒之差逐点上盖为 $C_f\chi_r/(Lr^3)$。各权相乘再求和，利用 $V_\infty\asymp r^3\chi_r$ 及 $\sum w_x\lesssim r^3$ 得第一式。将前文的 $A_\infty-A_{\mathrm f}\le3(V_\infty^2-V_{\mathrm f}^2)$ 与 $A_\infty\ge A_{\mathrm f}$ 分别代入即得其余。$L_0$ 可增大使第一式括号至少为 $1/2$。

对每个这样的 $L$ 记 $z_L(r)=\tau_{\mathrm f,B}\sqrt{V_{\mathrm f,B}}$，完全由同一有限自由盒的同一枚磁窗读出。由有限图 Lee–Yang 两界 $12/z_L^4\le d_{\mathrm f,B}\le6/z_L^2$，
\[
 \limsup_{r\to\infty}G_\eta(r)>0
   \quad\Longleftrightarrow\quad
 \text{存在一个固定整数 } L\ge L_0 \text{ 使 }\liminf_{r\to\infty}z_L(r)<\infty .       \tag{6}
\]
若原宽上 $d_r\ge\delta$，只需选 $L\ge2C_f'/\delta$，自由盒就保留至少一半缺口；反向用 (5) 的乘法下界。故在全尾高斯化分支，每个固定比例的这类自由盒中的方差归一首零点都必须趋于无穷。并且在已知 $d_r\ge c/\log r$ 的[真实见证宽](bubble-clock-spectrum.md)上，$L=\lceil C\log r\rceil$ 即可保住此阶缺口，给出同一有限自由盒的 $z_L(r)\lesssim\sqrt{\log r}$。固定比例上一致有界的首零点仍需证明。

在[轴向倾斜峰宽](axial-envelope-tangent.md)上，外围盒还可缩小。峰值选择对所有外半径同时给 $q(Lr)/q(r)\le C L^{-3/2+\epsilon}$，且 $d_r\ge c\max(\epsilon,1/\log r)$。在自由盒逐点估计中把内盒半径改取 $s=\lfloor cLr\rfloor$，内外盒比例固定，原窗仍在内盒中。因此加权求和以前的逐点绝对误差至多为 $C\chi_s/s^3$。用全宽 $q(r)\asymp\chi_r/r^3$ 及定倍径比较，(5) 中的 $1/L$ 即可换为 $C L^{-3/2+\epsilon}$。取 $L\ge C_0(1+d_r^{-2/3})$，因 $d_r^{-2\epsilon/3}$ 一致有界，误差至多为 $d_r/2$。故显式取 $L=\lceil C_1(1+\log r)^{2/3}\rceil$，这些峰宽上的自由盒已能见到至少一半原缺口及 $z_L(r)\lesssim\sqrt{\log r}$。该缩小只用于所选的峰宽。

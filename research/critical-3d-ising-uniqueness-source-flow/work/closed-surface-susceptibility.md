# 从封闭格面的回归得到全宽三维磁化率下界

取最近邻三维临界 Ising 无限自由态，$G(x)=\langle\sigma_0\sigma_x\rangle$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$J_R=\sum_{0\le k\le R}(1+k)G(ke_1)$，$D_R=RJ_R/\chi_R$。所有充分大**实宽**满足
$$
                         \chi_R\ge c R^{3/2}.                         \tag{1}
$$
这一步由有限铁磁图的逆协方差逐边公式、临界折叠点态下盖与原二点谱比较得到，不用相邻单元的边际四点树图。它将盒磁化率的绝对下增长指数直接推到 $3/2$。对任一固定光滑紧支体源，三维逆协方差在一个封闭格立方表面上的回归代价有下述 (6) 的统一上盖，包括棱与顶点。把跨面上盖在相邻宽度迭代，还能取得 $D_R$ 的全尺度有界性、均方迹及 $\chi_R/R^{3/2}\to\infty$；这些后续结论与其输入分别见[平面分离与尺度选择](separator-scale-rigidity.md)。此处保留独立的有限封闭表面估计。

## 删除封闭表面的格键

在有限零场自由铁磁图取原自旋二点矩阵 $Q$ 及减弱耦合后的矩阵 $Q'$。若每条改动的键至少有一个端点在 $F$，已有逐边逆协方差恒等式给对实源 $f$
$$
 f^T(Q-Q')f\le (Qf)_F^T (Q_{FF})^{-1} (Qf)_F.                    \tag{2}
$$
简述其符号来源。在 Bethe Hessian $H_J$ 中，$ii$ 元的边贡献为 $\sinh^2J_e$，$ij$ 元为 $-\sinh J_e\cosh J_e$。沿一条边增加耦合时，$\partial_{J_e}(Q^{-1}-H_J)=2(Z^{\rm del}/Z)^2 Q^{-1} C_{ij}^{\rm del}Q^{-1}\succeq0$，其中 $C_{ij}^{\rm del}(x,y)=-\kappa_4^{\rm del}(i,j,x,y)/2$。正性来自 Ding–Song–Sun 的任意外场协方差上盖在零场沿实方向求二阶导数。对 $v_F=0$ 有 $v^TQ'^{-1}v\le v^TQ^{-1}v$，因改动的非对角项为零、对角度项递减。在 $f^T Q' f$ 的变分公式中只取 $v_F=0$，即得 (2)。对有限面 $F$ 和有限支撑源直接作自由盒耗尽；$Q_{FF}$ 有统一的奇偶格条件方差下界。[逐边恒等式及删边图计算](bethe-residual.md) · [覆盖上的完整二次型推导 (2)](line-defect.md)

给定固定 $C_c^\infty(\mathbb R^3)$ 实源 $f$，置 $f_R(x)=f(x/R)$。取整格立方表面 $F$，边长与 $R$ 可比，其中心在固定宏观有界区内。若 $V$ 是有限能量格函数，且 $V|_F=(G*f_R)|_F$，则
$$
    (Q f_R)_F^T Q_{FF}^{-1}(Q f_R)_F
       \le\int_{\mathbb T^3}\frac{|\widehat V(p)|^2}{\widehat G(p)}
                                              \frac{d^3p}{(2\pi)^3}.\tag{3}
$$
对支撑在 $F$ 的格系数 $d$，$d^T(Qf_R)_F=\sum_x d_xV(x)$，取 Fourier 配对并用带权 Cauchy–Schwarz，再对 $d$ 取上确界得到 (3)。下文只用有限支撑 $V$。已有[轴谱与红外比较](relative-momentum-profile.md)给 $H(s)=\widehat G(se_1)$ 及 $H(1/r)\asymp\chi_r$，小动量有 $\widehat G(p)\asymp H(|p|)$。$H$ 在零处单调发散，满足有界的倍频比，且 $H(1/r)/H(1/t)\le C(r/t)^2$ 于 $r\ge t\ge1$。全动量的 $\widehat G\ge c>0$ 几乎处处，来自前述奇偶条件方差界。

## 六个面的共同延拓

取小固定 $t_0>0$，令 $w(t)=H(\min(|t|,t_0))^{-1}$ 于一维环面，$w(0)=0$，$|t|$ 表示到零的环距离。上述谱界给
$$
 \widehat G(p)^{-1}\le C\sum_{i=1}^3w(p_i),\qquad
 w(t+t')\le C[w(t)+w(t')],\qquad
 w(t)\le C\chi_R^{-1}(1+R|t|)^2.                                  \tag{4}
$$
积分及卷积均用归一 Haar 测度。定义一维实偶函数 $A$ 的 Fourier 变换
$$
 \widehat A(t)=Z^{-1}H(|t|)\mathbf1_{\{1/R\le |t|\le t_0\}},\qquad
                 Z=\int_{1/R\le|t|\le t_0}H(|t|)\,\frac{dt}{2\pi}
                    \asymp J_R .
$$
末式来自二幂壳及 $J_R\asymp\sum_{2^j\le R}2^{-j}\chi_{2^j}$，最后一个常比壳的贡献也可由上一壳支配。故 $A(0)=1$ 且
$$
 \|\widehat A\|_1=1,\qquad \|\widehat A\|_2^2\le C\chi_R/J_R,
 \qquad \|\sqrt w\,\widehat A\|_2^2=1/Z.                            \tag{5}
$$
坐标 $i$ 上两面格高记为 $k_i^-,k_i^+$。取 $L_i(n)=1-[1-A(n-k_i^-)][1-A(n-k_i^+)]$。在任一面高均为一。$\widehat L_i$ 也满足 (5) 的三条上盖（第一条常数改为三）。确实，由 (4) 和 Young 卷积不等式，
$$
 \|\sqrt w (a*b)\|_2
 \le C\big(\|\sqrt w a\|_2\|b\|_1+\|a\|_1\|\sqrt w b\|_2\big)
$$
对绝对值包络成立；作格移仅添相位。

令 $v(x)=\theta(x/R)(G*f_R)(x)$，其中 $\theta\in C_c^\infty$ 在包含整个立方的固定宏观区域恒为一。取
$$
 V(x)=v(x)\Big[1-\prod_{i=1}^3(1-L_i(x_i))\Big].
$$
整个 $F$ 都满足 (3) 的边值，包括格棱和顶点。光滑源可任意次离散分部求和。具体地在 $\theta$ 的支撑及任一所需的固定格步邻域，$\Delta^\alpha(G*f_R)(x)=(G*\Delta^\alpha f_R)(x)=O_{\alpha,f}(R^{-|\alpha|}\chi_R)$。离散 Leibniz 公式给 $v$ 相同上盖，且支撑占 $O(R^3)$ 点。对每个坐标作分部求和，得到
$$
 |\widehat v(p)|\le C_{f,N}\chi_R\prod_{i=1}^3 B(p_i),\qquad
                   B(t)=R(1+R|t|)^{-N}.
$$
固定 $N\ge5$。由 (4)，$\|B\|_1\le C,\ \|B\|_2^2\le CR,\
\|\sqrt w B\|_1\le C/\sqrt{\chi_R},\ \|\sqrt w B\|_2^2\le CR/\chi_R$。把 $V$ 展成七项，每一项的非空坐标集 $I$ 取了 $L_i$。其 Fourier 绝对包络是 $C_f\chi_R$ 乘三个一维因子的积，$i\notin I$ 的因子为 $B$，$i\in I$ 的因子为 $B_i=B*|\widehat L_i|$。由 (4)、(5) 并分别用 $L^1*L^2$、$L^2*L^1$ 有
$$
              \|B_i\|_2^2\le C\chi_R/J_R\le CR,\qquad
              \|\sqrt w B_i\|_2^2\le C/J_R .
$$
后一个卷积估计中的两项为 $\|B\|_1\|\sqrt w\widehat L_i\|_2$ 与 $\|\sqrt w B\|_1\|\widehat L_i\|_2$；$\chi_R\le C R J_R$ 由 MMS 及壳计数给出。现在用 (4) 的和上盖三维逆谱。若带权坐标在 $I$ 内，它付 $C/J_R$，另两坐标各至多 $CR$；若在 $I$ 外，它付 $CR/\chi_R$，至少一个其它坐标在 $I$ 内且仅付 $C\chi_R/J_R$。七项相加作 Cauchy，不需不同面的相位抵消。因此 (3) 的代价至多
$$
                                C_f\chi_R^2 R^2/J_R .                \tag{6}
$$
取封闭面使 $v$ 能截在与原源直径可比的盒内，上式包含整张边界对源的全部线性预测。

## 真实跨面磁源与临界折叠的同宽比较

取两枚非负光滑非零的固定体窗 $f_1,f_2$，一个支撑在上述立方内部，另一个支撑完全在外，留固定正余量。删除每一条接触 $F$ 的键，两个源在删边自由态独立。由 GKS，任意二点的损失均非负；$f=f_1+f_2$ 的方差损失至少是原格两个平滑窗协方差的两倍。把 (6) 用于 (2)，乘题面 $b_R^2\asymp(R^3\chi_R)^{-1}$，便得
$$
 0\le E[X_{1/R}(f_1)X_{1/R}(f_2)]\le C_{f_1,f_2}/D_R .           \tag{7}
$$
反方向，两个窗各保留一枚严格正的小盒，内有 $\asymp R^3$ 站。MMS 对每个点对给 $G(x-y)\ge G(\lceil C R\rceil e_1)$，而三维临界折叠不等式给 $G(\lceil C R\rceil e_1)\ge c/(R J_R)$。它来自 Duminil-Copin–Panis 定理 1.3 的分母 $\chi_{4n}+nJ_{4n}$，用 $\chi_n\le CnJ_n$ 与固定倍径比较即可。故 (7) 左端至少为 $cR^2/(\chi_R J_R)$。两界乘同一份 $J_R$，就有 $cR^3\le C\chi_R^2$，得到 (1)。[折叠原式及实宽比较](folded-susceptibility-excursion.md) · [Duminil-Copin–Panis 定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1)

对一般位置的固定正源，同一 (6) 可以估计所有触及上述闭格面的任意减弱键。若源处于不同连通分量，(7) 给实际跨域二点；若只需原体窗的方差损失，则无需两源分离，直接以 (2) 与 (6) 对一个源作比较。所有常数独立于 $R$。

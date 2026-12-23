# 三维体磁化的中间动量功率趋于负 Wick 平方

取三维最近邻临界零场 Ising 自由态，设 $q(R)=G(Re_1)=R^{-1}\ell(R)$，其中 $\ell$ 正慢变，且 $\Lambda_R=1+\sum_{j=1}^R q(j)\to\infty$。在 $q(R)$ 规范下，两点极限为 $C(x-y)=|x-y|^{-1}$。穿孔紧集上的二点收敛及局部 Potter 上界排除接触项，原场的 Coulomb 刚性继而给每个固定光滑磁化测试及其混合矩的高斯极限。记该连续场为 $\Phi$。[变化振幅下的协方差与接通估计](nonconstant-coulomb-response.md) · [原场的 Coulomb 刚性证明](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)

给定非零实非负 $a\in C_c^\infty(\mathbb R^3)$。以下三个坐标都作体积平均。写 $d\bar p=d^3p/(2\pi)^3$，定义

$$
 M_R(p)=\frac{1}{R^3\sqrt{q(R)}}\sum_x a(x/R)e^{ip\cdot x/R}\sigma_x,\qquad
 Q_R(L)=\int_{[-\pi R,\pi R]^3}m(p/L)|M_R(p)|^2d\bar p .
$$

$m\in C_c^\infty(\mathbb R^3)$ 实非负、径向递减，在单位球为一、半径二以外为零。上横线表示减去相应测度下的期望。选 $r_R\to\infty$、$r_R=o(R)$，使 $\Lambda_{r_R}/\Lambda_R\to0$，令 $L_R=R/r_R$。对先固定再增大的 $K$，$Q_R(L_R)-Q_R(K)$ 是每份样本上非负的真实磁化功率，只含 $K<|p|<2L_R$。

在先取 $R\to\infty$、再取 $K\to\infty$ 的弱极限中，实际中心化带功率满足

$$
 \overline{Q_R(L_R)-Q_R(K)}\ \Longrightarrow\
             -W_a,\qquad W_a=\int a(x)^2:\!\Phi(x)^2\!:\,d^3x . \tag{1}
$$

该结论可与任何有限组固定原磁化探针同时取极限，二阶矩也收敛。若在每个格尺度用完全相同二点函数的高斯自旋代替，带功率则在同一顺序下均方趋零。具体地，在匹配高斯测度下有

$$
 \limsup_R\operatorname{Var}_{\rm G}(Q_R(L_R)-Q_R(K))\le C_a/K\qquad(K\ge1). \tag{2}
$$

两式给原四阶累积量的一个严格正迹。令 $v_R(p)=m(p/L_R)-m(p/K)\ge0$，则

$$
 \lim_{K\to\infty}\lim_{R\to\infty}\iint v_R(p)v_R(q)
  \kappa_4\big(M_R(p),M_R(-p),M_R(q),M_R(-q)\big)
 \,d\bar p\,d\bar q
 =2\iint\frac{a(x)^2a(y)^2}{|x-y|^2}\,d^3x\,d^3y>0 . \tag{3}
$$

式 (3) 的复磁化可分为实的余弦和正弦模式。也可选一条真正的动量窗序列实现 (1)–(3)。给定任意趋于无穷的上限 $H_R$，可令 $K_R\to\infty$ 足够缓慢，使 $K_R\le H_R$、$K_R=o(L_R)$。对每个固定整数 $K$，下面证明联合弱收敛及二阶矩收敛，并确定匹配高斯方差的极限。再沿递增的 $K$ 逐级选足够大的起始 $R$，同时控制有界 Lipschitz 距离和各二阶矩，即得结论。于是每个固定宏观动量最终都已从真正承载非零分布的带中删除。

## 原格上的宽带中心化

令 $a_x=a(x/R)$。Fourier 反演将 $\overline{Q_R(R/r)}$ 写成 $\sum_u k_r(u)Y_{R,u}$，其中

$$
 k_r(u)=r^{-3}\check m(u/r),\qquad
 Y_{R,u}=\frac{1}{R^3 q(R)}\sum_x a_x a_{x+u}
                          [\sigma_x\sigma_{x+u}-G(u)].
$$

绝对行和有共同上界，$|u|>Tr$ 的绝对尾对 $r\ge1$ 随 $T\to\infty$ 一致趋零。对每个固定 $T$ 有

$$
      \sup_{|u|\le T r_R}\|Y_{R,u}\|_2\to0,\qquad
                         \sup_{R,u}\|Y_{R,u}\|_2<\infty . \tag{4}
$$

为见 (4)，方差中的两对自旋分别以 $x,y$ 为首点。取 $0<\nu<1/2$。当 $|x-y|\le\epsilon R$，普通四点上界中的两交叉积由二点平方和上盖。Potter 及 MMS 给 $G(z)/q(R)\le C_\nu[R/(1+|z|)]^{1+\nu}$ 于所需固定倍数范围，对移位后的球按径向递减核逐壳求和。因此这部分归一方差至多 $C[\epsilon^{1-2\nu}+R^{-(1-2\nu)}]$，统一于 $u$。同算全窗即得 (4) 的共同上界。对 $|x-y|>\epsilon R$ 及 $|u|\le T r_R=o(R)$，两种近远配对的跨距均大于 $\epsilon R/2$。轴向增量 $\Lambda_{Tr_R}-\Lambda_{r_R}$ 有界，故真实接通估计使两项协方差相对各自的 Wick 积一致趋零。先取 $R\to\infty$ 再去 $\epsilon$ 得 (4)。用绝对行和即得 $\|\overline{Q_R(L_R)}\|_2\to0$。[原双自旋的真实避让](nonconstant-coulomb-response.md)

固定 $K$ 时 $\overline{Q_R(K)}$ 收敛到第二 Wiener 混沌变量

$$
 X_K=\int m(p/K)\left[|\Phi(a e^{ip\cdot x})|^2-E|\Phi(a e^{ip\cdot x})|^2\right]d\bar p .
$$

固定紧动量区内磁化关于 $p$ 在每个固定 $L^j$ 中一致 Lipschitz，用原正测试的矩界上盖 $a$ 和 $x_i a$ 即可。由此可先取有限个动量的 Riemann 和，与原固定磁化一起用混合矩收敛，再取积分极限。故真实带功率在该步与所有固定原磁化联合收敛到 $-X_K$，且二阶矩收敛。

## 三维平方核与匹配高斯尾

设 $T_a$ 是 $L^2(\mathbb R^3)$ 上的正算子，核为 $a(x)a(y)/|x-y|$。它是 Hilbert–Schmidt 算子，因为奇性平方在三维局部可积。记 $P_K$ 为连续 Fourier 乘子 $m(p/K)$。在同一连续高斯空间中，$X_K$ 的中心化二次形式对应 $T_a^{1/2}P_K T_a^{1/2}$，而 $W_a$ 对应 $T_a$。$P_K\to I$ 强收敛，且 $T_a^{1/2}$ 属于 Schatten 类 $S_4$。有限秩逼近及 Schatten Hölder 给前一算子在 $S_2$ 中趋于 $T_a$，所以 $X_K\to W_a$ 于 $L^2$。这给 (1)。若 $\lambda_j\ge0$ 是 $T_a$ 的特征值，$W_a$ 与 $\sum_j\lambda_j(\xi_j^2-1)$ 同律，其中 $\xi_j$ 独立标准高斯。因而 $-W_a$ 的方差是 $2\sum_j\lambda_j^2>0$，其分布的第三累积量是 $-8\sum_j\lambda_j^3<0$。对原格带功率仅使用了到二阶的矩传递。

为处理每个格尺度的匹配高斯，在 $L^2(\mathbb R^3)$ 上把 $R^{-1}$ 格盒的常值函数视为离散空间，取正交基 $R^{3/2}{\bf1}_{x/R+[0,1/R)^3}$。$x,y$ 两格盒上的核取

$$
                T_{a,R}(u,v)=a_x a_y\,G(x-y)/q(R).
$$

离对角紧集上的二点一致收敛及 (4) 所用平方可积 Potter 包络给 $T_{a,R}\to T_a$ 于 $S_2$。在该格盒子空间令 $P_{R,L}$ 为格点 Fourier 乘子 $m(p/L)$，在正交补上取零；格点 $p$ 以宏观单位计。固定 $K$，$P_{R,K}\to P_K$ 强收敛，而 $P_{R,L_R}\to I$ 强收敛。前者在光滑紧支撑函数的格盒平均上由固定尺度卷积的 Riemann 和得到。后者的格上核是 $k_{r_R}$，其总和为一、绝对行和有界而宏观宽 $r_R/R\to0$，故为强逼近恒等算子。两列算子范数至多一，光滑函数稠密即可传到全部 $L^2$。

写 $P=P_{R,L_R}-P_{R,K}$。高斯二次形式方差精确为 $2\operatorname{Tr}(PT_{a,R}PT_{a,R})$。以上强收敛与 $S_2$ 收敛给固定 $K$ 的方差极限为 $2\operatorname{Tr}((I-P_K)T_a(I-P_K)T_a)$。它至多为 $2\|(I-P_K)T_a\|_{S_2}^2$。固定 $y$，$a(x)/|x-y|$ 对 $x$ 的 Fourier 变换由 $C (|\widehat a|*|\cdot|^{-2})(p)\le C_a(1+|p|)^{-2}$ 上盖，常数与 $y$ 无关。将其平方在 $|p|>K$ 积分并乘 $a(y)^2$ 积掉 $y$，得到 $C_a/K$，即 (2)。

最后两种格点场的二点完全相同。故真实带功率方差减去其匹配高斯方差，逐 $R,K$ 等于 (3) 左侧的累积量积分。先令 $R\to\infty$ 后真实方差为 $2\|T_a^{1/2}P_KT_a^{1/2}\|_{S_2}^2$，再用 (2) 及 $K\to\infty$ 得 (3)。因带功率的实位置矩阵半正定，也可在有限格支撑上取中心实高斯源系数 $h$，使 $E_h(\sum_x h_x\sigma_x)^2$ 等于该带功率。高斯系数的三种配对给 $E_h\kappa_4(\sum_x h_x\sigma_x)=3$ 倍 (3) 的有限格分子。因此对每个充分大的固定 $K$ 与充分大的 $R$，有一枚真实、有符号的线性磁化形状具有严格正的四阶累积量。该形状可依尺度改变，其自有方差规范尚无常数级缺口。

在两侧常数倍 Coulomb 界且正振幅的分支，固定 $0<\alpha<1$ 并取 $r_R=\lfloor R^\alpha\rfloor$。在证明 (4) 时，远区的 $\limsup$ 受 $C[1+\log(1/\alpha)]^{-1/2}$ 倍的完整 Wick 预算上盖，预算的全窗上界与 $\epsilon$ 无关。因此 $\limsup_R\|\overline{Q_R(L_R)}\|_2\le C_a[1+\log(1/\alpha)]^{-1/4}$。先取充分大的固定 $K$，再取充分小的固定正 $\alpha$，相同中间动量窗的真实方差及正四阶迹仍各有常数下界。[Coulomb 的真实径向速率](native-ray-recurrence.md)

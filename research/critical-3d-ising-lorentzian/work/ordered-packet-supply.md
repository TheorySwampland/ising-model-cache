# 同一批临界尺度上的高能奇态与低能偶波包

固定紧能窗的下行跃迁需要一个能被磁化场产生的较高奇态，以及一个能被偶源读出的较低非真空态。这里在**同一批原 SQ 尺度**上同时给这两种波包范数以常数下界。试探态由局域源生成，不指定一个有限环面的动量本征态。余下的量是两包之间一次原自旋插入的矩阵元。

## 归一化及内尺度比较

以 $R$ 表示 SQ 整数半径，$h_R=G(n_R e_1)$，$n_R\asymp16R$。这些尺度上 $\chi_R\asymp R^3 h_R$；在 $|z|_\infty\le n_R$ 有 $G(z)\le C h_R(R/(1+|z|_\infty))^{3/2}$，在 $|z|_1\le n_R$ 有 $G(z)\ge h_R$。由正 bump 内盒及上述可积上包络，题面方差满足 $b_R^2 R^6h_R\asymp1$；支撑中若有超过 $n_R$ 的位移，可用轴向单调性给 $G\le h_R$。[原尺度与二点输入 WC4](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [归一化和外尺度估计](transverse-momentum.md)

设 $0<\lambda<1$ 固定，$R$ 充分大。滑动红外界从大半径向小半径使用给 $\chi_{\lfloor\lambda R\rfloor}\ge c\lambda^2 R^3h_R$。另一方面，SQ 上包络给 $\chi_{\lfloor uR\rfloor}\le C u^{3/2}R^3h_R$（$uR\ge1$）。取 $u=c_0\lambda^{4/3}$，其中 $c_0$ 足够小，得到外壳 $uR<|z|_\infty\le\lambda R$ 至少承载 $c\lambda^2 R^3h_R$。壳上有 $O(\lambda^3 R^3)$ 个点，且 MMS 把每一点的 $G(z)$ 上界为 $G(\lfloor uR\rfloor e_1)$。再向内用 MMS 下比较，得到

$$
G(z)\ge c\,h_R/\lambda \qquad
(|z|_1\le \lfloor c_0\lambda^{4/3}R\rfloor).
\tag{1}
$$

这是固定相对半径的内增长，不假定两点函数有纯幂律。各比例先选定再取 $R\to\infty$；不把依赖 $R$ 的细胞当作固定宏观源。

## 从相隔两个空间块得到低能偶包

取质量一的固定非负光滑形状 $a$，支撑在半径 $1/8$ 的横向球内。写 $X=b_RR\sum_x a(x/R)Z_x$，$X'$ 是其平移 $d_R$ 后的切片算符，取 $d_R=D_0 R e_1$，$D_0$ 为稍后选定的固定正整数。定义

$$
Y_R=(X X'-\omega(XX'))\Omega,\qquad
M_R(t)=\langle Y_R,e^{-tRH}Y_R\rangle .
$$

由平面上的 SQ 可和上包络，$\omega(X^2)\le C$，由 Lebowitz 或 GHS，$\|Y_R\|^2\le C$。在 $t=1$，GKS 将两个竖直配对的协方差下界为零，故

$$
M_R(1)\ge \langle X\Omega,T^R X\Omega\rangle^2-\omega(XX')^2
\ge c_1-C/D_0^2.
$$

这里竖直源腿均在 SQ 下界裕量内，远处的**同层**交叉腿用滑动红外给 $\omega(XX')\le C/D_0$。先选定 $D_0$ 使 $M_R(1)\ge c_*>0$。对固定整数 $T_*\ge2$，Lebowitz 给 $M_R(T_*)\le C/T_*^2$：两个交叉 Wick 乘积都跨越时间 $T_*R$，每条源腿至多 $C/T_*$。这些上界不随 $D_0,R$ 增长。

令 $\mu_Y$ 为 $Y_R$ 的 $RH$ 谱测度。选择固定大 $T_*$ 和 $\alpha=1/T_*$，其 $[0,\alpha]$ 质量至多 $e\,C/T_*^2<c_*/4$；选择固定大 $B$，能量 $>B$ 对 $M_R(1)$ 的贡献至多 $e^{-B}\|Y_R\|^2<c_*/4$。由此

$$
\mu_Y([\alpha,B])\ge c_*/2 .
\tag{2}
$$

选固定光滑 $0\le p\le1$，在 $[\alpha,B]$ 为一，支撑于 $(\alpha/2,2B)$。低能偶包 $p(RH)Y_R$ 的范数上下均有与尺度无关的正常数。

## 使入射自旋的能带高于整个偶窗

固定 $J>3B$。取 $t_0=1/\lceil 1+J\rceil$，所以 $J t_0\le1$。在 $X'$ 的中心置一枚更窄的质量一非负光滑形状 $b$，记其原归一化切片算符为 $X_b$，$C_b(t)=\langle X_b\Omega,e^{-tRH}X_b\Omega\rangle$。以下估计物理上只需整数时间：在每个正 $t$ 用 $\lfloor tR\rfloor,\lceil tR\rceil$ 的欧氏值由谱单调性夹住即可。对 $0<t\le1$ 固定，SQ 上包络给 $C_b(t)\le C t^{-3/2}$，常数由 $b$ 的正性和离散总质量控制，与先选定的窄宽无关。

取充分小的固定 $\lambda$，使 $c/\lambda>4e C t_0^{-3/2}$。令 $t_1=c_0\lambda^{4/3}/4<t_0$；选 $b$ 的支撑直径小到 $t_1 R$ 的竖直腿及所有横向位移都在 (1) 的 $\ell^1$ 裕量内。于是 $C_b(t_1)\ge c/\lambda$。中间谱中 $[0,J]$ 对 $C_b(t_1)$ 的贡献至多 $e^{J(t_0-t_1)}C_b(t_0)\le C_b(t_1)/4$；大于 $K$ 的部分至多 $e^{-Kt_1/2} C_b(t_1/2)$。取充分大但固定的 $K$ 使后一项也小于 $C_b(t_1)/4$。若 $\mu_b$ 是 $X_b\Omega$ 的 $RH$ 谱测度，则

$$
\mu_b([J,K])\ge C_b(t_1)/2.
\tag{3}
$$

取在 $[J,K]$ 等于一、支撑在 $(2B,K+1)$ 且与 $\operatorname{supp}p$ 有正距离的光滑 $q$，可乘模一的实时间相位。其波包 $u_R=q(RH)X_b\Omega$ 范数有正下界，也有依固定 $b$ 的有限上界（平面 SQ 估计）。(2)、(3) 在同一原态及同一尺度列成立，没有求两个独立好尺度集的交。

## 对下行矩阵元的实际检验

以 $p(RH)Y_R/\|p(RH)Y_R\|$ 为偶试探态，让第二次插入 $X_a=X$ 位于较远的块。若 $|\langle p(RH)Y_R,X_a u_R\rangle|$ 沿子列有常数下界，便可在 $X_a$ 后加一个支撑低于 $\operatorname{supp}q$、在 $\operatorname{supp}p$ 上为一的光滑窗，再使用[原场能带传递](energy-transfer-bridge.md)。这时归一化试探态不会因分母趋零而制造伪信号。

**失败检验。** 将两点函数逐尺度保持完全相同，改在其 Gaussian Fock 参考中重做 (2)、(3)，两项下界仍然成立：奇包只用二点函数，偶包的下界也被正的 Wick 配对满足。然而刚才的跃迁矩阵元严格为零，因为 $X_a$ 作用于一粒子只能产生真空或能量更高的二粒子。这排除了仅用两包范数或正二点传输来证明转换率的做法。尚缺原临界模型里这两包间一次自旋插入的非消失强度，或另一条能区分原态与匹配高斯态的下界。

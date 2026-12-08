# 有限信息预算下的整面读数

沿[半空间条件律](halfspace-readout.md)的一列单质量原宽，固定一枚可带号的正侧体窗 $X_R$，其镜窗为 $Y_R$，原中心面信息为 $\mathcal P_R$。取独立标准高斯 $N$，令 $Z_R=X_R+\eta N$，其中读数噪声 $\eta>0$ 固定。用自然对数计信息量。一次随机面读数 $S$ 可用整张格点平面和独立随机数生成。给定平面，它与正侧磁窗和读数噪声独立。定义
\[
 \mathcal J_R(b)=\sup_{I(S;\mathcal P_R)\le b} I(S;Z_R),\qquad 0\le b\le\infty .
\]
令 $C_R=E[X_RY_R]$，$D_R=E X_R^2-C_R$，并记极限为 $C,D$。对所有预算有一致收敛
\[
 \sup_{0\le b\le\infty}
 \left|\mathcal J_R(b)-
 \frac12\log\frac{D_R+\eta^2+C_R}{D_R+\eta^2+C_R e^{-2b}}\right|\ \longrightarrow\ 0 .       \tag{1}
\]
有限预算的上界允许每个宽度选择不同的微观编码和任意输出空间（标准 Borel）。$b=\infty$ 对应完整面信息 $I(\mathcal P_R;Z_R)$。在[无接触单质量面迹](shell-readout.md)的宽列上，达到给定 $0<b<\infty$ 的极限值仅需一枚光滑紧支的真实面磁窗加独立高斯噪声，取面源逼近的迭代极限即可。

高斯对的标量信息瓶颈曲线已有显式公式。这里的尺度极限要额外控制依赖宽度且可使用任意微观平面自旋的编码。[Asoodeh–Calmon，推论 1](https://doi.org/10.3390/e22111325)

## 原格有限宽的误差

这一极限来自对任意原宽可用的界。以下在单宽省去下标 $R$，记 $M=E[X\mid\mathcal P]$，$C=EM^2=E[XY]$，$D=EX^2-C$，并置
\[
 a^2=E W_2^2(\mathcal L(X\mid\mathcal P),N(M,D)),\qquad
 q=W_2(\mathcal L(M),N(0,C)).
\]
每个原宽均有
\[
 \sup_{0\le b\le\infty}
 \left|\mathcal J_R(b)-\tfrac12\log\frac{D+\eta^2+C}{D+\eta^2+C e^{-2b}}\right|
 \le \frac{2(a+q)}\eta .                                             \tag{2}
\]
即使 $X$ 的条件分布有原子，该界仍成立。

先证高斯卷积后的微分熵引理。若 $(U,V)$ 有二阶矩且 $N$ 为独立标准高斯，则
\[
 |h(U+\eta N)-h(V+\eta N)|\le \|U-V\|_2/\eta .
\]
令 $T_t=(1-t)U+tV$，$p_t$ 为 $T_t+\eta N$ 的密度，$v_t(z)=E[V-U\mid T_t+\eta N=z]$。高斯卷积求导给 $\partial_t p_t=-\partial_z(p_t v_t)$。当 $U,V$ 有界，分部积分并以 Cauchy–Schwarz 估计熵导数，得 $|(d/dt)h(p_t)|\le\|V-U\|_2\|\partial_z\log p_t\|_{L^2(p_t)}$。后一个分数函数等于 $-E[N\mid T_t+\eta N=z]/\eta$，其范数至多 $1/\eta$。一般二阶矩的情形用截断推广：加噪后密度一致有界且趋于原加噪密度于 $L^1$；在紧区间上用 $x\log x$ 的一致连续性，区间外由 $p\log(1/p)\le (1+z^2)p+e^{-1}e^{-(1+z^2)}$ 和截断后输出的平方一致可积性控制熵尾。对给定 $S$ 的条件律应用该引理，再用 Jensen，也得同一上界控制条件微分熵差。

将 $M$ 与精确 $G\sim N(0,C)$ 按最优输运耦合。给定平面后，另以一维分位耦合抽取 $X,M+\xi$，使 $\xi\sim N(0,D)$ 的条件边际固定。这一对的抽样与 $G$ 以及编码所用的随机数在给定平面后独立。设 $Z'=G+\xi+\eta N$。因 $\|X-G-\xi\|_2\le a+q$，上段分别用于条件和边际熵给
\[
       |I(S;Z)-I(S;Z')|\le 2(a+q)/\eta .                         \tag{3}
\]
这里 $S$ 可用与 $G$ 共享的编码随机数，条件在 $\mathcal P$ 后仍须与 $X,\xi,N$ 独立。若 $S$ 是任意预先指定的编码，则可令 $G$ 使用新的独立随机数。这时 $I(G;S)\le I(\mathcal P;S)\le b$，而 $G$ 是精确高斯，余噪声 $\xi+\eta N$ 独立于 $(S,G)$。

设 $B=D+\eta^2>0$。当 $C>0,b<\infty$，对每个编码结果使用一维熵功率不等式，再对凸函数 $u\mapsto\log(e^u+2\pi eB)$ 用 Jensen，得
\[
 e^{2h(Z'\mid S)}\ge e^{2h(G\mid S)}+2\pi eB\ge 2\pi e(Ce^{-2b}+B).
\]
$Z'\sim N(0,C+B)$，故该参考互信息至多为式 (1) 的对数式。$b=\infty$ 时用 $h(Z'\mid S)\ge h(N(0,B))$，$C=0$ 时 $Z'$ 与任一编码独立。式 (3) 因而给任意预算的原格上界。

反向，固定 $C>0$ 和 $0<b<\infty$，面仪器先从 $M$ 按同一最优耦合抽出 $G$，再输出 $S=G+\tau N'$，$\tau^2=C/(e^{2b}-1)$，其中 $N'$ 为新的独立标准高斯。数据处理给 $I(S;\mathcal P)\le I(S;G)=b$，而 $(S,Z')$ 为联合高斯，其互信息正好等于对数式。故 (3) 也给同一误差的原格下界。零预算时用常数输出，无限预算由预算单调性，$C=0$ 时下界直接成立。由此证得每个原宽上的双侧估计。

在单质量宽列上，[原条件涨落](halfspace-readout.md)使 $a\to0$，此处 $D_R$ 可作为每个宽度的参考条件方差。条件均值趋于高斯且其二阶矩 $EM_R^2=C_R$ 也收敛，所以 $q\to0$。这就给出全预算一致的 (1)。

## 可实现的单面磁窗

若还有真实面迹收敛，令 $\omega(k)=\sqrt{|k|^2+m^2}$，取
\[
 \widehat h(k)=\int_0^\infty e^{-s\omega(k)}\widehat f(k,s)\,ds .
\]
连续面迹配对 $H=T(h)$ 满足 $E H^2=E[XH]=C$。以光滑紧支测试 $h_a$ 逼近 $h$，使 $H^a=T(h_a)\to H$ 于 $L^2$。取对应的原面窗 $H_R^a$，系数为 $R h_a(x'/R)/(R^3F(R^{-2}))^{1/2}$，以 $\operatorname{Var} H_R^a/(e^{2b}-1)$ 为独立加噪的方差。这个实际仪器在每个宽上都满足预算。先固定足够大的 $a$，原面体在 $W_2$ 的联合收敛给相应高斯互信息：正的独立双重加噪后，耦合给联合密度的 $L^1$ 收敛，二维熵的紧区间与尾部估计同上，后令 $a\to\infty$ 得到式 (1) 的值。

在 $p_*=3/2$ 且[同宽逆对数结论](shell-readout.md)失败的分支，用原轴二点的 $d\log B$ 抽宽时，式 (1) 左端依抽样概率、亦在加权平均下趋零。这只需在失败分支的单质量支撑中选出坏的确定宽列，即与式 (1) 矛盾。输出方差的一致界和 $I(\mathcal P_R;Z_R)\le\tfrac12\log(1+E X_R^2/\eta^2)$ 给一致可积性。因而有限预算曲线与式 (1) 保持正平均差，也是同宽逆对数结论的原格充分判据。

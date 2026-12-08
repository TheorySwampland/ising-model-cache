# 原轴向抽宽下的质量分配与分数高斯场判据

取入口的 $p_*=3/2$ 和已预定的足够大镜像噪声 $\eta$。本篇检验仍未排除的 $G_\eta(R)\to0$ 分支。由全宽镜像比较，此时 $d_R=3-E X_R^4\to0$，所有真实场切线均高斯。沿用[平方泡抽宽的谱与单档增益](bubble-clock-spectrum.md)及[原轴向抽宽](shell-readout.md)，令
\[
 B(R)=1+\int_1^R r^2q(\lfloor r\rfloor)^2dr,\qquad
 dP_L(R)=\frac{d\log B(R)}{\log B(L)}\quad(1\le R\le L),\qquad
 Z_a(R)=a\frac{q(\lfloor aR\rfloor)}{q(\lfloor R\rfloor)}\quad(a>0).
\]
以 $E_L$ 记 $P_L$ 下的期望。对任一实宽抽样的场律切线分布 $\mu$，从其抽中的场律 $z$ 的轴向谱 $\pi_z(dm)=e^{-m}\rho_z(dm)/\int e^{-m}\rho_z(dm)$ 独立抽 $M_1,M_2$。设 $S=M_1+M_2$、$U=M_1/S$，则
\[
 S\sim\operatorname{Exp}(1),\qquad S\ \text{与 }U\text{ 独立},\qquad
 \Pr(0<U<1)=1,\qquad U\overset d=1-U.                              \tag{1}
\]
记 $\Pi$ 为 $U$ 的分布。令 $V=\operatorname{Var}U$。其两个端点满足
\[
 0<V\le1/8,\qquad
 E_\mu\operatorname{Var}_{\pi_z}M=4V,\qquad
 \operatorname{Var}_\mu(E_{\pi_z}M)=1/4-2V.                          \tag{2}
\]
$V=1/8$ 当且仅当 $\mu$ 几乎处处为同一个按参考窗规范的高斯场，其傅里叶协方差为 $C|k|^{-3/2}$。此时 $U$ 有反正弦律 $du/[\pi\sqrt{u(1-u)}]$。当 $V$ 靠近这个端点，轴向二点在所有固定倍距上满足下文 (6) 的均方误差界。

## 利用同一原宽下的两个磁比值

写 $y=\log R$、$H(y)=B(e^y)$、$b(y)=H'(y)/H(y)$（几乎处处）。本分支 $b\to0$，且 $b$ 有界。则对每个固定 $c>0$，令 $h=\log c$，有
\[
  b(y+h)/b(y)=c Z_c(R)^2 H(y)/H(y+h),\qquad H(y+h)/H(y)\to1.
\]
后一极限在晚半轴上一致，来自 $\log H$ 的导数趋零。将 $b(y+h)$ 的积分和 $b(y)$ 的积分平移相减时，两个端段均为 $O_h(1)$，除以 $\log B(L)\to\infty$ 后消失。若沿某截止列实宽场律和联合谱记录趋于 $\mu$，便有
\[
 \int \Phi(z)d\mu(z)=\int c Z_c(z)^2\Phi(T_c z)d\mu(z),             \tag{3}
\]
其中 $T_c$ 是伸缩 $c$ 后重新参考归一的场律，$Z_a(z)=\int e^{-(a-1)m}\pi_z(dm)$。先对有界连续 $\Phi$ 应用上述移位，分离点的轴向原核收敛、固定倍的轴比有界及紧性给 (3)，再由测度相等延伸到 Borel 集。谱定义和倍宽重取规范给 $Z_s(T_c z)=Z_{sc}(z)/Z_c(z)$。这里允许 $c<1$，初始端有限区间只产生消失的权。

记 $K(a,b)=E_\mu[Z_a Z_b]$。取 $\Phi=Z_a Z_b$，(3) 给 $K(ca,cb)=K(a,b)/c$。因而在原格上，每一对固定 $a,b>0$ 都须满足
\[
 E_L[Z_a Z_b]-b^{-1}E_L Z_{a/b}\ \longrightarrow0.                 \tag{4}
\]
这是关于 $q$ 的检验。若某一对比例及某列截止违反 (4)，原模型便有 $G_\eta(R)$ 保持正常数的子列。

为识别全部 $K$，令 $P$ 是上述 $M_1,M_2$ 的联合律，将它乘 $e^{m_1+m_2}$ 得局部有限测度 $\Xi$。$K(a,b)$ 正是 $\Xi$ 在正象限的二元 Laplace 变换。齐次式及 Laplace 变换唯一性给 $\Xi(cE)=c\Xi(E)$。例如先乘 $e^{-(m_1+m_2)}$ 化为有限测度再用唯一性即可。轴向抽宽谱在零点没有原子，因而两枚质量都严格为正。在 $s=m_1+m_2,\ u=m_1/s$ 坐标中，伸缩只改变 $s$。对每个角向 Borel 集 $D$ 都有 $\Xi\{s\le l,u\in D\}=l\,\Xi\{s\le1,u\in D\}$。还原 $P$ 得 $e^{-s}ds\,\Pi(du)$，对称性来自两次条件抽样，证明 (1)。特别有
\[
                    K(a,b)=\int_0^1\frac{\Pi(du)}{a u+b(1-u)}.       \tag{5}
\]
$K(a,1)$ 在任何含一的开区间上的值确定 $\Pi$；在 $a=1$ 的各阶导数给出紧区间测度的矩。因此全部混合二阶矩都可由一维轴向比的加权均值恢复。

## 一个标量端点的刚性

记 $m_z=E_{\pi_z}M$。由 (1) 及 $E S^2=2$ 有 $E_\mu m_z=1/2$、$E_\mu m_z^2=E M_1M_2=1/2-2V$，而 $E M_1^2=1/2+2V$。这给 (2)；正号来自[原抽宽的无原子与零质量累积](bubble-clock-spectrum.md)，它使几乎每个 $\pi_z$ 非退化。这里不要求 $\rho_z$ 在正质量点处无原子。

令 $Y_h=e^{h/2}Z_{e^h}$。式 (5) 或 (3) 给 $\|Y_h\|_{L^2(\mu)}=1$ 及 $\|Y_{s+h}-Y_s\|_2=\|Y_h-1\|_2$。在 $h=0$ 的 $L^2$ 导数是 $1/2-m_z$：上述轴向 Laplace 变换可逐点求导；因 $M_1\le S$ 且 $S$ 为率一指数律，用条件 Jensen 及 $E[S^k e^{\epsilon S}]<\infty$（$\epsilon<1$）即可对小 $|h|$ 的一次差商和二阶余项作 $L^2$ 控制。将 $h$ 平分成 $k$ 段，用三角不等式再令 $k\to\infty$，得到
\[
 \boxed{\quad E_\mu |\sqrt a\, Z_a-1|^2
       =2(1-\sqrt a\,E_\mu Z_a)
       \le (\log a)^2(1/4-2V)\quad} .                               \tag{6}
\]
若 $V=1/8$，对一切有理 $a>0$ 同时有 $Z_a=a^{-1/2}$，连续性给所有正 $a$。三维径向轴核除去共同振幅因此就是 $r^{-3/2}$；[全宽平面删键定理](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)排除体接触项。各切线已高斯，故这给出唯一的参考方差一分数高斯场。反之该场的 $Z_a=a^{-1/2}$ 给 $\pi_z(dm)=e^{-m}dm/\sqrt{\pi m}$，两枚独立 Gamma$(1/2,1)$ 质量的比例为 Beta$(1/2,1/2)$，其方差恰为 $1/8$。这给出等价性。

相同端点也能用两只固定比值检测。令 $H_\mu=\{h:\ \|Y_h-1\|_2=0\}$。连续性和上述平移不变的均方距离使 $H_\mu$ 成为闭加法子群。任一 $h\in H_\mu$ 有 $Y_{s+h}=Y_s$ 几乎处处，先对可数稠密的 $s$ 同取事件，再用逐点连续性延伸。因此仅一处 $\sqrt a E_\mu Z_a=1$ 就强制各轴协方差满足该倍率的离散伸缩律。若同一列截止在两处 $a_1,a_2>1$ 都达到上端点且 $\log a_1/\log a_2\notin\mathbb Q$，每个该列的抽宽子极限都满足 $H_\mu=\mathbb R$，从而全部收敛到上述同一分数高斯场的点质量。这项识别限于原轴向权分布；它仍容许其他权重稀薄的实际宽有不同极限。

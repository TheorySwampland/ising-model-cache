# 全尺度的原磁二点与一个格上从属 Markov 参照

设 $G$ 为精确临界三维最近邻 Ising 无限自由态二点，$\widehat{\mathcal L}(k)=2\sum_{j=1}^3(1-\cos k_j)$。用原零横动量磁转移的同一正 Stieltjes 测度 $\nu_0$ 定义
$$
    F(v)=\int_{[0,\infty)}\frac{\nu_0(d\tau)}{v+\tau},\qquad
    C=F(\mathcal L),\qquad
    K(x)=\int\frac{e^{-\sqrt\tau |x|}}{4\pi |x|}\,\nu_0(d\tau).
$$
$C$ 是连续时间简单随机游走按完全 Bernstein 函数 $1/F$ 从属后所得的格上 Green 核；$\nu_0$ 有限、非零。$K$ 是对应连续从属 Brown 参照的核。这里的 $G$、$C$、$K$ 共享原模型的同一质量测度，$x$ 为格点时可直接比较。对每个 $\epsilon>0$ 均有
$$
 |G(x)-C(x)|+|G(x)-K(x)|\le C_\epsilon (1+|x|)^{-2+\epsilon}
                           \quad(|x|\ge1).                         \tag{1}
$$
在 $p_*>1$ 时存在 $b>0$ 使 (1) 的右侧为 $O(G(x)|x|^{-b})$，一致于全部方向及大格距。若 $W$ 是半径 $L$ 的任一格球或其子集，差核在该处的绝对行和至多 $C_\epsilon L^{1+\epsilon}=O(\chi_L L^{-b})$。这些界含一个确定的幂误差，选择尺度以后无需等待其二点切向的收敛速率。结论使用本单元已有的[原磁转移全角 Fourier 比较 (1)](spectral-binder-sum.md#原格的定量角向比较)和[真实格点位置版四次分部](near-pair-magnetic-shell.md#单点与小球停止分布的磁误差)，推广分部次数。

## 各固定阶的穿孔区积分

在 $0<|k|\le c$，原比较给 $|\widehat G(k)-F(|k|^2)|\le C/|k|$。$\widehat{\mathcal L}(k)=|k|^2+O(|k|^4)$，且 $\nu_0$ 总质量有限，故 $|F(\widehat{\mathcal L}(k))-F(|k|^2)|\le C$。对每个已固定整数 $m\ge2$，三项在 $|k|\asymp h$ 的 $m$ 阶导数均受 $C_m h^{-2-m}$ 上盖。两种参照直接在积分核中微分；下面补充原 $\widehat G$ 的阶数。

在位置尺度 $L$ 的光滑二进壳选择有限个角片，使某个坐标或面对角格方向 $v$ 同时满足 $|v\cdot x|\ge c L$ 与 $|e^{iv\cdot k}-1|\ge c|k|$。可以先固定 $k$ 再给 Fourier 导数的已乘单项式求和，毋须微分角片参数。在每张片上原正转移使任意预先固定 $j$ 都有 $|\Delta_v^jG(x)|\le C_j L^{-1-j}$。给核乘 $m$ 次坐标单项式后，对整张光滑角片作 $j$ 次格分部，得到 $C_{m,j}L^{2+m}\min(1,(L|k|)^{-j})$。取 $j>m+2$ 并按壳求和即得所需导数界。穿孔 Brillouin 区的其它紧区一样可选主坐标或一根和、差方向，使大的空间投影与非零晶格相位同在；相位远离零时只需常数导数界。[真实反射正导数与允许法向的角片，式 (F5)–(F6) 的应用](rotation-spectral-reserve.md)

给定 $X=|x|\gg1$，取 $\alpha=m/(m+1)$。在 $|k|\le 2 X^{-\alpha}$，误差的绝对积分为 $O(X^{-2\alpha})$。在其外对差核逐二进动量壳分部 $m$ 次，每壳费用 $C_m X^{-m}h^{1-m}$，因壳质量 $O(h^3)$。从 $h\asymp X^{-\alpha}$ 起求和得 $C_m X^{-m+\alpha(m-1)}=C_m X^{-2m/(m+1)}$。比较格上 $C$ 时两密度在 Brillouin 区均周期；比较连续 $K$ 时先给其密度加低频光滑截断，恢复其余频域所付的 $m$ 阶导数可积，费用 $O_m(X^{-m})$。高频部分允许先作常规光滑正则化再去除。取 $m$ 足够大得到 (1)。

固定 $1<p'<p_*$，则 $q(t)\le C(1+t)^{-p'}$。原 Duminil-Copin–Panis 预算 $q(t)\,t\sum_{j\le t}(1+j)q(j)\ge c$ 给 $q(t)\ge c(1+t)^{-3+p'}$。MMS 与固定倍率更换将同一下盖给所有 $G(x)$，并给 $\chi_L\ge c L^{p'}$。在 (1) 取 $0<\epsilon<p'-1$，即可取 $b=p'-1-\epsilon$。[临界折叠点态预算](marginal-shell-scale.md#单尺度原格预算)

一个推论是全尺度的相对平移估计。$\mathscr L(r)=4\pi rK(re_1)$ 是非增正 Laplace 变换，且 $\mathscr L(r)\ge c r^{-2+p'}$。对数凸性给 $|(\log\mathscr L)'(r)|\le (2/r)\log[\mathscr L(r/2)/\mathscr L(r)]\le C\log(2+r)/r$。比较 $x$ 与 $x+u$ 的两枚径向 $K$，再用 (1)，在 $|u|\log(2+|x|)\le c |x|$ 时得到
$$
   \left|\frac{G(x+u)}{G(x)}-1\right|
   \le C\left[\frac{|u|\log(2+|x|)}{|x|}+|x|^{-b}\right] .         \tag{2}
$$
同样 $q(t)/q(s)\le C s/t$ 于所有大 $t\ge s$。近壳上一次行和若由远小于壳半径的格距主导，(2) 仍可成立。

## 一枚局部钟的格 Gaussian 线性预测

给定 $p_*>1$、一枚半宽与 $\rho$ 可比的格立方体 $W$、其均匀概率 $f$，令 $V=\lambda\mathbf1_W$，$\lambda\ge0$。$G^\lambda=G-GV^{1/2}(I+V^{1/2}GV^{1/2})^{-1}V^{1/2}G$ 是取真实 Ising 二点的匹配格高斯场在线性白噪声观测下的剩余核。对任意确定远磁源 $d$，写 $h_d=\sup_{z\in W}|G(z,d)|$。若 $\lambda C_\epsilon\rho^{1+\epsilon}\le c$，$c>0$ 为足够小的绝对常数，则有
$$
                  |G^\lambda(f,d)|\le
                     \frac{C h_d}{1+\lambda\chi_\rho}.              \tag{3}
$$
这项估计不要求真实格磁二点 $G^{-1}$ 本身有非正非对角项，也适用于已给定的带号远源和任意方向。它是确定格尺度的线性参照上盖；普通双真空清除与该参照之间尚有随机误差。

写 $C_W,G_W$ 为在 $W$ 的矩阵，$v(z)=G^\lambda(z,d)$、$v_0(z)=G(z,d)$；则 $(I+\lambda G_W)v=v_0$。由从属格随机游走的正 Feynman–Kac 公式，$(I+\lambda C_W)^{-1}=I-\lambda C_W^{\lambda}$ 的绝对行和至多二，其中 $\lambda C_W^\lambda {\bf1}\le{\bf1}$ 是在钟中被杀的概率。由 (1) 与假设，$\|\lambda(G_W-C_W)\|_{\infty\to\infty}\le c$。Neumann 比较遂给 $\|v\|_\infty\le4h_d$。再令 $\tilde f=(I+\lambda C_W)^{-1}f$。因为 $f$ 在整个钟盒取常数，$0\le\tilde f\le f$；这是剩余的未被钟杀概率乘该常数。对 $z\in W$ 有 $(C_W f)(z)\ge c\chi_\rho/|W|$，由 $(G_W f)(z)\ge c'\chi_\rho/|W|$ 和行和误差 $o(\chi_\rho)$ 得到，角点仍可使用立方体向内的一个正交象限。于是
$$
 1={\bf1}^{\mathsf T}(I+\lambda C_W)\tilde f
   \ge (1+c\lambda\chi_\rho)\|\tilde f\|_1.
$$
应用 $\tilde f$ 于 $(I+\lambda C_W)v=v_0-\lambda(G_W-C_W)v$，得到 (3)。

在根盒逆质量所需的范围 $t\lesssim(\chi_\rho/\rho)\log(2+s)$ 内，预定任意小的 $\epsilon>0$，改以稍软的 $\lambda=t\,\rho^{-2\epsilon}/\chi_\rho$ 检查，就能在全部充分大 $\rho$ 适用 (3)，只要 $s\le\rho^{O(1)}$。普通真实钟减弱后磁腿存活率只会上升，故对其上盖至多付一段可预定的小幂；仍需控制真实磁腿与线性参照的差。[两端强钟的真实测量](two-gate-volume.md) · [小强度的随机清除预解](annular-screening-binder.md#有一枚任意远磁端时的局部预解)

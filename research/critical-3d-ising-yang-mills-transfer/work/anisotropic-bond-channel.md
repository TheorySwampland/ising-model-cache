# 两个方向的近邻键能之差

取三维最近邻、单位耦合、零场无限自由态，$G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta$，$q_\beta(r)=G_\beta(\lfloor r\rfloor e_1)$。写

$$
 E_i^+(x)=\sigma_x\sigma_{x+e_i},\qquad
 E_i(x)=\tfrac12[E_i^+(x)+E_i^+(x-e_i)],\qquad
 A=E_1^+-E_2^+,\quad D_{ij}=E_i-E_j,\quad S=\tfrac13\sum_i E_i .
$$

记 $C_{UV}(z)=\operatorname{Cov}_\beta(U(0),V(z))$，$C_U=C_{UU}$。在精确临界 $\beta_c$ 的平方边际 $q_c(r)=r^{-3/2+o(1)}$，两枚从同一站出发的正向键给

$$
          C_A(ne_3)=n^{-5+o(1)},\qquad
          \mu_A([0,t])=t^{5+o(1)} .                                  \tag{1}
$$

$\mu_A$ 是 $e_3$ 方向同一单层局部量的正转移谱，以能量为变量。单个横键自身的对应两个指数均为三。扣去每个方向的半格位置差后，无迹量 $D_{ij}$ 有覆盖**全部空间方向**的上盖。以下常数 $c_0>0$ 可统一选小，$r=|z|_\infty\ge 4$。

$$
 |C_{D_{ij},D_{kl}}(z)|\le C r^{-2}q_\beta(c_0r)^2,qquad
 |C_{S,D_{ij}}(z)|\le C r^{-1}q_\beta(c_0r)^2 .                     \tag{2}
$$

在正对数包络 $q_c(r)\asymp r^{-3/2}g_r^a$、$g_r=\log(2+r)$、$a>0$ 下，设 $d_n$ 为标量热键下盖所用的同一宽窗原四阶。则

$$
 c_a n^{-5}g_n^{-(29a+20)/3}d_n^{-5/6}
        \le C_A(ne_3)\le C_a n^{-5}g_n^{2a}.                         \tag{3}
$$

因此只用这两枚真实有号键做实验，一列 $C_A(ne_3)\le C n^{-5}g_n^{-(29a+20)/3}$ 就足以推出同一列 $d_n\ge c>0$。上述指数五的下盖使用了 $A$ 中的奇反射分量。中心无迹量的结论是 (2)。[单键能量的临界下盖、温段和原四阶 (10)–(13)](critical-energy-correlation.md#让近端由它自己的热响应付费)

## 在面对角镜面同时折叠两个磁因子

令 $\theta$ 交换 $x_1,x_2$，$\Pi=\{x_1=x_2\}$，$H=\{x_1>x_2\}$。在对称自由盒先取 $U=\{x\in H:\sigma_x=\sigma_{\theta x}\}$。给定 $U$ 后，每个镜面对有一个自由符号。$U$ 中及 $\Pi$ 上的符号形成第一份 Ising，$H\setminus U$ 中的符号形成独立的第二份 Ising。半侧内部两端同型的键强为 $2\beta$，异型键权消去；镜面与 $U$ 的邻键强为 $2\beta$，镜面内原键强为 $\beta$。因此 $U$ 的权正比于 $Z_+(U\cup\Pi)Z_-(H\setminus U)$，其中下标区分上述两个确定的宿主。

这份格站集合的概率具有 FKG 正关联。确实铁磁诱导子图的配分 $Z(W)$ 关于顶点集对数超模。可把所有边置于同一宿主，在两个删边集合上对 $\log Z$ 用 GKS 的增键导数，再加入并集顶点新生的其余正边。若用未归一自旋和，$2^{|W|}$ 是模因子。取余集及相乘仍保持对数超模。对 $p,q\in\Pi$，第一系的 $G_+(p,q)$ 随 $U$ 增大。对 $a,b\in H$，第二系的 $\mathbf1_{a,b\notin U}G_-(a,b)$ 随 $U$ 减小。置 $B_a=(\sigma_a-\sigma_{\theta a})/2$，得到原自旋中的定号比较

$$
 0\le \langle\sigma_p\sigma_q B_aB_b\rangle_\beta
       \le G_\beta(q-p)\langle B_aB_b\rangle_\beta .                 \tag{4}
$$

固定站后取自由耗尽即可。对 $z\in\Pi$，取 $p=0,q=z,a=e_1,b=z+e_1$，便有

$$
 0\le C_A(z)\le 2G_\beta(z)[G_\beta(z)-G_\beta(z+e_1-e_2)].        \tag{5}
$$

这里 $EA=0$ 由换轴对称性给出。$D_{12}(x)=\sigma_x(B_{x+e_1}-B_{x-e_2})$ 于 $x\in\Pi$，其相关的四项可对 (4) 逐项取上盖。每一磁差都在 $z$ 或 $z\pm(e_1+e_2)$ 的镜面站与其法向一步处求取。

## 法向磁差及无迹量的全空间上盖

写 $\delta_v=\tau_v+\tau_{-v}-2$。对坐标或面对角原始法向 $v$，当 $|v\cdot x|\ge c|x|_\infty$ 时有

$$
               |\delta_vG_\beta(x)|\le C_c |x|_\infty^{-2}
                                     q_\beta(c'|x|_\infty).           \tag{6}
$$

沿该法向用两道格镜面取正转移矩，保留固定比例的间距给两端的反射自配对。它们各由 MMS 上盖于 $q_\beta(c'|x|_\infty)$。中间的二阶差给 $\sup_{0\le s\le1}s^{l-1}(1-s)^2\le C/l^2$，两槽 Cauchy–Schwarz 即得 (6)。面对角用两个相邻整数镜面的合成作一个法向格步。此证明同样适用于临界两侧的同一齐次温度。[两道反射和实际格差 (13) 后](../../critical-3d-ising-lorentzian/work/rotation-spectral-reserve.md#由有限层差逼近真正的剩余振幅) · [Aizenman–Duminil-Copin 的最近邻格镜面与正转移](https://arxiv.org/html/1912.07973v4#S5.SS3)

先取 $z=ne_3$，$w=e_1-e_2$。在 $e_3$ 正转移下，$G_\beta(ne_3+b)$ 对横向位移 $b$ 是正测度 $d\rho_n(k)$ 的 Fourier 变换。若 $b=0$ 或 $\pm(e_1+e_2)$，则 $z+b$ 在镜面上。镜面对称性将一步差化为中心差的一半，故

$$
 |G_\beta(z+b)-G_\beta(z+b+w)|
 \le \int [1-\cos(k_1-k_2)]d\rho_n(k)
 \le 4[G_\beta(z)-G_\beta(z+e_1)] .
$$

末项由精确格恒等式 $2\delta_{e_1}=\delta_{e_3+e_1}+\delta_{e_3-e_1}-2\delta_{e_3}-\delta_{e_3}\delta_{e_1}$ 上盖于 $C n^{-2}q_\beta(c'n)$。混合项只在 $z,z\pm e_1$ 用 (6) 的 $e_3$ 差。代 (5) 已得 (3) 的上盖。

要用 (4) 控制 $D_{12}$ 的斜向自配对，在 $v=e_1+e_2$ 上取 $z=nv$。此时 $z+b=(n+O(1))v$，而镜面法向仍为 $w=e_1-e_2$。恒等式 $2\delta_w=\delta_{2e_1}+\delta_{2e_2}-2\delta_v-\delta_v\delta_w$ 使每项由 (6) 支付；二格差是有界多个相邻一格二阶差的和。原格坐标翻转另给 $e_1-e_2$ 轴同一上盖。这样在 $e_3,e_1+e_2,e_1-e_2$ 三条轴上，$|C_{D_{12}}(nv)|\le C n^{-2}q_\beta(c'n)^2$。

对任意 $z$，这三个法向中至少一个与 $z$ 有 $c|z|_\infty$ 的投影。取中途该法向的实际格镜面，对两个中心无迹插入用反射正 Cauchy–Schwarz。每个自配对是上段该轴上、距离同阶于 $|z|_\infty$ 的相关乘以反射特征号。$D_{12}$ 对 $e_3$ 镜为偶，对上述两个面对角镜为奇。故得到 $D_{12}$ 自身的全空间绝对上盖，换轴适用于任一 $D_{ij}$。最后对任意两种插入取 $z$ 主坐标的中途镜面，$D_{ij}$ 和 $S$ 对坐标镜都为偶，$S$ 的反射自配对由 Lebowitz 至多 $Cq_\beta(c'|z|_\infty)^2$。这给 (2)。所有反射的格距取整只需在两个对角距离各调有界格步。[坐标镜及面对角镜对磁量的比较](../../critical-3d-ising-lorentzian/work/plane-conditional-stiffness.md)

例如 $p_*=3/2$ 时，每个 $C_{D_{ij},D_{kl}}$ 的绝对值有全部低于二的非负空间矩。原有向键矩阵的每个中心化方向分量与 $C_S(z)$ 的差至多 $C r^{-1}q_c(c_0r)^2$，由 $E_i-S=\tfrac13\sum_j D_{ij}$ 展开得到。在正对数包络，将 $1-\cos(k\cdot z)$ 按 $|z|_\infty\le1/|k|$ 与外部求和，给

$$
 |\widehat C_{D_{ij},D_{kl}}(k)-\widehat C_{D_{ij},D_{kl}}(0)|
       \le C_a |k|^2[\log(2/|k|)]^{2a+1},\qquad
 |\widehat C_{S,D_{ij}}(k)|\le C_a |k|[\log(2/|k|)]^{2a} .          \tag{7}
$$

各序列对 $z\mapsto-z$ 为偶，后一零动量值由换轴对称和绝对可和性消去。前一零动量可保留普通热方差。事实上对 $D_{12}$，临界红外界 $q_c(r)\lesssim(1+r)^{-1}$ 已使 $C_{D_{12}}$ 在三维绝对可和。其和严格为正。在大立方的 $\sum_xD_{12}(x)$ 中先固定一侧奇偶子格的自旋，另一侧的格站自旋条件独立。各内部格站的系数为两枚 $e_1$ 邻自旋之和减两枚 $e_2$ 邻自旋之和。有限能量给该系数非零的概率及条件单旋方差以正常数下盖，故总方差至少为立方体积的正常数倍。除以体积并取极限即得。

## 正向键的奇反射分量给出两幂的反向下盖

记 $L_i(x)=E_i^+(x)-E_i^+(x-e_i)$。沿 $e_3$ 的转移中，$D_{12},L_1,L_2$ 在两枚横向坐标反射下的特征号分别为 $(+,+),(-,+),(+,-)$，所以任一转移谱带上的三对交叉项都消去。因 $A=D_{12}+(L_1-L_2)/2$，有 $C_A(ne_3)\ge C_{L_1}(ne_3)/4$。写 $K(n,b)=C_{E_1^+}(ne_3+be_1)$。对这枚同层横键的正转移和横向平移联合取谱，对每个整数 $l\ge1$ 有

$$
  C_{L_1}(ne_3)=2[K(n,0)-K(n,1)]
           \ge \frac{2}{l^2}[K(n,0)-K(n,l)] .                       \tag{8}
$$

它来自 $1-\cos(lk)\le l^2(1-\cos k)$。在剩余幂分支 $K(n,0)=n^{-3+o(1)}$，而 Lebowitz 与 MMS 给 $0\le K(n,l)\le Cq_c(c_0l)^2$。取 $l=\lceil n^{1+\epsilon}\rceil$ 后远项是 $o(K(n,0))$。先固定任意的 $\epsilon>0$ 再送小，便得到 (1) 的空间下盖。对同一正转移矩 $C_A(ne_3)=\int e^{-n\lambda}d\mu_A(\lambda)$，在 $n=\lfloor t^{-1}\rfloor$ 即得低能质量上盖；在 $N=\lceil 12t^{-1}\log(1/t)\rceil$ 取下盖，$\lambda>t$ 部分至多 $e^{-Nt/2} C_A(\lfloor N/2\rfloor e_3)$。这给 (1) 的谱下盖。中心无迹量沿坐标轴也有正谱，向前移固定格步使整个插入居于半空间后，(2) 给 $\mu_{D_{ij}}([0,t])\le C t^2q_c(c_0/t)^2$。

在正对数包络，按 $K=K(n,0)$ 选 $l=\lceil C_a[g_n^{2a}/K]^{1/3}\rceil$。单键原下盖及上盖使 $l$ 在 $cn$ 与 $n g_n^{C'_a}$ 之间，故 $g_l\asymp g_n$。放大 $C_a$ 后 $K(n,l)\le K/2$。由 (8) 及固定方向的原键比较有

$$
          C_A(ne_3)\ge c_a g_n^{-4a/3}K(n,0)^{5/3},\qquad
          K(n,0)\ge c_a n^{-3}g_n^{-5a-4}d_n^{-1/2} .                \tag{9}
$$

代入即得 (3)。若实测全尺度 $C_A(ne_3)\le C n^{-5}\ell_A(n)$ 且 $\ell_A$ 正慢变，(9) 的第一式使 $K(n,0)\le C n^{-3}g_n^{4a/5}\ell_A(n)^{3/5}$。原标量键的全尺度限制给 $\ell_A(n)\ge c_a g_n^{-(14a+10)/3}$。[任意固定键方向及全尺度热包络 (11)–(12)](critical-energy-correlation.md#让近端由它自己的热响应付费)

两侧温段也可保留该有号距离指数。取任意固定 $0<\eta<2/3$，$\beta=\beta_c\pm\delta$，$n\to\infty$ 且 $n\le\delta^{-2/3+\eta}$。令 $l=\lceil n^{1+\epsilon}\rceil$，先取 $\epsilon>0$ 足够小使 $l\le\delta^{-2/3+\eta/2}$。同温标量热键下盖给 $K(n,0)=n^{-3+o(1)}$。已证的盒内磁腿上盖在 $cn$ 及 $cl$ 给 $q_\beta(cn)\le n^{-3/2+o(1)}$、$q_\beta(cl)\le l^{-3/2+o(1)}$。由 (5)、(6)、(8) 再令 $\epsilon\downarrow0$，得到这整段里的 $C_{\beta,A}(ne_3)=n^{-5+o(1)}$。[临界两侧同温磁腿及真实热距离 (13)](critical-energy-correlation.md#在整个近临界温段保留热距离)

在精确临界还可比较整个低能带内的三方向谱。取任一坐标作时间轴，将三个 $E_i$ 和 $S$ 一起平移两格到正半空间，减去均值，令 $\mu_{ij},\mu_{SS}$ 为这些向量的混合谱和标量谱。各自的时间矩是物理协方差在距离 $n+4$ 的值。GKS 及任意固定单键的 (1) 型三次指数给 $C_S(ne_k)=n^{-3+o(1)}$，故 $\mu_{SS}([0,t])=t^{3+o(1)}$。由 (2)，$v_i=E_i-S$ 的低能平方范数 $\mu_{v_iv_i}([0,t])\le t^{5-o(1)}$。对谱带的任意有限可测分割用 Hilbert 空间 Cauchy–Schwarz，便有

$$
 \frac{\| (\mu_{ij}-\mu_{SS})|_{[0,t]}\|_{\rm TV}}
      {\mu_{SS}([0,t])}\le t^{1-o(1)} .                              \tag{10}
$$

用的是整段 $[0,t]$ 的标量质量作分母，因而也容许在带内选取任意较薄的测量区间。在正对数分支，标量的已证低能下盖将右端具体化为 $C_a t[\log(1/t)]^{4a+2}[\log\log(1/t)]^{3/2}$。三个原方向的公共低能质量由同一个标量谱给出。[固定键的谱质量下盖 (9)](critical-energy-correlation.md#在固定法向距离同时反射热源和磁平方)

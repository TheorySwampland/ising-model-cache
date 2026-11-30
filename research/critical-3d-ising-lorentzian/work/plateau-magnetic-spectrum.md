# 易感率平台两端的真实局部磁谱

精确临界三维最近邻零场 Ising 无限自由态若有 $\eta>0,K<\infty$ 和无界整数 $r$ 满足 $\chi_{\lfloor r^{1+\eta}\rfloor}\le K\chi_r$，则每个预定 $0<a<1$ 都给出两组配对的实际尺度 $R_-<R_+$。在它们之间有一串趋于无穷多层的低增长二进尺度。两端规范取 $h_R=\chi_R/R^3$，调换为题面方差规范只乘有正上下界的因子。在各端可抽同一进一步子列，使三维磁协方差及原单点自旋的正能量谱同时收敛。协方差写为
$$
 C_\pm(dx)=c_\pm\delta_0(dx)+\frac{dx}{|x|}
                  \int_{[0,\infty)} e^{-m|x|}\,\nu_\pm(dm),
 \qquad M_\pm(t)=C_\pm([-t,t]^3),\qquad M_\pm(1)=1.               \tag{1}
$$
旋转不变性与正质量表示只对原磁二点使用，不需要假设场高斯。[原场尺度轨道 (3)–(4)](gaussian-scale-orbit.md#两种归一化的尺度变换) · [Qiu，原格三维两点旋转不变性](https://arxiv.org/html/2611.35889v1) · [正质量谱表示](positive-shell-jump.md#原两点的径向表示)

在 $R_-$ 有 $M_-(2)\ge2^a$ 与 $M_-(t)\le C_a t^a$ 对每个 $t\ge1$ 成立。存在只依 $a$ 及原格固定比较常数的 $0<m_1<m_2<\infty,c_a>0$，使
$$
     \nu_-([0,E])\le C_a E^{2-a}\quad(0<E\le1),\qquad
                        \nu_-([m_1,m_2])\ge c_a.                   \tag{2}
$$
特别其长程二点的零质量原子为零，一枚固定**严格正的静质量带**承担非消失的磁权。上标 $m$ 是质量，原时间平移真正测得的格能量用 $E$ 表示。

若 $\mu_Z$ 是原零场态中格点 $Z_0\Omega$ 的 $H$ 正谱，则有确切的能量识别
$$
 h_R^{-1}\mu_Z\{H:RH\in dE\}
              \ \xrightarrow{\rm vague}\ w_\pm(E)\,dE,\qquad
                         w_\pm(E)=\nu_\pm([0,E]).                   \tag{3}
$$
因此左侧尺度的局部实时间磁谱密度在低能至多为 $C_a E^{2-a}$，并在固定的正能段增加至少 $c_a$（可略放宽能段以避质量原子）。它同时允许一枚正质量的单粒子支。右侧有 $M_+(2)\ge2^a$ 与 $M_+(t)\ge c_a t^a$ 对所有 $0<t\le1$ 成立。因此要么 $c_+>0$，要么
$$
                 \limsup_{E\to\infty}
                       \frac{\log[1+w_+(E)]}{\log E}\ \ge\ 2-a .    \tag{4}
$$
两端条件给原磁能谱的必需行为，四阶量的尺度无关下界仍待证明。[统一四盘幂衰减会迫使这种平台](susceptibility-marked-shell.md#全尺度固定幂上盖会强迫长的易感率平台)

## 选取平台两侧的最后和最先一层增长

写 $b_i=\chi_{2^{i+1}}/\chi_{2^i}$，有 $1\le b_i\le C$。从平台内侧取首尾均在 $[r,r^{1+\eta}]$ 的完整二进层。其 $\sum\log b_i\le \log K$，故 $b_i\ge 2^a$ 的层不超过固定个数。在其余层中有一串连续 $b_i<2^a$，长度至少 $c_{K,\eta,a}\log r$。全局 $\chi_s\ge cs$，来自临界点下界 $q(s)\ge c/(1+s)^2$ 和 MMS。因此 $a<1$ 时，全部尺度上有无界的 $i$ 满足 $b_i\ge2^a$，否则 $\chi_s=O(s^a)$。

选择紧挨该低增长串之前的最近高增长层 $i_-$ 与之后的最近高增长层 $i_+$，取 $R_\pm=2^{i_\pm}$。两个索引均趋无穷，其中前者来自过去的无界高增长索引，后者必超出低增长串；中间全部有 $b_i<2^a$，且 $i_+-i_-\to\infty$。这两个尺度可以位于给定 $[r,r^{1+\eta}]$ 外侧，构造保持它们配对。由协方差尺度紧性及立方质量识别，同时抽取两端。于左端，对所有固定正整数 $j$，$M_-(2^j)\le C 2^{a(j-1)}$。于右端，对所有固定正整数 $j$，$M_+(2^{-j})\ge2^{-aj}$。两个 $M_\pm(2)\ge2^a$ 由高增长层本身得到，单调性传给非二进 $t$。[立方质量与原格核的穿孔局部一致收敛](gaussian-scale-orbit.md#两种归一化的尺度变换)

## 在原磁世界线上识别这笔正质量

写 $I_t(m)=\int_{[-t,t]^3} |x|^{-1}e^{-m|x|}\,dx$。有
$$
 c\min(t^2,m^{-2})\le I_t(m)\le C\min(t^2,m^{-2}),
$$
其中 $m=0$ 时取 $t^2$ 分支。于是 $M_-(t)\ge c t^2\nu_-([0,1/t])$ 给出 (2) 第一式。另一方面，
$$
 \int [I_2(m)-I_1(m)]\,\nu_-(dm)=M_-(2)-1\ge2^a-1 .
$$
很小的 $m$ 段由第一式及 $I_2\le C$ 支付；很大的 $m$ 段有 $[I_2(m)-I_1(m)]/I_1(m)\to0$，因为壳离原点至少一，且 $\int I_1(m)\nu_-(dm)\le1$。选定 $m_1,m_2$ 后，中间段至少付出右侧的一半，给 (2) 第二式。

对每个 $\tau>0$，原正转移有 $E[Z_0e^{-nH}Z_0]=q(n)$。由 $q$ 的单调性以及两端极限在穿孔紧集的局部一致收敛，(3) 左侧的 Laplace 变换趋向
$$
                 \tau^{-1}\int e^{-\tau m}\,\nu_\pm(dm).
$$
挤在相邻整数时层间去掉 $R\tau$ 的取整；$\int_0^\infty e^{-\tau E}w_\pm(E)dE$ 与该表达式相等。对任一较小的固定 $\tau$ 有统一热矩上界，正测度的紧窗紧性及 Laplace 唯一性便给 (3)。若需要在格上预定探针，可在 $0<E_1<E_2<\infty$ 取光滑能窗，再以真实时间 Fourier 核读取。体协方差接触项只在 (1) 的原点出现。[原单站正转移谱](worldline-magnetic-response.md) · [纯幂时相同的局部谱识别](timelike-point-magnetic-pulse.md#正则磁腿上的实际单世界线谱)

最后，在 $c_+=0$ 时若 (4) 不成立，可取 $0\le b<2-a$ 使 $w_+(E)\le C(1+E)^b$。分开 $m\le1/t$ 及 $m>1/t$，以前述 $I_t$ 估计与对 $m^{-2}$ 分部积分有 $M_+(t)\le C_b t^{2-b}$（$0<t\le1$）。这与 $M_+(t)\ge c_a t^a$ 矛盾，证 (4)。

## 一枚实时间源读取严格正的静质量

(2) 也给一枚使用空间与时间平移的固定真实磁探针。取实 Schwartz $f(t,u)$，其中 $u\in\mathbb R^2$。选 $\widehat f$ 在 $|\mathbf k|\le1,\ \sqrt{|\mathbf k|^2+m_1^2}\le E\le\sqrt{|\mathbf k|^2+m_2^2}$ 的紧区域取一，并紧支撑于含此区域、满足 $|E^2-|\mathbf k|^2|\ge m_1^2/2$ 的开邻域及其镜像。符号规范用 $\widehat f(-E,-\mathbf k)=\overline{\widehat f(E,\mathbf k)}$。在原磁转移空间读
$$
        A_R(f)\Omega=\frac{1}{R^2\sqrt{h_R}}
              \sum_{u\in\mathbb Z^2}\int_{\mathbb R}
                      f(t,u/R)\,e^{itRH}Z_u\Omega\,dt .
$$
在所选 $R_-$ 上有
$$
                            \liminf\|A_R(f)\Omega\|^2>0.            \tag{5}
$$
确实，在严格正 Euclidean 时间上，横向平移与热转移的共同谱由 (1) 的穿孔核给定。对每个紧横动量窗，以两枚 Schwartz 空间源作极化，时间 Laplace 唯一性识别其正能谱；原格空间尾以 $G(x)\le C\chi_{|x|}/|x|^3$ 和滑动红外控制。再以有限个时空乘积函数逼近所选的固定紧谱测试；固定紧能窗的谱质量由一个正热矩一致支付。将 (1) 中的 Yukawa 核先在横向 Fourier 变换，它在能动量处给
$$
 C_{\rm FT}\int\nu_-(dm)\!\int_{\mathbb R^2}
     \frac{|\widehat f(\sqrt{|\mathbf k|^2+m^2},\mathbf k)|^2}
                         {\sqrt{|\mathbf k|^2+m^2}}\,d^2\mathbf k
$$
作为范数平方的极限，$C_{\rm FT}>0$ 只依 Fourier 规范。对 $|\mathbf k|\le1,m\in[m_1,m_2]$ 使用 (2) 即得。体接触部分对正能转移的该式不作贡献。若只有无质量磁壳，此探针读数为零；现有原平台的 (5) 则允许通常的有质量高斯场。

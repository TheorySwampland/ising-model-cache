# 完整簇的体积谱与稀有磁化下的格点局部极限

固定原三维临界无限自由 FK 律。给定原键后仍只使用原簇的独立公平颜色。令 $\Lambda_R=[0,\lfloor R\rfloor)^3\cap\mathbb Z^3$，$V=|\Lambda_R|$，$M(f)=\sum_{x\in\Lambda_R}f(x/R)\sigma_x$，$M=M(1)$。以下 $f$ 是单位立方体上的实连续函数，空间积分均在该立方体上，体积为一。只作一个幂律假设：原点簇 $S=|C(0)|$ 的尾 $q(s)=\mathbb P(S>s)$ 以 $1-p$ 为指数正则变化，$1<p<2$。由[完整簇端点与等温线换算](root-volume-isotherm.md)，$p\le4/3$ 且 $nP_*(1/n)\asymp q(n)$，其中 $P_*(z)=\mathbb E[\log\cosh(zS)/S]$。

取任意 $1\ll n=n_R\ll R\log R$，写
\[
 L=V P_*(1/n),\qquad \tau=n\sqrt L,\qquad
 k_C=|C\cap\Lambda_R|,\qquad K_\omega(s)=\sum_C\log\cosh(s k_C).
\]
仅在颜色上按 $e^{sM-K_\omega(s)}$ 倾斜时，条件概率与期望记为 $\mathbb P_{\omega,s},\mathbb E_{\omega,s}$。记 $\sigma_s^2=K_\omega''(s)$。下列 $o_{\mathbb P}(1)$ 都是对原零场几何而言。取一串与 $V$ 同奇偶的整数阈值 $a_R$，满足 $a_R/(nL)\to x>0$。令 $s=s_R(\omega)>0$ 为准确的样本鞍点 $K_\omega'(s)=a_R$。充分大时 $0<a_R<V$ 保证它存在且唯一。置 $\lambda=(x/p)^{1/(p-1)}$，有
\[
 ns\to\lambda,\qquad \sigma_s^2/\tau^2\to v_\lambda=p(p-1)\lambda^{p-2}
                       \quad\text{依概率}.                                    \tag{1}
\]
真实格点间距为二，其局部极限定理与精确尾公式是
\[
 \sup_{j\equiv V\ (2)}
 \left|\frac{\sigma_s}{2}\mathbb P_{\omega,s}(M=j)
   -\frac1{\sqrt{2\pi}}\exp[-(j-a_R)^2/(2\sigma_s^2)]\right|
                   \longrightarrow0\quad\text{依概率},                        \tag{2}
\]
\[
 \begin{split}
 \mathbb P_{\omega,0}(M=a_R)
   &=(1+o_{\mathbb P}(1))\,\frac{2\,e^{K_\omega(s)-sa_R}}{\sqrt{2\pi}\sigma_s},\\
 \mathbb P_{\omega,0}(M\ge a_R)
   &=(1+o_{\mathbb P}(1))\,\frac{2\,e^{K_\omega(s)-sa_R}}
                                      {(1-e^{-2s})\sqrt{2\pi}\sigma_s}.
 \end{split}                                                                  \tag{3}
\]
鞍点及指数使用该份几何的准确压强。中心极限定理的格距精度支付了 (3) 的相对误差。

条件在原颜色的**一个精确格值** $M=a_R$，对于任意有限个 $f$，
$(M(f)-\mathbb E_{\omega,s}M(f))/\tau$ 联合趋于中心高斯，其协方差为
\[
               v_\lambda\left[\int f g-\int f\int g\right].                    \tag{4}
\]
条件换为 $M\ge a_R$ 时同样有 (4)，并且 $s(M-a_R)$ 联合趋于与此高斯向量独立的单位均值指数变量。条件弱收敛依几何概率成立，包括试验事件原条件概率为零的例外几何概率趋零。以下证明同时允许实半径取整。

**推论（超出线性门槛的锐盒误差）。** (1)–(4) 和下文的重簇颜色结论均适用于 $n=o(R\log R)$。对 $\Phi(u)=u\tanh(\lambda_0u),\ u^2\operatorname{sech}^2(\lambda_0u),\ u^3\operatorname{sech}^2(\lambda_0u)$，记 $H=L^{-1}\sum_C\Phi(k_C/n)$、$F=1$。在第二种函数上也允许用 $k_C(f)k_C(g)$ 替换其平方因子 $k_C^2$，相应取 $F=fg$，其中 $k_C(f)=\sum_{x\in C\cap\Lambda_R}f(x/R)$。记 $\omega_h$ 为连续模（用最大范数），$U(n)=nP_*(1/n)$，$\overline F_R=V^{-1}\sum_{x\in\Lambda_R}F(x/R)$。对 $A\ge1$ 及整数 $32\le b\le R/4$，
\[
 \begin{aligned}
 \mathbb E\left|H-\overline F_R
       \frac{\mathbb E[\Phi(S/n)/S]}{P_*(1/n)}\right|
 &\le C\left[\frac{q(An)}{U(n)}+\frac bR+
       \omega_f(b/R)+\omega_g(b/R)\right.\\[-2pt]
 &\hspace{18mm}\left.+
       \frac{\exp\{-c b\exp(-CAn/b)\}+\sqrt{\chi_R/R^3}}{U(n)}\right].
 \end{aligned}                                                               \tag{5a}
\]
标量式取 $f=g=1$；常数对紧区间中的 $\lambda_0>0$ 一致，可依赖 $\|f\|_\infty,\|g\|_\infty$。右端同时控制大簇尾、锐盒边层、源在簇内的变化、细长簇和原几何涨落。允许任意缓慢变化的体积尾，所以基准量保留精确的单根期望。对固定 $A$ 取 $b=\lfloor\varepsilon R\rfloor$，在 $n=o(R\log R)$ 时细长簇项的分子至多 $\exp(-R^{1-o(1)})$（固定 $0<\varepsilon<1/4$）。先送 $R\to\infty$ 再令 $\varepsilon\downarrow0,A\to\infty$，(5a) 的误差趋零。

## 锐盒的均值与倾斜方差

对 $\lambda_0$ 属于 $(0,\infty)$ 的任意紧区间，定义 $k_C(f)=\sum_{x\in C\cap\Lambda_R} f(x/R)$。同步有
\[
 \frac{K_\omega'(\lambda_0/n)}{nL}\to p\lambda_0^{p-1},\qquad
 \frac{\sum_C k_C(f) k_C(g)\operatorname{sech}^2(\lambda_0 k_C/n)}
      {n^2 L}\to v_{\lambda_0}\int fg,\qquad
 \sum_C(k_C/n)^3\operatorname{sech}^2(\lambda_0 k_C/n)=O_{\mathbb P}(L).        \tag{5}
\]

先对 $\Phi(r)=r\tanh(\lambda_0r),\,r^2\operatorname{sech}^2(\lambda_0r),\,r^3\operatorname{sech}^2(\lambda_0r)$ 考虑 $L^{-1}\sum_C\Phi(k_C/n)$。三者均受 $C\min(r^2,r)$ 控制。把这项与
\[
 L^{-1}\sum_{x\in\Lambda_R} \Phi(|C(x)|/n)/|C(x)|
\]
比较；在带源的第二式中点和乘 $F(x/R)$。在 $S>An$ 的簇上，两总和的绝对贡献均由 $C/n$ 乘窗内属于这些簇的顶点数控制，除以 $L$ 后期望至多 $Cq(An)/U(n)$。对 $S\le An$ 且最大范数直径超过 $b$ 的簇，从它的每个窗内顶点出发至少可达半径 $\lfloor b/2\rfloor$，而这一半径内可达的点数不超过 $An$。[穿越簇体积界 (1)](crossing-cluster-volume.md) 给每个顶点属于这类簇的概率至多 $\exp[-c b\exp(-CAn/b)]$。仍用每点 $C/n$ 的上界即得 (5a) 中的细长簇费用。

余下的簇直径至多 $b$。其中跨界簇的全部窗内顶点在厚度 $b$ 的边层内，其截断和完整权重每个窗内顶点均可用 $C(1\wedge S/n)/n$ 上盖。这是因为 $|\Phi(u)|/u\le C(1\wedge u)$，且带源两因子受窗内质量控制。边层占比 $O(b/R)$，$\mathbb E(1\wedge S/n)\asymp U(n)$，故得到第二项。窗内完整短簇在标量式中两项准确相等。带源时，用簇内 $f,g$ 各自的平均之积替换 $fg$ 的簇平均，误差受 $\|g\|_\infty\omega_f(b/R)+\|f\|_\infty\omega_g(b/R)$ 上盖；再乘上述一致可积的每点权重即可。

点和集中也直接在锐盒上成立。$s\mapsto\Phi(s/n)/s$ 在正整数上的总变差为 $O(1/n)$，由 $r\mapsto\Phi(r)/r$ 的有界变差得到。对任一门槛 $j$，$\sum_{x\in\Lambda_R}F(x/R)\mathbf1_{\{|C(x)|\ge j\}}$ 的标准差由[超可加簇权的删簇估计](whole-cluster-count.md)上盖为 $C_F\sqrt{R^3\chi_R}$。用分部求和及 $L^2$ 三角不等式，除以 $L$ 的标准差为 $O(\sqrt{\chi_R/R^3}/U(n))$。点和的归一化期望由平移不变性正是 (5a) 的基准量，完成其证明。$\chi_R\le CR^2$、$1/U(n)=n^{p-1+o(1)}$ 及 $p-1\le1/3$ 使集中误差在上述整个门槛区间趋零。该基准量由[原点簇体积谱的反演](root-volume-isotherm.md)收敛至
\[
 \frac p{C_p}\int F(x)\,dx\int_0^\infty\Phi(r)r^{-p-1}dr,\qquad
 C_p=\int_0^\infty r^{-p}\tanh r\,dr .
\]
小端二次与大端一次的统一可积性见该反演。在前两函数上换元及分部积分即给 (5) 常数。紧参数区间的一致性对前两种函数分别用单调性、有限参数网格及极限的连续性，协方差先取 $f=g$ 再极化。最后一式只需参数下端的上界。由第一式的严格递增极限得到样本鞍点的 (1)。

## 单点簇给出的无指数格点定理

先放掉完整簇尾的正则变化假设。置 $s_{\min}=(\log V)^2/\sqrt V$。对任何固定 $s_0>0$，只要样本鞍点满足 $s_{\min}\le s\le s_0$，(2)、(3) 仍成立；以下误差在这个区间一致。甚至可以直接指定此区间的 $s$，取 $a_R$ 为距离 $K_\omega'(s)$ 最近的同奇偶格值，以 $K_\omega'(s)$ 为 (2) 的正态中心，(3) 不变。若 $s\to0$，则超越条件下的 $s(M-a_R)$ 仍趋单位均值指数律。此结论适用于确定的稀有磁化密度 $m_R=a_R/V\to0$，只须 $\mathbb E\tanh(s_{\min} S)=o(m_R)$。确实，$K_\omega'(s_{\min})/V$ 的期望至多 $\mathbb E\tanh(s_{\min}S)$，因为每个窗内顶点所属簇的窗内质量不超过其完整质量。由 Markov 得 $s\ge s_{\min}$ 的高概率下界；$K_\omega'(s)/V\ge\tanh s$ 再给确定上界 $s\le\operatorname{arctanh}m_R\to0$。由于 $S$ 几乎处处有限，允许的密度区间非空。

单点簇的原点概率为正（有限能量），上述两个门槛的方差估计给窗内单点簇数以高概率至少 $c V$。以下只用这一项几何输入。给定几何，倾斜后各符号独立，单簇特征函数在频率 $\theta$ 的模为
\[
    [1-\operatorname{sech}^2(s k_C)\sin^2(\theta k_C)]^{1/2}.
\]
单点簇给 $c_{s_0}V\le\sigma_s^2\le V^2$。设 $T=4s^{-1}\log V$，则
\[
 \sum_{k_C>T} k_C^d\operatorname{sech}^2(sk_C)\le4V^{d-8}\qquad(d=2,3).
\]
因此 $|\theta|\le1/T$ 时，使用 $k_C\le T$ 的全体簇给模界 $\exp(-c\sigma_s^2\theta^2)$。在 $1/T\le|\theta|\le\pi/2$，仅用单点簇，模至多 $\exp(-c_{s_0}V/T^2)\le\exp[-c_{s_0}(\log V)^2]$。三阶中心绝对矩之和至多 $C T\sigma_s^2+O(V^{-5})$，其 Lyapunov 比为 $O(T/\sigma_s)=O(1/\log V)$。于是取变量 $u=\sigma_s\theta$，中心化特征函数（在放大频带外置零）在 $L^1(du)$ 中趋标准正态的特征函数；这直接给 (2)。因为 $s\sigma_s\to\infty$，以下的几何求和即证 (3) 与所述指数超额。对于前节的 $1\ll n\ll R\log R$，$ns_{\min}=o(1)$，由 (1) 得 $s$ 落在此区间的概率趋一。

## Fourier 反演和固定总磁化

回到完整簇尾正则变化的情形。将任意固定实线性组合 $F$ 的中心化观测 $(M(F)-\mathbb E_{\omega,s}M(F))/\tau$ 的特征因子放入同一次反演。每个簇的相位成为 $\theta k_C+k_C(F)/\tau$。若 $2\|F\|_\infty/\tau\le|\theta|\le1/T$，$k_C\le T$ 的相位绝对值在 $|\theta| k_C/2$ 与 $3|\theta| k_C/2\le3/2$ 之间，所以原高斯上界保留。若 $1/T\le|\theta|\le\pi/2$，单点相位的漂移为 $O_F(1/\tau)=o(1/T)$，原频带外侧的指数上界仍成立。

置 $\theta=u/\tau$。在每个固定 $u$，由 (5) 的协方差及独立性，中心化联合特征函数趋
$\exp[-\tfrac12 v_\lambda\int (u+F)^2]$。例如 Lyapunov 的三阶比由 $C_{u,F}\tau^{-3}\sum_C k_C^3\operatorname{sech}^2(s k_C)=O_{\mathbb P}(L^{-1/2})$ 上盖；中心化偏置符号的三阶绝对矩至多两倍其方差。取几何概率收敛的子列原理，利用上述频带界，得到在 $u$ 上的 $L^1$ Fourier 收敛（$\tau$ 放大的频带外延零）。取 $F=0$，间距二的格点反演直接给 (2)，且对格值平移统一成立。对一般 $F$，在 $j-a_R=o(\tau)$ 处的反演额外相位趋一。与未插入 $F$ 时的概率相除并计算关于 $u$ 的高斯积分，得到
\[
 \mathbb E_{\omega,s}\!\left[e^{i(M(F)-\mathbb E_{\omega,s}M(F))/\tau}
                   \mid M=j\right]\longrightarrow
     \exp[-\tfrac12v_\lambda(\int F^2-(\int F)^2)] .
\]
该式对 $|j-a_R|\le B/s$ 一致，$B$ 可取任意固定值，因为 $s\tau\asymp\sqrt L\to\infty$。固定总和时的颜色条件律与倾斜强度无关，这证明 (4)。

还原原权重，将 (2) 的各格值以 $e^{-2s\ell}$ 对 $j=a_R+2\ell$、$\ell\ge0$ 求和，得 (3)。具体地，$\ell\le B/s$ 时正态密度趋于中心值，余项由 (2) 的全频反演上界 $C/\sigma_s$ 及几何级数控制，最后令 $B\to\infty$。同一求和加上有界连续的 $2s\ell$ 探针，并插入上一式的特征因子，即由 Riemann 和得指数超额与 (4) 的渐近独立。真实 FK 几何的抽取始终在零场进行。本结论控制每份典型几何的磁化离散概率；退火的高磁化会另外改变几何的权重。

## 高磁化条件下的重簇颜色

令 $h_R=o(L)$ 为确定的非负整数。在每份几何中可任选至多 $h_R$ 枚与窗相交的簇组成 $H$。条件在 $M=a_R$ 的原颜色，限制到 $H$ 的联合律与独立倾斜乘积律（单簇正号概率 $(1+e^{-2sk_C})^{-1}$）的全变差距离依概率趋零，误差对这些 $H$ 一致。在原条件 $M\ge a_R$ 下，$H$ 的颜色和超额格序号 $(M-a_R)/2$ 的联合律，在同样意义下趋近该乘积律再乘一个参数 $1-e^{-2s}$、从零开始的几何分布。

确实，单点簇原有至少 $cV$ 枚，$h_R=o(L)=o(V)$，故任意删去 $H$ 后仍保留高频段的指数上界。单簇倾斜方差至多 $\sup_{k\ge0} k^2\operatorname{sech}^2(sk)\le Cn^2$，故删去的总方差为 $o(\tau^2)$，其余簇保持低频段的高斯上界，三阶绝对矩的总上界仍成立。于是剩余总和 $M_0$ 以自身倾斜均值为中心满足 (2)，可用同一 $\sigma_s$，误差对 $H$ 一致（格值取剩余支撑的奇偶类）。记 $T=M-M_0$；独立倾斜律下 $T-\mathbb E_{\omega,s}T=o(\tau)$ 依条件概率成立，并对上述 $H$ 一致。原联合分布在 $M\ge a_R$ 下相对于声称的颜色与几何变量乘积的密度，正比于 $\mathbb P_{\omega,s}(M_0=a_R+2\ell-T)$。在该乘积律下，$2\ell=O_{\mathbb P}(1/s)=o_{\mathbb P}(\tau)$，所以此密度的未归一化因子乘 $\sigma_s\sqrt{2\pi}/2$ 趋一，并由全格局部极限定理一致有界，因而也在 $L^1$ 中趋一。对精确条件取 $\ell=0$ 即可。

该结论尤其覆盖所有 $k_C>A_R n$ 的簇同时取色，其中 $A_R\to\infty$ 可任意慢。由 (5) 第一式取固定参数一，这些簇的数目为 $O_{\mathbb P}(L/A_R)$；取 $h_R=\lfloor L/\sqrt{A_R}\rfloor$ 即在高概率事件内覆盖全部（当 $h_R=0$ 时用同一 Markov 型界控制非空事件）。更具体地，若 $b>1/(2\lambda)$，则原精确条件及超越条件下，所有 $k_C\ge b n\log L$ 的簇同时染正的概率均依几何概率趋一。倾斜乘积律中每个此类簇染负的概率至多 $\exp[-2s bn\log L]$，而其枚数为 $O_{\mathbb P}(L/\log L)$；由 (1) 与上述全变差控制即得。

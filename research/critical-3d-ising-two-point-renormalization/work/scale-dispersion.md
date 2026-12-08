# 半密度端点迫使细柱出现磁能量集中

写 $q(n)=G(ne_1)$，指数取本单元的 $p_*$。以下在待排除的分支 $p_*=3/2$ 上工作，使用[折叠壳估计](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)和[原格 Yukawa 展开](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)，沿用后者的解析及谱支撑输入。

[端点尺度占比](endpoint-density.md)已给出，对每个固定 $K>0$，$n^{3/2}q(n)>K$ 的下对数密度至少为 $1/2$。如果对某个 $K_0>0$ 取到等号，则存在整数 $n_i\to\infty$ 与实数 $1\ll \xi_i\ll n_i$，使 $n_i^{3/2}q(n_i)\to\infty$，且 $q(n_i)/q(\lfloor n_i/2\rfloor)\to0$。此外对 $s\in\mathbb R$、$y\in\mathbb R^2$ 在各紧集上一致有
$$
 \frac{G\big(n_i+\lfloor s\xi_i\rfloor,\lfloor y\sqrt{n_i\xi_i}\rfloor\big)}
      {q(n_i)}
 \longrightarrow e^{-s-|y|^2/2}.                                      \tag{1}
$$
横坐标取逐分量下整。存在 $W_i=o(n_i)$ 的自由临界柱，在同一纵向窗口保留相对 $1-o(1)$ 的轴向磁响应。其由距离 $n_i$ 选出的磁态是纵向能量 $1/\xi_i$ 的相对误差趋零的近似本征态。等号因此对真实临界格的两点形状与有限矩阵同时施加要求。

## 对数时间的三个约束

设 $L(r)=\int e^{-rm}\rho(dm)$ 为原格展开中的有限正谱 Laplace 变换。令
$$
 U(r)=\int_0^r L(s)\,ds,\quad P=U/\sqrt r,\quad a=\sqrt r L(r),
 \quad v=rL/U,\quad \pi_r(dm)=e^{-rm}\rho(dm)/L(r).
$$
在概率 $\pi_r$ 下记 $z=rm$、$w=\mathbb E z$、$V=\operatorname{Var}z$，点号为对 $t=\log r$ 微分。逐项微分在 $r>0$ 合法且
$$
 \dot{\log P}=v-\tfrac12,\qquad \dot{\log a}=\tfrac12-w,
 \qquad \dot w=w-V,\qquad
 \frac1v=\mathbb E\frac{e^z-1}{z}\ge1+\frac w2 .                      \tag{2}
$$
$z=0$ 处取连续值。特别 $0<v\le1$。已有估计给出 $P\ge c>0$、每个固定 $M$ 的集合 $P\le M$ 对数密度为零，并且对 $n\le r<n+1$ 有 $a(r)=4\pi n^{3/2}q(n)+O(n^{-1/2})$。端点分支给每个 $\epsilon>0$ 最终 $q(n)\le n^{-3/2+\epsilon}$，故 $\log P(e^T)=o(T)$、$\log^+a(e^T)=o(T)$。[连续与原格的比较](endpoint-density.md)

以 $\langle f\rangle=T^{-1}\int_0^T f(t)\,dt$ 表示时间平均。固定 $K>0$，令 $H=\{a>K\}$，$h=\langle{\bf1}_H\rangle$。由 $v=a/P$ 和低 $P$ 集稀少，$\langle v{\bf1}_{H^c}\rangle=o(1)$。积分 (2) 第一式、积分 $\log^+(a/K)$ 的导数、再分段积分第三式，分别得
$$
 \langle(1-v){\bf1}_H\rangle=h-\tfrac12+o(1),\qquad
 \langle w{\bf1}_H\rangle=\tfrac12 h+o(1),\qquad
 \langle V{\bf1}_H\rangle\le \langle w{\bf1}_H\rangle+O(T^{-1}).
                                                                        \tag{3}
$$
第三项的符号依赖真轨迹。每段完整的 $a>K$ 历程在起点 $w\le1/2$，终点 $w\ge1/2$，所以其 $\int\dot w\,dt\ge0$。截断首尾至多损失 $w(1)+1/2$。正半轴解析性保证固定紧区间的非恒等交点离散。恒等 $a=K$ 会使 $P$ 有界，已被折叠壳排除。

由 $1-v\ge w/(2+w)$，若充分晚时一致 $w\le D<\infty$，则 (3) 直接给
$$
 \liminf h\ \ge\ \frac{2+D}{3+2D}>\frac12.                            \tag{4}
$$
同一改进传回所有固定整数振幅阈值，只需提高连续的 $K$。更一般，若沿某些前缀 $\limsup\langle w^2{\bf1}_H\rangle\le M<\infty$，Cauchy–Schwarz 给
$$
 \langle(1-v){\bf1}_H\rangle\ge
 \frac{\langle w{\bf1}_H\rangle^2}
      {2\langle w{\bf1}_H\rangle+\langle w^2{\bf1}_H\rangle}.
$$
结合 (3)，这些前缀的占比至少为 $1/2+1/[16(1+M)]$ 的下极限。

## 达到等号的尺度

取使整数阈值 $K_0$ 的占比趋于 $1/2$ 的前缀 $T_j=\log N_j$。任意固定 $K>4\pi K_0$ 时，连续集 $H$ 在充分晚时向下取整落在整数事件中，且 $\log(1+1/n)=1/n+O(n^{-2})$。所以同一组前缀上 $h\to1/2$。于是 $1-v\to0$ 在 $H$ 上依归一化时间测度收敛，$w\to0$ 也依该测度收敛。然而 $\langle w{\bf1}_H\rangle\to1/4$。对于任意固定 $B>0$，$w\le B$ 的部分对这 $1/4$ 的贡献趋零。同时对任意 $\delta>0$ 有
$$
 \left\langle w{\bf1}_{H\cap\{w>B,\ V>\delta w^2\}}\right\rangle
 \le\frac{\langle V{\bf1}_H\rangle}{\delta B}.
$$
先固定阈值再取足够晚的前缀，选 $K_i\to\infty,\ B_i\to\infty,\ \delta_i\downarrow0$ 且 $\delta_i B_i\to\infty$，可在原轨迹选出 $r_i\to\infty$ 满足
$$
 a(r_i)\to\infty,\qquad w_i=w(r_i)\to\infty,\qquad
 V_i/w_i^2=V(r_i)/w_i^2\to0.                                          \tag{5}
$$
这一步控制的是同一尺度的均值和方差。

另可识别在 $H$ 内占相对全密度的另一类尺度。若 $v(r_i)\to1$ 且 $a(r_i)>K$，则 (2) 给 $\mathbb E[(e^z-1-z)/z]\to0$ 和 $w_i\to0$。对于 $0<u<1$，$e^{(1-u)z}-1\le C_u(e^z-1-z)/z$。再对 $u\ge1$ 用 $1-e^{-(u-1)z}\le(u-1)z$，得到 $L(ur_i)/L(r_i)\to1$，在 $u>0$ 的紧集上一致。原格展开给离开原点的归一核 $G(r_i x)/q(\lfloor r_i\rfloor)\to |x|^{-1}$，格点取整。接触项也消失，因为 $\int_0^{\eta r} sL(s)\,ds\le\eta rU(r)$，除以 $r^2L(r)$ 后至多 $\eta/v$，而原格展开的绝对余项累加至多 $O(r)=o(r^2 L(r))$。用单位体窗标准化，这给出库仑协方差。采用邻单元的单质量刚性结论可进一步识别全磁场的高阶矩。[零质量单谱的识别](../../critical-3d-ising-stress-scale-path/work/single-mass.md)

## 双侧窗口与柱中磁态

一般地，$\mathbb E_{\pi_r} e^{z/2}=L(r/2)/L(r)\ge e^{w(r)/2}$。有 $w(r)=O(\log(2+r))$，因为原格径向相对展开和临界点态粗下界 $q(n)\ge c n^{-2}$ 给 $L(r)\ge c'/r$，整数间用单调性。故 $-\partial_r\log L=w/r=o(1)$，整数取整造成的相对误差趋零。若 $w\to\infty$，轴向比 $q(\lfloor r\rfloor)/q(\lfloor r/2\rfloor)\to0$。由 MMS 在内接 $\ell^1$ 球求和，$n^3q(n)/\chi_n\le Cq(n)/q(\lfloor n/2\rfloor)$。[轴向步与体窗](../../critical-3d-ising-uniqueness-scale-path/work/axial-step.md)把这个情形识别为白噪声归一磁场切向极限。因此若不存在白噪声切向极限，$w$ 有统一上界，(4) 给出严格的占比改进。

现取 (5)，令 $\xi_i=r_i/w_i$。在这些尺度上还有 $w_i=o(\log r_i)$，因为 $a(r_i)\to\infty$ 而端点分支给 $a(r_i/2)\le r_i^{o(1)}$，代入 $w_i\le2\log[L(r_i/2)/L(r_i)]$ 即得。特别 $r_i/\log r_i\ll\xi_i\ll r_i$。在 $s\ge0$ 用 $x\mapsto e^{-s x}$ 于 $x\ge0$ 的 Lipschitz 常数 $s$，得
$$
 \left|\frac{L(r_i+s\xi_i)}{L(r_i)}-e^{-s}\right|
 \le s\sqrt{V_i}/w_i .
$$
取 $C_i\to\infty$ 足够慢，使 $C_i=o(w_i)$，$a(r_i)e^{-C_i}\to\infty$，且 $C_i e^{2C_i}\sqrt{V_i}/w_i\to0$。于是上式在 $0\le s\le2C_i$ 的相对误差一致趋零。置 $n_i=\lfloor r_i+C_i\xi_i\rfloor$，得到
$$
 \frac{L(n_i+s\xi_i)}{L(n_i)}\longrightarrow e^{-s}
$$
在任意实紧区间一致，且 $a(n_i)\to\infty$。由 $n_i/r_i\to1$，最终 $n_i/2\le0.6r_i$，又 $L(0.6r_i)/L(r_i)\ge e^{0.4w_i}$，故这些新中心依然满足上述白噪声判据。对 (1) 中的格点施行欧氏长度展开，紧集上一致为 $n_i+(s+|y|^2/2+o(1))\xi_i$。代入原格径向展开即得 (1)。在这一窗口 $a(n_i)\to\infty$，故单用 $O(n_i^{-2})$ 的绝对径向余项也足以恢复相对极限。

对固定 $b>0$ 取 $W=\lceil b\sqrt{n_i\xi_i}\rceil$，$m=n_i+\lfloor s\xi_i\rfloor$。在[自由长方体骨架镜像比较](cylinder-resolvent.md)中保留四个真实横面像点；每个像点的横向位移 $2W+O(1)$，纵向仍为 $m$。端面已送无穷。由 (1) 得
$$
 0\le 1-\frac{q_W(m)}{q(m)}\le 4e^{-2b^2}+o(1)
$$
在紧 $s$ 集一致。对固定 $b$ 的结果作对角选取，使 $b_i\to\infty$ 而 $W_i=\lceil b_i\sqrt{n_i\xi_i}\rceil=o(n_i)$。真实临界自由柱便满足 $q_{W_i}(n_i+\lfloor s\xi_i\rfloor)/q(n_i)\to e^{-s}$，对各实紧集一致。

同一比较还给出真实双源电流骨架的出界概率。取两端为 $0,n_i e_1$，在轴向两端各外伸 $\lceil c\xi_i\rceil$，两个横向半宽取 $\lceil b\sqrt{n_i\xi_i}\rceil$。首触面分解直接将出界骨架总重上盖于六个镜像二点之和。两个轴向像端的距为 $n_i+2c\xi_i+O(1)$，四个横向像端由 (1) 控制。除以真双源权 $q(n_i)$，出界概率的上极限至多 $2e^{-2c}+4e^{-2b^2}$。这里的事件只涉及两源间的选定骨架。[Camia–Jiang–Newman，式 (43)–(58)](https://arxiv.org/pdf/2011.02814)

写 $T_i$ 为此柱归一转移矩阵，$u_i$ 为截面中心磁向量，$\nu_i$ 为其对 $\mathcal H_i=-\log T_i$ 的谱概率。$T_i$ 正定。$d\widetilde\nu_i=e^{-n_iE}d\nu_i/q_{W_i}(n_i)$ 是真磁态 $T_i^{n_i/2}u_i$ 归一后给出的能谱。上段结果给 $\mathbb E_{\widetilde\nu_i} e^{-s\xi_i E}\to e^{-s}$，整数幂到实幂可用相邻格点单调夹逼。故 $\xi_i E$ 依分布趋于常数 $1$，取负 $s$ 控制指数矩后，各固定阶矩亦收敛。特别
$$
 \frac{\|(\xi_i\mathcal H_i-I)T_i^{n_i/2}u_i\|}
      {\|T_i^{n_i/2}u_i\|}\longrightarrow0.                            \tag{6}
$$
(6) 针对长距离传输后的磁态，未控制原磁向量在各能级上的小重叠。要从这条二分推进到 $p_*<3/2$ 或固定振幅，仍需限制真实 Ising 临界态出现 (1) 的可能，或证明更强的全尺度振幅稳定性。

## 两倍能量处的真实四点缺额

同一细柱上取[真横键与两副本观测](spectral-band.md)的正谱 $\mu_E,\mu_W$，这里下标 $W$ 表示两副本的配对观测。固定任意开区间 $I$ 包含 $2$。在上面选出的同一列上有
$$
 \liminf_i\frac{1}{q(n_i)^2}
   \int_{\xi_i H\in I} e^{-n_i H}(\mu_W-\mu_E)(dH)
       \ \ge\ 2(1-\operatorname{sech}^4\beta_c)>0 .                 \tag{7}
$$
两枚截面磁点相差一格。偏离轴心一格时，镜像横位移仅变动 $O(1)$，所以前面同一对角选取可覆盖四条可能的腿。它们在 $m=n_i+\lfloor s\xi_i\rfloor$ 处全部为 $(e^{-s}+o(1))q(n_i)$。两副本配对协方差由此为 $(2e^{-2s}+o(1))q(n_i)^2$。真横键协方差由换源的固定开边概率 $\kappa=1-\operatorname{sech}^4\beta_c$ 上盖于 $[2(1-\kappa)e^{-2s}+o(1)]q(n_i)^2$。

将两份正能谱乘 $e^{-n_i H}/q(n_i)^2$ 后推前到 $u=\xi_i H$。双侧 $s$ 的 Laplace 极限给两副本测度趋于 $2\delta_2$。真横键测度总质量有界且紧，由 $s<0$ 控制任意固定指数矩。其每个弱子列极限 $\lambda$ 因而满足对一切实数 $s$ 有 $\int e^{-su}d\lambda\le2(1-\kappa)e^{-2s}$。分别取 $s\to+\infty$ 与 $s\to-\infty$ 便迫使 $\lambda$ 支撑在 $\{2\}$，而 $s=0$ 限制其质量。从而 (7) 成立。此处未要求两个原始谱测度之差为正，测试窗可任意窄，只须在取 $i\to\infty$ 前固定。

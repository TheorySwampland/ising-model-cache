# 原磁化的稀有尾、热浴响应端点与首次碰撞

2026-11-30，作者推导。记 $Y=Y_R=\sum_xa_x\sigma_x$ 为题面的零场正探针，$EY^2=1$，$d=D_R=3-EY^4$，$M(z)=Ee^{zY}$，$K(h)=\log M(h)$，$\Delta(h)=h^2/2-K(h)$。$\bar\Phi$ 与 $\phi$ 分别为标准正态的上尾及密度。下文在 $d\to0$ 时的渐近式均用于原始离散自旋读数。对每个固定 $t>0$，在 $h=t d^{-1/4}$，

$$
 \frac{\mathbb P(Y\ge h)}{\bar\Phi(h)}
       =e^{-\Delta(h)}[1+O_t(d^{1/4})]. \tag{1}
$$

以大于号定义尾部也成立。这个实际尾比上盖了同一强度原生泊松分量的无碰撞概率至消失相对误差。它在任何一个固定 $t>0$ 是否趋向 $e^{-t^4/24}$，还可以从原磁化端检验图上首次碰撞的 Rayleigh 极限。精密偏差中指数倾斜与高斯尾前因子的关系可见 Féray、Méliot、Nikeghbali；下文给出直接的逐尺度误差，允许极限剩余因子依赖子列与 $t$。[mod-$\phi$ 正常区与精密偏差](https://arxiv.org/abs/1304.2934) · [本单元的分量实验](poisson-component.md)

## 普通实场下的原始自旋分布

实际零场正 Ising 源的 Lee–Yang 乘积写作 $M(z)=e^{g z^2/2}\prod_j(1+c_jz^2)$，其中 $g\ge0$、$c_j>0$、$g+2\sum c_j=1$、$12\sum c_j^2=d$。在固定半径耗尽自由盒后该乘积及系数恒等式仍适用。设 $m=K'(h)$、$v=K''(h)$，让 $\mathbb P_h$ 表示 $e^{hY}/M(h)$ 的普通实场律。对全部实 $b,h$，

$$
 \left|\frac{M(h+\mathrm ib)}{M(h)}\right|
       \le \exp[-vb^2/2+db^4/24],\qquad
 0\le1-v\le dh^2/2,\quad 0\le h-m\le dh^3/6\quad(h\ge0). \tag{2}
$$

确实，单因子的模平方比为 $1-v_j b^2+c_j^2b^4/(1+c_jh^2)^2$，其中 $v_j=2c_j(1-c_jh^2)/(1+c_jh^2)^2$。用 $\log x\le x-1$ 求和并加入高斯因子得第一式。后两式来自 $h-m=2h^3\sum_j c_j^2/(1+c_jh^2)$ 和 $1-v=2h^2\sum_j c_j^2(3+c_jh^2)/(1+c_jh^2)^2$。[正探针的原始 Lee–Yang 乘积](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md)

沿 $d\to0$，普通实场下有一致的 Kolmogorov 估计

$$
 \sup_{|h|\le d^{-1/2}}
 d_{\rm K}\big(\mathcal L_h(Y),N(m,v)\big)\le C\sqrt d . \tag{3}
$$

在该实场区间 $v\ge1/2$。所有零点的虚部绝对值至少为 $(d/12)^{-1/4}$。在 $|\operatorname{Im}z|\le\tfrac12(d/12)^{-1/4}$，对每个 $\log(1+c_jz^2)$ 以两个零点的对数和求三阶导数，绝对值至多 $C c_j^{3/2}$。Cauchy–Schwarz 给 $\sum c_j^{3/2}\le (\sum c_j)^{1/2}(\sum c_j^2)^{1/2}\le C\sqrt d$，对任意实部一致。于是中心化对数特征函数在 $|b|\le c d^{-1/4}$ 等于 $-vb^2/2+O(\sqrt d\,|b|^3)$。该区间的两特征函数之差至多 $C\sqrt d\,|b|^3e^{-c'b^2}$。对 $c d^{-1/4}<|b|\le c''d^{-1/2}$，由 (2) 两特征函数的模均至多 $e^{-c'b^2}$。在 Esseen 平滑不等式中积分特征函数之差除以 $|b|$，截于 $c''d^{-1/2}$，正态密度一致有界，积分和截止余项合计 $O(\sqrt d)$。这一步直接控制原倾斜自旋的分布函数。

## 零场尾概率的过渡高度

对于 $h\ge0$，令 $L_h=E_h[e^{-h(Y-h)}\mathbf1_{Y\ge h}]$、$L_0^{\rm G}(h)=\int_0^\infty e^{-hx}\phi(x)\,dx=e^{h^2/2}\bar\Phi(h)\asymp(1+h)^{-1}$。换测度给零场尾比 $e^{-\Delta(h)}L_h/L_0^{\rm G}(h)$。权函数的总变差至多二，故在 (3) 的范围内

$$
 \left|L_h-\int_0^\infty e^{-hx}\phi_v(x+h-m)\,dx\right|\le C\sqrt d , \tag{4}
$$

其中 $\phi_v$ 为 $N(0,v)$ 的密度。该界对原子取任一种开闭端点均成立。若 $0\le h\le T d^{-1/4}$，(2) 给 $|h-m|\le C_T d^{1/4}$、$|1-v|\le C_T\sqrt d$。对 $h\ge1$，正态密度对平移和方差的导数有一致上界，在 (4) 积分后，替换为 $L_0^{\rm G}(h)$ 的误差至多 $C_Td^{1/4}/h$。对 $h\le1$ 则可用两正态律的全变差上界。以 $L_0^{\rm G}$ 相除即得 (1)，其误差对整个 $0\le h\le T d^{-1/4}$ 一致。

写 $\psi(x)=x-\log(1+x)$。由乘积、$c_j\le\sqrt{d/12}$ 及 $\psi(x)/x^2$ 递减，

$$
 \psi(h^2\sqrt{d/12})\le\Delta(h)=\sum_j\psi(c_jh^2)\le dh^4/24 . \tag{5}
$$

所以 $h d^{1/4}\to0$ 时尾比趋一，$h d^{1/4}\to\infty$ 时尾比趋零。后一结论在 $h\le d^{-1/2}$ 由 (4) 及 $v\ge1/2$ 给 $L_h/L_0^{\rm G}(h)\le C(1+h\sqrt d)$；在 $h>d^{-1/2}$ 用 $L_h\le1$，此时 (5) 给 $\Delta(h)\ge c h^2\sqrt d\ge c h$ 于充分大高度，吸收 $C(1+h)$。这也包括 $h$ 已过自旋支撑端点的情形。

有限图的格点原子可以实际达到 (1) 的端点误差量级。取 $n=m^4$ 枚独立对称自旋，以 $n^{-1/2}$ 归一，此时 $d=2/n$，$h=m=2^{1/4}d^{-1/4}$ 恰为一个磁化原子。由 $K(m)=m^4\log\cosh(1/m)=m^2/2-1/12+O(m^{-2})$，并对二项质量 $2^{-n}\binom{n}{(n+m^3)/2}$ 应用 Stirling 展开，得 $\mathbb P(Y=m)=(2/\sqrt n)\phi(m)e^{-1/12}[1+O(m^{-2})]$。故 $\mathbb P(Y\ge m)$ 与 $\mathbb P(Y>m)$ 相差 $[2/m+O(m^{-3})]\bar\Phi(m)e^{-\Delta(m)}$。在一般铁磁有限图上，同时适用于两种端点的 (1) 确实需要容许 $d^{1/4}$ 阶相对误差。

给定 $0<\eta<1$，可直接从真实尾律读取第一个阈值

$$
 H_R(\eta)=\inf\{h\ge1:\ \mathbb P(Y_R\ge h)\le(1-\eta)\bar\Phi(h)\},\qquad
 c_\eta d^{-1/4}\le H_R(\eta)\le C_\eta d^{-1/4}. \tag{6}
$$

对于小 $d$，先取小的固定 $t$，在 $1\le h\le t d^{-1/4}$ 用 (1)、(5) 的上界。再取大的固定 $t$，在 $h=t d^{-1/4}$ 用 (5) 的下界，得 (6)。对于有固定正下界的 $d$，阈值至少一，而 $C(1+h)e^{-\psi(h^2\sqrt{d/12})}$ 在某个固定大 $h$ 已小于 $1-\eta$，故扩大常数可覆盖全部 $0<d\le2$。证明允许实际尾比跨过阈值多次。于是 (6) 给出了从原尾分布检查 $\limsup_R D_R>0$ 的等价实验。

## 从一次磁化尾读出图碰撞的信息

取 $h=t d^{-1/4}$。以 $s_i=\tanh(h a_i)$ 采样原[带场奇边分量与独立泊松分量](poisson-component.md)，记 $\mathcal C$ 为至少两粒泊松分量相遇，$a_*=\max a_i$。该稿 (4)–(5) 给 $\Pi_s(\mathcal C^c)\le e^{-\Delta(h)+O(h^4a_*^2)}$。相同探针满足 $a_*^2/d\le C_\varphi/\chi_R\to0$，代入 (1) 得

$$
 \Pi_s(\mathcal C^c)\le [1+O_t(d^{1/4}+a_*^2/d)]
              \frac{\mathbb P(Y_R\ge h)}{\bar\Phi(h)} . \tag{7}
$$

该比较给无碰撞概率的单侧上界。对碰撞形状还有一个由**单个高度**检验的充分条件。设

$$
 E_R(t)=\log\frac{\mathbb P(Y_R\ge td^{-1/4})}{\bar\Phi(td^{-1/4})}+t^4/24 .
$$

对小 $d$，(1) 使该对数有定义。因 $x^2/2-\psi(x)=\int_0^x u^2/(1+u)\,du$，在 $0\le x\le t^2/\sqrt{12}$ 时该量被两个只依 $t$ 的正常数倍 $x^3$ 夹住。使用 $\kappa_6(Y)=240\sum_jc_j^3$，得到

$$
 c_t\,\frac{\kappa_6(Y)}{d^{3/2}}-C_t d^{1/4}
 \le E_R(t)\le C_t\,\frac{\kappa_6(Y)}{d^{3/2}}+C_t d^{1/4}. \tag{8}
$$

故 (1) 的尾比在任意一个固定 $t>0$ 趋于 $e^{-t^4/24}$，当且仅当 $\kappa_6(Y)=o(d^{3/2})$，并且此时每个固定 $t>0$ 都有同一形式。它还推出原图的首次碰撞时间按 $\theta^{-1/2}$ 缩放后收敛至 Rayleigh 律，$\theta$ 为两粒按原磁源权抽取的不同端点原生奇边分量直接相遇概率。定量地，令 $m=\lfloor u/\sqrt\theta\rfloor$、$u>0$ 固定，$N_m$ 为前 $m$ 粒的相遇无序对数。原图的三粒星形相遇概率 $\xi$ 至多 $\kappa_6(Y)/(15p^3)$，$p=1-\sum a_i^2\to1$，且 $\theta\asymp d$。Chen–Stein 的共享粒子依赖界乘上 $m^3(\theta^2+\xi)$ 的尺度，得

$$
 d_{\rm TV}\big(\mathcal L(N_m),\operatorname{Pois}(\tbinom m2\theta)\big)
 \le C_{t,u}\big([E_R(t)]_++d^{1/4}\big). \tag{9}
$$

因此在碰撞时间尺度上非泊松偏差若保持为正，原尾比也必须超出纯四阶尾曲线一个固定量。由 (8)–(9) 得到的方向不要求逆向用全部六阶累积量下盖共享顶点的三粒相遇。[六阶删域预算、星形相遇及 Chen–Stein，(3)、(6)](native-star.md)

## 真实单翻转响应端点的窄箱

设 $Y^\star$ 为原方差一自旋磁化的零偏分布，定义为 $E g'(Y^\star)=E[Yg(Y)]$。它的一个密度版本为 $p^*(x)=E[Y\mathbf1_{Y>x}]$，可直接对指数积分或紧支撑测试的原函数取期望验证。原热浴响应测度中用非负 Poisson 方程梯度选一次翻转，在两个磁化端点之间均匀插值，所得恰为 $Y^\star$，且插值距任一端点至多 $2a_*$。另一种 FK 整簇插值有相同标量零偏律，其步长由整个被选簇的磁化质量决定。[热浴权与单翻转插值 (S12)、(S17)–(S18)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md) · [FK 插值与两种端点 (C10)–(C16)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-stein.md) · [Goldstein–Reinert，定义 1.1 与引理 2.1](https://arxiv.org/abs/math/0510619)

在 $1\le h\le T d^{-1/4}$，

$$
                  p^*(h)=\phi(h)e^{-\Delta(h)}[1+O_T(d^{1/4})]. \tag{10}
$$

将零偏密度换到实场 $h$ 后，须对 $Y-h$ 积分 $(h+x)e^{-hx}\mathbf1_{x>0}$，外乘 $e^{K(h)-h^2}$。权函数总变差至多 $2h$，故 (3) 付 $O(h\sqrt d)$。换回以零为均值、单位方差的高斯的误差至多 $C(|1-v|+|h-m|)\int_0^\infty(h+x)e^{-hx}\,dx=O_T(d^{1/4})$。此高斯积分恰为 $\phi(0)$，由 $-(e^{-hx}\phi(x))'=(h+x)e^{-hx}\phi(x)$ 得出。这证明 (10)，允许 $h$ 本身落在原自旋原子处。

固定 $t>0$、$h=t d^{-1/4}$，取 $a_*\ll\ell\ll1/h$。两种热浴 Palm 端点 $\widehat Y$ 分别都满足

$$
 \mathbb P_{\rm HB}(\widehat Y\in[h,h+\ell])
 =\ell\,\phi(h)e^{-\Delta(h)}
  [1+O_t(d^{1/4}+h\ell+a_*/\ell)]. \tag{11}
$$

因为 $\Delta'(x)=x-K'(x)=O_t(d^{1/4})$ 在这一区间及其 $2a_*$ 邻域上成立，(10) 的密度在该区间内只有 $O_t(d^{1/4}+h\ell)$ 的相对变化。用区间两侧各扩大、缩小 $2a_*$ 的零偏概率夹住任一端点，即得 (11)。这种 $\ell$ 存在，因为 $a_*^2/d\to0$。端点的构形按真实热浴响应权抽取。对原始零场磁化本身，按 (3) 在同一实场处理 $[h,h+\ell]$，两次分布函数付 $O(\sqrt d)$，再以 $e^{-hx}=1+O(h\ell)$ 去掉区间内的换测度因子，给相同主项、相对误差 $O_t(d^{1/4}+h\ell+\sqrt d/\ell)$，此结论适用于 $\sqrt d\ll\ell\ll1/h$。

这些稀有尾、窄箱与图计数均可在无附加高斯读数的原模型上检验。要用 (6) 完成非高斯子列命题，仍需独立得到一串尺度上的有界尾阈值；(1) 描述了该阈值随假设趋零的 Binder 缺口向外移动的速度。

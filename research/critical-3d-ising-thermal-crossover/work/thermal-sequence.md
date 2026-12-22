# 在同一列温度保留磁响应和热斜率

只假设平方边际分支 $p_*=3/2$。写 $v=\chi(\beta)$、$D=-m_\beta'''(0)$、$D_6=m_\beta^{(5)}(0)$、$h_b=(6v/D)^{1/2}$、$M=3vD_6/(10D^2)$，并记 $f_\beta(h)=m_\beta(h)/h$。存在同一列真实高温态 $\beta_j\uparrow\beta_c$，使每个固定 $u\ge0$ 均有
$$
 \liminf_j \frac{f_{\beta_j}(\sqrt u\,h_b)}v\ \ge\
 \Phi(u)=
 \begin{cases}
 (1+u)^{-1},&0\le u\le1/2,\\[1mm]
 2^{2/3}/(3u^{1/3}),&u\ge1/2,
 \end{cases}
 \qquad
 \liminf_j\frac{(\partial_\beta f_\beta)(\sqrt u\,h_b)}{\chi'}\ge e^{-4u}.
 \tag{1}
$$
所有热导数都先固定实场再求值。特别是 $f_{\beta_j}(2h_b)/v$ 的下极限至少 $1/3$，并且
$$
                 \liminf_j M\ \ge\ \tfrac54.                         \tag{2}
$$
将整段温度的热响应一起比较，末节 (5) 进一步给 $\liminf_j M\ge [2\log(16/11)]^{-1}>4/3$。因此本列上按磁化率加权的零点逆平方除以本身均值后的方差，下极限严格超过 $1/3$。这里的实场以本温度三次响应为单位；其与入口 $h_0$ 的比值仍是 $\sqrt{6/A}$。

## 同时选择斜率与此前的温度

用 $v$ 参数化高温态，$x=\log v$，置 $b(x)=\log D(\beta(e^x))$。四点反泡下界与树图上界给 $c v^4/B_\beta\le D\le C v^4$。在平方边际分支 $B_\beta=v^{o(1)}$，故 $b(x)/x\to4$。高温态的导数可由亚临界解析性取得，$\chi'>0$。[原四点界](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md) · [端点热幂次](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

固定 $0<\epsilon<1$，在某个固定 $x_0>0$ 以后看 $k(x)=b(x)-(4-\epsilon)x$。因 $k(x)/x\to\epsilon$，可取其首次到达任意充分高新水平的时刻，导数非负。若当时 $k'>2\epsilon$，接着走到 $k'$ 首次降至 $2\epsilon$ 的时刻。该时刻存在，否则渐近斜率至少 $2\epsilon$；走过的这段上 $k$ 一直增加。故有任意大的 $x$ 同时满足 $k(x)=\max_{[x_0,x]}k$、$0\le k'(x)\le2\epsilon$。令 $\epsilon_j\downarrow0$ 并递增选 $x_j\to\infty$，便在 $v=e^{x_j}$ 得到
$$
  b'(x_j)\longrightarrow4,\qquad
  D(\beta(v/s))\le s^{-4+\epsilon_j}D(\beta(v))
        \quad(1\le s\le v e^{-x_0}).                                 \tag{3}
$$

较高温度的 Lee–Yang Jensen 界给
$f_{\beta(v/s)}(h)\ge (v/s)/(1+h^2/h_b(v/s)^2)$。
由 (3)，$h_b(v/s)^2/h_b(v)^2\ge s^{3-\epsilon_j}$。在固定实场增加耦合只会增加磁化，故对每个固定 $s\ge1$，(1) 第一项的左边至少是 $s^{-1}/(1+u s^{-3})$。其最大值取在 $s=\max(1,(2u)^{1/3})$，给出 $\Phi$。由 (3) 对每个允许的 $s$ 同时成立，此处各个 $u$ 共用同一列。

在本温度按 $2y^{-2}\,d\mathfrak n_\beta(y)/v$ 抽 Lee–Yang 纵坐标 $y$，写 $T=h_b^2/y^2$。有 $ET=1$、$ET^2=M$、$f_\beta(\sqrt u\,h_b)/v=E[(1+uT)^{-1}]$。由以 $T$ 加权的概率律及 Jensen，
$$
 1-\frac{f_\beta(\sqrt u\,h_b)}v
       =u\,E\left[\frac T{1+uT}\right]\ \ge\ \frac u{1+uM}.
$$
取 $u=4$，用 $\Phi(4)=1/3$ 得 (2)。更一般地，对每个固定 $R\ge1$，在 $y<Rh_b$ 上有 $(1+uT)^{-1}\le(1+u/R^2)^{-1}$。取 $u=8R^3$ 并用 (1)，得到同一列的磁化率权尾界
$$
       \liminf_j\Pr(y\ge R h_b)
          \ \ge\ \frac{2^{-1/3}}{3R}-\frac1{1+8R}
          \ \ge\ \frac1{8R}.
$$
这里首先固定 $R$ 再取温度极限。若 $s_\delta$ 是 $f_\beta(s_\delta)=\delta v$ 的实场，则对固定 $0<\delta<2/3$，(1) 及 $f$ 的单调性给 $\liminf_j s_\delta/h_b\ge 2/(3\delta)^{3/2}$。例如半值场至少为 $(\sqrt{32/27}-o(1))h_b$。[原 Lee–Yang 矩与实场公式](first-turn.md)

## 热导数与邻键的六点响应

写 $a_\beta(y)=(\partial_\beta f_\beta)(\sqrt y)$。逐键完全单调性给 $a_\beta(y)/\chi'$ 为概率测度的 Laplace 变换。具体地，先在有限图上将耦合导数相加并积分，则任意两温度的增量关于 $y$ 完全单调；固定这两温度取自由盒极限，再将温差商取到零。完全单调函数的正点逐点极限仍完全单调。高温解析性给 $a_\beta(0)=\chi'$、$a_\beta'(0)=-D'/6$，因而归一化 Laplace 测度的一阶矩为 $D'/(6\chi')$。于是
$$
 \frac{a_\beta(u h_b^2)}{\chi'}
     \ \ge\ \exp\!\left(-u\frac{vD'}{D\chi'}\right)
     =\exp[-u b'(x)] .
$$
用 (3) 得 (1) 第二项。相应的热导数初始曲率尺度 $(6\chi'/D')^{1/2}$ 在同一列上是 $(1/2+o(1))h_b$。[逐键完全单调性 (7)](free-cube-turn.md)

固定一个最近邻 $e$，取 $K_6(e)=\sum_{i,j,k,l}u_6(0,e,i,j,k,l)$，含重复站点。每站压强满足 $\partial_\beta p=3\langle\sigma_0\sigma_e\rangle_h$。右侧写成邻站截断二点加 $m(h)^2$ 后，对均匀场取四阶导数再令 $h=0$。截断二点产生 $K_6(e)$，而 $m(h)^2$ 给 $-8vD$，故
$$
 \frac{K_6(e)}{vD}=8-\frac{D'}{3vD}
             =8-\frac13\frac{\chi'}{\chi^2}\,b'(x).
$$
固定亚临界温度即可通过场导数求和，或先在周期盒求取压强导数再取热力学极限。三维原模型有 $\chi'/\chi^2\to0$，配合 (3) 给同一列上的 $K_6(e)/(vD)\to8$。该极限也对以 $x=\log\chi$ 取平均的密度一成立：逐键完全单调性给 $b'\ge0$，而任意固定起点到 $X$ 的 $b'$ 平均趋于 4；在尾部以上确界控制 $\chi'/\chi^2$ 即可。[邻根热斜率的极限](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

## 温度增量给出的凸函数不等式

仍取 (3) 的同一温度列。在前述按磁化率抽取的零点律下，$T=h_b^2/y^2$、$ET=1$，独立取均值一的指数变量 $E_1$。对每个 Lipschitz 凸函数 $\varphi$，
$$
 \liminf_j \mathbb E_{\beta_j}\varphi(T E_1)
                 \ \ge\ \int_0^1\varphi(4s^3)\,ds.                    \tag{4}
$$
左侧来自真实零点律，因为 $F_j(u)=f_{\beta_j}(\sqrt u\,h_b)/v$ 正是 $T E_1$ 的 Laplace 变换。特别地，$\liminf_j F_j(u)\ge\int_0^1 e^{-4u s^3}ds$。

证明使用整段温度的实场增量。把 $[0,1]$ 等分成 $n$ 段，分点 $s_i=i/n$ 对应磁化率 $v s_i$。固定 $n$ 后取 $j$ 足够大，所有正分点都对应真实高温态。从第一个分点起，按次序取 $f_{\beta(vs_1)}$ 以及相邻两态的 $f$ 差，并统一以 $\sqrt u\,h_b(v)$ 为场。各项关于 $u$ 完全单调，归一后都是 Laplace 变换。每项在 $u=0$ 的值为 $v/n$。从原点的一次导数读出第 $i$ 个概率律的均值为
$$
 d_i=n\,[D(\beta(vs_i))-D(\beta(vs_{i-1}))]/D(\beta(v)),
$$
第一段只在此记号中将最左端数值置零。由可加性和变换唯一性，$T E_1$ 的实际分布是这 $n$ 个概率律的等权混合。

置 $a_i=n(s_i^4-s_{i-1}^4)$。式 (3) 说明 $\sum_{i\le k}(d_i-a_i)/n\le s_k^{4-\epsilon_j}-s_k^4=o(1)$，在 $k=n$ 恰好为零。先在每个概率律上对 $\varphi$ 作 Jensen，再用其在 $a_i$ 的支撑线。因为 $a_i$ 增加，所取左导数也增加；对支撑线的线性误差分部求和，其下界为 $-2\operatorname{Lip}(\varphi)o(1)$。于是下极限至少为 $n^{-1}\sum_i\varphi(a_i)$。令 $n\to\infty$ 即得 (4)。

此不等式对六阶矩给出比 (2) 更强的常数。取 $0<t\le1$，以 $\varphi(x)=(x-t)_+$ 代入 (4)。右侧等于
$$
 H(t)=1-t+\tfrac34 t(t/4)^{1/3}.
$$
左边在每个温度为 $\mathbb E[T e^{-t/T}]$，也就是在以 $T$ 加权的概率律中求 $q(T)=e^{-t/T}$ 的期望。在 $0\le x\le t$ 上取直线 $x/(e t)$，在 $x\ge t$ 上取 $q(x)$，得到 $q$ 的凹上盖：$q(x)/x$ 在 $t$ 最大，$q''(x)\le0$ 于 $x\ge t$，两段在 $t$ 处切向相接。该加权律的均值 $M\ge1\ge t$，用 Jensen 即得 $\mathbb E[T e^{-t/T}]\le e^{-t/M}$。因此
$$
 \liminf_j M\ge \sup_{0<t\le1}\frac{t}{-\log H(t)}
 \ \ge\ \frac{1}{2\log(16/11)}\ >\ \frac43.                         \tag{5}
$$
最后只取 $t=1/2$；$e^{3/8}>16/11$ 可由指数级数直接核对。这给出同一列上按磁化率加权的零点逆平方的归一方差严格超过 $1/3$ 的下极限。

# 三个轴向间距的转移谱门槛

在三维最近邻、零场、精确临界的无限自由态中记 $q(r)=G(re_1)$，$\chi_R=\sum_{\|x\|_\infty\le R}G(x)$。以下择一结论只使用原格轴向二点，不需要预先识别任何切向场。第一支为存在固定二幂 $K$ 使 $\liminf_{R\to\infty}\chi_{KR}/\chi_R>K^{3/2}$。若第一支失败，则存在固定 $i\in\{1,2\}$ 和一列 $R=2^n\to\infty$，使原格相对 Schur 余量满足

$$
 \liminf_R\left[1-\frac{q((i+1)R)^2}{q(iR)q((i+2)R)}\right]
 \ \ge\ 1-\left(\frac{i(i+2)}{(i+1)^2}\right)^{3/2}. \tag{1}
$$

由洛伦兹单元尚待独立复核的一倍率条件定理，第一支给出非高斯子列。因此假设所有场切向高斯，(1) 就是必须在原模型中出现的分离谱信号。[一倍率条件定理](../../critical-3d-ising-lorentzian/work/stieltjes-four-leg-growth.md)

## 三个倍径排除各尺度的单质量传播

写 $Q_n=2^n q(2^n)>0$、$a_n=Q_n/Q_{n+1}$ 及

$$
      B_n=\frac{Q_n^2Q_{n+2}}{Q_{n+1}^3}
         =\frac{a_n^2}{a_{n+1}}.
$$

先证 $\limsup B_n<\sqrt2$ 蕴含择一的第一支。取 $\max(1,\limsup B_n)<b<\sqrt2$，使尾部 $B_n\le b$。若尾部某个 $n$ 有 $a_n>b$，递推给

$$
 \log(a_{n+j}/b)\ge2^j\log(a_n/b),\qquad
 Q_{n+m}\le Q_n\, b^{-m}\exp[-(2^m-1)\log(a_n/b)] .
$$

于是 $q(2^{n+m})$ 按格距指数衰减，轴向单调性把它延伸至全部足够大的半径。这和临界轴向最慢指数 $p_*=\liminf_r[-\log q(r)]/\log r\le3/2$ 矛盾。此处只需 $p_*<\infty$。[原格反射不等式及其推论](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md) · [Duminil-Copin–Panis 原文](https://arxiv.org/html/2404.05700v2#S1)

故尾部 $a_n\le b$，从而 $q(2^{n+1})\ge q(2^n)/(2b)$。令 $p=\log_2(2b)<3/2$。对充分大的二幂 $R$，有 $\chi_R\asymp R^3 q(R)$。下界只需在半径 $R$ 的 $\ell^1$ 球内应用 Messager–Miracle-Solé 比较 $G(x)\ge q(\|x\|_1)$。上界用 $G(x)\le q(\|x\|_\infty)$，依半径 $2^{-j}R$ 向内求和，各壳至多付 $C R^3 q(R)2^{-j(3-p)}$。有限个小半径的质量可吸收，因为 $R^3q(R)\gtrsim R^{3-p}$。因此对任一固定二幂 $K=2^m$，任意整数 $2^n\le R<2^{n+1}$ 有

$$
 \frac{\chi_{KR}}{\chi_R}\ge \frac{\chi_{2^{n+m}}}{\chi_{2^{n+1}}}
                 \ge c\,2^{(m-1)(3-p)}
$$

对充分大的 $n$ 成立，$c$ 与 $m,n$ 无关。因 $3-p>3/2$，固定足够大的 $m$ 即得所需的严格增长。由逆否命题，第一支失败时 $\limsup B_n\ge\sqrt2$。整个标量递推允许轴向增量在相邻尺度突变。

## 原格 Schur 余量

令

$$
 h_i(R)=\frac{q(iR)q((i+2)R)}{q((i+1)R)^2},\qquad
 f_i=\frac{(i+1)^2}{i(i+2)},\qquad i=1,2.
$$

有 $h_i\ge1$。在时间轴的正转移表示中，以 $v=Z_0\Omega$ 表示单自旋，$q(j)=\langle v,T^jv\rangle$，所以 $1-1/h_i$ 是将 $T^{iR/2+R}v$ 投影到 $T^{iR/2}v$ 的张成后，余向量的平方范数除以投影前平方范数。二幂 $R\ge2$ 时所用时间都是整数。无限体积表达亦可直接由原二点反射的 Gram 矩阵取极限。[原转移的微观谱表示](../../critical-3d-ising-lorentzian/work/one-step-bond.md)

直接消去共同因子，得到

$$
 B_n=\left(\frac{h_1(R)}{f_1}\right)^2
          \frac{h_2(R)}{f_2},\qquad R=2^n,\qquad f_1^2f_2=2 .
$$

当 $\limsup B_n\ge\sqrt2$ 时，必有 $\limsup_n\max_{i=1,2}\log h_i(2^n)/\log f_i\ge3/2$。在有限个 $i$ 中固定一支再取子列即得 (1)。三个轴向间距都严格正。对三维单质量 Yukawa 协方差 $q(r)=A e^{-mr}/r$，任意 $A>0,m\ge0$ 都给 $h_i=f_i$。任意附加原点接触质量对这三个间距没有贡献。因而 (1) 的有界余量相对单质量读数至少多出

$$
       f_i^{-1}-f_i^{-3/2}\ \ge\
       \frac89-\left(\frac89\right)^{3/2}>0.0508 .
$$

此处保留点自旋对各横动量的积分，它本身使三维单质量读数 $1-f_i^{-1}$ 为正。$\sqrt2$ 和 (1) 的 $3/2$ 在标量对照 $q(r)=r^{-3/2}$ 上分别精确达到，四维临界自由场的径向基准需相应换维。

## 磁化场规范下的幅度

式 (1) 比较两个各自归一为单位范数的真实转移态。一个固定的连续三维 Gaussian 协方差可使全部超过单质量门槛的窗口都落在块方差规范下磁腿趋零的尺度。取 $s_1>2$、$s_{j+1}=s_j^\alpha$、$1<\alpha<2$、$w_j=s_j^{-1/2}$，定义

$$
          C(r)=\frac1r\sum_{j\ge1}w_j e^{-r/s_j},\qquad
          \chi_R^C=\int_{[-R,R]^3}C(|x|)\,dx.
$$

这是正质量谱 Gaussian 场，原协方差没有附加接触项。此处借用旧仓稀疏质量谱的构造，取到 $p_*=3/2$ 以考察上述门槛及分离磁腿的相对幅度。[原稀疏质量谱与易感率平台](../../critical-3d-ising-lorentzian/work/directed-magnetic-layer.md)

设 $s_j\le R<s_{j+1}$，记 $x=R/s_j$、$y=R/s_{j+1}$、$\eta=w_{j+1}/w_j$。对 $1\le t\le4$ 一致有

$$
   \frac{tR\,C(tR)}{w_j}=e^{-tx}+\eta e^{-ty}+o(\eta).
$$

更重各项之和至多 $\sum_{\ell<j}w_\ell\,e^{-s_j/s_{j-1}}/w_j=o(\eta)$，更轻各项之和由 $\sum_{\ell>j+1}w_\ell/w_j=o(\eta)$ 支付。因此 $r C(r)\le C' r^{-1/2}$，因为 $x^{1/2}e^{-x}$ 有界、$y\le1$，而在 $r=s_j$ 有 $r C(r)\ge e^{-1}r^{-1/2}$。最慢指数恰为 $3/2$。

在 $R=s_j\eta^{-1/4}$，第 $j$ 项在方盒内的积分渐近于其总积分 $4\pi w_js_j^2$。更重项的总积分为 $o(w_js_j^2)$，更轻各项的盒内积分为 $O(w_{j+1}R^2)=o(w_js_j^2)$。同样的式子对每个固定 $KR$ 都成立，故此协方差对每个 $K>1$ 都有易感率比趋一的子列。还可在区间 $[s_j\log(1/\eta)/3,\,2s_j\log(1/\eta)/3]$ 中取二幂 $R$。写 $x=z\log(1/\eta)$，则 $1/3\le z\le2/3$、$y\to0$，上述三项的比给 $B\asymp\eta^{2z+1-3\min(2z,1)}\to\infty$。

反过来，固定 $d>0$，考察满足 $R^3C(R)/\chi_R^C\ge d$ 的任意趋无穷尺度。第 $j,j+1$ 两项给

$$
 \chi_R^C\ge c\,w_js_j^2(1+x^2\eta),\qquad
 d\le C'\frac{x^2(e^{-x}+\eta)}{1+x^2\eta}.
$$

若 $x$ 有界，$[R,4R]$ 内第 $j$ 枚 Yukawa 核相对占比趋一。若 $x\to\infty$，第二式迫使 $x^2\eta$ 有正下界，此时 $e^{-x}=o(\eta)$，而 $e^{-ty}\ge e^{-4}$，故第 $j+1$ 枚核在同一窗口相对占比趋一。由子列判据，所有满足该幅度条件的尺度均有 $h_i/f_i\to1$、$B\to1$。因此即便从同一条无接触的临界型正谱轨道选择记录，单靠质量谱与轴向 Schur 余量仍容许超额全部出现在弱磁腿上。要把它送入固定宏观四点，仍需原 Ising 信息支付这项幅度，或直接控制全高斯反设下的相对余量。

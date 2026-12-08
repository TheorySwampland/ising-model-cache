# 最小非唯一秩的两种质量谱

记 $G_n=\langle\sigma_0\sigma_{ne_1}\rangle$，$h_n=nG_n$。$\mathcal K$ 是实际场切线的全部单位轴距归一轴核 $q(r)=rC(re_1)/C(e_1)$，也是 $h_{\lfloor Rr\rfloor}/h_{\lfloor R\rfloor}$ 的全部局部一致极限。$q\mapsto q(e^t\cdot)/q(e^t)$ 保持 $\mathcal K$。本篇使用的原格输入及指数多项式表示见[有限维质量谱](finite-dimensional-mass-spectrum.md)。

若 $V=\operatorname{span}_{\mathbb R}\{q(e^t):q\in\mathcal K\}$ 有限维，则其维数 $m$ **必为奇数**。$m=1$ 给唯一协方差。最小非唯一秩 $m=3$ 时只有两种可能。在两种情形中 $a=p_*-1\in(0,1/2]$；任一非纯核的全部伸缩都是实际切线。

## 常频块决定奇偶

已有结果给 $F_q(t)=e^{at}q(e^t)=\sum_\omega e^{i\omega t}P_{q,\omega}(t)$，最高非零次数 $j(q)$ 是偶数。其首项 $t^{j(q)} B_q(t)$ 中，非零的实三角多项式 $B_q$ 处处非负：通过共同近周期可把任一点的值带到趋于正无穷的序列，再用 $F_q>0$。因此 $B_q$ 的零频率系数严格为正。确实，其均值若为零，由 $0\le B_q^2\le\|B_q\|_\infty B_q$ 可知其均方也为零，与非零的有限 Fourier 系数矛盾。特别地，每个核的最高次必也出现在常频块。

取 $J=\max_q j(q)$。有限维平移空间经复化后每一频率的维数均为其最大多项式次数加一。对此可用微分生成元的广义谱投影分离各频率，再逐次求导得到该频率的所有低次单项式；一个频率的标量指数多项式并无第二份线性独立的同次单项式。于是常频块恰有 $J+1$ 维，是奇数，而每对非零共轭频率共占偶数维。这证明 $m$ 为奇数。

另有一条秩与齐次切线的约束。若某核达到 $j>0$，且 $B_q$ 为常数，则该核在正、负两端的全部归一伸缩均趋于 $r^{-a}$。若 $B_q$ 非恒定，至少一对非零共轭频率也要达到次数 $j$，于是 $m\ge3(j+1)$。所以**完全没有齐次协方差切线**时，任何正的最高次数 $j$ 都要求 $m\ge3(j+1)$。例如边际核的平方积分若出现五次对数且 $m<9$，必同时有另一条齐次边际切线。$m\le7$ 且无齐次切线时，全部核只含有限个纯三角频率。这些频率有共同近周期：对每个 $\epsilon>0$，在相对稠密的一组 $t$ 上有
$$
  \limsup_{R\to\infty}
    \left|e^{at}\frac{h_{\lfloor e^tR\rfloor}}{h_{\lfloor R\rfloor}}-1\right|
       \le\epsilon .
$$
因所有 $F_q(0)=1$，只须让每个 $e^{i\omega t}$ 接近一；系数在紧集 $\mathcal K$ 上一致有界。相对稠密性来自有限维环面上单参数旋转的紧轨道闭包。这里先固定共同近周期 $t$，再令原尺度趋于无穷。

## 秩三的单频分支

此时存在共同 $\omega>0$。每条轴核均形如
$$
 q(r)=r^{-a}\frac{1+\rho\cos(\omega\log r+\phi)}
                         {1+\rho\cos\phi},\qquad
 0\le\rho\le\frac{|\Gamma(a+i\omega)|}{\Gamma(a)}<1 .             \tag{1}
$$
因非负首项有正常频，此形式来自一个常频和一对简单频率。幅度界使用真正的质量谱正性：单位轴距校准以前，$r^{-a}[1+\rho\cos(\omega\log r+\phi)]$ 的逆 Laplace 密度为
$$
 m_0^{a-1}\left[\Gamma(a)^{-1}
       +\rho\operatorname{Re}
        \frac{e^{i\phi}e^{-i\omega\log m_0}}{\Gamma(a-i\omega)}\right].
$$
当 $m_0$ 扫过正轴，括号内的相位扫过整圆，故 (1) 正是密度非负的界。严格的小于一由 Gamma 积分的严格三角不等式得到。这是对正质量谱的精确界，未断言原格实现任意允许幅度。

非唯一性保证有实际 $\rho>0$；在此幅度，伸缩已给出一切相位。记 $\rho_{\max}>0$ 为实际最大幅度。对任意固定 $d>0$，$d^a h_{\lfloor dn\rfloor}/h_n$ 的原格聚点恰为闭区间
$$
 [L-\sqrt{L^2-1},\ L+\sqrt{L^2-1}],\qquad
 L=\frac{1-\rho_{\max}^2\cos(\omega\log d)}{1-\rho_{\max}^2}.    \tag{2}
$$
确实，在固定幅度上令 $v=\omega\log d$，比值 $x$ 出现当且仅当 $|1-x|\le\rho\sqrt{1+x^2-2x\cos v}$，解二次不等式即 (2)，各幅度所得区间依幅度嵌套。故使 $G_{\lfloor dn\rfloor}/G_n$ 收敛的**全部**倍率正是 $d=\exp(2\pi k/\omega)$，$k\in\mathbb Z$，相应极限为 $d^{-1-a}$。

## 秩三的二次分支

余下可能只有一个长度三的常频块。纯核为 $r^{-a}$；每个非纯核必形如
$$
 q(r)=r^{-a}\frac{(\log r-u)^2+v}{u^2+v},
               \qquad v\ge\psi_1(a),                                \tag{3}
$$
其中 $\psi=(\log\Gamma)'$，$\psi_1=\psi'$ 是 trigamma 函数。全轴正性先给 $v>0$。若 $M$ 服从 $\mathrm{Gamma}(a,1)$，则 $E\log M=\psi(a)$、$\operatorname{Var}\log M=\psi_1(a)$，由 Gamma 积分的前两阶导数即可验证。因而 (3) 的未倾斜谱密度是
$$
  \frac{m_0^{a-1}}{\Gamma(a)(u^2+v)}
    \left[(\log m_0-\psi(a)+u)^2+v-\psi_1(a)\right].
$$
正质量谱要求且在核层面足以保证 $v\ge\psi_1(a)$。特别在 $p_*=3/2$，有 $v\ge\psi_1(1/2)=\pi^2/2$，最后一式由 $\sum_{k\ge0}(k+1/2)^{-2}$ 得到。

伸缩任意移动中心 $u$ 而保持 $v$。在 $u\to\pm\infty$ 两端，归一核都局部一致趋于 $r^{-a}$，故这里**必有一条实际齐次协方差切线**。同时只需一个非纯核及其所有中心，对每个 $d\ne1$，$h_{\lfloor dn\rfloor}/h_n$ 就有不止一个聚点。还可量化：记 $v_*$ 为所有实际非纯核的宽度下确界。它有正下界，由伸缩先把中心置零再取紧极限可知它达到。对固定 $v$ 变动中心，原格比 $d^a h_{\lfloor dn\rfloor}/h_n$ 的聚点是使
$$
          |1-x|\le \frac{|\log d|}{\sqrt v}\sqrt x
$$
成立的全部 $x>0$；这由关于中心的二次方程的判别式给出，$x=1$ 亦出现。于是全族的聚点由上式取 $v=v_*$ 精确给出。

有限秩的非唯一性仍是假设分支。上述奇偶约束、可收敛倍率及两个谱振幅界都针对实际原格切线，且不要求任一场预先具有连续尺度不变性。

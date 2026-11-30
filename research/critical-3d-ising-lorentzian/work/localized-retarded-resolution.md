# 用固定时间分辨率在类时窗内读出原四盘迟滞

假设原临界轴向二点 $Rq(R)\to A_c>0$。固定四枚横向支撑两两分离的磁盘和任一正长度时窗 $I\Subset(0,\infty)$，其中心时差可以全部严格类时。用同一原模型测得 Wick 减除迟滞部 $\mathcal R_R(s)$，$s>0$。以下是一种只对实际正时间数据作线性积分的固定读数。取 $\lambda=1/100$，令 $K$ 为偶实频率窗 $m(E)=\exp[1-\cosh(\lambda E)]$ 的反 Fourier 变换，约定 $\widehat K=m$。置

$$
 S_R(t)=\int_0^\infty [K(t-s)-K(t+s)]\mathcal R_R(s)\,ds,\qquad
 L_R(I)=\left(\frac1{|I|}\int_I |S_R(t)|^2\,dt\right)^{1/2}.
$$

空间磁盘、时间分辨率和读取 $t$ 的区间均与 $R$ 无关。核有指数小的实时间尾。实际取样时刻 $s$ 仍遍及正半轴，严格类时的是可选的读取中心 $t$。设 $d_R$ 为同样四盘、整数层差 $R$ 的方差归一负四阶累积量。则

$$
 \log^+(1/L_R(I))
 \ \le\ C_I\,d_R^{-1/2}[\log(2+1/d_R)]^2.                       \tag{1}
$$

因此 $\log^+(1/L_R(I))=o(\sqrt{\log R}\,[\log\log R]^2)$；任意固定 $\epsilon>0$ 都有 $R^\epsilon L_R(I)\to\infty$。这一结论只读取迟滞交换子的实系数，无须同时读取 Wightman 实部。原四点的尺度无关下界仍待证明。[四盘原谱、两次收缩和原交换子](separated-retarded-bound.md) · [临界分支上的 $d_R\log R\to\infty$](logarithmic-retarded-contact.md)

## 用有限实时间与有限频率恢复一份读数

写 $D=RH$，令 $\nu$ 为真实偶磁交叉谱减两条原奇谱卷积，变量是 $D$ 的能量。它满足 $\|\nu\|\le C$、$|\nu|([0,x])\le C x^2$ 于 $0<x\le1$，$d=d_R=-\int e^{-E}d\nu(E)>0$，$\mathcal R_R(s)=-\int\sin(sE)d\nu(E)$。证明只用这四项。可将 $d$ 截在一个固定小常数来处理较大的读数，所有常数由谱预算和 $I$ 决定。

选偶光滑截断 $0\le\chi\le1$，在 $[-1,1]$ 上为一，支撑在 $[-2,2]$，且 $\|\chi^{(n)}\|_\infty\le C^{n+1}(n!)^2$。例如用 $e^{-1/(1-x^2)}{\bf1}_{|x|<1}$ 的定标小支撑版本与区间指示卷积即可。在 $|x|<1$ 用半径为 $c(1-|x|)$ 的 Cauchy 圆估计该突起，第 $n$ 阶导数受 $n![C/(1-|x|)]^n e^{-c/(1-|x|)}$ 控制，最大化即得所用阶数。设 $B=\log(C_0/d)$，取固定 $C_0$ 充分大。截频谱 $\chi(E/B)\nu(dE)$ 改变 $\int e^{-E}d\nu$ 至多 $Ce^{-B}\le d/4$，并继承同一低能及总变差上界。记它的负正弦变换为 $S_B$。用四盘迟滞公式中的真实正时间核和 $O(T^{-2})$ 光滑截断界，在 $T=C_1d^{-1/2}$ 取足够大固定 $C_1$，得某个 $s_0\in[0,2T]$ 满足

$$
                       |S_B(s_0)|\ge c d/\log(2+T).               \tag{2}
$$

有限频率和依 $R$ 选择的 $s_0$ 只用于证明，实际读数始终使用同一个 $m$。设 $q_B$ 是 $\chi(E/B)/m(E)$ 的反 Fourier 变换。则 $S_B=q_B*S_R$ 于整条实轴，$S_R$ 作奇延拓。以下常数可统一取到使

$$
 |q_B(s)|\le CB\exp[C e^{3\lambda B}-c\sqrt{B|s|}],
 \qquad \|q_B\|_1\le C\exp[C e^{3\lambda B}].                    \tag{3}
$$

确实，在 $[-2B,2B]$ 的每个点作半径 $B$ 的复圆，$1/m$ 的模至多 $\exp[C e^{3\lambda B}]$。Cauchy 导数界和 $\chi$ 的二阶 Gevrey 界相乘后，以 Leibniz 公式得整个乘积的 $n$ 阶导数上界 $\exp[C e^{3\lambda B}]C^{n+1}(n!)^2B^{-n}$。在 Fourier 积分中分部 $n$ 次，取 $n$ 为 $c_1\sqrt{B|s|}$ 的整数部，给出 (3)。

由于 $3\lambda<1/4$，充分小 $d$ 时 $\sqrt{BT}\gg e^{3\lambda B}+\log(1/d)$。故 (3) 对 $|s|>T$ 的积分是 $o(d/\log(2+T))$。$\sup|S_R|\le C$，由 (2) 得存在 $|t_0|\le3T$ 满足

$$
                  \log^+(1/|S_R(t_0)|)
                       \le C[e^{3\lambda B}+\log(2+1/d)] .        \tag{4}
$$

## 将正时间测量中心固定

在复数 $z$ 上，$S_R(z)=-\int m(E)\sin(zE)d\nu(E)$ 是整函数。对实数 $y$ 最大化 $|y|E-\cosh(\lambda E)$ 给

$$
 \log^+ |S_R(z)|\le C(1+|\operatorname{Im}z|)\log(2+|\operatorname{Im}z|).
                                                                    \tag{5}
$$

对每个 $a$ 满足 $0<a<\pi/(2\lambda)$，将 $m$ 的 Fourier 积分移到直线 $\operatorname{Im}E=\pm a$；其模受 $\exp[1-\cos(\lambda a)\cosh(\lambda\operatorname{Re}E)]$ 上盖，遂有 $|K(s)|\le C_a e^{-a|s|}$。奇延拓的 $\mathcal R_R$ 与 $K$ 卷积恰为篇首的正时间公式。

写 $I=[t_c-l,t_c+l]$。在 $1\le|w|\le Q$ 上考察解析函数 $S_R(t_c+l(w+w^{-1})/2)$，取 $Q=C_I(2+T)$。内圆上的最大模是 $M_I=\sup_I|S_R|$，外圆的对数最大模由 (5) 上盖于 $C_I T\log(2+T)$。选 $C_I$ 使 $t_0$ 的一个原像满足 $1\le|w_0|\le Q/2$。Hadamard 三圆不等式中，内圆的系数至少为 $(\log2)/\log Q$。结合 (4) 得

$$
 \log^+(1/M_I)\le C_I\log(2+T)
          [T\log(2+T)+e^{3\lambda B}+\log(2+1/d)] .
$$

原像在内圆时直接使用 (4)。实轴导数满足 $\sup |S'_R|\le C\sup_E E m(E)$。若峰值 $M_I$ 小，在 $I$ 内长度至少 $c_I M_I$ 的区间上有 $|S_R|\ge M_I/2$，故 $L_R(I)\ge c_I M_I^{3/2}$。代入 $T=C_1d^{-1/2}$ 即得 (1)。全论证在每个固定 $R$ 的原无限自由态上进行，其后才用临界的 $d_R$ 下界。[圆环与区间的 Joukowski 映射](https://people.maths.ox.ac.uk/trefethen/hypercube_published.pdf)

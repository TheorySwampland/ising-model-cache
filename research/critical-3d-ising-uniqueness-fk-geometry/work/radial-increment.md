# 临界二点空间增量的方向、半径与磁谱

令 $k>1$ 固定，$W(y)=\int\psi(x)\psi(x+y)\,dx$，$w(y)=W(y/k)-W(y)$。对固定整数 $h\ge1$，在原临界自由态定义
$$
 N_h(R)=\sum_{z\in\mathbb Z^3}G(z)w(z/R)^h,\qquad
 \pi_R^{(h)}(z)=N_h(R)^{-1}G(z)w(z/R)^h .
$$
$h=1$ 正是[两点协方差递推 (3)–(5)](terminal-response.md)抽取的位移，$N_1(R)=A_{kR}-A_R$。$h>1$ 表示对同一位移额外按窗增量加权。写 $r=|z|/R$ 与 $e=z/|z|$；零位移权为零。$w$ 径向、光滑、非负且紧支，于零点满足 $w(r)=c_k r^2+O(r^4)$，$c_k>0$，见[重合差](overlap-order.md)。取 $B$ 大于其支撑半径。

## 原格点分母与端点距离

在所有充分大的实 $R$ 上，有
$$
 \frac{N_h(R)}{R^{1+1/(2h+3)}}\longrightarrow\infty,\qquad
 \pi_R^{(h)}\{|z|\le L R^{(2h+2)/(2h+3)}\}\longrightarrow0
 \quad(0<L<\infty).                                                   \tag{1}
$$
证明时写 $X=\chi_R$。选小的固定 $b>0$，使 $w(y)\ge c|y|^2$ 于 $|y|\le b$。$|z|\le bR$ 的两点质量与 $X$ 可比。由 $G(z)\le C/(1+|z|)$，删除 $|z|\le c_0\sqrt X$ 至多损失一半，只需固定 $c_0$ 足够小。因此
$$
 N_h(R)\ge c X^{h+1}/R^{2h}.                                         \tag{2}
$$

另一项直接来自宏观环带。令 $q(n)=G(ne_1)$，$H_n=\sum_{j=0}^n(j+2)q(j)$。已有滑动红外插值在 $\chi_n/n^2\to0$ 时给 $H_n=o(\sqrt{\chi_n})$，而本模型的原磁振幅对数上界保证这个前提。对固定 $n\asymp R$，有 $\chi_{4n}\asymp X$，且 $X=o(R\sqrt X)$。Duminil-Copin–Panis 的下界 $q(n)\ge c/(\chi_{4n}+nH_{4n})$ 遂给 $R\sqrt X\,q(n)\to\infty$。在 $bR/2\le|z|\le bR$，用 MMS 下界 $G(z)\ge q(|z|_1)$ 和轴向单调性，得到
$$
 N_h(R)\ge a_R R^2/\sqrt X,\qquad a_R\longrightarrow\infty .         \tag{3}
$$
参见[原论文定理 1.3](https://arxiv.org/html/2404.05700v2)、[滑动插值 (7)–(8)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)及[原磁振幅上界](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/running-magnetic-amplitude.md)。

对 (2)、(3) 取权重 $1/(2h+3)$、$(2h+2)/(2h+3)$ 的几何平均，消去 $X$，得 (1) 的首式。半径 $s\ge1$ 内未归一质量至多 $C s^{2h+2}/R^{2h}$，从而得次式。特别地，原递推抽出的端点距离以趋于一的概率超过任何固定倍数的 $R^{4/5}$。提高权重阶数可把指数任意逼近一，各式仍只对固定 $h$ 使用。

## 用同一个原磁谱给出角向与径向联合律

记 $\nu_0$ 为原格点零横动量的有限正 Stieltjes 谱。定义
$$
 L_h(m)=\int_0^B r w(r)^h e^{-mr}\,dr,\qquad
 d\Lambda_{h,R}(m)=\frac{L_h(m)\,d[(R\sqrt{\cdot})_\#\nu_0](m)}
 {\int L_h(R\sqrt t)\,\nu_0(dt)} .                                    \tag{4}
$$
给定 $m<\infty$，取半径律 $P_{h,m}(dr)=r w(r)^h e^{-mr}dr/L_h(m)$，另取独立的均匀球面方向 $\sigma(de)$。$m=\infty$ 时置 $P_{h,\infty}=\delta_0$。即使半径收缩到零，也在 $[0,B]\times S^2$ 中单独保留方向。

对这个紧柱体上的光滑实函数 $F$ 有
$$
 \left|\mathbb E_{\pi_R^{(h)}}F(r,e)-
 \int \Lambda_{h,R}(dm)\int P_{h,m}(dr)\int F(r,e)\,\sigma(de)\right|
 \le C_{h,k}\|F\|_{C^6}\frac R{N_h(R)}.                              \tag{5}
$$
特别地，对原增量 $h=1$，每个固定光滑探针的误差为 $o(R^{-1/5})$。方向渐近均匀且与当期半径渐近独立，这在可能出现接触型协方差的格距子列上仍成立。

为证，取 $T(y)=w(|y|)^hF(|y|,y/|y|)$ 并置 $T(0)=0$。此函数在 $y=0$ 未必光滑，但 $|\widehat T(p)|\le C\|F\|_{C^6}(1+|p|)^{-5}$。事实上在半径 $s\le1$ 的二进环带，光滑分割后其 $j\le6$ 阶导数至多 $C\|F\|_{C^6}s^{2-j}$。每环对 Fourier 变换的贡献至多 $C\|F\|_{C^6}s^5\min(1,(s|p|)^{-6})$，两端分别求和。远离零点直接分部积分。由[三动量径向比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/2eae9725b005946878258d98bf6e1e145c62e891/research/critical-3d-ising-lorentzian/work/spectral-binder-sum.md)，有
$$
 \sum_zG(z)T(z/R)
 =R^2\int \nu_0(dt)\int_{\mathbb R^3}
    T(y)\frac{e^{-R\sqrt t|y|}}{4\pi|y|}\,dy+O_{h,k}(\|F\|_{C^6}R).
                                                                         \tag{6}
$$
具体地，在宏观动量 $p=Rk'$ 的低频区，$\widehat G(p/R)$ 换成 $R^2\int(|p|^2+R^2t)^{-1}\nu_0(dt)$ 的费用至多 $CR/|p|$，可乘上述 Fourier 衰减积分。$|p|\gtrsim R$ 的主区用红外上界；补上参照核的高频尾花费 $O(R^{-2})$。主区上其余采样原像的 Fourier 幅度和为 $O(R^{-5})$，$\int_{[-\pi R,\pi R]^3}\widehat G(p/R)dp=O(R^3)$，故这些项也足够小。绝对 Fourier 可和容许在连续的 $T$ 上用 Poisson 求和。取 $F=1$ 得 $N_h(R)=R^2\int L_h(R\sqrt t)\nu_0(dt)+O(R)$。再用 (1) 和 $|F|\le\|F\|_\infty$ 比较两种归一化，即得 (5)。

$L_h(0)>0$，而 $L_h(m)\sim c_k^h\Gamma(2h+2)m^{-(2h+2)}$ 于无穷端。因此 $P_{h,m}$ 延拓为紧区间 $[0,\infty]$ 上的连续概率核。每条增量子列极限都是 (5) 的混合，其混合测度唯一。确实在 $w(r)>0$ 的小开区间上，半径密度除以 $r w(r)^h$ 后为 $\int_{[0,\infty)} e^{-mr}L_h(m)^{-1}\Lambda(dm)$。变换对 $\Re r>0$ 解析，乘任意固定指数阻尼后底层测度有限；Laplace 变换唯一性认出全部有限 $m$ 的质量，半径零的原子恰是 $\Lambda(\{\infty\})$。因而只需观测半径就可识别这条谱混合。同一批尺度的 $sR$（固定 $s>0$）将 $\Lambda$ 按 $L_h(sm)/L_h(m)$ 重加权、归一并推至 $m\mapsto sm$；此比值在无穷处取 $s^{-(2h+2)}$。这由 (4) 精确传递。

对原二阶递推中的小支撑 $f,g$，$H_{fg}=\Delta_k W_{fg}/w$ 在柱体上连续延到 $r=0$，取二阶 Taylor 型的方向比，支撑外取零；小支撑保证分子支撑远离 $w$ 的外边界。式 (5) 可直接作球面平均。若增量子列的谱混合在无穷处有质量，该部分给递推期望的值为 $\int\nabla f\cdot\nabla g/\int|\nabla\psi|^2$。分子来自平移重合 Hessian 的迹，分母用同一 $k$ 因子。这里的梯度配对属于增量，对应的原协方差仍由[带权递推 (5)](terminal-response.md)积累。

## 接触端在对数尺度上的比例

取 $dR/R$ 的均匀平均，在 $[R_0,S]$ 上以 $\log(S/R_0)$ 归一。对任意 $S\to\infty$，原增量半径平均律的每个弱极限 $\bar P_h$ 满足
$$
                  \bar P_h(\{0\})\le \frac1{2h+3}.                    \tag{7}
$$
特别地，$h=1$ 的平均律至多五分之一可收缩到零半径。此式容许某些单独尺度段的增量几乎全部收缩。为证，置 $D_h(R)=R^2\int L_h(R\sqrt t)\nu_0(dt)$，$b_h(m)=-mL'_h(m)/L_h(m)\ge0$。$b_h$ 在两端连续，$b_h(0)=0$，$b_h(\infty)=2h+2$，末式对 $L'_h$ 用同一 Laplace 渐近即可。正谱微分给出
$$
 \frac{d\log D_h(R)}{d\log R}=2-\int b_h(m)\,d\Lambda_{h,R}(m).
$$
由 (1)、(6)，$\log D_h(S)\ge(1+1/(2h+3))\log S+O(1)$。积分后任一谱平均极限 $\bar\Lambda_h$ 都满足 $\int b_h\,d\bar\Lambda_h\le1-1/(2h+3)$。式 (5) 表明半径平均的极限正是其混合，且有限 $m$ 的半径律均无原子，故 (7) 成立。

对 $h=1$，令 $\rho=\limsup\log\chi_R/\log R\ge3/2$。还能选使 (7) 右边降至 $(2-\rho)/4\le1/8$ 的前缀。因为 $A_R\asymp\chi_R$ 且 $A_{kR}-A_R=N_1(R)$，在几何网格求和可知 $\limsup\log N_1(R)/\log R=\rho$（若全部晚期增量至多 $R^{\rho-\varepsilon}$，则 $A_R$ 也受同一幂控制；上界由固定倍数比较）。取实现此上极限的终点，对同一对数导数积分即可。[指数下界](one-arm.md)给出所用 $\rho\ge3/2$。这些约束与 (5) 排除了角向选择，并给实际的径向漂移定价。仍缺迫使有限质量部分沿全部尺度趋向同一分布的估计。

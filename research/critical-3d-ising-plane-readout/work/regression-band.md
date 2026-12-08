# 任意固定精度下的多窗三次回归与可分辨尺度

沿用[多窗回归](finite-window-regression.md)的原格、归一与符号。正体窗 $X$ 满足 $EX^2=1$、$d=3-EX^4$；$Y$ 是 $m$ 枚固定的可带号光滑磁窗，$Z=Y+\eta N$。令
\[
 B=\operatorname{Cov}(Z),\quad a=B^{-1}E[YX],\quad U=X-a^{\mathsf T}Y,
 \quad \Lambda_{ijk}=\kappa_4(U,Y_i,Y_j,Y_k).
\]
写 $\gamma_B$ 为协方差 $B$ 的中心高斯密度，$H_{ijk,B}=-\partial_i\partial_j\partial_k\gamma_B/\gamma_B$。若 $b=B^{-1}z$，它等于 $b_ib_jb_k-(B^{-1})_{ij}b_k-(B^{-1})_{ik}b_j-(B^{-1})_{jk}b_i$。对每个固定 $\eta>0$，
\[
 \left\|E[X\mid Z]-a^{\mathsf T}Z-\tfrac16\sum_{ijk}\Lambda_{ijk}H_{ijk,B}(Z)\right\|_2
 \le C d^{3/2}.                                                       \tag{1}
\]
因此所有可测预测的超线性增益 $G$ 都满足 $G\le C d^2$，并且
\[
 G=\tfrac16\langle\Lambda,(B^{-1})^{\otimes3}\Lambda\rangle+O(d^{5/2}).  \tag{2}
\]
常数可依赖仪器，逐宽有效。在 $E[X\theta X]\ge\delta$ 的宽上，已有的两档单镜像三次读数达到 $d^2$ 量级。式 (1) 同时给出了固定多窗在任何给定正精度下的首项；若其三次张量恰好抵消，则 $G=O(d^3)$。[两档镜像下界](mirror-regression.md)

## 正磁源的零点给带号联合母函数的无零区域

将 $X,Y_j$ 的系数绝对值盖在同一非负磁源 $H$ 下，如[有限平移覆盖](finite-window-regression.md)。$EH^2\le C$，$D(H):=-\kappa_4(H)\le C d$。对任意 $0\le S\le nH$（比较格点系数），四端电流的正性给 $D(S)\le C n^4d$。Lee–Yang 乘积给 $Ee^{zS}=\prod_j(1+\lambda_j z^2)$ 和 $\sum\lambda_j^2=D(S)/12$。故对 $n=2k\ge4$，
\[
 \frac{|\kappa_n(S)|}{n!}=\frac1k\sum_j\lambda_j^k
        \le\frac1k[D(S)/12]^{k/2}.
\]
可先固定原宽在有限自由盒用乘积，再按每个固定次数传到无限原态。以下在无限原态应用逐阶不等式及平移覆盖；因此无需有限宿主保持平移对称。

取 $n$ 个被 $H$ 盖住的非负槽 $F_1,\ldots,F_n$。极化将 $n!\kappa(F_1,\ldots,F_n)$ 写成各子集和的单源 $n$ 阶累积量之交替和。上式对每个子集适用。再将带号槽逐一分成两枚正源，利用 $n^n/n!\le e^n$，得
\[
 |\kappa(F_1,\ldots,F_n)|/n!\le (C d^{1/4})^n \quad(n\ge4).         \tag{3}
\]
奇数阶全为零。这仅使用正单源的高阶界和零场四端的符号。在固定原宽磁窗均有界；联合矩母函数的对数在原点附近解析，(3) 使其 Taylor 展开延拓到 $|w|<c d^{-1/4}$。将该级数取指数，根据解析恒等性得到真正的联合母函数，从而后者在此球无零。也可直接在每条复直线上如此延拓。

记 $M(w)=Ee^{w\cdot Y}$、$K=\log M$；对 $U$ 的插入导数 $K_U$ 从 $\log E\exp(vU+w\cdot Y)$ 在 $v=0$ 取出。$a$ 一致有界。由 (3) 求和，在稍小的球 $|w|\le 2T$、$T=c_0d^{-1/4}$ 内，
\[
 \begin{split}
 K(w)&=\tfrac12 w^{\mathsf T}\Sigma_Y w+E_4(w),& |E_4(w)|&\le C d|w|^4,\\
 K_U(w)-E[UY^{\mathsf T}]w
   &=\tfrac16\Lambda[w,w,w]+E_5(w),& |E_5(w)|&\le C d^{3/2}|w|^5 .
 \end{split}                                                         \tag{4}
\]
选小 $c_0$ 后 $|E_4|$ 一致有界。固定阶的带插入导数也可逐项求导。例如实 $|t|\le T$ 下按 $e^{t\cdot Y}$ 倾斜，得 $|E_t U|\le C(1+|t|)$ 与 $\operatorname{Var}_t(U)\le C$，分别用一个及两个插入槽。四阶的全部张量分量均为 $O(d)$。

## 在真实噪声密度下反演

记 $p$ 为 $Z$ 的密度，$h=p(E[X\mid Z=z]-a^{\mathsf T}z)$。两者的双边 Laplace 变换分别为 $e^{\eta^2w^{\mathsf T}w/2}M(w)$ 和
\[
 e^{\eta^2w^{\mathsf T}w/2}M(w)\{K_U(w)-\eta^2a^{\mathsf T}w\}.
\]
后式的大括号仅在无零区域使用；其与 $M$ 的乘积在全空间等于 $E[Ue^{w\cdot Y}]-\eta^2a^{\mathsf T}w M(w)$。由回归正规方程，$E[UY^{\mathsf T}]=\eta^2 a^{\mathsf T}$。

取 $t=B^{-1}z$，在 $w=t+is$ 上反演。高斯主项连同反演因子的绝对值为 $\exp[-z^{\mathsf T}B^{-1}z/2-s^{\mathsf T}Bs/2]$。在 $|t|,|s|\le T$，由 (4)，$|e^{E_4}-1|\le Cd|w|^4$。因而 $p$ 的主项为 $\gamma_B$；$h$ 的主项来自 $\Lambda[w,w,w]/6$，即 $\gamma_B(\Lambda:H_{3,B})/6$。其余部分对高斯频率积分，分别得到相对 $\gamma_B(z)$ 的误差
\[
 C d(1+|t|)^4,\qquad C\{d^{3/2}(1+|t|)^5+d^2(1+|t|)^7\}.
\]
对 $|s|>T$，真正的母函数用 $|M(t+is)|\le M(t)$，插入项用 $E_t|U|\le C(1+|t|)$。倾斜的实轴因子相对高斯至多为 $e^{Cd|t|^4}$。噪声使其余频率只贡献 $C_\eta(1+|t|) e^{-c_\eta/\sqrt d}$；高斯主项被截的频率也有此界（可调整常数）。这些估计首先用于充分小的 $d>0$。

在 $|t|\le c_1 d^{-1/4}$ 取充分小的 $c_1$，上述密度误差使 $p/\gamma_B\ge1/2$。除以真实 $p$ 并扣去三次式，所得点误差由 $C d^{3/2}(1+|z|)^7$ 控制。$Z$ 的各固定阶矩一致有界；其各分量的偶次矩由正系数包络的 Wick 界控制，因而统一具有次高斯尾。补集上的 $L^2$ 误差由四阶矩与次高斯尾压到 $O(e^{-c/\sqrt d})$，其中条件均值用 Jensen。得 (1)。非小的 $d$ 可放大常数。$Z$ 的六阶矩与协方差 $B$ 的高斯六阶矩逐项相差 $O(d)$，由 (3) 的四、六阶累积量和矩分拆可见。对 (1) 平方，应用高斯三阶 Hermite 多项式的 Gram 公式，得 (2)。

## 噪声可随原宽降低多少

有统一非退化性 $\Sigma_Y\ge\lambda I$ 时，上述中低频积分中的高斯衰减与 $B^{-1}$ 均有与 $0<\eta\le1$ 无关的界。高频部分可直接上盖为 $C(1+|t|)\eta^{-m-1} e^{-c\eta^2 T^2}$（在 $\eta T\ge1$）。故对某个充分大的常数 $K$，式 (1)–(2) 的常数在下列范围内统一：
\[
       Kd^{1/4}\sqrt{\log(1/d)}\le\eta\le1 .                          \tag{5}
\]

单个**正的方差一镜像**有更宽的频带。现取 $m=1$，沿用[镜像回归 (3)–(4)](mirror-regression.md)的精确因子分解。$M(w)=\prod(1+\ell w^2)$，$\sum\ell=1/2$、$\sum\ell^2=d/12$；回归误差的未平滑母函数是 $w^3\sum_k b_k M(w)/(1+\ell_k w^2)$，$\sum |b_k|\le C d$，由四源 Hölder 界及 $|a|\le1$。对全乘积或删除任意一个因子的乘积，逐项使用 $\log|1+v|\le\Re v+|v|^2/2$。写 $w=t+is$。被删去的 $\ell_k\le\sqrt{d/12}$，故在 $|t|\le T$、$|s|\le T_*=c_2/\sqrt d$ 上得到
\[
 \big| M(t+is)/(1+\ell_k(t+is)^2)\big|
       \le C\exp(t^2/2-c_3s^2).
\]
确实指数余项至多 $C d(t^4+s^4)$；$dt^4$ 有界，$c_2$ 足够小使 $Cds^4\le s^2/8$。无因子被删除时也有同一式。于是在 $T<|s|\le T_*$ 已有与外部噪声无关的指数衰减，高频误差只在 $|s|>T_*$ 支付。此计算可在有限自由宿主先做，再固定原宽耗尽，并按同一窗方差换回无限体积规范；反演后的界一致。故镜像窗在 (5) 下端改为 $K\sqrt{d\log(1/d)}$ 后仍满足 (1)–(2)。

若只需 $G\to0$，两种频带都可去掉该对数因子。让 $T_b$ 分别取 $T$ 或 $T_*$，固定一个光滑截断 $\chi(s/T_b)$，在半径 $T_b/2$ 内为一、在半径 $T_b$ 外为零。在此频带上，(4) 或正窗乘积界给未加噪误差的傅里叶变换 $|E[Ue^{is\cdot Y}]-i\eta^2a^{\mathsf T}s M(is)|\le Cd|s|^3 e^{-c|s|^2}$。因此低频部分 $h_{\rm low}$ 满足 $\sup_z|h_{\rm low}(z)|\le Cd$。高频估计可在空间用卷积的 $L^1$ 范数，免去 $\eta^{-m}$。写
\[
 h=E[U\gamma_\eta(\cdot-Y)]+\eta^2 a\cdot E[\nabla\gamma_\eta(\cdot-Y)] .
\]
在 $\eta T_b\to\infty$ 时，高频高斯核的 $L^1$ 范数以及其梯度的 $L^1$ 范数乘 $\eta$ 均趋零。具体地，改频率变量 $u=\eta s$ 后，核的 Fourier 乘子为 $e^{-|u|^2/2}(1-\chi(u/(\eta T_b)))$，梯度另乘 $iu$。这些乘子在 Schwartz 空间趋零，所以原空间的 $L^1$ 界无负的 $\eta$ 次幂。由 $E|U|+|a|\le C$，$\|h-h_{\rm low}\|_1\to0$。先在任意固定空间球内积分，再用原回归残差的统一二阶矩和 $Z$ 的紧性截去尾部，得 $\int|h|\to0$。又由回归残差的统一四阶矩，$G\to0$。

综上，在 $d_R\to0$ 的宽上，要使增益维持正常数，非退化的多窗仪器必有 $\eta_R=O(d_R^{1/4})$，而单个正镜像窗必有 $\eta_R=O(\sqrt{d_R})$。这给出了磁窗能够利用精细格点信息所需的分辨率。原题取固定正噪声，仍需在原律证明一列宽度上 $d_R$ 的正常数下界。

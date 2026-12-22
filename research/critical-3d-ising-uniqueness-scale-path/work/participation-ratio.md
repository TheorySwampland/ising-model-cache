# 同一欧氏球内两个原磁矩的比值

令 \(G(x)=\langle\sigma_0\sigma_x\rangle^f_{\beta_c}\)，\(\omega=4\pi/3\)，在**同一个欧氏球**上取
\[
 H_R=\sum_{|x|_2\le R}G(x),\qquad B_R=\sum_{|x|_2\le R}G(x)^2,\qquad
 c_R=\frac{H_R^2}{\omega R^3 B_R},\qquad \lambda_R=\sqrt{\omega c_R}.    \tag{1}
\]
\(R\) 取实数。\(H_R\) 与既有立方体磁化率可按固定常数比较；(1) 的极限常数和下面的微分恒等式都使用欧氏球。\(B_R\) 是两份独立原自旋的逐点乘积的磁化率。下文只使用二点函数的已有紧性、任意切线的径向性、径向谱表示及 Coulomb 端点的原场刚性，保留各输入的研究地位。[原模型及归一化](../input/foundation.md) · [任意切线协方差的谱表示](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md) · [原格梯度及环带紧性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/two-point-regularity.md)

**正极限选择定理。** 若 \(c_R\to c>0\)，则原固定光滑窗归一化的二点函数沿全实格距有唯一极限，核为 \(C_\psi |x|^{p-3}\)，其中
\[
        p=\frac{3}{1+\sqrt{1-c}},\qquad \tfrac32<p\le2,\qquad
        c=\frac{3(2p-3)}{p^2}.                                        \tag{2}
\]
反过来，若原二点函数有唯一极限，其指数 \(p\in[3/2,2]\)，则 (1) 全尺度收敛到式 (2) 的 \(c\)，包括 \(p=3/2\) 时的零。所以原轨道上若 \(c_R\) 有两个不同的聚点，就已给出题面全场的严格非唯一性。正极限配合原窗四阶缺口趋零给出全场高斯极限。另有单尺度端点 \(\limsup_R c_R\le3/4\)；沿任何 \(c_{R_n}\to3/4\) 的子列，原场趋于固定窗归一化的无质量高斯自由场，并有全部混合矩收敛。[唯一协方差的指数范围](ball-variance.md) · [Coulomb 原场刚性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)

## 对一个中心尺度同时抽取两个径向累积量

沿 \(R_n\to\infty\) 先取 \(c_{R_n}\to c_*>0\) 的子列。下面用 \(du=d^3u/\omega\) 表示归一体积，使半径 \(t^{1/3}\) 的球体积为 \(t\)。把 \(\omega R^3 G(x)/H_R\) 在格胞 \(x/R+[-1/(2R),1/(2R))^3\) 上作常数延拓，得 \(h_R\)。以 \(t>0\) 为球体积参数，定义
\[
 F_R(t)=\frac{H_{Rt^{1/3}}}{H_R},\qquad
 U_R(t)=\frac{\omega R^3B_{Rt^{1/3}}}{H_R^2}.
\]
逐个格胞积分得 \(F_R(t)=\int_{|u|\le t^{1/3}}h_R\,du+o(1)\)、\(U_R(t)=\int_{|u|\le t^{1/3}}h_R^2\,du+o(1)\)。事实上固定正环带上有 \(\sup h_R\le C\)，因为原 MMS 比较给 \(G(x)\le C H_{|x|}/|x|^3\)，而 \(H_{sR}/H_R\) 在固定倍率区间有统一上下界。边界格胞体积为 \(O_t(1/R)\)，两式的误差均适用。\(U_R(1)=1/c_R\)，而从单位球至任一固定大球的环带仍有同一局部上界。故 \(h_R\) 在每个固定球上 \(L^2(du)\) 一致有界，原二点位移测度在这里不会有接触原子。

由上述原格梯度估计，固定正环带上的线性格胞插值等度连续，常数延拓与之相差 \(o(1)\)。每条进一步收敛子列在所有正环带上局部一致趋于一个径向非增密度 \(g(|u|)\)；径向性来自原场切线，非增性可在坐标轴上由 MMS 取得。归一化与题面的固定窗只差一个有统一上下界的标量，最后由原窗方差一确定。写 \(f(t)=g(t^{1/3})\)。对所有 \(t>0\)，继续取子列后有
\[
 \begin{split}
    F_R(t)&\longrightarrow F(t)=\int_0^t f(v)\,dv,\qquad F(1)=1,\\
    U_R(t)&\longrightarrow U(t)=b+\int_0^t f(v)^2\,dv,\qquad b\ge0 .
 \end{split}                                                          \tag{3}
\]
第一式近零部分由局部 \(L^2\) 界和 Cauchy–Schwarz 支付；第二式由正测度局部紧性和穿孔环带的一致收敛得到，只容许在原点留下 \(b\)。各正半径球面均无原子，故 (3) 对全部 \(t>0\) 同时成立。倍率比较保证 \(F(t)>0\)。

## 常数比值的逆问题

若在这批中心尺度上，对每个固定 \(s>0\) 都有 \(c_{sR_n}\to c>0\)，由原格精确恒等式
\[
         c_{Rt^{1/3}}=\frac{F_R(t)^2}{t\,U_R(t)}
\]
得到 \(F(t)^2=ctU(t)\)。对 \(t>0\) 求导，以 (3) 消去 \(U,F',U'\)，得到
\[
     2y(t)=1+c\,y(t)^2,\qquad y(t)=\frac{t f(t)}{F(t)} .             \tag{4}
\]
这里 \(0\le y\le1\)，因为 \(f\) 非增。Cauchy–Schwarz 给 \(c\le1\)。方程 (4) 在 \([0,1]\) 中只有根 \(y=1/(1+\sqrt{1-c})\)。由 \(F(1)=1\) 积分得 \(F(t)=t^y\)，\(f(t)=y t^{y-1}\)。又 \(y>1/2\)，故 \(U(t)=t^{2y-1}/c\to0\) 当 \(t\downarrow0\)，(3) 中的 \(b=0\)。原场的径向密度因而是 \(C|x|^{3y-3}\)，固定原窗方差确定常数 \(C\)。任意进一步抽取都得到同一核。已知所有切线在无穷远有 \(C'/|x|\) 上界，给 \(p=3y\le2\)。这也证明两组起点的比较：若 \(R_n,S_n\) 两边在每个固定倍率有同一个正 \(c\) 极限，无论 \(R_n/S_n\) 如何，两边的原光滑源协方差之差均趋零。若两个正平台的常数不同，差异可由固定正环带上的径向源对识别，两个场律不同。

## 全尺度幂律反推出原格读数

设原二点协方差唯一。原精确尺度流和任意切线的径向性使该核为上述齐次幂律，\(H_{sR}/H_R\to s^p\)，即 \(H_R\) 正则变化；这也由已引球方差判据的逆向结论和径向累积量直接得到。固定环带上 \(h_R\to g\) 局部一致，且 \(f(t)=(p/3)t^{p/3-1}\)。若 \(p>3/2\)，取 \(0<\delta<p-3/2\)。由正则变化的固定倍率界逐个二幂环迭代，或 Potter 上界，对充分大的 \(r\le R\)，有 \(H_r/H_R\le C(r/R)^{p-\delta}\)。在半径 \(r\) 的二幂环，平方积分至多 \(C(R/r)^3(H_r/H_R)^2\)，用上面的 MMS 上界即可。因此半径 \(\epsilon R\) 内这部分至多 \(C\epsilon^{2p-3-2\delta}\)；剩余固定有界内球的离散贡献 \(O(R^3/H_R^2)\to0\)。从而 \(U_R(1)\to\int_0^1 f(v)^2\,dv=(p/3)^2/(2p/3-1)\)。若 \(p=3/2\)，同一极限密度的平方在零点对数不可积；仅取 \(\epsilon\le |u|\le1\) 再令 \(\epsilon\downarrow0\)，就有 \(U_R(1)\to\infty\)。这证明 (2) 的逆向及临界端点，不需要预设慢变振幅或 \(B_R\) 的对数渐近式。

## 单个球上的上端等号

在任一具有 \(c_*>0\) 的子列上使用 (3)，由原径向正谱表示，写 \(a(r)=r g(r)\)。对 \(r>0\)，\(a\) 是非负测度的 Laplace 变换乘固定常数，故非增且在 \((0,\infty)\) 解析。将常数吸收在 \(a\) 中，则 \(3\int_0^1 r a(r)\,dr=1\)。逆序函数的积分不等式给 \(\int_0^1 r a(r)\,dr\le\tfrac12\int_0^1a(r)\,dr\)，因为积分 \(\int\!\!\int(r-s)(a(r)-a(s))\,dr\,ds\le0\)。又 \(U(1)=1/c_*=b+3\int_0^1a(r)^2\,dr\)。两式合并给定量缺口
\[
       b+3\int_0^1[a(r)-2/3]^2\,dr\le \frac1{c_*}-\frac43 .         \tag{5}
\]
因此原模型 \(\limsup c_R\le3/4\)，亦即 \(\limsup\lambda_R\le\sqrt\pi\)。若单个中心尺度序列达到上端，(5) 迫使 \(a\) 在单位区间恒定且 \(b=0\)。正 Laplace 表示随即使 \(a\) 在整个正半轴恒定，此时无接触的原协方差正比于 \(1/r\)。由原场端点刚性，上述序列本身趋于无质量高斯自由场。此单尺度推论无需相邻倍率读数。

## 重叠场的白协方差分支

对两份独立原态自旋 \(\sigma,\tau\)，其重叠 \(\eta_x=\sigma_x\tau_x\) 的协方差精确为 \(G(x-y)^2\)。采用归一化 \(Y_R(\phi)=(R^3 B_R)^{-1/2}\sum_x\phi(x/R)\eta_x\)。沿任意中心序列，\(c_R\to0\) 当且仅当其位移协方差测度 \(B_R^{-1}\sum_zG(z)^2\delta_{z/R}\) 在每个紧集上弱趋 \(\delta_0\)，因而 \(Y_R\) 对紧支光滑源的协方差趋 \(\int\phi\psi\,d^3x\)。正向由固定正环带的平方质量至多 \(C_{\epsilon,M}H_R^2/R^3\) 及单位球质量一给出。反向若测度趋 \(\delta_0\)，对 \(H_R\) 的内球 \(|z|\le\epsilon R\) 和外环分别用 Cauchy–Schwarz，得
\[
 \frac{H_R}{R^{3/2}\sqrt{B_R}}
 \le C(\epsilon+R^{-1})^{3/2}
   + C\left(1-\frac{B_{\epsilon R}}{B_R}\right)^{1/2}.
\]
先取中心极限，再令 \(\epsilon\downarrow0\)。在正平台分支，(3)–(4) 则给出无接触的重叠协方差，其与 \(|x|^{2p-6}\) 成正比。全尺度 \(c_R\to0\) 时，若另知原自旋协方差唯一，则由逆向定理其指数恰为 \(3/2\)；仅由零端读数推出原场唯一仍缺少控制。

## 跨起点的平方和预算与原四点排除

对整数 \(k\ge0\) 写 \(c_k'=c_{2^k}\)、\(b_k=B_{2^k}\)。有统一常数，对 \(K>J\) 成立
\[
 C^{-1}\log(b_K/b_J)\ \le\ \sum_{k=J+1}^K c_k'
       \ \le\ C\big[c_J'+\log(b_K/b_J)\big].                         \tag{6}
\]
左式来自正环带上 \(b_k-b_{k-1}\le C H_{2^k}^2/2^{3k}\)、\(b_k/b_{k-1}\le C\)。后一个界可在右端改用 \(H_{2^{k-1}}\) 的倍率比较和 Cauchy–Schwarz 得到。右式把 \(H_{2^k}\) 分为半径 \(2^J\) 的内球与第 \(l=J+1,\ldots,k\) 个环带。对各环带用 Cauchy–Schwarz，再除以 \(2^{3k/2}\sqrt{b_k}\)，得
\[
 \sqrt{c_k'}\le C2^{-3(k-J)/2}\sqrt{c_J'}
    +C\sum_{l=J+1}^k2^{-3(k-l)/2}\sqrt{(b_l-b_{l-1})/b_l}.
\]
几何核的 \(\ell^1\) 范数有界，求 \(\ell^2\) 平方范数，再用 \((b_l-b_{l-1})/b_l\le\log(b_l/b_{l-1})\)，即得 (6)。所以任意两起点之间的泡图倍数增长与这段读数的总量只差固定倍数及起始项。仓内原态平方和下界给 \(B_R\gtrsim\log R\)（球与立方固定倍率比较），因而 \(\sum_{k\le K}c_k'\gtrsim\log K\)。[原尺度平方和下界与输入地位](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

零平台若遍及全尺度，重叠白协方差等价式给 \(B_{sR}/B_R\to1\) 对每个固定 \(s>0\) 成立，因此 \(B_R=R^{o(1)}\)。原临界 Duminil-Copin–Panis 下界与 MMS、Cauchy–Schwarz 给尺度一致的 \(cR^{-3/2}/\sqrt{B_{C R}}\le G(\lfloor R\rfloor e_1)\le C R^{-3/2}\sqrt{B_R}\)：下界把 \(\sum_{j\le CR}(1+j)G(je_1)\) 以 \(C\sqrt{R B_{CR}}\) 支付，上界用环带平均。因此 \(G(\lfloor R\rfloor e_1)=R^{-3/2+o(1)}\)，以 MMS 在固定环带比较及 \(H_R\le C R^{3/2}\sqrt{B_R}\) 得 \(H_R=R^{3/2+o(1)}\)。此处得到的是实际全尺度的对数指数，固定倍率比仍可波动。[原临界轴向两侧估计的推导，式 (4)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

若另采用仓内原四点反泡图下界，单尺度上端能进一步**严格排除**。其对原固定正窗的结论是
\[
       d_R=3-\mathbb E X_{1/R}(\psi)^4\ \ge c_\psi c_R.               \tag{7}
\]
源稿用立方体；正性、球与立方的内外包含、\(H,B\) 的固定倍率比较使其原式 (2) 给出这里的 (7)。假设 \(\limsup c_R=3/4\)，则存在 \(c_{R_n}\to3/4\) 的实际序列。由 (5) 的单尺度端点有 \(d_{R_n}\to0\)，与 (7) 矛盾。因此存在模型常数 \(\delta>0\)，使 \(c_R\le3/4-\delta\) 对所有足够大实半径成立。在正平台 \(c>0\) 上，每条原场切线都有 \(d\ge c_\psi c\)，而所选指数由 (2) 一致远离 \(2\)。这里的严格上端与四阶结论继承反泡图下界的研究地位；前五式的推导不使用该额外输入。[原格反泡图下界，式 (1)–(2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 一段近 Coulomb 增长能持续多少倍频步

设 \(r_j=2^jR\)、\(S=r_n\)，并在这段真实区间的每一步有 \(H_{2r_j}/H_{r_j}\ge2^{3/2+\eta}\)，其中 \(0<\eta<1/2\)。令 \(M_j=H_{r_j}^2/r_j^3\)。每个环带的泡图增量至多 \(CM_j\)，而 \(M_j\le 2^{-2\eta(n-j)}M_n\)。于是存在 \(K_\eta\le C/(1-2^{-2\eta})\)，使
\[
 \frac1{c_S}=\frac{\omega B_S}{M_n}
       \le \frac{2^{-2\eta n}}{c_R}+K_\eta.
\]
只要终点 \(c_S\le(2K_\eta)^{-1}\)，便有
\[
          c_R\le 2\,2^{-2\eta n}c_S,\qquad
          n\le\frac1{2\eta}\log_2\frac{2c_S}{c_R}.                    \tag{8}
\]
其意义是固定入口参与比已经给整段高速增长的持续时间设限。利用上节原临界轴向下界和球壳 MMS，另有 \(H_R\gtrsim R^{3/2}/\sqrt{B_{CR}}\) 及 \(B_{CR}\lesssim B_R\)，故 \(c_R\gtrsim B_R^{-2}\)。在相同前提下，(8) 还给 \(n\le \eta^{-1}\log_2 B_R+O_\eta(1)\)。

可由原位移亲和度直接使用这一界。记该稿的 Coulomb 亲和度损失为 \(e_r\)，与本稿 (7) 的四阶缺口 \(d_r\) 区分。其 [跨起点总损失式 (8)](displacement-affinity.md) 在单步给 \(\log(4H_r/H_{2r})\le C e_r+C r^{-1/6}\)。故固定 \(\eta<1/2\)，带内各 \(e_{r_j}\) 小于充分小的常数且 \(R\) 充分大，就给出这里的逐步增长假设。若终点 \(e_S\to0\)，该稿的单尺度刚性给 \(d_S\to0\)；采用 (7) 即有 \(c_S\to0\)，最终达到 (8) 的阈值。这一转移只用紧性给出的终点模量，没有设定 \(c_S\) 随 \(e_S\) 趋零的显式速率。

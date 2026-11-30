# 超对数 bubble 的温度、外场和原副本后果

沿用 \(G=G_{\beta_c,0}\)、\(\chi_R=\sum_{Q_R}G\)、\(B_R=\sum_{Q_R}G^2\)，\(Q_R=[-R,R]^3\cap\mathbb Z^3\)。无条件的 \(B_R/\log R\to\infty\) 保留到实际亚临界锐长度。在临界温度，实际均匀外场压强和磁化除以各自的平均场幂后，它们的完整对数平均都趋于无穷。在 \(p_*=3/2\) 分支，还可在不假定慢变性的前提下选出对数密度一的尺度，使成对原副本的重叠趋于白噪声。下面分别给出所需比较。[单尺度筛分及其式 (6)–(7)](marginal-shell-scale.md)

## 比较近临界真实二点的平方和

记 \(t=\beta_c-\beta\)。存在原模型常数 \(c,c'>0\)，使任意 \(t\ge0\) 及充分大的 \(R\) 只要满足 \(t\chi_R\le c\)，就有

\[
\sum_{x\in Q_R} G_{\beta,0}(x)^2\ge c' B_R. \tag{1}
\]

取固定大 \(M\)，在 \(H=Q_{MR}\) 作全耦合自由有限盒。六面骨架反射误差和滑动红外对每个 \(x\in Q_R\) 给 \(0\le G(x)-G_{H,\beta_c}(0,x)\le C\chi_R/(M R^3)\)。其在 \(Q_R\) 的 \(\ell^2\) 范数至多 \(C\chi_R/(MR^{3/2})\le C\sqrt{B_R}/M\)，最后一步是 Cauchy–Schwarz。故 \(M\) 可预先选到临界自由盒至少保有原 \(\ell^2\) 范数的四分之三。[自由盒的六面误差及滑动红外](free-cylinder-variance.md)

在 \(H\) 内从 \(\beta\) 至 \(\beta_c\) 均匀积分。Lebowitz 给两点对一条耦合的导数至多为两种交叉二点乘积之和，对所有键求和后用 GKS 与原全格临界二点上盖。在 \(x\in Q_R\) 上，这个导数由固定数目的近邻位移卷积 \(G{\bf1}_{Q_{3MR}}*G{\bf1}_{Q_{3MR}}\) 上盖。由 Young 不等式，其 \(\ell^2\) 范数至多 \(C\chi_{3MR}\sqrt{B_{3MR}}\le C_M\chi_R\sqrt{B_R}\)。后一步也可直接由 MMS 取得，因为固定倍数外壳上 \(G\le q(R)\)，而 \(B_R\ge c R^3q(R)^2\)。积分损失至多 \(C_M t\chi_R\sqrt{B_R}\)。固定 \(c\) 足够小，再以无穷体积同温二点从上支配盒内二点，得到 (1)。

令 \(L(\beta)\) 为临界通量阈值固定的原锐长度，\(L(\beta_c)=\infty\)。对任意固定 \(0<\beta_0<\beta_c\)，

\[
\lim_{K\to\infty}\ \inf_{\substack{\beta_0\le\beta\le\beta_c\\
       K\le R\le L(\beta)}}\frac{\sum_{x\in Q_R}G_{\beta,0}(x)^2}{\log R}
       =\infty,\qquad
\lim_{t\downarrow0}
\frac{\sum_{x\in\mathbb Z^3}G_{\beta_c-t,0}(x)^2}{\log(1/t)}=\infty .
\tag{2}
\]

说明第一式的统一性。三维红外及分段求和给 \(B(\beta)\le C\sqrt{\chi(\beta)}\)，的确在半径 \(r\) 内用 \(G^2\le C/(1+|x|)^2\)，外面用 \(G^2\le (C/r)G\)，取 \(r\asymp\sqrt{\chi(\beta)}\)。原 Ising 微分界 \(\partial_t(\chi^{-1})\ge c/(1+B(\beta))\) 给近临界 \(\chi(\beta)\le C t^{-2}\)。另一方面，Duminil-Copin–Panis 在 \(r\le L(\beta)\) 的点态界与均匀红外给 \(q_\beta(r)\ge c(1+r)^{-2}\)，用 MMS 对 \(\ell^1\) 球求和得 \(L(\beta)\le C\chi(\beta)\le C t^{-2}\)。因此 \(R\le L(\beta)\) 时可取 \(r=\lfloor c_0 R^{1/4}\rfloor\)，使 \(t\chi_r\le C t r^2\le c\)，且 \(\log r\sim(\log R)/4\)。代入 (1) 并用临界超对数结论，即得第一式。第二式直接在 (1) 取 \(r=\lfloor c_0 t^{-1/2}\rfloor\)。两式都在温差的零外场模型上；亚临界 \(c\log R\) 下界此前已经覆盖整个锐长度区间。[原仓的亚临界基准，MD27a](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md#51-uniform-subcritical-records-up-to-the-actual-sharp-length) · [Duminil-Copin–Panis，式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [Aizenman–Fernández，附录 (A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)

在同质非负场 \(h\) 下，写 \(m=m(\beta,h)\)、\(G^T_{\beta,h}(x)=\langle\sigma_0;\sigma_x\rangle_{\beta,h}\)。GKS 给 \(G^T_{\beta,h}\ge G_{\beta,0}-m^2\)。在 \(Q_r\) 内扣掉常数的 \(\ell^2\) 费用为 \(O(m^2r^{3/2})\)。当 \((t,h)\to(0,0)\) 且 \(t,h\ge0\) 时，取 \(r=\lfloor c_0\min(t^{-1/2},m^{-4/3})\rfloor\)（零值的负幂视为无穷），该费用为 \(O(1)\)。此时 \(r\to\infty\)，由临界磁化连续性及单调性得到。故 (1) 给 \(\sum (G^T_{\beta,h})^2\ge cB_r\) 于充分小的参数。在精确临界、\(p_*=3/2\) 分支，已证 \(m(\beta_c,h)=h^{1/3+o(1)}\)，因此这项正场截断 bubble 除以 \(\log(1/h)\) 也趋于无穷。[端点临界等温线](critical-field-alternative.md)

## 临界均匀磁压强的对数平均

令 \(H_R=\chi_R/R^{3/2}\) 且 \(P_R=R^{-1/2}\sum_{k\le R}(1+k)q(k)\)。按二幂壳取和，并用 \(k^{3/2}q(k)\le C H_k\) 及固定倍数比较，得到

\[
P_{2^n}\le C\sum_{m=0}^n2^{-(n-m)/2}H_{2^m}. \tag{3}
\]

每个固定阈值下，\(P_{2^n}\) 有界的指标密度为零。可直接用有界尺度比值的排除，或用 \(P_r\) 在 \([2^n,2^{n+1}]\) 内与左端的固定倍数比较。因此对每个固定 \(\alpha>0\)，其 \(\alpha\) 次幂的 Cesàro 平均趋于无穷。若 \(0<\alpha\le1\)，对 (3) 用 \((\sum a_i)^\alpha\le\sum a_i^\alpha\) 再交换和。若 \(\alpha>1\)，对归一化的几何权重用 Jensen。两者均得

\[
\frac1N\sum_{n=1}^N H_{2^n}^{\alpha}\longrightarrow\infty .
\tag{4}
\]

记 \(\Pi(h)=p_{\beta_c}(h)-p_{\beta_c}(0)\) 为临界均匀磁压强。有限源棋盘估计给 \(\log E\exp(h\sum_{x\in Q_R}\sigma_x)\le |Q_R|\Pi(h)\)。块自旋和 \(S_R\) 的方差 \(V_R\asymp R^3\chi_R\)，Lebowitz 给 \(ES_R^4\le3V_R^2\)，故由 Paley–Zygmund 和自旋反演有 \(P(S_R\ge\sqrt{V_R}/2)\ge3/32\)。在 \(h_R=R^{-9/4}\) 代入得

\[
\frac{\Pi(h_R)}{h_R^{4/3}}\ge c\sqrt{H_R}-C .
\]

在两相邻二幂半径对应的场值之间，压强单调性只改变固定常数。对 (4) 取 \(\alpha=1/2\)，即得每个固定 \(h_0>0\) 的全小场极限

\[
\frac1{\log(h_0/h)}\int_h^{h_0}\frac{\Pi(s)}{s^{4/3}}\frac{ds}{s}
\longrightarrow\infty,\qquad
\frac1{\log(h_0/h)}\int_h^{h_0}\frac{m(\beta_c,s)}{s^{1/3}}\frac{ds}{s}
\longrightarrow\infty . \tag{5}
\]

第二式由凸性 \(s\,m(\beta_c,s)\ge\Pi(s)\) 得到。若 \(H_R\to\infty\)，结论升级为两个被积振幅各自逐点趋于无穷。事实上改取 \(h_R'=(R^3\chi_R)^{-1/2}\)，用 \(E\cosh(h_R'S_R)\ge1+(h_R')^2V_R/2\) 给 \(\Pi(h_R')/(h_R')^{4/3}\ge c H_R^{2/3}\)。\(h_R'\) 递减且相邻半径相差至多固定倍数，故覆盖全部小场。这适用于实际 \(q(r)=r^{-3/2}\ell(r)\) 正则变化端点，因为此时 \(H_R\asymp\ell(R)\to\infty\)。在这项额外前提下，先前的 \(m(\beta_c,h)=h^{1/3+o(1)}\) 现还须满足 \(m(\beta_c,h)/h^{1/3}\to\infty\)。[棋盘格压强比较 SG1](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md) · [此前无条件的压强振幅上极限 CP1](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md)

## 上端点的原副本重叠

现在只设 \(p_*=3/2\)。MMS 及任意 \(q(k)\le C_\eta(1+k)^{-3/2+\eta}\) 给 \(B_{2^N}=2^{o(N)}\)。写 \(W_n=\sum_{j=0}^n H_{2^j}^2\)、\(D_R=\chi_R^2/(R^3 B_R)\)。原仓已证 \(cW_n\le B_{2^n}\le C W_n\)。于是

\[
\sum_{n=1}^N D_{2^n}
\le C\sum_{n=1}^N\frac{W_n-W_{n-1}}{W_n}
\le C\log(W_N/W_0)=o(N). \tag{6}
\]

有一组自然密度一的二幂指标，沿该组 \(D_{2^n}\to0\)。具体可选 \(N_j\) 足够大，让所有 \(N\ge N_j\) 时 \(\#\{n\le N:D_{2^n}>1/j\}\le N/j\)，在 \([N_j,N_{j+1})\) 去掉这些坏点。截止于此段的全部已去点都属于 \(D>1/j\)，故坏点的总体相对比例也趋零。固定倍数增长界、\(B_R\) 单调及 \(R^3\) 尺度使整组 \([2^n,2^{n+1}]\) 内的 \(D_R\) 也趋零，得到整数半径中的对数密度一。

对独立原自旋副本 \(\sigma^a,\sigma^b\)，其重叠磁化的规范因子为 \((R^3 B_R)^{-1/2}\)。在以上对数密度一的半径上，任意有限组不同副本对的场均趋于独立的三维单位白噪声，所有固定 Schwartz 混合矩收敛。这些白噪声独立于同一子列上的每个原磁化联合聚点。所用的是旧库在 \(D_R\to0\) 时的定量 Wick 控制和联合解耦，本节只从 \(p_*=3/2\) 的弱幂次选出了上述尺度。超对数 bubble 还使实际重叠标准差与比较量 \(R^{3/2}\sqrt{\log R}\) 的比趋于无穷。上述结论针对两份独立原副本的逐点乘积，单份磁化的非高斯子列仍需原四点的正下界。[平方质量历史，MD27f](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md#52-the-bubble-is-equivalent-to-the-square-mass-history) · [实际重叠的定量 Wick 控制](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-quantitative-wick.md) · [与原磁化的联合解耦](../../critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-joint-decoupling.md)

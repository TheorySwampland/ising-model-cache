# 长磁桥的质量增量与原面速度

在固定半宽比 \(M>0\) 的临界自由圆柱 \(\Gamma_R=[-\lfloor MR\rfloor,\lfloor MR\rfloor]^2\) 上，令 \(m_R\) 是最低奇能量，\(w_i=\langle o,Z_i\Omega\rangle>0\)，\(J_R=\sum_iw_i^2\)。\(J_R\) 是一条源在纵向 \(\pm N\) 的磁桥加入一份无源电流后，中层访问点数期望在 \(N\to\infty\) 时的极限。以下冷却比较给过去的 \(J_R\ge1\) 一个幂次增益。[中层访问和固定磁块的原权重](finite-cylinder-threshold.md)

若 \(5/4<p<p_*\le3/2\)，置 \(\alpha=2p/(5-2p)>1\)。在所有充分大的 SQ 尺度，

$$
 J_R\ge c_{p,M} R^{\alpha-1},\qquad
 |\langle o,X_a\Omega\rangle|^2\ge
 c_{a,p,M}\frac{R^{\alpha-1}}{R^2h_R}.
 \tag{1}
$$

这里 \(X_a=b_R R\sum_i a(i/R)Z_i\) 是任意固定非负内块。更进一步，在 \(p_*=3/2\) 分支，**全部充分大整数半径**都满足

$$
 J_R=R^{1/2+o(1)},\qquad m_R=R^{-1+o(1)},\qquad
 w_i^2=R^{-3/2+o(1)}\quad
   (\operatorname{dist}(i,\partial\Gamma_R)\ge\delta R),\qquad
 |\langle o,X_a\Omega\rangle|^2=R^{o(1)}.
 \tag{2}
$$

最后一项特别给出任意固定 \(\varepsilon>0\) 的 \(c_\varepsilon R^{-\varepsilon}\) 下界。有限圆柱的最低态在宏观时间 \(n=\lfloor tR\rfloor\) 对其法向面速度的贡献与全格 \(F_n\) 同为 \(R^{-1/2+o(1)}\)。两者的比仍可能缓慢趋零。

## 削弱真实键的单桥费用

先固定有限截面 \(\Gamma\) 和一个温度。将各键的高温权 \(t_e=\tanh\beta_e>0\) 换成 \(t_e e^{-u_e}\)，其中 \(u_e\ge0\) 与时间无关。原、改后最低奇质量记为 \(m,m'\)。把同一横面上各纵键的 \(u\) 记为 \(u_i^\tau\)，横键记为 \(u_{ij}\)。有

$$
 0\le m'-m\le
 \sum_i u_i^\tau w_i^2+
 \sum_{\langle i,j\rangle\subset\Gamma}u_{ij}\min(w_i^2,w_j^2).
 \tag{3}
$$

固定源 \(x=(z,0),y=(z,N)\)。在有限自由时间盒内，对一份 \(xy\) 电流只保留其奇边图中含两源的完整分量，记该分量的顶点、边分别为 \(S,\xi\)。连同物理二点权重一起，这条记录的权正是 \(\prod_{e\in\xi}t_e\,z(H\setminus S)/z(H)\)，\(z\) 为无源高温偶边和。削弱任何键使配分比增大。对保留在两图中的键，其对 \(\beta_e\) 的对数导数之差为 \(G_{H\setminus S}(e)-G_H(e)\le0\)。只在大图中的键则给 \(-[G_H(e)-t_e]\le0\)。逐记录比较、求和及 Jensen 给

$$
 \log\frac{G_H(x,y)}{G'_H(x,y)}
 \le E_H^{xy}\sum_{e\in\xi}u_e .
 \tag{4}
$$

每条 \(\xi\) 边的两端必在原源分量加独立真空后的并图源簇 \(K\) 中。因此它的概率至多为两端单点访问概率的较小者。一访概率在任一 \(v\) 处等于 \(G_H(x,v)G_H(v,y)/G_H(x,y)\)。可先在 (4) 用这个上界再耗尽时间盒。固定 \(N,\Gamma\) 后，分子二点由无限时间圆柱二点支配，分母在足够大体积上有固定正下界。圆柱的奇能隙使两时间端之外的和可求和，故可以送外盒至无穷。[原生奇分量的键权比较](visited-ball-mass.md) · [电流的一访恒等式](interior-point-correlation.md)

再让 \(N\to\infty\)。在两源层之间，若到两个端面的时间距都趋于无穷，一访概率趋于该横向位置的 \(w_i^2\)。这是在固定截面上先取最低奇态，两端余项由下一奇能量的严格间距控制。在两源之外距最近端时间为 \(l\) 的层，一访概率在所有大 \(N\) 上至多 \(C_\Gamma e^{-2ml}\)，因为 \(e^{mN}G(x,y)\to w_z^2>0\)。除以 \(N\) 后，中央各层的 Cesàro 平均给出 (3)，源外费用消失。此式也精确记录了只削弱边界带时的可用权重。

特别地令全部 \(u_e=u\)，\(\beta(u)=\operatorname{arctanh}(t_c e^{-u})\)，\(m_\infty(u)\) 为该冷态的全格轴向逆关联长度。横键总和用 \(\min(w_i^2,w_j^2)\le(w_i^2+w_j^2)/2\)，在方格上至多 \(2J_R\)。改后圆柱二点由全格冷态支配，故

$$
                 3uJ_R\ \ge\ [m_\infty(u)-m_R]_+ .
 \tag{5}
$$

## 通过冷侧的真实关联长度提高访问数

对 \(G_c(x)\le C_p(1+|x|)^{-p}\)，\(5/4<p<3/2\)，有 \(m_\infty(u)\ge c_p u^{1/\alpha}\) 于小 \(u>0\)。简述所用三维输入。令 \(\chi\) 为全格冷侧磁化率，\(L\) 为其锐长度。Ising 的逆磁化率微分不等式与平方和估计给 \(\chi\le C_p u^{-(3-p)/p}\)。在 \(r\asymp L\)、\(r\) 略小于锐长度时，Duminil-Copin–Panis 点态下界的分母至多 \(C[\chi+r\sum_{j\ge1} j G_{\beta(u)}(je_1)]\)。在 \(s=\lceil\chi^{1/(3-p)}\rceil\) 分割最后的和，内段至多 \(C s^{2-p}\)，外段至多 \(C\chi/s\)，后者由 MMS 的 \(\ell^1\) 壳下比较。因 \(\chi\ge c r^3G_{\beta(u)}(re_1)\)，遂有

$$
 \chi\,[\chi+r\chi^{(2-p)/(3-p)}]\ge c r^3,
 \qquad
 \chi\ge c L^{2(3-p)/(5-2p)} .
$$

于是 \(L\le C u^{-1/\alpha}\)。固定冷态重复应用锐长度见证集的 Simon–Lieb 射出，每 \(O(L)\) 格收缩一次，故 \(m_\infty(u)\ge c/L\)。参数 \(u\) 与 \(\beta_c-\beta(u)\) 在原点附近互为常数倍。[逆磁化率微分估计及式 (3)–(4)](critical-field-alternative.md) · [Duminil-Copin–Panis，定理 1.3、式 (1.11)](https://arxiv.org/html/2404.05700v2#S1.SS2) · [临界带源分量的冷侧长度输入](visited-ball-mass.md)

SQ 上 \(m_R\le C_M/R\)，可取 \(u=D_{M,p}R^{-\alpha}\) 使 \(m_\infty(u)\ge2C_M/R\)。(5) 给 (1) 的访问数，已有的磁矩阵元与 \(J_R/(R^2h_R)\) 的双侧比较给 (1) 的第二项。也可直接以 \(u=D_p m_R^\alpha\) 代入 (5)，得 \(J_R\ge c_p m_R^{1-\alpha}\)。任意固定 \(p<p_*\) 的全格幂上包络又给 \(J_R\le C_p R^2m_R^p\)，因为每个 \(w_i^2 e^{-m_R n}\le G_c(ne_1)\)，可取 \(n=\lceil1/m_R\rceil\)。合起来得到质量下界

$$
                    m_R\ge c_p R^{-2/(p+\alpha-1)} .
 \tag{6}
$$

这一式只用 \(m_R\to0\)，足够大整数 \(R\) 的该性质也由临界内点二点推出。

## 端点幂次在全部整数半径的读数

若 \(p_*=3/2\)，全格有 \(q(r)=G_c(re_1)=r^{-3/2+o(1)}\)、\(b_R=R^{-9/4+o(1)}\)。下述有限域输入对任一固定 \(M,\delta>0\) 成立。在圆柱的固定内部，对时间和空间相差至多 \(C R\) 的任意两点，有 \(G_\Gamma\ge R^{-3/2-o(1)}\)。具体地，在每个距面至少 \(\delta R\) 的点周围，先把已证的大固定宽度比的自由盒下界应用于 \(r=\lfloor c_{M,\delta}R\rfloor\)。这支付了各个小的固定比例的近邻域。若两点更远，用中间一个体积 \(\asymp R^3\) 的内盒作一访二访估计，按已有内盒传递把距离放宽 \(3/2\) 倍。每一轮分子用两个 \(R^{-3/2-o(1)}\) 的近腿，分母用 \(\sum_{|z|\le C R}G_c(z)\le R^{3/2+o(1)}\) 及两侧宏观分离近腿的 \(R^{-3/2+o(1)}\) 上界，故保持 \(R^{-3/2-o(1)}\)。固定次数覆盖所需距离。[自由盒的全半径下界 (17)](critical-field-alternative.md) · [内盒的访问迭代](interior-point-correlation.md)

取固定正内块。在时间距 \(R\) 上其原归一化二点至少 \(R^{-o(1)}\)，同层方差至多 \(R^{o(1)}\)，后者由二维上包络求和得出。奇转移的范数给 \(e^{-Rm_R}\ge R^{-o(1)}\)，特别地 \(m_R=o(\log R)/R\)。在 (6) 取 \(p\uparrow3/2\) 得 \(m_R=R^{-1+o(1)}\)。由 \(J_R\ge c_p m_R^{1-\alpha}\) 及 \(J_R\le C_p R^2m_R^p\)，再送 \(p\uparrow3/2\)，得 \(J_R=R^{1/2+o(1)}\)。

将这个和传到各个内点时，先前的[时间段访问估计 (4)–(6)](finite-cylinder-threshold.md)仍然适用。那里宏观分离的 \(c h_R,C h_R\) 分别换成 \(R^{-3/2-o(1)},R^{-3/2+o(1)}\)。直径 \(C_M R\) 内可用 \(R^{o(1)}(1+|z|)^{-3/2}\) 上包络，沿时间求和后，\(k\) 个横向点的费用至多 \(R^{o(1)}k^{3/4}\)。因此对任一内点，\(J_R\le R^{2+o(1)}w_i^2\)。反向仍用 \(w_i^2\le e^{m_R n}q(n)\)，取 \(n=\lceil 1/m_R\rceil=R^{1+o(1)}\)。对内块求和并乘回 \(b_R R\) 即得 (2)。此证明未假设 \(R^{3/2}q(R)\) 有界。

## 原面速度与自由截面的最低态贡献

令 \(D_n(z)=G_c(n-1,z)-G_c(n+1,z)\ge0\)，\(F_n=\sum_{z\in\mathbb Z^2}D_n(z)\)。对每个固定 \(t>0\) 和原 SQ 尺度，有

$$
            c_t R h_R\le F_{\lfloor tR\rfloor}\le C_t R h_R .
 \tag{7}
$$

下界取 \(|z|_\infty\le R\)。时间 \(tR\) 的各二点由内点比较至少 \(c_t h_R\)，时间 \(TR\) 的各二点由滑动红外至多 \(C h_R/T\)。固定大 \(T\) 后，将中间各层的 \(D_j(z)\) 望远镜求和，得到 \(c_t R^2h_R\)。\(F_j\) 为正谱矩、随 \(j\) 递减，除以层数即得下界。

近横距 \(|z|_\infty\le C_tR\) 时，轴向转移的正谱及 Cauchy–Schwarz 给 \(D_n(z)\le C q(\lfloor n/2\rfloor)/n\le C_t h_R/R\)。这是从 \(e^{-(n-1)H}(1-e^{-2H})\) 中保留约半个时间间隔支付端点自相关，其余乘子范数至多 \(C/n\)。对 \(|z|_\infty>C_tR\)，原法向二阶差估计可保留实际对角二点 \(q(\lfloor c|z|\rfloor)\)，故

$$
 |G_c(h+1,z)+G_c(h-1,z)-2G_c(h,z)|
 \le C |z|^{-2}q(\lfloor c|z|\rfloor)
 \le C\frac{\chi_R}{R^2|z|^3},
 \qquad |h|\le n .
$$

第一步在主横向方向 \(v\) 及 \(v\pm e_{\rm time}\) 使用相隔 \(\asymp |z|\) 的反射面，剥去一半转移步数后，余下两步差的范数至多 \(C|z|^{-2}\)，两个对角剩余的反射点各相距 \(\asymp |z|\)。再用三方向的中心差恒等式还原时间二阶差。第二步是 MMS 与滑动红外。由时间反射从零层求和至 \(n\)，再在 \(|z|>C_tR\) 求和得 \(C n\chi_R/R^3\le C_t Rh_R\)。这证明 (7)。在 \(p_*=3/2\) 的全部整数尺度，近、远项用任意 \(p<3/2\) 的全格包络即得 \(F_R\le C_p R^{1-p}\)。下界的远层改取 \(R^{1+\varepsilon}\)，由 \(q(r)=r^{-3/2+o(1)}\) 可支付与近层的实际差。望远镜给 \(F_R\ge R^{-1/2-\varepsilon-o(1)}\)，即 \(F_R=R^{-1/2+o(1)}\)。[原面速度谱及三方向二阶差 (13)](rotation-spectral-reserve.md) · [单点边界翻转的原通量](plane-flip-response.md)

自由圆柱自身的面速度取 \(V=|\Gamma_R|\)、\(S=\sum_i Z_i\)，其值为 \(V^{-1}\langle S\Omega,e^{-nH}(e^H-e^{-H})S\Omega\rangle\)。最低奇态的非负贡献精确为

$$
       f^o_{\Gamma,n}=2\sinh(m_R)e^{-nm_R}
                       \frac{(\sum_iw_i)^2}{V} .
 \tag{8}
$$

在 \(p_*=3/2\) 时，(2) 和 \(e^{-Rm_R}\ge R^{-o(1)}\) 给 \(f^o_{\Gamma,\lfloor tR\rfloor}=R^{-1/2+o(1)}\)。在普通 SQ 上则有 \(f^o_{\Gamma,\lfloor tR\rfloor}\asymp_t m_RJ_R\)，因为所有内块都读到同一份 \(J_R\)，且 \(Rm_R\) 有界。这里比较的是两种面速度的量级。热力学极限先固定 \(R\) 耗尽后，全格的单个横动量本征态没有局域脉冲权重。用 (1)–(2) 给分离原场作证，还需[自由子图的四点单向传递](embedded-cylinder-transfer.md)和有净缺口的物理能窗。

## 正则幂次分支对齐次冷却的限制

若 \(q(R)=R^{-p}\ell(R)\)，\(1\le p<3/2\)，\(\ell\) 正且慢变，则齐次冷却可以提供的质量差下界还受到实际热稳定性的限制。在全部整数半径上，

$$
 \sup_{u>0}\frac{[m_\infty(u)-m_R]_+}{u\,R^2q(R)}
 \ \longrightarrow\ 0 .
 \tag{9}
$$

为证此式，先注意若 \(u\downarrow0\)，\(r=\lceil1/m_\infty(u)\rceil\to\infty\)，则 \(u r^3q(r)\to\infty\)。MMS 与正则变化的壳求和给 \(B_{c,r}\asymp r^3q(r)^2\)，其中 \(2p<3\)，故原热稳定窗的分母 \(d_{c,r}=\sqrt{|Q_r|B_{c,r}}\asymp r^3q(r)\)。若 \(u r^3q(r)\) 有界，原方差归一化的冷磁化与临界磁化在均方中可耦合至差趋零。取一个固定非负时空块和相隔 \(T\) 个宏观时间的平移块，\(T\) 大但固定。由 MMS，两块间的每个临界二点至少 \(q(\lceil(T+C_0)r\rceil)\)，且 \(b_r^2r^6q(r)\asymp1\)，故归一化二点的下极限至少 \(c(T+C_0)^{-p}\)。冷态同一对块的二点至多 \(C e^{-(T-C_0)rm_\infty(u)}\)。确实，将各块的时间展开为分离的正磁切片，冷态的奇单自旋谱由全格轴质量从下支撑，切片磁化的范数由临界平面二点的 Potter 包络一致控制。因 \(rm_\infty(u)\to1\)，取大而固定的 \(T\) 即矛盾。这一步只用正则两点和热稳定，允许临界场有相互作用。[原齐次热窗](thermal-operator-weight.md)

反设 (9) 的比值沿 \(R,u_R\) 大于 \(\epsilon>0\)。由 (5) 有 \(J_R\ge c_\epsilon R^2q(R)\)，而取 \(n=\lceil1/m_R\rceil\) 的逐点奇谱上界给 \(J_R\le C R^2 q(n)\)。若 \(Rm_R\to0\)，Potter 界给 \(q(n)/q(R)\to0\)。故在上述序列上 \(Rm_R\ge c'_\epsilon\)，进而 \(Rm_\infty(u_R)\ge c'_\epsilon\)。若 \(u_R\) 保持远离零，单根时间列给 \(m_\infty(u_R)\le u_R-\log t_c\)，而 \(R^2q(R)\to\infty\)，已经矛盾。若 \(u_R\to0\)，则上述 \(r\le C_\epsilon R\)。\(r^2q(r)\) 的正则变化指数 \(2-p>0\)，故 Potter 界控制 \(r^2q(r)/(R^2q(R))\)。因此比值至多

$$
 C\frac{r^2q(r)}{R^2q(R)}\frac1{u_Rr^3q(r)}\longrightarrow0 .
$$

这排除了在所有 \(1\le p<3/2\) 的正则变化分支上通过 (5) 的齐次温度选择支付常数磁权重。它仍允许 \(J_R/(R^2h_R)\) 本身有正下界。端点分支的 (2) 则排除了最低奇态磁权重损失任何固定正幂，尚容许对数或更慢的损失。

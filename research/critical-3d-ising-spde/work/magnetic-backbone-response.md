# 近临界混合温场的去边骨架与热浴时钟

2026-12-01。三维最近邻纯模型在 \(p_*=3/2\) 分支上的临界等温线 \(m(\beta_c,h)=h^{4/9+o(1)}\) 已由 *field-scale-orbit* 给出。它所引的 *magnetic-mass-bound* 已在临界等温线上保留任意预删物理键并证明三维折叠集判据。本文的 (5) 将代价写成实际的有限半径二点和，并对整段目标温度使用同一见证，用于混合温场、同一自由盒内的严格记录及热浴的物理时间。[已有的临界等温线](../../critical-3d-ising-lorentzian/work/field-scale-orbit.md) · [此前三维去边估计 (8)、(19)、(27)](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit/work/magnetic-mass-bound.md)

取 \(t=\beta_c-\beta>0,\ h>0,\ a=\max\{t,h^{2/3}\}\)，其中 \(h\) 是每个站点相同的普通磁场，场项为 \(h\sum_x\sigma_x\)。记 \(C_{\beta,h}(x,y)\) 为无限体积截断二点，\(m=\lim_{r\to\infty}-r^{-1}\log C_{\beta,h}(0,re_1)\)，\(\chi=\sum_x C_{\beta,h}(0,x)\)，\(M(\beta,h)=\langle\sigma_0\rangle_{\beta,h}\)。在 \(p_*=3/2\) 分支上，沿任意 \(a\downarrow0\) 的混合温场序列，真正截断二点的轴向逆长度及磁化率满足
\[
             m(\beta,h)=a^{2/3+o(1)},\qquad
             \chi(\beta,h)=a^{-1+o(1)},\qquad
             M(\beta,h)/h=a^{-1+o(1)}.                                \tag{1}
\]
在这个端点，相距 \(r\le a^{-2/3+\eta}\) 的单点对保持原临界二点的 \(1-o(1)\) 比例，在速率一热浴的 \(c r^2/\log r\) 时滞上仍可读取。严格记录上的 Binder 判据 (11) 使用同一自由盒内的常数级比较。

## 可以迁移的骨架估计

记 \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_{\beta,0}\)、\(q(r)=G_{\beta_c}(r e_1)\)、\(S(r)=\sum_{|z|_\infty\le r}G_{\beta_c}(z)\)，\(M(h)=\langle\sigma_0\rangle_{\beta_c,h}\)。本稿采用的三个端点输入为
\[
 G_{\beta_c}(x)=(1+|x|)^{-3/2+o(1)},\qquad
 m_L^+=L^{-3/4+o(1)},\qquad
 L_{\rm sh}(\beta_c-t)=t^{-2/3+o(1)}.                                \tag{2}
\]
\(m_L^+\) 是零场全正壁中心磁化，\(L_{\rm sh}\) 的定义使用射出和 \(\varphi_{\beta'}(S)<1/4\) 的纯模型有限见证，\(\varphi_{\beta'}(S)=\beta'\sum_{u\in S,v\notin S:\,u\sim v}G_{S,\beta'}(0,u)\)。半径和距离均用格点最大范数。(2) 是仓库先前提出并在本单元采用的三维分支结论。Panis 的定理 1.1–1.2 以及命题 4.3–4.4、引理 5.1 的陈述都限定 \(d\ge4\)。以下只用其骨架恒等式和可逐项重做的局部步骤，高维磁化、热锐长度和边界代价改由 (2) 给出。[本单元的三项端点输入 (13)](cavity-scale.md) · [Panis 预印本及定理范围](https://arxiv.org/html/2608.24868v1#S1.SS2)

在任意有限物理子图中采用鬼点边排在本点所有真实格边之后的约定。\(K_F(x,y)\) 是从 \(x\) 到第一次抵达 \(y\) 之前均未抵达鬼点的骨架权重和，\(K_F^S\) 还要求整段留在 \(S\)。图 \(F\) 可以预先删去任意**物理**边，所有站点的真实 \(h\) 仍保留。骨架拼接要删去此前查过的全部边。用 \(C_{\beta,h}(x,y)\) 表示截断二点。对任意这样的 \(F\) 和 \(0\le J_e\le\beta_c\)，
\[
 0\le C_{F,J,h}(x,y)\le K_{F,J,h}(x,y)\le G_{\beta_c}(x-y),
 \qquad
 \sum_y K_{F,J,h}(x,y)\le C_\beta M(h)/h\quad(0<h\le h_0).           \tag{3}
\]
第一式是命题 3.8 再用 GKS。第二式是命题 3.9 需要的方向。直接证明时，在每一条到 \(y\) 的首达前缀后立即接鬼点边。给定前缀后，这个单步的骨架权（以余图无源配分归一）至少为 \(c_\beta\tanh h\)：高温展开提取 \(\tanh h\)，强制余图中 \(y\) 的至多六条格边及一条鬼边均未被占用，去除这些边的无源配分比以 \(e^{-(6\beta_c+h_0)}\) 从下控制。按 \(y\) 和前缀相加，所得互不重复的带鬼记录是 \(\langle\sigma_x\rangle_{F,J,h}\) 的一部分。GKS 给后者至多为 \(M(h)\)。该证明允许其余记录在最后通向鬼点的站点上有早先回访。[骨架拼接、去边和行和](https://arxiv.org/html/2608.24868v1#S3.SS3)

写 \(\Psi_{F,\beta,h}(S)=\beta\sum_{u\in S,v\notin S:\,u\sim v}K^S_{F,\beta,h}(0,u)\)。如果一个包含零、位于 \(Q_n\) 的随机集合满足
\[
             \sup_{E\subset E(\mathbb Z^3)}
                   \mathbb E_{\mathcal S}\Psi_{E^c,\beta,h}(\mathcal S)
                             \le\tfrac12,                                \tag{4}
\]
则在全格及其任意去边图，距离 \(r\ge 10(n+1)\) 的 \(K\) 至多为 \(Cq(\lfloor c r\rfloor)e^{-cr/(n+1)}\)。这个三维版本的证明如下。按首次出 \(S\) 的格边 \(uv\) 分割，并从内侧 \(u\) 的首次到达处分开。此前前缀的和至多为 \(K^S_F(0,u)\)。若在 \(u\) 绕行后才通过 \(uv\)，这些中段都属于以 \(u,v\) 为源且 \(uv\) 为奇边的同一余图电流，以该余图无源配分归一后的总权至多为 \(\tanh\beta\)。在高温奇偶图去掉该条固定奇边，源消去，余真空权至多为整份真空和。这样保留了首次到 \(u\) 与实际出壳间可能有的全部回访。出壳后的尾段用所有相应删边图的 \(K\) 上确界支付。先对集合平均再取删边上确界，每次最多位移 \(n+1\)，迭代 \(\lfloor r/[2(n+1)]\rfloor\) 次。最后用 (3)、MMS 将余下传播上盖于 \(q(\lfloor c r\rfloor)\)。此步既不要求 \(K\) 随域单调，也不要求截断二点本身满足 Simon–Lieb。[Panis 引理 4.1 及随机集迭代](https://arxiv.org/html/2608.24868v1#S4)

## 三维折叠边界的费用

固定 \(\beta_c/2\le\beta'<\beta\le\beta_c\)，在 \(Q_{n/2}\) 内的键上将 \(J(\lambda)\) 从 \(\beta'\) 线性增至 \(\beta\)，外部键全程取 \(\beta\)。对 \(n\) 取大偶数，令 \(\mathcal S_n\) 是 Panis (5.11)–(5.12) 中对六个坐标面折叠**同一个**临界零源电流、去掉可达各镜面的点所得的交集，再条件于包含零。对 \(2\le s\le n/4\)，定义
\[
 P_n=1+q(\lfloor n/8\rfloor)\left[
          S(3n)+n\left(1+\sum_{j=1}^{4n}(1+j)q(j)\right)\right].
\]
存在仅与格点模型有关的常数，使这个真实集合的有场射出和满足
\[
 \sup_E E\Psi_{E^c,\beta,h}(\mathcal S_n)
 \le C\left[
 q(\lfloor n/8\rfloor)S(s+2)
 +P_n\,\exp\{-cs/(1+L_{\rm sh}(\beta'))\}
 +(\beta-\beta')P_n M(h)/h\right].                                  \tag{5}
\]
该有限尺度式在使用 (2) 之前成立。取整数半径的固定倍数、取整的误差可统一到常数中。

为证第一步，折叠换源给未条件集合的 \(\Pr(0\notin\mathcal S_n)\le6q(2n)\)，故条件化最多损失两倍。对 \(|a|_\infty\le n/2\)，\(E\varphi_{\beta_c}^a(\mathcal S_n)\) 由 Panis (6.3)、(6.6) 的有界个镜像和上盖。每个和的项为
\((G_{\beta_c}(a-x)-G_{\beta_c}(a-\mathcal R_n x))G_{\beta_c}(y-\mathcal R_n y)\)，其中 \(x\sim y,\ x,y\in Q_n\)，旋转后的 \(a\) 仍在 \(Q_{n/2}\)。对于 \(x_1\le3n/4\)，第二项至多为 \(Cq(\lfloor n/8\rfloor)\)，直接求和第一项的正上界得 \(Cq(\lfloor n/8\rfloor)S(3n)\)。对于 \(x_1>3n/4\)，写 \(k=n-x_1\)。轴向正转移谱给镜像差至多为 \(C(k/n)q(\lfloor n/8\rfloor)\)，这是文中 (6.11) 的三维同一计算。具体可对相距至少 \(n/4\) 的轴向转移 \(T^l(I-T^{2k})\) 用 \(0\le T^l(I-T^{2k})\le C(k/l)T^{\lfloor l/2\rfloor}\)，再用 Schwarz 去掉切向平移。每层有 \(O(n^2)\) 个位置，第二项按离镜面距离求和得到 \(Cn q(\lfloor n/8\rfloor)[1+\sum_{j\le4n}(1+j)q(j)]\)。这就证明了对所有内根的 \(CP_n\) 上界。若根为零且只计 \(|x|_\infty\le s\) 的射出项，无需镜像差，第一部分直接给 \(C q(\lfloor n/8\rfloor)S(s+2)\)。用到的反射换源是适用于三维的有限图组合恒等式。[反射换源原证，引理 2.3–2.4](https://arxiv.org/html/2404.05700v2#S2) · [Panis 的折叠项与梯度 (6.3)–(6.11)](https://arxiv.org/html/2608.24868v1#S6)

其次估计零场 \(J(0)\) 的射出和。半径 \(s\) 以外的边界项可用普通 Simon–Lieb 先穿过 \(k=\lfloor s/[2(L_{\rm sh}(\beta')+1)]\rfloor\) 个平移的纯 \(\beta'\) 锐长度见证。所有这些小集在冷核心内，若与 \(\mathcal S_n\) 相交则应用 GKS 将其内部传播上盖到完整小集。每层求和支出至多 \(1/4\)。最后根仍在 \(Q_{n/2}\)，余下临界边界总和取上述 \(CP_n\) 的期望。具体在边界端点超出 \(Q_s\) 时，两点不可能同在已经走过的小集，Simon–Lieb 的未出集项均为零。加上半径 \(s\) 内的漏项即得 (5) 的前两项。这里允许 \(s/n\to0\)。

最后将在 \(\Psi\) 外乘的 \(\beta\) 固定，仅微分 \(K^S\)。对一条已探索骨架的 \(J_e\) 微分，路径的乘积因子由 \(C\mathbf1_{\{e\in\bar\gamma\}}\rho(\gamma)\) 上盖，删去探索边的配分比导数所产生的其余项由 GKS 给出非正符号。所选 \(J_e\ge\beta_c/2\)。若 \(e\) 已探索，它的一个端点 \(a\) 被路径到达过。在首次到 \(a\) 后，将后段上盖为 \(G_{S,\beta_c}(a,x)\)，前段为 \(K_{E^c,J(\lambda),h}(0,a)\)。对边界求和、集合取平均，温导遂至多为 \(C(\beta-\beta')P_n\sum_a K_{E^c,J(\lambda),h}(0,a)\)。原场行和 (3) 给最后一项。未升温的射出和由 GKS 和 (3) 上盖为零场 \(J(0)\) 的射出和乘 \(\beta/\beta'\le2\)。这些有限图型估计不依赖体积，随后可随原场自由盒穷竭。[逐键导数，命题 3.11](https://arxiv.org/html/2608.24868v1#S3.SS3) · [Panis 的内盒插值 (5.1)–(5.10)](https://arxiv.org/html/2608.24868v1#S5.SS1)

## 混合温场的质量与真实时间

均匀场行和用已有的临界磁化上界，折叠代价由 (2) 计算，合为
\[
            M(h)\le h^{1/3-o(1)},\qquad P_n\le n^{o(1)} .               \tag{6}
\]
第二项中，远面为 \(n^{-3/2+o(1)}n^{3/2+o(1)}\)，近面为 \(n^{1-3/2+o(1)}n^{1/2+o(1)}\)。[端点磁化的已有估计 (7)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md)

给定 \(h\) 和任意小的 \(\delta>0\)，置 \(n\asymp h^{-4/9-\delta}\)，取 \(\beta'=\beta_c-h^{2/3+\eta}\)，其中 \(\eta>0\) 足够小。对整段 \(\beta'\le\beta\le\beta_c\) 和所有预先删边，取同一个 \(s=\lfloor n^{1-\kappa}\rfloor\)、\(\kappa>0\) 足够小，使 \((4/9+\delta)(1-\kappa)>4/9+2\eta/3\)。由 (2)，\(s/L_{\rm sh}(\beta')\) 至少为 \(1/h\) 的某个正幂。内漏项为 \(n^{-3\kappa/2+o(1)}\)，温导项为 \(h^{\eta-o(1)}\)，(5) 趋零。因此 (4) 可在上述各温度的同一自由盒中使用，给轴向逆长度下界 \(c_\delta h^{4/9+\delta}\)。对于 \(\beta<\beta'\)，由 \(C_{\beta,h}\le G_\beta\) 和纯锐长度见证的迭代，\(m(\beta,h)\ge c/(1+L_{\rm sh}(\beta))\ge h^{4/9+(2/3)\eta+o(1)}\)。同一纯质量下界 \(t^{2/3+o(1)}\) 适用于两区。合并即得 (1) 所需的逆长度下界。

反向需要真正的有场截断二点。纯亚临界的坐标谱和 MMS 给
\(G_{\beta_c-t}(z)\le q(\lfloor c|z|\rfloor)\exp[-c|z|/(1+L_{\rm sh}(\beta_c-t))]\)。例如在轴向提取半数距离的谱质量，再用温度单调及临界轴包络。由 (2) 求和，亚临界纯泡 \(B_{\beta_c-t}=\sum_z G_{\beta_c-t}(z)^2\le t^{-o(1)}\)，且 \(\chi(\beta_c-t,0)\le t^{-1-o(1)}\)。Lebowitz 的逐键温度导数给 \(\partial_\beta G_\beta(x)\le C B_\beta\)，由两条平移二点卷积的 Schwarz 即得。积分到临界，加上 GKS 的带场原始二点下界及 GHS 的截断上界，得到均匀于 \(x\) 的
\[
 0\le G_{\beta_c}(x)-C_{\beta,h}(0,x)
            \le t^{1-o(1)}+h^{2/3-o(1)} .                              \tag{7}
\]
纯温度或纯磁场为零时删去对应项。因此对任意固定 \(\eta>0\)（小于 \(2/3\)），
\[
 \inf_{|x|\le a^{-2/3+\eta}}
      \frac{C_{\beta,h}(0,x)}{G_{\beta_c}(x)}\longrightarrow1 .
 \tag{8}
\]
由二元自旋条件化和 FKG，\(C(x,z)\ge C(x,y)C(y,z)/(1-\langle\sigma_y\rangle^2)\)。在轴上分段取长 \(r=\lfloor a^{-2/3+\eta}\rfloor\)，有 \(m(\beta,h)\le-\log C(0,re_1)/r\le C(\log r)/r\)。让 \(\eta\downarrow0\) 得逆长度上界。求和 (8) 给磁化率下界 \(r^{3/2+o(1)}\)。反向由 GHS 的磁化凹性和温度单调性有 \(\chi(\beta,h)\le M(\beta,h)/h\le\min\{\chi(\beta,0),M(h)/h\}\)。代入 (6) 和纯热侧上界即得 (1)。[本单元已采用的纯锐长度与谱质量迭代](cavity-scale.md) · [亚临界泡和温导的原模型界](thermal-window.md)

对所有位移亦有带任意小幂余量的双侧空间界。固定 \(0<\varepsilon<2/3\)，写 \(r=|x|_\infty\)。对充分小的 \(a>0\)，
\[
 c_\varepsilon (1+r)^{-3/2-\varepsilon}
       e^{-C_\varepsilon r a^{2/3-\varepsilon}}
 \le C_{\beta,h}(0,x)\le
 C_\varepsilon (1+r)^{-3/2+\varepsilon}
       e^{-c_\varepsilon r a^{2/3+\varepsilon}} .                      \tag{8a}
\]
上界在热尺度占优时对纯热谱取出半数距离，余下用临界幂。在磁尺度占优时，当 \(\beta\ge\beta'\) 使用上述去边一致的见证并在最后半段仍用临界幂，当 \(\beta<\beta'\) 用同一纯热谱。取 \(\delta,\eta\) 使所花的幂余量小于 \(\varepsilon\)。下界在 \(r\le r_0=\lfloor a^{-2/3+\varepsilon/2}\rfloor\) 用 (8)。在 \(r>r_0\) 时，沿至多 \(3r\) 格长的轴向折线，以长度不超过 \(r_0\) 的线段串接，至多要 \(6r/r_0\) 段。每段的负对数费用至多 \(C_\varepsilon\log(2+r_0)\)，上述条件 FKG 使费用相加，而 \(\log(2+r_0)/r_0\le C_\varepsilon a^{2/3-\varepsilon}\)。

在 \(r\to\infty,\ r\le a^{-2/3+\eta}\) 取两个预定的单点，间隔 \(r e_1\)，对同一 \(\beta,h\) 运行平稳速率一原热浴。逐场局域时间估计将滞后 \(T\) 的二点同等时值之差上盖于 \(C[e^{-cr}+e^{-cr^2/(1+T)}]\)。由 (8)，到 \(T=c_0r^2/\log r\) 的所有时滞都保持相对误差 \(o(1)\)，其中 \(c_0>0\) 固定且充分小。原站边 Langevin 的跨源质量也有相同结论，只保留停留于中间宽壳的物理时间至少为 \(c_0r^2/\log r\) 的记录，已有短穿越界使舍去部分为 \(o(G_{\beta_c}(re_1))\)。[原热浴的逐场空间时滞](screening-clock.md) · [Langevin 隔层内的实际停留](field-barrier-time.md)

单个自旋的物理时间可以直接读取这个混合尺度。速率一热浴令 \(F_x=\sigma_x\)，站边 Langevin 令 \(F_x=z_{x,\mathrm{site}}/s_0\)，其中 \(s_0>1\) 是固定提升系数。设 \(A_F(T)=\operatorname{Cov}_{\beta,h}(F_0(0),F_0(T))\)。每个固定 \(0<\epsilon<1/4\) 都有 \(c_\epsilon,C_\epsilon>0\)，使充分小的 \(a>0\) 和所有 \(T\ge0\) 满足
\[
 A_F(T)\ \ge\ c_\epsilon(1+T)^{-3/4-\epsilon}
                 \exp[-C_\epsilon T a^{4/3-\epsilon}].                 \tag{8b}
\]
两个时钟的异点等时值均为 \(C_{\beta,h}(0,x)\)，自身方差至多 \(1+s_0^{-2}\)。对 Langevin，跨点迟于 \(T\) 的正响应积分恰等于 \(\operatorname{Cov}(F_0(0),F_x(T))\)，总年龄不足 \(T\) 的路径其隔层内停留必不足 \(T\)。平移不变性和半群 \(P_{T/2}\) 的 Schwarz 给 \(A_F(T)\ge|\operatorname{Cov}(F_0(0),F_x(T))|\)。这些等式可先在有限自由盒内用响应表示，在固定 \(x,T\) 穷竭后用平移；有限时间扩散用同噪声局域比较。[站点线性读数及正响应积分](langevin-response.md) · [格点扩散的同噪声耗尽](cavity-clock.md)

具体取 \(U=2+T,\ b=a^{2/3-\delta}\)，令 \(r=\lceil K(\sqrt{U\log U}+bU)\rceil\)。在 (8a) 下界使用小的 \(\delta>0\)。当 \(K\) 充分大，\(r^2/U\) 同时大于 \(K b r\) 及 \(K^2\log U\)，\(r\) 自身也远大于 \(\log(1+r)+br\)。因此两项短传播误差之和至多为等时下界的一半。对于剩下的等时项，\(br\le\eta\log U+C_{K,\eta} b^2 U+C_{K,\eta}\)，且
\[
 \log(1+r)\le (1/2+\eta)\log U+C_{K,\eta}(1+b^2U).
\]
后一式由 \(1+r\le C_K\sqrt U(1+\sqrt{\log U})(1+b\sqrt U)\) 得到。先取 \(\delta,\eta\) 足够小，(8a) 的幂损及 \(b^2=a^{4/3-2\delta}\) 即给 (8b)。

于是两个单站读数的积分自相关对任意 \(\epsilon>0\) 都至少为 \(c_\epsilon a^{-1/3+\epsilon}\)，直接在 \(T\le a^{-4/3+\delta}\) 积分 (8b) 而后重选小余量即可。设 \(\nu_F\) 为中心化单站读数对真实正生成元的谱测度。对每个 \(0<\omega<4/3,\ \eta>0\)，当 \(a\downarrow0,\ \lambda\downarrow0,\ \lambda\ge a^{4/3-\omega}\) 时有
\[
                     \nu_F([0,\lambda])\ge c_{\omega,\eta}
                              \lambda^{3/4+\eta}.                       \tag{8c}
\]
取 \(T=K\log(1/\lambda)/\lambda\)，\(K>2\)。在 (8b) 中选 \(\epsilon<\min(\eta/2,\omega/2)\)，则 \(T a^{4/3-\epsilon}=o(1)\)。频率大于 \(\lambda\) 的贡献至多 \(e^{-\lambda T}\operatorname{Var}F\)，由此得 (8c)。若只问单站读数的谱底，任意充分小的轴向空间质量 \(m\) 都给 \(\inf\operatorname{supp}\nu_F\le C m^2\)。事实上先固定温场，以 \(r\to\infty\)、\(T=c r/(m+\epsilon)\) 取上述短传播界，等时值由质量定义至少为 \(e^{-(m+\epsilon)r}\)，选择小 \(c\) 后其一半保留到时间 \(T\)。再以 \(A_F(T)\le\operatorname{Var}F\,e^{-T\inf\operatorname{supp}\nu_F}\) 并让 \(\epsilon\downarrow0\) 即得。(8c) 进一步控制同一个自旋实际承担的慢频权重。

## 严格记录上的四阶检验

写 \(Y_R=V_R^{-1/2}\sum_x\varphi(x/R)\sigma_x\)，其中 \(V_R\) 取该和的无限临界零场方差，原 Binder 缺口为 \(D_R=3-\langle Y_R^4\rangle_{\beta_c,0}\)。这个部分只要求一串二点记录上两枚相距 \(cR\) 的固定比例正体窗在 \(Q_{MR}\) 自由盒中有 \(C_{Q_{MR},0}(A,B)\ge c_0>0\)。均按 \(\sqrt{V_R}\asymp\sqrt{R^3\chi_R}\) 归一，窗口内系数至多为 \(C/\sqrt{V_R}\)，\(M\) 固定。记录还给在格距 \(c'R\) 及以上有 \(G_{\beta_c}(z)\le C_{c'}\chi_R/R^3\)。这种正体窗随固定充分大的 \(M\) 可从严格记录的二点包络和自由壁镜像比较取得。设 \(W=V_R^{-1/2}\sum_{Q_{MR}}\sigma_i\)，实际均匀场 \(h\) 的场项为 \(uW\)，其中 \(u=h\sqrt{V_R}\)。有限平移覆盖及零场四阶 Ursell 的铁磁域单调给
\(-\kappa_{4,Q_{MR},0}(W)\le C_M D_R\)。Lee–Yang 乘积对任一实数 \(u\) 给
\[
 0\le\operatorname{Var}_0W-\operatorname{Var}_{uW}W
       \le \tfrac12 u^2[-\kappa_{4,0}(W)] .
\]
例如对每个 \(\log(1+b u^2)\) 的二阶导数逐项作差即可。对非负场，GHS 使每一对原格点的协方差损失非负。因而两窗也满足
\[
 C_{Q_{MR},h}(A,B)\ \ge\ c_0-C_M h^2 V_R D_R .                        \tag{9}
\]
在 (4) 成功的尺度 \(n\le cR\)，自由盒可作为预删掉外缘物理键的全格使用。迭代的末段在距另一窗至少 \(c'R\) 处才停。记录的纯二点上界支付两端系数和的乘积，于是
\[
                C_{Q_{MR},h}(A,B)\le C_M e^{-cR/(n+1)}.                \tag{10}
\]
在这些原格真实窗上还可以直接测到 (9) 的骨架含义。对零场从 \(A\) 到 \(B\) 的实际首达骨架 \(\gamma\)，以其根源系数乘 \(\rho_0(\gamma)\) 归一成概率 \(\Pi_0\)。每条路的已查边 \(\bar\gamma\) 均为物理格边。记 \(F\) 为整个自由盒，定义
\[
 \ell_\gamma(u)=\log\mu_{F,0}e^{uW}
                -\log\mu_{F\setminus\bar\gamma,0}e^{uW}\ge0,\qquad
 v_\gamma=\operatorname{Var}_{F,0}W
                     -\operatorname{Var}_{F\setminus\bar\gamma,0} W\ge0.
 \tag{10a}
\]
由 Panis 的准确骨架权 (3.12)，\(\rho_{uW}(\gamma)/\rho_0(\gamma)=e^{-\ell_\gamma(u)}\)。磁场积分子在两个配分函数上的均值差由 GKS 非负，给 \(\ell_\gamma\ge0\)。因为零场的 \(K\) 与真实二点相等，(3)、(9) 给
\[
 E_{\Pi_0}[1-e^{-\ell_\gamma(u)}]
     \le\frac{C_{F,0}(A,B)-C_{F,uW}(A,B)}{C_{F,0}(A,B)}
     \le C_M u^2 D_R,\qquad
 E_{\Pi_0}v_\gamma\le
       \frac{-\kappa_{4,F,0}(A,B,W,W)}{C_{F,0}(A,B)}\le C'_M D_R .
 \tag{10b}
\]
第二式在同一有限图取 \(u\to0\)，使用 \(\ell_\gamma''(0)=v_\gamma\)。若 \(u=o(D_R^{-1/2})\)，带场下从两窗相连且未命中鬼点的整份有序骨架记录，与纯态记录的总变差趋零，因其新密度恰为 \(e^{-\ell_\gamma(u)}/E_{\Pi_0}e^{-\ell_\gamma(u)}\)。这允许场强以方差归一单位趋于无穷。[磁骨架的物理去边配分比](https://arxiv.org/html/2608.24868v1#S3.SS2)

在同一 \(Q_{MR}\) 带场热浴上令 \(P_T\) 为速率一半群，把两枚完整正窗一次作为探针。GHS 使中心化 \(A,B\) 的二阶范数一致有界。原逐站热浴的空间时滞定理对每个 \(T\ge0\) 给
\[
 \operatorname{Cov}_h(A,P_TB)
 \ge c_0-C_M u^2D_R-C_M e^{-c\min(R,R^2/(1+T))}.                     \tag{10c}
\]
热浴的逐点正响应使 (10) 也上盖左侧。站边 Langevin 的跨壳路径用同一两窗，自方差加上提升噪声后的 \(D_\pm\) 仍有界。隔层短穿越估计把层内实际停留少于 \(T\) 的响应上盖为 \(C_M e^{-c\min(R,R^2/(1+T))}\)，留下的响应也满足 (10c)，调整常数即可。特别当 \(u^2D_R\) 足够小，两个原时钟到固定小倍 \(R^2\) 仍保留常数级远窗信号，各自的平稳谱隙至多为 \(C_M/R^2\)。取 \(T=o(R^2)\) 则舍去的质量为 \(o(1)\)。[整窗热浴的空间时滞及谱隙界 (1)](screening-clock.md) · [Langevin 穿隔层的时间 (2)](field-barrier-time.md)

合并 (9) 和 (10) 给
\[
 D_R\ \ge\
 \frac{[\,c_0-C_M e^{-cR/(n+1)}\,]_+}{C_M h^2 V_R}.                  \tag{11}
\]
因此，在 \(h\sqrt{V_R}\) 有界时，若能在无界记录上以足够小的 \(n/R\) 通过 (5) 或直接通过 (4)，就得到原 Binder 正子列。若只知道全空间截断二点的极远谱质量，则在这里仍须核对同一自由盒的去边上界。(1) 在端点把磁长度与归一化窗口同时定到同一个对数幂，尚未给 (11) 的常数级分离。端点已有全部尺度的 \(D_R\ge R^{-o(1)}\)，这里独立的新读数是**均匀实场**的去边骨架见证、两参数物理质量和相应的真实晚时信号。[严格记录的自由盒远窗](cavity-scale.md) · [Ursell 域单调及勘误的使用范围](disorder-boundary.md) · [端点已有四点下界](endpoint-screening-test.md)

同一对原格远窗也可在真实降温 \(t>0\) 后检验 (11)。记 \(F=Q_{MR}\)，
\(\mathcal L_R(t)=C_{F,\beta_c,0}(A,B)-C_{F,\beta_c-t,0}(A,B)\)。这是零磁场中直接可测的两温损失。若 (4) 在 \(\beta=\beta_c-t,h\) 的尺度 \(n\) 成功，则
\[
 D_R\ge\frac{[c_0-\mathcal L_R(t)-C_M e^{-cR/(n+1)}]_+}
                 {C_M h^2 V_R},\qquad
 \mathcal L_R(t)\le C_M \frac{R^3}{\chi_R}
  \int_0^t\min\!\left(B_{\beta_c-s},
             \sum_{|z|\le 2MR+2}G_{\beta_c}(z)^2\right)ds.             \tag{12}
\]
确实，原始四点 Ursell 的绝对值在降温后逐项减小，(9) 的场损仍以同一临界 \(D_R\) 支付。对两项零场自旋的温度导数用 Lebowitz 的两条二点乘积之和，在 \(F\) 的键上用 Schwarz 给每一对根相同的泡上界。两窗系数和的乘积至多 \(C_M R^3/\chi_R\)，遂得 (12)。若严格记录有下至格距一的二点上包络 \(C(\chi_R/R^3)(R/(1+|z|))^{p'}\)，其中 \(p'<3/2\)，有限泡至多为 \(C_M\chi_R^2/R^3\)。此时 \(t\le c_M/\chi_R\) 保证 \(\mathcal L_R(t)\le c_0/4\)，故常量级 Binder 检验和 (10c) 的 \(R^2\) 时钟可同时保留这样一整段非零降温。一般记录仍可直接使用测得的 \(\mathcal L_R(t)\)。[原格二点的真实温度导数](thermal-window.md) · [严格记录上的二点平方和](field-barrier-time.md)

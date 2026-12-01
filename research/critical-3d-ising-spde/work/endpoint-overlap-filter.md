# 端点错位重叠的条件协方差

2026-11-30，作者推导。在 \(p_*=3/2\) 的一组正下密度记录上，用同两份真实临界构型计算两个重叠，把其中一个重叠的第二层平移一段宏观距离。两个重叠各自的方差发散，交叉协方差却有与尺度无关的正上下界。若原磁化高斯化，观测同位重叠的带噪站点资料以后，几乎所有这种错位的平均后验交叉协方差都必须趋零。检验可以用真实逐点热浴延迟读取，在固定资料强度下具有一致有界的采样方差。另在实际平方泡确定的较弱强度上，只看仪器的一个自然投影，无论对这个投影如何作非线性估计，都严格留下可计算的交叉协方差比例。

## 两份原构型上的错位

设 \(N=R^3,\ \chi=\chi_R,\ h=\chi/N,\ J=\chi^2/N,\ B_R=\sum_{|x|_\infty\le R}G(x)^2\)。采用端点已有的正下密度记录。在所用固定倍数的盒上，对某个固定 \(3/2<p<2\) 有
\[
 ch\le G(i-j)\le Ch[R/(1+|i-j|_\infty)]^p,\qquad
 J\to\infty,\quad M_R=B_R/J\to\infty.                                  \tag{1}
\]
下文只用这些二点输入及原零场自旋的不等式。无需为 \(M_R\) 指定对数速率。[端点记录及三段卷积，式 (1)–(3)](endpoint-bubble.md)

取同一无限自由态的两个独立样本 \(\sigma,\tau\)。选非零非负的光滑紧支窗 \(\psi\)，记 \(b_i=\psi(i/R)/\chi\)。取固定 \(0<\delta_0<\delta_1\) 及格点环 \(\mathcal A_R=\{\ell:\delta_0R\le|\ell|_\infty\le\delta_1R\}\)。可把窗及其所有平移放在题面探针正平台的小立方内，只需在开始时选择足够小的固定窗及 \(\delta_1\)。在包含窗的体域测量
\[
 O_i=\sigma_i\tau_i,\qquad Z_i=\sqrt s\,O_i+g_i,\quad t=sJ,\qquad
 \Psi_\ell=\sum_i b_i\sigma_i\tau_{i+\ell}.                              \tag{2}
\]
各 \(g_i\) 是独立于热样本的独立标准高斯。全部错位标记使用同一个 \(Z\) 和同两份构型。令 \(V=E\Psi_0^2\)，由平移不变性每枚 \(\Psi_\ell\) 的方差都是 \(V\)。两层独立给出
\[
 \frac{V}{M_R}\longrightarrow\int\psi^2,\qquad
 c_\ell=E(\Psi_\ell\Psi_0)
  =\sum_{ij}b_i b_j G(i-j)G(i+\ell-j),\qquad
        0<c\le c_\ell\le C\quad(\ell\in\mathcal A_R).                  \tag{3}
\]
首式更一般地给两枚同位窗 \(\psi,\eta\) 的协方差除以 \(M_R\) 后趋于 \(\int\psi\eta\)。按位移 \(z\) 求和，\(|z|_\infty\le\epsilon R\) 时格胞内积 \(N^{-1}\sum_i\psi(i/R)\eta((i-z)/R)\) 与 \(\int\psi\eta\) 相差至多 \(o_R(1)+C\epsilon\)，其余支撑内位移的平方泡在 (1) 下至多 \(C_\epsilon J\)。先取 \(R\to\infty\) 再取 \(\epsilon\downarrow0\) 即得。因而光滑窗改变符号仍有 \(\int\psi^2\) 的方差。对第二式，每个 \(j\) 到 \(i,i+\ell\) 的两段中至少一段长于 \(\delta_0 R/2\)，该段至多 \(Ch\)，另一段的行和至多 \(C\chi\)。下界对两段都用 (1) 和 \(\sum b_i\asymp1/h\)。

## 完整站点资料的检验

写 \(D_R=3-EY_R^4\) 为题面磁化的方差归一缺口。对每个 \(\ell\) 记
\[
 L_\ell(t)=E\,{\rm Cov}(\Psi_\ell,\Psi_0\mid Z).
\]
在 (1) 的尺度上，全部 \(t>0\) 满足
\[
 0\le L_\ell(t)\le c_\ell,\qquad
 \frac{1}{|\mathcal A_R|}\sum_{\ell\in\mathcal A_R}L_\ell(t)
       \le C\,D_R^{1/4}/\sqrt t .                                       \tag{4}
\]
因此在 \(D_R\to0,\ \sqrt{D_R}/t_R\to0\) 时，对环中均匀选取的错位有 \(L_\ell(t_R)/c_\ell\to0\) 依概率成立。反之，若至少比例 \(\rho>0\) 的错位仍有 \(L_\ell(t)\ge\varepsilon\)，则 \(D_R\ge c\,t^2(\rho\varepsilon)^4\)。固定 \(t,\rho,\varepsilon>0\) 时是原模型尺度无关的 Binder 判据。对环内任一半径 \(\delta R\) 的错位小盒也可取局部平均，右侧上盖乘 \(C\delta^{-3}\) 即可，要求 \(\delta R\ge1\)。单个预定错位的全资料上界目前只有 (4) 的第一式。

证明先在有限自由盒中条件于整幅 \(O\)。令 \(S=\{i:O_i=1\}\)，\(G_S\) 是诱导图 \(S\) 在 \(2\beta_c\) 的零场二点，则
\[
 Q_{ij}(O)=E[\sigma_i\tau_j\mid O]
  ={\bf1}_{i,j\in S}G_S(i,j)-{\bf1}_{i,j\in S^{\rm c}}G_{S^{\rm c}}(i,j).
                                                                            \tag{5}
\]
两站点分别在不同区域时，由两域的独立及零磁化得到零。GKS 给 \(Q_{ij}\) 随 \(O\) 增大。重叠律为 FKG 格测度，给定 \(Z\) 后只施加逐点实场，仍满足 FKG 格条件。故 \(E\,{\rm Cov}(\sigma_i\tau_j,\Psi_0\mid Z)\ge0\)。再者 \(E[Q_{ij}\mid Z]\) 与 \(E[\Psi_0\mid Z]\) 随各读数递增，\(Z=\sqrt s O+g\) 本身正关联，故全协方差分解给 (4) 的逐点上界。无限态取固定 \(R\) 后耗尽自由盒，最终式只涉及有限个自旋和有限维资料；后验期望可写成在各局部符号上求和的高斯混合比。[互补子图、局部倾斜与无限自由态](overlap-reconstruction.md)

记 \(\mathcal P=|\mathcal A_R|^{-1}\sum_{\ell\in\mathcal A_R}\Psi_\ell=\sum_{ij}P_{ij}\sigma_i\tau_j\)。在包含所有端点的正平台取一枚非负平滑包络 \(a\)，方差归一，\(a_i\asymp1/\sqrt{N\chi}\) 于所需位置。于是
\[
 0\le P_{ij}=\frac{b_i{\bf1}_{j-i\in\mathcal A_R}}{|\mathcal A_R|}
       \le C a_i a_j .
\]
设 \(H_a=(a\cdot\sigma)(a\cdot\tau)\)。逐项使用 (5) 的后验非负性，将 (4) 的平均上盖于 \(C E\,{\rm Cov}(H_a,\Psi_0\mid Z)\)。对 \(H_a\) 的完整站点高斯测量，已有有限维 Hermite 不等式
\[
 s\sum_i [E\,{\rm Cov}(H_a,O_i\mid Z)]^2\le C\sqrt{d_a},\qquad
             d_a=3-E(a\cdot\sigma)^4\le C D_R .
\]
该不等式的证明只用互补子图、真实条件 FKG 和独立仪器噪声。最后一步用包络支撑、四点缺口逐项非负及固定源方差比较。乘以 \(b\)，用 \(\|b\|_2\asymp1/\sqrt J\) 即得 (4)。这个系数比较也适用于错位环上任意权重不超过 \(C/N\) 的正平均。[全资料的有限维不等式，式 (3)–(5)](overlap-reconstruction.md)

## 共享读数的双样本与热浴时差

给定同一 \(Z\)，独立抽取两对后验自旋，以 \(\Delta\) 表示两对之间的读数差。则 \(E[\Delta\mathcal P\,\Delta\Psi_0]/2\) 就是 (4) 左方的错位平均。对每个固定 \(q\ge2\)，
\[
 \|\mathcal P\|_q\le C_q,\qquad
 \|\Delta\Psi_0\|_q\le2\|b\|_2\,\|g_1\|_q/\sqrt s\le C_q/\sqrt t.       \tag{6}
\]
第一式取大于等于 \(q\) 的偶次矩。热自旋偶矩非负，故对 \(P_{ij}\) 作逐项包络后，由两份独立原磁化的 Wick 矩上界支付。第二式在两份样本上分别减去相同的实际读数 \(b\cdot Z/\sqrt s\)。每份样本与 \(Z\) 的联合律都是原植入律，减完只剩高斯噪声。于是这枚双样本统计的二阶矩至多 \(C/t\)，即使 \(V\to\infty\) 也可在固定强度上直接估计。

每对后验自旋在时刻零解开条件，给两层分别运行原模型的单位点率连续时间零场热浴。令 \(\mathcal P(u)\) 为时间 \(u\) 的读数。对每对样本平均其 \(Z\) 后，恰是两份独立原平稳链。在这一乘积生成元下，\(\mathcal P\) 的 Dirichlet 型至多 \(C/\chi\)。在 \(\sigma_i\) 的更新中，贡献至多 \(E_\tau(\sum_jP_{ij}\tau_j)^2\le C a_i^2 a^{\mathsf T}Ga\)，\(\tau_j\) 更新同理，且 \(\sum_i a_i^2\le C/\chi\)。可逆谱演算遂给 \(\|\mathcal P(u)-\mathcal P(0)\|_2\le C\sqrt{u/\chi}\)。联合 (4)、(6) 得
\[
 \left|\tfrac12 E[\Delta\mathcal P(u)\,\Delta\Psi_0(0)]\right|
       \le\frac{C}{\sqrt t}\left(D_R^{1/4}+\sqrt{u/\chi}\right).
                                                                            \tag{7}
\]
其采样二阶矩仍至多 \(C/t\)。两份热浴的更新在给定零时构型后可独立进行。这个时差只使用原临界热浴的 Dirichlet 型。固定 \(t>0\)、\(u=o(\chi)\) 时，错位平均检验保留 (4) 的判别力。

## 一枚标量读数留下的确切比例

按实际的同位方差选择单点精度。固定 \(0<\lambda<\infty\)，令
\[
 s=\frac{\lambda\|b\|_2^2}{V}\asymp_\psi\frac{\lambda}{B_R},\qquad
 W=\Psi_0/\sqrt V,\qquad
 F=b\cdot Z/\|b\|_2=\sqrt{\lambda}\,W+g_0.                             \tag{8}
\]
\(g_0\) 与自旋独立且服从标准正态。无须对 \(D_R\) 加假设，整个固定错位环一致满足
\[
 \sup_{\ell\in\mathcal A_R}
 \left|\frac{E\,{\rm Cov}(\Psi_\ell,\Psi_0\mid F)}{c_\ell}
                 -\frac1{1+\lambda}\right|\longrightarrow0 .            \tag{9}
\]
条件期望在全部可测的标量函数上最优。(9) 允许各错位自身的二阶矩发散。

先证 \(W\Rightarrow N(0,1)\)。写 \(B=\operatorname{diag} b,\ K=B^{1/2}GB^{1/2}\)。有 \(V={\rm tr}K^2,\ \|K\|\le C,\ {\rm tr}K^4\le C\)。例如在 (1) 的宏观包络平台上，取 \(w_i=a_i/(Ga)_i\) 得 \(b_i\le C w_i\)。\(T=\operatorname{diag}(\sqrt w)G\operatorname{diag}(\sqrt w)\) 的三段行核有 \(T^k_{ij}\le C u_i u_j\ (k\ge3)\)，其中 \(u_i=\sqrt{a_i(Ga)_i}\) 且 \(\|u\|_2=1\)。正路径逐项比较给 \({\rm tr}K^4\le C\,{\rm tr}T^4\)。把两层换为独立 \(N(0,G)\) 向量，竖键配分函数为 \(Z_{\rm G}(\gamma)=\det(I-\gamma^2K^2)^{-1/2}\)，故其对数在固定小圆盘上等于 \(\gamma^2V/2+O(|\gamma|^4)\)。在固定小实 \(|\gamma|\) 上，四个竖键标记的 Wick 比较给
\[
 0\le Z_{\rm G}(|\gamma|)-E e^{|\gamma|\Psi_0}
                    \le C|\gamma|^4 Z_{\rm G}(|\gamma|).                \tag{10}
\]
具体地，四个标记和的每项有一枚 \(q_{ijkl}=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\)，另有两段同层倾斜高斯协方差。由 \(b\le Cw\) 及上述三段界，每段至多 \(\widehat G_{ij}=G(i-j)+C h\) 于全部端点。四点换源给交叉上界 \(q_{ijkl}\le2G(i-k)G(j-l)\)，每种配对下的总和至多 \(2{\rm tr}[(B^{1/2}\widehat G B^{1/2})^4]\)，因为四段组成一个圈。它一致有界，所加秩一项的迹为 \(Ch\sum b_i\le C\)。两层都可放四标记，常数吸收所有配对。两种配分函数的偶次幂级数差非负，故复 \(\gamma\) 的绝对误差由 (10) 的实正误差上盖。取 \(\gamma=z/\sqrt V\)，得在每个固定复圆盘上 \(E e^{zW}=e^{z^2/2}+O_z(V^{-2})\)。[四枚竖键的原自旋比较，式 (3)](vertical-gaussian.md) · [端点三段核，式 (3)](endpoint-bubble.md)

对 \(\ell\in\mathcal A_R\) 定义一维测度
\[
 d\nu_{\ell,R}(x)=\frac{\sqrt V}{c_\ell}
                         E[\Psi_\ell{\bf1}_{W>x}]\,dx .
\]
由 (5) 及零场重叠 FKG，它非负。由 \(E\Psi_\ell=0,\ E(\Psi_\ell W)=c_\ell/\sqrt V\)，其总质量为一。对光滑的至多多项式增长函数及其导数，积分分部给
\[
             \sqrt V\,E[\Psi_\ell f(W)]
                  =c_\ell\int f'(x)\,d\nu_{\ell,R}(x).                 \tag{11}
\]
这些概率测度在整个错位环上一致有界的四阶矩可由一条高斯开链算出。原自旋的 \(E[\Psi_\ell W^{2m+1}]\) 逐项非负并由同协方差高斯 Wick 矩上盖。在高斯模型直接求倾斜后的跨层二点，
\[
 \frac{E_{\rm G}[\Psi_\ell e^{\gamma\Psi_0}]}{Z_{\rm G}(\gamma)}
   =\sum_i b_i\sum_{k\ge0}\gamma^{2k+1}
                          [G(BG)^{2k+1}]_{i,i+\ell}
   =\gamma c_\ell+O(\gamma^3) .                                         \tag{12}
\]
余项在固定足够小的 \(|\gamma|\) 上对环一致。它由至少四段 \(G\) 构成；对内部权 \(b\le C_0w\) 逐项比较，上述 \(T^{2k+2}\) 界除去两端的 \(\sqrt{w_iw_{i+\ell}}\) 后至多 \(C C_0^{2k+1}h\)。再用 \(\sum b_i\le C/h\) 求和。令 \(\gamma=1/\sqrt V\)，高斯分母有界。用指数级数中各奇标记项非负，对任一固定 \(m\ge0\) 得 \(\sqrt V E[\Psi_\ell W^{2m+1}]\le C_m\)。取 (11) 中 \(f(x)=x^{2m+1}\)，结合 (3) 得 \(\sup_{\ell,R}\int x^{2m}d\nu_{\ell,R}\le C'_m\)。

为处理标量的所有非线性估计，写 \(m_R(y)=E[W\mid F=y]\)，\(\varphi_R(w)=E_{g_0}m_R(\sqrt\lambda w+g_0)\)。高斯密度直接微分给 \(m_R'(y)=\sqrt\lambda\,{\rm Var}(W\mid F=y)\)。由 \(W\Rightarrow N(0,1)\)，这一条件方差在每个紧 \(y\) 集上一致趋于 \(1/(1+\lambda)\)。确实其分子和分母都是把 \(1,w,w^2\) 乘高斯似然后对 \(W\) 积分，在紧 \(y\) 集上对 \(w\) 一致有界且等度连续，分母极限严格正。还有全局界 \({\rm Var}(W\mid F=y)\le C_\lambda(1+y^2)\)。用 \(P(|W|\le2)\ge3/4\) 给似然分母下界，在 \(|w|\le C_\lambda(1+|y|)\) 直接支付二次矩；余部的高斯似然除以上述下界后至多 \(C_\lambda e^{-c_\lambda w^2}\)。因此
\[
 \varphi'_R(w)=\lambda E_{g_0}\,{\rm Var}(W\mid F=\sqrt\lambda w+g_0)
     \ \longrightarrow\ \frac{\lambda}{1+\lambda}
\]
在紧 \(w\) 集上一致成立，全局由 \(C_\lambda(1+w^2)\) 上盖。用 (11) 后全部 \(\nu_{\ell,R}\) 的四阶矩支付尾部。最后
\[
 E\,{\rm Cov}(\Psi_\ell,\Psi_0\mid F)
       =c_\ell-\sqrt V E[\Psi_\ell\varphi_R(W)]
       =c_\ell\left(1-\int\varphi_R'\,d\nu_{\ell,R}\right)
\]
即证 (9)。非负测度与开链矩界使这里可以恢复 \(O(1)\) 的交叉预算，普通标准化场的弱收敛只看到 \(c_\ell/V\to0\)。

在 (8) 令 \(D_R V^2\to0\)，则 (4) 与 \(t=sJ\asymp_\psi\lambda/V\) 使完整站点资料的错位平均残差趋零，而 (9) 对单投影留下固定正比例。对共享读数的双后验热样本，它等价于两种观测方法的差在 (7) 的 \(u=o(\chi/V)\) 内仍保留；对标量资料也可在两份原样本上减去同一个 \(b\cdot Z/\sqrt s=\|b\|_2F/\sqrt s\) 证明 (6) 的差分界。反之，若这种较弱精度的完整资料仍有固定正的平均错位残差，(4) 给 \(D_R\ge c/V^2\)。在固定 \(t\) 上，仅凭原标量读数就有 \(E\,{\rm Var}(W\mid Z)\le C/(tV)\)，所以标准化同位重叠的线性恢复本身没有 Binder 判别力。当前取得的是 (4) 对有限远距交叉量的必要条件及 (9) 对实际标量通道的定律；固定强度上给完整站点条件协方差以正下界，仍是原模型缺少的估计。

## 来自单层的稀少短程标记

在第一份原自旋 \(\sigma\) 上按 Edwards–Sokal 耦合抽其 FK 键 \(\omega\)。对每个窗内点只公开一个比特 \(A_i={\bf1}_{i\leftrightarrow\partial B(i,r)}\)，连接只用半径 \(r\) 盒内的键。仅从 \(A_i=1\) 的仪器取一个加权和
\[
 \widehat\Psi_r=\frac1{\sqrt s}\sum_i b_i A_i Z_i,\qquad
 E|\Psi_0-\widehat\Psi_r|^2
       \le C_\psi\left(\frac{B_r}{J}
                          +\frac{\pi_r}{t}\right),\quad
 \pi_r=P(A_i=1)\le m^+(r-O(1)).                                       \tag{13}
\]
这里 \(m^+(r)\) 为原零场加边盒中心磁化。所给的稀少标记与第一层簇色、第二层自旋符号都可分开生成。公开位置已经足够，接收器只使用在这些位置的线性仪器读数。以往在严格分支给两张无色图的簇对编号可解码整个重叠，同一结论在端点由更局部的资料得到。[两层原簇色的编号解码，式 (6a)](overlap-reconstruction.md)

给定第一层无色图，其各簇独立染色。第二层与之独立。仪器噪声单独积分，故误差精确等于
\[
 \sum_{ij} b_i b_j G(i-j)\,
    P(A_i=A_j=0,\ i\stackrel{\omega}{\longleftrightarrow}j)
       +\frac1s\sum_i b_i^2\,P(A_i=1).                                 \tag{14}
\]
第一项只有 \(|i-j|_\infty<r\) 能贡献，去掉两枚标记的条件后，一层连通概率为 \(G(i-j)\)。对每个根点求和即给 \(C B_r/J\)。第二项由 \(\|b\|_2^2\le C/J\) 支付。无限图的局部接壁概率由 wired 边界单调性给出 (13) 的上界。结论亦适用于有符号的 \(\psi\)，只需对 (14) 第一项取绝对值。若把标记从另一份**与两层都独立**的图按同一分布抽取，原非负窗的同一个线性统计反而满足
\[
 E|\Psi_0-\widehat\Psi_r^{\,{\rm ind}}|^2\ge(1-2\pi_r)V.               \tag{15}
\]
此时删去部分的每一对二点项都有独立的因子 \(P(A_i=A_j=0)\ge1-2\pi_r\)。这个对照明确使用标记与第一层原热样本的耦合。

对固定 \(t>0\)，选 \(r_R\to\infty,\ r_R=o(R)\) 充分慢使 \(B_{r_R}=o(J)\)。临界自由 FK 根簇几乎处处有限，故 \(\pi_{r_R}\to0\)。于是在 (1) 的所有尺度上只披露密度趋零的位置就使未除 \(\sqrt V\) 的 \(\Psi_0\) 均方恢复，无须 \(D_R\to0\)。若 \(\mathcal P\) 为 (6) 的错位平均，给定这些位置及其读数的平均后验交叉协方差的绝对值也由 \(C\|\Psi_0-\widehat\Psi_r\|_2\) 上盖。只有无色标记时，重叠的条件均值仍恰为零。标记可以直接在所取第一层自旋上对相等邻点独立抽 FK 键得到；也可把 \(A_i\) 换成给定这一层局部自旋后其接壁概率，条件 Jensen 使 (13) 继续成立。[三维临界磁化连续性与 FK 根簇](https://arxiv.org/abs/1311.1937)

若采用项目已推导、尚待独立复核的全尺度端点纯模型输入 \(G(x)=|x|^{-3/2+o(1)}\) 与 \(m^+(r)=r^{-3/4+o(1)}\)，标记可稀得多。对任意两枚固定有限常数 \(A,L>0\)，当 \(J^{-A}\le s_R\to0\) 时，取 \(r=\lceil s^{-K}\rceil,\ K>4\max(1,L)/3\)，便有
\[
 E|\Psi_0-\widehat\Psi_r|^2\le J^{-1+o(1)},\qquad
          \pi_r\le s^L,\qquad r=R^{o(1)}.                              \tag{16}
\]
确实 \(B_r=r^{o(1)}\)、\(J=R^{o(1)}\)，并且 \(\pi_r/t\le J^{-1}s^{3K/4-1+o(1)}\)。取更大的 \(K\)，全窗位置掩码的 Shannon 熵也可上盖于 \(CN s^L\)，因为其熵至多为 \(CN\) 乘单比特的二元熵。这些标记由同一份真实自旋在次于宏观尺度的小盒生成。固定强度的 (4) 因而要求估计仅有 \(Z\) 时还剩下多少远距交叉协方差；由 (13)，补充单层这种稀少的局部几何就足以改变该误差。[端点全尺度纯模型输入及其来源，式 (13)](cavity-scale.md)

## 原后验中的单层局部读数与刷新

记 \(p_i(\sigma)=P_\omega(A_i=1\mid\sigma)\)。它是在 \(B(i,r)\) 内读取等号边得到的局部、全局翻号不变的自旋函数。定义 \(U_r=s^{-1/2}\sum_i b_i Z_i p_i(\sigma)\)，\(e_r^2=C_\psi(B_r/J+\pi_r/t)\)。给定两层自旋和 \(Z\) 对 (13) 取条件期望，得 \(\|\Psi_0-U_r\|_2\le e_r\)。因此在**只公开 \(Z\)** 的原实验内，
\[
 \left|\frac1{|\mathcal A_R|}\sum_{\ell}L_\ell(t)
          -\frac1{\sqrt s}\sum_i b_i E\!\left[
                    Z_i\,{\rm Cov}(\mathcal P,p_i(\sigma)\mid Z)\right]\right|
       \le C e_r .                                                       \tag{17}
\]
左方错位和在 \(\mathcal A_R\) 上取，误差只用 \(\|\mathcal P\|_2\le C\)。右边可在共享同一组实际 \(Z_i\) 的两个后验样本上，取 \(\Delta\mathcal P\) 与 \(\sum_i b_i Z_i\Delta p_i(\sigma)/(2\sqrt s)\) 的乘积测量。对同位读数本身，条件中心化是 \(L^2\) 收缩，还得 \(\big|\sqrt{E\,{\rm Var}(\Psi_0\mid Z)}-\sqrt{E\,{\rm Var}(U_r\mid Z)}\big|\le e_r\)。这将完整站点的剩余误差放到其中一层的局部无色涨落上。

同一估计给 \(E\,{\rm Var}(\Psi_0\mid Z,\sigma)\le e_r^2\) 及交换两层后的不等式。给定 \(Z\)，启动实际后验的平稳随机扫描链，每步等概率选择一层，在给定另一层和 \(Z\) 下重新抽取该层。其转移是两枚条件期望投影之平均，对 \(\Psi_0\) 的 Dirichlet 型正是相应两个条件方差的平均。由可逆谱演算，
\[
 E|\Psi_0(k)-\Psi_0(0)|^2\le 2k e_r^2.                               \tag{18}
\]
固定 \(t\) 时任意固定步数的整层刷新都看不到未归一重叠的变化。在 (16) 的精度窗口，对任意固定 \(\varepsilon>0\)，连 \(k\le J^{1-\varepsilon}\) 步也有均方变化趋零。这里每步全层重抽与 (7) 的原零场逐点热浴各用其真实条件律。若固定 \(t\) 的错位平均在一列尺度留下正残差，则由 (6) 及 Cauchy–Schwarz，\(E\,{\rm Var}(\Psi_0\mid Z)\) 有正下界。式 (18) 说明这份后验方差在上述刷新时间内也可以保持。严格分支上的整层时钟曾用平方可积的核证明，式 (13) 以短程标记在发散端点给出定量时钟。[严格分支的条件核及刷新时钟，式 (7)](overlap-reconstruction.md)

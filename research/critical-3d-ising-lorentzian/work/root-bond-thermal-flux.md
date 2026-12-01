# 临界磁端附近的断键与分离热时间

令 \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}\)，\(q_j=G(je_3)\)，\(q_0=1\)，\(p=p_*=\liminf_{j\to\infty}(-\log q_j)/\log j\)。在原自由态上，\(p\) 有两个最近邻热读数。两枚各贴一个磁端的断键给出精确对数求和式 (4)。在任意预定的正时间锥和径向厚壳，单磁端六键的热响应给出 (7)。若所有磁化切向高斯，已有结果要求 \(p\ge6/5\)，故这两个读数都有显式下限。全尺度 Binder 消失尚未给出相抵触的上限。[全高斯的指数限制](strict-record-volume-bound.md)

## 两枚分离断键的精确求和

先在自由有限图取整数随机电流，记 \(\mathbb P^{0x}\) 为源 \(0\triangle x\) 的一份电流。减去一枚指定边的占据，或从两条互异边各减一枚，给出相应换源关联比。取 \(e=\{0,e_3\}\)、\(f=\{je_3,(j+1)e_3\}\)、\(x=(j+1)e_3\)。固定 \(j\ge1\) 取热力学极限。写 \(\beta=\beta_c\)、\(\tau=\tanh\beta\)、\(g=q_1\)，则

\[
 m_j=\mathbb E^{0x}n_e=\mathbb E^{0x}n_f=\beta q_j/q_{j+1},\qquad
 c_j=\operatorname{Cov}^{0x}(n_e,n_f)
       =\beta^2\,\frac{q_{j-1}q_{j+1}-q_j^2}{q_{j+1}^2}.
 \tag{1}
\]

第三坐标的正转移给 \(q_j=\int_0^1 t^j\,\mu(dt)\)，故 \(c_j\ge0\)。若只测边占据的奇偶，两条边在给定全图奇偶后独立，条件均值分别取 \(\beta\tau,\beta/\tau\)。因此 \(c_j\) 也是两枚布尔奇边的协方差乘 \(\beta^2(\tau^{-1}-\tau)^2\)。写 \(a_j=\log(q_{j-1}/q_j)\)。谱表示给 \(a_j\downarrow0\)，其中极限为零用 \(p<\infty\)。于是

\[
 b_j=\log(1+c_j/m_j^2)=a_j-a_{j+1}\ge0,\qquad
 \sum_{j\ge1}\min(j,N)b_j=-\log q_N .
 \tag{2}
\]

后一式由 \(a_i=\sum_{j\ge i}b_j\) 对 \(1\le i\le N\) 求和。任意固定个短时间隙只贡献 \(O(1)\)。

还可以直接改变原哈密顿量中的这两枚键。记 \(G_A=G_{\setminus A}(0,x)\) 为删去 \(A\) 中各键后的二点，\(\epsilon_e,\epsilon_f\) 为两个原自旋键积，\(C_j=\langle\epsilon_e\epsilon_f\rangle-g^2\)，\(L_j=\log(G_\varnothing G_{\{e,f\}}/(G_{\{e\}}G_{\{f\}}))\)。在原 Gibbs 权中乘 \((1-\tau\epsilon_e)(1-\tau\epsilon_f)\)，比较相同乘子在双磁插入和真空中的期望，得到

\[
 L_j=
 \log\!\left(1+\tau^2\frac{q_{j-1}q_{j+1}-q_j^2}{(q_{j+1}-\tau q_j)^2}\right)
 -\log\!\left(1+\frac{\tau^2 C_j}{(1-\tau g)^2}\right).
 \tag{3}
\]

两次删键后的四个关联均为正。由 GKS 和 Lebowitz，\(0\le C_j\le q_j^2+q_{j-1}q_{j+1}\)。当 \(p>1\)，每个 \(1<a<p\) 都给 \(q_j\le j^{-a}\) 于充分大的 \(j\)，故第二个对数按 \(j\) 加权可和。由 \(q_j/q_{j+1}\to1\)、\(b_j\to0\)，第一个对数为 \([\tau^2/(1-\tau)^2+o(1)]b_j\)，包括 \(b_j=0\) 的项。对正列 \(b_j\) 先截有限首段，再用 (2)，得到

\[
 \boxed{\displaystyle
 \liminf_{N\to\infty}\frac{1}{\log N}
       \sum_{j\ge2}\min(j,N)L_j
       =\frac{\tau^2}{(1-\tau)^2}p.}
 \tag{4}
\]

每项 \(L_j\) 的两段热扰动相距 \(j-1\) 个时间层。负部的 \(j\) 加权总量有限。(4) 还可以只在有限的分离时间带内读取。记 \(\kappa=\tau^2/(1-\tau)^2\)。临界点态下界 \(q_N\ge cN^{-2}\) 给 \(a_{N+1}\le(-\log q_N)/N\le(2\log N+C)/N\)。写 \(M=\lfloor N/(\log N)^2\rfloor\)，则由 (2)

\[
 -\log q_M-Ma_{N+1}\le\sum_{j\le N}j b_j\le-\log q_N .
\]

故 (4) 中的求和可直接换成 \(\sum_{2\le j\le N}jL_j\)。还可缩窄可读的时间带。三维临界的 Duminil-Copin–Panis 不等式给 \(q_n^{-1}\le C[\chi_{4n}+n\sum_{k\le4n}(k+2)q_k]\)。对任意 \(a<p\le3/2\) 用 \(q_k\le C_a(1+k)^{-a}\) 及 MMS 上盖，右端为 \(O_a(n^{3-a})\)。故 \(\limsup(-\log q_n)/\log n\le3-p\)，删去 \(j<N^\alpha\) 的正列总量至多 \(-\log q_{\lceil N^\alpha\rceil}\le[\alpha(3-p)+o(1)]\log N\)。带回 (3) 并用真空项可和，对 \(0<\alpha<p/(3-p)\) 得到

\[
 \liminf_{N\to\infty}\frac1{\log N}
  \sum_{\lceil N^\alpha\rceil\le j\le N}jL_j
   \ \ge\ \kappa\,[p-(3-p)\alpha].
 \tag{4a}
\]

全高斯时，每个充分大 \(N\) 的 \([\sqrt N,N]\) 内至少有 \((3\kappa/10-o(1))\log N\) 的有限断键通量。取 \(\alpha=1/5\)，用 \(\sum_{N^{1/5}\le j\le N}1/j=(4/5+o(1))\log N\)，可在每个这样的时间带找到 \(j^2L_j\ge(21\kappa/20-o(1))\) 的单个真实时间间隔。这个系数已大于 \(q_j\propto 1/j\) 的两点二阶差所给的 \(\kappa\)。即使所有宏观分离四磁的归一累积量趋零，(3) 中的同端收缩仍含两点二阶差。[临界二点的点态下界，式 (1.7) 与定理 1.3](https://arxiv.org/html/2404.05700v2)

## 正时间厚壳中的六键热响应

令 \(\Delta_{\rm lat}G(x)=\sum_{|w|=1}[G(x-w)-G(x)]\)，\(V(x)=\Delta_{\rm lat}G(x)/G(x)\)，\(x\ne0\)。若把磁端 \(0\) 的六条键同时乘以 \(\lambda\)，则 \(\partial_\lambda\log G_\lambda(0,x)|_{\lambda=1}=\beta[6(1-g)+V(x)]\)。单键的有限改变量及整数电流读数为

\[
 \frac16\sum_{w\sim0}\frac{G_{\setminus\{0w\}}(0,x)}{G(x)}
   =\frac{1-\tau}{1-\tau g}-\frac{\tau V(x)}{6(1-\tau g)},\qquad
 V(x)=\frac{\mathbb E^{0x}\sum_{w\sim0}n_{0w}}{\beta}-6 .
 \tag{5}
\]

记 \(D\) 为六条原根键中呈奇数占据的条数。因 \(0\) 是磁源，\(D\in\{1,3,5\}\)。用上述奇偶条件均值，得到有界的单根读数

\[
 V(x)=2(\tau^{-1}-\tau)
 \left[\mathbb P^{0x}(D\ge3)+\mathbb P^{0x}(D=5)
             -\frac{5\tau-1}{2(1+\tau)}\right].
 \tag{6}
\]

在关心的 \(p>1\) 范围，固定根的远源比趋一，故 \(V(x)\to0\) 且方括号所减常数正是远源的分枝均值。下式测量其 \(R^{-2}\) 阶的有符号偏差。[原模型的固定近端平移估计 (2)](marginal-current-tree.md#两种红外行为)

固定任意非零非负 \(w\in C_c^\infty((0,\infty))\)。取固定光滑非负角窗 \(\psi\) 支撑于 \(\theta_3>c_0>0\)，其关于六个带号坐标方向的像在 \(S^2\) 上和为一。可取支撑于 \(s>1/(2\sqrt3)\)、在 \(s\ge1/\sqrt3\) 为正的光滑截断，代入六个带号坐标并除以其和。令 \(W_R(x)=w(|x|/R)\psi(x/|x|)\)。每个被测磁端 \(x\) 的真实第三坐标时间与 \(R\) 同阶。则

\[
 \boxed{\displaystyle
 \limsup_{R\to\infty}
 \frac{\sum_x W_R(x)G(x)|x|^2 V(x)}
      {\sum_x W_R(x)G(x)}
       \ \ge\ p(p-1).}
 \tag{7}
\]

仅用立方对称，这个角窗在分子分母中都恰取全径向和的六分之一。若 \(q_j=j^{-p}\ell(j)\) 正则变化，离原点的紧集上 \(G(\lfloor Ru\rfloor)/q_{\lfloor R\rfloor}\to |u|^{-p}\)，在下面的离散分部积分后用黎曼和，即得 (7) 的整个极限等于 \(p(p-1)\)。[正则分支上的穿孔局部一致收敛](endpoint-axial-window.md)

对于一般振荡情形，设

\[
 Q_s(h)=e^{(p-3)s}\sum_{x\ne0}G(x)h(e^{-s}|x|),\quad
 I_p(h)=\int_0^\infty h(u)u^{2-p}\,du,\qquad s\ge0 .
 \tag{8}
\]

对每个光滑紧壳 \(h\)，MMS 上盖 \(G(x)\le q_{\|x\|_\infty}\) 给 \(|Q_s(h)|\le C_{h,\eta}e^{\eta s}\) 对每个 \(\eta>0\) 成立。取 \(r_l\to\infty\) 使 \(q_{r_l}\ge r_l^{-p-o(1)}\)。用 MMS 下盖 \(G(x)\ge q_{\|x\|_1}\)，选固定小 \(c>0\) 与 \(\delta>0\)，在 \(s_l=\log(c r_l)\) 的 \(\delta\) 邻域内，\(w\) 的正子壳有 \(\gg e^{3s_l}\) 个格点落于 \(\|x\|_1\le r_l\)，故 \(Q_s(w)\ge e^{-o(s_l)}\)。选 \(\eta_l\downarrow0\) 使 \(\eta_l s_l\to\infty\) 并压过该下盖的对数损失。权 \(K_l(s)=e^{-\eta_l|s-s_l|}\) 对各 \(Q_s\) 可积，且任意有界 \(s\) 区间的贡献均为 \(o(\int_0^\infty K_l Q_s(w)\,ds)\)。

在每个格点项中代入 \(u=|x|e^{-s}\)，得到 \(G(x)|x|^{p-3}\int_0^{|x|}h(u)u^{2-p}K_l(\log|x|-\log u)\,du\)。除有限格点外，上限覆盖整壳，且权在壳上等于 \(K_l(\log|x|)(1+O_h(\eta_l))\)。有符号 \(h\) 的绝对误差以 \(I_p(|h|)\) 控制。于是同一组 \(K_l\) 给 \(\int K_l Q_s(h)/\int K_l Q_s(w)\to I_p(h)/I_p(w)\)，这里每个积分均取 \(ds\)。对 (7) 的全径向分子作离散分部积分，

\[
 \Delta_{\rm lat}\big[|x|^2w(|x|/R)\big]
  =h_\Delta(|x|/R)+O(R^{-2})\,{\bf1}_{\{c_1R\le |x|\le c_2R\}},
 \quad h_\Delta(|u|)=\Delta_u[|u|^2w(|u|)] .
\]

加权误差由稍宽的固定光滑壳上盖，再把有界 \(s\) 段剔出即可。欧氏分部积分给 \(I_p(h_\Delta)=p(p-1)I_p(w)\)。所以各壳分子和分母用同一 \(K_l(s)e^{(p-3)s}\,ds\) 混合后的比趋于 \(p(p-1)\)，推出 (7)。若尺度限取整数，分部积分后将 \(e^s\) 换成 \(\lfloor e^s\rfloor\) 的误差同理由 \(O(e^{-s})\) 倍稍宽壳控制。

由 (7)，当全高斯时任一这样的固定正时间窗的上极限都至少为 \(6/25\)。若只获得逐点估计 \(V(x)\le c/|x|^2\) 于充分大的 \(|x|\)，则 \(p\le(1+\sqrt{1+4c})/2\)（\(c\ge0\)）。也可直接以 \(a>1,\ a(a-1)>c\) 的 \(|x|^{-a}\) 为外域下屏障，因 \((\Delta_{\rm lat}-c/|x|^2)|x|^{-a}>0\)，而同一算子作用在 \(G\) 上非正。内边界取小常数倍，利用两函数在无穷远趋零和最大值原理即可。

## 第一处枢轴的余项

Kamijima–Sakai 对经典横场参数零、有限周期格给出各有限阶的交错展开。记 \(\pi^{(\le k)}=\sum_{i=0}^k(-1)^i\pi^{(i)}\)，其等式为 \(G=\pi^{(\le k)}+\pi^{(\le k)}*\beta J*G+(-1)^{k+1}R^{(k+1)}\)，并有 \(0\le R^{(k+1)}\le\pi^{(k)}*\beta J*G\)。卷积积分于作者引入的辅助时间圆。经典哈密顿量与纵向自旋对易，故 \(G\) 在该辅助时间为常数。在非零辅助 Matsubara 频率，有限等式恰给 \(\widehat\pi^{(\le k)}=(-1)^k\widehat R^{(k+1)}\)。本题的 \(j-1\) 是三维最近邻格的第三坐标间隔。论文 (5.16) 的第一余项为删除第一分量所失的二点，§5.2 只控制零阶系数的一部分。论文在低维最近邻临界点没有给出 (4) 或 (7) 所需的余项界。[Kamijima–Sakai，定理 1.3、5.1 与 §5.2](https://arxiv.org/pdf/2501.06592)

原空间整数电流的对应首步可以进一步定量。Sakai (2.18) 的每个有向枢轴 \(b=(u,v)\) 给非负项 \(\tau G(0,u)\mathbb E^{0u}[{\bf1}_{\{0\Leftrightarrow u\}}\{G(v,x)-G_{(C_n^b)^c}(v,x)\}]\)，其中 \(C_n^b\) 是禁用边 \(b\) 后 \(0\) 的正占据分量。保留 \(u=0\) 的六项，双通事件恒真，且 \(0\in C_n^b\)。只删 \(b\) 时二点损失更小。使用单键 Gibbs 等式并对六向求和得

\[
 R^{(1)}_{\rm cl}(0,x)\ \ge\
 \frac{\tau^2}{1-\tau g}
    \big[6(1-g)G(x)-g\,\Delta_{\rm lat}G(x)\big].
 \tag{9}
\]

有限自由图先使用各边的本地 \(g_e\)，再令图穷尽。式 (9) 只用原文第一步的确切公式；后续图上界的修正有单独的证明。在 \(p>1\) 时，(9) 右端与 \(G(x)\) 的比趋于严格正常数。[Sakai，§2.2.1 与 (2.18)](https://arxiv.org/pdf/math-ph/0510093#page=9) · [后续图上界的修正](https://arxiv.org/abs/2003.09856)

还可量出一个实际去掉有限半径根簇的误差。只在一项 \(b=(0,e_3)\) 中，以 \(Q_k=[-k,k]^3\) 内禁用 \(b\) 后能达的根分量代替 \(C_n^b\)，其余条件和诸项不动，所得记 \(R^{(1)}_{{\rm cl},k}\)。对整数 \(k\ge2\)、\(\|x\|_\infty>3k+10\)，

\[
 R^{(1)}_{\rm cl}(0,x)-R^{(1)}_{{\rm cl},k}(0,x)
     \ \ge\ c e^{-Ck}G(x).
 \tag{10}
\]

在该项的无源电流中，沿路径 \(0\to(k+1)e_1\to(k+1)e_1+e_3\to e_3\) 的每条边规定占据恰为二，所有其余接触路径的边占据为零。总计规定 \(O(k)\) 条边且各点保持偶性。相应概率至少 \(e^{-Ck}\)，因为删去这组边的无源配分函数比至少 \(e^{-\beta O(k)}\)。此时完整分量含 \(e_3\)，而禁在 \(Q_k\) 内可达的分量刚好是 \(A=\{te_1:0\le t\le k\}\)。故两个余项在此事件上相差 \(\tau G_{A^c}(e_3,x)\)，事件外之差非负。

在围住 \(A\) 的固定横宽矩形管中留两格边缘，使删去 \(A\) 后管内连通，并含 \(e_3\) 和管的全部边界点。高温奇边展开中先露出管内边以外的所有边。每个在全图可行的外构形给管内偶数个待配端口（计入源 \(e_3\)），它们全保留在删点后的管中，沿一棵树即可用至多 \(O(k)\) 条边满足奇偶。全管原可选至多 \(2^{O(k)}\) 种内构形，单个权至多一，修复的单个权至少 \(\tau^{O(k)}\)。真空高温分母随删边减小，从而 \(G_{A^c}(e_3,x)\ge e^{-Ck}G(e_3,x)\ge e^{-C'k}G(x)\)，最后一步用 GKS。此有限图证明只需管在图内，常数与远端和体积无关。

若将 (10) 的具体半径截断当作余项近似，要使相对误差为 \(o(R^{-2})\)，必须让 \(k\) 至少按 \(\log R\) 增长。对于已解析消去局部项的展开，(10) 未给相同的障碍。当前问题可归到一个明确估计上，即用全尺度 Binder 消失将某一固定窗的 (7) 严格压到 \(6/25\) 以下，或将 (4) 的下极限严格压到 \(6\tau^2/[5(1-\tau)^2]\) 以下。两枚磁源各贴一枚实际热键时的截断误差是这一步所欠的量。

# 真实热浴选中的异号场与钉点传播

2026-11-30，作者推导。取原单层零场二点矩阵 \(G\)、方差一磁化 \(Y=\sum_i a_i\sigma_i\)、\(F_i=(Ga)_i\) 及竖键 \(w_i=a_i/F_i\)，其中 \(a_i>0\) 的支撑有限。记 \(\nu=\nu_\gamma\) 为耦合强度 \(0<\gamma\le1\) 的真实双层平衡态，\(V=\nu Y_2^2\)，\(L=\nu(Y_1Y_2)\)。用 \(\mathbb Q\) 表示完整双层逐点热浴的[翻转位置、环境与传播年龄的正记录 (3)](vertical-screen.md)。在原来的 \(\mathbb Q\) 上，弱异号场诱导的磁化可以从被选中翻转处的第二层读数预测，误差有与尺度无关的次高斯尾。在 \(V\to\infty\) 时，这些场在实际响应位置几乎必然产生发散的绝对磁化。此时若其归一化导数仍接近一，损失只能从钉住该点后向其它自旋的响应传播中取得。

## 在一次翻转上插值

从 \(\mathbb Q\) 取得第二层的翻转位置 \(i\) 及其余自旋 \(\tau_{\ne i}\)，另取独立的 \(u\sim{\rm Unif}[-1,1]\)。以 \(\mathbb P\) 表示这两步的联合概率。写 \(h_j=\gamma w_j\tau_j\) 对 \(j\ne i\)，\(h_i=\gamma w_i u\)。在原单层带场律 \(\mu_h\) 中定义

\[
 y=\sum_{j\ne i}a_j\tau_j+a_i u,\qquad m=\mu_hY,\qquad
 z=\gamma y-m,\qquad R_i(h)=\frac{\operatorname{Cov}_h(Y,\sigma_i)}{F_i}.
\]

由 FKG 及任意实场下的二点比较，\(0\le R_i(h)\le1\)。在插值的两个端点，相应的构形函数记为 \(f(\tau)=\mu_{\gamma W\tau}Y\) 及 \(g(\tau)=\gamma Y_2-f(\tau)\)，\(W=\operatorname{diag}w_i\)。二者递增且为奇函数。沿插值有 \(dy/du=a_i\)、\(dm/du=\gamma a_i R_i(h)\)、\(dz/du=\gamma a_i[1-R_i(h)]\)。把任一光滑函数 \(\Phi(Y_2,g)\) 代入原热浴的可逆 Dirichlet 恒等式，就得到

\[
 \frac{\nu[Y_2\Phi(Y_2,g)]}{V}
 =\mathbb E_{\mathbb Q,u}\!\left[
      \partial_1\Phi(y,z)+\gamma(1-R_i(h))\,\partial_2\Phi(y,z)\right].
 \tag{1}
\]

这是因为在每条物理边上的势差等于插值导数的积分，而第一层翻转的势差为零。取 \(\Phi(x,z)=K(\gamma x-z)\) 同样得到

\[
 \mathbb E_{\mathbb Q,u}[R_i(h)K'(m)]
       =\frac{\nu[Y_2 K(f)]}{\gamma V},\qquad
 \mathbb P(|m|\le T)\le
       1-\frac{L}{\gamma V}+\frac{T}{\gamma\sqrt V}.                 \tag{2}
\]

第二式取 \(K(x)=\max(-T,\min(T,x))\)，再用 \(K(x)=x\) 的恒等式及 Cauchy–Schwarz。可先以略宽光滑截断逼近。仅取 \(\Phi(x,z)=K(x)\) 时，\(y\) 在这个实验中的概率密度精确为 \(q(x)=\nu[Y_2\mathbf 1_{\{Y_2>x\}}]/V\)。它非负、对称且至多 \(1/(2\sqrt V)\)。由此 \(\mathbb P(|y|\le b)\le b/\sqrt V\)。此外

\[
 \mathbb P(|y|>b\sqrt V)\le C e^{-c b^2} .                           \tag{3}
\]

双层零外场的 \(Y_2\) 满足 \(\nu e^{tY_2}\le e^{t^2V/2}\)，因为沿 \(tY_2\) 的方差逐项受零场值控制。把 \(K(x)=(x-b\sqrt V)_+\) 代入 (1)，右尾至多 \(\nu[Y_2^2\mathbf 1_{\{Y_2>b\sqrt V\}}]/V\)；负尾由对称性得到。[Ding–Song–Sun，定理 1.1 及推论 1.3](https://arxiv.org/abs/2107.09243)

## 共同高斯场与有界的预测误差

在真实平衡态的一对自旋 \((\sigma,\tau)\) 上，另取独立标准高斯 \(N_i\)，在 \(w_i>0\) 处令

\[
 B_i=\gamma w_i(\sigma_i+\tau_i)+\sqrt{\gamma w_i}\,N_i.
\]

这里 \(B_i=\sqrt{\gamma w_i}\,z_i^{\rm v}\) 就是[双层局域 Langevin 提升 (7)](vertical-response.md)中已按竖键强度换算的平衡坐标。给定 \(B\)，两层独立且各自服从 \(\mu_B\)。这是把高斯的平移密度乘上原竖键 Boltzmann 因子再配方所得。令 \(v(\tau)=\operatorname{Var}_{\gamma W\tau}Y\le1\)。给定 \(\tau\)，从完整 \(B\) 还可读到

\[
 \sum_{i:w_i>0}\frac{a_i}{\gamma w_i}(B_i-\gamma w_i\tau_i)
       =Y_1+N(0,1/\gamma),
\]

因为 \(\sum_i a_i^2/w_i=\sum_i a_i F_i=1\)，这里的标量噪声与两层自旋独立。以这个读数作最佳线性预测，使用完整 \(B,\tau\) 可再降低均方误差。两层在 \(B\) 下独立，因此在所有有限图上

\[
 V-L=\mathbb E\operatorname{Var}_B Y
    \le \mathbb E_\nu\frac{v(\tau)}{1+\gamma v(\tau)}
    \le \frac1{1+\gamma},\qquad
 0\le\mathbb E_{\mathbb P}[1-R_i(h)]
    \le\frac{1/(1+\gamma)-(1-\gamma)V}{\gamma V}.                    \tag{4}
\]

特别在 \(\gamma=1\)，损失上界为 \(1/(2V)\)。还可把同一个量写为实际扩散的瞬时漂移。若 \(p(B)\) 为这些竖边坐标的边际密度，则 \(p(B)\) 正比于协方差 \(\gamma W\) 的中心高斯密度乘 \((\mu e^{B\cdot\sigma})^2\)。写 \(D_a=\sum_{i:w_i>0}a_i\partial_{B_i}\)，则

\[
 S(B)=D_a\log p(B)=2\mu_B Y-\sum_{i:w_i>0}\frac{a_iB_i}{\gamma w_i},
 \qquad \mathbb E S(B)^2=\frac1\gamma-2(V-L).                        \tag{4a}
\]

第二式用分部积分 \(\mathbb E S^2=-\mathbb E D_a^2\log p\) 及 \(\sum a_i^2/w_i=1\)。在标准竖边 \(z^{\rm v}\) 坐标上沿 \(a_i/\sqrt{\gamma w_i}\) 方向读取完整 Langevin 漂移，再对其余坐标取条件平均，所得正是 \(S(B)\)，由对边际密度求导可见。在 \(\gamma=1\)，原热浴的平均屏蔽精确为 \([1-\mathbb E S(B)^2]/(2V)\)。

对任意 \(B\)，再沿 \(tY\) 倾斜后的方差仍至多一，故 \(\mu_B\) 的中心化磁化是方差代理为一的次高斯量。给定 \(B\) 对两层分别应用此界，得 \(\nu e^{t(Y_2-Y_1)}\le e^{t^2}\)。给定第二层用 Jensen 得 \(\nu e^{t(Y_2-f)}\le e^{t^2}\)。又 \(Y_2-f=g+(1-\gamma)Y_2\)，两项递增、奇，\(\nu\) 的边际满足 FKG，故 \(\nu e^{tg}\le e^{t^2}\) 对全部实 \(t\) 成立。

上述尾界也可传给实际热浴翻转。在 (1) 取 \(\Phi(x,z)=b_T(x)\psi(z)\)，\(b_T(x)=\max(0,\min(2T,x+T))\)，非负递增函数 \(\psi\) 逼近 \(\mathbf 1_{\{z>b\}}\)。右边第二项非负，左边用 Cauchy–Schwarz，因此

\[
 \mathbb P(|y|<T,\ z>b)\le\frac{2T}{\sqrt V}\nu(g>b)^{1/2}.
\]

由连续逼近可先取严格不等号，再略移阈值。取 \(T=(1+b)\sqrt V\)，由 (3) 处理其余的 \(y\)，负尾由全局自旋翻转处理。若在所选 \(h\) 中独立刷新一份真实单层自旋并读出 \(Y_{\rm new}\)，条件次高斯界还控制 \(Y_{\rm new}-m\)。这样有绝对常数 \(c,C>0\) 使

\[
 \mathbb P(|m-\gamma y|>b)
     +\mathbb P(|Y_{\rm new}-\gamma y|>b)\le C e^{-c b^2},
       \qquad b\ge0.                                                   \tag{5}
\]

在严格二点记录上若 \(d=D_R\to0\)，则对 \(\gamma=1\) 或 \(\gamma=1-\lambda\sqrt d\) 有 \(V\ge c_\lambda d^{-1/2}\)。给定小的固定 \(\epsilon>0\)，(2)–(5) 使 \(|m|\ge c_\epsilon\sqrt V\)、\(|m-\gamma y|+|Y_{\rm new}-m|\le C_\epsilon\) 及 \(R_i(h)\ge1-\epsilon\) 同时具有至少 \(1-\epsilon\) 的概率，调整常数且取充分大的入选尺度即可。还可要求同一热浴翻转的年龄 \(t\ge c'_\epsilon\chi_R V\)，因为其补事件概率至多 \(C c'_\epsilon\)。这是在接近完整的单层磁响应处实际重抽到大磁化的动力实验。[双层方差下界 (6)](vertical-response.md) · [真实翻转的年龄估计 (5)](vertical-screen.md)

## 从竖边 Langevin 轨迹测量同一屏蔽

记 \(A=Y_1(0)+Y_2(0)\)，这是与时刻零的平衡提升坐标一同抽取的两层物理自旋读数。用 \(Z_t\) 表示全套标准坐标的真实双层 Langevin 过程，\(B_t\) 是上述竖边换算坐标。令 \(M(Z)=\mathbb E[Y_1+Y_2\mid Z]\)，\(U_t=\sum_i a_i B_i(t)/(\gamma w_i)\)，求和遍历 \(w_i>0\)。在局域 Langevin 方程沿标准竖边的 \(a_i/\sqrt{\gamma w_i}\) 方向投影便有

\[
  dU_t=[-U_t+M(Z_t)]dt+\sqrt{2/\gamma}\,dW_t,\qquad
  \mathbb E|\nabla M|^2\le C_s S_a,\quad S_a=\sum_i a_i^2.           \tag{5a}
\]

这里固定格点行的辅助参数 \(s\)。给定 \(Z\)，两层的所有物理自旋相互独立，\(M(Z)=\sum_{k,i}a_i\tanh(\ell_{ki}\cdot Z)\)。梯度是两层的关联矩阵乘系数 \(a_i\operatorname{sech}^2(\ell_{ki}\cdot Z)\)，矩阵范数对有限盒一致有界。因此 \(\mathbb E|A-M(Z_0)|^2\le2S_a\)，由平稳可逆性和 (5a) 还有 \(\mathbb E|M(Z_t)-M(Z_0)|^2\le2C_s tS_a\)。[格点与键的局域扩散 (1)–(4)](lattice-langevin.md)

从一条实际标量轨迹可计算 \(\widehat A_T=[U_T-U_0+\int_0^T U_t\,dt]/T\)。由 (5a)，它等于 \(M(Z_t)\) 的时间平均加标准差 \(\sqrt{2/(\gamma T)}\) 的布朗增量，这两项容许相关。Jensen 不等式和上述两项均方界给

\[
 \mathbb E|\widehat A_T-A|^2\le C_s\big[(1+T)S_a+1/(\gamma T)\big].
 \tag{5b}
\]

令 \(\mathcal G_T=\sigma(B_0,U_t:0\le t\le T)\)。只给初始全部竖边时，\(\mathbb E[A\mid B_0]=2\mu_{B_0}Y\)，预测的均方误差恰为 \(2(V-L)\)。再给这段标量轨迹，其最优预测至少达到 (5b) 的精度。两次条件期望的正交性由此给出在 \(\gamma=1\) 的原热浴测量

\[
 0\le 2V\,\mathbb E_{\mathbb P}[1-R_i(h)]
       -\mathbb E\big(\mathbb E[A\mid\mathcal G_T]-2\mu_{B_0}Y\big)^2
 \le C_s\big[(1+T)S_a+1/T\big].                                     \tag{5c}
\]

取 \(T=S_a^{-1/2}\asymp\sqrt{\chi_R}\)，右边为 \(O_s(\chi_R^{-1/2})\)。于是同一个热浴屏蔽乘以 \(2V\)，在趋零的绝对误差内，等于原局域扩散的一段竖边时间读数对初始共同磁化新增的均方预测增益。在 \(\gamma=1,\ d\to0\) 的严格记录上，同单元的真实条件方差比较已给 \(V\asymp d^{-1/2}\)、\(V-L\ge c>0\)；因此 (5c) 的新增增益有统一正下界，原 Palm 总屏蔽为 \(\asymp\sqrt d\)。该等式比较两种完整平衡实验的期望。热浴的年龄截断仍由 (2)–(5) 单独给出。[平衡态配分函数、方差及整层创新 (1b)–(1d)](collective-mode.md)

还可保留原过程的布朗驱动。在相同初态取 \(X_0=U_0-A\)，这是与物理自旋及后续驱动独立的 \(N(0,1/\gamma)\)，用 (5a) 的同一 \(W\) 解 \(dX_t=-X_tdt+\sqrt{2/\gamma}\,dW_t\)。对所有 \(T>0\) 有

\[
 \mathbb E\sup_{t\le T}
 \left(|U_t-A-X_t|^2+|U_t-M(Z_t)-X_t|^2\right)
 \le C_s(1+T)S_a .                                                   \tag{5d}
\]

证明中，\(M(Z_t)-M(Z_0)\) 的两倍是正向 Itô 鞅的前缀减去逆向 Itô 鞅的对应后缀。两边的漂移积分因平稳可逆性相消，鞅二次变差的期望都是 \(2T\mathbb E|\nabla M|^2\)。Doob 界控制整段最大位移的均方，再加上 \(M(Z_0)-A\) 的均方误差。解 (5a) 后 \(U_t-A-X_t=\int_0^t e^{r-t}[M(Z_r)-A]dr\)，即得 (5d)。因此在任意 \(T=o(\chi_R)\) 上，减去初始物理读数的竖边轨迹以及完整扩散在此方向的负漂移，都由同一条平稳 Ornstein–Uhlenbeck 轨迹在均方最大范数下逼近。此结论包括 \(\gamma=1\)，也无需预设 \(D_R\to0\)。

## 保持场的选取方式

记 \(\mathcal P\) 为 \((i,u,\tau_{\ne i})\) 在上面实验中的边际。比较律保留 \((i,u)\) 的原分布，并独立抽取其余自旋。若用独立的一份原单层零场 \(\mu\)，完整符号下有 \(\mu e^{tf}\le\mu e^{t\gamma Y}\le e^{\gamma^2t^2/2}\)，因为 \(f+g=\gamma Y\)，且 \(f,g\) 在 \(\mu\) 下仍是递增奇函数。若用逐点独立公平符号，\(f\) 的第 \(j\) 个坐标振幅至多 \(2\gamma a_j\)，故公平符号下的中心化矩母函数至多 \(\exp[t^2\gamma^2\sum_j a_j^2/2]\)，其均值由对称性为零。对两种比较律，把被选中的自旋替成 \(u\) 都只使 \(f\) 改变至多 \(2\gamma\max_j a_j\)。

设两种比较律依次为 \(\mathcal P_{\mu},\mathcal P_{\rm iid}\)。在上述 \(V\to\infty,\ \gamma\ge1/2\) 的尺度上，用 (2)、(4) 的事件 \(|m|\ge c_0\sqrt V\) 作二元相对熵的下界。它在 \(\mathcal P\) 下有固定正概率，上述尾界给比较律下的指数小上界。因此

\[
 {\rm KL}(\mathcal P\Vert\mathcal P_\mu)\ge cV,\qquad
 {\rm KL}(\mathcal P\Vert\mathcal P_{\rm iid})
     \ge c V/\textstyle\sum_j a_j^2\ge c_\varphi\chi_R V.            \tag{6}
\]

改取阈值 \(V^{1/4}\)，事件在 \(\mathcal P\) 下的概率趋一，在两种比较律下均趋零，故两项全变差距离均趋一。只比较符号本身就能区分这些抽样方法；任意保留的传播年龄可与前一节的晚时条件同时使用。

另可直接在每一条已抽出的 \((i,h)\) 上增加独立的弱观测。在 \(\mu_h\) 抽 \(\sigma\)，给定它时独立产生二元读数 \(\xi_j\)，其条件均值为 \(\tanh(b_j)\sigma_j\)。给定读数后自旋服从 \(\mu_{h+b\xi}\)。逐个公开读数，对两枚条件均值 \(\mathbb E[Y\mid\xi]\)、\(\mathbb E[\sigma_i\mid\xi]\) 使用鞅差正交性，得到

\[
 0\le R_i(h)-\mathbb E[R_i(h+b\xi)\mid i,h]
 \le \frac{\sum_j \sinh^2(b_j)F_jG_{ij}}{F_i}
 \le \max_{j:a_j>0}\frac{\sinh^2(b_j)}{w_j}.                         \tag{7}
\]

这里 \(b\) 支撑在竖键上。给定此前的读数，设剩余自旋律为 \(\mu_{h'}\)，\(c_j=\tanh b_j\)。公开 \(\xi_j\) 对未归一化协方差下降的贡献是 \(c_j^2\operatorname{Cov}_{h'}(Y,\sigma_j)\operatorname{Cov}_{h'}(\sigma_i,\sigma_j)/(1-c_j^2(\mu_{h'}\sigma_j)^2)\) 的期望，这是对一个二值变量作条件回归的精确式。逐个使用 FKG 和任意场二点上界即得 (7)。取 \(b_j=A w_j\) 且 \(A\) 固定，这个含真实似然的附加屏蔽至多 \(C_A/\chi_R\)，对原 Palm 环境一致。若把附加符号独立取公平值，原观测律相对于公平符号的密度为 \(M(\xi)=\mu_h\prod_j(1+c_j\xi_j\sigma_j)\)。在公平律下 \(\mathbb EM^2\le e^{\sum_j c_j^2}\)，由两份独立的 \(\mu_h\) 自旋展开乘积得到。因此两种附加实验对 \(R_i\in[0,1]\) 的期望再相差至多 \(\tfrac12(e^{\sum c_j^2}-1)^{1/2}=o(1)\)，因为严格记录上 \(\sum_j w_j^2=O(R^3/\chi_R^2)=o(1)\)。这给出了在已经选定的真实异号场上加微弱独立扰动的尺度。

## 钉点的分歧传播

设 \(m_j(h)=\mu_h\sigma_j\)。在任一固定的 \((i,h)\)，钉住第 \(i\) 个自旋的两种带场单层 Gibbs 律容许有序耦合，可用共同时间钟和同一均匀数更新其它自旋。以 \(M_{\rm dis}=\sum_j a_j\mathbf 1_{\{\sigma_j^+\ne\sigma_j^-\}}\) 记所得到的平稳分歧质量。条件化一个二元自旋给出精确式

\[
 R_i(h)=(1-m_i(h)^2)J_i(h_{\ne i}),\qquad
 J_i(h_{\ne i})=\frac{\mathbb E[M_{\rm dis}\mid i,h_{\ne i}]}{F_i}
                  \in[0,1].                                          \tag{8}
\]

比值分母正是零场、同一点钉正和钉负的分歧质量期望。Ding–Song–Sun 定理 1.1 应用于该钉点及其余任意异号场给 \(J_i\le1\)。在三维原模型的充分大自由盒中，由 FKG 及同号外场的体积单调性，\(|m_i(h)|\le m_\infty^+(\gamma\max_j w_j)\)。右边在严格记录上趋零，因为 \(\max_j w_j\to0\)，且临界自发磁化为零。因此即使加上同一记录的晚时、大磁化条件，\(1-R_i(h)\) 与 \(1-J_i(h_{\ne i})\) 的逐样本差都一致趋零。固定比例的真实屏蔽等价于钉点向外传播的分歧质量相对于其零场值损失固定比例。这项观测只用 \(\tau_{\ne i}\)，在 \(i\) 处无须介入场值插值。[Ding–Song–Sun，定理 1.1](https://arxiv.org/abs/2107.09243) · [Aizenman–Duminil-Copin–Sidoravicius，三维临界磁化的连续性](https://arxiv.org/abs/1311.1937)

对每个靶点 \(j\) 也应用钉点比较，得到一个尺度依赖的正下界。设 \(P_{ij}=G_{ij}a_j/F_i\)、\(\pi_i=a_i F_i\)，在严格二点记录上 \(P_{ij}\ge c\pi_j\)、\(\sum_jw_j\le C/h_R\)，其中 \(h_R=\chi_R/R^3\)。于是

\[
 1-R_i(h)\ge\sum_j P_{ij}m_j(h)^2
       \ge c\sum_j\pi_j m_j(h)^2
       \ge c h_R\,(\mu_hY)^2 .                                       \tag{9}
\]

第一步用逐点 \(\operatorname{Cov}_h(\sigma_i,\sigma_j)\le(1-m_j(h)^2)G_{ij}\)，最后一步是 Cauchy–Schwarz 及 \(\sum_j a_j^2/\pi_j=\sum_j w_j\)。由 (2)、(4) 及晚时概率，\(V\to\infty\) 时，在至少一个固定正概率的晚时事件上 (9) 的右边达到 \(c h_R V\)。在 \(\gamma=1\) 结合 (4) 得 \(V\le C h_R^{-1/2}\)。但 (9) 的第一项至多 \(m_\infty^+(\gamma\max w)^2\to0\)。单点方差的集合已经付清一项可测的正损失，题目所需的固定正比例仍取决于 (8) 的分歧能否传播到体探针。[严格记录的二点输入及竖键归一化](vertical-response.md)

## 在所选翻转上读取子探针

设 \(C_v(\sigma)=\sum_i a_i v_i\sigma_i\)，\(\tau^u\) 表示在选中位置用 \(u\) 插值的第二层。对于每一枚实值子探针 \(\|v\|_\infty\le1\)，在原 \(\mathbb P\) 的同一位置、年龄和异号场上实际刷新一份自旋，有

\[
 \mathbb P\big\{|C_v(\sigma_{\rm new})-\gamma C_{Pv}(\tau^u)|>b\big\}
     \le C e^{-cb^2},\qquad b\ge0 .                                  \tag{10}
\]

先取 \(0\le v\le1\)，记 \(f_v(\tau)=\mathbb E_\nu[C_v(\sigma)\mid\tau]\)、\(g_v(\tau)=\gamma C_{Pv}(\tau)-f_v(\tau)\)。积分单点场导数，\(g_v\) 与 \(g-g_v=g_{1-v}\) 都递增且为奇。由 FKG，\(\nu e^{t g_v}\le\nu e^{tg}\le e^{t^2}\)。在 (1) 的 Dirichlet 公式中以 \(\gamma C_{Pv}(\tau^u)-\mu_h C_v\) 代替第二个插值变量 \(z\)，沿翻转的导数非负，所以 (5) 的截断证明也把这个次高斯尾传给原 \(\mathbb P\)。对刷新误差 \(C_v(\sigma_{\rm new})-\mu_h C_v\)，任意实场下沿 \(C_v\) 的方差受 \(\sum_{ij}a_i v_i G_{ij}a_j v_j\le1\) 控制。合并两项得到 (10)，对带符号 \(v\) 分为正负部分并用尾概率并集界即可。空间预测系数 \(Pv\) 始终只取自原单层二点。

## 同一异号场中的远区长时损失

对每条外层记录 \((i,h)\)，分别在原单层的零场和这个确定的 \(h\) 中，用真实局域 Langevin 导数传播一枚固定在 \(i\) 的磁源。以 \(\Theta^{i,j}_h\) 表示其到 \(j\) 的正路径测度，总质量等于 \(\operatorname{Cov}_h(\sigma_i,\sigma_j)\)。内层扩散时间记为 \(t'\)，仍用 \(t\) 表示原双层自旋热浴的年龄。给定小的固定 \(\epsilon>0\)，在上述 \(V\to\infty,\ \gamma\ge1/2\) 的记录上可选固定 \(\delta,c_1,c_2,c_3>0\)，使在外层实验至少 \(1-\epsilon\) 的概率上，同时有 \(t\ge c_1\chi_R V\)、\(|m|\ge c_1\sqrt V\) 和

\[
 \frac1{F_i}\sum_{\lVert j-i\rVert_\infty\ge\delta R}
      a_j(\Theta^{i,j}_0-\Theta^{i,j}_h)
            \{t'\ge c_2 R^2/\log(2+R)\}
       \ \ge\ c_3 h_R V .                                            \tag{11}
\]

这是限制了两个真实时钟以后，内层两个扩散实验的净响应差。两份路径各自在其本来平衡场中抽取。[格点 Langevin 的正路径与端点 (1)–(2)](langevin-response.md)

为控制所选根附近的磁化，把探针支撑分成边长 \(\lfloor\delta R\rfloor\) 的小立方，再把每个小立方各向扩大 \(2\delta R\)，得到 \(O_\varphi(\delta^{-3})\) 个固定盒 \(D\)。由 \(\max_i\pi_i\le C_\varphi R^{-3}\)，\(\pi(D)\le C_\varphi\delta^3\)。设 \(Y_D=C_{\mathbf 1_D}\)、\(m_D=\mu_hY_D\)。已有真实条件均值的横向平方误差界 (1a) 给 \(\|\mathbb E_\nu[Y_D\mid\tau]-\pi(D)Y_2\|_2\le C\)，这是把向量误差与 \(\mathbf1_D(\sqrt{\pi_i})_i\) 配对。给定 \(\tau\) 后 \(Y_D\) 的方差至多一，故 \(\operatorname{Var}_\nu Y_D\le C_\varphi(1+\delta^3\sqrt V)^2\)。双层零外场再沿正探针 \(Y_D\) 倾斜，其方差由零场值上盖，故 \(Y_D\) 的 \(L^p\) 范数至多 \(C_\varphi\sqrt p(1+\delta^3\sqrt V)\)；给定另一层作条件期望仍有此界。[真实横向条件均值估计 (1a)](collective-mode.md)

这个尾界也成立在原 \(\mathbb P\) 所选的插值上，常数允许变化。确实在 (1) 的同一 Dirichlet 公式中，以 \(m_D\) 代替第二个插值变量 \(z\)，用 \(b_T(y)\psi(m_D)\) 测试。沿翻转 \(dm_D/du=\gamma w_i\operatorname{Cov}_h(Y_D,\sigma_i)\ge0\)，故前面证明 (5) 的截断与尾积分逐步适用。得到 \(\mathbb P(|m_D|>b(1+\delta^3\sqrt V))\le C e^{-cb^2}\)，一致于这些盒。先用 (2) 使 \(|m|\ge k_\epsilon\sqrt V\) 的失败概率小于 \(\epsilon/4\)。再取固定 \(\delta\) 足够小，\(\delta^3\sqrt{\log(2/\delta)}\) 足以吸收上述各盒的并集，最后取 \(V\) 足够大。因此除去概率小于 \(\epsilon/4\) 的事件，所有这些盒都有 \(|m_D|\le k_\epsilon\sqrt V/2\)。缩小年龄常数还可同时实施外层的晚时要求。

选择覆盖 \(i\) 所在小立方的扩大盒 \(D\)。其外部与 \(i\) 相距至少 \(\delta R\)，并有 \(|\mu_h(Y-Y_D)|\ge k_\epsilon\sqrt V/2\)。在 (9) 的逐点正差中限制 \(j\notin D\)，Cauchy–Schwarz 仍给

\[
 \frac1{F_i}\sum_{\lVert j-i\rVert_\infty\ge\delta R}
          a_j[G_{ij}-\operatorname{Cov}_h(\sigma_i,\sigma_j)]
      \ge c_\varphi h_R\,|\mu_h(Y-Y_D)|^2 .
\]

最后撤去内层短时间。对任一所选 \(i\)，以 \(\sigma_i\) 和 \(Y_{\rm far}=\sum_{|j-i|_\infty\ge\delta R}a_j\sigma_j\) 作两个端点。两者格点系数的 \(\ell^2\) 范数至多一，两枚中心化的 Langevin 提升在任意 \(h\) 下亦有统一二阶矩界，因为 \(0\le a_j\mathbf 1_{\rm far}\le a_j\)。所以已有格点扩散的阶乘短时界及可逆谱多项式延拓给出内层早于 \(T\) 的路径质量至多 \(C(e^{-c\delta R}+e^{-c\delta^2R^2/(1+T)})\)，在零场和所选 \(h\) 下一致。严格记录的包络在零位移给 \(h_R\ge c R^{-p'}\)，并有 \(F_i\ge c\sqrt{h_R}\)。取 \(T=c_2R^2/\log(2+R)\)、\(c_2\) 充分小，故两个短时质量之和除以 \(F_i\) 后为 \(o(h_R)\)。这证明 (11)。[场一致的长程短时界 (3) 及其证明](crossed-noise.md)

在 \(\gamma=1,\ d\to0\) 有另一种取舍，可保住整个实际屏蔽 \(\asymp1/V\)。写

\[
 D_*(i,h)=\frac1{F_i}\sum_{|i-j|_\infty\ge\sqrt R}a_j
       (\Theta^{i,j}_0-\Theta^{i,j}_h)
              \{t'\ge c_4R/\log(2+R)\}.
\]

对所有选中的 \((i,h)\)，有 \(|D_*(i,h)-(1-R_i(h))|=o(1/V)\)。近区的逐点总损失介于零与 \(\sum_{|i-j|<\sqrt R}a_jG_{ij}/F_i\le C R^{-(3-p')/2}\) 之间，使用严格记录的内区包络和格点壳和。(9) 给 \(V\le C h_R^{-1/2}\le C R^{p'/2}\)，故近区上界与 \(1/V\) 的比在 \(p'<3/2\) 时趋零。远区的两份内层短时质量用同一谱多项式估计，只需把距离取为 \(\sqrt R\) 并选足够小的固定 \(c_4>0\)。令 \(T_R\ge0\)，于是

\[
 \left|\mathbb E_{\mathbb P}[\mathbf 1_{\{t\ge T_R\}}D_*(i,h)]
                 -\frac{V-L}{V}\right|
 \le \frac{C T_R}{\chi_R V}+o(1/V).                                \tag{12}
\]

这里撤去外层早时只对原来处于 \([0,1]\) 的损失使用年龄概率上界。由同单元 (1c)–(1d)，\(V-L\) 有统一正下界。因此 \(T_R=o(\chi_R)\) 时 (12) 给相对 \(o(1)\) 的误差；取 \(T_R=c_5\chi_R\)、\(c_5\) 充分小，仍保留原损失的固定正比例。式 (11) 则同时固定宏观空间间距及更长的外层时钟，所得正下界为 \(h_RV\)。[临界竖键的实际差模方差 (1c)–(1d)](collective-mode.md)

要达到原题充分的统一正屏蔽，尚需证明真实异号场造成更强的远区传播衰减。所有热浴记录先在有限自由盒内定义，使用同盒的 \(G,a,w\)。每个固定 \(R\) 先取充分大自由盒，带竖键的平衡量、带有限支撑外场的单层平衡量及这里的有限支撑归一化依有界倾斜收敛。各概率和误差界对充分大的盒一致，无须给全体年龄及环境预设无限体积极限。

# 空间磁化读数给定时的三次 Langevin 恢复力

2026-11-30，作者推导。若 \(D_R=3-\mu Y_R^4\to0\)，可以在分辨率也趋于零的四维磁化读数上求出真实格点 Langevin 瞬时漂移的条件均值。其线性部分由逐尺度协方差给出。来自三个不同远区的三次项，在[四点尺度](separated-deficit.md)上具有固定符号和 \(D_R\) 阶的系数。这里直接条件于读数的值，因而可用八个预先指定的读数区分该项。外加的读数精度和比它更细的原格点观测在末节区分。

## 非退化的四个分离读数

使用[正的归一化四点测度 \(\mathsf U\)](separated-deficit.md)及其在四个分离开集中的正质量。可将四个固定探针 \(f_j\) 选得使 \(X_j=X_R(f_j)\) 的零场协方差矩阵 \(S_R\) 还满足 \(cI\preceq S_R\preceq CI\)。证明如下。选择 \(\varphi^{\otimes4}\mathsf U\) 的一个两两分离的支撑点，四个位置均可取在 \(\{\varphi>0\}\) 内，该开集有全部加权质量。取各自半径 \(\varepsilon\) 的小盒，用在半径 \(\varepsilon/2\) 内有固定正下界的光滑探针，支撑于小盒且被 \(\varphi\) 上盖。无论 \(\varepsilon\) 取多小，四者仍有正的 \(\mathsf U\) 配对。格盒重叠计数及滑动红外界 \(\chi_{\varepsilon R}\ge c\varepsilon^2\chi_R\) 给 \(S_{jj}\ge c'\varepsilon^5\)。各中心的最小距离固定为正，分离点的二点函数至多为 \(C\chi_R/R^3\)，由轴向单调与盒求和得到。故 \(|S_{ij}|\le C'\varepsilon^6\) 对 \(i\ne j\) 成立。选足够小而固定的 \(\varepsilon\)，矩阵即一致严格对角占优。常数可依赖所选中心和探针。[三维滑动红外界 SBP5–SBP7](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/sparse-boundary-pins.md)

用[局域 Langevin 提升](lattice-langevin.md)的格点行读数 \(C_j=c_j\cdot z=X_j+c_j\cdot\xi\)，\(\tau_j=|c_j|^2\)；给定自旋，\(\xi\) 是独立单位高斯向量。\(c_i\cdot c_j=0\) 对 \(i\ne j\) 成立。在各自读数旁边、但与所有 \(c_j\) 的支撑分开的一个小邻域中，还有一枚严格局域的标准 OU 坐标 \(G_j\)。例如选边 \(e=xy\)，向量取该边行上的 1 以及两端格点行上的 \(-\sqrt{\beta_c}/s\)，然后归一化为 \(d_j\)。则 \(Q^\mathsf T d_j=0\)，四组行可取不交，并有 \(c_i\cdot d_j=0\)。于是 \(G_j=d_j\cdot z\) 在零场平衡态下是彼此独立、也独立于全体自旋和 \(C_j\) 的标准高斯；在扩散中其漂移为 \(-G_j\)。

以下限于 \(D_R\to0\) 的序列。令 \(\delta_R=D_R^{1/4}\log(e/D_R)\)，读出
\[
 Z_j=C_j+\delta_R G_j,\qquad
 \Sigma_R=S_R+\operatorname{diag}(\tau_j)+\delta_R^2 I .
\]
因此 \(\delta_R\to0\) 且 \(\Sigma_R\) 上下有界。所求是给定 \(Z=y\) 后原格点行读数的恢复力
\[
 H_i=-\mathcal L_0 C_i/\tau_i
     =\frac{C_i-\sum_x a_{i,x}\tanh((Q^\mathsf Tz)_x)}{\tau_i},
 \qquad a_{i,x}=f_i(x/R)/\sqrt{V_R}.
\]
对密度 \(p_R\) 有精确公式
\[
                     \mathbb E[H_i\mid Z=y]=-\partial_i\log p_R(y).   \tag{1}
\]
事实上对光滑紧支撑的 \(g\) 分部积分给 \(\mathbb E[H_i g(Z)]=\tau_i^{-1}\mathbb E[\nabla C_i\cdot\nabla g(Z)]=\mathbb E[\partial_i g(Z)]\)。正的高斯卷积密度给右边在每个 \(y\) 的连续版本。可先在有限自由盒推导，再固定 \(R\) 穷竭。这里只用有限支撑的行、近邻的自旋和条件高斯，静态极限与 (1) 的测试函数恒等式直接相容。

## 空间密度的四阶展开

记 \(\gamma_{\Sigma}\) 为协方差 \(\Sigma\) 的中心高斯密度，\(U_{ijkl}^{R}=\mathsf U_R(f_i\otimes f_j\otimes f_k\otimes f_l)\)。对每个固定非负整数 \(m\)，
\[
 \left\| p_R-\gamma_{\Sigma_R}
   +\frac{D_R}{24}\sum_{i,j,k,l} U^R_{ijkl}\,
                     \partial_i\partial_j\partial_k\partial_l\gamma_{\Sigma_R}
       \right\|_{C_b^m(\mathbb R^4)}
       \le C_{m,f}D_R^{3/2}.                                         \tag{2}
\]
这里 \(C_b^m\) 范数取至 \(m\) 阶各导数的一致上界。所用的是实际的 \(\Sigma_R\)，不需要协方差按 \(D_R\) 的速度收敛。

证明。在[压力展开 (5)](separated-deficit.md)的极化证明中保留系数界，任意实单位方向的 \(2n\) 阶对数系数在 \(n\ge2\) 时至多 \(C^{2n}D_R^{n/2}\)。在 \(|t|\le cD_R^{-1/4}\) 展开 \(\mathbb E e^{it\cdot Z}\)，取小的固定 \(c>0\)。高于四阶的对数项总和至多 \(C D_R^{3/2}|t|^6\)，全部非二次项至多 \(C D_R|t|^4\)。后者至多 \(C c^2\sqrt{D_R}|t|^2\)，被 \(\Sigma_R\) 的严格二次衰减吸收。将指数展开到四阶后，其误差逐点至多
\[
 C e^{-c'|t|^2}\big[D_R^{3/2}|t|^6+D_R^2|t|^8\big].
\]
在其余频率上，独立 OU 读数给 \(|\mathbb E e^{it\cdot Z}|\le e^{-\delta_R^2|t|^2/2}\)。乘 \((1+|t|)^m\) 后该尾部积分至多
\(C_m(1+\delta_R^{-4-m})\exp[-c''\delta_R^2/\sqrt{D_R}]\)，对每个固定幂次均为 \(o(D_R^k)\)。高斯及其四阶导数的傅里叶尾也满足所需界。傅里叶反演证明 (2)。该证明同时控制了频率随 \(R\) 增长的区间；仅有固定实场的矩收敛不足以进行这一步。

设 \(P_R(y)=\sum_{ijkl}U_{ijkl}^{R}(\partial_{ijkl}\gamma_{\Sigma_R})(y)/\gamma_{\Sigma_R}(y)\)。这是四阶多元 Hermite 多项式的线性组合。由 (1)–(2) 在任意固定紧集上得到
\[
             \mathbb E[H\mid Z=y]=\Sigma_R^{-1}y+
                              \frac{D_R}{24}\nabla P_R(y)+O(D_R^{3/2}). \tag{3}
\]
任意预先固定阶数的空间导数在同一紧集上亦有此余项；密度有固定正下界，故可对对数求导。在 \(y=\Sigma_R t\) 坐标中，\(P_R(\Sigma_R t)\) 的最高次项就是 \(\sum U^R_{ijkl}t_it_jt_kt_l\)。

## 给定三个远区读数后的混合力

写 \(\mathcal F_R(t)=(\Sigma_R\,\mathbb E[H\mid Z=\Sigma_R t])_1\)。它是以实际协方差校准的四种原格点漂移的一个固定于该尺度的线性组合。对任意固定 \(l>0\)，
\[
 \frac1{(2l)^3}\sum_{\epsilon_2,\epsilon_3,\epsilon_4=\pm1}
       \epsilon_2\epsilon_3\epsilon_4\,
       \mathcal F_R(0,l\epsilon_2,l\epsilon_3,l\epsilon_4)
       =D_R U^R_{1234}+O_{l,f}(D_R^{3/2}).                          \tag{4}
\]
对 (3) 先乘 \(\Sigma_R\)，其四阶多项式贡献变为 \(\partial_{t_1}P_R(\Sigma_R t)\)。三处居中差分消去线性项以及所有没有同时包含 \(t_2,t_3,t_4\) 的项，剩下的系数是 \(24U^R_{1234}\)。沿所选尺度 \(U^R_{1234}\) 趋于严格正数。故 (4) 是一项有确定符号、相对误差趋零的局域漂移测试。以往对力的结果给出弱三阶配对及其慢频带，本式给的是多个空间读数下的条件力值。[慢热浴力](slow-force-response.md)

上述证明使用的附加读数标准差为 \(D_R^{1/4}\log(e/D_R)\)。对于 (2)–(4) 中的固定阶零场展开，带符号方向的更强 Fourier 界允许把这一标准差降到 \(K_m\sqrt{D_R\log(e/D_R)}\)。原格点读数自带的标准差只有 \(\sqrt{\tau_i}\)；在本文的四阶记录上它可小得多。在 \(p_*=3/2\) 分支，若满足同一尺度的盒形状条件，还可完全去掉额外 OU 坐标。式 (4) 没有证明原单位下的三次响应有尺度一致的幅度。[带符号 Fourier 界与原生密度式 (9)](native-density.md)

## 在临界倾斜的读数尺度上放大信号

令 \(e_R=D_R^{1/4}\)，记 \(L_R(v)=\log\mathbb E e^{v\cdot Z}\)，
\[
 B_R(x)=\frac{x^\mathsf T\Sigma_R x}{2e_R^2}-L_R(x/e_R).
\]
这里的 \(B_R\) 是四个实参数上的压力修正。由 (2) 证明中用到的对数级数，存在与 \(R\) 无关的小复邻域 \(|x|<c\)，在其较小紧集上 \(B_R\) 的各固定阶导数一致有界，且
\[
 B_R(x)=\tfrac1{24}\mathsf U_R\big((\textstyle\sum_j x_j f_j)^{\otimes4}\big)
               +O(|x|^6).
\]
最后的余项的一阶导数为 \(O(|x|^5)\)。在读数的真实指数倾斜 \(v=x/e_R\) 下，均值和协方差精确为
\[
 m_v=e_R^{-1}\Sigma_R x-e_R\nabla B_R(x),\qquad
 C_v=\Sigma_R-e_R^2\nabla^2 B_R(x).
\]
对小的实 \(|x|\le c/4\) 统一有 \(C_v\succeq c'I\)。在倾斜中心周围的有界位移 \(z\) 上，
\[
 \mathbb E[H\mid Z=m_v+z]
       =v+C_v^{-1}z+O(e_R^3),\qquad
 \Sigma_R\,\mathbb E[H\mid Z=m_v+z]-(m_v+z)
       = e_R\nabla B_R(x)+O(e_R^2|z|+e_R^3).                       \tag{5}
\]
证明时在该实倾斜下先中心化。其对数特征函数在 \(|t|\le c''/e_R\) 为 \(-t^\mathsf TC_vt/2+O(e_R^3|t|^3)\)，由 \(B_R\) 的复邻域及三阶 Taylor 余项得到，此误差可吸收于高斯衰减。余下频段仍由 \(\delta_R\) 控制，因指数倾斜只平移独立高斯的均值。与 (2) 相同的反演将倾斜中心密度及其一阶导数逼近 \(\gamma_{C_v}(z)\) 至 \(O(e_R^3)\)。对有界 \(z\) 分母有正下界；由 \(\log p_R(y)=\log p_{R,v}(y)-v\cdot y+L_R(v)\) 与 (1) 得 (5)。

现在取 \(x=(0,l\epsilon_2,l\epsilon_3,l\epsilon_4)\)，其中 \(l>0\) 充分小且固定。在八种情形分别读出 (5) 第二式的第一分量，并按 (4) 取含三个符号的差分。即使每次只把 \(Z\) 定位到 \(m_v+[-e_R,e_R]^4\)，在每条读数上减去实际的线性项后，箱内条件平均也给
\[
 e_R\,[\,U^R_{1234}+O(l^2)\,]+O_l(e_R^3).                          \tag{6}
\]
先用正的极限配对选 \(l\)，再取 \(R\) 足够大，这就给出 \(c_lD_R^{1/4}\) 的净力下界。放大有可计算的代价。在零场，单个箱的概率为
\[
 \asymp_l e_R^4
       \exp\!\left[-x^\mathsf T\Sigma_Rx/(2e_R^2)\right].
\]
事实上在倾斜中心密度有正的双边界，在这一级箱宽内 \(v\cdot z=O_l(1)\)，而 \(L_R(v)-v\cdot m_v=-x^\mathsf T\Sigma_Rx/(2e_R^2)-B_R(x)+x\cdot\nabla B_R(x)\)。也可在普通自旋外场 \(\sum_j v_j a_j\) 中实现相同的倾斜读数，只需把独立 OU 读数的均值作对应的确定平移。这里实际变动的仍是原临界模型的磁场。式 (6) 在可定位的稀有读数上给出更大的三次恢复力；它进入原零场四点量时还须支付这些读数的权重。

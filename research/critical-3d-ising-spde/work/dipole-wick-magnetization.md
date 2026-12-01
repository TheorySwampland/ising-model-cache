# 三个原磁梯度的 Wick 乘积携带整枚长波磁场

2026-12-01，作者推导。在原三维临界最近邻自由态中，可用一个固定、立方对称的局域三次多项式重建全部平滑长波磁化。多项式只含原键梯度的三次 Wick 乘积，Wick 减项使用真实二点函数。相同协方差的高斯梯度在此读数上却只给白噪声量级。即使对每条键只作一次很弱的连续布朗观测，这个差别也能直接测出。构造由有向边报告的三次热浴恒等式出发，向真实物理时钟的低能谱和未作离散化的连续测量传递。[本单元的有向键三次解码](rotor-oriented-bond-field.md) · [原站热浴的三次漂移](cubic-equation.md) · [键白噪声及梯度红外界](dipole-noise.md)

## 原自旋的微观梯度表示

取 \(J=\beta_c\)，记 \(\sigma_i\) 为原自旋，\(s_i=\sum_{j\sim i}\sigma_j\)，\(g_e=\sigma_v-\sigma_w\) 为定向真键 \(e=vw\) 的梯度。对相邻于固定小邻域的三枚键，定义
\[
 :g_e g_f g_l:\ =g_eg_fg_l-
       \mu(g_e g_f)g_l-\mu(g_e g_l)g_f-\mu(g_f g_l)g_e .
\]
有一组只依赖 \(J\) 的有限实系数，使相应的平移局域读数 \({\cal C}_i=\sum_{e,f,l}b_{i;efl}:g_e g_f g_l:\) 满足逐现场恒等式
\[
 \sigma_i={\cal C}_i+\sum_z k_z\sigma_{i+z}+R_i,\qquad
 \sum_z k_z=0,\quad k_z=k_{-z},\qquad E_i R_i=0 .                       \tag{1}
\]
这里 \(k\) 有固定有限支撑，\(E_i\) 是给定其余原自旋后的真正单站热浴，且 \(R_i=w(s_i)[\sigma_i-\tanh(Js_i)]\) 中的 \(w\) 有界。

从有向边三次解码的原热浴等式直接取 \(P_i=\sigma_i-w(s_i)[\sigma_i-\tanh(Js_i)]\)。它是固定短原格路径上的一次梯度与三次梯度乘积之和。这里需要将三次项改为用真实二点减项的 Wick 乘积，产生的一次项仍是梯度。对原点立方对称群平均，线性模板即为有限、反演对称、系数总和为零的 \(k\)，给出 (1)。[旧式 (3)–(4) 的局部条件均值与梯度模板](rotor-oriented-bond-field.md#三枚不同原边给一项局部磁读数)

若 \(y\ne i\)，则 \(\mu(R_i\sigma_y)=0\)。因此下式对任意距离逐点成立：
\[
 \sum_{e,f,l}b_{i;efl}\,\kappa_\mu(\sigma_y,g_e,g_f,g_l)
    =G(y-i)-\sum_z k_zG(y-i-z)
       -{\bf1}_{y=i}\mu(\sigma_iR_i).                                    \tag{2}
\]
所用三枚梯度都在 \(i\) 的固定邻域。于是这个有符号的微观连通四点组合在长波段携带真实二点的全部奇异部分。例如在平移不变的周期盒，对称局域施工及盒内二点给相同公式，离散 Fourier 乘子满足 \(\widehat k(p)=O(|p|^2)\)，接触项只给有界常数。原外场为零，不需假设宏观磁化高斯化。

## 真热浴的频带误差

按题面取 \(a_i=\varphi(i/R)/\sqrt{\operatorname{Var}M_R(\varphi)}\)，\(Y_R=\sum_i a_i\sigma_i,\ {\cal C}_R=\sum_i a_i{\cal C}_i\)。则
\[
 \|Y_R-{\cal C}_R\|_{L^2(\mu)}\le C_\varphi\chi_R^{-1/2},\qquad
 \|\mathbf1_{[0,\lambda]}({\cal H})(Y_R-{\cal C}_R)\|_{L^2(\mu)}
     \le C_\varphi\big(\sqrt{\lambda/\chi_R}+R^{-2}\big),                 \tag{3}
\]
其中 \({\cal H}=\sum_i(I-E_i)\) 为每站速率一的原可逆热浴。第一式可同时用于任意有限组真时差。

确实，\(R_i,R_j\) 在不邻接且不同站时不相关，因为 \(R_j\) 不涉及 \(\sigma_i\)。故 \(\|\sum_i a_iR_i\|_2\le C\|a\|_2\)。对任意热浴形式域中的 \(f\)，单站条件协方差及 Cauchy 给
\[
 \left|\mu\!\left(f\sum_i a_iR_i\right)\right|
       \le C\|a\|_2 \Big(\sum_i\mu\operatorname{Var}_i f\Big)^{1/2}.
\]
取 \(f\) 在相应谱带得到 \(\sqrt\lambda\) 增益。又 \(\|a\|_2\asymp_\varphi\chi_R^{-1/2}\)。卷积 \(k*a\) 的零阶和一阶项都消失，Taylor 余项逐站由 \(C_\varphi R^{-2}\) 乘同一归一分母的一枚固定正包络支付。该包络磁场的二范数有体积一致上界；也可先在有限盒计算再按固定 \(R\) 耗尽。结合三维红外界 \(\chi_R\le C R^2\) 得 (3)。特别在同一组真实稀低频读数中，用微观梯度的三阶 Wick 乘积代替原磁化，误差能小于其等时白噪声量级。[磁源包络与方差归一](source-geometry.md) · [原热浴的 Dirichlet 形式](heatbath-relaxation-cumulant.md)

## 一次连续偶极观测

令 \(s>0\) 为每条原边的有效强度。在同一份零场样本上独立观测到时间一的 \(dO_e=\sqrt{s}\,g_e\,dt+dW_e\)，写 \(Z_e=O_e(1)/\sqrt{s}\)。令 \(K_{ef}=\mu(g_e g_f)\)。在 (1) 的 \({\cal C}_R\) 中将 \(g\) 改为 \(Z\)，并将 Wick 的二点减项改为实际观测协方差 \(K+s^{-1}I\)，得到一次标量读数 \({\cal D}_R(s)\)。它满足
\[
 E|{\cal D}_R(s)-Y_R|^2\le e_R,\qquad
 E_{\rm Gauss}|{\cal D}_R(s)|^2\le e_R,\qquad
 e_R=C_\varphi(1+s^{-3})/\chi_R .                                         \tag{4}
\]
第二项在与原 \(Z\) 具有同一完整协方差的中心高斯阵列上，使用完全相同的多项式和减项。

给原自旋后 \(Z=g+s^{-1/2}W(1)\)。条件期望精确撤去额外噪声的 Wick 收缩，留下 \({\cal C}_R(g)\)，包括同一条边重复的项。条件次中心矩由真实有界梯度及固定次数的高斯矩上盖；两处小邻域不相交时，条件误差独立。故新增误差至多为 \(C(1+s^{-3})\sum_i a_i^2\)，得首式。在高斯比较中，\(K=\nabla G\nabla^*\) 的 \(\ell^2\) 算子范数由原 Ising 的梯度红外界一致上盖。系数的平移叠加 \(L=\sum_i a_i b_i\) 满足 \(\sum_{efl}|L_{efl}|^2\le C\sum_i a_i^2\)，因任一键三元组来自固定有限多个中心。三阶高斯混沌等距给 \(E_{\rm Gauss}|{\cal D}_R|^2\le 6\|K+s^{-1}I\|^3\sum_{efl}|L_{efl}|^2\)，证第二式。[Fröhlich、Simon 与 Spencer 的红外界](https://doi.org/10.1007/BF01608557)

只要 \(s^3\chi_R\to\infty\) 且 \(\chi_R\to\infty\)，真实读数就在均方中恢复题面带符号的 \(Y_R\)，协方差匹配的高斯读数则趋零。即使 \(s\downarrow0\)，两份连续资料仍可凭这一个宏观标量以固定优势区分。由 \(\mu Y_R^2=1,\mu Y_R^4\le3\) 可直接用固定阈值给优势。若 \(D_R\to0\)，则 \(Y_R\Rightarrow N(0,1)\)，取充分缓慢趋零的阈值，辨认错误率趋零。另一方面，原阵列中任意纯线性读数对 \(Y_R\) 的解释方差至多为 \(Cs\)：有 \(\|\mu(Y_R g)\|_2^2\le\|K\|\mu Y_R^2\)，而白噪声给读数协方差以 \(s^{-1}I\) 的下界。奇偶对称性使加入二次读数的线性组合仍服从同一上盖。

同一试验可作定量的小球判别。对各固定 \(v\in\mathbb R\)、\(l\ge0\)，
\[
 D_R\ \ge\ c\left[P\big(|{\cal D}_R(s)-v|\le l\big)
                        -C_\varphi(l+e_R^{1/3})\right]_+^4 .             \tag{5}
\]
在原方差归一的 Lee–Yang 乘积中，最小正特征零点 \(\alpha_1\ge(12/D_R)^{1/4}\)，且 \(|\mu e^{itY_R}|\le e^{-t^2/2}\) 对 \(|t|<\alpha_1\)。用平方 sinc 核上盖一段宽度 \(l+\alpha_1^{-1}\) 的区间，得一致小球界 \(C(l+D_R^{1/4})\)。再以 (4) 和阈值 \(e_R^{1/3}\) 比较两枚读数，即得 (5)。微观三梯度的强磁投影在真模型中已确定；原缺口是否有正子列仍需额外控制宏观小球质量或其余独立判据。[真实特征零点与小球估计](heatbath-relaxation-cumulant.md)

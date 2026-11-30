# 同一份独立外场中的自由盒误差

2026-11-30，作者推导。取精确临界耦合。在 \(p_*<3/2\) 的严格二点记录上，外盒半径 \(H\) 与探针尺度 \(R\) 的比只要趋于无穷，就能在**同一份独立标准高斯数组**上比较两个实际外场实验。一个取无限自由态，另一个取有限自由盒，两边分别用自己的零场二点函数校准。无需先假设四阶缺口趋零。对任一固定场强 \(t>0\)，磁化均值和热方差的均方根误差均为 \(O_t((R/H)^{c_t})\)，其中 \(c_t>0\) 可依赖严格记录的指数。对目前实测的双瓣探针，固定 \(H/R=1\) 也有一个单向结论。若原缺口沿所选记录趋零，该盒同样必须满足高斯预测。因此若在这些盒里证明固定幅度的偏离在无界子列上持续，即可推回原无限体积。

## 远边界的零场耦合

令 \(I\subset[-a_0R,a_0R]^3\) 为固定非负光滑探针的正支撑。把几何权重 \(b_i\) 归一为 \(\sum b_i=1\)，于是 \(b_i\le C R^{-3}\)；此归一化不改变实际场及磁化读数。对 \(A=\infty,H\)，记 \(G_A\) 为相应零场二点矩阵，\(v_A=b^\mathsf T G_A b,\ a^A=b/\sqrt{v_A},\ F^A=G_Aa^A,\ w_i^A=b_i/(G_A b)_i,\ u_i^A=\sqrt{a_i^A F_i^A}\)。所有带 \(H\) 的量用 \(Q_H=[-H,H]^3\cap\mathbb Z^3\) 的自由边界。令 \(X_i^A=\sqrt{w_i^A}\sigma_i^A,\ Y_A=a^A\cdot\sigma^A=u^A\cdot X^A\)，\(K_A=\mathbb E X^A(X^A)^\mathsf T\)，\(D_A=3-\mu_A Y_A^4\)。给两边同一 \(g\sim N(0,I_{|I|})\)，所施物理外场分别为 \(\sqrt{tw_i^A}g_i\)。相应的热均值、方差记作 \(m_A(g),S_A(g)\)。

写 \(s_R=\chi_R/R^3,\ \epsilon=R/H\)。严格记录给某个 \(p<3/2\)，在支撑差集有 \(G_\infty(i,j)\le C s_R[R/(1+|i-j|_\infty)]^p\)、\((G_\infty b)_i\asymp s_R\)。六面骨架反射及滑动红外界给 \(H/R\) 足够大时
\[
 0\le G_\infty(i,j)-G_H(i,j)\le C s_R\epsilon,\qquad
 \left|\frac{v_H}{v_\infty}-1\right|
 +\max_{i\in I}\left|\frac{w_i^H}{w_i^\infty}-1\right|
 +\|u^H-u^\infty\|_2\le C\epsilon.                                   \tag{1}
\]
镜像距探针至少 \(cH\)，每个像的二点至多 \(C\chi_R/(R^2H)\)。在整个 \(I\) 上也有 \(F_i^H/F_i^\infty=1+O(\epsilon)\)、\(a_i^H/a_i^\infty=1+O(\epsilon)\)。于是 \(w_i^A\asymp b_i/s_R\)，\(\|K_A\|_{\rm op}=1,\ K_Au^A=u^A,\ \operatorname{tr}K_A^2\le C\)。这些估计只用固定探针及二点包络。[严格记录的权重与平方迹](vertical-response.md) · [六面比较与滑动红外界](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

对两零场 FK 边构形作自由域单调耦合，小图的每个簇 \(C\) 均包含在大图的某一簇 \(J\) 中。先在有限大自由盒做，再耗尽。给小图各簇彼此独立的公平符号。记 \(z_C=\sum_{i\in C}b_i,\ Z_J=\sum_{C\subset J}z_C\)。每个与 \(I\) 相交的大簇取其中 \(z_C\) 最大的小簇的符号，遇平手用确定顺序。其余大簇独立着色。给定两边边构形，各大簇所用符号仍独立公平，所以两边均保有真实零场自旋边际。设 \(P_{ij}=\mathbb E[\sigma_i^\infty\sigma_j^H]\)。有 \(0\le P_{ij}\le G_\infty(i,j)\)，且
\[
 \sum_{ij} b_i b_j(G_\infty(i,j)-P_{ij})
   =\mathbb E\sum_J Z_J(Z_J-\max_{C\subset J}z_C)
   \le v_\infty-v_H .                                                   \tag{2}
\]
最后一步用 \(\sum_{C\subset J}z_C^2\le Z_J\max z_C\)。在共同的 \(b\) 归一化下，磁化之差的二阶矩至多 \(v_\infty-v_H\)，因为 \(b^\mathsf T P b\ge v_H\)。分别校准方差后，\(\|Y_\infty-Y_H\|_2\le C\sqrt\epsilon\)，以两边磁化的一致六阶矩乘回三次项，还得 \(|D_\infty-D_H|\le C\sqrt\epsilon\)。域单调性在有限源支撑上取极限即够用。

同一耦合独立抽两份，在跨副本的观测重叠 \(O_{AB}=X^A\cdot (X^B)'\) 中允许 \(A,B=\infty,H\)。先都用 \(w=w^\infty\)。换去其中一份自旋时，该重叠差的二阶矩为
\[
 \sum_{ij}w_iw_jG_A(i,j)
   [G_\infty(i,j)+G_H(i,j)-P_{ij}-P_{ji}]
 \le 2\sum_{ij}w_iw_jG_\infty(i,j)[G_\infty(i,j)-P_{ij}].
\]
右边先分 \(1+|i-j|_\infty\le\eta R\) 及其补。近区用严格包络的平方壳和，至多 \(C\eta^{3-2p}\)，\(\eta R<1\) 时此区为空。远区用 \(G_\infty\le C s_R\eta^{-p}\)、\(w_i\le C b_i/s_R\) 及 (2)，至多 \(C\epsilon\eta^{-p}\)。取 \(\eta=\epsilon^{1/(3-p)}\)。恢复各自校准时系数 \(w_i\) 变为 \(\sqrt{w_i^Aw_i^B}\)，相对误差 \(O(\epsilon)\)；用独立副本和二点非负性，该项的均方根至多 \(C\epsilon(\operatorname{tr}K_\infty^2)^{1/2}\)。于是对任意四个体积选择，
\[
 \|O_{AB}-O_{CD}\|_2\le C\epsilon^{\alpha/2},
 \qquad \alpha=\frac{3-2p}{3-p}>0.                                     \tag{3}
\]
这一步只控制观测所需的两副本重叠。单份微观自旋差的加权平方和可随格点数增长。

## 从弱场到指定的普通独立场

对白噪声底测度 \(\gamma\)，用每个真实零场态定义磁矩加权密度
\[
 N^A_{k,t}(g)=\mathbb E_A\big[Y_A^k
              \exp(\sqrt t\,g\cdot X^A-t|X^A|^2/2)\big],\qquad k=0,1,2 .
\]
由于硬自旋使 \(|X^A|^2\) 为常数，\(N^A_{1,t}/N^A_{0,t}=m_A\)，\(N^A_{2,t}/N^A_{0,t}=S_A+m_A^2\)，直接对应普通 iid 场。先取 \(1/16\le t\le1/8\)。白噪声内积 \(\langle N^A_{k,t},N^B_{k,t}\rangle_\gamma\) 等于 \(\mathbb E[Y_A^k(Y_B')^k e^{tO_{AB}}]\)。所有 \(O_{AB}\) 在 \(|t'|\le1/2\) 有一致指数矩。事实上极性对称与逐项 Wick 上界给单体积二副本行列式，混合体积可在每一阶的两个矩张量上作 Cauchy–Schwarz。对 \(|t'|\le1/2\)，这些行列式由平方迹一致控制。各 \(Y_A\) 有一致次高斯尾。在任意两个这样的内积间更换磁化因子时用 (2) 的均方根界，更换指数因子时用 \(|e^{tx}-e^{ty}|\le t|x-y|(e^{tx}+e^{ty})\) 及 (3)。对其余因子用 Hölder，得
\[
 \sup_{1/16\le t\le1/8}
 \|N^\infty_{k,t}-N^H_{k,t}\|_{L^2(\gamma)}
       \le C_k \epsilon^{\alpha/4}.                                    \tag{4}
\]
例如 \(e^{4tO}\) 的指数仍至多 \(1/2\)，足以让余下的任意固定次磁矩有界。[零场两副本的真实 Wick 上界](vertical-response.md)

对任一预定 \(t>0\)，取 \(T=2\max(1,t)\)。两边的后验协方差始终逐项介于零与各自 \(K_A\) 之间，因此 \(\|K_A\|_{\rm op}=1,\ \operatorname{tr}K_A^2\le C\) 给予 \(\|N^A_{k,T}\|_{1+\delta_T}\le C_{k,T}\)，\(\delta_T>0\)。这一正矩估计的证明对任意此类铁磁阵列成立。对 \(\|f\|_\infty\le1\) 考虑
\[
 B_f(z)=\langle f,\mathsf S_z(N^\infty_{k,T}-N^H_{k,T})\rangle_\gamma ,
\]
其中 \(\mathsf S_z\) 为标准 OU 半群。它在一片维数一致的开扇形中全纯有界，实时间 \(s>0\) 将强度从 \(T\) 变为 \(Te^{-2s}\)。在对应 \(1/16\le Te^{-2s}\le1/8\) 的固定实线段，(4) 将其上界改为 \(C\epsilon^{\alpha/4}\)。若目标 \(s_*=\frac12\log(T/t)\) 不在此段，取完全位于该扇形内、包含 \(s_*\) 和该线段的有界矩形，在内部去掉该线段。调和测度最大值原理用于 \(\log|B_f|\)，其中狭缝从 \(s_*\) 看的调和测度 \(\omega_t>0\)，取决于固定角度和上述几何，无关 \(R,H,f\)。因此在目标强度
\[
 \|N^\infty_{k,t}-N^H_{k,t}\|_{L^1(\gamma)}
 \le C_{k,t}\epsilon^{\alpha\omega_t/4}.                               \tag{5}
\]
目标点在线段上直接取 \(\omega_t=1\)。矩形可选得足够窄以留在开扇形内；沿狭缝的两个岸都有 (4) 的界。取 \(f\) 为目标密度差的符号给 (5)。[强度的 OU 全纯延拓及维数一致正矩](strong-observation.md)

转到普通 iid 场要除以每边各自的 \(N^A_{0,t}\)。固定 \(t\) 时有 \(\mathbb E_\gamma (N^A_{0,t})^{-q_t}\le C_t\)，某个 \(q_t>0\)。此界也只用任意后验协方差的平方迹与算子范数上盖。在白噪声下 \(m_A\) 关于 \(g\) 为奇且 \(\sqrt t\)-Lipschitz，\(0\le S_A\le1\)，故两个真实磁矩比均有一致的所有固定阶矩。具体地，令 \(z\) 为 (5) 右侧、将其截在 1，取事件 \(N^\infty_{0,t}\ge z^{1/4}\)、\(|N^H_{k,t}/N^H_{0,t}|\le z^{-1/4}\)。在此事件上，两边比值差的一阶积分至多 \(C(z^{3/4}+z^{1/2})\)；补集概率至多 \(C_t z^{q_t/4}+C_{k,t}z\)。由高阶矩及插值，存在 \(c_t>0\) 使
\[
 \boxed{\quad \|m_\infty-m_H\|_{L^2(\gamma)}
                 +\|S_\infty-S_H\|_{L^2(\gamma)}
                 \le C_t(R/H)^{c_t}.\quad}                            \tag{6}
\]
例如可取 \(c_t=\alpha\omega_t\min(1,q_t/4)/56\)。上面坏事件的概率为 \(O(z^{\min(1,q_t/4)})\)，Cauchy–Schwarz 将比值差的一阶矩控制为这个幂次的一半；用一致八阶矩从 \(L^1\) 插值至 \(L^4\) 再取得其 \(1/7\)。这也足以在 \(k=2\) 时扣去 \(m_A^2\)。因此 \(H/R=\log\log(3+R)\) 等任意发散比均可用。(1) 还直接给 \(\|(u^\infty-u^H)\cdot g\|_2\le C R/H\)。故实测的 \(\delta=\mathbb E_g S-1/2\)、有界 Lipschitz 的纵向 Stein 投影，以及固定阈值外留有正裕量的偏离概率，也可使用同一批独立场作体积比较。有限盒若有 \(\mathbb P(S_H>1/2+\lambda)\ge b\)，则无限体积有 \(\mathbb P(S_\infty>1/2+\lambda/2)\ge b-4C_t^2(R/H)^{2c_t}/\lambda^2\)，下侧同理。[实际似然的负矩](disorder-force.md) · [双瓣实验的定义](../output/quenched-twelve.md)

## 固定外盒的高斯预测

有限盒还能在不逐个匹配两份后验的情况下排除原缺口趋零。下面先对任意有限自由铁磁图取其自身的 \(G,a,F,w,u,K,Y,D\)。定义仅靠本图零场二点可得的量
\[
 B=\max_{i\in I}\frac{\sum_j w_jG_{ij}^2}{F_i^2}.
\]
对每个固定 \(t>0,\ B\le B_0<\infty\)，存在仅依赖 \(t,B_0\) 的正常数 \(C,c\)，使
\[
 \left\|S-\frac1{1+t}\right\|_{L^2(\gamma)}
 +\left\|m-\frac{\sqrt t\,u\cdot g}{1+t}\right\|_{L^2(\gamma)}
 \le C D^c.                                                            \tag{7}
\]
这里没有预设特征值尾部紧性。记 \(J_{ij}=G_{ij}/(F_iF_j)\)，\(dQ=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)a_i a_j a_k a_l\ge0\)，其总质量为 \(D\)。写 \(\pi_i=u_i^2\)，则 \(K_{ij}=u_i u_j J_{ij}\) 且 \((K^2)_{ii}\le B\pi_i\)，所以 \(\operatorname{tr}K^2\le B\)，\((K^n)_{ij}\le B u_i u_j\) 对 \(n\ge2\) 成立。对 \(L\ge1\) 记
\[
 A_L=\sum_{J_{ij}>L}a_i a_jG_{ij}\le \frac1L\sum_{ij}\pi_i\pi_jJ_{ij}^2
 \le B/L .
\]
用四点交换上界 \(-\kappa_4(i,j,k,l)\le2G_{ik}G_{jl}\)。对一枚 \(J_{ij}\)，在 \(J_{ij}>L\) 的和至多 \(2A_L\)。对两枚 \(J_{ij}J_{kl}\)，仅 \(J_{ij}>L\) 的和至多 \(2\sum_{J_{ij}>L}K_{ij}(K^3)_{ji}\le2 B A_L\)，另一对对称。因此
\[
 \int J_{ij}\,dQ\le 2B/L+LD,\qquad
 \int J_{ij}J_{kl}\,dQ\le4B^2/L+L^2D.                                \tag{8}
\]
令 \(L=D^{-1/3}\)（\(D\ge1\) 用一致矩界）。在 \(1/16\le t\le1/8\) 的两层竖键展开中，给两层加非负标量源 \(x,y\le1\)。把每层自旋 Wick 矩缺口用四个标记展开后，只须积分两枚 \(J\)、一枚 \(J\) 或常数。事实上耦合高斯的层内协方差除以 \(F_iF_j\) 至多 \(J_{ij}+B t^2/(1-t^2)\)，其磁均值除以 \(F_i\) 一致有界。式 (8) 遂将高斯双层配分函数 \(Z_{\rm GG}(x,y)\) 与真实双层 \(Z_{\rm SS}(x,y)\) 的绝对差上盖为 \(C_{B_0}D^{1/3}\)，因为此处高斯行列式至多 \(C_{B_0}\)。四标记展开逐阶为正，在任意有限铁磁图上成立。[带正源的四标记式 (2)–(5)](vertical-gaussian.md)

二者差的 \(x,y\) 幂级数系数均非负。相同单项式在一层自旋、一层高斯的混合配分函数中，系数介于这两个系数之间。故取 \(\partial_x^k\partial_y^k|_{x=y=0}\) 后，真实 \(N_{k,t}\) 与匹配高斯 \(N^{\rm G}_{k,t}\) 的白噪声平方距离，至多是 \(Z_{\rm GG}-Z_{\rm SS}\) 在零处的该导数，亦至多 \((k!)^2C_{B_0}D^{1/3}\)。两种输入都满足 (5) 所用的强度正矩，真实分母又满足负矩。复制 (5)–(6) 的狭缝上界与除法，高斯输入的两个比值是磁化 \(N(\sqrt t\,u\cdot g/(1+t),1/(1+t))\) 的一、二阶矩，得 (7)。

将 (7) 用于 \(Q_H\)。绝对四点 Ursell 函数随每条铁磁边增强而增加，重复指标亦可由额外叶子取强耦合极限处理，故
\[
  D_H\le (v_\infty/v_H)^2D_\infty .                                   \tag{9}
\]
因而在任何外盒序列上，若 \(B_H\) 及 \(v_\infty/v_H\) 有上界，固定的 iid 偏离能从有限盒推回原缺口。\(v_\infty/v_H\) 可由下一节的纯有限盒量上盖。即使无法事先确认严格记录，两个有限盒条件若经证明成立，仍可这样推论。式 (9) 也适用于已知 \(\beta'_R\le\beta_c\) 的自由盒，此时左侧与分母都用该盒的 \(\beta'_R\) 校准，分子和右侧缺口用原精确临界全格。只须另外支付这个实际方差比。[Ursell 耦合单调性](https://arxiv.org/abs/2207.12247) · [原证明的勘误](https://arxiv.org/abs/2611.09151)

对当前双瓣，沿严格二点记录**固定 \(H=R\)** 已足够保证 \(B_H\le C,\ v_\infty/v_H\le C\)。具体而言，每瓣是半径 \(0.35R\) 的球形正 bump，支撑离盒外至少 \(0.23R\)。六面比较的逐对误差至多 \(C_0s_R\)。需证明 \((G_H b)_i\ge c s_R\) 在整个正支撑成立，包括任意小权重的边缘点。对每个 \(i\) 取指向其瓣内部、固定开角的锥，在各个 \(\ell^1\) 球壳 \(k\in[\rho R,\eta R]\) 内至少有 \(c k^2\) 个格点，且其几何权重至少 \(c_\rho R^{-3}\)。这是球边的内锥性质；在近球心处任取小角锥即满足。先选 \(\eta\) 充分小，再选 \(0<\rho\ll\eta\)，都不随 \(R\) 变化。令 \(q(k)=G_\infty(0,ke_1)\)。MMS 给锥中每个真二点至少 \(q(k)\)，并由与立方壳的上比较得 \(\sum_{k\le\eta R}(1+k)^2q(k)\ge c\chi_{\lfloor\eta R\rfloor}\)。滑动红外给 \(\chi_{\lfloor\eta R\rfloor}\ge c\eta^2\chi_R\)，小壳 \(k<\rho R\) 的和由严格包络至多 \(C\rho^{3-p}\chi_R\)。把有限盒二点在锥中求和，镜像误差至多 \(C_0' \eta^3\chi_R\)。先让 \(C_0'\eta^3\le c\eta^2/4\)，再让 \(C\rho^{3-p}\le c\eta^2/4\)，最后乘 \(c_\rho R^{-3}\) 就得所需下界。这里直接对非负的有限盒二点使用锥内最小权重，边缘的小权重不会放大镜像费用。于是 \(v_H\asymp s_R,\ F_i^H\asymp\sqrt{s_R},\ w_i^H\le C/(R^3s_R)\)。二点平方壳和给 \(B_H\le C\)。两瓣各自足以支付其内部的校准。[双瓣形状](../output/quenched-twelve.md) · [MMS 命题 5.1 与滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5)

所以在这些严格记录上，若 \(H=R,\ t=1\) 的热方差偏离 \(1/2\) 固定量的概率有正下界，或者 \(|\mathbb E_g S_H-1/2|\) 有正下界，则由 (7)–(9) 得同列的 \(D_\infty\) 有正下界。有限比例的非高斯后验本身不必与无限体积逐种子相等。现有输出只涉及有限多个近临界数值尺度，尚未给这一持续性。

## 每份普通场的有限盒上下界

任意体积比、任何记录均有可实际测量的有限盒检验。取 \(G_H^+=\mu^+_{H,0}(\sigma_i\sigma_j)\)，使用**未截断**的加边二点，外面一层固定为加。零场 FK 自由与全连外边界的比较给逐项 \(G_H\le G_\infty\le G_H^+\)。记
\[
 k_H=\frac{b^\mathsf T G_H^+b}{v_H},\quad
 w_i^-=\frac{b_i}{(G_H^+b)_i},\quad w_i^+=\frac{b_i}{(G_Hb)_i},\quad
 Z=b\cdot\sigma/\sqrt{v_H}.
\]
则 \(1\le v_\infty/v_H\le k_H,\ w_i^-\le w_i^\infty\le w_i^+\)。零场两点的上界也可从更大自由盒开始，对 \(Q_H\) 外的各点加入正场，再令其趋于无穷；GKS 保证整个过程的原始二点单调。在给定的 iid 样本中，\(h_i^-\) 与 \(h_i^+\) 分别取 \(\sqrt{tw_i^-}g_i,\sqrt{tw_i^+}g_i\) 两者的最小值和最大值。设 \(M^-(s)\) 为负边界、场 \(h^-+s a^H\) 下的 \(\mu Z\)，\(M^+(s)\) 为加边界、场 \(h^++s a^H\) 下的 \(\mu Z\)。外部自旋的条件场和未知校准逐项被夹在这两者之间，所以 \(M^-(s)\le\mu_{\infty,h^\infty+s a^H}Z\le M^+(s)\)。右边和左边均只用该有限盒。

任一实外场及任意沿 \(Z\) 的倾斜下，\(Z\) 的方差至多 \(k_H\)，据任意外场二点比较可得。中心化 \(Z\) 因而有方差参数 \(k_H\) 的次高斯尾，四阶累积量绝对值至多 \(19 k_H^2\)。对上述无限态磁均值作对称有限差分，三阶导数就是这枚四阶累积量，截断误差至多 \(4 k_H^2s^2\)。对每个 \(s>0\)、每份独立场得到
\[
 \boxed{\quad
 \frac1{k_H}\left[\frac{M^-(s)-M^+(-s)}{2s}-4k_H^2s^2\right]_+
 \ \le\ S_\infty(g)\ \le\
 \min\left\{1,\frac{M^+(s)-M^-(-s)}{2s}+4k_H^2s^2\right\}.
 \quad}                                                                \tag{10}
\]
将若干 \(s\) 的区间取交仍为逐样本严格夹逼。当体积有限而无法引用渐近常数时，(10) 同时计入普通场符号、未知无限体积二点校准及归一化费用。下界或上界能否越过 \(1/(1+t)\) 可由实际有限盒模型检验。[Ding–Song–Sun 的任意外场比较](https://arxiv.org/abs/2107.09243)

有限盒的零场校准若来自一份独立样本，也可直接控制其误差。对同一真实零场图，设用 \(\widehat w_i=w_i(1+e_i)^2\) 产生外场，\(\max|e_i|\le\zeta\le1/2\)。若 \(B\le B_0\)，用同一标准高斯数组时，条件热均值与热方差的 \(L^2(\gamma)\) 改变量均至多 \(C_{t,B_0}\zeta\)。探针再乘 \(1+O(\zeta)\) 也满足此界。这里可条件于零场校准；需要相对误差的控制，一倍统计标准误自身不构成确定上界。

具体地，沿 \(h_i(s)=\sqrt{tw_i}(1+s e_i)g_i,\ 0\le s\le1\) 插值。令 \(Q(h)\) 为真实 \(m\) 或 \(S\)，\(f_i=\operatorname{Cov}_h(Y,\sigma_i)\)、\(k_i=\partial_{h_i}S\)、\(z_i=\mu_h\sigma_i\)。该场的两副本异号域表示给 \(|f_i|+|k_i|\le C F_i,\ |\partial_{h_i}\partial_{h_j}Q|\le C G_{ij}\)。后一估计对 \(S\) 可从协方差 \(c_{ij}(r)=\operatorname{Cov}_{h+ra}(\sigma_i,\sigma_j)\) 看出。\(c_{ij}(r)[\mu_h e^{r(Y-m)}]^2\) 为正测度的拉普拉斯变换，每个 \(r=\pm1\) 至多 \(eG_{ij}\)，故其在零处的一、二阶导数绝对值至多 \(C G_{ij}\)；除去分母的二阶导数只花 \(2S G_{ij}\)。高斯 Poincaré 和对称性给 \(\|z_i\|_2^2\le C_t B F_i^2\)。[真实异号域及曲率估计](local-field-coupling.md)

写 \(A_i=\sqrt{tw_i}e_i\,\partial_{h_i}Q\)，则 \(\partial_s Q=\sum_i g_i A_i\)。高斯散度的二次分部积分将 \(\sum_i(g_i A_i-\partial_{g_i} A_i)\) 的平方范数上盖于 \(\mathbb E(\sum_i A_i^2+\sum_{ij}|\partial_{g_j}A_i|^2)\le C_{t,B_0}\zeta^2\)，用到 \(\sum_iw_iF_i^2=1,\ \operatorname{tr}K^2\le B\)。剩余对角和用硬自旋恒等式 \(\partial_{h_i}^2 m=-2z_i f_i,\ \partial_{h_i}^2 S=-2f_i^2-2z_i k_i\)，逐项取 \(L^2\) 再求和即至多 \(C_{t,B_0}\zeta\)。对 \(s\) 积分得到校准误差的线性界。

## 原逐点热浴上的空间误差

令 \(C_A(g;\tau)=\operatorname{Cov}_{A,h^A}(Y_A(0),Y_A(\tau))\) 取原速率一热浴，各自从该场平衡态启动。等时方差与滞后协方差之差为正谱量。生成元的条件方差式给逐场 \(0\le S_A-C_A(\tau)\le\tau\sum_i(a_i^A)^2\le C\tau/\chi_R\)。也可用原局域传播估计把这个时间窗扩大。将 \(S_A-C_A(\tau)\) 分成距离 \(1+|i-j|_\infty\le\eta R\) 的近对及其余远对。各对的早时响应非负，近对全时份额至多 \(\sum_{\rm near}a_i^A a_j^A G_\infty(i,j)\le C\eta^{3-p}\)。远对使用连续时间热浴投影的传播估计，两边的 \((\sum a_i^A)^2\le C R^3\)。由 (6) 得
\[
 \|C_\infty(g;\tau)-C_H(g;\tau)\|_2
 \le C_t(R/H)^{c_t}+C\eta^{3-p}
       +C R^3[e^{-c\eta R}+e^{-c\eta^2R^2/(1+\tau)}].                \tag{11}
\]
于是 \(H/R\to\infty,\ \tau_R=o(R^2/\log R)\) 时，这两份真实局域更新的滞后磁化读数也相同至 \(o(1)\)。取 \(\eta_R\downarrow0\) 充分慢，使两个指数各自克服 \(R^3\) 即可。对固定 \(H=R\) 双瓣，(7) 的预测同样可读到这些滞后，因为早时响应的上述两项结论只需有限盒的校准及无限包络。这里的时间窗描述从平衡态出发的物理热浴。[原格点迟时响应及逐场传播界，式 (11)](local-field-coupling.md)

若给两边完全相同的确定场 \(h\) 和探针 \(Y\)（以无限零场方差一归一），还可在原热浴的所有滞后使用一个有限盒边界测量。在 \(Q_H\) 分别取正负极端边界的平衡热浴，与自由盒、无限格过程共享盒内时钟与更新均匀数。单点条件均值的单调性保序；初态可用相应平衡单调耦合，先在有限更大盒做再耗尽。对每个时刻，两中间过程的 \(\mathbb E|Y_\infty-Y_H|\) 至多 \(b_h=\mu_{H,h}^+Y-\mu_{H,h}^-Y\)，且 \(b_h\le2\sum_i a_i\mu_{H,0}^+\sigma_i\)。中心化以后每个时刻至多 \(2b_h\)。将两时刻中心化坐标分别截到 \([-L,L]\)，乘积的误差由 \(C Lb_h\) 与统一次高斯尾 \(C e^{-cL^2}\) 控制。因此当 \(0<b_h\le1/2\) 时，
\[
 \sup_{\tau\ge0}|C_{\infty,h}(\tau)-C_{H,h}(\tau)|
 \le C b_h\sqrt{\log(e/b_h)}.                                         \tag{12}
\]
此式的 \(Y,h\) 在两边相同。式 (11) 则覆盖两边独立零场校准后对同一高斯数组所作的实际实验。若 \(p_*=3/2\) 使严格的平方壳幂不可用，(10) 及 (12) 仍有效，(7) 的有限盒行平方和条件也仍可直接检验。(3) 在此端点缺少近距离平方重叠的统一可积性。对固定数值耦合所得数据，作精确临界子列的推论还需相应温度控制。[原热浴的极端边界比较](physical-refresh.md)

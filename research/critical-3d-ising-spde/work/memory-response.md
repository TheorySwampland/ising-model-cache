# 原自旋热浴的记忆核与临界二点衰减

2026-11-30，作者推导。取精确临界的三维最近邻 Ising 无限体积自由态 \(\mu\)，每个格点以速率一热浴更新。令 \(H=-L\)，\(P_t=e^{-tH}\)，\(G(x)=\mu(\sigma_0\sigma_x)\)，\(\chi_R=\sum_{|x|_\infty\le R}G(x)\)。记 \(m_i=\tanh(\beta_c\sum_{j\sim i}\sigma_j)\)，\(v_i=1-m_i^2\)，\(\nu=\mu v_0\)。对零动量的真实磁响应
\[
 b(t)=\nu^{-1}\sum_x\langle H\sigma_0,P_t\sigma_x\rangle
\]
有全尺度界
\[
 b(T)\ \le\ C\,\frac{\chi_{\lceil\sqrt T\rceil}}{T}\qquad (T\ge 2).       \tag{1}
\]
另有一枚可显式写出的局部力，它的正交传播记忆核 \(K_0(t)\ge0\) 满足
\[
 0<\int_0^\infty K_0(t)\,dt<\infty,\qquad
 \int_0^\infty\min(t,T)K_0(t)\,dt
       \ \ge\ c\,\frac{T}{\chi_{\lceil\sqrt T\rceil}}-1.                  \tag{2}
\]
因此采用本单元的空间红外估计后，\(b(T)=O((\log T)^{-\varepsilon})\)，记忆的一阶截断矩至少增长为 \(c(\log T)^\varepsilon\)。同一局部力还与原 Binder 缺口有一个带符号的恒等式 (13)。其中出现一项独立于记忆自相关的混合配对。[此前的零动量响应与可能的零频原子](filtered-force.md) · [空间红外输入及其前提](coulomb-rate.md)

## 单点梯度的局域传播

令 \(\partial_i f=(f(\sigma^{i,+})-f(\sigma^{i,-}))/2\)。一形式的第 \(i\) 个分量属于 \(\mathcal H_i=L^2(w_i)\)，其中 \(dw_i=v_i\,d\mu_{\hat i}\)，\(\mu_{\hat i}\) 为删去自旋 \(i\) 后的边际。记 \(d_i=\partial_i,\ d=(d_i)_i,\ \mathcal H_1=\bigoplus_i\mathcal H_i\)。单点条件律给
\[
 d_i^*U=(\sigma_i-m_i)U,\qquad d_i d_i^*=I,\qquad H=d^*d .
 \tag{3}
\]
尤其 \(d_i^*\) 是等距嵌入。对于每对非相邻且不同的点 \(i<j\)，取二形式测度 \(dw_{ij}=v_i v_j\,d\mu_{\widehat{ij}}\)，定义 \((d_1U)_{ij}=\partial_iU_j-\partial_jU_i\)。这里只对这类点对计入平方。相应正算子 \(W=dd^*+d_1^*d_1\) 在有限支撑圆柱一形式上为
\[
 (WU)_i=U_i+
 \sum_{j\notin\{i\}\cup N(i)}(\sigma_j-m_j)\partial_j U_i
       +\sum_{j\sim i} d_i d_j^* U_j .                                  \tag{4}
\]
事实上，非邻点 \(j\) 在 \(w_i\) 下的条件均值仍是 \(m_j\)，而 \(m_j\) 与 \(\sigma_i\) 无关。故 \(d_i d_j^*U_j=(\sigma_j-m_j)\partial_iU_j\)，与 \(d_1^*d_1\) 中相应交叉项精确抵消。余下的跨格点算子各有范数至多一，由 (3) 给出。

(4) 的对角和是冻结 \(i\) 的邻居、在其余格点运行的热浴正生成元加单位算子。其直和自伴，跨格点部分是范数至多六的有界自伴扰动。原有限支撑圆柱构成算子核。具体地，反复作用热浴项于有 \(n\) 个支撑点的一项，每一步最多新加六个支撑点，故第 \(k\) 个幂的上确界范数由 \(2^k\prod_{j<k}(n+6j)\) 乘原上界控制。圆柱是稠密解析向量，冻结情形也有此界。于是平方和的非负性延至 (4) 的自伴闭包。由于 \(d_1d=0\)，有
\[
 Wd=dH,\qquad
 \langle df,e^{-tW}dg\rangle=\langle Hf,P_tg\rangle .                    \tag{5}
\]
第一式在圆柱上逐项成立。反复应用给 \(W^kdg=dH^kg\)，而 \(\|dH^kg\|^2=\langle H^kg,H^{k+1}g\rangle\)。上述阶乘界允许在零附近比较两边的指数级数，再由正时间上的解析性得第二式。对中心圆柱读数积分至无穷得到 \(\langle df,W^{-1}dg\rangle=\mu(fg)\)，这里按正质量降至零解释。原热浴的零空间由尾函数组成，指定的临界态尾平凡。[临界态唯一性](https://arxiv.org/abs/1311.1937) · [本单元的热浴遍历性与响应](filtered-force.md)

## 空间动量与真实时间的比较

平移各分量至 \(\mathcal H_0\)，对格点指标作 Fourier 变换。(4) 的动量纤维是
\[
 W(k)=A+I+\sum_{|j|_1=1}e^{ik\cdot j}B_j,\qquad
 B_{-j}=B_j^*,\qquad \|B_j\|\le1 .
\]
\(A\) 为上述冻结生成元，\(B_j\) 为平移到原点的 \(d_0d_j^*\)。所有算子在实函数上取实值，且 \(W(k)\ge0\)。后者先对几乎处处 \(k\) 由直积分得到，再用有界扰动对 \(k\) 的范数连续性推至所有 \(k\)。记 \(e=\nu^{-1/2}\mathbf1\in\mathcal H_0\)，
\[
 r_k(s)=\langle e,(s+W(k))^{-1}e\rangle,\qquad
 \ell(k)=2\sum_{\alpha=1}^3(1-\cos k_\alpha).
\]
对 \(s>0\)，有
\[
 \boxed{\qquad r_0(s+\ell(k))\ \le\ r_k(s)\ \le\ r_0(s).\qquad}        \tag{6}
\]
左侧用实向量 \(u=(s+\ell(k)+W(0))^{-1}e\) 测试 \(r_k(s)\) 的变分式 \(\sup_u(2\Re\langle e,u\rangle-\langle u,(s+W(k))u\rangle)\)。在实 \(u\) 上，两种纤维的能量差的绝对值至多 \(\ell(k)\|u\|^2\)，因为相反方向的虚部抵消。右侧由 (5) 得到。具体地，若 \(k_t(x)=\langle H\sigma_0,P_t\sigma_x\rangle\)，则
\[
 b_k(t):=\langle e,e^{-tW(k)}e\rangle
     =\nu^{-1}\sum_x e^{ik\cdot x}k_t(x),\qquad b_0(t)=b(t).
\]
原热浴的吸引性给 \(k_t(x)=\mu[v_0\partial_0P_t\sigma_x]\ge0\)。固定 \(t\) 时图形构造给绝对可和性，故逐个 \(k\) 有 \(0\le b_k(t)\le b(t)\)。对时间作 Laplace 变换即得 (6)。对任一有限支撑的系数 \(a\)，将 (5) 与空间 Fourier 变换合用，并令 \(s\downarrow0\)，给
\[
 \operatorname{Var}\sum_i a_i\sigma_i
   =\nu\int_{\mathbb T^3}|\widehat a(k)|^2 r_k(0)\frac{d^3k}{(2\pi)^3}.
 \tag{7}
\]
这标识了静态自旋密度 \(g(k)=\nu r_k(0)\) 的一个几乎处处版本。空间动量 \(k\) 来自格点平移，频率 \(s\) 则属于同一原自旋热浴的时间响应。

对边长 \(L\) 的格盒取 \(a=L^{-3/2}\mathbf1_{[1,L]^3}\)。(7) 左侧至多 \(\chi_L\)。右侧的 Fejér 核乘积在 \(|k|_\infty\le1/L\) 有至少固定正常数的积分质量，且该处 \(\ell(k)\le3/L^2\)。故 (6) 给 \(\nu r_0(3/L^2)\le C\chi_L\)。取 \(L=\lceil\sqrt{3/s}\rceil\) 并用固定比例易感率比较，即
\[
 r_0(s)\le C\chi_{\lceil s^{-1/2}\rceil}\quad(0<s\le1),\qquad
 b(T)\le \frac{e}{T}\,r_0(1/T).
 \tag{8}
\]
第二式用 \(b\) 的单调性，证明 (1)。\(b\) 的谱概率 \(\kappa\) 还有 \(\kappa([0,s])\le2s\,r_0(s)\)。从而空间红外小量 \(\chi_R=o(R^2)\) 即已排除 \(\kappa\) 在零频的原子。[固定比例易感率比较](slow-force-response.md) · [二点红外小量及对数幂](coulomb-rate.md)

(6) 也控制响应在格点间走多远。令 \(\pi_s(x)=(\nu r_0(s))^{-1}\int_0^\infty e^{-st}k_t(x)\,dt\)，它是概率。沿第 \(\alpha\) 轴取 \(k\to0\)，由 (6) 和 Fatou 引理得到
\[
       \sum_x x_\alpha^2\pi_s(x)
       \le \frac{-2r_0'(s)}{r_0(s)}\le\frac{2}{s}.                     \tag{9}
\]
最后一步是 Stieltjes 表示。这个扩散距离界使用经过响应加权的指数时间平均。此前在固定时间的图形上界是 \(C(1+t)^2\)。[固定时间的距离估计 (6)](filtered-force.md)

固定时刻也有 \(\sum_x |x|^2 k_t(x)\le C\nu b(t)(1+t)\log(e/b(t))\)。令 \(k=i\theta e_\alpha\)。图形构造的阶乘尾允许在 Fourier 等式中作此延拓，纤维侧的跨格点部分也对 \(k\) 解析。此时 \(\Re W(i\theta e_\alpha)\ge-2(\cosh\theta-1)I\)，因为取厄米部分后只余相反方向算子和乘 \(\cosh\theta-1\)。半群范数界给 \(\nu^{-1}\sum_xe^{\theta x_\alpha}k_t(x)\le\exp[2t(\cosh\theta-1)]\)。对六个方向用 \(0\le\theta\le1\) 优化，条件于总质量 \(\nu b(t)\) 后的距离尾至多为 \(\min\{1,6b(t)^{-1}\exp[-c\min(r^2/(1+t),r)]\}\)。在 \(r=C(\sqrt{(1+t)L}+L)\) 处分开积分，其中 \(L=\log(6e/b(t))\)。由不更新事件 \(b(t)\ge e^{-t}\) 可吸收 \(L^2\) 项，得到所述固定时刻界。

## 正交局部力与自由项的扣除

在每个纤维取 \(Q=I-|e\rangle\langle e|\)，\(T(k)=QW(k)Q|_{Q\mathcal H_0}\)，以压缩的闭型定义。令
\[
 c_\beta=\nu^{-1}\mu[v_0\partial_0m_{e_1}],\quad a_0=1-6c_\beta,\quad
 f_k=QW(k)e=-\nu^{-1/2}\sum_{j\sim0}e^{ik\cdot j}
                                 (\partial_0m_j-c_\beta).
\]
这枚力只读出原点的二步邻域，扣除了真实单键响应的加权均值。由于 \(W(k)e\) 是一次磁化热浴漂移的梯度，式 (4) 直接给 \(\langle e,W(k)e\rangle=a_0+c_\beta\ell(k)\)。记 \(K_k(t)=\langle f_k,e^{-tT(k)}f_k\rangle\)，\(\widehat K_k(s)=\int_0^\infty e^{-st}K_k(t)\,dt\)。自伴非负性给 \(K_k(t)\ge0\)。消去正交分量得
\[
 r_k(s)^{-1}=s+a_0+c_\beta\ell(k)-\widehat K_k(s).                    \tag{10}
\]
等价的时间方程为 \(b_k'(t)=-(a_0+c_\beta\ell(k))b_k(t)+\int_0^tK_k(u)b_k(t-u)\,du,\ b_k(0)=1\)。这里 \(b_k\) 是完整热浴中的二点响应，\(K_k\) 使用消去线性方向后的传播 \(e^{-tT(k)}\)。记忆项在逆响应中的符号由 (10) 确定。[Mori 的投影记忆方法](https://doi.org/10.1143/PTP.33.423)

临界易感率发散与局域响应非负给 \(r_0(0)=\int b(t)\,dt=\infty\)。令 \(s\downarrow0\)，得到 \(\widehat K_0(0)=a_0\)。这也是严格正数。事实上，将原点二步邻域取全加，再将其中一个轴向二步邻居翻负，至少改变一项 \(\partial_0m_j=[\tanh(u+\beta_c)-\tanh(u-\beta_c)]/2\)，其余受影响项只会同向变化。有限能量使 \(f_0\ne0\)，故 \(K_0(0)>0\)。在非零时间频率和非零空间动量上分别作真自由项扣除，得到
\[
 \begin{aligned}
 \frac{1}{s r_0(s)}-1
   &=\int_0^\infty \frac{1-e^{-st}}{s}K_0(t)\,dt,\\
 \frac{\nu}{g(k)}-c_\beta\ell(k)
   &=\widehat K_0(0)-\widehat K_k(0)\qquad\text{a.e. }k .
 \end{aligned}                                                         \tag{11}
\]
第一式与 (8) 一起给 (2)。由本单元的空间动量红外界，第二式的右侧在几乎所有充分小的 \(k\ne0\) 上至少为 \(c|k|^2[\log(1/|k|)]^\varepsilon\)。固定有限的最近邻 Laplacian 系数 \(c_\beta\) 已完全计入。零动量下产生这一阶时间矩的局部力在零频的积分仍恰为 \(a_0\)。这里没有将欧氏格点镜面转移矩阵的谱当成热浴的时间谱。[空间动量界 (10)](coulomb-rate.md)

## 物理磁化本身的记忆

对题面的 \(\operatorname{Var}Y=1\) 紧支撑磁化设 \(d_R=\langle Y,HY\rangle=\nu\sum_i a_i^2\asymp_\varphi1/\chi_R\)。在自旋函数空间取 \(Q_Y=I-|Y\rangle\langle Y|\)，\(H_\perp=Q_Y H Q_Y|_{Q_Y L^2(\mu)}\)，\(F_R=HY-d_RY\)。此处 \(F_R=\sum_i a_i(\sigma_i-m_i)-d_RY\) 是原标量漂移扣除线性分量后的力。令 \(J_R(t)=\langle F_R,e^{-tH_\perp}F_R\rangle\)，\(U_R(s)=d_R^{-1}\langle HY,(s+H)^{-1}Y\rangle\)。由 (5)–(6)，\(U_R(s)\) 是各 \(r_k(s)\) 对归一化 \(|\widehat a(k)|^2\) 的平均，所以 \(U_R(s)\le r_0(s)\)。对 \(s+H\) 的上述二分块消元，结合 \(\langle Y,(s+H)^{-1}Y\rangle=(1-d_R U_R(s))/s\)，得
\[
  1-\frac{\widehat J_R(s)}{d_R}
          =\frac{sU_R(s)}{1-d_R U_R(s)},\qquad
  0\le\widehat J_R(s)\le\widehat J_R(0)\le d_R .                       \tag{11a}
\]
由 (8)，在自身磁化率对应的频率 \(s=d_R\) 上，右侧至多为 \(C d_R\chi_{\lceil d_R^{-1/2}\rceil}\)（当此量趋零时）。因此采用空间红外输入后，\(\widehat J_R(d_R)/d_R=1-O((\log(1/d_R))^{-\varepsilon})\)。原磁化二点函数的即时衰减率 \(d_R\) 在这个频率受到几乎全部抵消。实际时滞的损失也满足 \(1-\langle Y,P_{1/d_R}Y\rangle\le e\,d_RU_R(d_R)\)，由积分 \(\langle HY,P_tY\rangle\ge0\) 得到。

更精确地，以 \(\gamma_R\) 记 \(F_R\) 对 \(H_\perp\) 的自谱测度。当 \(\chi_R=o(R^2)\) 时，其逆频率加权有弱收敛
\[
           \frac{d\gamma_R(\lambda)}{d_R\,\lambda}
                        \ \Longrightarrow\ d\kappa(\lambda).             \tag{11b}
\]
由 (11a) 在 \(s\downarrow0\) 的界，每个 \(\gamma_R\) 在零点无原子，加权测度总质量至多一。在 \(s=d_R\) 用 (11a) 可知总质量趋一。对固定 \(s>0\)，\(U_R(s)\to r_0(s)\)，因为光滑体探针的归一化 Fourier 平方质量集中至零，且 \(W(k)-W(0)\) 是范数连续的有界扰动。也可直接用固定时间 \(q_R(t)/d_R\to b(t)\) 及有界收敛。由 (11a)，左侧测度对 \(\lambda/(\lambda+s)\) 的积分趋于 \(1-sr_0(s)\)，恰是 \(\kappa\) 的相应积分。总质量收敛与这些 Stieltjes 变换识别 (11b)。有限 \(R\) 正交力的谱与原无限体积冲激谱之间的关系由原热浴方程给出。[固定时间的紧支撑读数 (7)](filtered-force.md)

## 同一枚力与原四点量的混合配对

取题面的 \(a_i=\varphi(i/R)/\sqrt{V_R}\)、\(Y=\sum_i a_i\sigma_i\)、\(D_R=3-\mu Y^4\) 和 \(h_3(y)=y^3-3y\)。在格点直和上记 \(P\) 为每个 \(\mathcal H_i\) 内取 \(w_i/\nu\) 平均的投影，\(Q=I-P\)，\(T=QWQ|_{Q\mathcal H_1}\)。对 \(s>0\) 令 \(u_s=P(s+W)^{-1}dY\)，视为确定格点系数。直接分块求解与 (5) 给
\[
 \begin{aligned}
  Q(s+W)^{-1}dY&=-(s+T)^{-1}QWu_s,\\
  0\le \nu u_{s,i}
    &=\int_0^\infty e^{-st}\sum_j a_j k_t(j-i)\,dt
       \uparrow (Ga)_i\quad(s\downarrow0).
 \end{aligned}                                                          \tag{12}
\]
第二式上界来自热浴的正响应，极限用固定两点的遍历性。令 \(B_i=Y-a_i\sigma_i\)，\(p_i=(Pdh_3(Y))_i\)。于是 \(d_i h_3(Y)=a_i(3B_i^2+a_i^2-3)\)，且
\[
 \begin{aligned}
 (QWu_s)_i&=-\sum_{j\sim i}u_{s,j}(\partial_i m_j-c_\beta),\\
 (Qdh_3(Y))_i&=3a_i\big(B_i^2-\mu(v_iB_i^2)/\nu\big),\\
 D_R&=\lim_{s\downarrow0}
 \left[\langle QWu_s,(s+T)^{-1}Qdh_3(Y)\rangle
                          -\nu\sum_i u_{s,i}p_i\right].
 \end{aligned}                                                         \tag{13}
\]
最后一式由 \(\lim_{s\downarrow0}\langle (s+W)^{-1}dY,dh_3(Y)\rangle=\mu[Yh_3(Y)]=-D_R\) 得到。正质量写法允许 \((Ga)_i\) 在整个格点上没有平方可和性。

确定分量的大小可先于 \(s\downarrow0\) 控制。有
\[
   \sup_{s>0}\left|\nu\sum_i u_{s,i}p_i\right|
                  \le C_\varphi\left(\sqrt{\chi_R/R^3}+\|a\|_\infty\right).
                                                                         \tag{14}
\]
事实上，令 \(w_i'=\nu a_i u_{s,i}\)。由 (12)，\(0\le w_i'\le a_i(Ga)_i\)，\(\sum w_i'\le\mu Y^2=1\)。在探针支撑内 \((Ga)_i\le\|a\|_\infty\chi_{CR}\)，而 \(V_R\asymp_\varphi R^3\chi_R\)，所以 \(\max_i w_i'\le C_\varphi R^{-3}\)。在 \(p_i\) 的公式中以 \(Y^2\) 代替 \(B_i^2\)，总误差为 \(O_\varphi(\|a\|_\infty+\|a\|_\infty^2)\)，因为 \(|B_i^2-Y^2|\le 2a_i|Y|+a_i^2\)。剩余的非常数项是 \(3\nu^{-1}\mu[(Y^2-1)\sum_i w_i'(v_i-\nu)]\)。局部有界振荡的关联不等式将 \(\operatorname{Var}(\sum_i w_i'v_i)\) 上界为 \(C_\varphi R^{-3}\chi_{CR+2}\)，因为每个 \(v_i\) 只读邻居。再用 \(\mu[(Y^2-1)^2]\le2\) 即得 (14)。[局部平均的关联界](filtered-force.md) · [体探针方差与易感率](slow-force-response.md)

在原生电流选出的无界尺度上，\(\chi_R\ge cR^{3/2}\)，\(D_R\ge c\chi_R/(R^2\log(2+R))\)。故 (14) 与 \(D_R\) 的比至多为 \(C R^{-1/4}\log(2+R)\)。在这些尺度上，(13) 第一项的零质量极限严格为正，等于 \(D_R[1+O(R^{-1/4}\log(2+R))]\)。这个有符号的数仍使用原生电流已支付的静态下界。[原生尺度及紧支撑探针的传递 (1)–(2)](slow-force-response.md)

## 普通实磁场中的正交力自相关

在原格点上施加磁场 \(ha_i\)，相应量加下标 \(h\)。令 \(v(h)=\operatorname{Var}_{\mu_h}Y\)，\(\tau(h)=\langle Y,H_hY\rangle=\sum_i a_i^2\mu_h(v_i^h)\)。在带场的一形式空间中取单位向量 \(E_h=dY/\sqrt{\tau(h)}\)，投影 \(Q_h=I-|E_h\rangle\langle E_h|\)。记
\[
 A(h)=\frac{\|H_hY\|_2^2}{\tau(h)},\qquad
 J(h)=\int_0^\infty
 \langle Q_hW_hE_h,e^{-t(Q_hW_hQ_h)}Q_hW_hE_h\rangle\,dt ,
\]
其中压缩半群作用在 \(Q_h\) 的像上。(3)–(5) 对这一紧支撑外场仍成立，带场态尾平凡。对带场算子消元给出
\[
   \frac{A(h)-J(h)}{\tau(h)}=\frac1{v(h)},\qquad
   \left.\frac{d^2}{dh^2}\frac{A(h)-J(h)}{\tau(h)}\right|_{h=0}=D_R.    \tag{15}
\]
第一式用 \(\lim_{s\downarrow0}\langle E_h,(s+W_h)^{-1}E_h\rangle=v(h)/\tau(h)\)。第二式在已合并的表达式上求导，来自 \(v(0)=1,\ v'(0)=0,\ v''(0)=-D_R\)。每个 \(J(h)\) 自身非负且至多 \(A(h)\)。后者一致有界，因为 \(\langle H_h\sigma_i,H_h\sigma_j\rangle\) 在不同非邻点处为零，\(\tau(h)\) 则与 \(\sum a_i^2\) 同阶（对有界 \(h\)）。

固定 \(0<|h|\le1/2\)，设 \(e_R=\sqrt{\chi_R/R^3}+\|a\|_\infty\)。在 (14) 证明中把权改为 \(a_i^2/\sum_j a_j^2\)，再用 \(\|e^{hY}/\mu(e^{hY})\|_2\le e^{h^2}\) 与逐构型界 \(|v_i^h-v_i|\le2|h|a_i\)，得到 \(\tau(h)/\tau(0)=1+O_h(e_R)\)。正源 Lee–Yang 乘积给 \(1-v(h)\asymp_h D_R\)，且 \(v(h)\ge1-h^2\)。因此在上段的原生尺度上，对两个真实带场实验有
\[
 c_hD_R\ \le\
   \frac{[A(h)-A(0)]-[J(h)-J(0)]}{\tau(0)}
       \ \le\ C_hD_R .                                                   \tag{16}
\]
这里的 \(A(h)\) 可由瞬时局部漂移测量，\(J(h)\) 积分的是该场下的正交力自相关。两者的差随物理磁场的变化保留了四点量的符号和实际量级。式 (15) 对每个固定 \(R\) 精确成立，(16) 的两边使用 \(e_R=o(D_R)\) 的记录。[原实磁场的方差公式 (1)–(2)](magnetic-tail.md)

取 \(N\) 个独立的同样热浴，把每个磁探针改为 \(N^{-1/2}\sum_{l=1}^N Y^{(l)}\)，就可校准两个结论的关系。这保留 \(b_k(t)\) 与 \(-b_k'(0)\)，故由 (10) 还逐个 \(k,t\) 保留整个记忆自相关 \(K_k(t)\)。相同的四阶累积量则除以 \(N\)。在原单副本中，若能在无界尺度上将 (13) 的局部磁响应力与中心平方的混合配对下界为固定正数，(14) 即给题面的非高斯子列。记忆自相关已取得 (2) 与 (11) 的下界，这个混合配对的尺度一致下界仍待证明。[同一扩散环境中的四阶运输补偿](transport-quartic.md) · [题面和场紧性接口](../input/problem.md)

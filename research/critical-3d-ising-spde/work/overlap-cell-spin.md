# 共同盒壁的中心磁化与分离格点的重叠资料

2026-11-30，作者推导。在三维临界最近邻自由态中，给定立方盒外的真实自旋，记盒中心的条件磁化为 \(m\)。其二阶矩由一只**确定性弱正壁场**中的同盒中心磁化上盖。各外叶的有效磁场由原二点 \(G(0,y)\) 计算。在多只互不相邻的盒子中，中心条件磁化的所有互异格点矩都保留原模型的值。对预定中心和随机中心可分别取得有符号源的指数估计。当每盒独立随机抽取一枚实际格点且公开位置时，还能给整个硬重叠阵列与独立公平签的总变差作估计。位置在全部四份热副本之间共用。

## 闭合盒壁的两次访问

给定 \(Q=[-\ell,\ell]^3\cap\mathbb Z^3\) 外的自旋，令 \(m=\mu(\sigma_0\mid\sigma_{Q^{\rm c}})\)，\(v_\ell=E m^2\)，\(\theta_\ell=\mu_Q^+(\sigma_0)\)。外顶点边界记为 \(\partial Q\)，每个 \(y\in\partial Q\) 有唯一内邻点 \(u(y)\)。令 \(a=\tanh\beta_c\)，\(\pi_\ell\) 为无限自由 FK 根簇接触 \(\partial Q\) 的概率。若 \(M_Q(h)=\mu_{Q,h}^{\rm f}(\sigma_0)\)，则
\[
 G(2(\ell+1)e_1)\le v_\ell
 \le \min\left\{\theta_\ell\pi_\ell,\ M_Q(h^*)\right\},\qquad
 h^*_u=\sum_{y:\,u(y)=u}\operatorname{arctanh}(aG(0,y)).              \tag{1}
\]
下界是只给一张外平面的已有预测，条件投影的平方范数随资料增加。恒有 \(\pi_\ell\le\theta_\ell\)。另有可直接由有限自由二点计算的界
\[
 v_\ell\le a\sum_{y\in\partial Q}
                      G(0,y)\,G_Q^{\rm f}(0,u(y)).                     \tag{2}
\]
若 \(a\sum_yG_Q^{\rm f}(0,u(y))\le C\) 沿所用尺度成立，(2) 与 MMS 点态比较即给 \(v_\ell\le C G(\ell e_1)\)。即使自由表面通量增长，(1) 仍可直接测量该强度下的非线性中央磁化。这里没有假设临界立方的自由表面通量一致有界。[单格面镜像的下界](reflected-vertex.md)

为证上界，在同一份实际自旋上抽 Edwards–Sokal 图 \(\omega\)。给定全图及根簇 \(C(0)\) 以外的全部簇色，只翻转根簇的公平颜色。记 \(I_y={\bf1}_{y\in C(0)}\)。恒等式 \(v_\ell=E[\sigma_0m]\) 将所需量写成两种边界预测之差的一半。它们在内部产生的场为 \(g\pm h(I)\)，其中 \(g\) 来自其余共同边界，\(h(I)_u=\beta_c\sum_{y:\,u(y)=u}I_y\)。Ding–Song–Sun 对任意实 \(g\)、非负 \(h\) 的比较给
\[
                 v_\ell\le E_\omega M_Q(h(I)).                          \tag{3}
\]
根簇没有接壁时贡献为零，其余至多为 \(\theta_\ell\)。这给 (1) 的第一项。由 GHS，正场下每枚正增量的磁化收益在增加其它非负场时递减；把正叶子的作用逐一求和，单叶在自由盒中的作用恰为 \(aG_Q^{\rm f}(0,u(y))\)。以 \(EI_y=G(0,y)\) 求平均就得 (2)。[任意实背景与相对非负场，定理 1.1](https://arxiv.org/pdf/2107.09243)

为保留 (3) 中的非线性，先将 \(I_y\) 逐个换为同边际独立偏币。给定其它坐标的函数写作 \(f_0+I_y\Delta_y f\)，其中 \(\Delta_y f\) 随其它坐标递减。这由 GHS 对各正增量积分得到，即使多个叶子共用内邻点也成立。全部原 \(I_y\) 是同一张 FK 图的递增函数，故正关联，\(E[I_y\Delta_y f]\le EI_y\,E\Delta_y f\)。已经独立化的坐标先固定，可继续处理余者，因此全部替换后 (3) 右边只会增大。最后在非负背景 \(k\) 中单独积分命中率 \(p\) 的一片叶子。记 \(w=\mu_{Q,k}^{\rm f}\sigma_u\ge0\)、\(c={\rm Cov}_{Q,k}^{\rm f}(\sigma_0,\sigma_u)\ge0\)。偏币增加的平均磁化为 \(pa c/(1+aw)\)，至多为 \(pa c/(1+pa w)\)，后者恰是确定场 \(\operatorname{arctanh}(pa)\) 的增量。逐叶替换证成 (1)。式 (1)–(3) 使用完整的真实闭壁，其外部场没有独立化假设。

## 预定格点的有符号磁源

取互不相邻的盒 \(Q_j\)，\(\mathcal F\) 为其并集以外的真实自旋。每盒预定一枚深部点 \(x_j\)，置 \(m_j=E(\sigma_{x_j}\mid\mathcal F)\)，所有内点距盒壁至少 \(b\)，故 \(|m_j|\le\theta=\theta_{b-O(1)}\)。给定 \(\mathcal F\) 后各盒独立，因此对每个指标集合 \(D\) 有 \(E\prod_{j\in D}m_j=\mu\prod_{j\in D}\sigma_{x_j}\)。特别地，条件均值向量的协方差在异点完全等于 \(G(x_i,x_j)\)，对角为相应预测平方。记 \(K=\beta_c^{-1}(-\Delta_{\rm lat})^{-1}\)，\(K_S\) 为该点集上的限制。对任意实 \(z_j\)，
\[
 \log E e^{\sum_j z_jm_j}
  \le \tfrac12 z^{\mathsf T}K_S z-\sum_j d_\theta(z_j),\quad
 d_\theta(z)=\log(\cosh|z|+\theta\sinh|z|)-\theta |z| .                \tag{4}
\]
事实上给定盒外时，原中心自旋的矩母函数等于 \(\prod_j(\cosh z_j+m_j\sinh z_j)\)。对单个格点，\(\log(\cosh z+m\sinh z)-mz\) 关于 \(m\) 凹，故其在 \([-\theta,\theta]\) 的最小值为 \(d_\theta(z)\)；两端的比较用 \(\operatorname{arctanh}(\theta\tanh u)\le\theta u\ (u\ge0)\)。再用原全格模型对有符号源的 Fröhlich–Simon–Spencer 指数支配，即得 (4)。当 \(\|z\|_\infty\le\epsilon\le1\)，由泰勒公式可在 \(K_S\) 中扣除 \([1-\theta^2-C(\theta\epsilon+\epsilon^2)]I\)。这是预定、数量任意、允许各系数相消的阵列估计。三维简单立方有 \(K(0)=1.516386\ldots/(6\beta_c)<1.25\)，最后的粗界用高温无折返路径界 \(\beta_c\ge\operatorname{arctanh}(1/5)\)。小幅源及大盒时，所得自对角至多 \(0.25+o(1)\)。FSS 核与单位之间的固定差仍在。[原格有符号指数支配，式 (2)](overlap-likelihood-truncation.md) · [简单立方 Watson 积分](https://arxiv.org/abs/1004.1435)

若只需要绝对交叉项，同一预定阵列有所有源大小上的另一界
\[
 \log E e^{\sum_j z_jm_j}
   \le \tfrac12\theta^2\sum_j z_j^2+
                       \sum_{i<j}|z_i z_j|G(x_i,x_j).                 \tag{5}
\]
在 \([-\theta,\theta]\) 上用指数函数两端点的弦上盖，产生每点因子 \(\cosh(\theta z_j)[1+m_j\tanh(\theta z_j)/\theta]\)。其乘积非负，展开后的互异坐标矩精确等于原自旋矩。对它们用 Wick 上盖，指标集合上的配对互不重复，因此正边的独立指数生成函数 \(\exp[\sum_{i<j}|z_i z_j|G(x_i,x_j)]\) 足够。(4) 和 (5) 分别保留了完整源符号与趋零的自对角。

## 每盒独立抽一枚实际坐标

令 \(U_j\) 在 \(Q_j\) 内的深部点集 \(S_j\) 上独立抽取，概率为 \(p_{jx}\)。假设 \(p_{jx}\le C/\ell^3\)，支撑在直径 \(C\ell\)、与其它盒的候选点相距至少 \(c\ell\) 的中心区。令 \(m_x=E[\sigma_x\mid\mathcal F]\)，\(z_j(x)\) 为可预定在各位置的任意有符号数，\(d_x=p_{jx}z_j(x)\) 于 \(S_j\)。则
\[
 \log E_{U,\mu}\exp\left(\sum_j z_j(U_j)m_{U_j}\right)
  \le\tfrac12 d^{\mathsf T}K d+
                      \tfrac12\theta^2\sum_j\sup_{x\in S_j}|z_j(x)|^2.
                                                                            \tag{6}
\]
在给定外部之后独立抽位置。Hoeffding 支付每盒的取位偏差，剩下的确定线性和为 \(\sum_x d_x m_x=E[\sum_x d_x\sigma_x\mid\mathcal F]\)，用 Jensen 和 FSS 完成。若 \(z_j(x)\equiv z_j\)，(6) 的有符号协方差上盖为 \(\overline K+\theta^2 I\)，其中 \(\overline K_{jk}=\sum_{x,y}p_{jx}p_{ky}K(x-y)\)，自对角至多 \(C/\ell+\theta^2\to0\)。源也可来自与本层和位置均独立的另一份完整物理构型，先固定该构型即可。(6) 在真实位置律中取平均；单独给定全部位置后的任意位置自适应测试还须另作控制。

## 保留全部位置与全部硬签

取两份独立原自旋，共用位置 \(U=(U_j)_{j\le M}\)，报告 \((U_j,\sigma_{U_j}\tau_{U_j})_{j\le M}\)。记 \(P\) 为该联合律，\(P_0\) 为同一位置律与 \(M\) 枚独立公平签的乘积。对 \(x\in S_i,y\in S_j\) 定义
\[
 C_{xy}=E[m_xm_y],\qquad
 W=\sum_{i,j}\sum_{x\in S_i,y\in S_j}
                        p_{ix}p_{jy}K(x-y)^2 C_{xy}^2 .
\]
则
\[
                         d_{\rm TV}(P,P_0)\le C\min(1,\sqrt W).         \tag{7}
\]
这里允许接收器同时使用实际位置及全部硬签，不要求测试的系数在看到位置前确定。

对两份原样本先给各自共同盒外，写 \(q_x=m_x^1m_x^2\)。给定盒外及位置后，各硬签是相互独立的偏币，均值是 \(q_{U_i}\)。因此相对公平底律的密度是 \(L(U,e)=E_q\prod_i(1+e_i q_{U_i})\)。置 \(D_{xx}=p_{ix}q_x\)、\(T=K^{1/2}DK^{1/2}\)，其中 \(K\) 限于所有候选点。则 \(E_q{\rm tr}(T^2)=W\)。把先验限制在 \(\mathcal E=\{{\rm tr}(T^2)\le1/4\}\)，所得未归一密度记为 \(L_{\mathcal E}\)。平方积分中先对公平签求和，因各位置共用得到 \(\prod_i(1+q_{U_i}q'_{U_i})\)。各项非负，故可去掉第二份的截断。此时可以先精确积分独立位置，得到的乘积为 \(\prod_i(1+\sum_{x\in S_i}p_{ix}q_xq'_x)\)，其上界为 \(\exp[\sum_xD_{xx}q'_x]\)。这一步没有为反复抽取同一格盒添加误差。

固定第一对物理样本，第二对的 \(q'_x\) 是真正的 \(\sigma'_x\tau'_x\) 给定两份共同盒外的条件期望。对整个指数用 Jensen，再在两份独立热层上依次作有符号 FSS 高斯支配，得 \(\det(I-T^2)^{-1/2}\)。截断内它至多为 \(1+C\,{\rm tr}(T^2)\)，而被删去先验概率至多为 \(4W\)。故 \(E_{P_0}L_{\mathcal E}^2\le1+CW\)、\(E_{P_0}L_{\mathcal E}\ge1-4W\)，证出 (7)。比较显示位置保留在整个实验中；四份物理样本没有各自另抽一个位置。[典型先验截断与两次有符号高斯支配，式 (2)–(4)](overlap-likelihood-truncation.md)

异盒的 \(C_{xy}\) 就是 \(G(x-y)\)。同盒时，条件 FKG 使 \(C_{xy}=G(x-y)-E\,{\rm Cov}_{Q_i,\eta}(\sigma_x,\sigma_y)\le G(x-y)\)；两枚条件均值都是外壁自旋的递增函数，故 \(C_{xy}\ge0\)。若候选点深度至少 \(c\ell\)，Cauchy–Schwarz 及条件投影单调性另给 \(C_{xy}\le v_{\lfloor c'\ell\rfloor}=v\)，\(c'>0\) 取得稍小。设该批分离候选点有通常三维壳计数；在所用记录上写 \(G(z)\le Ch(R/(1+|z|_\infty))^p\)、\(g_\ell=h(R/\ell)^p\)，其中 \(p>1/2\)。则 (7) 中
\[
 W\le CM\left\{\frac{g_\ell^2}{\ell^2}
             +\min\!\left(\frac{v^2}{\ell^2},\frac{v}{\ell^3}\right)\right\}.
                                                                            \tag{8}
\]
异盒以 \(K(z)\le C/(1+|z|)\) 求二进壳和，每行首壳为 \(C g_\ell^2/\ell^2\)，以后按 \(2^{1-2p}\) 衰减。同盒以 \(C_{xy}\le\min(v,G(x-y))\)，再用三维临界真实二点红外上界 \(G(z)\le C/(1+|z|)\)。每格两候选点的平均至多为 \(C\ell^{-3}\sum_{r\le C\ell}\min(v^2,(1+r)^{-2})\)，给出第二项。式 (1) 或 (2) 的纯有限盒量可以直接代入这个位置公开的检验。

例如，若全尺度 \(G(x)=|x|^{-p_0+o(1)}\)，且闭壁平方 \(v_b\le b^{-p_0+o(1)}\)，在 \(M\asymp (R/\ell)^3\) 下取 \(\ell=R^\alpha,\ \alpha>3/(5+2p_0)\) 即使完整资料趋于公平底。两项幂输入分别用于 (8) 的异盒、同盒，后者也可由 \(\theta_b\pi_b\) 或弱壁响应验证。在 \(p_*=3/2\) 的端点分支，项目已有的全尺度二点和加边磁化指数使这项推论在 \(\alpha>3/8\) 成立；这些纯端点输入尚待独立复核。在一般严格分支，(1)–(2) 尚未从二点包络单独推出 \(v_b\le C G(cb)\)，预定所有代表位置时也没有证明 (6) 那样趋零的完整有符号自对角。这两处条件与已有的单面镜像、硬签配对下界各有明确的测量差别。[严格记录的实际多套位置、配对下界与 Binder 转移](overlap-separated-noise.md) · [端点的两项纯输入，式 (13)](cavity-scale.md)

在上述两项幂条件及 \(1<p_0<3/2\) 的严格记录上，写 \(A(d)=d\log(e/d)\)、\(d=D_R\)。对每个固定接收器数 \(k\)，在每只格盒选 \(k\) 枚相隔 \(c_k\ell\) 的独立均匀位置，仍可在每个位置候选区外留出同阶的重采样盒。式 (8) 同时给这 \(k\) 套报告的联合趋白，常数可随固定 \(k\) 改变。已有同一平方标记的转移说明 \(A(d)=o(J/\ell^3)\) 会迫使每套报告各自保留同一个正量，固定取足够多套便与联合趋白矛盾。取 \(\alpha\downarrow3/(5+2p_0)\)，在这些记录上得
\[
 \liminf_{R\to\infty}\frac{\log A(D_R)}{\log R}
             \ge 3-2p_0-\frac9{5+2p_0}.                                \tag{9}
\]
例如代入 \(p_0=1.036\) 的条件幂标尺，右端约为 \(-0.3446\)，已有单面熵与谱截断的对应界约为 \(-0.3578\)。这里的数字只比较两种条件指数，原模型的闭壁平方能否达到所用幂率仍待证明。[同一标记的多接收器论证，式 (5)](overlap-separated-noise.md)

## 有限时间的真实重采样

从同一份原平衡构型分出两条支路，固定共同盒外，给各盒内部各自运行单位点率的连续时间热浴，两条支路的更新独立。记
\[
 C_{xy}(u)=E[\sigma_x^1(u)\sigma_y^2(u)],\qquad
 C_{xy}(0)=G(x-y),\qquad C_{xy}(u)\downarrow C_{xy}.                  \tag{10}
\]
异盒的 \(x,y\) 在每个时刻就有 \(C_{xy}(u)=G(x-y)\)。对同盒取其真实外壁 \(\eta\)，写条件平衡热浴半群为 \(P_u^\eta\)。两个末时读数的平均就是条件内积 \(\langle P_u^\eta\sigma_x,P_u^\eta\sigma_y\rangle_\eta\) 再平均外壁。它的时间导数为 \(-2\mathcal E_\eta(P_u^\eta\sigma_x,P_u^\eta\sigma_y)\)。有序耦合使两个半群函数都递增，热浴 Dirichlet 配对是逐站条件协方差的和，每项在单个二元变量上非负。有限盒遍历给 (10) 的极限。异盒情形用同一外壁下两盒初态及更新均独立即可。

对同一外壁 \(\eta\)，用共同更新从全正、全负内态启动，记 \(p_{x,\eta}(u)\) 为两者在 \(x\) 尚不同的概率。则
\[
 0\le C_{xy}(u)-C_{xy}
       \le E_\eta[p_{x,\eta}(u)p_{y,\eta}(u)]                          \tag{11}
\]
对同盒内的 \(x,y\) 成立。因为 \(P_u^\eta\sigma_x\) 在所有内态的极差正是 \(2p_{x,\eta}(u)\)，其条件方差至多 \(p_{x,\eta}(u)^2\)，对另一点用 Cauchy–Schwarz。右边可在同一真实外壁上用两组独立的有序耦合测量。于是单中心的 \(C_{00}(u)\) 与 (11) 给 \(v_\ell\) 的两侧夹持；以 \(C_{xy}(u)^2\) 替代 (7) 中的 \(C_{xy}^2\)，在任何预定有限物理时间就得到完整资料的上侧检验。该时间估计不预设临界热浴的混合指数。

也可完全放开外壁，改测原无限自由态的单点平衡时间自相关 \(A_0(s)=\langle\sigma_0,P_s\sigma_0\rangle\)。由于 \(m\) 只依赖距中心 \(\ell+1\) 的物理边界，已证的真实热浴分离支撑估计可直接用于 \(F=m,\ G=\sigma_0\)。由 \(\|m\|_1\le\|m\|_2=\sqrt{v_\ell}\) 和 \(\|P_u\sigma_0\|_2^2=A_0(2u)\)，得到
\[
 \sqrt{v_\ell}\le \sqrt{A_0(2u)}
          + C e^{-c\ell}+C\exp[-c\ell^2/(1+u)].                        \tag{12}
\]
确实 \(\langle m,\sigma_0\rangle=v_\ell\)，先置换为 \(\langle m,P_u\sigma_0\rangle\)，再用 Cauchy–Schwarz 并除以 \(\sqrt{v_\ell}\)。取 \(u=c_L\ell^2/\log(2+\ell)\) 可使后两项为 \(O(\ell^{-L})\)，常数 \(c_L>0\) 固定取得足够小。因此若原单点时钟上实测量满足 \(A_0(s)\le s^{-\zeta+o(1)}\)，便有 \(v_\ell\le\ell^{-2\zeta+o(1)}\)。在幂标尺的 (8) 中，分离硬资料阈值相应成为 \(\alpha>3/[5+2\min(p_0,2\zeta)]\)。例如 \(p_0=1.036\) 时，\(\zeta>0.49994\) 已使所得 Binder 幂界严格改善该标尺上的单面熵界。这里没有由慢谱隙下界推断单点自相关的衰减上界。[真正逐点热浴的分离支撑估计，式 (1)](low-frequency-response.md)

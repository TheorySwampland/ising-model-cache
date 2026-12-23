# 独立高斯外场中的热浴回返面积

2026-11-30，作者推导。假设在 \(p_*<3/2\) 的严格记录上，原单层的 \(d=D_R\to0\)。给原自旋施加与构型无关的独立高斯场 \(h_i=\sqrt{tw_i}\,g_i\)，其中 \(t>0\) 任意固定。在这一假设下，逐点热浴的自响应面积合计起来，与高斯 Kalman 热协方差给出的迹有正的平均差。只要被测窗保有正比例磁化权重，当固定的 \(t\) 很大时，这个差仍至少是一个正常数。该面积还随外场样本随机变化。把两条响应腿从同点分到一个宽度 \(o(d^{-1/4})\) 的格盒里，仍可测出同一信号。下文区分它与原正磁化的方差检验。

## 白噪声下的回返面积和纵向读数

写 \(F=Ga,\ w_i=a_i/F_i,\ X_i=\sqrt{w_i}\sigma_i,\ Y=p\cdot X,\ p_i=\sqrt{a_iF_i},\ K=\mu(XX^{\mathsf T})\)。有 \(Kp=p,\ \|p\|=1,\ \|K\|=1,\ \operatorname{Tr}K^2\le C\)。令 \(D\) 为确定宏观窗口的坐标投影，\(\pi(D)=\|Dp\|^2\) 有固定正下界。零场先取题定无限自由态，涉及动力时每个有限 \(R\) 可先耗尽自由盒。记
\[
   m=\mu_h X,\quad H_g=\operatorname{Cov}_{\mu_h} X,\quad
   C_t=K(I+tK)^{-1},\quad Z=p\cdot g .
\]
现有未植入外场定理给 \(m-\sqrt t C_tg\to0\) 于每个固定阶的欧氏范数矩，\(H_g-C_t\to0\) 于 Hilbert–Schmidt 范数矩。[真实白噪声外场的比较 (3)](observation-heat.md)

对给定 \(g\) 运行原零场耦合、普通场 \(h\) 的每点率一热浴，记其正生成元为 \(A_h\)。用 \(\bar\sigma_i=\sigma_i-\mu_h\sigma_i\)，则区域内全部带权的单点返回响应面积为
\[
 \sum_{i\in D}w_i\int_0^\infty
         \langle\bar\sigma_i,A_he^{-sA_h}\bar\sigma_i\rangle_{\mu_h}\,ds
          =\operatorname{Tr}(D H_g).
 \tag{1}
\]
每个被积项非负，这是同一自旋在该场的平稳谱。等式先在有限盒用遍历性证明；对每个 \(R\) 的有限支撑实场也可在原态用尾平凡性。硬自旋给出逐环境等式
\[
 \mathcal A_D(g):=\operatorname{Tr}D(K-H_g)=\|Dm\|^2 .
\]
于是对于每个固定 \(t\)，有
\[
 \begin{aligned}
 \mathbb E_g\operatorname{Tr}D(H_g-C_t)
 &=t^2\operatorname{Tr}[D K^3(I+tK)^{-2}]+o(1)
       \ \ge\ \pi(D)\frac{t^2}{(1+t)^2}+o(1),\\
 \mathbb E_g[\mathcal A_D\mid Z]-\mathbb E_g\mathcal A_D
 &=\frac{t\,\pi(D)}{(1+t)^2}(Z^2-1)+o_{L^2}(1).                     \tag{2}
 \end{aligned}
\]
事实上 \(\mathcal A_D=t\,g^{\mathsf T}C_tDC_tg+o_{L^2}(1)\)，而 \(K-C_t=tK^2(I+tK)^{-1}\)。计算白噪声二次型均值即得第一行；正算子 \(K^3(I+tK)^{-2}\) 在 \(p\) 上的特征值是 \((1+t)^{-2}\)。再写 \(g=Zp+g_\perp\)，其中 \(g_\perp\) 与 \(Z\) 独立，利用 \(C_tp=p/(1+t)\) 即得第二行。特别，\(\operatorname{Var}_g\mathcal A_D\ge 2t^2\pi(D)^2/(1+t)^4+o(1)\)。所以对大而固定的 \(t\)，样本波动的标准差至少为 \(c_D/t\)。所用极限次序是先固定 \(t\) 再取原尺度。

这一面积还给确切的四点检验。沿普通偏向 \(vY\) 对 \(\operatorname{Tr}D H_g\) 求两次导数，再在白噪声纵向 \(Z\) 作两次 Gaussian 分部积分，得到
\[
  -\mathbb E_g\!\sum_{i\in D}w_i
        \kappa_{\mu_h}(\sigma_i,\sigma_i,Y,Y)
     =t^{-1}\mathbb E_g[(Z^2-1)\mathcal A_D(g)]
     =\frac{2\pi(D)}{(1+t)^2}+o(1).                                   \tag{3}
\]
普通偏向等于把 \(Z\) 移动 \(v/\sqrt t\)，故系数为 \(t^{-1}\)。重复根在实际单层保留。式 (2)–(3) 都允许 \(\operatorname{Var}_{\mu_h}Y=p^{\mathsf T}H_gp\to1/(1+t)\)：迹读数使用随尺度增多的返回位置，窗口投影 \(D\) 的 Hilbert–Schmidt 范数随格点数的平方根增长。

## 已发生实际单点刷新的部分

给定 \(h\)，连续时间热浴的瞬时返回响应为
\[
       D_h=\sum_{i\in D}w_i\,\mu_h
         [\operatorname{sech}^2(\beta_c\!\sum_{j\sim i}\sigma_j+h_i)] .
\]
沿上述高斯化记录有 \(D_h-D_0\to0\) 于独立 \(g\) 的概率。更一般，对任一固定整数 \(k\ge1\)，有
\[
 \sum_{i\in D}w_i
 \left\{\langle \sigma_i,A_h^k\sigma_i\rangle_{\mu_h}
                   -\langle \sigma_i,A_0^k\sigma_i\rangle_\mu\right\}
                 \ \longrightarrow\ 0                                 \tag{4}
\]
于同一概率。式 (4) 使用连续时间生成元在零时刻的真实返回谱矩。还可在真实棋盘热浴上读一个非零时间区间。给出场 \(h\)，令 \(P_{\rm e},P_{\rm o}\) 分别在给定另一色后独立刷新所有偶、奇点，取可逆的 \(K_h^{\rm cb}=P_{\rm e}P_{\rm o}P_{\rm e}\)。对每个固定的完整步数 \(n\)，令
\[
    B_n(h)=\sum_{i\in D}w_i\langle\bar\sigma_i,(K_h^{\rm cb})^n
                                           \bar\sigma_i\rangle_{\mu_h}.
\]
则
\[
          B_n(0)-B_n(h)=\mathcal A_D(g)+o_{\mathbb P}(1).             \tag{5}
\]
这是步数 \(n\) 以后的返回响应面积：\(K_h^{\rm cb}\) 为正自伴压缩，在有限盒对后续各步的 \((I-K_h^{\rm cb})(K_h^{\rm cb})^j\) 求和即可。可选择充分慢的确定 \(n_R\to\infty\) 继续保留 (5) 的概率误差。这里的 \(n\) 是棋盘局域条件刷新次数。

证明。先用植入观测辅助计算，取 \(X^*\) 来自原零场态，\(y=\sqrt t X^*+g\)；该观测的 \(h_i=\sqrt{tw_i}\,y_i\)，给定 \(y\) 后的自旋精确服从 \(\mu_h\)。反过来给定这份自旋，场坐标独立，有均值 \(t w_i\sigma_i\) 和方差 \(tw_i\)。对任一固定半径、固定阶数的有界函数 \(f_i^h(\sigma)\)，设它仅用此邻域的自旋和场、场的一阶和二阶偏导有统一界，且 \(f_i^0\) 为零场局域偶观测的有限种平移。对有限域 Taylor 后有
\[
 \sum_{i\in D} w_i\big[f_i^h(\sigma)-f_i^0(\sigma)\big]
                               \longrightarrow0\quad\text{于植入联合 }L^2.
\]
的确，给定自旋时每项条件均值为 \(O_t(1/\chi_R)\)，故有权总和的绝对均值为 \(O_t(R^3/\chi_R^2)=O_t(1/J_R)\)。条件方差中只有固定距离内的场邻域相交，各协方差至多 \(C_t/\chi_R\)，给出 \(O_t(1/(\chi_R J_R))\)。这些估计允许度数和局域常数依赖已固定的步数。

在原零场态中，\(\sum_iw_i\mathbf1_D(i)(f_i^0-\mu f_i^0)\to0\) 于 \(L^2\)。将每个局部偶函数展开为固定个数的偶自旋单项式，对相距超过各自固定支撑的两者，已有局部比较把协方差绝对值上盖于邻近原格键的能量协方差乘固定常数。相邻支撑只花 \(C/J_R\)。其余项用 \(w_i\le C/\chi_R\)、键协方差非负及严格记录上的 \(\operatorname{Var}(\sum_{\rm bonds}\sigma_e)=o(\chi_R^2)\)。这些静态输入仅用在零场单层。[固定偶单项式的局部比较 (2)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/local-even-fusion.md) · [原格键能量方差 (6)](dynamic-wick-square.md)

对 \(y\) 作条件期望是 \(L^2\) 压缩，故 \(\sum w_i(\mu_h f_i^h-\mu f_i^0)\to0\) 于植入数据概率。可以转回真正的独立白噪声外场。一个直接的单向换律界为 \({\rm KL}(\mathsf W\Vert\mathsf P)\le t^2\operatorname{Tr}K^2/4\)，其中 \(\mathsf W,\mathsf P\) 是相同标准化终端读数的白噪声和植入律。设标准 Brownian 坐标输入为 \(B_s\)，其似然为 \(\mu\exp(B_s\cdot X-s\operatorname{Tr}K/2)\)，因为 \(|X|^2=\operatorname{Tr}K\)。白噪声下对其对数作 Itô 给反向相对熵 \(\tfrac12\int_0^t\mathbb E_{\mathsf W}|m_s|^2ds\)。白噪声输入对均值的梯度为 \(\sqrt{s}H\)，均值关于输入为奇；Gaussian Poincaré 与 \(0\le H_{ij}\le K_{ij}\) 逐项给 \(\mathbb E_{\mathsf W}|m_s|^2\le s\operatorname{Tr}K^2\)。于是植入概率趋零的事件在未植入外场下也趋零。此处只传概率。

在 (4) 用 \(f_i^h=\sigma_i A_h^k\sigma_i\)，它是固定支撑及有界阶的局域函数，其所需场导数有界。此处的 \(D_h\) 是 \(k=1\) 的形式。对 (5) 用 \(f_i^h=\sigma_i (K_h^{\rm cb})^n\sigma_i\)。每一步的信息只经有限层最近邻传播，故同一固定支撑和场导数条件成立；零场函数按格点奇偶有两种平移。对其非中心化配对使用上述结论，然后减去同一 \(\mu_h(\sigma_i)^2\) 即得 (5)。因此 (2) 的样本信号不能全部归入任一预先固定数目的棋盘更新。

式 (5) 实际还允许显式的
\[
       n_R=\left\lfloor c[\min\{\log(1/d),\log J_R\}]^{1/3}\right\rfloor .
 \tag{5a}
\]
取常数 \(c\) 足够小。\(n\) 个完整刷新周期的依赖盒至多有 \(C(n+1)^3\) 个点。固定初始自旋，求 \(f_i^h\) 的场导数时，每一给定位置至多更新 \(3n\) 次，每次热浴转移的对数一、二阶场导数绝对值均有固定上界。因此任一场坐标的一阶偏导至多 \(C(n+1)\)，任意两坐标的二阶偏导至多 \(C(n+1)^2\)。上述条件 Taylor 的总均值误差至多 \(C_t(n+1)^8/J_R\)，条件方差至多 \(C_t(n+1)^8/(\chi_R J_R)\)，后者用 Gaussian Poincaré 及至多 \(C(n+1)^3\) 个相交邻域。零场的 \(f_i^0\) 振幅至多一，Walsh 系数绝对值和至多 \(2^{C(n+1)^3}\)。局部键比较的有限能补全常数亦至多 \(e^{C(n+1)^3}\)，因为只需在两座此大小的立方中补全，成本按点、边数计。由键能量方差 (6)，有权和的零场方差至多 \(C[e^{C(n+1)^3}d^{\alpha_0}+(n+1)^3/J_R]\)，其中 \(\alpha_0>0\) 取该能量估计的指数。代入 (5a) 即得各误差趋零，仍可作相同白噪声换律。[局部补全的显式成本 (5)–(9)](https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-3/work/crossover-negative-response.md) · [键能量方差 (6)](dynamic-wick-square.md)

## 把相遇位置扩成真正的格盒

取宏观立方窗 \(D\) 严格位于探针正平台内。给定格宽 \(r\ge1\)，用全含于 \(D\) 的边长 \(r\) 格盒铺其内部，记 \(P_r\) 为每格对格点向量取均值的正交投影，在余点取零。若 \(r=o(d^{-1/4})\)，则
\[
 \operatorname{Tr}P_r(H_g-C_t)
       =\operatorname{Tr}D(K-C_t)-t\,g^{\mathsf T}C_t D C_t g
                   +o_{\mathbb P}(1).                                 \tag{6}
\]
左侧是每格内部各对物理自旋的热浴响应面积按 \(\sqrt{w_iw_j}/r^3\) 所作的加权。对 \(i\ne j\)，场 \(h\) 中的响应核仍非负，可由每点热浴对单调函数的 Dirichlet 配对写出。故 (6) 也涉及实际传播过一段空间距离的响应。

为证明它，先令 \({\cal W}_r=X^{\mathsf T}P_r X\)。在原零场态，\(\operatorname{Var}_\mu{\cal W}_r=o(1)\)。具体地，\((i,j)\) 只在同一格时有系数，至多 \(C/(\chi_R r^3)\)。在[近点平方的加权方差估计 (9a)](dynamic-wick-square.md)中选宽度 \(C'r\) 的非负平滑核，它在核心有固定正平台，宏观测量也在 \(D\) 周围有正平台。求和后的每个这里所需格对系数至少是 \(c/(\chi_R r^3)\)。零场自旋偶单项式协方差非负，因此该平滑核的方差上界传给 \({\cal W}_r\)。其条件正是 \(r=o(d^{-1/4})\)，并由 \(d\gtrsim\chi_R/R^3\) 有 \(r/R\to0\)。植入条件 Jensen 和前面的有界反向相对熵于是给 \(\mu_h{\cal W}_r-\operatorname{Tr}(P_r K)\to0\) 于白噪声概率。

把格点矩阵嵌入原宏观窗口的归一格胞，严格记录上 \(K\) 的核在 Hilbert–Schmidt 范数相对紧，依据是近对角平方可积和离对角平移紧性。\(P_r\) 在该嵌入中强收敛到乘窗算子 \(D\)：格宽是 \(r/R\to0\)，舍弃的窗边薄层体积趋零。沿紧核子列先作有限秩逼近可得 \(\|(D-P_r)K\|_{\rm HS}\to0\)。于是 \(\|(D-P_r)C_t\|_{\rm HS}\to0\)，而 \(K-C_t=tK^2(I+tK)^{-1}\) 的相应有权迹误差也为 \(o(1)\)。由 \(m-\sqrt t C_tg\to0\) 的矩界，\(\langle m,P_r m\rangle-tg^{\mathsf T}C_t D C_tg\to0\) 于 \(L^2\)。最后写 \(\operatorname{Tr}(P_rH_g)=\mu_h{\cal W}_r-\langle m,P_rm\rangle\)，即得 (6)。[原空间核的平方紧性](layer-refresh.md)

式 (6) 的右端主项有固定正均值和统一二阶矩，第一点来自 (2)，对负值取正部只会增加均值。因此某些 \(c_t,c'_t>0\) 使
\[
   \mathbb P_g\{\|H_g-C_t\|_{\rm HS}\ge
                                 c_t(r/R)^{3/2}\}\ \ge\ c_t'          \tag{7}
\]
对所有充分大选定尺度成立，用了 \(\|P_r\|_{\rm HS}\le C(R/r)^{3/2}\)。取 \(r=\lfloor d^{-1/4}/\log(e/d)\rfloor\) 可提高只测格点对角所得的速率下界。反过来，若 \(r\) 为 \(R\) 的固定正比例，则投影秩有界，未植入的 Hilbert–Schmidt 收敛使相同迹差趋零。这一点将缺口定位在格宽从 \(o(d^{-1/4})\) 增长到宏观比例的过程中。

## 格内总和为零的原热浴磁源必须增强

还可完全用同一三维格模型的带场及零场数据相比较。把窗口 \(D\) 确定性地划分为若干边长 \(\asymp\delta R\) 的立方或长方格，令 \(P^\delta\) 为各格常值的正交投影，\(Q^\delta=D-P^\delta\)。对于选定的固定 \(t>0\)，可以将 \(\delta>0\) 取为足够小的常数，使每条上述高斯化记录都有
\[
 \boxed{\qquad
   \mathbb E_g\operatorname{Tr}\!\left[Q^\delta(H_g-K)\right]
                \ \ge\ \frac{\pi(D)t^2}{2(1+t)^2}+o(1).
 \qquad}                                                               \tag{8}
\]
具体测量只需每个格 \(Q\) 内的差磁化。其迹等于
\[
 \sum_Q \frac1{2|Q|}\sum_{i,j\in Q}
       \left[\operatorname{Var}_{\mu_h}(X_i-X_j)
                       -\operatorname{Var}_{\mu}(X_i-X_j)\right].
\]
这些方差都是同一实际热浴用指定有符号磁源所得的返回响应面积，也可按每个格内总和为零的任一确定正交基求和。式 (8) 因而给大且固定的 \(t\) 下，相对于**无场真实 Ising** 有固定正量的总增强。单枚单位方向的增强仍可趋于零。

证明。对固定 \(\delta\)，\(\operatorname{rank}P^\delta\) 有界，由矩形式的 Hilbert–Schmidt 收敛，\(\operatorname{Tr}P^\delta(H_g-C_t)\to0\) 于 \(L^2\)。同时
\[
  0\le\operatorname{Tr}Q^\delta(K-C_t)
           \le t\|Q^\delta K\|_{\rm HS}^2 .
\]
右端先取大尺度上极限、再令 \(\delta\downarrow0\) 时趋零，依据与 (6) 相同的空间核紧性。将
\(\operatorname{Tr}Q^\delta(H_g-K)=\operatorname{Tr}D(H_g-C_t)-\operatorname{Tr}P^\delta(H_g-C_t)-\operatorname{Tr}Q^\delta(K-C_t)\)
取期望，并对照 (2) 选 \(\delta\) 即得 (8)。还可将细格 \(P_r\) 布置为各粗格的等大小细分，允许边长相差一个格距，保证 \(P_r\ge P^\delta\)。当 \(r=o(d^{-1/4})\) 时，(6) 以概率给 \(\operatorname{Tr}P_r(H_g-C_t)-\operatorname{Tr}D(H_g-C_t)\to0\)。又 \(K-C_t\succeq0\)，故对足够小的固定 \(\delta\)，有固定正概率在 \(P_r-P^\delta\) 这段格宽的磁化响应上仍读到固定正增强。概率形式只需 (6) 中的概率控制。

同一批热浴响应在植入数据律下有一个图上一致的相反方向比较。给定观测的后验就是该场的物理自旋，因此全方差给 \(\mathbb E_{\rm planted}H_g=K-\operatorname{Cov}_{\rm planted}m\preceq K\)。把这个序关系直接用于未植入外场 会改变抽样实验。零均值独立外场也没有任意铁磁图上所有有符号响应都下降的定理。作一个两自旋校准：耦合 \(J_0\to\infty\)，两点施独立 \(N(0,s^2)\) 场，\(s>0\) 固定。反平行与平行两扇区的权重比为 \(e^{-2J_0}\cosh(h_1-h_2)/\cosh(h_1+h_2)\)。对差磁化 \(\sigma_1-\sigma_2\)，其带场热方差除以无场值，再对场求期望，极限为 \(\mathbb E\cosh G\,\mathbb E\operatorname{sech}G>1\)，\(G\sim N(0,2s^2)\)。和、差场独立；用 \(C\cosh(h_1-h_2)\) 作可积上盖便可取极限。这一校准说明，想以 (8) 反证高斯化，必须控制原三维模型这批预定零均值磁源的总响应。

式 (8) 的正增强还以固定概率保留在 (5a) 步以后的真实棋盘时滞。对 \(D\) 的全坐标用 (5)；对 \(P^\delta\) 的常值基，设一格上的单位向量为 \(v\)，读数为 \(v\cdot X\)。在任一环境中，任一颜色的单步条件投影对该读数损失的范数平方至多 \(\sum_i v_i^2 w_i\le C/\chi_R\)，由条件于另一色时各更新点独立得到。用三角不等式组合两个正交投影，给 \(\langle v\cdot X,(I-K_h^{\rm cb})v\cdot X\rangle\le C/\chi_R\)。谱演算 \(I-(K_h^{\rm cb})^n\preceq n(I-K_h^{\rm cb})\) 将每格误差上盖为 \(C n/\chi_R\)。固定 \(\delta\) 时格数有界，故零场与带场的粗尺度面积在 (5a) 之前均只损失 \(o(1)\)。与 (5) 合用，\(Q^\delta\) 在这一时滞的总增强与其等时增强只差 \(o_{\mathbb P}(1)\)。正概率由 (2) 的统一二阶矩及充分小的固定 \(\delta\) 给出。

二维 Ding–Huang–Xia 研究侧长 \(N\) 的正、负边界盒，观测量是两种边界对中心均值的影响。其纯临界点的阈值为单点标准差 \(N^{-7/8}\)，强侧的边界影响相对于 \(N^{-1/8}\) 还受到 \(\exp[-\Theta(\epsilon^{8/7}N)]\) 抑制。该结论使用平面分歧几何。这里测量三维单层自由态在有限支撑 iid 场中的热浴面积，面积 (2)、(5) 和格宽 (6) 均由三维实际记录归一；没有从二维移植指数。要排除原磁化高斯化，仍需证明有固定宏观权重的响应偏离 \(1/(1+t)\)，或使 (6) 的非零面积传到某个有界秩投影。当前这些迹差和强制涨落与既有标量预测相容。[Ding–Huang–Xia 的二维边界影响](https://arxiv.org/abs/2310.12141) · [三维未植入标量判据](observation-heat.md)

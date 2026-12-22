# 磁边缘严格不变的局部位移模型

一个局部调节能在任意原磁矩子列上实现**所有宏观磁阶**的平移 Ward 接触，并且每个格距的终端磁自旋仍严格服从原 Gibbs 律。辅助变量的条件期望可以完全算回原自旋。这一计算给出成本：产生远源接触的原自旋代表含质量趋零的逆格点拉普拉斯，截去其长程部分会丢掉整个非零接触。

## 一次真正的临界 Ising 更新

记 $D_i=(\tau_{e_i}-\tau_{-e_i})/2$、$L=-\sum_i D_i^2$、$G_\mu=(L+\mu^2)^{-1}$，其中 $\mu>0$ 用格点单位计量。$L$ 分别作用于八个间距二的子格，符号是 $\sum\sin^2 k_i$。取独立的三份标量格点高斯场 $u^\nu$ 和九份 $v^{i\nu}$，各自协方差均为 $G_\mu$，并与原临界自旋 $\sigma$ 独立。令
$$
 z_y^\nu=\mu u_y^\nu+\sum_iD_i v_y^{i\nu}.
$$
由 $D_i^*=-D_i$，$z$ 在所有格点和分量上是独立标准正态，同时
$\operatorname{Cov}(u_x^\nu,z_y^\lambda)=\delta_{\nu\lambda}\mu G_\mu(x-y)$。这个白噪声由有最近两格相互作用的高斯场作一格差分得到。

另取独立的连续同分布格点优先数，选出比六邻居的数均小的点组成 $I$。相邻点不会同时选中，每点选中概率 $p=1/7$。给定 $I$ 和 $\sigma_{I^c}$，原自旋在所选点的条件律是独立 Bernoulli，均值 $m_y=\tanh(\beta_c\sum_{e}\sigma_{y+e})$，其中 $e$ 遍历六个邻向。保留未选中的自旋；在各选中点用独立均匀数重抽真实的 $\eta_y\in\{-1,1\}$，条件均值取为
$$
 m_y+\alpha\sum_\nu b(z_y^\nu)D_\nu\sigma_y,\qquad b(t)=\tanh t .
$$
固定 $0<3\alpha<1-\tanh(6\beta_c)$ 保证两种取值都有正概率。给 $I,\sigma_{I^c}$ 平均 $z$ 后，每个点恢复原条件均值，整组仍独立。因此 $\eta$ 与 $I$ 独立且 $\eta\sim\mu_{\rm Ising}$ **在整个格点空间精确成立**。条件积律可先对有限个所选点用 DLR 公式，再取柱事件极限。所有读数、速率及优先数选择都只需固定格宽。磁读数为普通的 $X_R(f)=A_R^{-1}\sum f(y/R)\eta_y$。

## 终端张量与原自旋代表

置 $b_1=\mathbb E[Z b(Z)]>0$，$Z$ 标准正态。定义原邻域变量及对称差分张量
$$
 J_{y,\nu}=D_\nu\eta_y\,\frac{\eta_y-m_y}{1-m_y^2},\qquad
 Q_{ij}(u)=D_i u^j+D_j u^i-\delta_{ij}\sum_kD_k u^k.
$$
$m_y$ 此后由终端的邻居读出。取应力 $Q(u)/(p\alpha b_1\mu)$。其均值为零，没有恒等算符项，取上式显示的迹系数。测试 $H=H^\top$ 时对所有格中心用 $H(x/R)$ 收缩求和，记为 $T_{R,\mu}(H)$。下面等式是对**全部**终端自旋作条件期望的等式：
$$
 \mathbb E[T_{R,\mu}(H)\mid\eta]=R\sum_y V_{H,R}^\nu(y)J_{y,\nu},\qquad
 V_{H,R}^\nu=R^{-1}G_\mu*
 \left[-2\sum_iD_i H_{i\nu}+D_\nu\operatorname{tr}H\right].          \tag{1}
$$
右边差分作用于格点采样。为证此式，给定 $I,\eta$，未选中点的 $z$ 仍取原分布；在选中点，其标准高斯密度乘
$[1+\eta_y(m_y+\alpha\sum b(z_y^\nu)D_\nu\eta_y)]/(1+\eta_y m_y)$。
故 $\mathbb E[z_y^\nu\mid I,\eta]=1_{y\in I}\alpha b_1 J_{y,\nu}$。给定 $z$ 后，$u$ 的条件均值为 $\mu G_\mu*z$，其余高斯部分独立于生成终端自旋的资料。再对 $I$ 取平均并对格点差分分部求和即得 (1)。$\mu>0$ 时核可和。此步骤不使用原四点函数的符号、谱形状或高斯假设。

记 $a=1/R$，$M_n$ 为原磁矩极限。对 $R\mu\to\lambda\in[0,\infty)$ 和固定 $H$，(1) 在一次混合插入意义下给出
$$
 \lim\mathbb E[T_{R,\mu}(H)\textstyle\prod_jX_R(f_j)]
 =-\sum_j M_n(f_1,\ldots,\nabla\!\cdot(f_j V_H^\lambda),\ldots,f_n),
 \quad V_H^\lambda=(-\Delta+\lambda^2)^{-1}
          (-2\operatorname{div}H+\nabla\operatorname{tr}H).           \tag{2}
$$
这里在无限空间取衰减 Green 核。具体而言，$J_{y,\nu}$ 对原单点条件积分给 $D_\nu\eta_y$ 乘对自旋 $\eta_y$ 的离散偏导。这是[条件方差归一的磁接触][contact]，这里 $D$ 已含二分之一且正向取差。对外部磁积展开，重合标号的替换误差在 $R\sum_y$ 后为 $O(R/\chi_R)$；只有外磁窗内的中心可贡献。单标号项把 $RD$ 移到 $f_jV_{H,R}$ 后得负号。局部一致的一阶测试收敛和磁矩包络即足以通过极限。

为说明测试收敛，把差分先全部移到紧支光滑 $H$。算符 $R^{-2}G_\mu*$ 是
$\int_0^\infty e^{-(R\mu)^2t}e^{-R^2tL}dt$。固定正时间其在光滑测试上趋于普通连续热半群，这是各子格随机游走的中心极限定理，其低频生成元均为 $\Delta$。在 $t\le1$ 用收缩性，在 $t\ge1$ 用格热核 $O((R^2t)^{-3/2})$ 乘测试格点绝对和 $O(R^3)$，故积分尾有共同的可积上界。对测试的物理平移导数亦同，得到任意固定阶的局部一致收敛。各固定阶在 $H,f_j$ 紧支光滑测试球内有半范数界。由核定理得到一次混合分布。

## 宏观接触所需的传播长度

取真实格应变 $H_{i\nu}=R(D_i h_\nu+D_\nu h_i)/2$。卷积恒等式简化为
$$
                   V_{H,R}=h-\mu^2G_\mu*h.                           \tag{3}
$$
若 $R\mu\to0$，(2) 的 $V_H^0=h$，于是**同一扩充模型中的局部对称张量**对所有磁阶、重叠源和任意紧支位移具有原磁场的平移 Ward 接触。用连续应变采样得同一极限。若 $R\mu\to\lambda>0$，则余项是明确的原磁接触，位移替成 $\lambda^2(-\Delta+\lambda^2)^{-1}h$。若 $R\mu\to\infty$，(3) 在每个固定光滑测试半范数上为 $O((R\mu)^{-2})$：用 $V=G_\mu Lh$、$\|G_\mu\|_1=\mu^{-2}$ 及 $Lh=O(R^{-2})$。该分支的所有梯度读数趋零。

即使在 $R\mu\to0$ 的成功分支，条件投影到原自旋之后也出现长程代价。取两固定分离磁窗与仅平移第一窗的 $h$，让应变支撑与两窗都有正距离。将 (1) 的 $G_\mu$ 以任意 $o(R)$ 微观半径截断、从应变构造一个严格局部返回量。对所有充分大的 $R$，其中每个 $J_y$ 的中心都在磁窗外，单点条件积分使命中磁积的期望**精确为零**。原来的非零接触由被截去的部分完整承载。这里原磁场的边缘律在比较两侧完全相同。结论针对这一具体返回方式；其它原自旋张量的混合响应仍由原模型决定。[非零分离接触的选取][sep]

## 条件投影在原态中的普通范数

这个返回量离应变区的原自旋代数有可量化的距离。让 $h=e_1$ 于某个物理球，$h$ 紧支且应变位于球外，并取 $R\mu\to0$。记 (1) 的右侧为 $Y_R$。对任何只读应变支撑的 $o(R)$ 格邻域的原自旋函数 $B_R$，均有
$$
        \mathbb E_{\rm Ising}|Y_R-B_R|^2\ \ge\ cR^5,qquad
        \mathbb E_{\rm Ising}|Y_R|^2\le C R^5.                         \tag{4}
$$
取球内小球中间距至少五的 $\asymp R^3$ 个中心，条件于所有其它自旋。各中心条件独立，两种自旋概率一致有正下界。每个 $J_z$ 至多依赖一个自由中心，故 $Y_R$ 是这些中心的仿射函数。对一个中心 $y$，其线性系数除去公共 $R$ 后是两格邻域上的多项式。该系数的一项 Walsh 单项式为 $\eta_{y+e_1}\eta_{y+e_2}\eta_{y-e_2}\eta_{y+e_3}\eta_{y-e_3}$。在求中心系数以前，六点形状有唯一的星形中心 $y$，只缺负一轴臂，因此仅 $J_{y,1}$ 贡献这一项。按[条件得分的六次展开][contact]，其系数绝对值为 $|V_{H,R}^1(y)|\sinh^4(2\beta_c)/4$。式 (3) 在内球趋于 $e_1$，故系数有统一正下界。有限能量给两格邻域的每种固定赋值统一正概率；有限立方上的 Walsh 正交性给这个线性系数平方的期望统一正下界。对所有自由中心加条件方差，即得 (4) 下界，因为 $B_R$ 在该条件下已确定。上界用 $\mathbb E[J_{y,i}J_{z,j}]=0$ 当 $|y-z|_1>1$（对中心 $y$ 条件积分），并用 $(I-\mu^2G_\mu)$ 的 $\ell^2$ 算子范数至多一。普通概率范数的这一结论没有给其它候选的 OS 范数下界。

[contact]: https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md
[sep]: https://github.com/TheorySwampland/ising-model-cache/blob/3b718bc148de09cdbfab53c702a3fa8ed5309aa8/research/critical-3d-ising-stress-renormalization/work/dilated-contact.md

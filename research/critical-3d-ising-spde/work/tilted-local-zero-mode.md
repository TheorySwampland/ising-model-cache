# 临界二次倾斜的局域均值时钟

2026-12-01，作者推导。格点高斯场位于自由边界立方 \(\Lambda\)，边长 \(\asymp R\)、站点数 \(N\asymp R^3\)。原自旋可取在包含它的更大自由盒 \(\Omega\)，也可按原题耗尽至临界无限自由态。下文只处理固定刚度格点场中的实际动力。原二次倾斜的 Hubbard 分解、中心带质量和 Lee–Yang 尺度沿用已有结果，采用本单元的局域场静态比较。[原 Hubbard 场与中心质量](path-entropy.md) · [普通外场的标量时钟](ordinary-field-chain.md) · [固定刚度的局域场比较](tilted-dipole-local-field.md)

## 可逐时读取的有向磁响应

记 \(Y=\sum a_i\sigma_i\)，\(\mu Y^2=1\)，\(\mu\) 为未倾斜的原零场 Ising，\(d=3-\mu Y^4\)，\(\epsilon=(d/3)^{1/4}\)。令 \({\cal L}_N\) 为 \(\Lambda\) 的非负自由边界图 Laplacian，\(A=\operatorname{diag}(a_i)\) 支撑于 \(\Lambda\)，\(M=K{\cal L}_N+I/N\)。格点场能量为 \(H^{\mathsf T}M H/2-H\cdot A\sigma\)。在其平衡态 \(\Pi\) 中运行真实局域方程
\[
 dH=(-MH+A\sigma)\,dt+\sqrt2\,dW,\qquad
 \sigma_i\ {\rm 按率一在现场}\
        \beta_c\textstyle\sum_{j\sim i}\sigma_j+a_iH_i\
                       {\rm 下热浴重抽}.
\]
令 \({\cal H}\) 为整个可逆过程的非负生成元，\(z=N^{-1}\sum_iH_i,\ F=z-Y\)。给定 \(\sigma\) 后 \(F\) 是标准正态且独立于横模，这是高斯势在常数方向上的精确分解。全程真实的平均方程和其 Dirichlet 能量为
\[
       dz=-F\,dt/N+\sqrt{2/N}\,dB,\qquad
       N{\cal H}z=F,\qquad {\cal E}(z)=1/N.                           \tag{1}
\]
该恒等式对任何固定自旋更新倍率、以及下文的局域保均值更新同样成立。在 \(\Lambda\) 以外只运行普通自旋热浴。有限自由盒的各单位钟常数独立于 \(\Omega\)。在全格也可直接使用闭 Dirichlet 型，因为固定 \(R\) 的自旋边际仅按有限支撑的严格正有界函数改变原态。零能量函数对全部单旋改动和场坐标的梯度均恒定，因而只剩原自旋的尾事件。三维精确临界自由态的尾平凡性使中心化 \(z\) 没有零频原子。固定 \(z\) 后同一论证适用于纤维的中心化读数。所需逆型均可先带正质量，再取单调极限。[三维临界 Ising 的唯一性](https://arxiv.org/abs/1311.1937)

设 \(\nu_F\) 为 \(F\) 的概率谱测度。由 (1) 有 \(\int(N\lambda)^{-1}d\nu_F=1\)。实际平衡交叉读数为
\[
 \begin{split}
 C(t)&=\operatorname{Cov}_\Pi(F(0),Y(t))
      =\int[(N\lambda)^{-1}-1]e^{-t\lambda}\,d\nu_F(\lambda),\\
 0\le C(t)&\le1,\qquad C'(0+)={\cal E}_{\rm spin}(Y),\qquad
                 \int_0^\infty C(t)\,dt=N\operatorname{Var}_\Pi Y .
 \end{split}                                                         \tag{2}
\]
前式使用 \(Y=z-F\)。两个关于 \(\lambda\) 递减的函数的协方差非负，删去负的第二项得上界。初始斜率来自 \({\cal E}(F,Y)=-{\cal E}_{\rm spin}(Y)\)。面积等于 \(N\langle z,Y\rangle\)，这里 \(E[z\mid\sigma]=Y\)。当磁源非零且更新率为正时，\(\nu_F\) 非退化，从 \({\cal E}(F)=1/N+{\cal E}_{\rm spin}(Y)>1/N\) 即知。故 \(t>0\) 时 \(C(t)>0\)。其导数为 \(\int(\lambda-1/N)e^{-t\lambda}d\nu_F\)，正部只在较高频率，负部只在较低频率。正、负两份 Laplace 积分之比严格递减。由于 \(C(t)\to0\)，整个响应只出现一个最大值。这给出了场的提前量 \(z-Y\) 和未来磁化之间的符号。

设 \(d\to0,\ \chi_R\to\infty,\ R\sqrt d\to\infty\)，并使用固定刚度稿对该盒与磁源的联合总变差估计。对题面纯自旋探针，原硬下界 \(d\ge c_\varphi\chi_R/R^3\) 及 \(\chi_R/R\to\infty\) 已足以保证后一尺度条件。旧 Hubbard 端有正概率满足 \(|\epsilon Y|\ge c\)，故真实 \(\operatorname{Var}_\Pi Y\ge c'/\epsilon^2\)。于是至少固定比例的 (2) 面积保留在物理时间 \(c N/\epsilon^2\) 以后，因为早于任意 \(T\) 的面积至多为 \(T\)。同样，平稳起步在 \(o(N/\epsilon^2)\) 内碰到固定中心区间的概率趋零。确实，可逆的正反向 Dynkin 分解将 \(z_t-z_0\) 的漂移消去，两支鞅的括号都是 \(2t/N\)。所以
\[
 \Pi\{\tau_{[-b,b]}\le T\}
 \le \Pi\{|z|\le b+L\}+C e^{-cNL^2/T}.                              \tag{3}
\]
第一项与旧 Hubbard 态相比只差 \(o(1)\)，后者至多 \(C\epsilon(b+L+1)\)。先取 \(L=\delta/\epsilon\)，再令 \(\delta\downarrow0\)。这里的时间含实际 \(N\) 站独立噪声在均值上的稀释因子。

本文余下各比较均取纯自旋耦合。若在场能中改用实际局域箭头读数 \(\widehat Y\)，(1)–(2) 的零模恒等式逐字使用 \(F=z-\widehat Y\) 和未来的 \(\widehat Y(t)\)。将后续首达比较继续传至原 \(Y\) 需要控制 \(z(\widehat Y-Y)\) 的相对密度，不能只把两个读数在动力式中互换。[原硬下界](thermal-window.md) · [箭头制备的局域化误差](tilted-dipole-local-field.md)

## 消去横模后各频率的阻力

写 \(P_\perp=I-{\bf1}{\bf1}^{\mathsf T}/N,\ \eta=P_\perp H,\ G_\perp=P_\perp M^{-1}P_\perp\)。以 \(P\) 表示条件在 \((\sigma,z)\) 上的 Hilbert 空间正交投影，\(Q=I-P\)。给 \((\sigma,z)\) 后，\(\eta\) 的高斯均值为 \(G_\perp A\sigma\)，协方差为 \(G_\perp\)，两者都与 \(z\) 无关。只需原 Neumann 谱界 \(\|G_\perp\|\le C R^2/K\) 和三维的 \(\sup_i(G_\perp)_{ii}\le C/K\)。记完整单站热浴的翻号率为 \(c_i(\sigma,z,\eta)\)，\(\bar c_i=Pc_i\)，\(\Delta_i f=f(\sigma^i,z)-f(\sigma,z)\)。

对只依 \((\sigma,z)\) 的 \(f\)，压缩生成元 \(\bar{\cal H}=P{\cal H}P\) 使用 (1) 的均值方程及翻率 \(\bar c_i\)。其自旋型记为 \(\bar{\cal E}_{\rm spin}\)。它和真正消去横模的过程之间在每个频率 \(\lambda>0\) 的差恰是非负的 Schur 项，满足
\[
 0\le
 \big\langle Q{\cal H}f,(\lambda+Q{\cal H}Q)^{-1}Q{\cal H}f\big\rangle
 \le \theta_R \bar{\cal E}_{\rm spin}(f),\qquad
 \theta_R=C a_*^2 R^4/K^2=O_\varphi\!\left(\frac R{K^2\chi_R}\right),
 \quad a_*=\max_i|a_i| .                                              \tag{4}
\]
最后一步采用题面体探针的 \(a_*^2\le C_\varphi/(N\chi_R)\)。在原 \(\chi_R/R\to\infty\) 的尺度上 \(\theta_R\to0\)。特别，原模型已采用的 \(\chi_R\ge cR^{4/3}\) 足够。[原磁源及易感率估计](path-entropy.md)

证明的局域步骤是
\[
 Q{\cal H}f=-\sum_i(c_i-\bar c_i)\Delta_i f,\qquad
 \|Q{\cal H}f\|_2^2
        \le C a_*^2\|G_\perp\|\bar{\cal E}_{\rm spin}(f).
\]
给定 \((\sigma,z)\) 后右边各差分是常数，在上式对 \(\eta\) 用高斯 Poincaré。热浴 logistic 函数满足 \(|\partial_{\eta_i}c_i|\le 2|a_i|c_i\)，且 \(0\le c_i\le1\)。从全空间梯度投到零和子空间只会缩短范数。另一方面 \(Qg=g\) 的条件均值为零，故横模的 Dirichlet 型独自给 \(Q{\cal H}Q\succeq \|G_\perp\|^{-1}Q\)。合并即为 (4)。这里没有使用热浴磁慢模的谱隙。

由预解式的 Schur 补，任一中心化 \((\sigma,z)\) 标记在全钟上的 \(\langle f,(\lambda+{\cal H})^{-1}f\rangle\) 介于压缩钟的同量和其 \((1-\theta_R)^{-1}\) 倍之间。对于两组只依 \((\sigma,z)\) 的边界集合，真实容量介于压缩容量的 \(1-\theta_R\) 倍与其本身之间。后者用 Dirichlet 原理，将试探分解为 \(P u+Q u\)，(4) 的零质量型控制交叉项。对具有指定边界值的试探，\(P u\) 仍有那些边界值。估计在任意固定 \(z\) 的纤维同样有效，去掉均值方向的 Dirichlet 型即可。横模因此始终只会减慢这些响应，其占自旋耗散的相对份额由 (4) 上盖。

压缩的 \(\bar c_i\) 还可与精确 \((\sigma,z)\) 边际下普通率一单站热浴的翻率 \(\hat c_i\) 比较，得到
\[
             (1-C a_i^2/K)\hat c_i\le \bar c_i\le\hat c_i .          \tag{5}
\]
上界给定 \((\sigma_{\ne i},z)\) 后对单站条件方差作分解。若再给横模后的正签概率为 \(p\)，导通量的两边正比于 \(E[p(1-p)]\) 和 \(Ep(1-Ep)\)，二者之差为 \({\rm Var}(p)\)。下界直接平均 logistic。精确边际的条件场含 \(\sum_{j\ne i}a_i(G_\perp)_{ij}a_j\sigma_j\)。给 \((\sigma,z)\) 后，完整场相对于该值多 \(a_i^2(G_\perp)_{ii}\sigma_i\) 及独立方差 \(a_i^2(G_\perp)_{ii}\) 的中心高斯。logistic 函数 \(p\) 的 \(|p'|,|p''|\le C p\)，以及 \(p(x+y)\le e^{2|y|}p(x)\)，使平均的 Taylor 余项相对至多 \(C a_i^2/K\)，统一于原条件场及 \(z\)。式 (4)–(5) 给出动力比较，精确边际本身保留固定刚度稿中的横模静态作用。

## 实际回返只需支付固定均值的磁化弛豫

令 \(\rho(z)\) 为实际均值的平衡密度。给定 \(z\) 的纤维中让横模扩散及自旋热浴继续，取其平衡生成元 \(H_z^{\rm fib}\)。定义
\[
 m(z)=E_\Pi[Y\mid z],\qquad
 I(z)=\langle Y-m(z),(H_z^{\rm fib})^{-1}(Y-m(z))\rangle_z .
\]
这是一枚磁化在相同均值下的协方差时间积分，全格时允许为无穷。对任一试探 \(g\) 写 \(\bar g(z)=E[g\mid z]\)，由于纤维的 \(z\) 得分为 \(Y-m(z)\)，有 \(\bar g'=E[\partial_zg\mid z]+\operatorname{Cov}_z(Y,g)\)。纤维 Poisson 和 Cauchy–Schwarz 给
\[
 \frac{|\bar g'(z)|^2}{N+I(z)}
       \le N^{-1}E_z|\partial_zg|^2+{\cal E}^{\rm fib}_z(g).
 \tag{6}
\]
作一维 Dirichlet 最小化，在同一真实时钟上得到门间容量
\[
 \left[\int_a^b\frac{N+I(z)}{\rho(z)}\,dz\right]^{-1}
 \le {\rm cap}_{\Pi}(\{z\le a\},\{z\ge b\})
 \le \left[N\int_a^b\frac{dz}{\rho(z)}\right]^{-1}.                 \tag{7}
\]
上界只用均值本身的试探。式 (4)–(5) 还表明，在单位时钟上 \(I(z)\) 同精确边际的固定 \(z\) 单站热浴磁化积分之比介于一和 \(1+O(\theta_R+a_*^2/K)\) 之间。于是多出来的阻力有直接的磁化估计量，横模比较对所有 \(z\) 一致。

这给回返概率以反方向的界。记 \(X=\epsilon z,\ \tau_R=N/\epsilon^2\)，\(p_R\) 为 \(X\) 的实际密度。取固定 \(B>0\)，置
\[
 {\cal R}_R(B)=\int_{-B}^B
           \frac{1+I(x/\epsilon)/N}{p_R(x)}\,dx .
\]
当该紧区平衡质量至少为 \(m_B>0\) 时，
\[
       \Pi\{\exists\,t\le\tau_R:\ z(t)=0\}
                      \ge \frac{c_{m_B}}{1+{\cal R}_R(B)}.           \tag{8}
\]
证明取紧区中央任一小闭区间 \(C\)，\(g_C=1_C(X)/\Pi(C)\)。将 \(\bar u\) 在 \(C\) 上的条件平均与其在 \([-B,B]\) 上的条件平均相减，绝对值不超过 \(\int_{-B}^B|\partial_x\bar u|\,dx\)。由 (6) 及 Schwarz 得
\[
 |\langle g_C,u\rangle|\le m_B^{-1/2}\|u\|_2+
              \sqrt{{\cal R}_R(B)}\,\sqrt{\tau_R{\cal E}(u)}.
\]
于是 \(\langle g_C,(1+\tau_R{\cal H})^{-1}g_C\rangle\le m_B^{-1}+{\cal R}_R(B)\)。平稳轨迹的 \(\int_0^1g_C(X_{\tau_R t})dt\) 均值为一，平方均值至多为上面预解配对的 \(2e\) 倍，将两时积分和 \(e^{-t}\) 的 Laplace 积分比较即可。Schwarz 给进入 \(C\) 的概率下界，收缩闭区间至零，利用 \(z\) 的连续路径得到 (8)。

在 (8) 的 \({\cal R}_R(B)\) 中实际可用带质量的 \(I_{1/\tau_R}(z)=\langle Y-m,(\tau_R^{-1}+H_z^{\rm fib})^{-1}(Y-m)\rangle_z\) 代替 \(I(z)\)。给 (6) 的右侧加上 \(\tau_R^{-1}\operatorname{Var}_z(g)\)，即可在左侧用此较小的积分。上述迹估计中，紧区平均只须使用 \(\|\bar u\|_2\)，剩余的 \(\|u\|_2^2-\|\bar u\|_2^2=E\operatorname{Var}_z(u)\) 恰好支付这一项。因此有限时窗的回返界只需同一分辨率的磁响应，在无限自旋系统也有意义。

对接已有静态比较，紧区的 \(p_R\) 可由旧 Hubbard 密度从下夹住。确实相对于旧 Hubbard 联合律乘独立自由横模，实模型密度为 \(e^{\langle A\sigma,\eta\rangle}/C_R\)。整份总变差趋零使此密度在参考律下依概率趋一。同律反射 \(\eta\mapsto-\eta\) 后亦然，二者乘积恰为 \(C_R^{-2}\)，故 \(C_R\to1\)。积分横模得到 \(p_R\ge C_R^{-1}p_R^{\rm Hub}\)，而两密度的 \(L^1\) 差趋零。旧 Hubbard 的 Lee–Yang 紧区正下界随即给 \(p_R,1/p_R\) 在任一固定紧区分别以 \(L^1\) 逼近旧密度及其倒数。这个推论只使用已有联合比较。[标量 Hubbard 密度上下界 (1)](path-entropy.md)

## 保持均值迁移率的局部调度

单位钟的 (7)–(8) 尚需原模型的 \(I(z)\)。在允许改变局部更新时间的实际过程里，可令自旋热浴速率乘 \(\Gamma_R\ge1\)，场迁移率取 \(D_R^{\rm mob}=I+b_R{\cal L}_N\)。在场上运行
\[
 dH=-D_R^{\rm mob}(MH-A\sigma)\,dt+\sqrt{2D_R^{\rm mob}}\,dW .
\]
噪声可由原独立站点噪声加上每条原边的独立反向等量噪声实现。漂移至多用两格邻域，过程仍可逆，且每个额外边噪声之和为零。(1) 的均值方程、噪声和实际时间均保持原值。横模条件谱隙至少乘 \(1+c b_R/R^2\)，故 (4) 中的相对误差至多改为 \(C\theta_R\Gamma_R/(1+c b_R/R^2)\)。取 \(b_R=R^2\Gamma_R\) 即可在任意自旋提速下保持 \(O(\theta_R)\) 的横模误差。

具体地，固定 \(R\) 后让 \(\Gamma\) 增大，取 \(b=R^2\Gamma\)。固定 \(z\) 的纤维型至少为单位纤维型的 \(c\Gamma\) 倍。在有限自由盒或无限临界自旋系统，该型的核都只有纤维常数。故对每个固定 \(\lambda>0\)，\(I_\lambda(z)\to0\)，由谱演算及中心化得到。它受 \(\|a\|_1^2/\lambda\) 上盖。在每个固定 \(R\) 的 \(z\) 紧区，实际密度有正的最小值。因此可预选 \(\Gamma_R\)，使带质量的 \({\cal R}_R(B)\) 中除 \(\int dx/p_R(x)\) 以外的余项趋零。无需在无限临界态假设正谱隙。于是 (8) 给真实中心回返的固定正概率，(3) 排除 \(o(N/\epsilon^2)\) 的回返时长。

同一排程可使门间的零质量容量趋近标量值。对每个固定 \(R\) 及给定两门，随着 \(\Gamma\to\infty\) 容量单调上升，均值试探给标量容量上界。将极小化序列截在 \([0,1]\)，其 \(L^2(\Pi)\) 弱极限仍有指定门值。单位纤维型趋零，弱下半连续性遂要求极限为 \(z\) 的函数。均值导数的型也弱下半连续，因此容量极限至少为标量容量。选充分快的确定 \(\Gamma_R\) 后，对于预定固定 \(u<v\) 得
\[
  \frac{N}{\epsilon^2}\,{\rm cap}_{\Pi}
     (\{\epsilon z\le u\},\{\epsilon z\ge v\})
   =\left[\int_u^v\frac{dx}{p_R^{\rm Hub}(x)}\right]^{-1}+o(1).
 \tag{9}
\]
这是使用局部快速纤维的排程结论。

## 单位时钟把旧 Hubbard 的首达传入全局域系统

回到单位自旋率并撤去额外边迁移。令 \(\pi_{\rm Hub}\) 表示旧的秩一自旋与单标量联合律，配置为 \((\sigma,z)\)。在其上使用普通条件单站热浴，并以同一 \(1/N\) 迁移率运行 (1) 的标量方程，记两部分之和的型为 \({\cal E}_{\rm Hub}\)。这台钟逐点更新实际自旋，须与已有的每步全构形完全刷新链区分。[原 Hubbard 条件核与完全刷新链](ordinary-field-chain.md)

实际 \((\sigma,z)\) 边际逐构形至少为 \(C_R^{-1}\pi_{\rm Hub}\)，由上文反射及高斯积分得到。对任一边际律，其第 \(i\) 站普通热浴型是用所有不读该站、仍可读 \(z\) 的函数进行平方拟合的最小误差。所以这条测度支配直接给两边际热浴型的支配，均值方向的梯度型也有同一支配。对完整格点场的任意试探 \(g\)，合用 (4)–(5) 的零质量型及范数收缩，得到
\[
 {\cal E}_\Pi(g)+\lambda\|g\|_\Pi^2
    \ge \alpha_R[{\cal E}_{\rm Hub}(Pg)+\lambda\|Pg\|_{\rm Hub}^2],
 \qquad \alpha_R=C_R^{-1}(1-\theta_R)(1-Ca_*^2/K)=1-o(1).               \tag{10}
\]
取充分大 \(R\) 使各因子为正。误差对 \(\lambda\ge0\) 和试探均统一。特别在任何两组由 \((\sigma,z)\) 指定的门之间，真实容量至少为 \(\alpha_R\) 倍旧时钟的容量。

对中心目标 \(C=\{|z|\le b\}\) 还可直接比较到达概率。带杀质量容量是所有在 \(C\) 上等于一的试探在 (10) 左边的下确界，其值等于 \(\lambda E_\Pi e^{-\lambda\tau_C}\)。确实极小元为 \(u(\omega)=E_\omega e^{-\lambda\tau_C}\)，其带质量型与 \(u-1\) 配对为零，故最小值等于与常数一的配对 \(\lambda E_\Pi u\)。若 \(g\) 在目标上为一，\(Pg\) 也保留此边界值。因此
\[
 E_\Pi e^{-\lambda\tau_C}\ge \alpha_R E_{\rm Hub}e^{-\lambda\tau_C},
 \qquad
 {\mathbb P}_\Pi\{\tau_C\le L T\}
    \ge \alpha_R e^{-1}{\mathbb P}_{\rm Hub}\{\tau_C\le T\}-e^{-L}.        \tag{11}
\]
第二式取 \(\lambda=1/T\)。两过程均平稳起步，\(T,L>0\)，目标宽度和时间都可随 \(R\) 变。对零宽中心以闭区间向下逼近，有限时间的连续路径保留比较。于是同一真实单点 Hubbard 混合钟上的固定正回返下界可传入固定 \(K\) 的空间局域系统，即使中心质量趋零。已知横模阻力对全部频率的上盖，尚缺该原时钟在短于 \(N/\sqrt d\) 的时长内独立回返的估计，或使 (2) 的面积沿一串尺度为 \(O(N)\) 的空间上界。在 \(N/\sqrt d\) 自身时长上实现正回返与拟高斯反设相容。

只留下 \(z\) 时，原单位钟上还有一项可从下辨认的阻力。令 \(P_z=E[\,\cdot\mid z],\ Q_z=1-P_z,\ U=Y-m(z)\)，记 \(V(z)=\operatorname{Var}_zY=m'(z)\)。在 \(d\to0\) 的同一联合比较条件下，对 \(0<\lambda\le\|a\|_2^2\)，消去其余全部变量的 Schur 项在均值方向至少占裸 Dirichlet 能量的
\[
 \frac{\langle Q_z{\cal H}z,(\lambda+Q_z{\cal H}Q_z)^{-1}
                               Q_z{\cal H}z\rangle}{1/N}
 \ \ge\ \frac{(E_\Pi V)^2}
     {N\lambda E_\Pi V+N{\cal E}_{\rm spin}(Y)+E_\Pi V^2}
 \ \ge\ \frac{c}{1+N\|a\|_2^2}\asymp\frac{\chi_R}{N}.              \tag{12}
\]
确实 \(Q_z{\cal H}z=-U/N\)。在逆型中用 \(U\) 自身试探，其能量恰为 \({\cal E}_{\rm spin}(Y)+N^{-1}E_\Pi[m'(z)^2]\)，且 \({\cal E}_{\rm spin}(Y)\le\|a\|_2^2\)。由标准高斯残差 \(F=z-Y\) 得 \(E_\Pi V^2\le E F^4=3\)。另一项 \(E_\Pi V\) 是用 \(z\) 预测 \(F\) 的最佳均方误差。在参考 Hubbard 律中，该误差为 \(E_{\rm Hub}\operatorname{Var}_{\mu_{za}}Y=1-o(1)\)，由已有的普通场方差估计和 \(E_{\rm Hub} z^2=O(\epsilon^{-2})\) 得到。它在联合总变差趋零时转到 \(\Pi\)，因为两边的 \(F\) 都是标准正态，最优预测的四阶矩都至多三，所以先将预测和 \(F\) 截在固定有界区间，传递有界平方损失，再去掉截断即可。式 (12) 所检验的是丢掉真实磁化之后的有向反馈，其下界 \(\chi_R/N\) 仍可趋零。[普通场方差的 Lee–Yang 估计](ordinary-field-chain.md)

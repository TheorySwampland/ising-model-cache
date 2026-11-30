# 强随机场中单点时间积分的布朗混合

2026-11-30，作者推导。在满足下述混合条件的冻结强场中，原热浴自旋、格点 Langevin 站点行及其后验磁化的长时间积分各自趋于布朗运动，扩散系数依赖这份现场。站点行与后验磁化之差的扩散系数确定，两种时间信号的混合四阶累积量恰好给出单自旋热方差的无序方差。弱场下，同一份现场的四条平稳路径在物理时间一就能测出这项方差。在原无限临界态和逐格方差 \(q/\chi_R\) 的实验中，它至少为 \(c_q(q/\chi_R)^2\log R\)。

## 冻结现场中的时间极限

取三维原最近邻模型，固定 \(\beta,\epsilon>0\)，\(h_i=b_i+\epsilon g_i\)，\(b\) 预先指定，\(g_i\) 独立标准高斯。假设
\[
 \mu_{\rm SAW}\,\mathbb E
 \frac{\sinh(2\beta)}{\cosh(2\beta)+\cosh(2\epsilon g)}<1.              \tag{1}
\]
这包含仅凭已发表常数即可验证的 \(\beta=\beta_c,\epsilon\ge0.4621\)。在每份现场下都从平衡启动并减去该现场的热均值。以下 \(\mathbb E_g\) 或 \(\mathbb P_g\) 只作用于外场。固定一格 \(x\)，写
\[
 M_h=\mu_h(\sigma_x),\qquad v_h=1-M_h^2.
\]
记相应可逆半群为 \(P_t=e^{-tA}\)，\(\bar f=f-\langle f\rangle_h\)，并定义
\[
 K_h(f,g)=2\int_0^\infty\langle\bar f,P_t\bar g\rangle_h\,dt,\qquad
 \kappa_f=K_h(f,f),\qquad
 X_T^f(u)=T^{-1/2}\int_0^{Tu}\bar f(X_t)\,dt .                        \tag{2}
\]
同一半群内的有限多项读数在几乎每份现场下联合趋于协方差矩阵 \(K_h\) 的布朗运动。对现场取平均得到保留同一随机矩阵的路径混合。文中用到的读数在任意有限组时刻均有各阶混合矩收敛。热浴及 Langevin 使用各自的平稳过程。[原热浴和梯度扩散的局部时钟](cavity-clock.md) · [Kipnis–Varadhan 可逆加性泛函定理](https://doi.org/10.1007/BF01210789)

这里也可先固定 \(h_x=s\)，只平均其余现场，时间界的常数统一于 \(s\in\mathbb R\)。确实，腔场展开中的每条路径至多一次经过 \(x\)。从根起依次积分时，将该处的单步因子上界换成 \(\tanh\beta\)，原路径和只多一个常数。两层分盒的坏胞估计和远胞独立性照常成立，有限图逆隙与切宽估计本来就对所有预定现场一致。固定 \(x\) 的自旋为正或负时，删去该点、调整邻居偏场同样可作热浴比较。[逐格积分及带孔区域](cavity-screen.md) · [从预定壁到原局部时钟](cavity-clock.md)

为说明矩收敛，设 \(\ell(t)=(\log t)^{3/2}/(\log\log t)^2\)，只在大 \(t\) 使用。对下文的有界自旋读数、局部 Lipschitz 后验读数以及归一化连续站点行，时钟界给
\[
 \|P_t\bar f\|_{L^2(g,{\rm th})}^2
   =\mathbb E_g\langle\bar f,P_{2t}\bar f\rangle_h
   \le C e^{-c\ell(t)} .
\]
对上述中心化读数，热平衡的任意有限阶矩统一于现场。利用半群收缩与插值，得到 \(\int_0^\infty\|P_t\bar f\|_{L^p(g,{\rm th})}\,dt<\infty\) 对每个有限 \(p\ge2\) 成立。于是泊松解 \(G_h=\int_0^\infty P_t\bar f\,dt\) 属于各该空间，且几乎处处 \(A G_h=\bar f\)。可逆性还给出 \(K_h(f,g)=2\langle A^{-1/2}\bar f,A^{-1/2}\bar g\rangle_h\)。局部时钟在可数稠密的局部测试族上排除了非常数不变函数。对连续过程先用 \(U=Q^{\mathsf T}z-h\) 的局部测试，余下独立正交 OU 分量本身混合。因而可对每份典型现场用可逆加性泛函定理。

具体到矩，\(G_h(X_n)-G_h(X_0)+\int_0^n\bar f(X_t)\,dt\) 是一只鞅，其平稳单位时间增量具有任意有限阶无序平均矩。离散鞅的 Burkholder 不等式给前 \(n\) 个增量之和的 \(L^p\) 范数至多 \(C_p\sqrt n\) 倍单增量范数。余项为两个泊松解的端点值，非整数末段也有统一的各阶矩界。这给 (2) 的任意固定时刻和增量以各阶一致可积性。特别地所有 \(\kappa_f\) 具有任意有限阶无序矩。

## 原站点行和有界后验磁化

沿用站点行系数 \(\lambda>1\)、键行两端系数 \(\sqrt\beta\) 的提升。\(B=Q^{\mathsf T}Q\)，\(H=Q^{\mathsf T}z=h+U\)，\(\tau=\lambda^{-2}\)。同一条扩散路径上可同时测量
\[
 C=(z_{{\rm site}\,x}-h_x/\lambda)/\lambda,\qquad
 m=\tanh H_x,\qquad N=C-m .
\]
热平衡一时律给 \(C=\sigma_x+\xi_x/\lambda\)，其中 \(\xi_x\) 是独立标准高斯，且 \(m=\mathbb E[\sigma_x\mid z]\)。两者热均值均为 \(M_h\)。站点行的真实随机微分方程与上述条件期望分别给出
\[
 A\bar C=N,\qquad
 \langle\bar C,\bar m\rangle_h=v_h,\qquad
 \|\bar C\|_h^2=v_h+\tau,\qquad
 \langle\bar C,A\bar C\rangle_h=\tau .                                 \tag{3}
\]
最后一式也直接来自站点行的常梯度。特别地，时间积分满足路径恒等式
\[
 \int_0^T N(z_t)\,dt=\sqrt{2\tau}\,W_{{\rm site}\,x}(T)-(C_T-C_0).
\]
在长时间布朗极限中，\(N\) 的方差确定，\(m\) 与它的协方差随现场改变。[原提升和真实梯度方程](lattice-langevin.md)

由 (2)–(3)，在每份典型现场有
\[
 K_h(N,N)=2\tau,\qquad K_h(m,N)=2v_h,\qquad
 \kappa_C=2\tau+4v_h+\kappa_m,\qquad
 \kappa_m>2v_h^2/\tau .                                                 \tag{4}
\]
首两式分别将 \(A^{-1}N\) 换成 \(\bar C\)。最后一式先用 \(K_h\) 的 Cauchy–Schwarz。若等号成立，\(\bar m=(v_h/\tau)N\) 在 \(L^2(\rho_h)\) 中成立，因 \(A^{-1/2}\) 在中心化空间单射。有限实现场给 \(v_h>0\)，而 \(m\) 有界、\(C\) 具有无界高斯尾，故不能等号。以 \(B_0,B_1\) 表示与现场独立的两只标准布朗运动，\((X_T^m,X_T^N)\) 的极限可写为
\[
 \left(
  \frac{v_h}{\tau}\sqrt{2\tau}\,B_0+
       \sqrt{\kappa_m-2v_h^2/\tau}\,B_1,\quad
       \sqrt{2\tau}\,B_0
 \right).                                                               \tag{5}
\]

可在有限时长直接校核 (4)。对 \(f=m,N\)，以可逆性将对角两侧的时间积分合并，再对 \(P_t\bar C\) 分部积分，得
\[
 \mathbb E_h[X_T^f(1)X_T^N(1)]
  =2\langle\bar f,\bar C\rangle_h
       -\frac{2}{T}\int_0^T\langle\bar f,P_t\bar C\rangle_h\,dt .      \tag{6}
\]
对 \(f=N\)，右侧等于 \(2\tau-2[\|\bar C\|^2-\langle\bar C,P_T\bar C\rangle_h]/T\)。对 \(f=m\)，它与 \(2v_h\) 的差在无序 \(L^p\) 中的范数至多 \(C_p/T\)，因为上述泊松积分的绝对值具有各阶无序矩。

## 仅用静态热方差的四阶诊断

设 \({\rm Cum}_{\rm ann}\) 在先抽一份现场、再取该现场的一条平稳路径的联合律下计算。条件高斯四阶配对、(4) 和矩收敛给出
\[
 \lim_{T\to\infty}
 {\rm Cum}_{\rm ann}(X_T^m(1),X_T^m(1),X_T^N(1),X_T^N(1))
       =8\,{\rm Var}_g(v_h)>0.                                         \tag{7}
\]
事实上，条件配对给 \(\kappa_m(2\tau)+2(2v_h)^2\)。从其无序均值减去三个无条件配对，含未知 \(\kappa_m\) 的项完全抵消。同一路径两个相离时间段还给出独立检验。令 \(Y_{T,j}\) 为 \(X_T^m\) 和 \(X_T^N\) 各自在 \([j,j+1]\) 上的增量之积，则
\[
 \lim_{T\to\infty}{\rm Cov}_{\rm ann}(Y_{T,0},Y_{T,1})
             =4\,{\rm Var}_g(v_h).                                      \tag{8}
\]
给定现场后两段布朗增量独立，每段乘积的条件均值都是 \(2v_h\)。

严格正性有单点证据。以 \(h_x=0\) 的平衡态定义 \(\alpha=\operatorname{arctanh}M_{h_x=0}\)，则 \(\alpha\) 只读其余现场，\(|\alpha|\le6\beta\)。在 \(x\) 处按 \(e^{s\sigma_x}\) 重加权给
\[
                 v_h=\operatorname{sech}^2(s+\alpha),\qquad s=h_x .     \tag{9}
\]
在 \(|s|\le1\) 上有 \(v_h\ge v_0=\operatorname{sech}^2(1+6\beta)\)。选 \(L>6\beta\) 使 \(\operatorname{sech}^2(L-6\beta)\le v_0/2\)。在 \(|s|\ge L\) 上有 \(v_h\le v_0/2\)。这两个高斯事件都有正概率，故 \({\rm Var}_g(v_h)\ge\mathbb P(|s|\le1)\mathbb P(|s|\ge L)v_0^2/4\)。此四阶量在固定格点、固定非零无序强度和长物理时间下测得。

## 原速率一热浴对大单点场的响应

在自旋热浴上记 \(S=\sigma_x\)，\(D=\tanh(h_x+\beta\sum_{j\sim x}\sigma_j)\)，\(e_h=\mu_h(1-D^2)\)。其他格点的时钟不改变 \(S\)，故 \(A\bar S=S-D\)、\(\langle\bar S,A\bar S\rangle_h=e_h\)。又 \({\rm Var}_h D=v_h-e_h\)。和 (4) 一样把生成元挪给逆算子给出精确式
\[
               \kappa_S=2v_h+2{\rm Var}_h(D)+\kappa_D .                \tag{10}
\]
这里的 \(D\) 运行在实际热浴上，\(m\) 运行在实际梯度扩散上。

令 \(\|\cdot\|_{p,\ne x}\) 表示固定 \(h_x=s\) 后对其余无序的 \(L^p\) 范数。对每一有限 \(p\ge1\)，存在统一于 \(s\) 的 \(C_p\) 使
\[
 \|\kappa_m\|_{p,\ne x}
   +\|\kappa_S-2v_h\|_{p,\ne x}
   +\|(\kappa_C-2\tau)-4v_h\|_{p,\ne x}
                       \le C_p e^{-4|s|}.                              \tag{11}
\]
由 \(|\beta\sum_{j\sim x}\sigma_j|\le6\beta\)，放大后的热浴读数 \(e^{2|s|}[1-\operatorname{sgn}(s)D]\) 是一致有界的六点局部函数，在 \(s=0\) 取正号。条件于 \(h_x=s\) 的热浴时钟即控制其积分协方差，(10) 给中项。

对梯度扩散，将读数写作 \(F_s(U_x)=e^{2|s|}[1-\operatorname{sgn}(s)\tanh(s+U_x)]\)。有 \(|F_s(u)|\le2e^{2|u|}\)、\(|F_s'(u)|\le4e^{2|u|}\)。给定任何现场，\(U_x=(B\sigma)_x+\zeta_x\)，其中高斯方差 \(B_{xx}\) 固定、自旋项一致有界。将 \(u\) 截至 \([-a,a]\) 后，读数的 Lipschitz 范数至多 \(4e^{2a}\)，热 \(L^2\) 截尾误差至多 \(Ce^{-c a^2}\)。在时间 \(t\) 取 \(a=\sqrt{\ell(t)}\)。可逆自协方差非负，截后应用局部 Langevin 时钟界（对振幅和 Lipschitz 范数至多二次），尾部用 Cauchy–Schwarz。由此得
\[
  \sup_s\mathbb E_{\ne x}
   {\rm Cov}_h(F_s(U_x(0)),F_s(U_x(t)))\le C e^{-c'\ell(t)} .
\]
每份现场下自协方差介于零与一致的静态二阶矩之间，故其条件无序 \(L^p\) 范数也具有可积的时间上界。恢复放大因子给 (11) 的首项，(4) 给末项。特别地后验磁化的扩散系数在条件矩中与 \(v_h^2\) 同阶，原自旋及站点行超出 \(2\tau\) 的部分与 \(v_h\) 同阶。

## 随机扩散系数的下尾

三个下端点均可逼近。在同一个外场方差 \(\epsilon^2>0\) 下，概率的首个对数系数为
\[
\begin{aligned}
 \lim_{r\downarrow0}\frac{\log\mathbb P_g(\kappa_m\le r)}{\log^2(1/r)}
    &=-\frac1{32\epsilon^2},\\
 \lim_{r\downarrow0}\frac{\log\mathbb P_g(\kappa_S\le r)}{\log^2(1/r)}
  =\lim_{r\downarrow0}
       \frac{\log\mathbb P_g(\kappa_C-2\tau\le r)}{\log^2(1/r)}
    &=-\frac1{8\epsilon^2}.
\end{aligned}                                                           \tag{12}
\]
确实，(9) 给 \(c e^{-2|s|}\le v_h\le C e^{-2|s|}\) 且常数统一于其余现场。由 (4)、(10)、(11)，令 \((Z,a)\) 依次为 \((\kappa_m,4),(\kappa_S,2),(\kappa_C-2\tau,2)\)，则 \(Z\ge c e^{-a|s|}\) 几乎处处，\(\mathbb E_{\ne x} Z\le C e^{-a|s|}\)。在足够大的 \(|s|\) 上用条件 Markov 不等式，两侧得
\[
 \tfrac12\mathbb P\!\left(|h_x|\ge a^{-1}\log(2C/r)\right)
 \le\mathbb P_g(Z\le r)\le
 \mathbb P\!\left(|h_x|\ge a^{-1}\log(c/r)\right).
\]
一维 \(N(b_x,\epsilon^2)\) 尾部给出 (12)，固定的偏场 \(b_x\) 只影响低阶项。三种读数在各自下端点之上严格为正，且能以正概率任意接近下端点，故各自的扩散系数均有严格正的无序方差。由 (2)，对应单变量时间积分在单位宏观时长的四阶累积量趋于 \(3{\rm Var}_g(\kappa_f)>0\)。

## 钉住一个自旋后的系数

大正场的一阶常数也能用原过程识别。给定其余现场，令 \(\mu^+\) 为钉住 \(\sigma_x=+\) 的平衡态，令 \(U^+\) 在原 \(U\) 方程中将第 \(x\) 个后验磁化固定为 \(1\)，其余后验保持为 \(\tanh(h_i+U_i^+)\)。相应的平稳一时律为 \(U^+=B\sigma^++\zeta\)。热浴仅冻结 \(x\)，保留其余全部物理时钟。定义两项局部读数
\[
  F^+(U^+)=2e^{-2U_x^+},\qquad
  D^+(\sigma^+)=2e^{-2\beta\sum_{j\sim x}\sigma_j^+}.
\]
右边的 \(\kappa^+\) 各自用对应的钉点过程。固定 \(h_x=s\)，在每个 \(L^p_{\ne x}\) 中有
\[
 \begin{aligned}
 \lim_{s\to+\infty}e^{4s}\kappa_m &=\kappa^+_{F^+},\\
 \lim_{s\to+\infty}e^{4s}(\kappa_S-2v_h)
     &=2{\rm Var}_{\mu^+}(D^+)+\kappa^+_{D^+},\\
 \lim_{s\to+\infty}e^{2s}(\kappa_C-2\tau)&=16e^{-2\alpha},\qquad
 \lim_{s\to+\infty}e^{2s}\kappa_S=8e^{-2\alpha}.
 \end{aligned}                                                         \tag{13}
\]
第一项由 (4)、(9) 还有 \(\kappa^+_{F^+}\ge32e^{-4\alpha}/\tau>0\)。

证明时，平衡律 \(\mu_s\) 条件于正自旋就是同一份 \(\mu^+\)，故初始整份构形可同取，失败率至多 \(Ce^{-2s}\)。对热浴共用原时钟，长度 \(t\) 的路径可能在 \(x\) 更新出负号的概率至多 \(Ct e^{-2s}\)。对两条 \(U\) 扩散共用初始高斯及动态噪声。两漂移之差由 \(B\) 的行和乘各格点最大坐标差及迫使 \(x\) 取正的误差控制，而平稳下 \(\mathbb E_h[1-\tanh(s+U_x)]=1-M_h\le Ce^{-2s}\)。Gronwall 给任一固定时段的期望最大坐标差至多 \(C_t e^{-2s}\)。这些耦合也可从 \(\mu^+\) 和独立高斯直接启动钉点方程，有限时段收敛即传递平稳性与可逆性。对连续读数用一致指数矩，此时 \(F_s(U_x)\to2e^{-2U_x^+}\) 在固定时刻热 \(L^2\) 中成立。热浴放大读数则收敛到 \(D^+\)。两时刻协方差随之收敛，对时间积分使用 (11) 证明中的统一可积尾界，得到 (13) 的前两式。后两式由 \(e^{2s}v_h\to4e^{-2\alpha}\)、(4) 和 (11) 直接得到。

## 物理时间一的弱场四副本读数

下面取 \(\beta=\beta_c\)，撤去 (1)。给定任一现场，取两条独立平稳 Langevin 路径，记 \(\delta f_t=(f(z_t^1)-f(z_t^2))/\sqrt2\)。对每个 \(t>0\)，定义
\[
 Y_t^{12}=\tfrac12\,\delta m_t
             \left(\delta C_0+\delta C_t+\int_0^t\delta N_u\,du\right).
\]
它只读取站点行及组成 \(H_x\) 的近邻行，不必预先知道该现场的热均值。另取同场的两条独立路径形成 \(Y_t^{34}\)。对任意有限盒、场强、观察时长，乃至固定 \(R\) 先作热力学极限，都有
\[
 \mathbb E_h Y_t^{12}=v_h,\qquad
 {\rm Cov}_{\rm ann}(Y_t^{12},Y_t^{34})={\rm Var}_g(v_h).             \tag{14}
\]
因为两副本差的二点内积等于单副本中心化内积，积分项的条件均值在乘 \(\tfrac12\) 前为
\(\int_0^t\langle\bar m,P_{t-u}A\bar C\rangle_hdu
=v_h-\langle\bar m,P_t\bar C\rangle_h\)。两端点各给
\(\langle\bar m,P_t\bar C\rangle_h\) 和 \(v_h\)。第二式使用给定现场的两对副本独立。这个端点校正使任意固定物理时间都测出相同的热方差起伏。

令随机场只施加在 \(Q_R=[-R,R]^3\cap\mathbb Z^3\)，格内 \(h_y=\epsilon_R g_y\)，格外为零。令 \(\mu_0\) 为原临界无限自由态，每个 \(R\) 使用其准确的有限支撑倾斜 \(\mu_h\)。取 \(x=0\)，\(G(y)=\mu_0(\sigma_0\sigma_y)\)，\(\chi_R=\sum_{Q_R}G\)，\(B_R=\sum_{Q_R}G^2\)。在 \(\epsilon_R^2=q/\chi_R\)、任一固定 \(q>0\) 下，有
\[
 c_q\epsilon_R^4\log R
 \ \le\ {\rm Cov}_{\rm ann}(Y_1^{12},Y_1^{34})
 \ \le\ C\epsilon_R^4 B_R^2 .                                         \tag{15}
\]
下界以原临界泡图在未改温的三维格上发散为输入。两侧均是实际上述四条平稳路径在时长一的协方差。[Duminil–Copin–Panis 定理 1.8、备注 1.9](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=7)

先证明小场对少数格点联合矩的统一误差。设 \(f\) 的绝对值至多一，至多读取 \(Q_R\) 内三个格点，其集合为 \(D\)。给定 \(\sigma_z=\pm\) 作单调耦合，两份 \(f\) 值只可能在至少一个读数自旋不同的时候改变。于是
\[
 |\partial_{h_z}\mu_h(f)|\le\sum_{i\in D}{\rm Cov}_h(\sigma_i,\sigma_z)
                         \le\sum_{i\in D}G(i-z).
\]
最后用了任意带符号现场的逐项相关比较。对任意 \(0\le u\le\epsilon_R^2\)，暂取 \(h_y=\sqrt u\,g_y\)。无序 Poincaré 界给 \({\rm Var}_g(\mu_h f)\le C u B_{2R}\)。特别地由整体翻转，\(\mathbb E_g M_z=0\)，于是 \(\|M_z\|_{L^2(g)}\le\sqrt{u B_{2R}}\)。[Ding–Song–Sun 的外场相关不等式](https://arxiv.org/abs/2107.09243)

高斯分部积分及 \(\sigma_z^2=1\) 给
\[
 \partial_u\mathbb E_g\mu_h(f)
  =\tfrac12\sum_{z\in Q_R}\mathbb E_g\partial_{h_z}^2\mu_h(f)
  =-\sum_{z\in Q_R}\mathbb E_g[M_z\,{\rm Cov}_h(f,\sigma_z)] .
\]
绝对值至多 \(C\sqrt{uB_{2R}}\,\chi_{2R}\)。积分至 \(u=q/\chi_R\)，使用 \(\chi_{2R}\le C\chi_R\)，加上上述无序标准差，得
\[
 \|\mu_h(f)-\mu_0(f)\|_{L^2(g)}
     \le C(1+q)\epsilon_R\sqrt{B_{2R}}\le C_q\chi_R^{-1/4}.            \tag{16}
\]
最后用 \(G(y)\le C/(1+|y|)\) 将泡和分在半径 \(\sqrt{\chi_R}\) 的内外。内和至多 \(C\sqrt{\chi_R}\)，外和至多 \(C\chi_{2R}/\sqrt{\chi_R}\)。易感率定倍比较可直接从 MMS 的轴向夹持及轴向单调性得到。整个估计统一于 \(D\) 内三点的位置。对 \(M_0\) 本身，基于同一梯度界的高斯集中给 \(\|M_0\|_{L^4(g)}\le C\epsilon_R\sqrt{B_R}\)。这就给出 (15) 的上界。[红外界及 MMS 双侧轴向比较](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=3)

对任意 \(S\subset Q_R\)，将 \(v_h\) 投影到 \(g_y g_z-\mathbf1_{y=z}\) 张成的二阶高斯混沌，得到
\[
 \frac{{\rm Var}_g(v_h)}{\epsilon_R^4}\ge
   \tfrac12\sum_{y,z\in S}
       \big(\mathbb E_g\partial_{h_y}\partial_{h_z}v_h\big)^2 .
                                                                            \tag{17}
\]
二阶导数等于 \(-2G_h(0,y)G_h(0,z)-2M_0\,\mu_h(\sigma_0;\sigma_y;\sigma_z)\)，其中 \(G_h\) 是热连通二点，括号内三项为三阶累积量。由 (16) 及有界性，矩阵每项与 \(-2G(y)G(z)\) 的差至多 \(C_q\chi_R^{-1/4}\)。取 \(S=Q_n,\ n=\lfloor\chi_R^{1/16}\rfloor\)。误差的 Hilbert–Schmidt 范数至多 \(C_q n^3\chi_R^{-1/4}=o(1)\)，纯矩阵的范数为 \(2B_n\)。三维 \(B_n\ge c\sqrt{\log n}\)，而 \(\chi_R\ge cR\) 由临界 Simon–Lieb 下界即得。与 (14)、(17) 合用便证 (15)。若只对有限固定集合 \(S\) 施加噪声而其余场为零，原磁化在各阶 \(L^p\) 中展开为 \(M_0=\epsilon\sum_{y\in S}G(y)g_y+O_{S,p}(\epsilon^3)\)。场反演对称消去二阶项，三阶导数由有界自旋累积量控制。此时 \(\epsilon^{-4}{\rm Var}_g(v_h)\to2(\sum_{y\in S}G(y)^2)^2\)，检验了 (17) 的系数。

## 增长自由盒的单路径读数

若物理体积就取 \(Q_R\) 而非先作热力学极限，设 \(\epsilon_R\downarrow0\)。对于每个固定有限 \(S\) 和固定读数窗口，随机场下的局部自旋律在无序概率中趋于纯临界律。事实上，先以半径 \(L\) 的固定盒及极端自旋壁夹住所读自旋。固定 \(L\) 令 \(R\) 增大，盒内的弱场一起趋零，再令 \(L\) 增大。临界自发磁化为零使两份零场极端壁的有序耦合在固定窗口一致的概率趋一，局部乘积也随之收敛。故 (17) 的任意固定子矩阵趋于 \(-2G|_S\otimes G|_S\)。由临界泡图发散，直接得到
\[
 \epsilon_R^{-4}{\rm Cov}_{\rm ann}(Y_1^{12},Y_1^{34})
 =\epsilon_R^{-4}{\rm Var}_g(v_h)\longrightarrow+\infty .             \tag{18}
\]
这条增长自由盒结论容许任意 \(\epsilon_R\downarrow0\)。式 (15) 的显式对数使用的是每个 \(R\) 先耗竭物理体积后的纯二点。[三维临界自发磁化连续性](https://doi.org/10.1007/s00220-014-2093-y)

同一真实有限盒还可以用 (7) 的单条、长时间中心化记录。令 \(0<\gamma_R\le1\) 为对所有现场一致的 Langevin 谱隙下界，\(K_{h,T}(f,g)=\mathbb E_h[X_T^f(1)X_T^g(1)]\)。则
\[
 \left|{\rm Cum}_{\rm ann}(X_T^m,X_T^m,X_T^N,X_T^N)
                      -8{\rm Var}_g(v_h)\right|
                    \le \frac{C}{T\gamma_R^3},                         \tag{19}
\]
此处各时间积分均在 \(u=1\) 读出。为证此式，将四个时间按先后排列，沿最大间隙 \(d\) 分成两个时间块。给定两块的最近端点，Markov 性将块乘积的协方差化为半群内积。各块乘积的 \(L^2\) 范数由一致的单时刻高阶矩控制，于是其绝对值至多 \(Ce^{-\gamma_R d}\)。将此用于热四阶累积量，块内配对相消，每个跨块配对都含一个至少跨 \(d\) 的二点项。因此该累积量绝对值也至多 \(Ce^{-\gamma_R d}\)。对三个非负时隙积分给 \(C\gamma_R^{-3}\)，首个时刻积分至多 \(T\)，四次归一化共为 \(T^{-2}\)。

无序全累积量还加上 \({\rm Cov}_g(K_{h,T}(m,m),K_{h,T}(N,N))+2{\rm Var}_g(K_{h,T}(m,N))\)。(6) 给 \(K_{h,T}(N,N)=2\tau+O(T^{-1})\)、\(K_{h,T}(m,N)=2v_h+O((T\gamma_R)^{-1})\)。后者本身一致有界，\(K_{h,T}(m,m)\le C/\gamma_R\)。代入即得 (19)。切宽与提升的型比较容许 \(\gamma_R^{-1}\le C R^3 e^{C R^2}\)。在 \(\epsilon_R^2=q/\chi_R\) 时选 \(T_R=e^{K R^2}\) 及足够大的固定 \(K\)，就有 \(T_R\gamma_R^3\epsilon_R^4\to\infty\)。故 (18) 所给发散也发生在单条实际路径的混合四阶累积量除以 \(\epsilon_R^4\) 后。四副本的 (14) 只需物理时间一。[任意现场切宽界](cavity-clock.md) · [Langevin 逆隙比较](lattice-langevin.md)

强场布朗混合中的随机系数来自一次实验内始终保留的现场。弱场 (15)、(18) 在 \(\epsilon_R^{-4}\) 放大后测出同一现场所带来的局部热方差起伏。原问题要求的是零外场下方差归一化空间磁化的四阶缺口，以上结果尚未给出这项下界。[原问题](../input/problem.md)

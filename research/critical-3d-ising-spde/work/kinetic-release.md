# 带真实惯性动量的竖键撤场与磁化投影

2026-11-30，作者推导。给原格点及键的每个连续坐标配上独立标准 Maxwell 动量，再撤去双层制备的全部竖键。路径时间反演的相对熵起始于二阶时间，完整相空间的熵耗散起始于三阶时间；纯 Hamilton 流始终保留完整初熵。任意摩擦下，真实制备在 \(\sqrt{J_R}\,R^\epsilon\) 的物理时间内只可能损失趋零比例的信息。对原平衡磁化另有一个可实测的动力检验：仅以其方差和 Maxwell 动量校准的单谐振子，在所有摩擦尺度上都预测了早于真实磁化的衰减。

## 真实释放和动量反演

先取有限自由盒。对原连续坐标 \(q\) 用势 \(U(q)=|q|^2/2-\sum_x\log[2\cosh(\ell_x\cdot q)]\)。两层都演化时取两个原势之和，只运行一层时将第二层固定。增加的实际过程为
\[
  dq_t=p_t\,dt,\qquad
  dp_t=-\nabla U(q_t)\,dt-\zeta p_t\,dt+\sqrt{2\zeta}\,dW_t,\quad \zeta\ge0 .
 \tag{1}
\]
原平衡态 \(\pi=\rho(dq)N(dp)\)，可动的 \(p\) 均独立。积分掉物理竖边后，制备 \(\nu=f_0\pi\) 的 \(f_0=e^\Phi/Z\) 只依赖位置，除去常数其完整对数似然为
\[
    \Phi(q,\tilde q)=\sum_i\log[1+\tanh(\gamma w_i)
                           m_i(q)m_i(\tilde q)],\qquad
    m_i(q)=\tanh(\ell_i\cdot q),\quad w_i=a_i/(Ga)_i .
 \tag{2}
\]
固定层实验中可先条件于第二层位置，并最终按其制备边际平均。下文涉及的 \(\nabla\Phi\) 只在可动坐标取梯度。固定提升系数和 \(0<\gamma_-\le\gamma\le\gamma_+<\infty\)。在本单元 \(p_*<3/2\) 的严格记录上，\(J=J_R=\chi_R^2/R^3\)，有 \(\sum_iw_i^2\asymp J^{-1}\)，\(\|\nabla\Phi\|_\infty^2\le C/J\)。[原连续提升](lattice-langevin.md) · [真实制备似然和梯度](vertical-release.md)

记 \(P_t\) 为 (1) 的释放半群，\(A=p\cdot\nabla_q-\nabla U\cdot\nabla_p,\ S=\zeta(\Delta_p-p\cdot\nabla_p)\)，\(L=A+S\)。在 \(L^2(\pi)\) 中 \(L^\dagger=-A+S=\mathcal R L\mathcal R\)，\(\mathcal R(q,p)=(q,-p)\)。以 \({\bf P}_\nu^\sharp\) 表示将同一制备起步的轨迹倒序并翻转所有动量。令 \(f_t=P_t^\dagger f_0\)，\(H_t=\operatorname{Ent}_\pi(f_t)\)，\(H_t^q=\operatorname{Ent}_\rho(\mathbb E_\pi[f_t\mid q])\)。则
\[
 \begin{aligned}
 K_t:={\rm KL}({\bf P}^{[0,t]}_\nu\Vert{\bf P}^{\sharp,[0,t]}_\nu)
      &=\mathbb E_\nu[\Phi(q_0)-\Phi(q_t)],\\
 H_0-H_t &= K_t-{\rm KL}(\nu_t\Vert\nu)
          =\zeta\int_0^t\mathbb E_{\nu_s}|\nabla_p\log f_s|^2\,ds,\\
 H_0-H_t^q&=K_t-{\rm KL}(\nu_t^q\Vert\nu^q)
          =H_0-H_t+\mathbb E_{\nu_t^q}{\rm KL}(\nu_t(dp\mid q)\Vert N).
 \end{aligned}                                                          \tag{3}
\]
第一式由原平稳路径的物理反演不变性及 \(f_0\circ\mathcal R=f_0\) 得到。第二式中 Hamilton 部分关于 \(\pi\) 反对称，对熵导数没有贡献。最后一式是相对熵链式法则。特别在 \(\zeta=0\)，所有时间都有 \(H_t=H_0\)，位置仍可向动量转移信息。(1) 属于二阶扩散提升；下文各界直接针对这些读数及制备。[Eberle–Lörler 的二阶提升](https://arxiv.org/abs/2402.05041)

## 起始时刻的两个熵

设 \(k_\zeta(v)=(1-e^{-\zeta v})/\zeta\)，\(k_0(v)=v\)，\(I_\Phi=\nu|\nabla\Phi|^2\)。存在固定 \(t_0>0\)，对 \(0<t\le t_0\) 有
\[
 \begin{aligned}
 I_\Phi&\asymp 1/J,\\
 K_t&= I_\Phi\left(\int_0^t k_\zeta(v)\,dv\right)[1+O(t^2)],\\
 H_0-H_t&=\zeta I_\Phi\left(\int_0^t k_\zeta(v)^2\,dv\right)[1+O(t^2)] .
 \end{aligned}                                                          \tag{4}
\]
误差及比较常数对外盒和摩擦一致。若 \(\zeta t\to0\)，两个主项分别为 \(t^2 I_\Phi/2\) 和 \(\zeta t^3 I_\Phi/3\)。若 \(\zeta t\to\infty\) 且 \(t\to0\)，二者的主项均为 \(t I_\Phi/\zeta\)。

先证 \(I_\Phi\) 的下界。每个独立格点行只出现于一个 \(m_i(q)\)，因此其梯度平方至少是 \(c w_i^2(1-m_i(q)^2)^2m_i(\tilde q)^2\)。在实际制备中给定全部物理自旋，原行坐标在两层分别为独立单位高斯加各自的有界逐行均值。在每个相关格点，\(\ell_i\cdot q\) 的条件方差介于两个固定正常数之间。因此 \(1-m_i(q)^2\) 和 \(|m_i(\tilde q)|\) 同时超过某固定正数的概率有一致下界。求和得所需估计。

为证时间展开，持续保持制备的动力在 (1) 的动量漂移中多出 \(\nabla\Phi\)。用它对保持制备和释放半群作一次 Duhamel 比较，得 \(K_t=\int_0^t\nu[\nabla\Phi\cdot\nabla_p P_v\Phi]\,dv\)。令 \(D_v=\partial q_v/\partial p_0\) 为原释放轨迹的初始动量导数，则
\[
      D_v=k_\zeta(v)I-\int_0^v k_\zeta(v-s)\nabla^2 U(q_s)D_s\,ds .
\]
\(\|\nabla^2 U\|\) 对盒一致有界，\(k_\zeta\) 递增且 \(k_\zeta(v)\le v\)，所以 \(D_v=k_\zeta(v)[I+O_{\rm op}(v^2)]\)。反向过程用同一估计，其首项符号为负。

写 \(g=\nabla\Phi\)。其各局部项在两次求导以内逐项由 \(Cw_i\) 上界，每个行只涉及固定数目的局部项。释放后每一相关行 \(y\) 都有 \(\mathbb E_\nu|q_y(v)-q_y(0)|^4\le C v^4\)，且 \(\|\mathbb E[q_y(v)-q_y(0)\mid q_0]\|_2\le C v^2\)。为看出对 \(\zeta\) 的一致性，解动量线性摩擦项后，位置差含 \(k_\zeta(v)p_0+\sqrt{2\zeta}\int_0^v k_\zeta(v-s)dW_s\)，其逐行方差 \(2\int_0^v k_\zeta(s)ds\le v^2\)，条件于初始位置时均值为零。余项是 \(-\int k_\zeta\nabla U\,ds\)，而逐行的 \(\nabla_y U=q_y+O(1)\)。初始高斯混合有统一逐行四阶矩，积分不等式给短时同样的矩界。于是局部 Taylor 公式和 \(\sum_iw_i^2=O(1/J)\) 给
\[
    \mathbb E_\nu|g(q_v)-g(q_0)|^2\le C v^2/J,\qquad
    \|\mathbb E[g(q_v)-g(q_0)\mid q_0]\|_2\le C v^2/\sqrt J .
\]
将 \(\nabla_p P_v\Phi=\mathbb E[D_v^{\mathsf T}g(q_v)\mid q_0,p_0]\) 代入前述 Duhamel 公式，得 (4) 的第二式。

对最后一式，给反向半群的 \(f_v=P_v^\dagger e^\Phi/Z\) 对初始动量求导。除以 \(f_v\) 后即为反向路径终点由 \(e^\Phi\) 加权的条件均值。按 \(\nu_v\) 抽其起点，反向终点就是相应正向制备轨迹的初态。因此 \(\nabla_p\log f_v(q_v,p_v)\) 在 \(L^2(\nu)\) 路径空间内与 \(-k_\zeta(v)\mathbb E_\nu[g(q_0)\mid q_v,p_v]\) 相差至多 \(C k_\zeta(v) v^2/\sqrt J\)。条件投影损失至多 \(\mathbb E_\nu|g(q_v)-g(q_0)|^2\)，所以该条件均值的范数平方为 \(I_\Phi+O(v^2/J)\)。积分 (3) 的真正动量 Fisher 信息即完成 (4)。各式可先对有限盒的光滑有界截断推导，利用有界 Hessian、局部梯度及高斯矩去除截断。

## 弹道传播和完整似然的时窗

若 \(F\) 是原平衡态中的位置读数，\(\|\nabla F\|_\infty\le l\)，置 \(U_\zeta(t)=\min(t^2,t/\zeta)\)，其中 \(\zeta=0\) 取 \(t^2\)。则
\[
 \mathbb E_\pi e^{\theta |F(q_t)-F(q_0)|}
                 \le 2\exp[C\theta^2 l^2 U_\zeta(t)] .
 \tag{5}
\]
第一个时间界来自 \(F(q_t)-F(q_0)=\int p_v\cdot\nabla F(q_v)\,dv\)，对时间用 Jensen，每个平稳时刻 \(p_v\) 是独立于 \(q_v\) 的 Maxwell 高斯。第二个时间界用 \(G=p\cdot\nabla F(q)\)。在同一原平衡路径上，正向和普通倒序（动量标签暂保持原样）的生成元分别为 \(A+S,-A+S\)。两份 Dynkin 鞅之和等于 \(-2\int SG\,dv=2\zeta\int G\,dv\)，各自的可预测平方变差至多 \(2\zeta t l^2\)。指数鞅与 Schwarz 给出 (5)。可先截断 \(G\) 再用 Maxwell 矩；对 \(\zeta=0\) 只需第一项。这一步保留动量过程的实际时间。

取二点包络指数 \(p_*<p_{\rm s}<3/2\)，写 \(b=3/2-p_{\rm s}\)。只要
\[
      0<\epsilon<\frac{b}{2(3+b)},\qquad
      0<\alpha<\frac14\!\left[\frac b2-(3+b)\epsilon\right],
\]
则所有摩擦 \(\zeta\ge0\) 同时有
\[
     \sup_{t\le\sqrt J R^\epsilon} K_t/H_0\le C R^{-\alpha}.          \tag{6}
\]
由 (3)，位置边际和完整相空间的初熵都至多损失同一比例。这里也可仅释放第一层，对平均条件初熵使用同一界。

为证 (6)，使用[原时间增量的孤格计数 (3)–(5)](release-increment.md)，时间比较改用 (1) 的物理传播。围绕被标记的格点留固定倍数的宽度 \(\ell\)，仅在这些区域的并集内运行原惯性流，外部行固定。给定外部，互不相连的分量独立且条件平稳；一枚独占分量的两时刻似然差均值为零。将完整与局部动力学的内域初态、布朗运动耦合。边界第一次影响内域的非线性力逐行有界，因为每个 \(\tanh\) 都有界。后续每传一步使用力的一致局部 Lipschitz 界。积分位置方程的核 \(k_\zeta(v)\le\min(v,1/\zeta)\) 使相隔 \(m\) 步的影响受以下两个阶乘尾的较小者控制，
\[
       \sum_{j\ge m}\frac{(Ct)^{2j}}{(2j)!},\qquad
       \sum_{j\ge m}\frac{(Ct/\zeta)^j}{j!}.
\]
线性逐行位置力可计入原地步，改变固定的空间步数常数。故当 \(\ell\ge C_0[t/(1+\zeta)+n\log R]\) 时，孤格误差可取 \(e^{-c\ell}\)，足以支付 \(2n\) 枚标号的所有粗权。完全由原流的弹道锥给出此比较。无孤格的项仍有 \(2n\) 阶矩根上界 \(C n^{3/2}(\ell/R)^b\)，因为 (2) 在单时刻的格内范数满足原文 (9) 所用的 Wick 比较及局部 \(O(w_i^2)\) 误差。

令 \(n=\lceil R^\eta\rceil\)，取 \(2\epsilon+2\alpha<\eta\) 及 \(3\eta/2+\alpha<b(1/2-\epsilon)\)，并取 \(\ell=C_0[\sqrt J R^\epsilon+n\log R]\) 的上整。由 \(J\le CR\) 可得 \(\|\Phi_t-\Phi_0\|_{2n}\le R^{-\alpha'}\)，其中 \(\alpha'>\alpha\)。超出 \(R^{-\alpha}\) 的概率因此至多为 \(e^{-c R^\eta\log R}\)。在该事件用 (5) 及 \(U_\zeta(t)/J\le R^{2\epsilon}\) 支付 \(e^{2R^\alpha|\Phi_t-\Phi_0|}\) 的成本，得 \(\mathbb E_\pi e^{R^\alpha|\Phi_t-\Phi_0|}\le C\)。真实路径只改变初态，用熵变分便得 (6)；冻结一层时完整初熵至多为条件初熵的两倍。所需初熵固定正下界沿用 (2) 的原连续制备。[连续制备熵及高阶矩 (8)–(9)](release-increment.md)

可按实际摩擦选择更宽的检验区间。若某固定 \(\kappa,\eta,\alpha>0\) 满足 \(\eta<1-\kappa,\ 3\eta/2+\alpha<b\kappa\)，且
\[
        t/(1+\zeta)+R^\eta\log R\le c R^{1-\kappa},\qquad
        U_\zeta(t)/J\le R^{\eta-2\alpha},
\]
同一证明给 \(K_t/H_0\le C R^{-\alpha}\)。空间锥和热浴成本在这里分别计算。目前这些上界提供的是最早可能消散的时间，指定的有摩擦竖键制备在更迟时刻是否实际丢失固定比例的熵仍未证明。

还可直接输入实测的制备初熵。在 (5) 中对变分参数最优化，得到 \(K_t/H_0\le C\sqrt{U_\zeta(t)/(JH_0)}\)，利用 \(H_0\ge c\) 支付因子 2。设 \(\eta_0>0\) 固定。凡完整熵或位置熵损失达到 \(\eta_0 H_0\)，都必须有
\[
          t\ge c_{\eta_0}\max\{\sqrt{JH_0},\,\zeta JH_0\}.            \tag{6a}
\]
普通制备的物理自旋联合初熵与 (2) 下的连续联合初熵只差 \(O(1/J)\)。对两者的共同自旋–连续提升用熵链式法则，损失是给定坐标时各对自旋后验的相对熵之和。每一对在其独立参考后验上加 \(\gamma w_i\sigma_i^1\sigma_i^2\)，由有界变量的方差积分给该熵至多 \(C w_i^2\)。所以也可以把已有的真实初熵量级代入 (6a)。

对于非常小的正摩擦，完整相空间还有一项不同的限制。令 \(M=\sup_q\|\nabla^2U(q)\|\)，\(r_\pm=(-\zeta\pm\sqrt{\zeta^2+4M})/2\)，\(b_{\zeta,M}(s)=(e^{r_+s}-e^{r_-s})/\sqrt{\zeta^2+4M}\)。在证明 (4) 的导数方程中用 \(M\) 上盖并迭代正卷积，得到全部时长的 \(\|\partial_p q_s\|\le b_{\zeta,M}(s)\)，反向过程相同。利用末端似然加权的条件梯度表示，\(\|\nabla_p\log f_s\|_\infty\le C b_{\zeta,M}(s)/\sqrt J\)。因此另有
\[
         H_0-H_t\le \frac{C\zeta}{J}\int_0^t b_{\zeta,M}(s)^2\,ds .   \tag{6b}
\]
在 \(\zeta\le1\) 的区域，它要求固定比例的完整耗散至少等到 \(c\log(1+JH_0/\zeta)\)；\(\zeta=0\) 的精确陈述已由 (3) 给出。两条不同的限制共同约束可以检验真正加速的摩擦区间。

## 方差校准的磁化振子

在一份原零场平衡动力学取 \(C=c_a\cdot q\)，\(\tau=|c_a|^2\)，\(v=\rho(C^2)=1+\tau\)，\(\omega^2=\tau/v\asymp\chi_R^{-1}\)，\(Y=C/\sqrt v\)。对任一中心位置观测 \(F\) 及任一位置代理 \(g\)，用 \(F-g\) 的两个时刻误差及 (5) 证明中的二阶矩版本，得
\[
 \mathbb E_\pi|F(q_t)-F(q_0)|^2
 \le C\inf_g\{\|F-g\|_2^2+U_\zeta(t)\|\nabla g\|_2^2\}
 = C\langle F,U_\zeta(t)H_{\rm od}(1+U_\zeta(t)H_{\rm od})^{-1}F\rangle .
 \tag{7}
\]
其中 \(H_{\rm od}=-\Delta+\nabla U\cdot\nabla\) 是同一势的正过阻尼生成元。二阶矩版本只用 \(\rho|\nabla g|^2\)：弹道项由平稳单时刻的 Maxwell 方差给出，摩擦项由前后向动量鞅的期望平方变差给出。密度逼近将其从光滑函数推广到位置 Dirichlet 型域。右侧是实际位置标量的谱读数。

由于 \(x/(1+x)\le1-e^{-x}\)，将 (7) 用于 \(Y\)，以既有的真实过阻尼磁化响应界上盖，就有
\[
   \mathbb E_\pi|Y(q_t)-Y(q_0)|^2
       \le C\min\!\left\{1,\frac{1+\chi_{\lceil C\sqrt{1+U_\zeta(t)}\rceil}}
                                  {\chi_R}\right\}.                    \tag{8}
\]
该空间输入先对无限自由态成立；每个 \(R,t\) 可先取充分大自由盒再用局部过程及位置型的穷竭。有限时间的惯性过程同样由前述阶乘空间尾逼近。[原连续磁化的空间响应 (1) 及其穷竭约定](langevin-memory.md)

令 \(t_R=\omega^{-1}+\zeta_R\omega^{-2}\)，允许 \(\zeta_R\) 趋零、固定或发散。总有 \(U_{\zeta_R}(t_R)\le4\omega^{-2}\)。因此在 \(\chi_r=o(r^2)\) 的空间输入下，\(\mathbb E_\pi[Y(q_{t_R})Y(q_0)]\to1\)。若使用本单元的 \(\chi_r\le Cr^2/(\log r)^{\varepsilon_0}\)，则任一使上述协方差至多 \(1/2\) 的时间都满足
\[
       t\ \ge\ c\max\!\left\{
           \sqrt{\chi_R}(\log\chi_R)^{\varepsilon_0/2},\
           \zeta_R\chi_R(\log\chi_R)^{\varepsilon_0}\right\}.          \tag{9}
\]
先由 (8) 及经典红外界得到 \(1+U_\zeta(t)\gtrsim\chi_R\)，再把对数幂代回 (8) 并解出两项。式 (9) 依赖该空间红外改进；本单元已记录其复核状态。[空间红外小量的推导](coulomb-rate.md) · [研究状态](../output/status.md)

该冻结可以在同一份噪声上分辨投影所丢失的力。取 \(s=\omega t,\ P^{\rm mag}=c_a\cdot p/\sqrt\tau,\ \lambda=\zeta/\omega\)，定义
\[
       \mathcal F(q)=\frac{\sqrt v}{\tau}\,c_a\cdot\nabla U(q)-Y(q).
\]
分部积分给 \(\rho(\mathcal F Y)=0\)，同时动量独立。精确投影方程为 \(dY=P^{\rm mag}ds\)，\(dP^{\rm mag}=-(Y+\mathcal F+\lambda P^{\rm mag})ds+\sqrt{2\lambda}\,dB_s\)，\(B\) 是物理布朗运动的相应投影。令 \(g_\lambda\) 解 \(g''+\lambda g'+g=0,\ g(0)=0,\ g'(0)=1\)，\(a_\lambda=g'_\lambda+\lambda g_\lambda\)。省去 \(\mathcal F\) 的振子预测磁化协方差 \(a_\lambda(s)\)。在 \(s_\lambda=1+\lambda\) 处，有对全部 \(\lambda\) 一致的 \(a_\lambda(s_\lambda)\le1-c\)。在 \(\lambda=0\) 此值为 \(\cos1\)；有限正摩擦的平稳高斯振子有严格非零的位移方差；\(\lambda\to\infty\) 时特征方程的两个根分别为 \(-1/\lambda+O(\lambda^{-3})\) 及 \(-\lambda+O(\lambda^{-1})\)，其值趋于 \(e^{-1}\)。连续性给固定间隙。

在同一时刻将真正投影方程积分，并使用 (8)，得
\[
 \int_0^{s_\lambda}g_\lambda(s_\lambda-r)\mathcal F(q_{r/\omega})\,dr
   =(a_\lambda(s_\lambda)-1)Y_0
       +g_\lambda(s_\lambda)P^{\rm mag}_0
       +\sqrt{2\lambda}\int_0^{s_\lambda}g_\lambda(s_\lambda-r)dB_r
       +o_{L^2}(1).                                                     \tag{10}
\]
特别地，这个经过时间滤波的真实余力同初磁化的配对至多为 \(-c+o(1)\)，虽然它同瞬时磁化的线性配对精确为零。因而在弱阻尼和强阻尼两端都已能检验同一具体的磁化投影。该结论只依赖两点响应及真实动力；原单层四阶缺口仍需额外的非线性估计。

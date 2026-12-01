# 钳住局部高斯网后读取原临界 Binder

在三维原临界 Ising 的局部高斯网中，给一枚真实格点加一个固定弹簧。其二阶方差低于一的固定量等价于原宏观 Binder 存在正子列，见 (23)。用原二点校准逐站质量后，方差差本身在每个尺度都与原缺口双向可比，见 (24)。若缺口趋零，(25) 给出仅凭该方差恢复原缺口的相对系数。该点的负四阶累积量在每个有限尺度都与原宏观 Binder 缺口双向可比。将弹簧分布在边长趋于无穷、只占原盒消失体积分数的子盒，所有弹簧的总力还能以趋一的相对精度恢复 Binder，即使原缺口很小。在真实局部高斯热流下将这份总力平均，读数的噪声与等待时间有精确关系。另有一个无尺度参数的临界制备。完全无体质量的最近邻高斯网只需一枚固定角弹簧即恢复原临界 Hubbard 联合，且移动其逆刚度对自旋施加精确的有限二次倾斜。

## 实际钳力的有限体公式

设高斯场位于边长 \(R_0\asymp R\)、体积 \(N=R_0^3\) 的自由立方 \(Q\)，包含原固定磁源的支撑。\(L\) 为无权 Neumann 格 Laplace 算子，\(K>0\) 为与尺度无关的刚度，\(m=N^{-1}\)。\(a_i=\varphi(i/R)/\sqrt{V_R}\ge0\)，\(Y=\sum_i a_iq_i\)，原零场方差为一，\(D_R=3-\mu Y^4\)。\(\mu\) 可以直接取无限体积临界自由态，所有新增自旋作用都只有有限支撑。记 \(X_i=a_iq_i\)。在原局部作用上加一组非负弹簧，
\[
 \frac K2 H^{\mathsf T}LH+\frac m2\|H\|^2-X^{\mathsf T}H
           +\frac12\sum_{i\in Q}\lambda_i(H_i-u)^2 .
                                                                    \tag{1}
\]
\(z=N^{-1}\sum H_i\)，\(\Lambda=\operatorname{diag}(\lambda_i)\)，\(\lambda=(\lambda_i)_i\)，\(\tau=\sum_i\lambda_i>0\)。这里保留每一条原自旋最近邻相互作用。无钳临界尺度上的局部场分解可直接采用同单元的局部高斯构造。下文的有钳结论使用精确有限矩阵。[局部网原稿 (1)–(4)](tilted-dipole-local-field.md) · [原题与归一](../input/problem.md) · [临界标量倾斜与普通场包络](sparse-tilt.md)

先取 \(u=0\)。记
\[
 C=(KL+mI+\Lambda)^{-1},\quad b=C\lambda,\quad w=1-b=m C\mathbf1,
 \quad S_A=\lambda^{\mathsf T}H,qquad Y_b=\sum_i a_i b_i q_i .
\]
\(C\) 的各元非负，因其为加吸收势的连续时间随机游走格林函数。特别 \(0\le b_i\le1\)。给定原自旋，\(H\sim N(CX,C)\)。对自旋积分前后的两个确切结果是
\[
 S_A=Y_b+\xi,\quad \xi\sim N(0,\lambda^{\mathsf T}C\lambda)
          \text{ 与全体自旋独立},\qquad
 d\mu_C\propto e^{X^{\mathsf T}CX/2}\,d\mu .                         \tag{2}
\]
所以 \(-\kappa_4(S_A)=-\kappa_{4,\mu_C}(Y_b)\)。\(\mu_C\) 在每个不同点对 \(ij\) 上恰比 \(\mu\) 增加非负耦合 \(a_i C_{ij}a_j\)。这使实际测量可直接用原铁磁矩比较。

设 \(F_i=\mu(q_iY)\)，并令 \(\delta_C=\max_i\sum_j C_{ij}a_j F_j\)。只要 \(\delta_C<1\)，即有无附加误差的双侧界
\[
       (\min_{a_i>0} b_i)^4D_R
         \ \le\ -\kappa_4(S_A)\ \le\ (1-\delta_C)^{-4}D_R .           \tag{3}
\]
下界来自负四点 Ursell 的逐键单调性及非负磁源。上界直接采用原相互作用插值 (4)–(6) 的未归一化估计。此处增键矩阵为 \(B=\operatorname{diag}(a)C\operatorname{diag}(a)\)，其条件 \(BG^q a\le\delta_C a\) 恰由显示的 \(\delta_C\) 定义满足，\(G^q\) 为原自旋二点。因此增加到强度 \(s\) 后的原源负四点至多 \((1-s\delta_C)^{-4}D_R\)，磁方差至多 \((1-s\delta_C)^{-1}\)。用 \(b_i\le1\) 即得 (3)。这里引入该旧结果的是实际钳点决定的 \(C\) 和磁腿 \(b\)。[原相互作用传递 (3)–(6)](interaction-interpolation.md) · [Ursell 单调性及勘误](https://arxiv.org/abs/2611.09151)

## 一个固定微观钳点

无钳的纯高斯协方差为
\[
        C_0=(KL+mI)^{-1}=\mathbf1\mathbf1^{\mathsf T}+G,
        \qquad G=(KL+mI)^{-1}\big(I-\mathbf1\mathbf1^{\mathsf T}/N\big).
\]
三维 Neumann 余弦基给 \(\sup_i G_{ii}\le C_3/K\)，从而各 \(|G_{ij}|\le C_3/K\)。具体地一枚本征函数的平方至多 \(8/N\)，非恒定特征值为 \(4\sum_{j=1}^3\sin^2(\pi k_j/(2R_0))\)，其倒数除以 \(N\) 后求和一致有界。[同一 Neumann 立方的流能量界](rotor-signed-ghost-spectrum.md)

取固定 \(K\) 使 \(C_3/K\le\gamma=1/16\)，在任意一枚站 \(x\) 加 \(\lambda_x=1\)，其余为零。令 \(g_x=G_{xx}\)。Sherman–Morrison 公式给
\[
 C_{ij}=1+G_{ij}-\frac{(1+G_{ix})(1+G_{xj})}{2+g_x},\qquad
 b_i=\frac{1+G_{ix}}{2+g_x}.
\]
因此 \(b_i\ge c=(1-\gamma)/(2+\gamma)>0\)，\(0\le C_{ij}\le t=1+\gamma-(1-\gamma)^2/(2+\gamma)<1\)。由于 \(\sum a_iF_i=1\)，\(\delta_C\le t\)。式 (3) 给
\[
             c^4D_R\le -\kappa_4(H_x)\le(1-t)^{-4}D_R .               \tag{4}
\]
这里的 \(H_x\) 是同一固定真实局部钳点的平衡读数。\(\operatorname{Var}H_x\) 也夹在两个与尺度无关的正常数之间，下界用 \(C_{xx}\)，上界用 (3) 证明中的磁方差比较。因此按钳点自己的真方差归一，亦保留两侧正常数。若只知道已有固定刚度的对角界，降低 \(\lambda_x\) 时须相应重算 \(t\)，不在 (4) 中交换两个尺度极限。

## 局部区域的容量与趋一的相对精度

令 \(\rho=\lambda/\tau\)，\(L_\lambda=\Lambda-\tau\rho\rho^{\mathsf T}\succeq0\)。在常数正交补上记 \(\widetilde G=(G^{-1}+L_\lambda)^{-1}\)，用零延至常数。先在 (1) 中去掉 \(z^2/2\) 这一项并暂不加自旋。把 \(H=z+\eta\) 的弹簧能量配方，就得到显式的高斯归一
\[
 \eta\sim N(0,\widetilde G),\qquad
 z=u-\rho^{\mathsf T}\eta+\xi/\sqrt\tau,\qquad
 s_A^2:=\operatorname{Var}z=\tau^{-1}+\rho^{\mathsf T}\widetilde G\rho ,
                                                                    \tag{5}
\]
\(\xi\sim N(0,1)\) 独立。这里 \(\rho^{\mathsf T}H=u+\xi/\sqrt\tau\) 与全体梯度独立。重新加入 \(z^2/2\) 即得 \(\bar w=N^{-1}\sum w_i=s_A^2/(1+s_A^2)\)。由 \(w=1-C_0\Lambda w\) 和 \(\sum\lambda_i w_i=1-\bar w\)，有
\[
          0\le w_i=\bar w-\sum_jG_{ij}\lambda_j w_j
                   \le \bar w+C/(K R_0).
\]
最后一步只用 \(G_{ij}\ge-C/(K R_0)\)。对 Neumann 热核，时间 \(0\le t\le R_0^2/K\) 逐点减去的平衡质量不多于 \(1/N\)。较大时间用余弦基求和，中心化热核绝对值至多 \((C/N)e^{-cKt/R_0^2}\)。在两段都乘 \(e^{-t/N}\) 积分即得该下界。

取 \(A\) 为边长 \(l\le cR_0\) 的一个局部立方，\(\lambda_i=\tau/|A|\) 于 \(A\) 内，在外为零，\(c>0\) 固定且充分小。此时
\[
                 s_A^2\asymp \frac1\tau+\frac1{Kl} .                   \tag{6}
\]
上界中 \(\widetilde G\preceq G\)，且 \(\rho^{\mathsf T}G\rho\le C/(Kl)\)。后式也可不用点态格林估计。从 \(A\) 的均匀律至全盒均匀律，用嵌套的自由立方逐次倍增。由 Neumann 谱隙，一段从边长 \(r\) 的小盒均匀荷到包含它的可比大盒均匀荷的最小流范数至多 \(C r^{-1/2}\)。沿所有尺度相加再平方给 \(C/l\)，至多多付一个末级定倍调整。盒靠边时可用边界截断的嵌套立方。这正是相同三维体窗的既有流估计。[体窗到全盒的最小流](ghost-noise-window-probe-flow.md)

下界已有 \(s_A^2\ge1/\tau\)。另一侧用常数模为一时的最小能量
\[
 (s_A^2)^{-1}=\inf_{\bar H=1}
      \left[K H^{\mathsf T}LH+m\sum(H_i-1)^2+\sum_i\lambda_i H_i^2\right].
\]
取 \(H=0\) 于 \(A\)，在宽度 \(l\) 内增至一，远处常值，再除以全盒均值以恢复一。梯度项不超过 \(CKl\)，质量项不超过 \(C\)，这证明 (6)（此处 \(K\) 为固定正大数）。

对原源有 \(a_iF_i\le C_\varphi/N\)，来自 \(V_R\asymp R^3\chi_R\) 和原二点在支撑窗的行和上界。所以 \(\delta_C\le C_\varphi\max_i w_i\)。令
\[
              r_A=\tau^{-1}+(Kl)^{-1}+(KR_0)^{-1}.
\]
当 \(r_A\) 足够小时，直接由 (3)、(5)–(6) 得到
\[
       \boxed{\displaystyle
          \left|\frac{-\kappa_4(S_A)}{D_R}-1\right|
                         \le C_\varphi r_A .}                          \tag{7}
\]
这是有限尺度的相对估计。可取固定站弹性常数、\(l\to\infty\)、\(l/R\to0\)，也可只让总钳强随 \(l\) 任意慢地增长。无需先把 \(D_R\) 从下隔离于零。

## 一个角弹簧恢复完全无质量的临界网

还可将 (1) 的体质量换成 \(\theta/N\)，其中 \(0\le\theta<1\) 固定，仅在一个真实角点 \(x\) 加强度 \(\lambda\) 的弹簧，靶值为零。对 \(\theta=0\)，连 \(N^{-1}\sum H_i^2\) 的体质量也全部撤去。记 \(G_\theta=(KL+\theta/N)^{-1}_\perp\) 为常数正交补的逆（常数上取零），\(g_\theta=(G_\theta)_{xx}\)。对物理盒平均 \(z=N^{-1}\sum H_i\)，精确配方得到
\[
 \begin{split}
  c&=\frac{\lambda}{1+\lambda g_\theta},\qquad
  f_i=1-c(G_\theta)_{ix},\qquad
  \widehat G=G_\theta-cG_\theta(\cdot,x)G_\theta(x,\cdot),\\
  H&=zf+\zeta,qquad
  d\Pi\ \propto\ e^{-(\theta+c)z^2/2+zY_f+X^{\mathsf T}\zeta}
          \,dz\,d\mu\,d\gamma_{\widehat G}(\zeta),\quad
                     Y_f=\sum a_i f_iq_i .
 \end{split}                                                          \tag{8}
\]
这里 \(\bar f=1\)，\(\zeta\) 为零均值横向**空间**构形，\(\gamma_{\widehat G}\) 是其零场高斯律。\(c\) 是接入弹簧后对物理平均实际施加的容量，可直接由局部刚度求得。使 \(c=1-\theta\) 只需
\[
               \lambda_R^*=\frac{1-\theta}{1-(1-\theta)g_\theta}.
                                                                         \tag{9}
\]
分母在上述固定大 \(K\) 下严格为正。在这份真局部网络中，\((q,z,H-zf)\) 的完整联合律与 \(e^{-z^2/2+zY}dz\,d\mu\) 归一后乘上独立 \(\gamma_{\widehat G}\) 的总变差趋零，且 (8) 中这两份未归一积分的比趋一。这里只比较在相同 Lebesgue 和高斯参考下的积分，纯高斯配方的确定行列式另计。

说明外形变化和横模输入。Neumann 谱给
\[
  \sum_i (G_\theta)_{ix}^2\le CR_0/K^2,\qquad
  \sum_i |(G_\theta)_{ix}|\le C R_0^2/K .
\]
前者由 \(N^{-1}\sum_{k\ne0}(K|k|^2/R_0^2)^{-2}\le C R_0/K^2\)，后者用 Cauchy。令 \(U=Y_f-Y\)。由 \(a_i F_i\le C/N\) 及有界正探针的格点方差归一，对每个实 \(z\)，
\[
 |\mu_{zY}U|\le C|z|/(KR_0),\qquad
 \operatorname{Var}_{\mu_h}U\le C/(K^2R_0^2)
\]
对第二式的任意实格点外场 \(h\) 成立。第一式沿 \(zY\) 用外场二点逐项零场上界求和。第二式对系数取绝对值，再用原二点在探针支撑窗的算子范数 \(O(\chi_R)\)、\(a_*^2\le C/(N\chi_R)\) 及上述列平方和。故在原标量临界联合律中 \(e^{zU}\to1\) 于每个所需固定的 \(L^p\)，因为给定 \(z\) 的平方指数损失至多 \(C_p z^2/(KR_0)\)，且 \(\sqrt{D_R}z^2\) 有固定正指数矩、\(R_0\sqrt{D_R}\to\infty\)。最后条件由 \(D_R\gtrsim\chi_R/R^3,\ \chi_R\gtrsim R^{4/3}\) 得到。[标量临界包络](sparse-tilt.md) · [原硬自旋下界及临界温度估计](thermal-window.md)

至于 \(e^{X^{\mathsf T}\zeta}\)，沿用原局部高斯构造中对 \(X^{\mathsf T}G_1X\) 的临界控制。该量的期望趋零且有需要的固定高阶指数矩。因 \(0\preceq\widehat G\preceq G_\theta\preceq(1+C/(KR_0))G_1\) 于横空间成立，条件高斯积分、再作 Hölder 即给同一结论。于是 (8) 相对于上述目标联合的密度趋一于 \(L^1\)，也可保留少量固定高矩余量。单钳调整完全保留原模型的全部微观自旋。[原局部网式 (3)–(4) 及指数矩](tilted-dipole-local-field.md)

\(\lambda\) 也可选成与尺度无关的常数。把 \(x\) 固定在各盒的同一个角，令
\[
  g_{\rm c}(K)=\frac2K\int_{[0,1]^3}
   \frac{\prod_{j=1}^3\cos^2(\pi u_j/2)}
        {\sum_{j=1}^3\sin^2(\pi u_j/2)}\,du .
\]
则 \(g_\theta=g_{\rm c}(K)+O(\log(2R_0)/(K R_0))\)。在无质量角点，余弦求和每个坐标的权为 \((2-\mathbf1_{k_j=0})\cos^2(\pi k_j/(2R_0))\)。原点小胞的积分是 \(O(1/(K R_0))\)，其余小胞用核的梯度 \(C/(K|u|^3)\) 得 \(O(\log(2R_0)/(K R_0))\)，坐标面的半权也在同一界内。加入 \(\theta/N\) 时谱逆改变量的对角至多 \(C\theta/(K^2R_0^2)\)。故以 \(g_{\rm c}(K)\) 代入 (9) 后，\(\theta+c-1=o(\sqrt{D_R})\)，(8) 只多出一个在目标联合律中趋一的因子 \(e^{-(\theta+c-1)z^2/2}\)。

特别地，一份**完全无体质量**的最近邻高斯网，配上一个固定角弹簧
\[
                         \lambda_\infty=\frac1{1-g_{\rm c}(K)}
\]
即实现原临界二次倾斜。选择固定大 \(K\) 后，全盒高斯能量只含每条边同一梯度系数和一枚与尺度无关的弹簧。式 (8) 还给出临界窗的位置。如果 \(\theta+c-1=O(\sqrt{D_R})\)，其系数足够小时只需把标量参考再乘 \(e^{-(\theta+c-1)z^2/2}\)，相同的联合比较仍成立。系数为 \(o(\sqrt{D_R})\) 时回到原临界参考。这里没有对更宽的微超临界窗作未经证明的尾部截断。

在这份常数角弹簧的临界网，物理端点的热导数直接给
\[
 -2\partial_\lambda\log Z(\lambda)=E H_x^2\asymp D_R^{-1/2},
 \qquad
 4\partial_\lambda^2\log Z(\lambda)=\operatorname{Var}(H_x^2)
                                    \asymp D_R^{-1}.                  \tag{10}
\]
在 (8) 的参考律中 \(f_x=1-cg_\theta\) 有一致正下界，\(\zeta_x\) 方差一致有界。标量密度在 \(D_R^{1/4}z\) 的任意固定有界区间有正下界、正指数平方矩有上界。因而 \(z^2\) 的方差也有同阶双边界，取两段分离的绝对值区间即可给下界。以上稍加强的矩比较将这些式子带回真实端点。若 \(D_R\) 沿一支不趋零，参考横模与常数模的卷积及相同正密度下界仍保证 (10) 的正常数下界。\(Z\) 在这里是 (1) 对原 Lebesgue 场的完整配分，求导时固定 \(K,\theta,a\) 及盒几何。

## 真局部力的时间读数及反向制备

回到单位体质量总和、同靶 \(u=0\) 的 (1)。在联合平衡中保持硬自旋不动，只让辅助场按原最近邻 Langevin 方程演化
\[
                     dH_t=-(C^{-1}H_t-X)dt+\sqrt2\,dW_t .
\]
这是对原联合 Gibbs 作一组真实条件更新。设 \(\overline S_{A,T}=T^{-1}\int_0^T\lambda^{\mathsf T}H_t\,dt\)。给定硬自旋，它是均值 \(Y_b\) 的高斯变量，剩余高斯噪声独立于自旋，且
\[
   \operatorname{Var}(\overline S_{A,T}\mid q)
       \le\frac2T\lambda^{\mathsf T}C^2\lambda
       =\frac2T\sum_i b_i^2\le\frac{2N}{T}.                          \tag{11}
\]
等式前的上界来自条件协方差 \(\lambda^{\mathsf T}C e^{-tC^{-1}}\lambda\) 的时间积分。(7) 对每个 \(T>0\) 都适用于 \(-\kappa_4(\overline S_{A,T})\)。又由磁方差的同一微分比较及 \(1-Cr_A\le b_i\le1\)，\(\operatorname{Var}_{\mu_C}Y_b=1+O_\varphi(r_A)\)。在 \(T=N\) 已能用有界方差的真局部时间读数测原 Binder 的同阶量。若 \(T/N\to\infty\)，按其实际方差归一后的缺口与原 \(D_R\) 的相对误差为 \(O_\varphi(r_A+N/T)\)。

这个时间尺度也有可检验的限制。在同一受钳高斯动力的确定输入上加入均匀的测试力 \(h\mathbf1/N\)，两份场各从对应条件平衡起步。即使读取整个空间及整段路径，相对熵也精确为
\[
       h^2\left[\frac{\bar w}{2}+\frac{T}{4N}\right].
\]
前项为两高斯初态均值差的熵，后项为确定漂移差的 Girsanov 费用。因此在 \(r_A\to0\) 时，\(T=o(N)\) 的这个完整仪器也不能区分一个有界均匀力偏移。它针对确定测试力，没有预设原磁化只含空间常数模。若让硬自旋也按原联合平衡热浴活动，局部场的总和仍满足精确的 \(d(Nz)=(Y-z-S_A+\tau u)dt+\sqrt{2N}\,dB\)，而 (11) 的独立噪声结论使用冻结硬自旋的条件读法。

还可把硬自旋作为输出。令 \(Q_C=X^{\mathsf T}CX\ge0\)。平移全部 \(H_i\) 同一个 \(u\) 给两个适用于所有有限参数的 Ward 恒等式
\[
 \begin{split}
 \frac{Z_A(u)}{Z_A(0)}&=e^{-u^2/2}E_{A,0}e^{u(Y-z)},\\
 \log E_{A,0}e^{uS_A}
      &=(\tau-1)u^2/2+\log E_{A,0}e^{u(Y-z)} .                        \tag{12}
 \end{split}
\]
插入任意有界硬自旋函数也保持第二式在非对数指数矩层面的版本。当 \(\tau\ge1\)，在联合全硬自旋的意义下，\(S_A\) 和 \(Y-z\) 再加独立的 \(N(0,\tau-1)\) 同分布。特别所有三阶以上的力累积量都精确消去可随区域增长的高斯基底噪声。边界靶作准静态变化时，真实导数为 \(\partial_u\log Z_A=E_{A,u}(Y-z)=\sum_i\lambda_i E_{A,u}(H_i-u)\)。

在 (7) 的区域上，\(u=0\) 的硬自旋全律还在总变差中趋于原 \(\mu\)。为证，\(C=C_0-C_0\Lambda C\) 及上面的 Neumann 逐点下界给
\[
 0\le C_{ij}\le w_j+G_{ij}+C_1/(KR_0).
\]
故 \(E_\mu Q_C\le C_\varphi[r_A+K^{-1}\sqrt{R/\chi_R}]\)。其中非恒定核一项可对每行用 Cauchy、\(\sum_{j\in Q}\mu(q_iq_j)^2\le C\chi_R\)、\(\sum_jG_{ij}^2\le CR_0/K^2\)，以及 \(a_*^2\le C/(N\chi_R)\)。零场 Wick 上界逐项把 \(Q_C\) 的每阶矩上盖为相同自旋协方差的高斯平方型矩，因为 \(a_iC_{ij}a_j\ge0\)。该高斯平方型半正定且迹即 \(E_\mu Q_C\)，故在此迹趋零时，\(\|e^{Q_C/2}-1\|_{L^2(\mu)}\le C E_\mu Q_C\)。用 (2) 归一化即可。对于有界靶 \(u\)，实际自旋律还乘以 \(e^{uY_b}\)。其二阶矩由正源 Lee–Yang 界一致上盖。\(Y_b-Y\) 的带场方差至多 \(\|w\|_\infty^2\)，用真正逐项外场二点界对系数取绝对值即可。因而
\[
 \|\mu_{C,u}-\mu_{uY}\|_{\rm TV}
             \le C_{K,\varphi,u}[r_A+\sqrt{R/\chi_R}]\longrightarrow0 .
                                                                    \tag{13}
\]
将同一小体积钳区的靶平移至 \(u\)，完整配分的变化是
\[
    \log\frac{Z_A(u)}{Z_A(0)}
           =-\tfrac12(1-\bar w)u^2+\log E_{\mu_C}e^{uY_b}
           =-\tfrac12u^2+\log\mu e^{uY}+o(1).
\]
同一 \(L^2\) 估计与固定指数矩控制这里的母函数。对固定 \(u>0\)，既有实轴 Lee–Yang 界使 \(u^2/2-\log\mu e^{uY}\) 与 \(D_R\) 夹在只依 \(u\) 的两个正倍数之间。式 (7) 则在测四阶力时直接保留相对误差。[正磁源实轴缺陷包络](sparse-tilt.md)

钳制的同源读数也容许体质量和自旋耦合偏离临界。将 (1) 中的 \(m\) 改成 \(\theta/N\)，自旋耦合改成 \(-g X^{\mathsf T}H\)。对于 \(0\le\theta\le\Theta<\infty\) 和 \(g>0\)，有钳高斯矩阵仍严格正定，\(b=C\lambda=1-(\theta/N)C\mathbf1\)。由 (5) 的同一分解，\(N^{-2}\mathbf1^{\mathsf T}C\mathbf1=s_{A,\theta}^2/(1+\theta s_{A,\theta}^2)\)，其中 (6) 的上界一致适用。对 \(\theta>0\) 重用 \(w=1-C_{0,\theta}\Lambda w\)，其中 \(C_{0,\theta}=\theta^{-1}\mathbf1\mathbf1^{\mathsf T}+G_\theta\)，得 \(N^{-1}\sup_i\sum_j C_{ij}\le C_\Theta r_A\)。\(\theta=0\) 取连续极限。由 (3) 对实际增键 \(g^2 a_iC_{ij}a_j\) 比较，
\[
     \frac{-\kappa_4(S_A)}{g^4D_R}
             =1+O_{\Theta,\varphi}((\theta+g^2)r_A)
     \quad\text{当 }(\theta+g^2)r_A\text{ 充分小时}.                   \tag{14}
\]
在完全无质量情形，\(b\equiv1\) 精确成立。这个局部装置在裸零模偏超临界时仍能读原缺口，甚至允许 \(g^2=o(1/r_A)\)。

## 真实端口的钳制代价与多盒交接

本节先取无外钳、单位体质量总和的局部网。设 \(d=D_R\to0,\ \epsilon=(d/3)^{1/4}\)，写
\[
 \Delta_R(v)=v^2/2-\log\mu e^{vY},\qquad
 I_j=\int_{\mathbb R}e^{-j\Delta_R(v)}\,dv\asymp_j\epsilon^{-1}.
\]
任一真实端口 \(x\) 的磁耦合场边缘密度记为 \(p_R(v)\)。则对每个固定 \(A\)，
\[
 \sup_{|\epsilon v|\le A}|I_1p_R(v)e^{\Delta_R(v)}-1|\longrightarrow0,
 \qquad I_1p_R(v)\le C e^{-c\epsilon^2v^2}.                           \tag{15}
\]
这个逐端口密度估计允许比较本身趋零的接入概率。

具体地，令 \(Q_0=X^{\mathsf T}G X\)，\(d_x=(GX)_x\)。在给定 \(z,q\) 时，\(H_x\sim N(z+d_x,g_x)\)，且全部构形上一致有 \(|d_x|\le C R_0^2 a_*/K=o(1)\)。\(g_x=G_{xx}\) 夹在两个只依赖固定 \(K\) 的正常数之间，下界用非零模式的最大特征值不超过 \(12K+m\)。因此端口密度为
\[
 p_R(v)=\frac{1+o(1)}{I_1}
   \int e^{-\Delta_R(z)}
          E_{\mu_{zY}}[e^{Q_0/2}\,\phi_{g_x}(v-z-d_x)]\,dz ,
\]
其中 \(\phi_g\) 是方差 \(g\) 的正态密度。归一化误差和横场估计直接取原局部网的同条件结论，在 \(|\epsilon z|\le A\) 有 \(E_{\mu_{zY}}|e^{Q_0/2}-1|=o_A(1)\)，对所有 \(z\) 有 \(E_{\mu_{zY}}e^{Q_0/2}\le C_K e^{C_Kz^2/R}\)。标量包络与 \(1/R=o(\epsilon^2)\) 给卷积的全轴高斯上界。又 \(|\Delta_R'(z)|\le d|z|^3/6\)，所以在临界尺度任一固定紧窗，其有界位移带来的对数变化趋零。在上式先截 \(|v-z|\le M\) 再增大 \(M\)，即得 (15)。[局部网的正规化误差及横场指数估计](tilted-dipole-local-field.md) · [标量临界包络](sparse-tilt.md)

例如固定 \(u\) 与 \(\lambda>0\)，在无钳的实际平衡态 \(\Pi\) 有
\[
    \sqrt\lambda\,(\mu e^{Y^2/2})\,
         E_\Pi e^{-\lambda(H_x-u)^2/2}\longrightarrow1 .             \tag{16}
\]
这份真实单站弹簧的归一费用为 \(\tfrac14\log(1/d)+O_{K,\lambda,u}(1)\)。加入该弹簧后，\(z\) 的律在总变差上趋近 \(N(u,\lambda^{-1}+g_x)\)。确实上一积分中相对于 \(z\) 的钳因子在逐 \(z\) 有界区间趋近 \((1+\lambda g_x)^{-1/2}e^{-(z-u)^2/[2(\lambda^{-1}+g_x)]}\)。全轴有前述增长项乘 \(C e^{-c(z-u)^2}\) 的包络。若沿一列保有固定正的软钳归一因子，则 (16) 已排除这条序列上的 \(d\to0\)。

取固定 \(k\ge2\) 份同一来源的独立盒，每盒读取一个真端口 \(V_b\)。将它们按固定连接图 \(\Gamma\) 以真实弹簧 \(\frac12\sum_{ab}c_{ab}(V_a-V_b)^2\) 对接，\(c_{ab}>0\) 只在所取边上。\(L_\Gamma\) 为加权图 Laplace 算子，\(\mathcal T_\Gamma\) 为生成树边导纳连乘之和。相对于未对接盒的真实归一因子为
\[
   E\exp(-V^{\mathsf T}L_\Gamma V/2)
     =(1+o(1))\frac{(2\pi)^{(k-1)/2}}{\sqrt{\mathcal T_\Gamma}}
                            \frac{I_k}{I_1^k}\asymp d^{(k-1)/4}.        \tag{17}
\]
在对接后，真实端口平均 \(\bar V\) 与相对向量 \(V-\bar V\mathbf1\) 的联合律在总变差中趋近
\[
               I_k^{-1}e^{-k\Delta_R(v)}\,dv\ \otimes N_{\mathbf1^\perp}(0,L_\Gamma^{-1}).
\]
在此逆仅取常数正交补。证明时令 \(V=v\mathbf1+r\)，Jacobian 为 \(\sqrt k\)。在 \(|\epsilon v|,|r|\) 有界时，以 (15) 替换端口密度，再用临界窗内的有界位移估计得到 \(I_1^{-k}e^{-k\Delta_R(v)}\)。两个尾部用 (15) 及 \(e^{-r^{\mathsf T}L_\Gamma r/2}\) 截断，误差在上述主项的归一后也趋零。Kirchhoff 恒等式 \(\det' L_\Gamma=k\mathcal T_\Gamma\) 给出 (17) 的常数，所需接入强度在任一固定正紧区间内可一致变化。有限次真实盒间差分约束束缚每个相对模式，公共模式仍有 \(\epsilon^{-1}\) 的宽度。

两盒情形也能使用**同一份原无限临界自旋**和仅最近邻的高斯连接。对每个 \(R\)，把两份源窗平移到足够远的确定距离。临界自由自旋态的有限柱事件聚类，且每个有限符号记录有正质量，所以可使两窗的全部构形概率相对于独立乘积的误差一致为 \(o_R(1)\)。这里先固定 \(R\) 再择距离。具体地，在包围第一窗且不碰第二窗的大盒中，用正、负边界的单调耦合夹住条件律，两种极端颜色在第一窗发生不同的概率至多为各站边界磁化的和。固定第一窗后，这个和由三维原临界自发磁化的连续消失而趋零。其有限构形最小概率为正，故可使所需相对误差趋零。重新归一前的高斯积分均非负，保留该界。在相邻窗口或固定倍距并未作这样的独立假设。[三维临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

为在如此长的物理距离上仍只用固定 \(K\) 的原格近邻，给两端口各用一条最近邻边接入中间大自由立方的相对表面。中间仅有梯度高斯能量且无自旋耦合，保留端口处的两条接口边，其他高斯边界自由。对其内部实变量作 Dirichlet 高斯积分，扣除与两端值无关的行列式，留下真正有效弹簧。它的逆导纳等于两端各 \(1/K\) 加中间两点有效电阻。三维自由盒中两点有效电阻由两个 Neumann 格林对角的一致界上盖，所以全线导纳夹在两个只依赖 \(K\) 的正常数之间，与源窗分隔多远无关。(17) 因而适用于这一原自旋、物理近邻的两地交接。若第二盒改用不接自旋的正常 Neumann 高斯储槽（其端口方差为 \(1+g_y\)，场的靶均值为 \(u\)），单根接口弹簧 \(k\) 积去储槽后精确给 \(\lambda_{\rm eff}=(k^{-1}+1+g_y)^{-1}\) 的局部钳，归一常数与 \(u\) 无关。它正好接通 (16) 的单端口实验。

若两份高斯网在同一原自旋支撑上完全重叠且分别以 \(a_i/\sqrt2\) 耦合，在对应站点加任意强的差弹簧也可精确计算。取 \(H_\pm=(H^1\pm H^2)/\sqrt2\)。\(H_+\) 保留原无钳临界局域系统，\(H_-\) 成为与自旋和 \(H_+\) 独立的纯高斯网。由此即使读出全部层差，其本身也不能限制公共零模。固定角弹簧的临界方差、或 (4) 的真实正钳力缺口，在原模型无界序列上有尺度一致束缚或非零下界，仍需一项独立的三维估计。

## 仅改边界逆刚度的精确操作与真实记忆

在完全无质量的角网 \(\theta=0\) 中，还有不需渐近的失谐公式。以 \(H_x\) 和 \(H_i-H_x\) 为坐标，梯度能量只读差。给定自旋时角点条件律精确为 \(N(Y/\lambda,1/\lambda)\)，其余锚定差场的协方差是 \(G_{ij}-G_{ix}-G_{xj}+g_x\)，这里 \(G=(KL)^{-1}_\perp\)。所以自旋边际的完整未归一化权为
\[
 d\mu\,\exp\left\{\frac{\lambda^{-1}+g_x}{2}Y^2+
                    \frac12X^{\mathsf T}GX-Y(GX)_x\right\}.
                                                                    \tag{18}
\]
后两项在改变边界刚度时点态不动。任意两个正刚度的原物理盒有
\[
 \frac{\sqrt{\lambda_2}Z(\lambda_2)}{\sqrt{\lambda_1}Z(\lambda_1)}
   =E_{\lambda_1}\exp\!\left[\tfrac12(\lambda_2^{-1}-\lambda_1^{-1})Y^2\right].
                                                                    \tag{19}
\]
因而在已由 (8) 恢复原临界倾斜的基态起步，只移动单个角弹簧的逆刚度，就能对全体真实自旋施加精确的附加二次倾斜。对原 \(\mu\) 本身的复现窗口仍如 (8) 的尾部条件所述。

在这个固定临界角弹簧上让软场按单位迁移率原局部 Langevin 演化，原自旋可同时作任意保持该联合平衡的可逆单站热浴。在平稳时，物理平均 \(z\) 的 Dirichlet 能量恰为 \(1/N\)。由谱定理有 \(E[(z_t-z_0)^2]\le2t/N\)。式 (8) 及其固定矩比较又给 \(\sup_R E(H_x-f_xz)^2\le C_K\)，其中 \(f_x\) 有正常数上下界。因此
\[
   \frac{E[(H_x(t)-H_x(0))^2]}{\operatorname{Var}H_x}
                  \le C_{K,\varphi}(1+t/N)\sqrt{D_R}.                  \tag{20}
\]
这里沿用 (10) 的实际方差，两个时刻的横模只需用平稳二阶矩。若原磁化高斯化，则一枚物理角传感器必须把自己归一化的长时协方差保留至 \(o(N/\sqrt{D_R})\)，并在 \(cN/\sqrt{D_R}\) 至少保留固定正比例。反之若同一局部角读数在 \(O(N)\) 的物理龄内失去固定比例的自身方差，原 Binder 在该列有固定正下界。这是原联合局部动力的充分条件。目前未获得这一去相关时间上界。

## 单个钳点的二阶方差直接检验原缺口

取单位钳 \(\lambda_x=1\)，仍只在原硬自旋读取 \(X_i=a_iq_i\)。允许 Gaussian 网用给定非负的逐站质量 \(p_i\)，\(\sum_i p_i=1\)。真实作用就是 (1) 的质量项换为 \(\sum_i p_iH_i^2/2\)。原规定的均匀质量 \(p_i=1/N\) 以及只校准磁二点的 \(p_i=a_iF_i\) 均包括在内。令 \(G^q\) 为源窗内未倾斜真实自旋的协方差，\(C=(K L+\operatorname{diag}p+e_xe_x^{\mathsf T})^{-1}\)，\(b_i=C_{ix}\)。以协方差恰为 \(G^q\) 的中心高斯替换输入自旋，保持相同全部现场耦合和单位钳，在这个可计算参照中记角点（或一般站点）方差为 \(V_x^{\rm G}\)。有真正的有限盒比较
\[
    c_KD_R\le V_x^{\rm G}-\operatorname{Var}_{\rm true}H_x
                                    \le C_KD_R.                       \tag{21}
\]
常数对所有非负总质量一的 \(p\)、所有点 \(x\) 及体积一致。这里 \(K\) 取同一充分大常数。

先证本地纯网的上下界。在 \(H_i=v+\eta_i,\ v=H_x,\ \eta_x=0\) 中设
\(C_D=[(K L)_D+\operatorname{diag}(p)_D]^{-1}\)，其中 \(D\) 表示在 \(x\) 取 Dirichlet，延回全盒时 \(x\) 行列均为零。每个 \(C_D(i,i)\) 至多为从 \(i\) 至 \(x\) 的电阻，故不超过 \(\gamma=C_3'/K\)。各元均非负。令 \(r=C_D p,\ \alpha=p^{\mathsf T}C_Dp\)，高斯配方给
\[
 b_i=\frac{1-r_i}{2-\alpha},\qquad
 C_{ij}=C_D(i,j)+\frac{(1-r_i)(1-r_j)}{2-\alpha}.
\]
由 \(0\le r_i,\alpha\le\gamma\)，可取 \(c=(1-\gamma)/2,\ s_0=(1-\gamma)^2/2,\ t=\gamma+(2-\gamma)^{-1}<1\)，使 \(c\le b_i\le1,\ s_0\le C_{ij}\le t\)。

为证 (21)，写 \(B=\operatorname{diag}(a)C\operatorname{diag}(a)\)，\(a_b=(a_ib_i)_i\)，\(G_s\) 为向原自旋逐量增加 \(sB\) 时的协方差。令
\[
 Z_s=G^q(I-sBG^q)^{-1},\qquad E_s=Z_s-G_s .
\]
\(B_{ij}\le t a_i a_j,\ a^{\mathsf T}G^q a=1\) 保证 \(0\le s\le1\) 上高斯参照存在。角点的裸高斯噪声 \(C_{xx}\) 在两边相同，所以所求方差差恰为 \(a_b^{\mathsf T}E_1a_b\)。直接沿用既有的真实四点强迫 Riccati 方程及正比较。[原相互作用插值 (3)–(6)](interaction-interpolation.md)

具体地，令 \(\mathcal B_s=-\kappa_{4,s}\)，则
\[
 E'_s=Z_s B E_s+E_s B G_s+\tfrac12\sum_{ij}B_{ij}
                   \mathcal B_s(\cdot,\cdot,i,j).
\]
各核逐元非负，且 \(\mathcal B_s\ge\mathcal B_0\)。保留源积分、用 \(B_{ij}\ge s_0 a_i a_j,\ a_b\ge ca\)，立即有 \(a_b^{\mathsf T}E_1a_b\ge c^2s_0D_R/2\)。上界取 \(r(s)=a^{\mathsf T}E_s a\)。原式 (3) 用 \(\delta_C\le t\) 给 \(\mathcal B_s(a^{\otimes4})\le(1-st)^{-4}D_R\)，且 \(a^{\mathsf T}G_s a\le a^{\mathsf T}Z_sa\le(1-st)^{-1}\)。故
\[
 r'(s)\le\frac{2t}{1-st}r(s)+\frac{tD_R}{2(1-st)^4},\qquad
       a_b^{\mathsf T}E_1a_b\le r(1)\le\frac{tD_R}{2(1-t)^3}.
\]
两式都保留重复根。尽管硬态中的自旋自环只贡献常数，相同输入协方差的高斯参照仍包含其对角响应，原 Riccati 等式正好保持这一差异。

该 Gaussian 值可进一步消去。记 \(P_{ij}=a_iG^q_{ij}a_j,\ \pi_i=\sum_jP_{ij}=a_iF_i\)，\(\sum\pi_i=1\)。把参照中的高斯自旋积分，未加单位钳的精度恰为 \(K L+\operatorname{diag}p-P\)。其常数方向二次型为零。在 \(H_i=v+\eta_i,\ \eta_x=0\) 中，\(v\) 和 \(\eta\) 的交叉荷为 \(d_i=p_i-\pi_i\)。若 \(A_D=[K L+\operatorname{diag}p-P]_D\)，再作一次 Schur 消元即有
\[
           V_x^{\rm G}=\frac1{1-d_D^{\mathsf T}A_D^{-1}d_D}\ge1 .       \tag{22}
\]
给定 \(\eta_x=0\)，\(\eta^{\mathsf T}P\eta\le\sum\pi_i\eta_i^2\le\|\eta\|_\infty^2
\le C_3'\eta^{\mathsf T}L\eta\)，最后一式是原三维盒两点的电阻上界。故 \(A_D\succeq(K-C_3')L_D\)。由于 \(\sum_i d_i=0\)，只在 \(x\) 接地的最小流能量 \(d_D^{\mathsf T}L_D^{-1}d_D=d^{\mathsf T}L^+d\)。在规定的 \(p_i=1/N\) 下，\(\|d\|_2^2\le C_\varphi/N\)，由 Neumann 谱隙得 \(0\le V_x^{\rm G}-1\le C_\varphi/(K R_0)\)（充分大原盒）。于是原局部模型有
\[
        c_K D_R-C_\varphi/(K R_0)\le 1-E H_x^2\le C_KD_R.           \tag{23}
\]
所以只要一枚固定强度真钳点的普通二阶方差沿无界尺度低于一固定量，原题就有非高斯子列。原 \(D_R\) 若沿一列保有固定正量，(23) 也使同一钳点方差在该列低于一固定量。

若取 \(p_i=\pi_i\)，现场质量仍逐站局部、非负且不超过 \(C_\varphi/N\)，只使用原模型已有的磁二点。此时 \(\operatorname{diag}\pi-P\) 正好是导纳 \(P_{ij}\) 的图 Laplace 算子。高斯参照只剩梯度能与单个单位钳，\(V_x^{\rm G}=1\) 对每张有限图精确成立，(23) 成为
\[
                    c_KD_R\le1-E H_x^2\le C_KD_R .                    \tag{24}
\]
这个校准允许在任一有限尺度仅由一次真实本地方差读取原缺口的量级。尚缺的是在原三维临界模型的一串无界尺度上证明这里的方差与一保持固定距离。

## 一枚单位钳的相对标定

在 \(D_R\to0\) 的原尺度上，(4)、(21) 的常数还可分辨。写 \(g_x=[(KL+N^{-1}I)^{-1}_\perp]_{xx}\)，令 \(p_i=1/N\) 或 \(p_i=a_iF_i\)。两种质量都采用一枚单位钳。对同一真实端口有
\[
 \begin{split}
 \frac{-\kappa_4(H_x)}{D_R}&=1+O_{K,\varphi}(\sqrt{D_R}+\chi_R^{-1/7}),\\
 \frac{V_x^{\rm G}-E H_x^2}{D_R}
        &=\frac{1+g_x}{2}+O_{K,\varphi}(\sqrt{D_R}+\chi_R^{-1/7}).
 \end{split}                                                         \tag{25}
\]
特别对实际质量 \(p_i=a_iF_i\)，(25) 的第二行分子就是 \(1-E H_x^2\)。在趋零的情况下，单站二阶读数已恢复缺口的相对系数，无需对有小差别的两个高维协方差矩阵分别求逆。

记 \(b_*=(2+g_x)^{-1},\ t_*=1-b_*\)。若 \(i,j\) 分别离针大于 \(l\) 且互距大于 \(l\)，有 \(C_{ij}=t_*+O_K(l^{-1/2}+R_0^{-1})\)，离针大于 \(l\) 时 \(b_i=b_*+O_K(l^{-1/2}+R_0^{-1})\)。在均匀质量下先对中心化 Neumann 热核按无量纲时间 \(c l\) 拆分。前段游走要走到距离 \(l\) 外至少需要 \(l\) 次跳，取小固定 \(c\) 后其积分至多 \(C l e^{-c' l}\)，平衡项只付 \(Cl/N\)。后段的中心化格林对角由频率求和至多 \(C l^{-1/2}\)，用半正定性也上盖非对角的绝对值。代入单针 Sherman–Morrison 公式即得。[同一 Neumann 热核的分段估计](tilted-dipole-local-field.md)

在 \(p=\pi\) 时，先不加单位钳，用平均 \(z\) 和零均空间坐标配方。横逆 \(G_p=[KL+\operatorname{diag}p]_\perp^{-1}\) 于此表示压缩到该子空间后再求逆。因 \(\|\operatorname{diag}(p-1/N)\|\le C/N\)、原横逆范数 \(O(R_0^2/K)\)、每列平方和 \(O(R_0/K^2)\)，预解恒等式给 \(G_p-G=O_K(R_0^{-2})\) 逐元。\(r=p-\mathbf1/N\) 的范数至多 \(C/\sqrt N\)，所以 \(\|G_pr\|_\infty+|r^{\mathsf T}G_pr|=O_K(R_0^{-1})\)。无针的全协方差为 \(G_p+(1-G_pr)(1-G_pr)^{\mathsf T}/(1-r^{\mathsf T}G_pr)\)，与 \(G+\mathbf1\mathbf1^{\mathsf T}\) 逐元差 \(O_K(R_0^{-1})\)，再加一针也保留该误差。

以下积分仍用 (21) 的 \(B=\operatorname{diag}(a)C\operatorname{diag}(a)\) 和 \(s\in[0,1]\)。写 \(V_s=a^{\mathsf T}G_s a\)，\(V_s^{\rm G}=a^{\mathsf T}Z_sa\)，\(D_s=\mathcal B_s(a^{\otimes4})\)，\(\pi_i(s)=a_i(G_s a)_i\)。由之前的正比较，\(\pi_i(s)\le a_i(Z_s a)_i\le C a_i F_i\le C/N\)，\(1\le V_s\le V_s^{\rm G}\le C\)，\(D_R\le D_s\le C D_R\)。四根测度在近针点及邻近磁腿上只占很小的质量。对每一对指标（重合也允许）有
\[
     0\le\mathcal B_s(i,j,a,a)\le2(G_s a)_i(G_s a)_j ,
\]
因为两交叉磁腿与左边之差是非负的真键磁方差响应。故四根中某一腿距针至多 \(l\)，或某一指定两腿互距至多 \(l\) 时，其带磁源四根总量均至多 \(Cl^3/N\)。后一种直接求和上述两腿界，前一种先用 \(\mathcal B_s(i,a,a,a)\le2(G_sa)_i V_s\)。原硬下界 \(ND_R\gtrsim\chi_R\) 因而使这两个坏集即使相对于 \(D_R\) 也可忽略。取 \(l=\lfloor\chi_R^{2/7}\rfloor\)，局部核的好集误差与坏集相对权重都至多 \(C\chi_R^{-1/7}\)。记 \(\varepsilon_R=\chi_R^{-1/7}+\sqrt{D_R}\)。

旧耦合微分式现在给两条标量渐近方程
\[
       V_s'=t_* V_s^2+O(\varepsilon_R),\qquad
       D_s'=4t_* V_sD_s+O(\varepsilon_R D_R).
\]
第一式中两磁腿的 \(C_{ij}\) 可在好集换成 \(t_*\)，所扣的四磁腿项至多 \(tD_s/2\)。第二式在每一枚外腿 \(j\) 使用 \(\sum_i C_{ij}\pi_i(s)=t_*V_s+O(\varepsilon_R)\)（离针好集），针旁项如上计数。负六点项绝对值至多 \(t\kappa_{6,s}(Y)/2\le C D_s^{3/2}\)，最后由同一正磁源的 Lee–Yang 乘积 \(\sum c_j^3\le(\sum c_j^2)^{3/2}\) 给出。高斯参照满足相同的第一式并省去四腿。因此
\[
 V_s,V_s^{\rm G}=(1-st_*)^{-1}+O(\varepsilon_R),\qquad
 D_s=D_R(1-st_*)^{-4}[1+O(\varepsilon_R)] .
\]
这里第一处逗号表示两份方差分别服从该估计。把四枚输出磁腿上的 \(b_i\) 换为 \(b_*\) 只付 \(O(\varepsilon_R D_R)\)，又 \(b_*=1-t_*\)，所以得到 (25) 第一行。

最后仍以 \(r(s)=a^{\mathsf T} E_s a\) 计真实与高斯的方差差。由 (21) 的方程得 \(r(s)\le CD_R\)，且逐行 \(a_i(E_s a)_i\le a_i(Z_sa)_i\le C/N\)。在两传递项上和在四腿源上分别作同一好、坏集替换，得
\[
 r'(s)=t_*(V_s^{\rm G}+V_s)r(s)+\tfrac12t_* D_s
                        +O(\varepsilon_R D_R).
\]
从 \(r(0)=0\) 积得 \(r(1)=t_*D_R/[2(1-t_*)^3]+O(\varepsilon_R D_R)\)。端口乘子 \(a_b^{\mathsf T}E_1a_b\) 再给 \(b_*^2\) 及同阶误差，因而主系数为 \(t_*/(2b_*)=(1+g_x)/2\)，证明 (25) 的第二行。

## 相同局部边界规格容许的谐和偏移

固定角点并让磁源支撑离该点趋远。附近的 \(a_i,p_i\) 均趋零，因此只利用有界邻域内的局部条件律，极限看到的是三维 Neumann 八分格的梯度高斯场与单位角钳。对此同一规格，\(E H_x^2=1\) 本身是可实现的。记 \(G^\infty\) 为瞬态八分格在零无穷远值处的高斯 Green 核，\(g=G^\infty_{xx}\)。其存在可由 Neumann 热核反射或上述余弦积分得到。令无钳场在无穷远叠加常数 \(t\)，再乘角权 \(e^{-H_x^2/2}\)。所得真正 Gibbs 态的均值与协方差为
\[
 t\left(1-\frac{G^\infty_{ix}}{1+g}\right),\qquad
 G^\infty_{ij}-\frac{G^\infty_{ix}G^\infty_{xj}}{1+g}.
\]
这是对同一局部高斯规格在不同谐和边值上做一次标量条件积分。取这些 Gibbs 态的混合，其中 \(t\sim N(0,1+g)\)，则整体中心对称、角点方差恰为 \(g/(1+g)+(1+g)/(1+g)^2=1\)。改变混合方差还能进一步增加角读数的方差。因此 (23) 的固定正超额需要控制原临界自旋实际选取的远处谐和分量。仅凭局部椭圆性、角弹簧的严格正强度及整体翻转对称，不能推出该超额。

# 原格点惯性 Langevin 的实时间谱与三阶力

2026-11-30，作者推导。在同一层临界 Ising 的格点势上为每个噪声坐标加入独立标准高斯动量。两个实际位置力读数的正自相关作指数时间积分，两者之差可精确测得原 Binder 缺口，摩擦可随尺度任意变化。若单独测量三阶力，二阶高斯动量产生严格正的附加面积，其高摩擦首项为 \(36\tau^2/\zeta\)，\(\tau\) 是单位方差磁化的过阻尼 Dirichlet 能量。下面在动量条件律中直接计算这项修正与可保留的时间频带。[Eberle–Lörler，二阶提升的定义及 Langevin 例 3](https://arxiv.org/abs/2402.05041)

## 原位置势与第二阶动量

在有限自由盒采用[格点、键独立噪声的原模型](lattice-langevin.md)，固定 \(s>1,\beta=\beta_c\)。设

\[
 U(q)=|q|^2/2-\sum_i\log(2\cosh(Q_{\cdot i}\cdot q)),\qquad
 H=-\Delta_q+\nabla U\cdot\nabla_q,\qquad \rho(dq)\propto e^{-U(q)}\,dq.
\]

有 \((1-\|Q\|^2)I\preceq\nabla^2U\preceq I\)，常数统一于外盒。给每一行加一个动量 \(p\)，平衡律为 \(\rho(dq)\gamma(dp)\)，\(\gamma=N(0,I)\)。真实方程是 \(dq=p\,dt,\ dp=-\nabla U\,dt-\zeta p\,dt+\sqrt{2\zeta}\,dW\)，其生成元为 \(L=B-\zeta N\)，其中

\[
 B=p\cdot\nabla_q-\nabla U\cdot\nabla_p,\qquad
 N=-\Delta_p+p\cdot\nabla_p .
\]

\(B\) 反自伴，\(N\) 非负自伴，将 \(p\) 反号的算子 \(J\) 满足 \(JLJ=L^*\)。对实的中心读数记

\[
 \mathcal G_\lambda(f,g)=\langle f,(\lambda-L)^{-1}g\rangle
   =\int_0^\infty e^{-\lambda t}\mathbb E[f(q_0,p_0)g(q_t,p_t)]\,dt,
 \qquad \mathcal G_\lambda(f)=\mathcal G_\lambda(f,f).
\]

\(\lambda>0\)；当 \(f,g\) 在动量反号下均为偶函数时配对对称。\(a=\lambda(\lambda+\zeta)\)。对光滑位置读数 \(h\)，置

\[
 f=(H+a)h,\qquad
 W_h=(p^\mathsf T\nabla^2h\,p)-\Delta h .
\]

\(W_h\) 给定位置后是中心化的二阶高斯动量，\(\|W_h\|^2=2\mathbb E_\rho\|\nabla^2h\|_{\rm HS}^2\)。有精确分解

\[
 \mathcal G_\lambda(f,g)
   =(\lambda+\zeta)\langle h,(H+a)k\rangle+
       \mathcal G_\lambda(W_h,W_k),\qquad g=(H+a)k .              \tag{1}
\]

事实上

\[
 (\lambda-L)[(\lambda+\zeta)h+p\cdot\nabla h]=f-W_h .
\]

将两边作用预解式，再与位置读数配对。余下的交叉项中通过 \(J(\lambda-L)^{-1}J=((\lambda-L)^{-1})^*\) 把预解式转至另一边。\(W\) 与动量的零、一次项正交，所得正是 (1)。对本文使用的局域线性、三次多项式，全部积分存在；固定盒可先作光滑截断，用高斯尾去掉截断。也可对一般 \(f\in L^2(\rho)\) 取 \(h=(H+a)^{-1}f\)：由梯度扩散 Bochner 恒等式，

\[
 \mathbb E\|\nabla^2h\|_{\rm HS}^2
 \le \|Hh\|^2+(\|Q\|^2-1)_+\mathbb E|\nabla h|^2 .
\]

光滑紧支撑函数是 \(H\) 的图范数核，可由共轭到带至多二次势的椭圆算子得到。上式使相应 \(h,W_h\) 在图范数逼近时均收敛，故 (1) 延伸。

令 \(S_\lambda=\lambda+\zeta N\)。对任意第二阶动量 \(W=W_h\)，有

\[
 \frac{\|W\|^4}
      {(\lambda+2\zeta)\|W\|^2+
                          \langle BW,S_\lambda^{-1}BW\rangle}
 \ \le\ \mathcal G_\lambda(W)\
 \le\frac{\|W\|^2}{\lambda+2\zeta}.                              \tag{2}
\]

左式在 \(W\ne0,\ BW\in L^2\) 时使用。写 \(v=(\lambda-L)^{-1}W\)，则 \(\mathcal G_\lambda(W)=\|S_\lambda^{1/2}v\|^2\)，上界由 Cauchy–Schwarz 得到。下界从 \(\|W\|^2=\langle(S_\lambda+B)W,v\rangle\) 使用同一不等式，交叉项因动量奇偶正交而消失。(1) 的差项因此在任意一族位置读数上构成正半定矩阵。

## 实时间的可见频带

令 \(\mathcal N_f\) 为真实平稳标量 \(t\mapsto f(q_t)\) 的对称时间频谱，约定其协方差为 \(\int\cos(\omega t)\,d\mathcal N_f(\omega)\)。由平稳过程的正定性，这支测度非负；它的变量 \(\omega\) 为实时间圆频率。由 (1) 的下界，对任何 \(\lambda>0\) 得

\[
 \int\frac{\omega^2}{\lambda^2+\omega^2}\,d\mathcal N_f(\omega)
 =\|f\|^2-\lambda\mathcal G_\lambda(f)
 \ \le\ \langle f,H(H+a)^{-1}f\rangle.                           \tag{3}
\]

因 \((1-\cos y)\le 4y^2/(1+y^2)\)，取 \(\lambda=1/t\) 的右边还给真实确定时滞损失的上界，代价为常数四。过阻尼频率的对应观察时间为 \(a^{-1}=t^2/(1+\zeta t)\)。沿[磁化率的内外记录 (7)–(10)](spin-clock-transfer.md)，对单位位置磁化和三阶 Hermite 及其任意单位线性组合，过阻尼的损失在 \(a\ge K/R^2\) 时至多 \(C K^{-d/2}\log^2(e+K)+o_R(1)\)，其中可取 \(0<d<4/3\)。这里的独立站点噪声读数 \(C\) 与后验原自旋在同一联合律的 \(L^2\) 误差是 \(O(\sqrt S)\)，三次多项式也如此，由条件高斯的矩展开即得，\(S=\sum_i a_i^2\to0\)。常数倍的指数时间与确定时间损失等价。于是惯性过程的真实时间谱在

\[
 |\omega|>\frac{\sqrt{\zeta_R^2+4K/R^2}-\zeta_R}{2}
 \tag{4}
\]

的质量至多为上式的两倍。固定 \(K\) 后先取尺度极限，再让 \(K\) 增大。(4) 对预定的任意摩擦 \(\zeta_R\ge0\) 同时成立。

反方向在大摩擦下也有相对误差。记 \(n=\|f\|^2>0,\ e_f=\langle f,Hf\rangle/n\)，\(K_U=(\|Q\|^2-1)_+\)，\(M_o=a\langle f,(H+a)^{-1}f\rangle\)，\(M_k=\lambda\mathcal G_\lambda(f)\)。有

\[
 0\le \frac{M_k}{M_o}-1\le
 \frac{2(e_f+K_U)}{(\lambda+2\zeta)(\lambda+\zeta)},\qquad
 0\le (n-M_o)-(n-M_k)
 \le(n-M_o)\frac{2\lambda}{\lambda+2\zeta}\left(1+\frac{K_U}{a}\right).
 \tag{4a}
\]

令 \(h=(H+a)^{-1}f\)。由谱定理 \(\|\nabla h\|^2\le\langle f,h\rangle\)，且 \(\|Hh\|^2\le e_f\langle f,h\rangle\)。后者先用 \(x^2/(x+a)^2\le x/(x+a)\)，然后在 \(f\) 的谱概率下用 \(x\) 与 \((x+a)^{-1}\) 的反向单调性。另一组界是 \(\|Hh\|^2\le n-M_o\)、\(a\|\nabla h\|^2\le n-M_o\)。将两组界分别代入 Bochner 界及 (1)–(2)，得到 (4a)。

特别地，取上述同一串内外记录，任意 \(\zeta_R\to\infty\)、\(1\le u_R\le A R^2\) 及固定 \(T<\infty\)，令 \(P_t^o=e^{-tH}\)、\(P_t^k=e^{tL}\)。对 \(f,g\) 分别取单位位置磁化和其三阶 Hermite，有确定时刻的比较

\[
 \sup_{0\le v\le T}
 \left|\langle f,P^k_{\zeta_R u_R v}g\rangle-
              \langle f,P^o_{u_R v}g\rangle\right|\ \longrightarrow\ 0 .
 \tag{4b}
\]

对任一固定实线性组合 \(f\)，其能量有界，非零方向的静态方差在这些记录有正下界。比较两个时间伸缩后的实时间谱。对每个固定 \(b>0\)，在 (4a) 中取 \(\lambda=b/(\zeta_R u_R)\)，有 \(a=(b/u_R)[1+b/(\zeta_R^2u_R)]\)。所以两支谱对 \(b^2/(b^2+\omega^2)\) 的积分相差 \(o(1)\)，以 \(b/u_R\) 代替 \(a\) 只花该相对变化量。用 (3) 及 \(a\ge b/u_R\) 对惯性谱上盖，过阻尼谱使用其精确公式，尾界均由内侧记录上的损失 \(C(b/A)^{-d/2}\log^2(e+b/A)+o_R(1)\) 支付，故两支谱一致紧。每个共同子极限由正半轴上 \(\omega^2\) 的 Stieltjes 变换唯一确定，再由对称性还原完整时间频谱。紧性使余弦变换在紧时间集上一致收敛。对角情形成立后，以动量反转的时间对称性作极化即得 (4b)。真实自旋两端按同一位置后验采样时，磁化和三次读数与上述位置多项式均只差 \(O(\sqrt S)\) 的二范数，因而在 (4b) 的精度上也成立。

## 相同二阶动量的两个力读数

用 \(X=c\cdot q\) 表示原站点行的磁化除以其自身标准差，故 \(\mathbb E X^2=1\)、\(\tau=|c|^2\asymp_\varphi1/\chi_R\)。具体地，未标准化的原站点磁化为 \(Y+\xi\)，\(\xi\sim N(0,\sum_i a_i^2/s^2)\) 与原自旋独立。令 \(d_X=3-\mathbb E X^4\)，在先耗尽外盒后 \(d_X=(1-\tau)^2D_R\)。记 \(P=X^3-3X\) 与 \(F_1=HX=c\cdot\nabla U\)。定义完全由该时刻原位置与力计算的读数

\[
 f_\pm=(H+a)(P\pm X),\qquad
 HP=3(X^2-1)F_1-6\tau X .
\]

两枚位置探针的 Hessian 相同，故 (1) 中的整支余项相同。又因 \(\langle\nabla X,\nabla P\rangle=3\tau\mathbb E(X^2-1)=0\)、\(\langle X,P\rangle=-d_X\)，精确地

\[
 \boxed{\quad
 \mathcal G_\lambda(f_-)-\mathcal G_\lambda(f_+)
                  =4a(\lambda+\zeta)d_X .
 \quad}                                                           \tag{5}
\]

两项各自是正自谱对 \(\lambda/(\lambda^2+\omega^2)\) 的积分。等价地，对独立指数时刻 \(T\) 只需测 \(\mathbb E[f_\pm(q_0)f_\pm(q_T)]/\lambda\)。置 \(a=\tau\)，\(1/\lambda=(\sqrt{\zeta_R^2+4\tau}+\zeta_R)/(2\tau)\)。当 \(\zeta_R/\sqrt\tau\) 有界时，该时钟为 \(\Theta(\tau^{-1/2})\)；当该比值发散时则为 \((1+o(1))\zeta_R/\tau\)。原缺口在这两种摩擦下可用同一个标定量 \(4\tau(\lambda+\zeta_R)\) 读出。特别地，若能在模型空间结构中证明两个面积之差在无界尺度上至少为其标定量的固定正比例，就得到题面要求的正 Binder 上极限。

线性位置力还给一个单独的带符号等式，

\[
 \mathcal G_\lambda(F_1,P)
     =-(\lambda+\zeta)d_X-a\,\mathcal G_\lambda(X,P).
 \tag{6}
\]

事实上 \((\lambda-L)^{-1}(F_1+aX)=(\lambda+\zeta)X+c\cdot p\)，反转或互易后与 \(P\) 配对即可。固定有限盒、固定 \(\zeta>0\) 后令 \(\lambda\downarrow0\)，得到 \(\int_0^\infty\mathbb E[F_1(q_t)P(q_0)]\,dt=-\zeta d_X\)。每个有限盒的位置律满足 Poincaré 不等式，Hessian 有界，势在无穷远是二次函数加至多线性余项，给定盒上的动力半群有 \(L^2\) 指数混合，足以使该积分存在。下文对尺度的定量估计不使用这个有限盒混合率。[Cao–Lu–Wang，有限维惯性 Langevin 的 \(L^2\) 衰减](https://arxiv.org/abs/1908.04746) · [原有限盒位置律的能量比较](lattice-langevin.md)

## 一次三阶力采样的摩擦修正

记 \(g=(H+a)P,\ V=c\cdot p\)。给定 \(q\)，\(V\sim N(0,\tau)\)。由 (1)，

\[
 \mathcal G_\lambda(g)
 =(\lambda+\zeta)\{9\tau(2-d_X)+a\|P\|^2\}+\mathcal C_{\lambda,\zeta},
 \qquad
 \mathcal C_{\lambda,\zeta}=\mathcal G_\lambda(W),\quad
 W=6X(V^2-\tau).
 \tag{7}
\]

这里的第一项是同源过阻尼预解
\((\lambda+\zeta)\langle g,(H+a)^{-1}g\rangle\)。精确计算 \(\|W\|^2=72\tau^2\)，以及

\[
 BW=6(V^3-3\tau V)+12(\tau-X F_1)V .
\]

动量的三次与一次 Hermite 正交。沿方向 \(c\) 对位置律分部积分给

\[
 \mathbb E(XF_1)=\tau,\qquad
 \mathbb E(X^2F_1^2)
 =2\tau^2+\mathbb E[X^2\,c^\mathsf T\nabla^2 U\,c]
 \le 2\tau^2+\tau .
\]

因此 \(\|BW\|^2/\|W\|^2\le 2+5\tau\)。将这两阶动量放入 (2)，得自由盒一致的上下界

\[
 \frac{72\tau^2}{\lambda+2\zeta+(2+5\tau)/(\lambda+\zeta)}
 \le \mathcal C_{\lambda,\zeta}
 \le \frac{72\tau^2}{\lambda+2\zeta}.                               \tag{8}
\]

这个严格正量也出现在线性磁响应已经给出零四阶累积量的比较模型中。它测量三次位置观测把力传给实际二阶动量的部分。调节 \(\zeta\) 给出可直接检验的区别。例如在任意充分大的固定盒，先作零质量时间积分，有

\[
 \begin{split}
 \int_0^\infty\!\mathbb E[(HP)(q_t)(HP)(q_0)]\,dt
  &=9\zeta\tau(2-d_X)+\frac{36\tau^2}{\zeta}
           +O\!\left(\frac{\tau^2}{\zeta^3}\right),
       \qquad \zeta\ge1 .
 \end{split}                                                      \tag{9}
\]

上式误差常数对盒与尺度一致。固定 \(\lambda>0\) 的 (7)–(8) 则可以直接在题面的顺序先取盒极限。例如选 \(a=\tau,\ \lambda(\lambda+\zeta_R)=\tau\)，从 (7) 的正时间积分中减掉 \(a(\lambda+\zeta_R)\|P\|^2\) 及 \(72\tau^2/(\lambda+2\zeta_R)\)，再除以 \(9\tau(\lambda+\zeta_R)\)。所得为 \(2-d_X+O(\tau/\zeta_R^4)\)，在 \(\zeta_R\ge1\) 一致。原硬自旋界和磁化率下界给

\[
 \frac{\tau}{D_R}\le C_\varphi\frac{R^3}{\chi_R^2}\le C_\varphi R^{1/3}.
\]

故一次三阶力的正面积在 \(\zeta_R\gg R^{1/12}\) 时，经上述扣除已在全部大尺度相对 \(o(D_R)\) 精度上还原 \(d_X\)。两面积差式 (5) 对较小的摩擦也精确成立。[原硬自旋界与探针归一化 (3)](path-entropy.md)

在单自由度二次势 \(U(q)=\tau q^2/2\) 取 \(X=\sqrt\tau\,q\)，其 \(d_X=0\)，\(HP=3\tau P\)。三阶力的零质量面积可以完整计算，

\[
 \mathcal G_0(HP)=18\zeta\tau+
                 \frac{72\zeta\tau^2}{2\zeta^2+\tau}.
 \tag{10}
\]

取概率论 Hermite 多项式 \(H_j^{\rm G}\)，写 \(e_j=H_{3-j}^{\rm G}(X)H_j^{\rm G}(p)\)。则 \(Le_j=\sqrt\tau[(3-j)e_{j+1}-j e_{j-1}]-j\zeta e_j\)。在这四个基向量中解 \(-Lu=e_0\)，得到 \(e_0\) 的系数 \(\zeta/(3\tau)+4\zeta/[3(2\zeta^2+\tau)]\)。用 \(\mathbb E e_0^2=6\) 及 \(HP=3\tau e_0\) 给 (10)。当 \(\zeta=\gamma\sqrt\tau\) 时，第二项除以 \(9\zeta\tau\) 恰为 \(8/(2\gamma^2+1)\)，在静态高斯模型中也是常数量级。式 (5) 的两面积差在同一校准中为零。

上述所有正质量实验在固定 \(R,\lambda,\zeta\) 先取外盒极限。局部坐标及动量在有限时段的联合律由有序邻接积分逼近，漂移导数有界，向距离 \(n\) 的截断边界传播带来至多多项式边界因子乘 \(C_T(C_T)^n/n!\) 的均方根误差。平衡场和动量的局部各固定阶矩一致有界。对长于 \(T\) 的拉普拉斯积分，只需 Cauchy–Schwarz 及 \(e^{-\lambda T}/\lambda\) 截尾。因此 (5)、(7)–(8) 均能测原热力学极限。(9) 明确采用有限盒内先作完整时间积分的顺序。正谱的精确差与惯性余项已在原模型中确定，尚缺独立的原模型估计迫使 (5) 的归一化差保持固定正量。

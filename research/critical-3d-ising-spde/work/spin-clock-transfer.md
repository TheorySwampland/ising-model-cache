# 原逐点热浴与纯边 Langevin 的磁化时钟

2026-11-30，作者推导。对同一临界最近邻自旋磁化，两种真实动力学的均方增量在每个微观时刻 \(t\ge1\) 上乘常数双向等价。三阶 Hermite 多项式及它与磁化的任意实线性组合都有同一比较。两过程在同一发散时钟上的完全弛豫、未弛豫方向以及发散的积分自相关时间由此可相互传递。沿下文从原二点函数确定的一串尺度，在任意固定 \(aR^2\) 时滞，两种过程的磁化与三阶 Hermite 协方差矩阵均有严格正的最小特征值。这一结论允许原四点缺口趋零。

## 同一自旋读数的两个过程

先取零场有限自由盒，记 \(\mu\) 为临界自旋律，\(H_\sigma\ge0\) 为逐格点速率一的热浴正生成元。在每条最近邻边 \(e=ij\) 上取一行 \(Q_{e,x}=\sqrt{\beta_c}(\mathbf1_{i=x}+\mathbf1_{j=x})\)。纯边过程的平衡联合律与方程为

\[
 d\pi(\sigma,z)\propto e^{-|z|^2/2+z\cdot Q\sigma}\,dz,\qquad
 dz=(-z+Q\tanh(Q^\mathsf Tz))\,dt+\sqrt2\,dW .
\]

积分掉边坐标正好给 \(\mu\)。\(Jf=\mathbb E[f(\sigma)\mid z]\)，\(J^*g=\mathbb E[g(z)\mid\sigma]\)。\(H_z\ge0\) 为上述扩散在连续边际 \(\rho\) 上的正生成元。在平稳扩散的两个时刻各按该处后验独立抽取一份真实自旋，分别报告 \(f\)，两次读数的协方差为 \(\langle Jf,e^{-tH_z}Jf\rangle_\rho\)，其中 \(f\) 已中心化。特别地，报告总和的三次方时使用 \(J(f^3)\)。这个读数只需给定当前边坐标时各自旋的独立 Bernoulli 条件核。

\(\mathcal E_\sigma,\mathcal E_z\) 表示两个 Dirichlet 型。设 \(b=12\beta_c\)、\(k=2b e^{3\beta_c}\)。有

\[
 I-J^*J\preceq H_\sigma,\qquad I-JJ^*\preceq H_z,\qquad
 \mathcal E_z(Jf)\le b\,\mathcal E_\sigma(f),\qquad
 \mathcal E_\sigma(J^*g)\le k\,\mathcal E_z(g).
 \tag{1}
\]

第一式用后验乘积自旋的方差张量化，第二式用给定自旋后的单位协方差高斯。后两式只使用 \(\|Q\|^2\le b\) 和列向量的长度平方至多 \(6\beta_c\)。原证明中的高斯中心线插值和后验微分均适用于此纯边矩阵，允许 \(Q^\mathsf TQ\) 有核。若保留固定强度 \(s\) 的格点行，以下所有双向结论同样成立，只将 \(b,k\) 换成相应常数。[原联合提升与型比较 (4)](lattice-langevin.md)

## 具体观测量的弛豫与时间积分

对任意中心 \(f\in L^2(\mu)\)，写 \(n=\|f\|^2\)、\(v_f=n-\|Jf\|^2\)。设

\[
 M_\sigma(u)=\langle f,(I+uH_\sigma)^{-1}f\rangle,\qquad
 M_z(u)=\langle Jf,(I+uH_z)^{-1}Jf\rangle,\qquad
 K_j(u)=n-M_j(u).
\]

\(M_j\) 是把对应实际时间取均值为 \(u\) 的指数随机数后的协方差。对每个 \(u>0\)，

\[
 \begin{split}
 K_\sigma(u/k)&\le K_z(u)\le v_f+K_\sigma(bu),\\
 \left[\sqrt{M_\sigma(bu)}
             -\sqrt{\frac{v_f}{1+bu}}\right]_+^2
       &\le M_z(u)\le M_\sigma(u/k).
 \end{split}                                                       \tag{2}
\]

第一行左界由下确界

\[
 K_z(u)=\inf_g\{\mathbb E_\pi(f(\sigma)-g(z))^2+u\mathcal E_z(g)\}
\]

得到。将 \(g\) 投影为 \(J^*g\)，再用 (1)。反过来取 \(g=Jh\)，联合平方误差正好是 \(v_f+\|J(f-h)\|^2\)，给右界。第二行上界由 \(M_z\) 的对偶变分式，在 \(2\langle Jf,g\rangle-\|g\|^2-u\mathcal E_z(g)\) 中投影到 \(J^*g\) 得到。下界在同一对偶式取 \(g=Jh\)，结果至少是 \(J^*Jf\) 在 \((I+buH_\sigma)^{-1}\) 中的平方范数。置 \(B=I-J^*J\)。由 \(0\preceq B\preceq I,H_\sigma\) 得

\[
 B(I+buH_\sigma)^{-1}B\preceq B^2(I+buB)^{-1}\preceq B/(1+bu).
\]

对 \(J^*Jf=f-Bf\) 用反三角不等式即得。

记 \(A_j(t)\) 为上述两个确定时刻的真实自相关，\(\Delta_j(t)=n-A_j(t)\)，等于两端实际自旋读数的均方差之半。\(B\preceq2B(I+B)^{-1}\preceq2H_\sigma(I+H_\sigma)^{-1}\)，后一不等式用逆算子序，故 \(v_f\le2K_\sigma(1)\)。由 \(x/(1+x)\le1-e^{-x}\le2x/(1+x)\) 及 (2)，对每个 \(t\ge1\) 和每个中心平方可积 \(f\)，有

\[
 c\,\Delta_\sigma(t)\le\Delta_z(t)\le C\,\Delta_\sigma(t).
 \tag{3}
\]

常数与盒和 \(f\) 无关。连续实验在零时滞独立抽两次后验所产生的误差是 \(v_f\)。

若 \(e_f=\mathcal E_\sigma(f)/n<1\)，谱 Jensen 给 \(M_\sigma(bu)\ge n/(1+bu e_f)\)。所以 (2) 第二行左侧相对于 \(M_\sigma(bu)\) 至少为

\[
 \left(1-\sqrt{\frac{e_f(1+bu e_f)}{1+bu}}\right)^2 .
 \tag{4}
\]

特别地，使用真实确定时间自相关的时间积分有

\[
 \frac{(1-e_f)^2}{b}\int_0^\infty A_\sigma(t)\,dt
 \le \int_0^\infty A_z(t)\,dt
 \le k\int_0^\infty A_\sigma(t)\,dt .
 \tag{5}
\]

这是 \(uM_j(u)\) 在 \(u\uparrow\infty\) 的单调极限，允许无穷。有限盒中两端都是该特定读数的积分时间乘自身方差。对 \(0<q<1\)，用 \(u^{q-1}\,du\) 在 (2)、(4) 上积分，还可把 \(\int\lambda^{-q}\,d\mu^f_{H_\sigma}\) 与 \(\int\lambda^{-q}\,d\mu^{Jf}_{H_z}\) 按同样方式双向比较，上下常数可取 \(k^q\) 和 \((1-\sqrt{e_f})^2 b^{-q}\)。

两边也能在**同一个确定时刻**辨别某个方向是否彻底弛豫。对任一正谱测度按其本身质量归一，记 \(\bar A,\bar M\) 为确定时间及指数时间自相关，则

\[
 \bar A(t)\le\bar M(t)\le \Phi(\bar A(t)),\qquad
 \Phi(x)=\frac{1-x}{\log(1/x)},\quad \Phi(0)=0,\quad\Phi(1)=1 .
 \tag{6}
\]

证明用 \((1+x)^{-1}\le\int_0^1e^{-h x}\,dh\) 及 \(\bar A(ht)\le\bar A(t)^h\)。两时钟的 \(M\) 在 \(e_f\le e_0<1\) 时由 (2)、(4) 于同一时刻乘常数比较，固定时间伸缩对 \((1+u\lambda)^{-1}\) 只花固定倍数。又有 \((1-e_f)n\le\|Jf\|^2\le n\)。因此在任意 \(t_R\) 上，两份归一化确定时间自相关趋零的充要条件相同。式 (3) 给出另一端的判别，任一过程相对其原自旋方差趋于完全冻结时，两过程均冻结。

## 从边坐标直接读取三阶多项式

用题面的归一化 \(Y=\sum_i a_i\sigma_i\)，\(S=\sum_i a_i^2\asymp1/\chi_R\)，\(a_*=\max_i a_i\)，\(u_R=\sqrt{\chi_R/R^3}\)。在有限自由盒写 \(v=\mathbb EY^2\)、\(F=Y^3-3vY\)、\(m=JY\)、\(v_m=\mathbb E m^2\)。\(m\) 只需将格点后验均值 \(\mu_i(z)=\tanh((Q^\mathsf T z)_i)\) 按 \(a_i\) 求和。令

\[
 q=\sum_i a_i^2(1-\mu_i^2),\qquad
 r=-2\sum_i a_i^3\mu_i(1-\mu_i^2),\qquad
 h_3^m=m^3-3v_m m .
\]

逐点条件独立给 \(q,r\) 为 \(Y\mid z\) 的二、三阶累积量，\(v-v_m=\mathbb E q\)。有

\[
 JF-h_3^m=3m(q-\mathbb E q)+r,\qquad
 \|JF-h_3^m\|_2\le C_\varphi S u_R\sqrt{\log(2+R)}.
 \tag{6a}
\]

为证第二式，在给定原自旋的高斯律内，距离大于一的两格点使用没有共同边的独立噪声。故 \(\mathbb E\operatorname{Var}(q\mid\sigma)\le C\sum_i a_i^4\)。每个条件期望 \(\mathbb E[1-\mu_i^2\mid\sigma]\) 只读 \(i\) 及其最近邻，振幅至多一。对 \(S^{-1}\mathbb E[q\mid\sigma]\)，在单个自旋处的振荡至多 \(C_\varphi R^{-3}\)，支撑在探针的单位邻域。原自旋的关联不等式以这一确定振荡包络的二点型控制方差，给 \(\operatorname{Var}(\mathbb E[q\mid\sigma])\le C S^2\chi_R/R^3\)，在有限盒同样可用无限自由二点上盖。因此 \(\|q-\mathbb E q\|_2\le C S u_R\)。\(m\) 由条件 Jensen 有统一次高斯尾，\(0\le q\le S\)；将 \(|m|\) 截在 \(\sqrt{C\log(2+R)}\) 即得所需乘积二范数。最后 \(|r|\le 2a_*S\)，且 \(a_*\le C_\varphi u_R\)。[原自旋局域平均的关联不等式与振荡估计](filtered-force.md)

对所有范数至多一的时间谱过滤 \(K(H_z)\)，将配对 \(\langle m,K(H_z)JF\rangle\) 改读为 \(\langle m,K(H_z)h_3^m\rangle\) 的误差统一受 (6a) 右边控制。题面正探针的原硬自旋界 \(D_R\ge c/(\sum_i a_i)^2\ge c_\varphi u_R^2\) 及 \(\chi_R\ge cR^{4/3}\) 给，此误差除以 \(D_R\) 至多为 \(C(R/\chi_R)^{3/2}\sqrt{\log(2+R)}=o(1)\)，适用于全部大尺度。[硬自旋的缺口下界 (3)](path-entropy.md)

等时的有符号量也保有原尺度。令 \(k_4(z)=\kappa_4(Y\mid z)\)，由加法性 \(|k_4|\le C\sum_i a_i^4\)。条件展开 \(Y^4\)，扣去两种方差的 Wick 项，恰有

\[
 (3v^2-\mathbb EY^4)-(3v_m^2-\mathbb Em^4)
   =-6\operatorname{Cov}(m^2,q)-3\operatorname{Var}(q)
      -4\mathbb E(mr)-\mathbb E k_4 .
 \tag{6b}
\]

用 \(\|m^2\|_2\le C\) 及上面的 \(q,r\) 界，其绝对值至多 \(C S u_R\)。故在原盒极限，纯边平均磁化 \(m\) 自身的未标准化负四阶累积量等于 \(D_R[1+O((R/\chi_R)^{3/2})]\)。其方差在 \(1-S\) 与 1 之间。于是原自旋三阶端点以及由真实边坐标直接读取的三阶 Hermite 均可在原缺口精度下使用。式 (5) 关于全部时间的积分比较仍以精确后验 \(JF\) 为读数。

在全部大尺度的一个增长时窗上，两个真实过程的**有符号**磁化响应可以直接比较。在先耗尽外盒后，存在 \(c_\varphi>0\) 使

\[
 \sup_{0\le t\le c_\varphi\log R}
 \max\left\{
 \left|\frac{-\langle Y,e^{-tH_\sigma}F\rangle}{D_R}-1\right|,
 \left|\frac{-\langle JY,e^{-tH_z}JF\rangle}{D_R}-1\right|
 \right\}\le C_\varphi R^{-1/4}.
 \tag{6c}
\]

令 \(P_t=e^{-tH_z}\)，\(W_t=\nabla m\cdot\nabla P_t m\)。连续 Dirichlet 型给
\(\partial_t\langle P_t m,h_3^m\rangle=-3\operatorname{Cov}_\rho(W_t,m^2)\)。下面证明 \(\operatorname{sd}_\rho W_t\le C e^{Ct}S u_R\)，常数与盒无关。

写 \(\delta_i=\sup_z|\partial_i W_t(z)|\)，指标为边行。置 \(A=\sum_xa_x\)，则

\[
 \|\delta\|_\infty\le C e^{Ct}a_*^2,\qquad
 \|\delta\|_1\le C e^{Ct}a_* A .
 \tag{6d}
\]

具体地，对 \(u=P_t m\) 写 \(g_i=\|\partial_i u\|_\infty\)、\(h_{ij}=\|\partial_i\partial_j u\|_\infty\) 及 \(h_i=\sum_j h_{ij}\)。\(g,h\) 的 \(\ell^\infty\) 范数至多 \(Ce^{Ct}a_*\)，\(\ell^1\) 范数至多 \(Ce^{Ct} A\)。在 \(t=0\) 由 \(m=\sum a_x\tanh((Q^\mathsf Tz)_x)\) 和 \(Q\) 的有界行列和直接求导即得。为延长到 \(t>0\)，对 \(\partial_t u=\mathcal L_z u\) 微分，记漂移为 \(\mathfrak b\)。一阶方程的附加项为 \(\sum_l\partial_i\mathfrak b_l\,\partial_l u\)。二阶方程除分别作用于两个指标的相同一阶系数外，还含 \(\sum_l\partial_{ij}\mathfrak b_l\,\partial_l u\)。漂移的一阶、二阶导数一致有界，非零时全部指标必须在一个有界邻域内。对各分量用标量 Markov 半群的 Duhamel 式取上确界，再对二阶导数的第二指标求和。所得正核对 \(g,h\) 的 \(\ell^1\) 与 \(\ell^\infty\) 范数均有常数算子界，积分 Grönwall 得上述增长界。有限图内漂移光滑、各正阶导数有界，亦可先对初值流微分以验证这些方程。对 \(W_t\) 的两因子分别求导，使用一因子的一阶导数上确界与另一因子的二阶导数行和，得 (6d)。

给定自旋的高斯 Poincaré 界给 \(\mathbb E\operatorname{Var}(W_t\mid\sigma)\le\|\delta\|_1\|\delta\|_\infty\)。翻转自旋 \(i\) 改变高斯中心 \(2Q_{\cdot i}\)，故 \(\mathbb E[W_t\mid\sigma]\) 的半振荡包络为 \(d=|Q|^\mathsf T\delta\)，亦有 (6d) 的两个界。对原自旋用同一关联不等式，方差至多 \(d^\mathsf T G_c d\)。对任一中心 \(x\)，半径 \(R\) 以内的加权二点和至多 \(\|d\|_\infty\chi_R\)，其外至多 \(C\|d\|_1\chi_R/R^3\)，由轴向 MMS 上界及 \(\chi_R\ge c R^3 G_c(Re_1)\) 即得。因此

\[
 d^\mathsf T G_c d\le C\|d\|_1\chi_R
       (\|d\|_\infty+R^{-3}\|d\|_1)
       \le C e^{Ct} S^2 u_R^2 .
\]

这里 \(a_*^2\le C S/R^3\)、\(a_*A\le CS\)，条件高斯方差亦在该界内。对 \(\partial_t\langle P_t m,h_3^m\rangle\) 积分，再用 (6a)、(6b)，得连续侧误差至多 \(C S u_R[e^{Ct}+\sqrt{\log(2+R)}]\)。

对热浴，已有局域翻转响应 \(U_t\) 满足 \(\operatorname{sd}U_t\le C S[\ell^6u_R+e^{-c\ell}]\)，可取 \(\ell=C_0(1+t+\log R)\)。其梯形求积式用 \(3(Y^2-v)\) 测试，给 \(|\langle H_\sigma e^{-tH_\sigma}Y,F\rangle|\le C[\operatorname{sd}U_t+a_*^2 S]\)。这两项原估计适用于任意大 \(R\)，其中近区关联和保留为 \(\chi_{C R}\le C'\chi_R\)。对 \(0\le t\le c_\varphi\log R\) 积分，热浴侧误差至多 \(C S u_R\log^7(2+R)\)。两侧均用 \(S u_R/D_R\le C(R/\chi_R)^{3/2}\le C R^{-1/2}\)，缩小 \(c_\varphi\) 得 (6c)。[热浴响应浓度与梯形公式](filtered-force.md) · [保留原行和的浓度界 (3)](slow-force-response.md)

## 磁化与三阶 Hermite 的共同频带

保留题面的无限自由态归一化 \(Y=\sum_i a_i\sigma_i\)。在有限盒置 \(v=\mu(Y^2)\)、\(F=Y^3-3vY\)、\(S=\sum_i a_i^2\asymp1/\chi_R\)。两枚实际中心读数为 \((Y,F)\)。对于 \(f_\theta=\theta_1Y+\theta_3F\)，\(\|\theta\|_2=1\)，有 \(\mathcal E_\sigma(f_\theta)\le C_\varphi S\)。每个单自旋差至多为 \(C a_i(1+Y^2+a_i^2)\)，使用零场四阶矩界即得。若 \(D_R\to0\)，静态 Gram 矩阵在先耗尽自由盒后趋于 \({\rm diag}(1,6)\)，由正源 Lee–Yang 矩收敛得到；于是 (4) 的误差统一为 \(O(\sqrt{S/(1+u)}+S)\)。即使 \(D_R\) 未知，对任一组 \(\theta_R\)，若静态范数有正下界，仍有 \(e_{f_{\theta_R}}\to0\)；若静态范数趋零，两个过程的该方向协方差均趋零。

因而在任何共同子列极限中，两时钟的 \(2\times2\) 确定时滞矩阵有相同的核，在 \(t_R\ge1\) 时其相对于原静态 Gram 矩阵的损失也有相同的核。证明对每个固定方向用 (3)、(6)，再以正矩阵的零二次型识别核。这给出一项有符号传递。若在任一过程的 \(t_R\) 上，\(F-l_RY\) 的保留自相关趋零，\(Y\) 的保留自相关有正下界，且 \(l_R\to l\ne0\)，则另一过程也满足这两项条件。每个过程的真实混合时滞矩与其自身磁化自相关之比均趋于 \(l\)，由正时滞型的 Cauchy–Schwarz 即得。对一般满秩矩阵，(2) 直接估计的是每一实线性组合的正谱。

下面选择一串无需预知 \(D_R\) 的尺度，使两份谱都保住两枚线性独立的慢读数。取 \(0<d<4/3\) 和 \(2<p<3\)。先取 \(\chi_L/L^d\) 的上记录 \(L\to\infty\)，再在所有整数 \(r\ge L\) 中取 \(\chi_r/r^p\) 的最大点 \(R\)。前者存在由 \(\chi_L\ge cL^{4/3}\)，后者由 \(\chi_r\le Cr^2\)。所得 \(R\to\infty\) 满足

\[
 \frac{\chi_r}{\chi_R}\le
 \begin{cases}
 (r/R)^d,&1\le r\le R,\\
 (r/R)^p,&r\ge R.
 \end{cases}                                                        \tag{7}
\]

在 \(L\le r\le R\) 实际可用幂次 \(p\)，在 \(r\le L\) 先与 \(L\) 比再与 \(R\) 比。对于原逐点热浴的真实磁化，正的空间响应核和零动量预解式给 \(\Delta_\sigma(t;Y)\le C S\chi_{\lceil\sqrt t\rceil}\)，\(t\ge1\)。在平稳对的两端先限制 \(|Y|\le \sqrt{C\log(e/\delta)}\)，其中 \(\delta=\min\{1,\Delta_\sigma(t;Y)\}\)。三次读数在该区间的导数至多 \(C\log(e/\delta)\)，补集由次高斯尾及十二阶矩上盖。因此 \(\Delta_\sigma(t;F)\le C\delta\log^2(e/\delta)\)，\(\delta=0\) 时用极限。把这两式代入 (3)，就控制了两种真实时钟。[热浴零动量预解式 (6)–(8)](memory-response.md) · [线性磁化与三次差的原截断估计](langevin-memory.md) · [临界磁化率下界](path-entropy.md)

记 \(g_\sigma=f_\theta,\ g_z=Jf_\theta\)。在 (7) 的同一串尺度，任意固定 \(K\ge2\) 均有

\[
 \limsup_R\ \sup_{\|\theta\|_2=1}
 \|\mathbf1_{(K/R^2,\infty)}(H_j)g_j\|_2^2
       \le C_{\varphi,d}\,K^{-d/2}\log^2(e+K),\qquad j=\sigma,z .
 \tag{8}
\]

取 \(t=R^2/K\)，对 \(\lambda>K/R^2\) 有 \(1-e^{-t\lambda}\ge1-e^{-1}\)，(7) 与上段的估计即给结论。上述无限态热浴估计也可用于约定的盒极限。在每个固定 \(R,t\) 上，热浴的局部时滞由有序更新路径逼近；纯边扩散的局部时滞由有界漂移导数的有序邻接路径逼近。距观测窗 \(n\) 步外的影响至多为多项式边界因子乘 \(C_t(Ct)^n/n!\)，边坐标初始二阶矩一致有界。\(Jf_\theta\) 只依赖探针及其关联边，原后验读数的矩界足以作截断。故可先在有限自由盒使用 (1)–(6)，取固定时间的热力学极限，然后再取尺度极限。

在 (7) 上静态 Gram 矩阵本身的最小特征值有严格正下界。否则沿子列取 \(\theta_R\to\theta\)、\(\|\theta\|_2=1\)，使 \(\|f_{\theta_R}\|_2\to0\)。用原磁化场的紧性与矩收敷取极限场 \(\Psi\)。平移不变性给出，对于每个实向量 \(x\)，

\[
 [\theta_1 X+\theta_3(X^3-3X)]_{X=\Psi(\varphi(\cdot-x))}=0
 \quad\text{几乎必然}.
\]

实平移不变性由格平移和光滑探针的平移误差趋零传来。先取可数稠密 \(x\)，再用样本分布作用于平移光滑探针所给的连续函数，便得全部 \(x\) 的值同在该非零多项式的有限根集。连接性迫使这一个磁化在每个样本中随 \(x\) 恒定。另一方面，取 \(|x|_\infty=L\) 大于探针直径的两倍。两个探针间的原二点至多 \(C\chi_{\lfloor LR\rfloor}/(LR)^3\)，由轴向 MMS 上界、\(\chi_r\ge c r^3G(re_1)\) 及固定比例盒比较得到。按探针系数求和，(7) 给

\[
 0\le\operatorname{Cov}\big(\Psi(\varphi),\Psi(\varphi(\cdot-x))\big)
 \le C_\varphi L^{p-3}.
 \tag{9}
\]

让 \(L\to\infty\) 与恒定变量的方差一矛盾。[场紧性与矩传递](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md) · [轴向点值与格盒磁化率](coulomb-rate.md)

写 \(\Gamma_j^R(t)\) 为该过程在确定时滞 \(t\) 上两枚实际自旋读数的协方差矩阵。\(g_z\) 的平方范数与原读数相差 \(v_{f_\theta}\le C S\)。固定 \(A<\infty\)，取 \(K\) 足够大，使 (8) 的尾小于静态最小特征值下界的一半，余谱上 \(e^{-t\lambda}\ge e^{-AK}\)。因此存在与尺度无关的 \(c_{\varphi,A}>0\)，使

\[
 \liminf_{R\ \text{沿 (7)}}\
   \inf_{\substack{0\le t\le A R^2\\ j=\sigma,z}}
   \lambda_{\min}\bigl(\Gamma_j^R(t)\bigr)\ge c_{\varphi,A}.
 \tag{10}
\]

同一串尺度还适用于任意预定的有限组按不同正次数取的中心化磁化幂。次数 \(m\) 的截断增量多付 \(\log^{m-1}(e/\delta)\)，而非零的多项式线性组合与常数的等值集仍有限，故 (9) 的证明给其静态 Gram 正下界。常数可依赖最高次数。(10) 说明每个过程的磁化自相关和对线性回归残差的实际三阶自相关都至少保留到扩散时间。用 (5) 或直接积分 (10)，两边对应的特定积分自相关时间至少为 \(c_\varphi R^2\)。

## 一侧记录上的四阶判据

若只取 (7) 中的内侧上界，(8) 仍成立。在这样的尺度上，假如某一真实过程的 \(\Gamma_j^R(t_R)\) 在 \(t_R\le AR^2\) 的最小特征值趋零，相应单位方向的静态范数也必趋零。事实上任意固定 \(K\) 时，其低频平方质量至多为该特征值乘 \(e^{AK}\)，高频由 (8) 控制，最后令 \(K\to\infty\)。沿任一收敛子列，上述多项式关系和 \(\mathbb E Y^2=1\) 使极限磁化只可取 \(0,\pm a\)，其中 \(p_0=\mathbb P(|Y|=a)>0,\ p_0a^2=1\)。对称性给其矩母函数 \(1-p_0+p_0\cosh(az)\)。原非负探针的 Lee–Yang 性、局部一致的复矩母函数收敛及 Hurwitz 定理使其零点位于虚轴。若 \(p_0<1/2\)，\(\cosh(az)=-(1-p_0)/p_0<-1\) 有实部非零的复解。因此 \(p_0\ge1/2\)，沿发生这种退化的序列有

\[
 \liminf_R D_R\ge1 ,
 \tag{11}
\]

因为极限四阶矩是 \(a^2\le2\)。原问题所需的无条件正四阶缺口仍未证明。式 (10) 已排除了在同时满足内外空间控制的记录上用这种退化来产生它。一般情形的未决量是两枚都慢的独立读数之间的有符号混合矩。

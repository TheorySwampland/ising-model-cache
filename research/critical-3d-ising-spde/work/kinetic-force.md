# 原格点惯性扩散的磁化、动量和恢复力

2026-11-30，作者推导。给原 Ising 格点势的每个连续坐标加一枚独立 Maxwell 动量。考察调低摩擦后通常用来检验磁化的时间 \(\sqrt{\chi_R}\)。在严格二点记录且 \(\sqrt{\chi_R}=o(R)\) 时，磁化在这段时间内逐路径冻结，单位方差的动量在时间平均中消失。用同一条实际布朗路径测量归一化恢复力，得到这枚布朗运动对白噪声检验的全部贡献。另有一个在原时钟可直接读出的四阶时间导数，测量局域势曲率与磁化平方的相关。Eberle–Lörler 的二阶提升理论约束整体弛豫的可加速幅度；下面的计算针对具体的磁化和三阶读数。[一般二阶提升](https://arxiv.org/abs/2402.05041) · [原自旋的连续格点势](lattice-langevin.md)

## 局域 Kramers 方程的空间传播

在有限自由盒中令 \(U(q)=|q|^2/2-\sum_i\log\cosh(\ell_i\cdot q)\)，站点行强度 \(s>1\) 固定，边行系数为 \(\sqrt{\beta_c}\)。取
\[
 dq=p\,dt,\qquad dp=-\nabla U(q)\,dt-\zeta p\,dt+\sqrt{2\zeta}\,dW,\qquad \zeta\ge0 .
\]
从 \(e^{-U}dq\) 的归一化边际和独立的标准高斯动量出发，过程平稳；\(\zeta=0\) 时是原势的 Hamilton 流。磁化读数 \(C=c\cdot q\)，其中 \(c\) 在站点行等于 \(a_i/s\)，在边行等于零。记 \(\tau=|c|^2\asymp1/\chi_R\)、\(v=\mathbb E C^2=1+\tau\)、\(F=c\cdot\nabla U\)。条件于原自旋时 \(C=Y+\mathcal N(0,\tau)\)，此噪声独立于自旋。因此 \(-\kappa_4(C)=D_R\) 精确成立。若选有限自由归一化，则相应各量均取该盒自己的值。

在严格记录选定 \(p_*<p_0<3/2\)，使 \(G(i,j)\le Ch_R[R/(1+|i-j|)]^{p_0}\)、\(h_R=\chi_R/R^3\)。对任意 \(0\le t\le cR\) 及任意 \(\zeta\ge0\)，有
\[
 \mathbb E |C(q_t)-C(q_0)|^2
           \le C'\left(\frac{1+t+\log R}{R}\right)^{3-p_0}.           \tag{1}
\]
取边长 \(\ell=\lceil L(t+\log(2+R))\rceil\) 的格子 \(B\)，令 \(C_B=\sum_{i\in B}a_i q_i/s\)。由原二点包络及独立站点接触噪声，\(\|C_B\|^2\le C(\ell/R)^{6-p_0}\)。这里用 \(\sup a_i^2\le C/(R^3\chi_R)\) 和 \(\chi_R\ge c R^{3-p_0}\)。两时刻的差平方等于两倍静态协方差之和减去两倍时滞协方差之和。所有距离至多一格的格对贡献绝对值至多 \(C(\ell/R)^{3-p_0}\)。

对相距 \(r\ge\ell\) 的格对，令 \(P_t\) 为完整惯性半群。其平衡伴随把 \(C_B\) 送到的生成元值为 \(-c_B\cdot p\)。所以
\[
 \partial_t\langle C_B,P_t C_{B'}\rangle
             =-\langle c_B\cdot\nabla_{p(0)}P_t C_{B'}\rangle ,
\]
右侧使用平衡动量的高斯分部积分。两条共用布朗噪声的流的切线满足
\(\dot{\delta q}=\delta p,\ \dot{\delta p}=-\nabla^2U(q)\delta q-\zeta\delta p\)。
势的 Hessian 范数一致有界且只有固定距离的非零项。去掉自由速度衰减 \(e^{-\zeta u}\) 后，初动量扰动向位置的自由核至多 \(u\)；每次插入 Hessian 多两次积分。空间距离 \(r\) 至少需要 \(c_0r\) 次插入，故相应的传播算子范数至多
\(\sum_{k\ge c_0r-O(1)}C^k u^{2k+1}/(2k+1)!\)。在 \(u\le c_A r\) 时可由 \(C_Ae^{-Ar}\) 上盖，统一于摩擦。对相距一整格以上的格对在 \([0,t]\) 积分，再选 \(L\) 足够大，即可用指数小量吸收全部格点多项式因子。若 \(\ell\) 已接近或超过 \(R\)，(1) 由静态二阶矩直接成立。这个证明只使用惯性流本身的局域传播。

## 在同一份动量噪声上测力

取 \(t_R=\tau^{-1/2}\)、\(\zeta=\lambda/t_R\)，其中 \(0<\lambda<\infty\) 固定。假设这串记录上 \(t_R=o(R)\)；例如 \(p_*>1\) 时可由轴向二点上界和严格记录保证这一点。写
\[
 X_R(u)=C(q_{t_Ru}),\quad V_R(u)=c\cdot p_{t_Ru}/\sqrt\tau,\quad
 U_R(u)=F(q_{t_Ru})/\tau .
\]
将实际驱动在 \(c\) 上作单位投影，再作时间布朗缩放，记为 \(B_R\)。标量的精确方程为
\[
        dX_R=V_R\,du,\qquad
        dV_R=-U_R\,du-\lambda V_R\,du+\sqrt{2\lambda}\,dB_R .         \tag{2}
\]
每个时刻 \(V_R\sim N(0,1)\)，且独立于同一时刻的任何位置读数。由 (1)，固定 \(L<\infty\) 时，\(\sup_{0\le u\le L}\mathbb E|X_R(u)-X_R(0)|^2\to0\)。这也给
\(\mathbb E\sup_{0\le u\le L}|X_R(u)-X_R(0)|^2\to0\)：先取固定等距网格，再用小区间积分和 \(\mathbb E\int_0^L V_R^2\,du=L\) 控制网格之间的振幅。

对于每个 \(\psi\in C_c^\infty(0,L)\)，对 (2) 分部积分得到
\[
 \left\|\int V_R\psi\,du\right\|_2\longrightarrow0,\qquad
 \left\|\int U_R\psi\,du-\sqrt{2\lambda}\int\psi\,dB_R\right\|_2
                    \longrightarrow0 .                                \tag{3}
\]
确实首项为 \(-\int(X_R-X_R(0))\psi'\,du\)；次项由
\(\int V_R(\psi'-\lambda\psi)\,du\) 给出。第二式使用正在推动原惯性扩散的同一枚 Brownian 坐标。若 \(\lambda=0\)，同样计算使两项的时间检验均趋零。非惯性扩散中的鞅抵消发生在不同的原时钟上。[过阻尼情形的磁化率时钟](langevin-memory.md)

静态上 \(\mathbb E[(F/\tau)f(C)]=\mathbb E f'(C)\)。因此 \(F/\tau-C/v\) 对 \(C^3-3vC\) 的等时配对严格为 \(D_R/v\)。同一配对也能在上述带噪声的时间测量中读出：若 \(\int\psi=1\)，则
\[
 \mathbb E\!\left[(X_R(0)^3-3vX_R(0))
       \int\psi(u)(U_R(u)-X_R(u)/v)\,du\right]
                         =D_R/v+o(1).                                 \tag{4}
\]
实际布朗创新独立于初始位置，式 (3) 的均方误差可用原六阶矩控制。该公式在原缺口有固定大小时保留其幅度，绝对误差尚不足以给趋零缺口的相对估计。

## 短时的局域势曲率

再取任意固定摩擦 \(\zeta\ge0\)，令 \(h(x)=x^3-3v x\)。对
\(A(t)=\mathbb E[h(C(q_0))\,C(q_t)]\) 有
\[
 A(0)=-D_R,\qquad A'(0)=A''(0)=A'''(0)=0,\qquad
 A^{(4)}(0)=-3\sum_i a_i^2
              \operatorname{Cov}\!\left(C^2,\operatorname{sech}^2(\ell_i\cdot q)\right).
                                                                         \tag{5}
\]
为算最后一项，记 \(L\) 为惯性生成元、\(p_c=c\cdot p\)。有 \(L^2C=-F-\zeta p_c\)，且
\((L^*)^2h=p_c^2h''-Fh'+\zeta p_c h'\)。在两者内积中平均独立动量，再对 \(q\) 分部积分，结果为 \(\mathbb E[(c^\mathsf T\nabla^2U c-\zeta^2\tau)h'(C)]\)。利用 \(\mathbb E h'=0\) 及 \(c^\mathsf T\nabla^2U c=\tau-\sum_i a_i^2\operatorname{sech}^2(\ell_i\cdot q)\) 即得 (5)。前三阶由动量奇偶及同一分部公式给出。有限盒中势的高阶导数与增长性允许对这些多项式观测逐次使用生成元。

## 四阶时间导数的符号及物理幅度

式 (5) 的符号可以在所有有限自由盒和任意非负磁化系数上确定。设 \(\nu_i\) 是删去原格点 \(i\) 及其所有邻接键后的单层自由 Ising 态，\(Y'=\sum_{j\ne i}a_j\sigma_j\)、\(u_i=\beta\sum_{j\sim i}\sigma_j\)，令
\[
 \Delta_i=\mathbb E_\mu Y^2-\mathbb E_{\nu_i}(Y')^2,\quad
 \lambda_i=|\ell_i|^2=s^2+\beta\deg(i),\quad
 g_\lambda(u)=\mathbb E_{N(u,\lambda)}\operatorname{sech}(Z).
\]
取足够大的固定站点强度 \(s\ge s_0(\beta)\) 即有
\[
 -\operatorname{Cov}_{\rho}\!\left(C^2,\operatorname{sech}^2(\ell_i\cdot q)\right)
 = \frac{e^{-\lambda_i/2}g_{\lambda_i}(0)}{\mathbb E_{\nu_i}\cosh u_i}
       \,\Delta_i\,[1+O_\beta(\lambda_i^{-1})] .                       \tag{6}
\]
误差是相对于该格点的实际删除损失，常数统一于体积、探针和 \(i\)。这个区别对随尺度缩小的幅度很重要。

证明时只给连续读数 \(C\) 加普通标量源 \(h\)。如先把 \(i\) 以外的自旋求和，再求 \(i\) 的高斯投影，完整连续平衡态下有精确比式
\[
   \mathbb E_h\operatorname{sech}^2(\ell_i\cdot q)=
      e^{-\lambda_i/2}\,
      \frac{\nu_i[e^{hY'}g_{\lambda_i}(u_i+h a_i)]}
           {\nu_i[e^{hY'}\cosh(u_i+h a_i)]}.
\]
分子中原密度的 \(\cosh\) 与两枚 \(\operatorname{sech}\) 抵消一枚；给定其余自旋，所余一维坐标是均值 \(u_i+ha_i\)、方差 \(\lambda_i\) 的高斯。分母中的同一个高斯积分给 \(e^{\lambda_i/2}\cosh(u_i+ha_i)\)。公共的 \(e^{h^2\tau/2}\) 已约去。分子和分母都是 \(h\) 的偶函数。令 \(J=g_{\lambda_i}/g_{\lambda_i}(0)\)，则负的二阶导数除以 (6) 前面的系数，精确等于
\[
  (\nu_i J)\Delta_i
    -\operatorname{Cov}_{\nu_i}((Y')^2,J)
    -2a_i\nu_i[Y'J']-a_i^2\nu_i J'' ,
\]
这里 \(J,J',J''\) 一律在 \(u_i\) 取值。把高斯密度写成积分并对均值求导，可见在 \(|u|\le6\beta\) 上
\(\|J-1\|_\infty+\|J'\|_\infty+\|J''\|_\infty\le C_\beta/\lambda_i\)。
这由 \(\operatorname{sech}(z)\) 的有限各阶矩和 \(g_\lambda(0)\asymp\lambda^{-1/2}\) 得到。

最后确立相对误差。原格点的精确求和给
\[
 \Delta_i=a_i^2+
 \frac{\operatorname{Cov}_{\nu_i}((Y')^2,\cosh u_i)
               +2a_i\nu_i[Y'\sinh u_i]}
      {\nu_i\cosh u_i}.                                                 \tag{7}
\]
把 \(\cosh u_i\) 对至多六枚邻点的自旋乘积展开，每个非空偶数子集的系数都是 \((\cosh\beta)^{\deg(i)}(\tanh\beta)^{|S|}\)；\(\sinh u_i\) 对每个奇数子集亦然。对固定 \(\beta>0\)，这些系数有统一正下界。对非负探针，GKS 保证每个相应的 \(\operatorname{Cov}_{\nu_i}((Y')^2,\sigma_S)\) 或 \(\nu_i(Y'\sigma_S)\) 非负。于是 (7) 同时支付所有偶子集的协方差、所有奇子集乘 \(a_i\) 的配对及 \(a_i^2\)。再将 \(J-1,J'\) 作同一个有限集合上的自旋乘积展开，每个系数至多 \(C_\beta/\lambda_i\)。它们各自的奇偶性正好对应 (7) 中的两项。这证明 (6)；没有邻点时直接只保留 \(a_i^2\) 项。

因此 \(A^{(4)}(0)\asymp_{\beta,s}\sum_i a_i^2\Delta_i>0\)，可由一次位置平衡测量、极短惯性轨迹或逐点删除的纯自旋实验读取。幅度仍有物理上限。在上述严格记录上，令 \(F_i^{\rm mag}=(Ga)_i\asymp\sqrt{h_R}\) 于正支撑内。GKS 给 \(\Delta_i\ge2a_iF_i^{\rm mag}-a_i^2\ge a_iF_i^{\rm mag}\)。上界可把 \(i\) 的原键一起从零升到 \(\beta\)；每条键的导数是 \(Y^2\) 与该键积的协方差，Lebowitz 界至多为其两个端点磁腿乘积的两倍，途中各磁腿按 GKS 至多为原值。邻点仍有 \(F_j^{\rm mag}\le C\sqrt{h_R}\)；因此 \(\Delta_i\le a_i^2+C h_R\)。在探针的正平台对下界求和，在全支撑对上界求和，得
\[
       \frac{c_{\beta,s,\varphi}}{R^3\chi_R}
           \le A^{(4)}(0)\le\frac{C_{\beta,s,\varphi}}{R^3}.           \tag{8}
\]
这个确定符号的微观导数仍随尺度消失。要从它推出原等时的四阶正缺口，必须进一步控制较长惯性时间中所有曲率贡献的有符号积分。

进一步将同一个高斯积分写成正的高斯混合，再对删点铁磁态使用两副本的偶凸函数比较，(6) 的双边正性可推广到三维原模型的**所有 \(s>0\)**。精确的尺度因子为 \(\mathbb E_\rho\operatorname{sech}^2(\ell_i\cdot q)\)；比较常数统一于 \(s\) 与自由盒。(6) 额外给出强站点行下的首项系数。全枚举的自由立方盒用惯性生成元作了独立数值对照。[全强度比较与复算](../output/kinetic-curvature.md)

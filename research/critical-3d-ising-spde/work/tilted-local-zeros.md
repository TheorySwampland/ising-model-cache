# 相距宏观距离的真角钳与远边界谐和场

2026-12-01，作者推导。在同一份精确临界三维最近邻自旋上放置几个全无体质量的近邻高斯盒，各盒只在角点使用弹簧。角旁三条边的合力精确给出本窗原磁化加独立高斯噪声。对两个相距固定倍 \(R\) 的同形窗，无界序列上有两项固定频率、尺度一致为正的角力读数。它们分别检出远窗的相关性和扣除仪器噪声后仍然存在的窗间差分。若原 Binder 趋零，两个临界角的共同坐标与相对坐标有不同的极限，后者方差由接地时的一个二点响应确定。对单个角，把弹簧减弱到超临界侧后，原 Lee–Yang 谱还确定两个有序峰、前若干个特征零点和真实局域钟的符号记忆时间下界。硬地角的三边通量在物理时间 \(R\) 上作平均，还能从同一条路径恢复该次初态的谐和远值。原模型的 Binder 正子列仍待证明。[原题](../input/problem.md) · [临界局域网](tilted-dipole-local-field.md) · [单角构造、逆刚度与局部谐和例](tilted-local-boundary.md)

## 三条边的精确测量

固定原探针 \(a_i=\varphi(i/R)/\sqrt{V_R}\) 和 \(k\) 个格点平移 \(a_{j,i}\)，令 \(Y_j=\sum_i a_{j,i}\sigma_i\)。每窗置于一个自由近邻高斯立方 \(Q_j\)，有独立的实坐标和相同刚度 \(K>0\)。可取不交的盒并将各自的角 \(x_j\) 留在源外。原自旋都来自同一无限体积自由态 \(\mu\)，保留盒间的全部原 Ising 键。令 \(V_j=H_{j,x_j}\)，在全体 \(V\) 上加使积分有限的势 \(W(V)\)。最常用的是逐角弹簧或硬钳。在盒 \(j\) 内的作用为 \(K\sum_{i\sim l}(H_{j,i}-H_{j,l})^2/2-\sum_i a_{j,i}\sigma_i H_{j,i}\)，每条边计一次。

以 \(V_j,H_{j,i}-V_j\) 为坐标，记 \(C^D_j=(KL_{Q_j\setminus x_j}^{D})^{-1}\) 为在角点接地的格林核，在该角延成零。若 \(G_j=(KL_{Q_j})^{-1}_\perp\)，则 \(C^D_j(i,l)=G_j(i,l)-G_j(i,x_j)-G_j(x_j,l)+G_j(x_j,x_j)\)。它逐元非负且由三维 Neumann 格林对角界一致上盖 \(C/K\)。设 \(A_j=\operatorname{diag}(a_{j,i})\)，用零把核扩到各盒外。角点完全接地后真实自旋律为 \(\nu\)。对于任意允许的角势，
\[
  d\nu\propto e^{\sigma^{\mathsf T}B\sigma/2}\,d\mu,\qquad
  B=\sum_j A_j C_j^D A_j,\qquad
  dP(V,\sigma)\propto e^{-W(V)+\sum_j V_jY_j}\,dV\,d\nu .
  \tag{1}
\]
硬钳把相应的 \(dV_j\) 换成点质量。给定 \(V,\sigma\)，各盒差场独立，其均值为 \(C^D_j A_j\sigma\)，协方差为 \(C^D_j\)。这直接推广单盒的精确接地公式。[单角公式 (18)](tilted-local-boundary.md)

令 \(\mathbf b_j\) 在三个角邻点上取 \(K\)，别处取零。接地格点上 \(KL^D\mathbf 1=\mathbf b_j\)，故 \(C_j^D\mathbf b_j=\mathbf1\) 及 \(\mathbf b_j^{\mathsf T}C_j^D\mathbf b_j=3K\)。因此实际局部读数满足
\[
  J_j=K\sum_{y\sim x_j}(H_{j,y}-H_{j,x_j})+a_{j,x_j}\sigma_{x_j}
       =Y_j+\sqrt{3K}\,Z_j,\qquad Z\sim N(0,I_k),\quad Z\perp(V,\sigma).
  \tag{2}
\]
这是同一概率空间上的等式。只要角在源外，读数只用四个实际高斯坐标。任意角势下，给定全体角值也能直接把 \(J\) 的联合特征函数除以 \(e^{-3K|t|^2/2}\) 得到自旋磁化的联合特征函数。沿单一正磁源，特征零点也完全保留。

## 不同窗口的有界正响应

取 \(z_R\) 为长度与 \(R\) 同阶的非零格矢，令 \(a_j\) 为 \(a\) 在 \(n_j z_R\) 处的平移，其中 \(n_j\) 是预定的不同整数。可取 \(z_R\) 为充分大固定倍的轴向位移以使整盒分开。对原态的一维平移协方差记 \(\Gamma_R(n)=\mu(Y_0Y_{nz_R})\)。有
\[
  0\le \Gamma_R(n)\le C_\varphi/(1+|n|),\qquad
      \lambda_{\min}\big(\Gamma_R(n_i-n_j)\big)_{i,j=1}^k\ge b>0 .
  \tag{3}
\]
常数可依赖位移的尺度上下界和所选有限数组。事实上 MMS 单调性给 \(G(y)\le C\chi_s/s^3\) 于 \(|y|_\infty\ge s\)，其中 \(G(y)=\mu(\sigma_0\sigma_y)\)。滑动尺度红外界给 \(\chi_s/s^2\le C\chi_R/R^2\) 于 \(s\ge R\)。两远窗逐点用 \(s\asymp |n|R\)，再用 \((\sum_i a_i)^2\le C_\varphi R^3/\chi_R\)。剩下有界 \(n\) 用方差一。由正定性，\(\Gamma_R\) 是单位圆上一概率测度的 Fourier 系数。平方和一致有界使该测度相对于归一 Haar 测度有一致 \(L^2\) 有界密度。对单位系数向量 \(v\)，令 \(P_v(\theta)=\sum_jv_j e^{\mathrm i n_j\theta}\)。当 \(\delta\downarrow0\)，\(\{|P_v|\le\delta\}\) 的 Haar 质量对 \(v\) 一致趋零，否则取系数的收敛子列，与非零三角多项式的零集有限矛盾。选定 \(\delta\)，由 Cauchy–Schwarz，该集合的谱质量至多一半，给 \(b=\delta^2/2\)。两窗也可直接将 \(Y_0-Y_{mz_R}\) 写成 \(m\) 个平移差之和，取固定 \(m\) 使 \(\Gamma_R(m)\le1/2\)。[MMS 与滑动尺度界，§5.1、定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) · [原探针方差归一](sparse-tilt.md)

还有一个确定的无界尺度列，使以上所有不同窗的 \(\Gamma_R(n_i-n_j)\ge b'>0\)。取无界四进半径 \(T\) 满足 \(\chi_T\ge 2\chi_{T/4}\)。若所有充分大四进半径均违反此式，则 \(\chi_T=O(T^{1/2})\)，与临界下界 \(\chi_T\gtrsim T\) 矛盾。由计数，某点 \(w\) 满足 \(T/4<|w|_\infty\le T\) 及 \(G(w)\ge c\chi_T/T^3\)。MMS 给 \(G(y)\ge G(w)\) 于 \(3|y|_\infty\le T/4\)。取 \(R=\lfloor T/C_0\rfloor\)，用充分大的固定 \(C_0\) 把所有窗的差集同时放入该内区。由 \(\chi_T\ge\chi_R\)、\(T\asymp R\) 及 \((\sum_i a_i)^2\asymp R^3/\chi_R\) 得所述下界。这里只产生一条尺度序列。[临界尺度输入](thermal-window.md) · [MMS 内球比较及源外读数](tilted-spatial-fluctuation.md)

记 \(\Sigma=\operatorname{Cov}_{\nu}(Y)\)，\(D=3-\mu Y_0^4\)。取固定大 \(K\)，下界可从 (3) 保留到 \(\Sigma\)，且在上述尺度 \(\Sigma_{ij}\ge b'\) 对 \(i\ne j\) 成立。其证明同时控制四点。令 \(a_\Sigma=\sum_j a_j\)。由 (1) 和原磁腿，\(BGa_\Sigma\le (C k^2/K)a_\Sigma=:q a_\Sigma\)。沿正耦合从零增至 \(B\)，已有插值给 \(0\le G_\nu-G\le G(I-BG)^{-1}-G\) 逐元，故在任两窗上的改变量为 \(O_k(q)\)，可选 \(K\) 使矩阵扰动范数小于 \(b/2\)。对负四点的同一插值、逐键单调性和正探针四次根三角不等式给
\[
  D\le-\kappa_{4,\nu}(Y_j),\qquad
  -\kappa_{4,\nu}\!\left(\sum_jY_j\right)\le (1-q)^{-4}k^4D .
  \tag{4}
\]
这些估计也适用于先穷竭自由自旋盒。[耦合插值 (3)–(6)](interaction-interpolation.md) · [Ursell 单调性勘误](https://arxiv.org/abs/2611.09151) · [正锥四次根的用法](slow-force-response.md)

在两个角都硬钳至零的实际系统中，取充分小的固定 \(t>0\)。上述无界序列上同时有
\[
   E[\sin(tJ_1)\sin(tJ_2)]\ge c_K t^2,\qquad
   1-e^{3Kt^2}E\cos(t(J_1-J_2))\ge c'_K t^2 .
   \tag{5}
\]
第一项由 (2) 等于 \(e^{-3Kt^2}E_\nu[\sin(tY_1)\sin(tY_2)]\)，主项系数为 \(\Sigma_{12}\)。第二项等于 \(1-E_\nu\cos(t(Y_1-Y_2))\)，主项系数为该差方差的一半。两个 Taylor 误差均为 \(O(t^4)\)，因为正源 \(\sum_j Y_j\) 的零场 Wick 上界和各分量的同一上界给一致四阶矩。系数的正性来自空间二点估计。它们同时区别独立的中心对称磁力与完全相同的两个磁力，包括原 \(D\) 未知的尺度。

## 接地时真正选中的谐和偏移

在前述硬地实验中，每角另取一个以该角为顶点、边长 \(l_R\to\infty,\ l_R/R\to0\) 的小立方。记 \(T_{j,R}\) 为其真实 \(H\) 平均。沿任何 \(\mathcal L_\nu(Y)\Rightarrow\mathcal L(Y^*)\) 的子列，若各角对角 \(g_{j,R}=G_j(x_j,x_j)\to g_j>0\)，则
\[
   (Y,T_R)\ \Longrightarrow\
    \big(Y^*,\, (g_jY_j^*+\sqrt{g_j}\,\xi_j)_j\big),\qquad
      \xi\sim N(0,I_k),\quad \xi\perp Y^* .
   \tag{6}
\]
这些 \(T_{j,R}\) 是局部极限中向外读到的谐和值。证明可直接在有限格上进行。取独立的均值零 Neumann 场 \(\Phi_j\sim N(0,G_j)\)，与全部自旋独立。接地差场噪声精确为 \(\Phi_{j,i}-\Phi_{j,x_j}\)，其确定部分在盒 \(j\) 为
\[
   (g_{j,R}-G_j(i,x_j))Y_j
      +(G_j A_j\sigma)_i-(G_j A_j\sigma)_{x_j}.
\]
每列平方和至多 \(C R/K^2\)，\(\sum_i a_{j,i}^2\le C/\chi_R\)，故后两项逐构形至多 \(C_K\sqrt{R/\chi_R}=o(1)\)，这里采用已给的原临界 \(\chi_R\gtrsim R^{4/3}\)。小盒平均 \(\bar\Phi_j\) 的方差至多 \(C/(K l_R)\)，由体窗到均匀荷的 Neumann 能量界给出。于是平均的 \(G_j(i,x_j)=\operatorname{Cov}(\bar\Phi_j,\Phi_{j,x_j})\to0\)。角对角收敛到相同八分格的 \(g_j\) 可用余弦积分。接地后 \(Y_j\) 方差一致有界，得到 (6)，且近似误差趋零于 \(L^2\)。[角点 Green 核、列平方和及体窗能量 (5)–(9)](tilted-local-boundary.md) · [原三维尺度估计 (1)](sparse-tilt.md)

同一个谐和混合也由三边微观读数确定。在八分格给无穷远常值 \(t\) 并令角点为零，三边通量的均值是 \(t/g\)，因为 \(K\sum_{y\sim x}(g-G^\infty_{yx})=1\)。给远值后的条件噪声方差为 \(3K-1/g\)。在零远值无钳 GFF 中，\(K\sum_{y\sim x}(\Phi_y-\Phi_x)\) 方差为 \(3K\)，与 \(\Phi_x\) 的协方差为 \(-1\)，再给定角值即可。用这个高斯的非零特征函数除 (2)，恰恢复 (6)。因此在 (5) 的尺度上，实际谐和向量具有处处正的联合密度、非零的窗间协方差 \(g_i g_j\lim\Sigma_{ij}\)，以及严格正定的扣噪磁力协方差。独立远值和落在确定低维图上的共同远值都可产生相同的单角局部规格，但实际的联合远值排除这两类混合。若 \(D\to0\)，则 \(Y^*\) 本身为 \(N(0,\lim\Sigma)\)。确实，对每枚非负线性组合，(4) 和方差界使 Lee–Yang 对数母函数在有界实源取高斯极限。各分量有统一指数矩，正坐标开集上的 Laplace 变换唯一确定联合律。总可先抽出协方差收敛子列。

## 两枚临界弹簧的共同响应

取 (5) 的两窗，\(\sigma_j^2=\Sigma_{jj}\)，\(X_j=Y_j/\sigma_j\)，\(\rho=\Sigma_{12}/(\sigma_1\sigma_2)\)。这里的 \(\sigma_j\) 是接地实验的标准差，单站硬自旋仍用带站标的 \(\sigma_i\)。由 (3)–(4)，\(\rho\) 位于 \((0,1)\) 的固定紧区间。令每枚弹簧刚度为 \(\lambda_j=(1+\rho)\sigma_j^2\)，把真实角点按 \(W_j=\sqrt{\lambda_j}V_j\) 标度。所需二点数据均取自同一硬钳构形的三边读数 (2)。写
\[
  s=(W_1+W_2)/\sqrt2,\quad r=(W_1-W_2)/\sqrt2,\qquad
  U=(X_1+X_2)/\sqrt{2(1+\rho)},\quad L=(X_1-X_2)/\sqrt{2(1+\rho)} .
\]
此时 \(\nu U^2=1,\ \nu(UL)=0,\ v:=\nu L^2=(1-\rho)/(1+\rho)<1\)。记 \(D_U=-\kappa_{4,\nu}(U)\asymp D\)，上下界由 (4)、每个窗在 \(U\) 中有一致正权及负四点张量非负得到。令 \(\Delta(s)=s^2/2-\log\nu e^{sU}\) 和 \(I=\int e^{-\Delta(s)}ds\asymp D_U^{-1/4}\)。设 \(D\to0\)。在两只弹簧的真实联合平衡中，
\[
  \left\|\mathcal L(s,r)
     - I^{-1}e^{-\Delta(s)}\,ds\ \otimes\ N\big(0,(1-v)^{-1}\big)
    \right\|_{\rm TV}\longrightarrow0 .
  \tag{7}
\]
这里宽模只有一份。对接独立临界盒的已知归一公式使用先固定窗再选距离。(7) 使用同一份原自旋及固定倍距。[标量临界包络](sparse-tilt.md) · [独立盒的端口公式 (17)](tilted-local-boundary.md)

证明由 (1) 出发，角值的未归一密度恰为 \(f(s,r)=e^{-(s^2+r^2)/2}\nu e^{sU+rL}\)。在 \(|r|\le |s|\) 两个源同号。对任一非负格点系数向量 \(b\)，压力缺陷 \(\frac12\nu(b\cdot\sigma)^2-\log\nu e^{b\cdot\sigma}\) 对各源系数不减。沿从零到 \(b\) 的线段积分二点逐项零场上界即得其一阶偏导非负。由 \(|L_i|\le U_i\) 及翻号，该缺陷夹在 \(\Delta(|s|-|r|)\) 与 \(\Delta(|s|+|r|)\) 之间。这同时给 \(f\le e^{-(1-v)r^2/2}\)。在 \(|r|>|s|\) 两个窗的场异号，FKG 把两份反向单调的指数乘积上盖为两份期望之积。分别用单窗方差一的 Lee–Yang 界，得 \(f\le e^{-\rho(s^2+r^2)/(2(1+\rho))}\)。后一步消去可能沿反对角延伸的第二个宽模。

令 \(\epsilon=D_U^{1/4}\)。在 \(\epsilon|s|\le M,\ |r|\le M,\ |s|\ge|r|\)，标量乘积给 \(|\Delta'(x)|\le D_U |x|^3/6\)，故 \(f=e^{-\Delta(s)-(1-v)r^2/2}(1+o_M(1))\)。为控制全轴，在 \(|r|\le |s|/2\) 用 \(f\le e^{-\Delta(|s|/2)-(1-v)r^2/2}\)，标量包络给 \(\epsilon s\) 的一致高斯尾。在 \(|r|>|s|/2\) 用上述同号或异号上界，其总积分为 \(O(1)=o(I)\)。这证明 (7)，且 \(\int f=(1+o(1))I\sqrt{2\pi/(1-v)}\)。

若只在第一角外加弹簧 \(\eta(W_1-u)^2/2\)，其中 \(\eta>0,u\) 固定，则对任意实 \(p,q\) 有
\[
  E e^{\mathrm i(pW_1+qW_2)}
   =\exp\!\left[\mathrm i u(p+q)-\frac{(p+q)^2}{2\eta}
                    -\frac{q^2}{1-v}\right]+o(1).
  \tag{8}
\]
事实上整对角值在总变差中近于 \(W_1\sim N(u,\eta^{-1})\)，\(W_2-W_1\sim N(0,2/(1-v))\)，二者独立。其相对于未加外钳的归一因子为 \((1+o(1))\,2\sqrt{\pi/\eta}/I\)。不能直接在 (7) 的总变差余项中条件化这个稀薄区间。对 \(f(s,r)e^{-\eta(W_1-u)^2/2}\) 应用主控收敛时，同号区由 \(e^{-(1-v)r^2/2-\eta(W_1-u)^2/2}\) 可积控制，异号区已有全平面高斯界。在固定 \(s,r\) 由 (4) 后的二维高斯收敛得 \(f-e^{-(1-v)r^2/2}\to0\)。再用 \(ds\,dr=\sqrt2\,dW_1\,dr\) 得常数。特别只有第一角移靶 \(u\)，第二角的均值也移动同一个 \(u\)，额外差分能量 \(2/(1-v)=(1+\rho)/\rho\) 仍为严格正的可计算量。该检验没有使用原 Binder 的值来调刚度。

另可直接采用有总单位体质量的旧局域网，此时用原 \(\mu\) 的 \(\rho_0=\mu Y_1Y_2\)，把每个本站耦合减为 \(a_j/\sqrt{1+\rho_0}\)，两个盒各自取同形的读出角。盒均值服从 (7) 的渐近式，其中 \(\nu,X,\rho\) 分别换为 \(\mu,Y,\rho_0\)。实际角差坐标多出方差 \(g_R=[(KL+N^{-1})^{-1}_\perp]_{xx}\) 的独立高斯噪声。若在真实第一角外加 \(\eta(H_{1,x}-u)^2/2\)，公式 (8) 的 \(q^2/(1-v)\) 换成 \(q^2[(1+\rho_0)/(2\rho_0)+g_R]\)。这里也需要控制稀薄钳的归一误差。给两个盒均值 \(z_1,z_2\)，记 \(a'_j=a_j/\sqrt{1+\rho_0}\)、\(G=(KL+N^{-1})^{-1}_\perp\)、\(Q=\sum_j(A'_j\sigma)^{\mathsf T}G(A'_j\sigma)\)，\(d_j=(GA'_j\sigma)_x\)。实际角端点的条件高斯为 \(z_j+d_j+N(0,g_R)\)，参考自旋加权为 \(e^{Q/2}\)。同一列平方和给 \(\max|d_j|=O(\sqrt{R/\chi_R})=o(1)\) 逐构形。原局域网的两段热核和指数界逐盒相加，给 \(E_z Q\le C_K[\chi_R^{-1/3}+|z|^2/R]\)、\(E_z e^{pQ}\le C_{K,p} e^{C_{K,p}|z|^2/R}\) 对任何固定 \(p>0\) 成立。其中逐项二点界用于 \(|\operatorname{Cov}_z(\sigma_i,\sigma_l)|\le G^{\rm spin}_{il}\)，任意符号均值用 \(|E_z\sigma_i|\le\sum_j |z_j|(G^{\rm spin}a'_j)_i\)。因 \(\sup_i a_{j,i}(G^{\rm spin}a'_l)_i\le C/N\) 对所有固定的窗对成立，旧的均值平方型界 \(C|z|^2/R\) 保持。故 \(E_z|e^{Q/2}-1|\to0\) 在 \(\epsilon |z|\) 有界时一致，且在未钳实验可将全轴包络乘 \(e^{C|z|^2/R}\)，因 \(R\sqrt D\to\infty\)。加钳后先积分第一枚高斯噪声，得到 \(C e^{-c(z_1-u)^2}\) 的上界。它与同号区的差坐标高斯一起吸收上述 \(e^{C|z|^2/R}\)。固定 \(z\) 处用 \(d_j=o(1)\)、\(E_z|e^{Q/2}-1|=o(1)\)，得不曾归一的极限为沿共同端口平移的 Lebesgue 测度乘一个差坐标高斯。两独立角噪声给该差坐标添 \(g_R\)。这也证明加真钳后的特征函数比较。[局域网的热核及指数估计](tilted-dipole-local-field.md) · [真实端口的密度比较 (15)](tilted-local-boundary.md)

## 减弱一枚角弹簧后的特征零点和热浴时钟

回到无体质量的单盒角，取接地律 \(\nu\)、\(\sigma^2=\nu Y^2\)、\(X=Y/\sigma\)，令 \(d=-\kappa_{4,\nu}(X)\asymp D\)。实际角 \(V\) 加刚度 \(\lambda>0\) 的弹簧，令 \(s=\sigma V,\ \alpha=\sigma^2/\lambda\)。由 (1) 得 \(s\) 的密度正比于 \(e^{-s^2/(2\alpha)}M(s)\)，其中 \(M(s)=\nu e^{sX}\)。各尺度的 \(X\) 都有界，故 Lee–Yang 乘积的独立高斯因子为零。否则正实轴上会有二次指数增长。按重数记其正特征零点为 \(\zeta_j\)，\(c_j=\zeta_j^{-2}\)，有
\[
   M(s)=\prod_j(1+c_js^2),\qquad
   \sum_jc_j=\tfrac12,\qquad \sum_jc_j^2=d/12 .
   \tag{9}
\]
对 \(1<\alpha\le C\)，写 \(\delta=(1-\alpha^{-1})/2\)。唯一的峰平方 \(b>0\) 由 \(\sum_j c_j/(1+c_j b)=1/(2\alpha)\) 决定。令 \(r_j=c_jb/(1+c_jb)\)、\(S=\sum_j r_j^2\)。有
\[
   b\ge 12\delta/d,\qquad S\ge 12\delta^2/d,\qquad
   \sqrt S\,(s^2/b-1)\ \Longrightarrow\ N(0,1)
       \quad\text{若 }\delta/\sqrt d\longrightarrow\infty .
   \tag{10}
\]
最后收敛在总变差中成立。符号在每个有限尺度都是独立的公平符号。因而 \(s/\sqrt b\) 趋于公平的 \(\pm1\)。已知临界窗的外侧允许 \(\alpha-1\downarrow0\)。也可直接设尺度无关的 \(\lambda=1/2\)，这时 \(\sigma^2\ge1\) 给 \(\alpha\ge2\)，大固定 \(K\) 给一致上界。[单角改变逆刚度的精确操作](tilted-local-boundary.md) · [正源零点乘积](magnetic-tail.md)

证明把 \(s^2=u\) 的对数权写作 \(F(u)=-u/(2\alpha)+\sum_j\log(1+c_ju)\)。其导数严格递减至 \(-1/(2\alpha)\)，在零点为正。峰式给 \(\sum c_jr_j=\delta\)，用 \(r_j\le c_j b\) 和 Cauchy–Schwarz 即得 (10) 的两侧下界。对 \(y\ge0\) 有精确恒等式
\[
    F(by)-F(b)=\sum_j\{\log[1+(y-1)r_j]-(y-1)r_j\}.
    \tag{11}
\]
右边至多 \(-cS(y-1)^2/[1+|y-1|]\)，在 \(|y-1|\le1/2\) 还至少为 \(-CS(y-1)^2\)。实际 \(y\) 密度另乘 \(y^{-1/2}\)，其归一积分在扣除 \(e^{F(b)}\) 后与 \(S^{-1/2}\) 同阶。于 \(y=1+t/\sqrt S\) 用 \(\sum r_j^3\le S\) 展开 (11)，在紧 \(t\) 上趋 \(-t^2/2\)。上界控制两尾，靠近零的可积因子只付 \(O(\sqrt S e^{-cS})\)。这给 (10) 及任意固定 \(\eta>0\) 的 \(P(|s^2/b-1|>\eta)\le C_\eta e^{-c_\eta S}\)。并有 \(E|\,|s|/\sqrt b-1|^j\le C_j S^{-j/2}\) 对每个固定 \(j\) 成立。

实际未归一角 \(V\) 的第 \(m\) 个正特征零点记为 \(\omega_m\)。沿 (10) 的序列，对每个固定 \(m\ge1\)，
\[
      \omega_m\,\frac{\sqrt b}{\sigma}\longrightarrow
           \big(m-\tfrac12\big)\pi .
   \tag{12}
\]
由 (11) 的尾界，\(s/\sqrt b\) 的特征函数在复平面紧集一致收敛到 \(\cos\)。其简单零点用 Rouché 定理定位。实际角值全部零点都在实频率上，因为给定自旋后的 \(s=\alpha X+\sqrt\alpha Z\)，此时 \(X\) 的边际为 \(e^{\alpha X^2/2}\nu\) 归一后所得零场铁磁 Ising 态，\(Z\) 独立。其特征函数为该正磁源的 Lee–Yang 特征函数乘无零点高斯因子。与 (2) 合用时，可以在同一块角旁装置上另一轮用硬地谱校准 \(b\)，再用松角的实际局部坐标测 (12)。

令全部 \(H\) 坐标运行单位迁移率近邻 Langevin，并允许原自旋同时按任何对该联合态可逆的单站钟更新。对截在 \([-1,1]\) 的 \(f(V)=2\sigma V/\sqrt b\)，有 \(\mathcal E(f,f)\le (4\sigma^2/b)P(s^2/b\le1/4)\le C b^{-1}e^{-cS}\)。用 \(E(f_t-f_0)^2\le2t\,\mathcal E(f,f)\) 及稳态中心区概率，对任意 \(t\ge0\) 得
\[
     P\{\operatorname{sign}V_t\ne\operatorname{sign}V_0\}
         \le C(1+t/b)e^{-cS}.
   \tag{13}
\]
式 (13) 测量相隔两时的符号。在有限自由自旋近似中，联合谱隙也至多为 \(C b^{-1}e^{-cS}\)，由同一试函数的方差趋一得到。对固定减弱量，\(S\ge c/D\)，这比临界角的多项式记忆下界长。它是减弱弹簧后产生的真实有序化。原临界强度的弹簧在未失谐时是否已有尺度一致的固定回返质量，仍需控制。

## 用硬地角的局域热流逐样本读取远值

在 (6) 的全体硬地角上回到真实平稳态，非角高斯坐标作单位迁移率最近邻 Langevin，全部自旋按真实可逆局部热浴活动。每个角距本窗磁源至少 \(cR\)。用物理时间 \(T=R\)，只读三条角边的时间平均 \(\overline J_{j,T}=T^{-1}\int_0^T J_j(t)\,dt\)。若 \(T_{j,R}(0)\) 是 (6) 中由同一初始构形定义的远值读数，则
\[
   \left\|\overline J_{j,R}-\frac{T_{j,R}(0)}{g_{j,R}}\right\|_2
        \le C_K\left[R^{-1/4}+\sqrt{R/\chi_R}+l_R^{-1/2}\right].
   \tag{14}
\]
所以通过两枚硬钳旁的单位物理钟可直接恢复同一份随机远值。特别在 (5) 的无界序列，两个有界时间读数的协方差可取固定正下界，例如取充分小的固定 \(t>0\) 和 \(\sin(t\overline J_{j,R})\)。其极限的协方差主项仍为 \(t^2\lim\Sigma_{12}\)，由 (6) 中统一四阶矩控制误差。

先保持自旋初态不动，在同一初始高斯场和同一布朗噪声上运行参考接地 OU 过程。对一只角暂略窗标，写 \(D_0=KL^D,\ g_R=G(x,x)\)，仍用 (2) 的 \(\mathbf b=D_0\mathbf1\)。冻结读数是 \(Y+F(t)\)，其中 \(F\) 是与全体自旋独立的平稳中心高斯过程，且
\[
 \begin{split}
  k_R(t)&=E F(t)F(0)
       =\mathbf b^{\mathsf T} e^{-tD_0}\mathbf1
       =K\sum_{y\sim x}P^{Q}_y(\tau_x>t),\\
  E[F(t)(-\Phi_x/g_R)]&=\frac{1-1/N}{g_R}
              -\frac1{N g_R}\int_0^t k_R(s)\,ds .
 \end{split} \tag{15}
\]
这里 \(\Phi\) 正是 (6) 的初态 Neumann 场。第一行由 \(C^D\mathbf b=\mathbf1\) 得到。第二行在 \(t=0\) 时的初态协方差列是 \(h_i=1-G(i,x)/g_R\)，其中 \(h_x=0\)。因 \(KLG(\cdot,x)=e_x-\mathbf1/N\)，在未钳站点 \(D_0h=\mathbf1/(N g_R)\)，且 \(\mathbf b^{\mathsf T}h=(1-1/N)/g_R\)。积分 \(\mathbf b^{\mathsf T} e^{-tD_0}h\) 的导数即得第二行。

在无限八分格中 \(K\sum_{y\sim x}P_y(\tau_x=\infty)=1/g_\infty\)，由 \(P_y(\tau_x<\infty)=G^\infty(y,x)/g_\infty\) 及角上的格林方程得到。其存活概率与极限之差为 \(O_K((1+t)^{-1/2})\)。事实上 \(g_\infty P_y(t<\tau_x<\infty)\le\int_t^\infty p_s(y,x)\,ds\)，按 \(\tau_x\) 作强 Markov 并用反射三维热核 \(p_s(y,x)\le C_K(1+s)^{-3/2}\)。在 \(t\le R\) 时，有限盒与无限八分格的游走可耦合到第一次接触远面，概率误差为 \(C e^{-c_K R}\)，由速率固定的坐标指数鞅得到。\(g_R=g_\infty+O_K(\log(2R)/R)\) 已有角余弦积分估计。[角点积分和误差](tilted-local-boundary.md)

对 (15) 的第一行作 \(2T^{-2}\int_0^T(T-t)k_R(t)dt\)，得到冻结噪声时间平均的方差为 \(1/g_R+O_K(R^{-1/2})\)。第二行给该平均与 \(-\Phi_x/g_R\) 的协方差为 \(1/g_R+O_K(R/N)\)，故两者的 \(L^2\) 距离至多 \(C_K R^{-1/4}\)。真实自旋移动只在高斯方程的驱动上引入 \(A_j(\sigma(t)-\sigma(0))\)。源距三个被读站均有宏观间隔，Duhamel 积分中 \(e^{-tD_0}\) 到达源的行和在 \(t\le R\) 至多 \(C e^{-c_K R}\)。即使逐构形取所有自旋差的最大值二，两套时间读数的差仍指数小。最后用 (6) 证明中的初态比较 \(T_{j,R}(0)=g_{j,R}Y_j-\Phi_{j,x_j}+O_{L^2}(\sqrt{R/\chi_R}+l_R^{-1/2})\)，得到 (14)。这里趋近的噪声方差 \(1/g_\infty\) 是实际角点逃逸容量，取长时间平均仍保留了这一份初态谐和随机量。[真实局域钟与远源传播界](tilted-local-delayed-pin.md)

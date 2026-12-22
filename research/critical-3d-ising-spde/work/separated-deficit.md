# 四点缺口按自身幅度归一后的空间极限

2026-11-30，作者推导。即使原临界磁化场的 Binder 缺口 \(D_R\) 趋零，仍可选择一串保留既有幂次下界的尺度，使四个点两两相距宏观距离的部分占**整个缺口**的固定比例。除以 \(D_R\) 后得到一个非零、在任何碰撞对角上均无质量的正测度。在高斯化假设下，它给出原磁化压力在有界实场上的首项非高斯修正。尤其是，两处远离观测区的普通磁源同时打开时，能产生可定号的联合效应。

## 用四阶量选择尺度

沿用[题面](../input/problem.md)的无限体积临界自由态、固定探针 \(\varphi\)、其方差 \(V_R\)，及 \(X_R(f)=M_R(f)/\sqrt{V_R}\)。记 \(q(x_1,x_2,x_3,x_4)=-\kappa_\mu(\sigma_{x_1},\ldots,\sigma_{x_4})\ge0\)，重复格点也包括在内。以 \(K(u_1,u_2,u_3,u_4)\) 表示用格点系数 \(u_i\) 对 \(q\) 作四线性求和，\(K(u)=K(u,u,u,u)\)。对非负系数，\(K(u)^{1/4}\) 平移不变、单调，并满足正锥三角不等式。还可使用
\[
 K(u,u,v,v)\le (7/3)\sqrt{K(u)K(v)}.                                 \tag{1}
\]
把 \(u,v\) 各缩至四阶量为一，对 \(u+v\) 的四次展开保留两个纯项和系数为六的二二项即可；退化情形用逼近。[四阶矩阵比较与正锥三角不等式](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md)

写 \(Q_r=[0,r)^3\cap\mathbb Z^3\)、\(K_r=K(\mathbf1_{Q_r})\)、\(H_r=r^{-3}\sqrt{K_r}\)，均取整数 \(r\ge1\)。以 \(\varphi_R(x)=\varphi(x/R)\)。用有界个平移的 \(Q_R\) 覆盖 \(\varphi_R\) 的支撑，再用有界个 \(\varphi_R\) 正平台的平移覆盖 \(Q_R\)，由三角不等式得 \(K_R\asymp_\varphi K(\varphi_R)\)。二点的同一覆盖给 \(V_R\asymp_\varphi R^3\chi_R\)，其中 \(\chi_R=\sum_{|z|_\infty\le R}\mu(\sigma_0\sigma_z)\)。所以
\[
                   H_R\asymp_\varphi \chi_R\sqrt{D_R}.
\]
有限个很小的整数尺度可直接用 \(K_r>0\) 的格盒定义，不要求那里的 \(\varphi_R\) 非空。

以 \(d_N=N^{-2/5}[\log(2+N)]^{-7/5}\) 记仓库的电流下界。在给出该下界的同一无界整数序列 \(N\)，有 \(D_N\ge c_\varphi d_N,\ \chi_N\ge cN^{3/2}\)，且
\[
       \chi_s\le C(s/N)^{3/2}\chi_N,\qquad 1\le s\le N .
\]
最后一个界由轴向记录的上包络 \(G(z)\le Cg_N(N/(1+|z|_\infty))^{3/2}\) 分壳求和及 \(\chi_N\asymp N^3g_N\) 得出。[电流容量原稿式 (64)](../../critical-3d-ising-non-gaussian-tangent/work/ope-current.md#combined-lower-bound-without-a-bounded-height-hypothesis) · [轴向记录 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [向固定正探针的转移](spatial-field-screen.md)

固定 \(0<\gamma<13/10\)。在 \(1\le r\le N\) 上最大化 \(H_r/r^\gamma\)，并列时取最大尺度 \(R\)。由于 \(H_N/N^\gamma\gtrsim N^{13/10-\gamma}[\log(2+N)]^{-7/10}\to\infty\)，这些 \(R\) 趋于无穷，且
\[
 \frac{H_r}{H_R}\le(r/R)^\gamma\ (r\le R),\qquad
 D_R\ge c D_N(N/R)^{3-2\gamma}\ge c'_\gamma d_R .                   \tag{2}
\]
第二项先用 \(H_R\ge (R/N)^\gamma H_N\)，再用上述 \(\chi_R/\chi_N\) 界。相对于 \(d_R\) 的下界含因子
\((N/R)^{13/5-2\gamma}[\log(2+R)/\log(2+N)]^{7/5}\)；它有固定正下界，且若 \(N/R\to\infty\) 则趋于无穷。因此当选择的尺度向小端移去无界倍数时，得到的是比原幂次基线更大的比例。新 \(R\) 一般只能使用 (2)，该选择没有把所有原轴向记录性质搬到 \(R\)。

## 四个位置在归一后的测度中分离

定义局部有限正测度
\[
 \mathsf U_R=\frac1{K(\varphi_R)}
 \sum_{\mathbf x}q(\mathbf x)\,\delta_{(x_1/R,\ldots,x_4/R)} .
\]
其 \(\varphi^{\otimes4}\) 积分等于一。任意固定紧盒 \(B\subset\mathbb R^3\) 都有 \(\sup_R\mathsf U_R(B^4)<\infty\)，由前述有限平移覆盖得到。对 (2) 的尺度以及 \(R^{-1}\le\delta\le1\)，有
\[
 \mathsf U_R\{(y_1,\ldots,y_4)\in B^4:\min_{i<j}|y_i-y_j|_\infty\le\delta\}
       \le C_{B,\varphi,\gamma}(\delta+R^{-1})^\gamma .               \tag{3}
\]
对一个指定点对，取 \(r=\max\{1,\lfloor\delta R\rfloor\}\)，由 \(O_B((R/r)^3)\) 个边长 \(r\) 的格盒覆盖第一个点。第二个点落在相应盒的有界倍扩张中，其余两个点落在 \(RB\) 中。用 \(q\ge0\) 及 (1)，每盒贡献至多 \(C_B\sqrt{K_r K_R}\)，其中倍大格盒用有界个平移及正锥三角不等式控制。相加并除以 \(K(\varphi_R)\)，得到 \(C_BH_r/H_R\)。对六个点对求和即可。

取进一步的模糊收敛子列 \(\mathsf U_R\to\mathsf U\)。极限仍有 \(\mathsf U(\varphi^{\otimes4})=1\)，(3) 使六个碰撞对角的质量都为零。因此存在四个预先固定、紧支撑、非负光滑探针 \(f_i\le\varphi\)，支撑之间均有固定正距离，且
\[
 -\kappa_\mu(X_R(f_1),X_R(f_2),X_R(f_3),X_R(f_4))
    =D_R\,[\,\mathsf U(f_1\otimes f_2\otimes f_3\otimes f_4)+o(1)\,],
 \qquad \mathsf U(f_1\otimes f_2\otimes f_3\otimes f_4)>0 .           \tag{4}
\]
具体可在 \(\varphi^{\otimes4}\mathsf U\) 的一个非碰撞支撑点周围取四个不交开球，以光滑截断乘 \(\varphi\) 取得该积测区内的正质量。以往已知方差归一的场极限的四阶分布在对角上无接触质量；(3) 用的是含 \(D_R^{-1}\) 的另一种归一化，在四阶场极限本身为零时仍有内容。[已有的 Schwinger 测度与接触结论](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md)

## 有界外场下的首项压力

若 \(\limsup D_R>0\)，已有紧性与矩传递即给所求的非高斯子列。以下考虑 \(D_R\to0\)。对固定个数的紧支撑测试，包括带符号测试，令 \(g_t=\sum_j t_j f_j\)。在每个固定有界的参数复多圆盘上，
\[
 \log\mu e^{X_R(g_t)}
   =\tfrac12\mu X_R(g_t)^2
      -\frac{D_R}{24}\mathsf U_R(g_t^{\otimes4})
      +O_{f,L}(D_R^{3/2}).                                          \tag{5}
\]
对任一固定阶参数导数亦有这一余项量级。此处的二次项保留逐尺度的实际协方差，复参数的平方使用双线性延拓。取原点为零的对数分支。

证明。对非负测试 \(g\) 由固定紧盒指标从上控制时，正锥界给 \(-\kappa_4(X_R(g))\le C D_R\)。沿该单个非负方向，Lee–Yang 乘积使 \(2m\) 阶对数系数的绝对值（\(m\ge2\)）为 \(m^{-1}\sum_j z_j^{-2m}\)，其中 \(\pm i z_j\) 是成对的虚零点，允许独立的二次高斯因子。由 \(\sum z_j^{-4}=-\kappa_4/12\) 及正幂和比较，此系数至多 \(m^{-1}(C D_R)^{m/2}\)。对任意取自有限非负测试表的 \(n=2m\) 个方向 \(v_i\)，用极化公式
\[
 \kappa_n(v_1,\ldots,v_n)=\frac{n^n}{n!}\sum_{I\subseteq[n]}(-1)^{n-|I|}
                   \kappa_n\!\left(n^{-1}\sum_{i\in I}v_i\right),
\]
其中各 \(v_i\) 代表归一化随机读数。平均方向仍受同一正包络控制，且 \(n^n/n!\le e^n\)。将一般实测试拆成正负部分，接着对复参数作多线性展开，各项总计只增加 \(C_{f,L}^{\,n}\) 的因子。零场奇累积量为零，\(m\ge3\) 的级数在更大的固定多圆盘上绝对和为 \(O(D_R^{3/2})\)。指数化后由解析延拓等于精确矩母函数，Cauchy 估计给出导数断言。单方向的既有 Lee–Yang 响应可见[原场三次幅度](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cubic-amplitude.md)。

设 \(A_R(p,q)\) 为 \(X_R(f_1),X_R(f_2)\) 的零场协方差减去在场 \(pX_R(f_3)+qX_R(f_4)\) 中的协方差。对 (5) 取观测方向的二阶导数，再取对两个外场的混合有限差分，得
\[
 \frac{A_R(p,q)-A_R(p,0)-A_R(0,q)}{D_R}
       \ \longrightarrow\ p q\,\mathsf U(f_1\otimes f_2\otimes f_3\otimes f_4).
 \tag{6}
\]
收敛在任意固定有界 \(p,q\) 区间上一致。于是对 (4) 中的四个相互分离的区域，两个正场的联合效应有严格正的首项，远离原点处的高阶项已付 \(o(D_R)\)。证明非高斯仍需把原单位下的 \(D_R\) 从零分开。这里获得的是即使它趋零仍可检测的空间分离响应，以及可用于格点动力学的同尺度比较。

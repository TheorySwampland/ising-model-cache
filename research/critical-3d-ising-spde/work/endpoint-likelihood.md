# 端点记录上全格点磁观测的匹配似然

2026-11-30，作者推导。在三维端点 \(p_*=3/2\)，若原磁化的 Binder 缺口 \(d_R\to0\)，则在下述记录上，每个固定强度的真实布朗磁观测与同协方差高斯输入的完整观测，在总变差及两个方向的相对熵中趋近。即使平方泡 \(\operatorname{tr}K_R^2\) 发散，平方根似然的有限阶投影仍给出同尺度的显式误差及一段发散强度窗口。区分植入数据与纯白的临界强度是 \((\operatorname{tr}K_R^2)^{-1/2}\)。这条纯白判别尺度与原先由格点幅度检出硬自旋的强度不同。

## 模型与记录

取原最近邻临界零场自由态 \(\mu\)，非负光滑紧支探针的系数 \(a_i\) 使 \(Y=\sum_i a_i\sigma_i\) 方差一。写 \(G_{ij}=\mu(\sigma_i\sigma_j)\)、\(F=Ga\)，在 \(a_i>0\) 的点上置
\[
 X_i=\sqrt{a_i/F_i}\,\sigma_i,\quad u_i=\sqrt{a_iF_i},\quad
 K=\mu(XX^{\mathsf T}),\quad \pi_i=u_i^2,\quad J_{ij}=K_{ij}/(u_i u_j).
\]
于是 \(Y=u\cdot X\)、\(\|u\|=1\)、\(Ku=u\)、\(\|K\|_{\rm op}=1\)，且 \(|X|^2\) 确定。令 \(d=3-\mu Y^4\)、\(B_k=\operatorname{tr}K^k\)。全部观测是 \(dZ_t=X\,dt+dW_t\)，记其律为 \(P\)；将输入换成独立的 \(N(0,K)\) 得 \(Q\)，撤去输入得 \(W\)。给定 \(Z_t\)，三种律在 \([0,t]\) 的桥相同。下标 \(t\) 的路径律也可用标准化终点 \(Z_t/\sqrt t\) 比较。[原格点校准及创新表示](monotone-noise.md)

空间输入是 \(\pi_i\le C R^{-3}\)，源在直径 \(CR\) 的盒中，并且
\[
 J_{ij}\le C\left(\frac{R}{1+|i-j|}\right)^{p}.                       \tag{1}
\]
一条有共同 \(p=3/2\) 包络的 SQ 记录足够。原轴向 SQ 记录在包含探针差集的余量内给 \(G(z)\le C h_R[R/(1+|z|)]^{3/2}\) 及 \(G(z)\ge c h_R\)；对探针求和即得 \(F_i\asymp\sqrt{h_R}\)、\(\pi_i\le CR^{-3}\) 和 (1)。若只使用每个固定 \(p>3/2\) 的历史记录，可令 \(p_j\downarrow3/2\)，依次选取无界的相应记录 \(R_j\)。在 \((1+n)^{p_j}G(ne_1)\) 的历史最大值处，MMS 的几何常数、固定余量缩放和壳求和常数均可对 \(3/2\le p_j\le7/4\) 一致选取。这样对每个固定 \(p>3/2\)，对角序列最终满足相应的 (1)。本文并未要求任意预选的端点尺度都具有同一包络。下文对每一固定阶先选 \(p\)，再令 \(R\) 趋于无穷。[SQ 记录 WC4–WC6](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md) · [轴向历史记录与固定余量](native-tortuosity.md)

特别有 \(\sup_R B_3<\infty\)。在 \(\pi^{\otimes3}\) 下，\(B_3\) 是 \(J_{12}J_{23}J_{31}\) 的积分，两点碰撞只需 \(p<3\)，三点碰撞只需 \(3p<6\)。下面给出这一积分判据的直接证明。对 \(B_2\) 不作一致有界假设。

## 消去发散的平方迹

写 \(C_s=K(I+sK)^{-1}\)、\(m_s=E_P(X\mid Z_s)\)、\(H_s=\operatorname{Cov}_P(X\mid Z_s)\)。匹配输入的后验均值是 \(C_sZ_s\)。真实后验是普通实磁场 \(Z_s\cdot X\) 中的原自旋，故逐环境有 \(0\le(H_s)_{ij}\le K_{ij}\)、\(\|H_s\|_{\rm op}\le1\)。真实创新 \(I_s=Z_s-\int_0^s m_v\,dv\) 是布朗运动，\(dm_s=H_s\,dI_s\)。这些有限支撑恒等可先对有限自由盒验证并取极限。[Ding–Song–Sun 的任意场协方差比较](https://arxiv.org/abs/2107.09243) · [原输入的路径相对熵](observation-entropy.md)

令 \(\mathcal J(t)={\rm KL}(P_t\Vert Q_t)\)。创新似然和真实最小二乘投影分别给
\[
 2\mathcal J'(s)=E_P\|m_s-C_sZ_s\|^2
       =\operatorname{tr}C_s-E_P\operatorname{tr}H_s .
\]
第二个等号使用真实输入与高斯输入协方差相同，故真实输入的线性最小二乘误差也是 \(\operatorname{tr}C_s\)。由总方差和鞅等距再求一次导数，得到
\[
 \begin{split}
 2\mathcal J''(s)
   &=E_P\operatorname{tr}H_s^2-\operatorname{tr}C_s^2\\
   &\le\operatorname{tr}\!\left[K^2\{I-(I+sK)^{-2}\}\right]
    \le 2s B_3 .
 \end{split}
\]
这里先在同一有限阵列扣除两笔平方迹，再使用 \(1-(1+x)^{-2}\le2x\)。从 \(\mathcal J(0)=\mathcal J'(0)=0\) 得
\[
   2\mathcal J'(t)\le t^2 B_3,\qquad
   0\le {\rm KL}(P_t\Vert Q_t)\le t^3 B_3/6 .                          \tag{2}
\]
任意 \(t_R\downarrow0\) 都使匹配数据趋近，即使 \(t_R^2B_2\to\infty\)，且这时不需要 \(d\to0\)。由亲和度与熵的比较，固定 \(t\) 的亲和度也至少为 \(\exp(-t^3B_3/12)\)。

## 正规序逐阶消去一条任意指定的边

设 \(U_m=\mu(:X^{\otimes m}:_K)\)，即 \(e^{-h^{\mathsf T}Kh/2}\mu e^{h\cdot X}\) 的 \(m\) 阶导数在零的取值。\(U_2=0\)，全部奇阶为零。对偶数 \(m\ge4\)，固定任何两个指标位置 \(i,j\)，有严格的逐点界
\[
 |U_m(x_1,\ldots,x_m)|
 \le C_m\!\!\sum_{\substack{\mathfrak p\ {\rm 完全配对}\\(i,j)\notin\mathfrak p}}
       \prod_{\{b,c\}\in\mathfrak p} K_{x_bx_c}.                        \tag{3}
\]
指标位置可以落在同一格点。证明时令 \(M_A=\mu\prod_{b\in A}X_{x_b}\)。GKS 和一次电流切换给
\[
 0\le M_{\{i,j\}\cup S}-K_{x_ix_j}M_S
 \le\sum_{k\in S}K_{x_ix_k}M_{\{j\}\cup(S\setminus\{k\})}.
\]
事实上，对全部标记作源和另一个真空电流，含标记 \(i\) 的连通分量里至少有另一个标记。对 \(k\ne i\) 的连接指示求和，再用切换恒等式 \(\,M_A\,\mathbb P^{A,\varnothing}(x_i\leftrightarrow x_k)=K_{x_ix_k}M_{A\setminus\{i,k\}}\)。重复标记以奇偶数取源，两枚重合标记自动连通。对余项迭代得到普通逐点 Wick 上界。现在展开正规序的所有部分配对。将显式含边 \(ij\) 的项与删掉该边、\(i,j\) 都尚未配对的项合并，正好得到上式的差。其余项中 \(i,j\) 至少有一个已同第三个指标配对。故全部余项能用不含 \(ij\) 的完全配对从上控制，得 (3)。[电流切换及 Wick 比较](https://arxiv.org/abs/1912.07973)

记 \(\widehat U_m=U_m/\prod_{b=1}^m u_{x_b}\)。普通 Wick 逐点上界与标量正源的 Lee–Yang 估计给
\[
                  \|\widehat U_m\|_{L^1(\pi^{\otimes m})}\le C_m d .
                                                                         \tag{4}
\]
具体地，在每个部分配对项中减去匹配高斯的同一项，其总和为零。剩余普通矩部分的 Wick 缺口非负。按 \(\pi^{\otimes m}\) 积分后，每个已配对因子给 \(u^{\mathsf T}Ku=1\)，余下的普通矩缺口为 \((k-1)!!-\mu Y^k\le C_kd\)。[标量矩缺口 (1)](observation-rate.md)

下面用 (3) 消去端点唯一的临界二点子图，同时保留阶数代价。令 \(s=m/2+1\)、\(b=2+1/s\)，先要求 \(p\le3/2+1/(4s)\)。给定位置，在全部完全配对中选取 \(\prod J\) 最大的一组 \(\mathfrak p_0\)。对其每条边 \(e\)，再在禁止 \(e\) 的配对中选取 \(\prod J\) 最大的一组 \(\mathfrak p_e\)。普通 Wick 上界及 (3) 分别用所选最大项上盖；部分配对数和完全配对数均至多 \(m^m\)，故每次只花 \((Cm)^{Cm}\)。将这 \(s\) 个上界各取 \(b/s\) 次方后相乘。右侧归一化的图上，每个顶点的加权度都是 \(b\)，每条边的权至多 \(b(1-1/s)\)。确实，它或缺席于 \(\mathfrak p_0\)，或缺席于自己的 \(\mathfrak p_e\)。所有二点子集的内部空间幂至多 \(pb(1-1/s)\le3-1/s\)，每个 \(k\ge3\) 的子集内部幂至多 \(pbk/2\le3(k-1)-1/s\)。

这些界允许最优配对随位置改变。把每个 \(x_i/R\) 放宽至其格胞，利用 \(\pi_i\le CR^{-3}\) 及任意两胞中点距至多 \(C(1+|x_i-x_j|)/R\)，即可将格点和上盖于固定盒内的幂核积分。缩放固定盒直径至一，仅花 \(C^m\)。按欧氏最小生成树及其边长 \(r_1\le\cdots\le r_{m-1}\) 的次序细分该盒。任一对点之距至少为树路径的最大边长，将该对的幂归给此边。前 \(k\) 边的累计幂 \(\Sigma_k\) 等于它们生成的森林各分量的内部幂之和，故 \(\Sigma_k\le3k-1/s\)；该上界对所有可能的图共同成立。取 \(r_m=1\)、\(v_k=r_k/r_{k+1}\)，幂核至多 \(\prod_{k=1}^{m-1}v_k^{-3k+1/s}\)。以根位置和树边向量积分，径向体积元为 \(\prod v_k^{3k-1}dv_k\)，故每树每次序的积分至多 \(C^m s^{m-1}\)。树和次序的总数至多 \(m^{m-2}(m-1)!\)。同一森林积分也给上节的三角图估计。

由此 \(\|\widehat U_m\|_{L^b(\pi^{\otimes m})}\le(Cm)^{Cm}\)。(4) 中的常数也至多 \((Cm)^{Cm}\)，由标量矩界和部分配对数得到。与 (4) 插值得
\[
       \|U_m\|_{\rm HS}=\|\widehat U_m\|_{L^2(\pi^{\otimes m})}
                 \le (Cm)^{Cm}d^{1/(m+4)},\qquad
              p\le\tfrac32+\frac1{4(m/2+1)} .                           \tag{5}
\]
普通未作正规序的矩差仍可包含临界平方泡。

## 匹配 Fisher 信息与平方根似然的投影

在固定强度 \(t>0\)，置 \(A_t=(I+tK)^{1/2}\)、\(V_t=A_t^{-1}Z_t/\sqrt t\)。\(Q_t\) 在此坐标中是标准高斯 \(\gamma\)，令 \(f_t=d\mathcal L_P(V_t)/d\gamma\)。对 \(v=V_t\)，直接对两种高斯卷积求导得
\[
 \nabla\log f_t(v)=\sqrt t\,A_t(m_t-C_t Z_t),\qquad
 \nabla^2\log f_t(v)=tA_t(H_t-C_t)A_t .
\]
故匹配 Fisher 信息 \(\mathcal I_t=E_P|\nabla\log f_t|^2\le t^3(1+t)B_3\)，且 \(v=|\nabla\log f_t|\) 为 \(L_t=2t(1+t)\)-Lipschitz。由标准高斯 Hermite 生成函数，\(f_t\) 的 \(j\) 阶 Hermite 矩张量为 \(t^{j/2}(A_t^{-1})^{\otimes j}U_j\)。令
\[
 b_{2k,t}^2=\sum_{j=1}^{2k}\frac{t^j}{j!}
                 \|(A_t^{-1})^{\otimes j}U_j\|_{\rm HS}^2 .
\]
这正是 \(f_t-1\) 在前 \(2k\) 阶的平方投影范数。

令 \(g=\sqrt{f_t}\)，\(P_k\) 为 \(g\) 在 \(\gamma\) 的前 \(k\) 阶 Hermite 空间中的正交投影，包含常数项。高斯 Dirichlet 等距给
\[
       a_k^2:=\|g-P_k\|_2^2\le\frac{\|\nabla g\|_2^2}{k+1}
                            =\frac{\mathcal I_t}{4(k+1)}.
\]
因 \(P_k^2\) 最高 \(2k\) 阶，超收缩给 \(\|P_k^2\|_2\le3^k\|P_k\|_2^2\le3^k\)。所以 \(|\int(f_t-1)P_k^2\,d\gamma|\le3^k b_{2k,t}\)。正交性现在给
\[
  \|gP_k-1\|_2^2
      =\int f_tP_k^2\,d\gamma-2\|P_k\|_2^2+1
      \le a_k^2+3^k b_{2k,t}.
\]
在 \(f_t-1=g(g-P_k)+(gP_k-1)\) 中用 Cauchy–Schwarz，得同一强度、同一尺度的
\[
                  2\,{\rm TV}(P_t,Q_t)\le
                     a_k+\sqrt{a_k^2+3^k b_{2k,t}} .                   \tag{6}
\]
这个平方根投影估计只用匹配 Fisher 信息和有限阶正规序矩。[高斯超收缩](https://www.sciencedirect.com/science/article/pii/0022123689900025)

结合 (5)，在 \(p\le3/2+1/[4(k+1)]\) 时，(6) 的右端至多 \(C_t/\sqrt{k}+(C_t k)^{Ck}d^{1/(4k+8)}\)，常数也依赖 (1) 中的常数及 \(\sup B_3\)。在共同 SQ 包络上，令 \(L=\log(e/d)\)，\(0<d\le1\)，取 \(k\) 为略小于 \(c_t\sqrt{L/\log(e+L)}\) 的整数。对移动包络 \(p\ge3/2\)，再将 \(k+1\) 限于 \(1/[4(p-3/2)]\)。第二项可压在第一项以内，有
\[
 {\rm TV}(P_t,Q_t)\le C_t\!\left[
                \left(\frac{\log(e+L)}{L}\right)^{1/4}
                             +\sqrt{p-3/2}\right].                       \tag{6a}
\]
对有界 \(L\) 或 \(p-3/2\) 大于固定小常数时，直接取总变差上界一。故所有固定观测强度在上述端点记录上都可取 \(d\to0\) 极限。

保留强度因子时，(6) 给 \(2{\rm TV}\le C(1+t)^2/\sqrt{k}+[Ck(1+t)]^{Ck}d^{1/(4k+8)}\)，其中 \(C\) 只依赖空间包络。令 \(k_R\) 与 \(c\min\{\sqrt{L/\log(e+L)},(p-3/2)^{-1}\}\) 同阶，\(c>0\) 充分小，\(p=3/2\) 时略去第二项。任何 \(t_R=o(k_R^{1/4})\) 仍有总变差趋零，因为此时 \(\log[k_R(1+t_R)]\le C\log(e+k_R)\)。在共同 SQ 包络上，这包括全部 \(t_R=o((L/\log(e+L))^{1/8})\)。反过来，在这样的尺度上任一强度 \(t\) 实测到 \({\rm TV}(P_t,Q_t)\ge\epsilon>0\)，取 \(k\asymp_\epsilon(1+t)^4\)，使第一项小于 \(\epsilon\)，就有 \(d\ge\exp[-C_\epsilon(1+t)^8\log(2+t)]\)。

## 双向相对熵与磁响应

真实 \(V_t\) 的律满足常数 \(c_t^2\le(e^{2t}-1)/(2t)\) 的 Poincaré 不等式。确实，创新方程 \(dZ_s=m(Z_s)\,ds+dI_s\) 的确定漂移对位置的导数是 \(H_s\)，算子范数至多一。沿 Cameron–Martin 驱动扰动 \(\dot h\)，终点改变量至多 \(\int_0^t e^{t-s}|\dot h_s|\,ds\)。再乘 \(A_t^{-1}/\sqrt t\)，在 Wiener 空间高斯 Poincaré 不等式中用链式法则即得。有限支撑的漂移光滑全局 Lipschitz。故 \({\rm Var}_P(\log f_t)\le c_t^2\mathcal I_t\)，其均值 \(\mathcal J(t)\) 由 (2) 一致有界。

若 \(\operatorname{TV}(P_t,Q_t)\) 充分小，真实律的 \(E_Pv^2=\mathcal I_t\) 界使 \(\gamma(v\le C_t)>1/2\) 对固定 \(C_t\) 成立。高斯浓缩及 \(v\) 的 Lipschitz 常数给 \(E_\gamma v^2\le C'_t\)。高斯 Poincaré 因而给 \({\rm Var}_\gamma(\log f_t)\le C'_t\)。又当总变差充分小时，\(\gamma(|\log f_t|\le1)>1/2\)，故其中位数有界，连同方差界给 \(\log f_t\) 在 \(\gamma\) 下的一致二阶矩。最后将 \((f_t-1)\log f_t\) 写成 \((f_t-1)/\sqrt{f_t+1}\) 与 \(\sqrt{f_t+1}\log f_t\) 的乘积，用 Cauchy–Schwarz。在原始的全路径上，
\[
      {\rm KL}(P_t\Vert Q_t)+{\rm KL}(Q_t\Vert P_t)
                        \le C_t\sqrt{{\rm TV}(P_t,Q_t)}\longrightarrow0 ,
      \qquad \int\sqrt{dP_t\,dQ_t}\longrightarrow1 .                   \tag{7}
\]

原格点的漂移与全部格点对的后验协方差也能在同一真正植入实验中读出。对每个固定 \(T\)，
\[
 E_P\sup_{s\le T}\|m_s-C_sZ_s\|^2+
 E_P\int_0^T\|H_s-C_s\|_{\rm HS}^2\,ds\longrightarrow0 .               \tag{8}
\]
确实，\((I+sK)(m_s-C_sZ_s)\) 是从零开始的真实鞅，微分为 \((I+sK)(H_s-C_s)dI_s\)。在稍大固定终点用 (7) 及 \(2\mathcal J' =E_P\|m_s-C_sZ_s\|^2\)，鞅二阶矩的单调性、等距与 Doob 不等式即给 (8)。固定强度的实际微观偏离若在这样的原记录上保有正量，便能排除 \(d\to0\)。当前推导尚未在原临界态给出这份偏离的正下界。

协方差还可在预先指定的单个强度 \(t>0\) 测量，\(E_P\|H_t-C_t\|_{\rm HS}^2\to0\)。令 \(p_s,q_s\) 为两种输入添加方差 \(s=1/t\) 的高斯噪声后的密度，\(E(s)=\int|\nabla\log(p_s/q_s)|^2p_s\)、\(D(s)=\int\|\nabla^2\log(p_s/q_s)\|_{\rm HS}^2p_s\)。在 \(s\) 的固定紧正区间，分部积分给 \(E'\le-D\)、\(D'\le C D\)，只用 \(\nabla^2\log p_s=-I/s+H_{1/s}/s^2\) 的算子上界及高斯参照的常 Hessian。(8) 在指定 \(2t\) 给 \(E(s/2)\to0\)。于是 \(D(s)\le C_s\int_{s/2}^s D(v)\,dv\le C_s E(s/2)\to0\)，再用 \(E_P\|H_t-C_t\|_{\rm HS}^2=s^4D(s)\) 即得。两处均未使用 \(H_t\) 自身平方迹的一致界。[观测热流能量式 (1)](observation-heat.md)

## 纯白数据的判别强度

对 \(K\) 的特征值 \(\lambda_j\)，匹配数据与纯白的亲和度是
\[
 A(Q_t,W_t)=\prod_j\frac{(1+t\lambda_j)^{1/4}}{(1+t\lambda_j/2)^{1/2}},
 \qquad \log A(Q_t,W_t)=-t^2 B_2/16+O_T(t^3 B_3),\quad 0\le t\le T.    \tag{9}
\]
因匹配数据和原数据协方差相同，匹配高斯相对于纯白的二次对数密度在两律有完全相同的均值。故
\[
 {\rm KL}(P_t\Vert W_t)=\mathcal J(t)+\tfrac12\operatorname{tr}
                      [tK-\log(I+tK)]=t^2B_2/4+O_T(t^3B_3).
\]
对 \(B_2\to\infty,\ t\sqrt{B_2}\to\infty\)，甚至无需 \(d\to0\) 或限制 \(t\) 的上界，原始植入与纯白也能可靠区分。取 \(y=Z_t/\sqrt t\)，直接比较 \(y^{\mathsf T}Ky\)。其两边的均值差是 \(t B_2\)，纯白方差是 \(2B_2\)。原观测的四阶截断核逐点非正，测试矩阵 \(K\) 逐项非负，故其方差至多 \(2\operatorname{tr}[K^2(I+tK)^2]=2(B_2+2tB_3+t^2B_4)\)。在两均值的中点判定，两边错误概率都趋零，因为 \(B_4\le B_3\) 一致有界。要识别交叉区，可令 \(t=t_R\downarrow0\)，这时 (2) 已足以比较 \(P_t,Q_t\)，同样无需假设原 Binder 的大小。

具体若 \(t_R\sqrt{B_2}\to b\in(0,\infty)\)，匹配输入相对纯白的对数似然在纯白律下趋于 \(N(-b^2/4,b^2/2)\)，在匹配律下趋于 \(N(b^2/4,b^2/2)\)。在纯白律下其随机中心部分是 \(\tfrac12\sum_j c_j(N_j^2-1)\)，其中 \(c_j=t\lambda_j/(1+t\lambda_j)\) 且 \(N_j\) 独立标准正态；在匹配律下将 \(c_j\) 换成 \(t\lambda_j\)。两边确定均值由行列式二阶展开给出，三阶余项及独立和的 Lyapunov 分子均受 \(C t^3 B_3\) 控制。似然比大于一的事件给总变差，再由 (2) 得
\[
       {\rm TV}(P_{t_R},W_{t_R})\longrightarrow
               2\Phi\!\left(\frac{b}{2\sqrt2}\right)-1 .                \tag{10}
\]
\(b=0\) 时极限为零，\(b=\infty\) 时为一，由 (9) 和 (2) 处理。这里的检测量可取匹配高斯的这个显式加权二次型。式 (9) 说明固定强度时将罕见后验事件从匹配数据律换到独立白外场所需的另行估计。式 (8) 的期望取在实际植入数据律。

原有格点幅度判别在这些端点记录上仍适用。记 \(\chi_R=\sum_{|x|_\infty\le R}G(0,x)\)。它只需正平台内 \(w_i=a_i/F_i\asymp1/\chi_R\)、全支撑 \(w_i\le C/\chi_R\) 及三维 \(\sum_xG(0,x)^4<\infty\)，这些在 (1) 的原记录上成立，故完整幅度阵列的门槛仍为 \(t_*\asymp\chi_R/R^{3/4}\)。在 (6) 的全配置刚性窗口与这一幅度门槛之间，符号和幅度的联合读数能否更早检出非高斯性，仍未确定。[原四阶读数及检测功效](magnitude-observation.md) · [完整幅度阵列的上下门槛](folded-observation.md)

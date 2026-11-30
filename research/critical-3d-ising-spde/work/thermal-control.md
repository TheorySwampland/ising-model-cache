# 逐键热控制的四远源信号与面积上界

2026-11-30，作者推导。对原三维最近邻 Ising，在一张切开的中面上依次接通真实格键。四枚两两分离的体探针可以在每一条正在升温的同一键上给出非负混合响应。由两点函数即可在无界尺度上将全部响应面积下界为 \(c/R^2\)。在真正的单层 Langevin 时钟中，有限强度的一键脉冲直到 \(cR^2/\log R\) 仍保有这个平方和。另一方面，终点不超过 \(\beta_c\) 的任意逐键单调协议，其物理温差加权的同键面积都至多为 \(C\chi_R/R^3\)。这给此前的正热预算一个与原 Binder 幅度独立的上界。[原边幅与逐键曲率式 (5)–(6)](radial-energy.md)

## 任意空间温度路径

设 \(\Lambda\) 为有限自由图，\(0\le K_e\le\beta_c\) 为物理键耦合，\(B_e=\sigma_x\sigma_y\) 对 \(e=xy\)。令 \(Y_i=a_i\cdot\sigma\)，其中各 \(a_i\ge0\) 来自固定光滑体探针，统一除以题面的 \(\sqrt{V_R}\)。可使用下述构造所需的有界平移。记
\[
 m_{ij}(K)=\langle Y_iY_j\rangle_K,\qquad
 c_e^{ij}(K)=\partial_{K_e}m_{ij}(K)
       =\operatorname{Cov}_K(Y_iY_j,B_e),\qquad
 h_R=\frac{\chi_R}{R^3}.
\]
由 GKS、Lebowitz 四点界与铁磁二点单调性，对于盒中每条边和整个物理参数立方体均有
\[
 0\le c_{xy}^{ij}(K)
 \le (G_c a_i)_x(G_c a_j)_y+(G_c a_i)_y(G_c a_j)_x
 \le C h_R,\qquad 0\le m_{ij}(K)\le C .                               \tag{1}
\]
最后一步用 \(V_R\asymp_\varphi R^3\chi_R\) 及 \(\sup_x(G_ca_i)_x\le C\sqrt{\chi_R/R^3}\)。在源附近可直接求和至 \(C R\)，远处用轴向单调上界 \(G_c(z)\le C\chi_R/R^3\) 对 \(|z|_\infty\ge R\) 成立。[体探针及逐根二点界](thermal-window.md)

沿任意逐坐标非减的绝对连续路径 \(K(t)\)，以及按相同次序走过各实际温差的分段路径，
\[
 \boxed{\quad
  \int\sum_e \sinh(2K_e)c_e^{ij}c_e^{kl}\,dK_e
   \le C h_R\,[m_{ij}(K_{\rm end})-m_{ij}(K_{\rm start})]
   \le C' h_R .
 \quad}                                                                 \tag{2}
\]
因为 \(\sum_e c_e^{ij}\,dK_e=dm_{ij}\)，可先用 (1) 上盖另一个因子。普通红外界已给 \(h_R=O(R^{-1})\)。该证明适用于各向不同的温度、任意格点选择和任意次序。若升温路径随机选定，而被计算的 \(c_e^{ij}\) 是每个所选物理参数处的平衡响应，(2) 对每条实现成立。允许降温重访时，右边须改为 \(C h_R\int\sum_e c_e^{ij}|dK_e|\)。因此在同键平方中积出常数，所需的绝对热响应行程至少为 \(c/h_R\)。一条由高温单调走到原临界状态的路径只有有界的总行程。

同样的障碍适用于有限范围的同步局域读数。若其相关矩阵 \(\mathsf A(t)\) 半正定、\(\mathsf A_{ee}\le\dot K_e\)，且每行至多有 \(M\) 个非零元，则
\[
 \left|\int (c^{ij})^\mathsf T\mathsf A(t)c^{kl}\,dt\right|
       \le C M h_R .                                                     \tag{3}
\]
对角为零的行可删去。用对角 \(\dot K\) 的平方根归一化后，各元绝对值至多一，算子范数至多 \(M\)。用 Cauchy–Schwarz 与 (2) 的无 \(\sinh\) 版本即得 (3)。更一般地可直接以该归一化相关矩阵的范数上确界代替 \(M\)。若用相关联的热输入突破这一上界，需要至少 \(cR^3/\chi_R\) 量级的该范数。独立边输入对应 \(M=1\)。

## 依次打开反射中面的原键

在 \(\varphi>0\) 的平台内取格距归一后有正距离的四个小体窗。选一张经过平台的键中面，反射记为 \(\vartheta\)。取 \(Y_1,Y_2\) 跨面且横向位置不同，\(Y_3=\vartheta Y_1,\ Y_4=\vartheta Y_2\)。四窗可两两相隔 \(cR\)，且各距中面 \(cR\)。小体窗使用精确格面反射的系数，格面位置至选定连续平面的误差为 \(O(1)\) 个格距。取反射对称、边长为足够大固定倍 \(R\) 的自由盒。令 \(S\) 为它的全部跨面键，\(N=|S|\asymp R^2\)，每条键在该反射下各自固定。

除 \(S\) 外的键始终取 \(\beta_c\)。从 \(S\) 全闭起步，按任意次序将每条键单独由 \(0\) 开至 \(\beta_c\)，已开键保持于终点。每个中间状态都反射对称，故对任一正在变温的键 \(c_e^{12}=c_e^{34}\ge0\)。设 \(K^-,K^+\) 表示这一段的开始与结束。令
\[
 r_e=\langle B_e\rangle_{K^-},\quad z_c=\tanh\beta_c,\quad
 \Delta_e=m_{12}(K^+)-m_{12}(K^-).
\]
在该边的物理耦合 \(t\) 处，权重为 \((1+B_e\tanh t)/(1+r_e\tanh t)\)。写 \(z=\tanh t\)，即得
\[
  m_{12}(t)-m_{12}(0)=\frac{c_e^{12}(0)z}{1+r_ez},\qquad
  c_e^{12}(t)=\frac{c_e^{12}(0)(1-z^2)}{(1+r_ez)^2}.
\]
于是实际温差预算逐边精确为
\[
 \int_0^{\beta_c}\sinh(2t)c_e^{12}(t)c_e^{34}(t)\,dt
     =\alpha_e\,\Delta_e^2,\qquad
 \alpha_e=\frac{1+r_e z_c/3}{1+r_e z_c}\in[2/3,1].                    \tag{4}
\]
换元后的原函数是 \((c_e^{12}(0))^2 z^2(1+r_ez/3)/(1+r_ez)^3\)。单独保留 \(t\in[\beta_c/2,\beta_c]\) 仍有 \(c_{\beta_c}\Delta_e^2\) 的下界，在 \(0\le r_e\le1\) 上一致。

两半分离时零场跨面二点为零，故 \(\sum_{e\in S}\Delta_e=m_{12}(K_{\rm end})=:\delta_R\)。所有远端颜色落在同一真实键的混合预算满足
\[
  \frac{2\delta_R^2}{3N}
   \ \le\ \sum_{e\in S}\alpha_e\Delta_e^2
   \ \le\ C h_R\,\delta_R .                                             \tag{5}
\]
下界用 Cauchy–Schwarz，上界是 (2)。在已有的无界两点记录上，所选四窗所需的固定比例位移有 \(G_c\asymp h_R\)。固定倍的大自由盒保留其下界，因为六个镜像点的总损失至多为 \(Ch_R/K_0\)，其中 \(K_0\) 为外盒倍数。于是 \(\delta_R\ge c\)，由每窗有 \(\asymp R^3\) 个点及 \(V_R\asymp R^3\chi_R\) 得到。式 (5) 的下端因此达到 \(cR^{-2}\)。这里只使用终点的原两点数据，四个互相分离的磁源和逐键开启次序无需按 Binder 读数选取。[固定倍自由盒中的两点记录和镜像比较](thermal-window.md)

在这些尺度上，至少 \(c/h_R\) 条原键各有 \(\Delta_e\ge\delta_R/(2N)\)。这是因为低于该阈值的键合计至多 \(\delta_R/2\)，而每条增益至多 \(C h_R\)。对每条选中的键，(4) 前的公式保证整个上半温区都有 \(c_e^{12}=c_e^{34}\ge cR^{-2}\)。若按 \(\Delta_e/\delta_R\) 独立选取两条实际发生增益的键，它们相同的概率正是 \(\sum_e\Delta_e^2/\delta_R^2\)，处于 \(1/N\) 与 \(C h_R\) 之间。对任意 \(l\ge1\)，它们在中面相隔至多 \(l\) 的概率还至多为 \(C(l+1)^2 h_R\)，因为每条键附近只有 \(O((l+1)^2)\) 个选择。因此常数阶的 \(\delta_R^2\) 中，由两条距离为 \(o(\sqrt{R^3/\chi_R})\) 的键承担的份额趋零。

## 原单层 Langevin 的有限局域热脉冲

对每次实际的 \(0\to\beta_c\) 开键，保留两种平衡初态 \(\rho_{K^+},\rho_{K^-}\)，随后都用 \(K^-\) 的原单层 Langevin 半群 \(P_v^-\) 演化。设 \(H_{ij}=C_i C_j\)，其中 \(C_i=c_{a_i}\cdot z\) 只用格点行；分离使得 \(\rho_K H_{ij}=m_{ij}(K)\)。读出
\[
 q_e^{ij}(v)=\rho_{K^+} P_v^-H_{ij}-\rho_{K^-}P_v^-H_{ij}.
\]
有 \(q_e^{12}(0)=\Delta_e,\ q_e^{34}(v)=q_e^{12}(v)\)。此实验可以分别准备平衡状态，时差 \(v\) 属于实际局域扩散。对该协议的每个阶段统一有
\[
 |q_e^{ij}(v)-q_e^{ij}(0)|
    \le C_{s,\varphi}\,\frac{v}{\sqrt{\chi_R}}\,
             \exp[-c_s\min(R,R^2/v)] .                                  \tag{6}
\]
事实上 \(\rho_{K^+}/\rho_{K^-}=:W_e\) 只读边 \(e=xy\) 的两颗格点星。以 \(\ell_x^-,\ell_y^-\) 表示开键前的列，未归一化密度比是
\[
 \prod_{l=x,y}
 \frac{\cosh(\ell_l^-\cdot z+\sqrt{\beta_c}z_e)}
      {\cosh(\ell_l^-\cdot z)} .
\]
它在 \(e^{\pm2\sqrt{\beta_c}|z_e|}\) 之间，对数梯度有一致上界，在 \(K^-\) 下该行是独立标准高斯。故 \(\|\nabla W_e\|_{L^2(\rho_{K^-})}\le C_s\)。另一方面，\(\|\nabla H_{ij}\|_2\le C_{s,\varphi}\chi_R^{-1/2}\)，因方差有界而两个常梯度的模均为 \(O(\chi_R^{-1/2})\)。两个梯度的行支撑相隔 \(cR\)。对 \(\langle W_e,P_v^- H_{ij}\rangle\) 的导数应用一形式传播，空间加权的半群范数对任意 \(0\le K\le\beta_c\) 统一给出 \(\exp[-c_s\min(R,R^2/v)]\) 因子。所用矩阵势只在共用一格点列的行之间跳动，跳动强度受原临界行和上盖，正算子性质由真实梯度扩散给出。积分至 \(v\) 得 (6)。[一形式空间传播的共轭证明 (5)](temporal-contact.md) · [局域格点扩散的静态读数](lattice-langevin.md)

在 (5) 的两点记录上取充分小的固定 \(c_0>0\)。即使每个阶段的实际时差可各自选择，仍有
\[
 cR^{-2}\ \le\
    \sum_{e\in S}\alpha_e q_e^{12}(v_e)q_e^{34}(v_e)
       \ \le\ C h_R+O(R^{-4}),
 \qquad 0\le v_e\le c_0R^2/\log(2+R).                                  \tag{7}
\]
事实上 (6) 在这个窗内产生的向量二范数误差至多是单边误差乘 \(\sqrt N\)。选小 \(c_0\) 可使其为 \(O(R^{-5})\)，在 (5) 两边开方后应用三角不等式即可。每个乘积仍为平方。

还可直接读取实际的边幅平方。令 \(Z_e=z_e^2-\rho_K z_e^2\)。在每段 \(t=K_e\in[\beta_c/2,\beta_c]\) 的平衡扩散，\(L_e^{ij}(v)=\operatorname{Cov}_{\rho_K}(H_{ij},P_v^K Z_e)\) 满足 \(L_e^{ij}(0)=2t\,c_e^{ij}(t)\)。\(\|\nabla Z_e\|_2\le C\) 统一，因而同一 (6) 对 \(L_e^{ij}\) 成立。用权 \(\sinh(2t)/(4t^2)\) 在这些上半温段积分，权有固定正上下界。由 (4) 的上半段估计，所得四远腿的时滞平方和亦在 \(cR^{-2}\) 与 \(C h_R+O(R^{-4})\) 之间，时窗与 (7) 相同。[实际边幅的等时响应 (8)](radial-energy.md)

## 随机边幅能改变的部分

在物理参数 \(K\) 的平衡态，先单独观测一条边的幅度。给定真实自旋，\(|z_e|\) 的条件律只区分 \(B_e=\pm1\)。这对该边逐渐揭示的整段布朗绝对值历史也成立。故对任意由这份观测产生的读数 \(U_e\)，
\[
 \operatorname{Cov}(Y_iY_j,U_e)
   = c_e^{ij}\frac{\operatorname{Cov}(B_e,U_e)}
                         {\operatorname{Var}(B_e)} .                    \tag{8}
\]
物理参数立方体中有限能量给 \(\operatorname{Var}(B_e)\ge c_{\beta_c}>0\)，因此单位方差的单边读数连同任意本边停止规则都服从相同的逐键面积上界。即使完全揭露这一条键积，条件预测 \(Y_iY_j\) 的方差仍至多为 \(C(c_e^{ij})^2\)。这适用于每个温度阶段用新平衡样本单独读取活跃边。

若同时报告许多边幅，真实后验可以有个别耦合大于 \(\beta_c\)。设 \(\mathcal R\) 为各边在确定观测精度 \(u_f\in[0,1]\) 所报告的布朗幅度，令 \(c_e^{ij}(\mathcal R)\) 是该环境内的热响应。此时仍有
\[
       0\le\mathbb E\, c_e^{ij}(\mathcal R)\le c_e^{ij}(K).              \tag{9}
\]
证明用后验的精确耦合 \(K_f^{\mathcal R}=K_f(1-u_f)+\frac12\log\cosh(2\sqrt{K_f}\,r_f)\)，每个都随相应幅度递增且非负。在联合幅度密度中，除去单坐标因子，余下的因子正是配分函数 \(Z(K^{\mathcal R})\)。不同坐标的对数混合导数是 \((K_f^{\mathcal R})'(K_g^{\mathcal R})'\operatorname{Cov}_{K^{\mathcal R}}(B_f,B_g)\ge0\)。幅度律因而满足 FKG 关联。对于 \(u_f=0\) 的坐标直接略去。两个后验均值 \(m_{ij}(K^{\mathcal R})\) 与 \(\langle B_e\rangle_{K^{\mathcal R}}\) 都是幅度的递增函数，由 GKS 得到。将它们的非负协方差从原协方差中扣去，全协方差公式即给 (9)。[真实边幅的后验耦合 (1)](radial-energy.md)

对自适应逐键观测也有一项直接证明。设每步取得的额外信息在给定过去及当前键积 \(B_f\) 后与其余自旋无关，并且每个后验保持零场铁磁性。令 \(X=Y_iY_j\) 或 \(X=B_e\)。单步预测鞅的增量恰是
\[
  \Delta\mathbb E[X\mid\mathcal R]
  =\frac{\operatorname{Cov}_{\rm pre}(X,B_f)}
              {\operatorname{Var}_{\rm pre}(B_f)}\,
                     \Delta\mathbb E[B_f\mid\mathcal R] .
\]
当前键已被确定时增量为零。两种 \(X\) 的系数按 GKS 同为非负，所以两个预测鞅每步增量乘积非负。求和并可选停止即得 (9)，先对有界步数，再用平方可积鞅收敛处理终端报告。该证明允许根据已见结果选择下一条边。

因此若沿一条真实物理温度路径，在每个参数处取完整的众边报告，只有后验的另一对磁腿显著增强的环境才可能产生宏观平方面积。具体地，对任意 \(\eta>0\)，
\[
 \int\sum_e\mathbb E\!\left[c_e^{ij}(\mathcal R)c_e^{kl}(\mathcal R)
                  \mathbf1_{\{c_e^{kl}(\mathcal R)\le\eta\}}\right]dK_e
            \le \eta\,[m_{ij}(K_{\rm end})-m_{ij}(K_{\rm start})].       \tag{10}
\]
有界的 \(\sinh(2K_e)\) 可再乘入。若限制在全部后验耦合仍处于物理参数立方体的报告，(1) 使右边为 \(O(h_R)\)。更一般地，由后验 Lebowitz 界，\(c_e^{kl}(\mathcal R)>\eta\) 要求该边两端至少一对后验磁腿的乘积大于 \(\eta/2\)。这些条件是对未平均的环境和真温差的限制。(9) 只控制第一矩，(10) 没有从原临界四阶预算中支付这些增强环境的平方矩。对单边和有界协同范围的协议，(2)–(3) 已排除尺度无关面积；对可能出现强后验磁腿的集体边幅观测，净物理 Binder 下界仍待证明。

## 超过临界耦合的边需要多少总强度

给定一份零场铁磁后验 \(K'\)，记 \(\delta_f=(K'_f-\beta_c)_+\)、\(p_f=1-e^{-2\delta_f}\)、\(P=\sum_f p_f\)。对体源 \(a\) 写 \(F_x=(G_ca)_x\)，\(U_f=\sum_{z\in f}F_z,\ V_f(x)=\sum_{z\in f}G_c(x-z)\)。则
\[
 (G_{K'}a)_x\le F_x+
 \min\!\left\{\sum_f p_f U_f,\quad
     \left(\sum_f p_f V_f(x)\right)\left(\sum_g p_g U_g\right)
                       +\sum_f p_f V_f(x)U_f\right\}.                  \tag{11}
\]
先由 GKS 把底层所有键上提至 \(\beta_c\)，另加 \(\delta_f\)。每条附加键的因子为 \(e^{\delta_f}[(1-p_f)+p_f\mathbf1_{\{\sigma_{x_f}=\sigma_{y_f}\}}]\)。按其展开抽取实际打开的附加键集 \(A\)。给定自旋时，开键独立，开率至多 \(p_f\)。给定 \(A\)，原临界态被约束在各开键两端相等。进一步将它们的全部端点 \(S\) 接为一颗自旋，铁磁极限单调性给二点上界。对偶数读数，这一最后的等号约束等价于在 \(S\) 全钉正。带正钉的连通协方差由 GHS 受零场协方差控制，正磁化则满足
\[
 \langle\sigma_x\rangle_{S,+}\le\min(1,\sum_{z\in S}G_c(x-z)),\qquad
 \langle Y\rangle_{S,+}\le\sum_{z\in S}F_z .
\]
因为按 GHS 其它非负外场只会降低添加一枚正钉的磁化增益，单独正钉 \(z\) 的增益恰是相应零场二点。由此给定开键的腿至多为 \(F_x+\min(1,\sum_{f\in A}V_f(x))\sum_{f\in A}U_f\)。对不同开键用 \(\Pr(f,g\in A)\le p_fp_g\)，重根用 \(\Pr(f\in A)\le p_f\)，即得 (11)。原有限盒的零场二点均受无限自由态 \(G_c\) 上盖。

对每个 \(x\)，(1)、(11) 给 \((G_{K'}a)_x\le C\sqrt{h_R}(1+P)\)。若所有 \(\delta_f>0\) 的键距 \(x\) 至少 \(\epsilon R\)，则 \(V_f(x)\le C_\epsilon h_R\)，腿的上界变为
\[
      C_\epsilon\sqrt{h_R}\,[1+\min\{P,h_R P(1+P)\}].
\]
将 (11) 用于 (10)，在全部 \(P\le m\) 的后验环境内，真实温差加权的混合平方面积至多 \(C h_R(1+m)^2\)。若上述空间分离对每次被测键的两端均成立，这个上界改为 \(C_\epsilon h_R[1+h_R m(1+m)]^2\)。因此 \(P=o(h_R^{-1/2})\) 的环境只贡献 \(o(1)\)，空间分开的增强键在 \(P=o(h_R^{-3/4})\) 时也只贡献 \(o(1)\)。即使报告值任意强，每个超过临界的键在 \(P\) 中至多计一，微小的耦合超额按其实际强度计算。

对真实布朗幅度还可把这一门槛写成观测精度。在固定倍自由盒中，令 \(B\) 为每个温度阶段的确定精度和 \(\sum_f u_f\) 的上界。对于任给 \(A>0\)，有
\[
 \int\sum_e \mathbb E[c_e^{ij}(\mathcal R)c_e^{kl}(\mathcal R)]\,dK_e
   \le C_{A,\varphi}h_R[1+B+\log(2+R)]^2+O_A(R^{-A}).                \tag{12}
\]
由后验公式与 \(\log\cosh y\le y^2/2\)，\(p_f\le\min(1,2K_f r_f^2)\)。给定真实自旋，\(r_f=|N(u_f\sqrt{K_f}(\sigma_{x_f}+\sigma_{y_f}),u_f)|\) 在不同边独立，故 \(\mathbb E[p_f\mid\sigma]\le C u_f\)。用 \(e^{p_f}\le1+(e-1)p_f\) 得 \(\Pr(P>m)\le e^{CB-m}\)。取 \(m=C_A(1+B+\log(2+R))\)。后验协方差的固定四次矩在原联合律下一致有界，这是对条件期望用 Jensen，再用归一化磁源的真实八阶矩。对 \(P>m\) 的部分作 Cauchy–Schwarz，然后用 \(\sum_e\int dK_e\le\beta_c|E(\Lambda)|=O(R^3)\) 即得余项，\(P\le m\) 部分由 (11) 支付。由于 \(h_R\le C/R\)，即使把很弱的观测分布到全盒，只要 \(B=o(\sqrt{R^3/\chi_R})\)，(12) 仍趋零。超过这个精度时，剩余问题是后验增强的磁腿及其条件四阶量怎样回到原临界态。

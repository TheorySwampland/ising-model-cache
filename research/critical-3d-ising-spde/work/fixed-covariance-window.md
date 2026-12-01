# 固定全部二点的四次流在真实耦合窗口的磁响应

2026-11-30，作者推导。沿着从精确协方差高斯到原最近邻 Ising 的四次 Langevin 流，在真实耦合 \(\lambda=g/J_R\) 有一个体积一致的结论。把方差一的磁化 \(Y\) 与对它作过线性回归的剩余场一同读出后，五个固定磁化区间就能检测到至少 \(c\min(g,1)\) 的条件概率偏离。只需剩余场的三个明确的标量读数。如果磁化本身趋于标准正态，这些读数必须保留阶 \(g\) 的非线性相关。单独磁化的 Binder 另有一个去掉全部二点自能插入的实耦合方程。其无限体积小耦合展开有确定的障碍，在 \(p_*<3/2\) 的每个分支，某个有限阶的同号系数已经发散。

设 \(\mu\) 是有限自由图上指定的原零场最近邻 Ising 律，\(G_{ij}=\mu(\sigma_i\sigma_j)\)，\(G_{ii}=1\)。全文采用全部点对约束下的平衡态及其可逆生成元
\[
 d\nu_\lambda(x)\ \propto\ e^{-V_\lambda(x)}\,dx,\qquad
 V_\lambda(x)=\tfrac12x^{\mathsf T}K_\lambda x+\lambda\sum_i x_i^4,\qquad
 H=-\Delta+\nabla V_\lambda\cdot\nabla,\qquad E_{\nu_\lambda}XX^{\mathsf T}=G.
 \tag{1}
\]
取 \(a^{\mathsf T}Ga=1\)，记 \(Y=a^{\mathsf T}X\)、\(F=Ga\)、\(S=\sum_i F_i^4\)、\(D_\lambda=3-EY^4\)。固定图时，初态为 \(N(0,G)\)，硬端的符号阵列趋于 \(\mu\)。原二点的约束、硬端熵估计和前两阶系数来自[固定协方差的冻结流 (1)–(10)](covariance-freezing.md)。只钉磁化率的近邻软流可用铁磁骨架不等式直接估计实轴上的**边际** Binder。[近邻软窗口 (7)–(17)](freeze-langevin-response.md)

## 三个剩余场读数和五个固定磁化区间

令 \(Z=X-FY\)。有 \(a^{\mathsf T}Z=0\)、\(E[YZ]=0\)。在该超平面上给定 \(Z=z\)，由 (1) 的常 Jacobian 线性换元，\(Y\) 的条件密度为
\[
 p_z(y)\ \propto\ \exp[-t y^4-T_3(z)y^3-T_2(z)y^2-T_1(z)y],
 \quad t=\lambda S,
 \quad
 \begin{aligned}
 T_3(z)&=4\lambda\sum_i F_i^3 z_i,\\
 T_2(z)&=\tfrac12F^{\mathsf T}K_\lambda F+6\lambda\sum_i F_i^2z_i^2,\\
 T_1(z)&=F^{\mathsf T}K_\lambda z+4\lambda\sum_i F_i z_i^3 .
 \end{aligned}                                                        \tag{2}
\]
因而 \(T=(T_1,T_2,T_3)\) 本身就是这一次条件读取所需的全部资料。任意 \(y,h\in\mathbb R\) 上 \(\Delta_h^4\log p_z(y)=-24t h^4\)，其中 \(\Delta_h u(y)=u(y+h)-u(y)\)。全二点调节可改变 (2) 的三个低阶系数。

令 \(\gamma=N(0,1)\)，预先取五个有正间隔的闭区间 \(I_j=[j-1/8,j+1/8]\)，\(j=-2,-1,0,1,2\)。有绝对常数 \(c>0\) 满足
\[
 \max_j\big|P(Y\in I_j\mid T)-\gamma(I_j)\big|
    \ \ge c\min(t,1) \qquad\text{几乎处处}.                           \tag{3}
\]
确实，设左边为 \(\delta\)。若 \(\delta\) 小于五个高斯区间质量最小值的一半，各区间内有一点 \(y_j\) 使 \(p_z(y_j)/\gamma(y_j)=P(Y\in I_j\mid T)/\gamma(I_j)\)，此处 \(\gamma(y_j)\) 表示密度。五个点上 \(|\log(p_z/\gamma)|\le C\delta\)。这对数是首项 \(-t y^4\) 的四次多项式。其四阶差商为 \(-t\)，Lagrange 公式的分母 \(\prod_{k\ne j}|y_j-y_k|\) 一致远离零，故 \(t\le C'\delta\)。对其余 \(\delta\) 调整绝对常数即得。该论证在任意可能的三枚低阶系数上统一。

例如将 \(a_i=f(i/R)/\sqrt{V_R}\) 取为题面给定的非负体探针，\(V_R\asymp_f R^3\chi_R\)；对每个 \(R\) 先取足够大的有限自由盒。写 \(J_R=\chi_R^2/R^3\)。Hölder 给
\[
      S\ \ge\ (a^{\mathsf T}F)^4/\|a\|_{4/3}^4
        =V_R^2/\big(\textstyle\sum_i |f(i/R)|^{4/3}\big)^3
        \ \ge\ c_fJ_R .                                               \tag{4}
\]
探针正平台的二点和给方差下界，紧支持和定比例磁化率比较给上界。[原方差与二点几何](response-intersection.md)

取 \(\lambda=g/J_R\)。式 (3)–(4) 同时给
\[
 \begin{split}
 D_{\mathrm{KL}}(\mathcal L(Y)\Vert\gamma)+I(Y;T)
       &= E D_{\mathrm{KL}}(\mathcal L(Y\mid T)\Vert\gamma)
             \ \ge\ c_f\min(g,1)^2,\\
 \sum_j\left[
    |P(Y\in I_j)-\gamma(I_j)|
    +\sup_{|u|\le1}\big|\operatorname{Cov}(\mathbf1_{Y\in I_j},u(T))\big|
          \right]&\ \ge\ c_f\min(g,1).                               \tag{5}
 \end{split}
\]
第二式的上确界等于该条件区间概率减其均值的平均绝对值，第一式用 Pinsker 即得。特别是对固定 \(g>0\)，若 \(Y\) 依分布趋于标准正态，可取子列及同一个区间，使其指示量和三维 \(T\) 的一个有界函数保有至少 \(c_f\min(g,1)\) 的协方差。读数函数可随尺度改变。若要从这里得到边际 Binder 下界，还需控制这项剩余场依赖。

## 投影三次恢复力的等时方程

在真正的 \(L^2(\nu_\lambda)\) 中，用 \(P_1\) 投影至各坐标的线性张成。写 \(N_i=(1-P_1)X_i^3\)，\(R_{ij}=E[N_iN_j]\)。有精确矩阵恒等式
\[
 H X=\nabla V_\lambda=G^{-1}X+4\lambda N,\qquad
 K_\lambda=G^{-1}-12\lambda I+16\lambda^2R,\qquad R\succeq0.          \tag{6}
\]
第一式来自 \(E[(\partial_i V_\lambda)X_j]=\delta_{ij}\)。取两边的二阶矩并用 \(E[\partial_iV_\lambda\partial_jV_\lambda]=E[\partial_{ij}V_\lambda]\) 得第二式。在每个有限正 \(\lambda\)，各坐标立方在模去线性空间后线性独立，因为平衡密度处处为正，故 \(R\) 正定。高斯端有 \(R_0=6G^{\circ3}\)，\(\circ\) 表示逐项乘方。

取 \(b_i=\langle N_i,(1-P_1)Y^3\rangle\)。在 (6) 中测试 \(Y^3-3Y\)，每个方向的导数均值为零。沿每枚 \(X_j\) 重复同一操作，得
\[
 D_\lambda=4\lambda F^{\mathsf T}b,\qquad
 -\kappa_4(X_i,X_i,X_i,X_j)=4\lambda(RG)_{ij}.                       \tag{7}
\]
因此由三次出现同站的四点组成的矩阵，右乘精确的 \(G^{-1}\) 后具有确定的半正号。本式对混合项 \(F^{\mathsf T}b\) 保留真实符号。

式 (3) 还直接给出沿真实平稳 Langevin 轨迹可测的非线性恢复力。令 \(W=H(F^{\mathsf T}X)-Y=4\lambda F^{\mathsf T}N\)。对五个区间分别取标准正态 Stein 方程的有界解 \(s'_j(y)-ys_j(y)=\mathbf1_{I_j}(y)-\gamma(I_j)\)。例如可取 \(s_j(y)=e^{y^2/2}\int_{-\infty}^y(\mathbf1_{I_j}(v)-\gamma(I_j))e^{-v^2/2}dv\)，其两端高斯尾给统一的绝对常数上盖。沿 (2) 积分分部即得
\[
 \begin{split}
 P(Y\in I_j\mid T)-\gamma(I_j)&=E[W s_j(Y)\mid T],\\
 \inf_{v\in\mathbb R^{|V|}}\big\|H(F^{\mathsf T}X)-v^{\mathsf T}X\big\|_2
    &=4\lambda\sqrt{F^{\mathsf T}RF}\ \ge\ c\min(\lambda S,1).
 \end{split}                                                          \tag{7a}
\]
事实上第一式及 (3) 先给 \(E[|W|\mid T]\ge c\min(\lambda S,1)\)，第二式用 (6) 的正交性。还存在某个固定列表中的 \(j\) 和 \(|u(T)|\le1\)，使 \(\langle W,s_j(Y)u(T)\rangle\ge c\min(\lambda S,1)\)。可取条件概率差的符号，再平均五个绝对值。这一配对可由真实过程的 \(-\partial_s\langle e^{-sH}(F^{\mathsf T}X),s_j(Y)u(T)\rangle|_{s=0+}\) 扣去 \(\langle Y,s_j(Y)u(T)\rangle\) 读出。有限图上被演化的线性磁化属于 \(H\) 的定义域。这给出了去掉**所有线性方向**后仍有正下界的实耦合漂移，适用的空间漂移矩阵正是 (1) 的 \(K_\lambda\)。

以下各 \(\kappa\) 均在当前 \(\nu_\lambda\) 下取。简记重复标记，例如 \(\kappa(i,i,Y,Y)=\kappa_4(X_i,X_i,Y,Y)\)。对于六个线性读数 \(L_1,\ldots,L_6\)，定义
\[
 {\cal I}_6(L_1,\ldots,L_6)=\kappa_6(L_1,\ldots,L_6)
   -\sum_{\{A,A^c\},\,|A|=3}
      \kappa_4(L_A,X)^{\mathsf T}G^{-1}\kappa_4(X,L_{A^c}),           \tag{8}
\]
和取十个无序拆分。这里保留了外腿，(8) 是六点中去掉可由一条传播线分开的部分。对每个实 \(\lambda>0\)，有
\[
 \begin{split}
 b_i={}&6F_i^3+9F_i\kappa(i,i,Y,Y)\\
      &+9\,\kappa_4(i,i,Y,X)^{\mathsf T}G^{-1}\kappa_4(X,i,Y,Y)
       +{\cal I}_6(i,i,i,Y,Y,Y).
 \end{split}                                                          \tag{9}
\]
为证，先将两组三次各扣去内部三种二点配对。它们的内积为 \(6F_i^3+9F_i\kappa(i,i,Y,Y)+\kappa_6(i,i,i,Y,Y,Y)\)。再投影离开线性空间，扣掉 \(\kappa_4(i,i,i,X)^{\mathsf T}G^{-1}\kappa_4(X,Y,Y,Y)\)。此项恰是 (8) 中唯一三近与三远各自成组的拆分，其余九项相等。截断六点在二阶的唯一连通收缩拓扑是两枚四次顶点间的一条线，已被 (8) 中相应的拆分扣净，因此 \({\cal I}_6=O_{V,a}(\lambda^3)\)。一阶的 \(\kappa(i,i,Y,Y)=-24\lambda\sum_jG_{ij}^2F_j^2+O_{V,a}(\lambda^2)\) 由 Wick 收缩得到，与已知的二阶 Binder 系数吻合。

式 (7)、(9) 给一项实际的正窗充分条件。当 \(S\asymp J_R\) 时，若 (9) 后三项与 \(F_i\) 配对后的总和绝对值至多 \(\theta\,6S\)，其中固定 \(\theta<1\)，则 \(D_{g/J_R}\asymp g\)。这里三近与三远之间的自能补偿已逐项消去。若在取消它之前估其算子范数，会付出发散费用。确实，在未拆分 \(\kappa_6\) 的方程中，该项移到左边给 \((I+16\lambda^2RG)b\)。在高斯端以 \(R_0=6G^{\circ3}\) 代入其无量纲正修正，在单位方向 \(G^{1/2}a\) 上的二次型满足
\[
 16(g/J_R)^2 F^{\mathsf T}R_0 F
   \ \ge\ c_f g^2 (R^2/\chi_R)^3 \sum_{|z|_\infty\le c_fR} G(z)^3
   \ \longrightarrow\ \infty                                         \tag{10}
\]
对固定 \(g>0\) 成立。先在原磁源的正平台内取一个更小的体立方，在其上 \(F_i\ge c_f\sqrt{\chi_R/R^3}\)，再对同处立方内且位移至多 \(c_fR\) 的点对求和。先用无限体积二点计算右边，每个 \(R\) 取足够大的自由盒可保留下界。若 \(G\notin\ell^3(\mathbb Z^3)\)，用红外界 \(\chi_R\le C R^2\)。若 \(G\in\ell^3\)，在固定球外对尾部用 Hölder 得 \(\chi_R=o(R^2)\)，且 \(G(0)=1\)。这只是高斯端系数的发散，(9) 在实耦合上已消去了这个拆分。[磁源正平台上的响应下界](response-intersection.md)

## 真正的反铁磁非边及其硬端

取原自由最近邻三站链 \(1,2,3\)，两条边的耦合相等且正。记 \(t_0=\tanh J\)，原二点给 \(G_{12}=G_{23}=t_0\)、\(G_{13}=t_0^2\)。沿 (1)，对**每个** \(0<\lambda<\infty\) 都有
\[
                       K_{12}=K_{23}<0,\qquad K_{13}>0 .              \tag{11}
\]
反射交换两端，写 \(m(X_2)=E[X_1\mid X_2]=E[X_3\mid X_2]\)。约束给
\[
 E\,\operatorname{Cov}(X_1,X_3\mid X_2)
           =-E\big[m(X_2)-t_0X_2\big]^2.                             \tag{12}
\]
若 \(K_{13}<0\)，给定中心后的两站正耦合使条件协方差严格正。可直接条件于一端，另一端单站均值对其外场的导数是严格正的方差。若 \(K_{13}=0\)，两端条件独立，(12) 迫使 \(m(x)=t_0x\) 对一切实 \(x\) 成立，所用密度处处为正且条件均值连续。但单站 \(\exp(-\lambda u^4-K_{11}u^2/2-K_{12}xu)\) 的均值随 \(|x|\) 至多按 \(O(1+|x|^{1/3})\) 增长。由积分分部 \(4\lambda E u^4+K_{11}E u^2+K_{12}x E u=1\) 及 Hölder 即得。最后，给定两端后，中心均值与 \(-K_{12}(X_1+X_3)\) 同号，同时 \(E[X_2(X_1+X_3)]=2t_0>0\)。这证明 (11)。这个三角形在任何逐站翻号下均至少保留一条反铁磁耦合，故不能直接引用要求铁磁作用的四点骨架不等式。它给出有限图的反例；原三维大盒另有下面的二阶空间结论。

在原临界二点的轴向记录上，取两只宏观分隔的小立方，支持其上的 \(u,v\) 为各自 \(\ell^2\) 归一的指标。可选几何使所有跨立方点对满足 \(G_{ij}\ge c\chi_R/R^3\)。对每个 \(R\) 取足够大的自由盒，得到
\[
 \frac{\chi_R}{2J_R^2}\,
  u^{\mathsf T}\left.\frac{d^2 K_\lambda}{d\lambda^2}\right|_{0+}v
      =\frac{96\chi_R}{J_R^2}\,u^{\mathsf T}G^{\circ3}v\ \ge c .     \tag{13}
\]
使用实际 \(\chi_R\) 后，物理精度单位中的非局域二阶项至少为常数，即使沿该记录 \(\chi_R/R^2\to0\) 也成立。作用距离 \(o(R)\) 的任意二次调节在这两个测试间恒为零。[轴向记录上的两点下界 WC4](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

在每个**固定**有限自由图，还可确定非局域反项在硬端如何退去。把原边耦合延拓成对角零的矩阵 \({\cal J}\)，非边取零。则
\[
 K_\lambda=-4\lambda I+B_*+O_V(\lambda^{-1}),\quad
   (B_*)_{ij}=-{\cal J}_{ij}\ (i\ne j),\qquad
   (B_*)_{ii}=-1+\sum_j{\cal J}_{ij}G_{ij}.                          \tag{14}
\]
写 \(K=-4\lambda I+B\)，\(u_i=|x_i|^2-1\)，\(\sigma_i=\operatorname{sgn}x_i\)。给定符号的径向积分是 \(e^{-\lambda\sum u_i^2}\) 乘
\[
 \prod_i(1+u_i)^{-1/2}
  \exp\!\left[-\tfrac12\sum_{ij} B_{ij}\sigma_i\sigma_j
                          \sqrt{1+u_i}\sqrt{1+u_j}\right],\qquad u_i>-1 .
\]
在 \(u=0\) 展开，设 \(\mu_B\) 为非对角耦合 \(-B_{ij}\) 的硬 Ising 律。在 \(B\) 的任一固定紧集上，一致有
\[
 E[X_iX_j]=\mu_B(\sigma_i\sigma_j)+O_V(\lambda^{-1})\ (i\ne j),
 \quad
 \lambda E u_i=-\tfrac14[1+B_{ii}+\sum_{j\ne i}B_{ij}\mu_B(\sigma_i\sigma_j)]
                    +O_V(\lambda^{-1}).
\]
对应的一次参数导数也一致成立，在 \(\|u\|_\infty<1/2\) 展开光滑因子并对补集用高斯尾即可。在方程映射中取非对角的 \(E[X_iX_j]\) 以及各 \(\lambda E u_i\)。其极限在 \(B_*\) 命中给定目标，Jacobian 按这两组参数为块三角。非对角块是所有无序二点 Walsh 单项式在正质量硬律下协方差的负值，严格负定。对角块为 \(-I/4\)。在 \(B_*\) 的小球内以极限 Jacobian 中心化作压缩即得 \(O_V(\lambda^{-1})\) 内的真根，由全约束解的唯一性得到 (14)。特别地 (11) 的反铁磁非边在硬端趋零。由 (6) 也有 \(4\lambda R_\lambda\to2I\)。

三站链的反铁磁非边还有严格正的硬端首项。使用 (11) 的 \(t_0=\tanh J\)，有
\[
 \lim_{\lambda\to\infty}8\lambda K_{13}(\lambda)
         =\left[\frac{t_0}{1-t_0^2}-J\right]^2>0,\qquad
 K_{13}(\lambda)=96t_0^6\lambda^2+O_J(\lambda^3)\quad(\lambda\downarrow0).
                                                                        \tag{14a}
\]
为证第一式，令 \(\epsilon=(8\lambda)^{-1}\)，\(k=K_{13}=O_J(\epsilon)\)。同一径向积分给 \(\delta=X_2-\operatorname{sgn}X_2\) 满足 \(E\delta^2=\epsilon+O_J(\epsilon^2)\)、\(E\delta^4=O_J(\epsilon^2)\)。条件于 \(X_2=x\)，在 \(\big||x|-1\big|\le1/2\) 内，端点径向展开和 (14) 一致给 \(m_\lambda(x)=\tanh(Jx)+O_J(\epsilon)\)。在两个井分别展开此函数，(12) 的右边于是为 \(-[J(1-t_0^2)-t_0]^2\epsilon+o_J(\epsilon)\)。补集有指数小的平衡概率，条件均值的尾矩用 Jensen 和有限图的一致高阶矩控制。对 (12) 的左边，在同一中心窗内先把端点互作用 \(k\) 设零，再对 \(k\) 展开。其零阶为零，一阶等于两个独立端点单站方差乘积的负值，二阶由一致有界的条件高阶矩控制。这些方差一致趋向 \(1-\tanh^2(Jx)\)。所以左边为 \(-k(1-t_0^2)^2+o_J(\epsilon)\)，即得极限。其严格正性来自 \(\sinh J\cosh J>J\)。弱端式直接由 (6)、\(G_{13}=t_0^2\) 和链的高斯精度 \((G^{-1})_{13}=0\) 得到。

## 消去自能后仍存的红外环

设 \(a\ge0\)。固定有限图和当前 \(G\)，记 \([\lambda^m]D_\lambda\) 为右 Taylor 系数，\(Q=G^{\circ2}\)，\(F^{\circ2}=(F_i^2)_i\)。对每个 \(m\ge2\)，
\[
 (-1)^{m+1}[\lambda^m]D_\lambda
       \ \ge\ \frac{12^{m+1}}2\,
           (F^{\circ2})^{\mathsf T} Q^{m-1} F^{\circ2}.               \tag{15}
\]
二阶在 (15) 中取等号。三阶全系数为
\[
 \begin{split}
 [\lambda^3]D_\lambda={}&10368\sum_{ijk}F_i^2G_{ij}^2G_{jk}^2F_k^2\\
 &+41472\sum_{ijk}F_iF_jG_{ij}^2G_{ik}G_{jk}F_k^2 .
 \end{split}                                                         \tag{16}
\]

为证明所有阶的同号性，引入一枚辅助高斯误差 \(\xi\sim N(0,1)\)，把目标协方差扩成 \((X,Z')\) 的矩阵，其交叉块为 \(F\)，\(G_{Z'Z'}=a^{\mathsf T}Ga+1\)。对新坐标加 \(u(Z')^4\)，对原坐标加 \(\lambda\sum_iX_i^4\)，所有二点一并固定。\(u=0\) 时真解恰为 \(X\sim\nu_\lambda,\ Z'=a^{\mathsf T}X+\xi\) 且 \(\xi\) 独立。其密度是正确形式并满足给定约束，故由唯一性可识别。在固定二点的熵泛函 \(\sup\{h(P)-\lambda E\sum_iX_i^4-uE(Z')^4\}\) 中，对 \(u\) 取导数给 \(-E(Z')^4\)。这与 \(D_\lambda\) 只差一项与 \(\lambda\) 无关的常数。

Lin–Lindsey 定理 4.1 对这种**逐坐标正四次**作用给出固定协方差展开。其 (4.2) 以迹闭合一条带方向的边，(4.3) 保留切去两条传播线仍连通的自能图。熵泛函的作用依赖部分等于其 LW 泛函的一半。对 \(k\) 个四次顶点共有 \(2k\) 条边，定向切边的 \(4k\) 重数由上述两个因子扣去，故闭图以通常的倒对称因子出现。可先沿 \(u=s\lambda,\ s>0\) 用该定理，再比较 \(s\) 的一次项。有限维的各右 Taylor 系数是各站强度的齐次多项式，见高斯积分的有限次微分及全二点方程的正定 Jacobian。因而这个提取也适用于 \(u=0\) 的包络导数，无须在无限体积逐项求导。[Lin 与 Lindsey，Part II，定理 4.1](https://arxiv.org/abs/1809.02901) · [Part I，图的对称因子及定理 4.12](https://arxiv.org/abs/1809.02900)

每个保留的闭图恰有一个 \(Z'\) 顶点和 \(m\) 个原四次顶点，所有传播权 \(G_{ij},F_i\) 非负，符号为 \((-1)^{m+1}\)。选一个每段有两条平行线的 \(m+1\) 顶点环，它与切掉任一边后的有根图均满足所需不可约性。对有编号顶点共有 \(m!/2\) 种无向环序。腿配对给 \((4!)^{m+1}/(2!)^{m+1}\)，再除普通顶点的 \(m!\)，得 (15)。三阶闭合后另一种四点骨架在删去标记顶点后为三角形，外腿数 \(1,1,2\)，前两点间有一条双线。每种几何求和的系数为 \((4!)^3\,4!/(2\cdot2!\cdot2!)=41472\)，给出 (16)。

写 \(q(L)=G(Le_1)\)、\(p_*=\liminf_{L\to\infty}[-\log q(L)]/\log L\)。对固定非零非负有限支撑磁源和任意 \(p'>p_*\)，存在任意大的 \(L\) 有 \(q(L)\ge L^{-p'}\)。MMS 比较给 \(|x|_1\le L\) 时 \(G(x)\ge q(L)\)。在直径小于 \(L/2\)、距磁源也小于 \(L/2\) 的一个 \(\asymp L^3\) 点盒内取 (15) 的 \(m\) 个顶点。先固定 \(L\) 再穷竭自由盒，得到
\[
 \liminf_{\Lambda\uparrow\mathbb Z^3}
  (-1)^{m+1}[\lambda^m] D^\Lambda_\lambda
        \ \ge\ c_{a,m} L^{3m}q(L)^{2m+2}.                             \tag{17}
\]
固定探针若按各自由盒方差重新归一，其系数趋向相同的无限体积归一。只要 \(p_*<3m/(2m+2)\)，右边就沿子列趋无穷。当 \(p_*<9/8\) 时三阶系数已发散；对每个 \(p_*<3/2\)，总能找到这样的有限 \(m\)。这里发散来自距探针可任意远的真实四次顶点。若仅在尺度 \(R\) 的窗内开作用，在严格记录上 \(Q\) 的窗内行和为 \(O(J_R)\)。此时两张三阶图都至多 \(C J_R^2\sum F_i^4\)，第二张可对 \(F_iG_{ik},F_jG_{jk}\) 用算术几何平均后求和。原流在全盒开作用，必须保留 (17) 的远区。[轴向二点比较和自由盒次序](../../critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md)

因此 (15) 不能按有体积一致余项的幂级数在整个无质量流上使用。(17) 仍容许在固定实 \(g\) 出现正的边际 Binder。上述流中已取得的体积一致正信号是 (3)–(5)；从 (9) 控制单层边际的有符号余项，以及将它传到 (14) 的硬端，均待证明。

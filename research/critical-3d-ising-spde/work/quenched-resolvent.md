# 原随机场 Langevin 磁响应的共用试探与环境补偿

2026-11-30，作者推导。对方差归一的单一原磁化 \(Y\)，在独立随机磁场中求真实一形式 Green 解。即使允许试探场依赖全部连续格点坐标，只要试探不另读本次施加的外场，最优试探仍有尺度一致的正 Dirichlet 误差。在严格二点记录上，舍弃直至 \(\delta^2R^2\) 的实际扩散传播年龄仍有此下界。固定的中等提升参数即可，兼容的纯键提升也成立。若把辅助站点系数取大，最优共用试探所解释的宏观响应甚至可任意小；这一加强使用了真正的站点势垒。这里比较的量都只用一个宏观磁源。

## 同一原后验中的能量距离

先取有限自由盒，物理耦合固定为 \(\beta_c\)。用 \(a\ge0,\ Y=a\cdot\sigma,\ \mu Y^2=1,\ F=Ga,\ w_i=a_i/F_i,\ X_i=\sqrt{w_i}\sigma_i,\ p_i=\sqrt{a_iF_i},\ K=\mu XX^\mathsf T\)，仅在 \(a_i>0\) 处加场。有 \(|p|=1,\ Kp=p,\ \|K\|=1\)。取 iid 标准高斯 \(g\)，实际外场 \(h_i=\sqrt{tw_i}\,g_i\)，\(t>0\) 固定。在严格记录上 \(\sup_R\operatorname{Tr}K^2<\infty,\ w_*=\max_iw_i\le C/\chi_R,\ \max_i p_i^2\le C/R^3\)，且 \(\mathbb E_g V_h\ge c_t>0\)，其中 \(V_h=\operatorname{Var}_{\mu_h}Y\)。后一界仅用植入观测的条件方差及似然矩，见原证明。固定 \(R\) 时可先取充分大自由盒，再穷竭到题定自由态，校准矩阵亦可先在盒中定义。[严格二点输入](vertical-response.md) · [未植入场的正平均方差，式 (8) 的证明](disorder-force.md)

采用被动连续坐标 \(z=Q\sigma+\xi\)，\(\xi\) 为与当前自旋独立的标准高斯。记 \(\ell_i=Q_{\cdot i},\ B=Q^\mathsf TQ,\ P_i=\ell_i\cdot z\)，格点行系数为 \(s\)，键行系数为 \(\sqrt{\beta_c}\)。取 \(Q^\mathsf Tc=a,\ C=c\cdot z,\ \tau=|c|^2\)；有站点行时取通常的 \(c_i=a_i/s\)。给定 \(g\) 时，连续边际为 \(\rho_h\propto e^{-|z|^2/2}\prod_i 2\cosh(P_i+h_i)\)。这是施加普通外场的原局域扩散在平移后的坐标，漂移为 \(-z+Q\tanh(P+h)\)。令
\[
 H_h=-\mathcal L_h,\qquad A_h=H_h I+I-\sum_i v(P_i+h_i)\ell_i\ell_i^\mathsf T,
 \quad v(x)=\operatorname{sech}^2 x,\qquad u_h=A_h^{-1}c .
\]
其一形式能量写为 \(\mathcal E_h\)。真实梯度缠结给 \(u_h=\nabla H_h^{-1}\bar C_h\)，\(\bar C_h=C-\rho_h C\)，以及 \(\mathcal E_h(u_h)=\operatorname{Var}_{\rho_h}C=V_h+\tau\)。若 \(d_{\rho_h}^*\) 是加权散度，\(d\) 是外微分，则
\[
 \mathcal E_h(u_h-u)=\|\bar C_h-d_{\rho_h}^*u\|_{\rho_h}^2
                                  +\|du\|_{\rho_h}^2 .                 \tag{1}
\]
这里取通常的二形式范数。所有 Green 解都指原平衡态的全时间积分。[局域扩散、真实自旋方差及行提升](lattice-langevin.md) · [一形式平方和与真实时间传播](coupled-noise.md)

以 \(\Gamma\) 记独立白场的概率，\(\pi(dg,dz)=\Gamma(dg)\rho_h(dz)\)，\(\nu=\int\rho_h\,d\Gamma\)。允许共用试探 \(u(z)\) 依赖所有行，定义
\[
 \mathcal G_{\rm com}=
   \sup_u\{2\nu(c\cdot u)-\mathbb E_\Gamma\mathcal E_h(u)\},\qquad
 \inf_u\mathbb E_\Gamma\mathcal E_h(u_h-u)
       =\mathbb E_\Gamma V_h+\tau-\mathcal G_{\rm com}.                 \tag{2}
\]
在光滑紧支向量场于平均能量的闭包取极值即可，由 (1) 的平方恒等式及 Riesz 表示有最优共用解 \(u_*\)，且 \(\mathbb E_\Gamma\mathcal E_h(u_*)=\mathcal G_{\rm com}\)。能量闭包嵌入逐环境能量空间的直积分，所以下面的逐环境误差也可按此定义。较早的单点二值观测有相应的投影等式；这里使用全阵列未植入的普通独立外场。[单点观测的能量投影 (4)](range-transfer.md)

## 零场的一形式 Kalman 试探

在零场一形式上定义 \((Ju)_i=\sqrt{w_i}\,\rho_0[v(P_i)\ell_i\cdot u]\)，记 \(u_0=A_0^{-1}c\)。因 \(\nabla\tanh(P_i)=v(P_i)\ell_i\)，协方差表示及给定 \(z\) 后自旋独立给出
\[
 Ju_0=p,\qquad J A_0^{-1}J^*=K-D_0,\qquad
 (D_0)_{ij}=\mathbf1_{i=j}w_i\rho_0 v(P_i).
\]
于是对真实零场算子加入平均局部响应的秩惩罚，其 Schur 公式为
\[
 \begin{aligned}
 \mathcal G_{\rm rank}
 &=\langle c,(A_0+tJ^*J)^{-1}c\rangle_{\rho_0}\\
 &=1+\tau-t\,p^\mathsf T[I+t(K-D_0)]^{-1}p
   =\tau+\frac1{1+t}+O_t(w_*).
 \end{aligned}                                                         \tag{3}
\]
它的确切解为 \(u_0-tA_0^{-1}J^*[I+t(K-D_0)]^{-1}p\)。利用 \(H_0C=C-\sum_i a_i\tanh P_i\)，得 \(A_0^{-1}J^*p=u_0-c\)。由 \(\|A_0^{-1/2}J^*\|^2=\|K-D_0\|\le1\) 及预解式恒等式，此解与 \((u_0+tc)/(1+t)\) 的零场能量距离至多 \(t^2 w_* /(1+t)\)。这给出了确定的试探场和保留的源分量。

秩罚与局部势的关系在植入参考实验中尤为直接。在该实验先抽原自旋，再抽 \(h_i=tw_i\sigma_i+\sqrt{tw_i}g_i\)。给定 \(z\) 后，每个真实自旋独立通过一元高斯信道。以 \(\bar v_i^{\rm pl}(z)=\mathbb E_{\rm pl}[v(P_i+h_i)\mid z]\) 记后验局部方差，平均后的真实一形式是 \(A_0+\sum_i[v(P_i)-\bar v_i^{\rm pl}]\ell_i\ell_i^\mathsf T\)。全方差公式和一元线性回归精确给
\[
 v(P_i)-\bar v_i^{\rm pl}\ge
   \frac{tw_i\,v(P_i)^2}{1+tw_i v(P_i)} .
\]
所以它的新增能量至少为 \(t/(1+t w_*)\) 乘
\(\|Ju\|^2+\sum_i w_i\operatorname{Var}_{\rho_0}(v(P_i)\ell_i\cdot u)\)。第二项说明仅保留 (3) 时遗漏了哪里的共同环境。独立白场的平均连续边际改为 \(\nu\)，下面直接处理其最优值。

## 独立外场的局部势

记 \(\mathcal E_\nu\) 为负对数连续密度 \(-\log\nu\) 的 Witten 一形式能量，它是加权散度平方与旋度平方之和，因而非负。设 \(m_i^g=\tanh(P_i+h_i)\)。条件方差分解给
\[
 \mathbb E_\Gamma\mathcal E_h(u)
  =\mathcal E_\nu(u)+
       \mathbb E_\nu\operatorname{Var}_{g\mid z}
                    \left(\sum_i m_i^g\,\ell_i\cdot u\right).           \tag{4}
\]
事实上 \(\nabla^2(-\log\nu)=I-Q\operatorname{Cov}(\sigma\mid z)Q^\mathsf T\)，而 \(\operatorname{Cov}(\sigma\mid z)=\operatorname{diag}\mathbb E[v(P_i+h_i)\mid z]+\operatorname{Cov}(m^g\mid z)\)。微分梯度项直接按 \(\nu\) 积分。

在真正的 \(\pi\) 下，给定 \(z\) 的 \(g\) 密度负对数 \(U_z(g)\) 的 Hessian 满足
\[
 \nabla_g^2 U_z=I-t\operatorname{diag}(w_i v(P_i+h_i))
                         +t\,\operatorname{Cov}_{\mu_h}X
                   \ \preceq\ (1+t)I .
\]
这是因为联合律在标准高斯密度以外含 \(\prod_i\cosh(P_i+h_i)/\mu e^{h\cdot\sigma}\)，且任意普通外场的校准热协方差算子至多为 \(I\)。写 \(S=\nabla_g U_z\)，\(\bar v_i(z)=\mathbb E[v(P_i+h_i)\mid z]\)。条件得分满足 \(\mathbb E(S\mid z)=0\)，其协方差由分部积分等于条件平均 Hessian。对 (4) 的标量函数作得分回归，得到
\[
 \mathbb E_\Gamma\mathcal E_h(u)
 \ge \mathcal E_\nu(u)+\frac{t}{1+t}
        \sum_i w_i\,\mathbb E_\nu[\bar v_i^2(\ell_i\cdot u)^2],
 \qquad \bar v_i(z)\ge e^{-C_t\sqrt{w_*}}v(P_i) .                      \tag{5}
\]
给定其它 \(g_j\) 与 \(z\)，单坐标密度相对于标准高斯的对数导数为 \(\sqrt{tw_i}(m_i^g-\mu_h\sigma_i)\)，绝对值不超过 \(2\sqrt{tw_i}\)。单调似然比将 \(g_i\) 夹在均值为 \(\pm2\sqrt{tw_i}\) 的两种单位高斯的随机序之间，所以 \(\mathbb E(|g_i|\mid z)\le C_t\)。用 \(|(\log v)'|\le2\) 和 Jensen 即得第二界。条件得分在任意给定 \(z\) 的方向 \(d\) 还有 \(\mathbb E[e^{\lambda d\cdot S}\mid z]\le e^{(1+t)\lambda^2|d|^2/2}\)，直接将 \(g\) 平移 \(-\lambda d\) 并使用 Hessian 上界即可。

## 固定站点参数的正宏观误差

令 \(S_a=\sum_i a_i^2\)。取固定 \(s>0\)，各磁源格点均在自由盒内部。于上述严格记录存在 \(\kappa_{s,t},q_{s,t}>0\) 满足
\[
 \inf_u\mathbb E_\Gamma\mathcal E_h(u_h-u)\ge\kappa_{s,t},\qquad
 \Gamma\{\mathcal E_h(u_h-u_*)\ge\kappa_{s,t}'\}\ge q_{s,t}             \tag{6}
\]
对充分大的记录与充分大的外盒成立。证明构造一枚正交于所有共用试探散度的标量检验。

取光滑偶窗 \(0\le k\le1\)，支撑在足够小的 \(I=[-\eta,\eta]\)，\(J_I=\int k>0\)。令 \(T_I(0)=0,\ T_I'(r)=v(r)k(r)\)，并定义
\[
 \Xi=\sum_i a_i T_I(P_i),\qquad
 b_i(z)=\frac{p_i}{\sqrt t}\frac{v(P_i)k(P_i)}{\bar v_i(z)},\qquad
 \Phi(z,g)=\Xi(z)+b(z)\cdot S(g,z).
\]
由 \(S_i=g_i-\sqrt{tw_i}(m_i^g-\mu_h\sigma_i)\) 有 \(\nabla_z S_i=-\sqrt{tw_i}\,v(P_i+h_i)\ell_i\)。因此 \(\mathbb E[\nabla_z\Phi\mid z]=0\)。对 (1) 的标量残差 \(r_h=\bar C_h-d_{\rho_h}^*u\)，先在 \(z\) 分部积分消去所有共用 \(u\)，再在给定 \(z\) 的 \(g\) 上分部积分，给
\[
 \begin{aligned}
 \mathbb E_\pi[r_h\Phi]
  ={}&\mathbb E_\Gamma\operatorname{Cov}_{\rho_h}(C,\Xi)\\
     &-\sum_i a_i\mathbb E_\pi\!\left[
      \frac{v(P_i)k(P_i)}{\bar v_i(z)}
                         \operatorname{Cov}_{\mu_h}(Y,\sigma_i)\right].
 \end{aligned}                                                         \tag{7}
\]
此处 \(\rho_h C=\mu_hY\)，其 \(g_i\) 导数为 \(\sqrt{tw_i}\operatorname{Cov}_{\mu_h}(Y,\sigma_i)\)。固定盒内 \(b\) 光滑有界，相关分部积分也可先截断再用高斯尾取极限。

两项有严格的局部系数差。对于磁源内点记 \(d=B_{ii}=s^2+6\beta_c,\ H_i=\beta_c\sum_{j\sim i}\sigma_j\)，有 \(|H_i|\le d\)。给定自旋，\(P_i\sim N(d\sigma_i+H_i,d)\)。\(\mathbb E[T_I(P_i)\mid\sigma]\) 随每个自旋递增，在格点 \(i\) 的半增量至少为
\[
 d_I=\frac12\inf_{|H|\le d}\int v(y)k(y)
  \left[\Phi_{\rm N}\!\left(\frac{y-H+d}{\sqrt d}\right)
      -\Phi_{\rm N}\!\left(\frac{y-H-d}{\sqrt d}\right)\right]dy ,
\]
其中 \(\Phi_{\rm N}\) 为标准正态分布函数。扣掉 \(d_I\sigma_i\) 后仍递增，故由真实任意场下 FKG 和条件高斯分部积分，
\(\operatorname{Cov}_{\rho_h}(C,T_I(P_i))\ge d_I\operatorname{Cov}_{\mu_h}(Y,\sigma_i)\)。条件噪声的贡献 \(a_i\rho_h T_I'(P_i)\) 也非负。

另给定其它自旋，\(P_i\) 的条件密度是
\[
 e^{-d/2}\frac{\cosh(y+h_i)}{\cosh(H_i+h_i)}\,N(H_i,d)(dy).
\]
故在 \(\max|h_i|\le\eta\) 时，\(\rho_h k(P_i)\le J_I e^{-d/2}\cosh(2\eta)/\sqrt{2\pi d}\)。这个事件的白场概率趋一，由 \(w_*\le C/\chi_R,\ \chi_R\gg\log R\)。当小窗收至零，\(d_I/J_I\) 的下极限至少为 \([\Phi_{\rm N}(2\sqrt d)-1/2]/2\)，另一系数趋于 \(e^{-d/2}/\sqrt{2\pi d}\)。在 \(d\ge6\beta_c>1.2\) 二者有严格间隔。事实上 \(\Phi_{\rm N}(2\sqrt{1.2})-1/2>0.48\)，而 \(2e^{-1.2/2}/\sqrt{2\pi\,1.2}<0.41\)，前者递增、后者递减。下界 \(6\beta_c>1.2\) 已由临界高温路径计数 \(\tanh\beta_c\ge1/5\) 给出：长度 \(n\) 的自避路径至多 \(6\cdot5^{n-1}\)，在 \(5\tanh\beta<1\) 时磁化率有限。

先固定足够小的 \(\eta\)，再用 (5) 的 \(e^{C_t\sqrt{w_*}}=1+o(1)\) 于 (7)。坏事件中给第二项的损失至多 \(C_t\Gamma(\max|h_i|>\eta)\)，因 \(\sum_i a_i\operatorname{Cov}_{\mu_h}(Y,\sigma_i)=V_h\le1\)。于是
\[
                    \mathbb E_\pi[r_h\Phi]\ge c_{s,t}\mathbb E_\Gamma V_h-o(1)>c'_{s,t}>0 .
                                                                            \tag{8}
\]
这枚见证只与真正的未植入 RFIM 联合律配对。

其四次矩一致有界。(5) 给 \(|b|^2\le C_t\)，条件得分指数界处理第二项。对 \(\Xi\)，\(\rho_h\) 关联，\(\Xi\) 和 \(Z-\Xi\) 均递增，其中 \(Z=\sum_i a_iP_i\)。FKG 及 Jensen 因此将 \(\Xi-\rho_h\Xi\) 的指数矩上盖于 \(Z-\rho_hZ\) 的同一指数矩，对负参数用两递减函数。\(Z=(Ba)\cdot\sigma+\sum_i a_i\ell_i\cdot\xi\) 有一致的中心化次高斯界：\(Ba\) 只把正源移至有限邻居，零场 \(G(j,k)\) 改动单端一步至多付 \((\tanh\beta_c)^{-1}\)，由 GKS 得到；普通外场协方差亦受该零场上界。再对 \(\rho_h\Xi\) 用 Gaussian 浓缩。它在 \(g_j\) 的导数至多 \(C_s\sqrt{tw_j}F_j\)，因为 \(\mathbb E[\Xi\mid\sigma]\) 的正坐标增量受 \(Ba\) 控制，GKS 的同一一步比较与任意场 FKG 给出协方差界。各导数的平方和至多 \(C_s t\)，且无序均值由奇性为零。

(1)、(8) 和 Cauchy 即给 (6) 的均值。对最优解，\(\mathbb E_\Gamma\mathcal E_h(u_h-u_*)\le1+\tau\)。将 (8) 的左边按 \(\mathcal E_h(u_h-u_*)\le q\) 分割，前半至多 \(\sqrt q\,\|\Phi\|_2\)，后半至多 \(\sqrt{1+\tau}\|\Phi\|_4\,\Gamma(\mathcal E_h(u_h-u_*)>q)^{1/4}\)。取小 \(q>0\) 即得真正白场的概率下界。

两个变分量对应的物理净差是精确的。写 \(\mathcal R=\mathbb E_\Gamma\mathcal E_h(u_h-u_*)\)，则
\[
 \mathbb E_\Gamma V_h-\frac1{1+t}
   =\mathcal R-(\mathcal G_{\rm rank}-\mathcal G_{\rm com})-\varepsilon_0,\qquad
 \varepsilon_0=t\,p^\mathsf T
   \big[(I+t(K-D_0))^{-1}-(I+tK)^{-1}\big]p\in[0,t^2 w_*].           \tag{8a}
\]
小而固定的 \(t\) 还能使真正 iid 共用逆低于 (3) 一个受控正量。在 \(0<t\le t_0\) 中，(8) 的配对下界可取与 \(t\) 无关的正数，因 \(\mathbb E_\Gamma V_h=1-t+O_B(t^2)\) 且鞍窗系数固定；\(\|\Phi\|_2^2\le C_s(1+t^{-1})\)。于是 \(\mathcal R\ge c_s t\)。原白场的标量弱强度展开同时给 \(|\mathbb E_\Gamma V_h-(1+t)^{-1}|\le C_B t^2\)。代进 (8a)，对充分小的固定 \(t=t(s,B)>0\) 及其以下固定强度，有 \(\mathcal G_{\rm rank}-\mathcal G_{\rm com}\ge c_s' t\) 于充分大的记录。这两个 \(t\) 阶效应在真实平均磁化率中只留下 \(O_B(t^2)\)。[原随机场的纵向弱强度展开](disorder-force.md)

同一固定参数下，试探还可预读场坐标 \(D\)，包括依此前结果选择下一坐标的方案。令 \(\theta_D=\sum_{i\in D}a_iF_i\)。只要 \(\mathbb E\theta_D=o(1)\)，(6) 对这类试探的最优值仍成立。具体地，给定已读的索引与值后，未读高斯分量仍独立。只用未读点建立 \(\Xi,b,S\) 以及 (7)，并从 \(\Xi\) 减去其在这个前缀下的均值；这不改变配对。每个前缀下的 \(\Phi\) 有统一四阶矩，因为中心化的热涨落和未读高斯均值仍由上段的同一 Lipschitz 界控制。磁化率配对中删去的已读和至多 \(\theta_D\)，由任意场协方差比较逐项得到。对前缀平均后，(8) 的下界至多损失 \(C_{s,t}\mathbb E\theta_D\)，其余证明相同。这涵盖只读 \(o(R^3)\) 个任意格点的策略。

## 去掉早期的真实扩散传播

设 \(u_h^{>T}=A_h^{-1}e^{-TA_h}c\)，它只积分时长大于 \(T\) 的真实随机导数。固定提升的常数下，
\[
 \mathcal E_h(u_h-u_h^{>T})
  \le C\langle c,(A_h+1/T)^{-1}c\rangle_{\rho_h}
  \le C_s \tau\chi_{\lceil\sqrt T\rceil}\quad(T\ge1),\qquad
 \mathcal E_h(u_h-u_h^{>T})\le T\tau .                                \tag{9}
\]
第一步用 \((1-e^{-T\lambda})^2/\lambda\le C/(\lambda+T^{-1})\)，最后一式直接用谱。中间的预解式界采用一形式的空间二次分割。对支撑在半径 \(l\) 的常行向量 \(c'\)，任意实场下的 \(\operatorname{Var}_{\rho_h}(c'\cdot z)\le C_s\chi_l |c'|^2\)，因为协方差是 \(I+Q\operatorname{Cov}_{\mu_h}\sigma Q^\mathsf T\)。逐块分部积分，加和后，Hessian 矩阵只在有公共格点列的行之间跳动，分割误差至多 \(C_s l^{-2}\|u\|^2\)。所以 \(|\langle c,u\rangle|^2\le C_s\tau\chi_l[\mathcal E_h(u)+C_s l^{-2}\|u\|^2]\)。取 \(l\) 为 \(\sqrt T\) 的固定倍再作变分即可。这段证明对正、负混合的随机场同样适用。[一形式局域估计的完整分割证明](coupled-noise.md)

严格记录上 \(\chi_{\delta R}/\chi_R\le C\delta^{3-p'}\) 对某个 \(p'<3/2\)，且固定站点提升有 \(\tau=O_s(1/\chi_R)\)。故可取固定 \(\delta=\delta_{s,t}>0\)，使 (6) 的正均方距离也适用于目标 \(u_h^{>\delta^2 R^2}\)：在直接积分的能量空间用三角不等式扣去 (9) 的平方根。对原最优解 \(u_*\) 的逐环境概率下界亦保留。若为截断目标另取其最优共用解，其平均误差至多 \(\mathbb E_\Gamma\mathcal E_h(u_h^{>T})\le1+\tau\)，(8) 的见证中再扣 \(\|\Phi\|_2\sqrt{\sup_h\mathcal E_h(u_h-u_h^{>T})}\)，同样给统一正概率。这说明误差涉及真正的长时间磁响应。

## 站点势垒很大时的完整补偿

固定 \(t>0\)，令 \(\epsilon_s=C e^{-c s^2}\) 于充分大的 \(s\)。允许试探按任意已知场坐标 \(D\) 选择，再对未读的独立坐标共用。可按已见结果依次选读而停止，写 \(\theta_D=\sum_{i\in D}a_iF_i\)。给定这样一份记录，只要剩余分量仍为独立原高斯，条件共用最优值满足
\[
             \mathcal G_{\rm com}(D)\le C_t\,[\,\tau+\epsilon_s+\theta_D\,] .
                                                                          \tag{10}
\]
常数在所有充分大 \(s\) 上统一。证明先对未读点 \(U\) 取 \(T(r)=\max(-1,\min(1,\tanh r/\tanh1))\)，\(\Psi_U=\sum_{i\in U}a_iT(P_i)\)。折点可光滑逼近。条件于任何真实自旋，当 \(s\) 足够大，\(P_i\) 处于 \([-1,1]\) 或 \(T(P_i)\ne\sigma_i\) 的概率均至多 \(\epsilon_s\)，因为其条件均值的符号是 \(\sigma_i\) 且绝对值至少 \(s^2\)，方差至多 \(s^2+6\beta_c\)。非相邻的这些高斯坐标给定自旋后独立，故它们加权误差的条件方差至多 \(C S_a\epsilon_s\)。

每项条件平均偏差 \(f_i(\sigma)=\mathbb E[T(P_i)\mid\sigma]-\sigma_i\) 只依赖闭单位星，绝对值至多 \(2\epsilon_s\)。在任意真实场下，关联的振荡协方差界和上述一步二点比较给 \(\operatorname{Var}_{\mu_h}\sum_{i\in U}a_i f_i\le C\epsilon_s^2\)，及其与 \(\sigma_j\) 的协方差绝对值至多 \(C\epsilon_s F_j\)。未读高斯场中的均值方差由 Poincaré 至多 \(C t\epsilon_s^2\)。已读点的磁化 \(Y_D\) 在单个场的方差至多 \(\theta_D\)，其均值随未读外场的方差至多 \(t\theta_D\)，因校准 Lipschitz 范数至多 \(\sqrt t\,|K\mathbf1_D p|\le\sqrt{t\theta_D}\)。这些估计对已见场值一致。故在混合平衡态 \(\nu_D\) 下，
\[
    \operatorname{Var}_{\nu_D}(C-\Psi_U)
        \le C_t[\tau+S_a\epsilon_s+\epsilon_s^2+\theta_D].
\]
应用 (4)–(5) 的条件版本，只保留未读坐标的得分。任意共用 \(u\) 与 \(c-\nabla\Psi_U\) 的平均配对至多为 \(\sqrt{\operatorname{Var}_{\nu_D}(C-\Psi_U)}\sqrt{\mathcal E_{\nu_D}(u)}\)。余下 \(\nabla\Psi_U\) 的配对由 (5) 与 Cauchy 控制，其对条件平均能量平方根的系数至多 \(C_t[\sum_{i\in U}(a_i^2/w_i)\nu_D(|P_i|\le1)]^{1/2}\le C_t\sqrt{\epsilon_s}\)。这证明 (10)。

每个格点的权重 \(\theta_{\{i\}}\le C_\varphi/R^3\)。因此在该大站点参数实验中，只预读 \(o(R^3)\) 个外场坐标仍可以让共用试探所解释的响应任意小。取 \(D=\varnothing\) 和任意 \(s_R\to\infty\)，由 (2)、(10) 及逐环境 Cauchy，有
\[
  \mathbb E_\Gamma
     \left|\mathcal E_h(u_h-u_*)-V_h\right|
   \le \tau+2\sqrt{(1+\tau)\mathcal G_{\rm com}}+\mathcal G_{\rm com}
      \longrightarrow0 .                                                \tag{11}
\]
在这一对角上，(9) 的 \(T\tau\) 界还允许去掉任意 \(T=o(s_R^2\chi_R)\) 的早期传播。若原 \(D_R\to0\)，已有未植入外场结果使 \(V_h\to1/(1+t)\) 于真正白场的各固定有限阶矩，故 (11) 中的补偿在白场 \(L^1\) 中趋于 \(1/(1+t)\)。这说明即使 (3) 的确定秩试探给出正确的物理数值，它对真实一形式解的误差仍可承担整个宏观响应。要判定原非高斯子列还须估计真实 \(V_h-1/(1+t)\) 的净量。[独立外场比较 (3)–(4)](observation-heat.md)

## 纯键提升的范围

(1)–(9) 的固定参数正下界也适用于只有键行的 \(s=0\)，前提是存在 \(Q^\mathsf Tc=a\) 且 \(\tau=O(1/\chi_R)\)。这里的正系数已经由内点 \(B_{ii}=6\beta_c\) 支付。(10)–(11) 用到可调站点势垒，纯键实验只得到 (6)、(9) 的正误差。在连通二分自由盒上，纯键矩阵的核由交替奇偶向量生成，因此任意给定 \(a\) 是否可精确提升需要检查。对原固定光滑正探针可改用 \(\tilde a_i=(a_i+a_{i-e_1})/2\)，在每条 \(i,i+e_1\) 的键行取 \(c_e=a_i/(2\sqrt{\beta_c})\)，于是 \(Q^\mathsf Tc=\tilde a,\ \tau=S_a/(4\beta_c)\)。在包含支撑及平移的盒内，这枚源真实存在。由光滑差分与二点方差界，\(\operatorname{Var}_0[(\tilde a-a)\cdot\sigma]=O_\varphi(R^{-2})\)，普通场下中心化差也有相同上界。保留原 iid 外场和见证 \(\Xi,b,\Phi\) 的校准，仅将实际 \(C\) 换为 \(\tilde Y=\tilde a\cdot\sigma\) 的键行读数。(7) 中出现 \(\operatorname{Cov}_{\mu_h}(\tilde Y,\sigma_i)\ge0\)，按 \(a_i\) 求和得 \(\operatorname{Cov}_{\mu_h}(\tilde Y,Y)\ge V_h-O_\varphi(R^{-1})\)，条件高斯项 \(\tilde a_i\rho_h T_I'\ge0\)。故 (8) 和长时误差仍有正下界。(3) 中把 \(p\) 换成 \(\operatorname{Cov}_0(X,\tilde Y)\) 只损失 \(O_\varphi(R^{-1})\)，因为 \(\|K\|\le1\)。纯键不满足兼容条件时，上述是对渐近等价读数的实际实验。

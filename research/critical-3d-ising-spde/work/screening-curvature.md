# 真实随机场中的屏蔽曲率与端点磁响应

2026-11-30，作者推导。若三维原临界磁化高斯化，两枚远源在若干个预定中等强度的独立白外场中，其平均热协方差必须有定量的交替有限差分。三次选场强就能检验严格凸性。另有一个独立于原 Binder 的真实下界：只要零场中经同一受场格点传递的两条端点磁响应之积合计有固定正量，它们在每个固定强度的同一真实 iid 外场中仍有固定正量。在平方泡受控的记录上，甚至只测单个标量热方差的样本间涨落，就与原 Binder 正子列等价。[高斯候选的跨窗下界](screening-floor.md) · [普通外场的强度微分](disorder-force.md) · [空间壳的非线性均方](disorder-shell-flow.md)

## 单层屏蔽曲线的有限差分

用 \(X_i=\sqrt{w_i}\sigma_i,\ K=\mu XX^{\mathsf T},\ 0\preceq K\preceq I\) 及两个非负、范数至多一的磁源 \(f,g\)。记 \(v\) 为 \(0\preceq v\preceq I\) 的对角受场掩模。设
\[
 F_R(T)=E_\xi\operatorname{Cov}_{\sqrt T\,\xi\cdot\sqrt v X}
                               (f\cdot X,g\cdot X),\qquad
 c_{1,R}=f^{\mathsf T}KvKg\ge c_1>0 .
\]
\(\xi\) 各坐标是独立标准正态。定义 \(\Delta_h F(T)=F(T+h)-F(T)\)。在 \(d_R=3-\mu Y_R^4\to0\) 的原尺度上，若该掩模具有既有的固定强度协方差比较，则对每个固定 \(T\ge0,\ h>0,\ m\ge1\) 有
\[
 \boxed{\quad \liminf_R(-1)^m\Delta_h^m F_R(T)
       \ \ge\ h^m\exp[-C_{c_1} m\sqrt{1+T+mh}].\quad}               \tag{1}
\]
严格记录上可在两枚源间的第三个体窗施场，让两条初始腿在该窗会合。预定窗口的零场记录下界给 \(c_{1,R}\ge c_1\)。在 \(p_*=3/2\) 的端点记录，对完整 iid 场可用全阵列协方差比较，(1) 同样成立；其它掩模只在具有相应比较时使用。[严格记录与局域掩模](conditioned-noise.md) · [端点完整磁协方差](endpoint-score.md)

先对所有 \(z\ge0\) 都保持坐标正性的高斯候选证明。写 \(C_z=K^{1/2}(I+zK^{1/2}vK^{1/2})^{-1}K^{1/2}\)，\(F(z)=f^{\mathsf T}C_zg\)，\(x_z=\sqrt v C_z f,\ y_z=\sqrt v C_zg\)。有 \(-F'(z)=\langle x_z,y_z\rangle\)。按 \(x_z\le y_z\) 分成 \(E,E^c\)，至少一组承载了 \(\sum_i x_0(i)y_0(i)\) 的一半。若是 \(E\)，用 \(f\) 和 \(w=\sqrt v\,\mathbf1_E y_0\) 作两枚非负源。零场配对至少为 \(c_1/2\) 且 \(\|w\|\le1\)。一腿屏蔽下界给 \(\langle x_z,\mathbf1_Ey_0\rangle\ge e^{-C_{c_1}\sqrt{1+z}}\)。因此
\[
 \langle x_z,y_z\rangle\ge\|\mathbf1_E x_z\|_2^2
             \ge e^{-2C_{c_1}\sqrt{1+z}}.
\]
若 \(E^c\) 承载一半，交换两条腿。因为 \((-1)^j F^{(j)}(z)=j! f^{\mathsf T}C_z(vC_z)^j g\ge0\)，\(F\) 有正的 Bernstein 测度。按 \(e^{-zs}\) 倾斜该测度并用幂均值，得 \((-1)^m F^{(m)}(z)\ge[-F'(z)]^m/F(z)^{m-1}\)。\(F(z)\le1\)。在 \([0,h]^m\) 积分即给 (1)，常数吸收上述因子二。[一腿下界与 Bernstein 表示，式 (1a)](screening-floor.md)

有限格的高斯参照可有极小的负分量。沿假设的序列，在每个固定 \(z\) 有 \(\|\bar H_z-C_z\|_{\rm op}\to0\)，其中 \(\bar H_z\) 是实际平均热协方差，逐项非负。对任意固定 \(j\)，\((-1)^j F^{(j)}(z)\) 因此比逐项非负的 \(j! f^{\mathsf T}\bar H_z(v\bar H_z)^j g\) 只差 \(o(1)\)。所有阶的导数均有一致的局部界，取子列将参照曲线及各阶导数在实轴紧区间上一致收敛，极限完全单调。上段挑选的 \(E\) 可随格图和固定 \(z\) 改变。两条终端腿的负部范数均为 \(o(1)\)，改用它们的正部划分 \(E\) 只给最后的乘积估计增加 \(o(1)\)。原一腿界对所选确定非负源仍统一，因为其零场配对有相同下界，且在每个固定强度都有同一算子误差。由此每个极限的 \(-F'(z)\) 亦有上段的正下界，应用幂均值、有限差分，再逐点换回真实热协方差即得结论。这里无需对实际热协方差直接微分后取格点极限。

## 中等强度下的真实正项

写 \(A=f\cdot X,\ B=g\cdot X,\ H_h=\operatorname{Cov}_h(X),\ m_h=\mu_h X\)。取 \(\xi'_\rho=\rho\xi+\sqrt{1-\rho^2}\,\xi'\)，其中 \(\xi'\) 独立，且 \(h=\sqrt T\sqrt v\,\xi,\ h'=\sqrt T\sqrt v\,\xi'_\rho\)。定义
\[
 E_R(T,\rho)=E_\xi\langle H_h f,v H_{h'}g\rangle,\qquad 0\le\rho\le1 .
\]
每个格点在两份环境中的两条响应均非负。在严格二点记录上记 \(B_0=\sup\operatorname{tr}K^2<\infty\)。独立于 \(d_R\)，有
\[
 \boxed{\quad F_R(T)\ge F_R(0)e^{-C(T+T^2)}
                  \quad\text{若 }F_R(0)\ge c_0>0,\qquad
 E_R(T,\rho)\ge c_1 e^{-C'(1+T^2)}
                  \quad\text{若 }c_{1,R}\ge c_1>0.\quad}              \tag{2}
\]
常数只依赖正的零场门槛和 \(B_0\)，不依赖两个场共有的比例。式 (2) 的第一项允许比 (1) 的高斯预测更快的强场衰减。在有限中等强度它已给出实际模型的正下界。

证明用零场自旋副本 \(X^1,\ldots,X^4\)，写 \(\widetilde X^a=\sqrt v X^a\)，其模平方 \(b_v\) 为常数。先用前两份。给定这两份自旋的一致域及一致域自旋，异号域上的符号是一份双倍耦合的零场铁磁自旋。因而
\[
 W_2=E_0[(A_1-A_2)(B_1-B_2)/2\mid
                 \text{一致域及其自旋}]\ge0,\qquad E_0 W_2=F_R(0).
\]
这里 \(E_0\) 对独立零场副本取平均。标记律用 \(W_2/F_R(0)\) 作密度。对 \(S=\widetilde X^1+\widetilde X^2,\ I=\widetilde X^1\cdot\widetilde X^2\)，两者在给定资料中已知；副本独立性及零均值给
\[
 E_{\rm mark} I=-\frac{f^{\mathsf T}KvKg}{F_R(0)}.
\]
令 \(L_T(\xi)=\mu\exp(\sqrt T\,\xi\cdot\widetilde X-Tb_v/2)\)。把两个分母保持在原白噪声积分内，对两份自旋的分子作高斯平移，精确得到
\[
 \frac{F_R(T)}{F_R(0)}
   =E_{\rm mark}\!\left[e^{TI} E_\xi L_T(\xi+\sqrt T S)^{-2}\right]. \tag{3}
\]
这保留了真实 iid 外场的配分函数。条件异号域的正性可见原两副本表示。[真实两副本的异号响应](local-field-coupling.md)

对第二个正项改用两对独立副本，对每一对给定上述资料。以
\[
 W_4=E_0\!\left[\frac14(A_1-A_2)(B_3-B_4)
            \langle X^1-X^2,v(X^3-X^4)\rangle
                    \ \middle|\ \text{两对一致域及其自旋}\right]
\]
作标记。按格点展开内积后，两份异号域的条件平均分别为非负的二点响应，故 \(W_4\ge0,\ E_0W_4=c_{1,R}\)。令 \(S_1=\widetilde X^1+\widetilde X^2,\ S_2=\widetilde X^3+\widetilde X^4\)，标记律按 \(W_4/c_{1,R}\) 归一。相关白噪声平移把两个场依次改到 \(\xi+\sqrt T(S_1+\rho S_2)\) 和 \(\xi'_\rho+\sqrt T(S_2+\rho S_1)\)，各带 \(L_T^{-2}\) 分母。指数抵偿为 \(T I_\rho\)，其中
\[
 I_\rho=\widetilde X^1\cdot\widetilde X^2+
         \widetilde X^3\cdot\widetilde X^4+\rho S_1\cdot S_2 .
\]
此表达的标记均值正是 \(E_R(T,\rho)/c_{1,R}\)。两个标记密度的零场二阶矩均受 \(C(B_0,c_0,c_1)\) 控制。对 \(W_2\) 取磁化四阶矩即可。对 \(W_4\) 先用条件 Jensen 和 Hölder；两个独立副本的 \(\widetilde X^a\cdot\widetilde X^b\) 有一致固定阶矩，因为在 \(|s|<1\) 其指数矩由匹配高斯的双线性行列式上盖，\(\operatorname{tr}[(\sqrt v K\sqrt v)^2]\le B_0\)。于是还得到 \(E_{\rm mark} I_\rho\ge-C\)。[双副本行列式，式 (1)–(2)](vertical-response.md)

为控制各个平移后的分母，单个边际统一写作 \(Q=\mathcal L[\xi+\sqrt T\sum_{\ell=1}^k a_\ell\widetilde X^\ell]\)，\(k\le4,\ |a_\ell|\le1\)，副本按标记律取样。Gibbs 变分式给 \(E_Q\log L_T\le\mathrm{KL}(Q\Vert\gamma)\)。取独立噪声 \(\xi_\ell\)，先记录全部 \(y_\ell=\xi_\ell+\sqrt{kT}\,a_\ell\widetilde X^\ell\)，再除以 \(\sqrt k\) 求和。未标记时这些数据的边际 \(P_\ell\) 相互独立，各自是强度 \(s_\ell=kTa_\ell^2\) 的标准植入资料。标记后联合数据相对 \(\prod P_\ell\) 的密度是标记密度对数据的条件期望，故其二阶矩一致有界。数据处理、相对熵链式等式及 Cauchy–Schwarz 遂给
\[
 \mathrm{KL}(Q\Vert\gamma)\le C+
               C\sum_{\ell=1}^k\|\log(dP_\ell/d\gamma)\|_{L^2(P_\ell)}
              \le C'(1+T+T^2).
\]
最后一界可在原植入布朗资料中直接推导。其均值鞅从零启动，满足 \(d m_s=\widetilde H_s\,dI_s\)，其中 \(I_s\) 是创新布朗运动。所有实场逐项协方差界给 \(\|\widetilde H_s\|_{\rm HS}^2\le B_0\)，故 \(E|m_s|^2\le B_0s,\ E|m_s|^4\le C B_0^2s^2\)，后一式对四次方用 Itô 公式。植入律下的对数似然为 \(\int m_s\,dI_s+\tfrac12\int|m_s|^2ds\)，其二阶范数由 \(C(\sqrt{B_0}s+B_0s^2)\) 上盖。辅助的植入律只用于控制分母的熵。[普通场的统一协方差与植入方程](strong-observation.md)

在 (3) 和四副本公式上分别对对数用 Jensen，得到 (2) 的 \(e^{-C(1+T+T^2)}\) 界。对第一式的小 \(T\) 常数，直接用下节 (4) 即有 \(|F_R'(T)|\le1+C\sqrt{TB_0}\)；三阶张量沿两枚单位源留下的向量范数由热中心化四阶矩和 \(\|H_h\|\le1\) 一致控制，而 \(E_\xi|m_h|^2\le TB_0\) 由高斯 Poincaré 与反演对称性得到。结合 \(F_R(0)\ge c_0\) 可于零附近换成 \(F_R(0)e^{-CT}\)，余下区间吸收常数即得 (2)。

## 屏蔽导数中的共同格点

在强度 \(T>0\)，普通白场中的实际导数为
\[
 -F_R'(T)=E_R(T,1)+
           E_\xi\langle m_h,v\,\kappa_h(A,B,X)\rangle,\qquad
 \partial_\rho E_\xi[(\mu_h A)(\mu_{h'} B)]=T E_R(T,\rho).           \tag{4}
\]
第一式用每个物理自旋的平方恒为一，沿两枚源对 \(\tfrac12\sum_i v_i\partial_{h_i}^2\log Z
=\tfrac12\operatorname{tr}(vK)-\tfrac12 m_h^{\mathsf T}v m_h\) 求导。第二式在两份普通白场的相关高斯插值中作分部积分。其正项在每个实际样本中由 FKG 定号。(2) 使这个可测的正流在固定中等强度保持统一的端点幅度。

当两份磁场相同时，还有一个真实的单点边界解释。给定 \(h\)，从本场 Gibbs 律抽取第 \(i\) 枚自旋的符号作为硬边界。两枚磁源的期望热协方差下降
\[
 C_{AB}(h)-E_{\sigma_i\mid h} C_{AB}(h\mid \sigma_i)
     =\frac{\operatorname{Cov}_h(A,\sigma_i)\operatorname{Cov}_h(B,\sigma_i)}
                  {1-(\mu_h\sigma_i)^2}\ge0 .
\]
将它乘 \(v_i w_i[1-(\mu_h\sigma_i)^2]\) 并对 \(i\) 求和、对白场平均，就得到 \(E_R(T,1)\)。端点磁影响来自同一个物理自旋，可以在正负两种硬边界下分别运行实际热浴估计。若受场窗与两枚端点源均相距 \(\delta R\)，在这两条热浴响应中同时舍去年龄 \(c_{\delta,M}R^2/\log R\) 之前的部分，仍只损失 \(O_M(R^{-M})\)。这是因为每条腿的源点早龄传播按任意所需负幂上盖，源权、格点数只增加固定多项式，另一条腿受零场二点支配。热浴的保序性使迟龄响应也逐项非负。[真实热浴早龄估计，式 (11)](local-field-coupling.md)

在任意两个预定强度 \(T_0<T_1\) 间，可把第二项直接测为
\[
 F_R(T_0)-F_R(T_1)-\int_{T_0}^{T_1}E_R(z,1)\,dz .                  \tag{5}
\]
若原场高斯化，(5) 必趋零。对每个固定 \(z\)，完整热协方差比较使 \(E_R(z,1)-\langle C_z f,v C_zg\rangle\to0\)，由 \(\|H\|,\|C\|\le1\) 及支配收敛可积分，而高斯项正好是其跨窗曲线的下降。这个证明也适用于平方泡发散的端点上已具完整协方差比较的实验，直接使用两个端点的 \(F_R\)；无需另控发散维数中平均磁化向量的范数。式 (2) 是真实正项的下界；真实降幅中带符号的剩余量仍须由实验或空间估计决定。

## 固定中等强度的标量判据

取完整 iid 场 \(v=I\)，仍用 \(Ku=u,\ Y=u\cdot X,\ |u|=1\)，写 \(V(\xi)=\operatorname{Var}_{\sqrt T\,\xi\cdot X}Y\)，\(\delta^2=\operatorname{Var}_\xi V(\xi)\)。在严格二点记录的任意指定强度 \(T>0\)，有
\[
 \limsup_R d_R>0\quad\Longleftrightarrow\quad
                         \limsup_R\operatorname{Var}_\xi V(\xi)>0 .     \tag{6}
\]
这个实验只在同一强度下换两份真正独立的场。各计算量均是标量热方差，无须校准其平均值。在端点，非消失的样本间方差仍是充分判据，由已有的标量普通外场比较直接得到。

为证严格记录的反向控制，写 \(M(\xi)=\mu_{\sqrt T\xi}Y,\ L(\xi)=\log\mu e^{\sqrt T\,\xi\cdot X}\)，\(N=\inf_b E_\xi(M-b\cdot\xi)^2\)。对 \(l\ge1\) 取对称的纵向平均
\[
 M_l(\xi)=\frac{1}{2l}\int_{-l}^l M(\xi+s u)\,ds
          =\frac{L(\xi+l u)-L(\xi-l u)}{2l\sqrt T}.
\]
设 \(\bar V=E_\xi V\)。由 \(\partial_u M=\sqrt T\,V\) 及平移高斯密度，\(\|V(\xi+s u)-\bar V\|_2\le e^{s^2/4}\delta^{1/2}\)。确实 \(|V-\bar V|\le1\)，Cauchy–Schwarz 使平移后的平方均值至多为 \(e^{s^2/2}\delta\)。对 \(M(\xi+s u)-M(\xi)-s\sqrt T\bar V\) 积分，线性项在对称平均中消去，得到 \(\|M_l-M\|_2\le C\sqrt T l e^{l^2/4}\delta^{1/2}\)。另一方面，\(M_l\) 的 Hessian 是两个普通实场中的 \(H\) 之差乘 \(\sqrt T/(2l)\)，故 \(\|\nabla^2 M_l\|_{\rm HS}\le\sqrt{TB_0}/l\)。该函数为奇，在高斯第 \(j\) 阶混沌上二阶导数平方范数的权重为 \(j(j-1)\)，故
\[
 \sqrt N\le C\sqrt T\,l e^{l^2/4}\delta^{1/2}
                    +\frac{\sqrt{TB_0}}{\sqrt6\,l}.                  \tag{7}
\]
已有 \(N\ge c_T d_R^{p_T}\) 对每个固定强度成立，在 \(0<T<1\) 可取 \(p_T=2\)。在 (7) 取 \(l=\max(1,C_T\sqrt{B_0/N})\)，常数取足够大，推出 \(\delta^2\ge c_{T,B_0}\exp[-C_{T,B_0}/d_R^{p_T}]\)。另一方向由 \(d_R\to0\) 时 \(V(\xi)\to1/(1+T)\) 在 \(L^2\) 中成立。若只知道端点平方迹可能发散，上式第二项没有相同的体积一致界。[独立外场最优线性余量的下界，式 (11)](disorder-shell-flow.md) · [端点的标量热律](endpoint-white.md)

## 两份真实白场之间的正四点流

保持整场方差 \(T\) 不动，把其中 \(s\in[0,T]\) 份作为两次制备共用的站点独立布朗外场，再各自用方差 \(T-s\) 的新场补足。两次单层自旋在各自普通外场中独立作热平衡。对 \(C(h)=\operatorname{Cov}_h(A,B)\)，令
\[
 G_C(s)=E[C(h_1)C(h_2)]-(E C(h_1))^2 .
\]
在校准场坐标书写，若 \(B_s\) 是标准布朗运动，则 \(C(h_j)\) 的条件均值为 \(E[C(\sqrt v B_T)\mid B_s]\)。布朗热方程与鞅等距给
\[
 G_C(0)=G_C'(0)=0,\quad G_C(T)=\operatorname{Var}_{\xi} C(h),\qquad
 G_C''(s)=E\left\|E\!\left[
 \sqrt v\,\kappa_{\sqrt v B_T}(A,B,X,X)\sqrt v\mid B_s\right]\right\|_{\rm HS}^{\,2}
 \ge0,\quad 0<s<T .                                                   \tag{8}
\]
一次导数的表达式把内层换作 \(\sqrt v\,\kappa(A,B,X)\)，并取向量范数。\(G_C'(0)=0\) 用整个热协方差对场的偶性。所有平均都在未植入 iid 外场中，正号在对尚未揭示的噪声作条件平均后给出。它允许每个单独的四点读数带符号。

在每个固定内点 \(s=\rho T,\ 0<\rho<1\)，(8) 的曲率有正上极限当且仅当 \(\delta_C^2=\operatorname{Var}C(h)\) 有正上极限。写 \(C(\sqrt T\sqrt v\,\xi)-EC\) 的第 \(j\) 阶 Hermite 能量为 \(a_j\)，则 \(G_C(\rho T)=\sum_{j\ge2}\rho^j a_j\)，奇数项为零。热中心化磁化的统一四阶矩与协方差算子界给 \(\|\nabla_h C\|\le C\)，所以 \(\sum j a_j\le C T\)。在概率权 \(a_j/\delta_C^2\) 上用 Jensen 得
\[
 G_C(\rho T)\ge\delta_C^2\rho^{CT/\delta_C^2},\qquad
 T^2G_C''(\rho T)\ge2\rho^{-2}G_C(\rho T).
\]
上界则由 \(\sup_{j\ge2} j(j-1)\rho^{j-2}<\infty\) 得 \(T^2 G_C''(\rho T)\le C_\rho\delta_C^2\)。因而可直接在 \(s=T/4,T/2,3T/4\) 三个共用方差上取二阶有限差分，其符号非负，非消失与同一个样本方差等价。这些强度变化分配的是两次实际外场的公共部分；(1) 检验的是单份实际外场的总方差。

在 (6) 的严格记录上还可令 \(A,B\) 为预先确定的、彼此宏观分离的两个端点窗。把原探针分为边长 \(\eta R\) 的固定有限个格块。相距至多 \(O(\eta R)\) 的块对在 \(V\) 中的总贡献受 \(C\chi_{C\eta R}/\chi_R\) 上盖，对各份实际场均成立，由正性和 DSS 可直接向零场行和比较。在严格记录该量随 \(\eta\downarrow0\) 趋零。若 (6) 的方差沿子列有正下界，选定足够小的 \(\eta>0\)，用 \(L^2\) 三角不等式和再取子列，至少一对固定分离块的 \(\delta_C^2\) 有正下界。反过来，任一对这种窗的热协方差若有非消失样本涨落，已有白场比较排除 \(d_R\to0\)，这一步包括适用的端点。在这些窗上将 \(C\) 换作只保留年龄 \(cR^2/\log R\) 之后的实际热浴面积，逐场误差是任意预定的负幂。内点二阶导数的高斯混沌乘子 \(j(j-1)\rho^{j-2}\) 有界，所以即使对曲率取极限，这项替换仍保持精度。上述正四点流尚缺在无界三维记录上的独立正下界。[迟龄的真实跨窗协方差](local-field-coupling.md) · [原场的空间记录](vertical-response.md)

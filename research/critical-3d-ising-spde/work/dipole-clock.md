# 补偿键散度场的热浴时钟与二阶记忆

2026-11-30，作者推导。给三维临界 Ising 的一组键加上独立边噪声，每个端点收到符号相反的磁场，再将每条受扰键的耦合加上其噪声方差 \(s\)。保留这份场和增强键、或同时撤去二者，两套实际单位热浴的定向跳跃通量之差在 \(s=R^{-5}\) 时给出 \(-D_R[1+O(R^{-1/3})]\) 的比值，对全部充分大尺度及任意正的观测时长成立。该结论针对期望通量，分母本身很小。另一种实验从同一自旋出发，让两支真实热浴使用公共的或重新抽取的隐藏磁场。在校准局域时钟和 \(R^{-2}\ll s\ll R^{-3/2}\) 时，正时滞的转折位于 \(t\asymp\sqrt s\)。较早的读数来自边噪声的二阶项，较晚的读数来自实际热浴对磁化漂移的再次更新。两个局域系数均严格为正。[原题归一化](../input/problem.md) · [键场及温度补偿](dipole-noise.md) · [单点可逆时钟](local-clock.md)

## 保持场、撤场与瞬时翻转

固定有限边集，每条取一次方向。令 \(b_{ie}=\pm\sqrt{s_e}\) 在键的两个端点取相反符号，其余为零。写 \(d_i=\sum_{e\ni i}s_e\)、\(\tau=(\sum_e s_e^2)^{1/2}\)、\(U_e(\sigma)=\sqrt{s_e}(\sigma_i-\sigma_j)\)，方向与 \(b\) 一致。独立场制备 \(\pi\) 先抽 \(g\sim\gamma=N(0,I)\)，再抽给定该场的真实自旋。植入制备 \(\pi_*\) 先从纯零场 \(\mu_\beta\) 抽自旋，随后 \(g\mid\sigma\sim N(U(\sigma),I)\)。两种制备在给定 \(g\) 后的自旋条件律相同，均为耦合 \(\beta+s_e\)、格点外场 \((bg)_i\) 的 Gibbs 律。两联合律之比 \(d\pi_*/d\pi=L(g)=\mu_\beta e^{g\cdot U-|U|^2/2}\)。以下先在偶周期盒写，取 \(\beta=\beta_c\) 后对固定扰动、固定 \(R\) 耗尽到原无限自由态。[真实磁场的条件律及梯度指数支配](dipole-noise.md)

置 \(u_i=\beta\sum_{j\sim i}\sigma_j\)，\(c_x(u)=(1-x\tanh u)/2\)。用 \(L_g\) 表示真实持场逐点热浴，翻转率为 \(k_i c_{\sigma_i}(u_i+\sum_{j\sim i}s_{ij}\sigma_j+(bg)_i)\)。比较的真实撤场链 \(L_0\) 同时去掉额外键和磁场，速率为 \(k_i c_{\sigma_i}(u_i)\)。可取 \(k_i=1\) 或 \(k_i=\cosh^2u_i\)，两者均独立于 \(g\)，只读邻居，在翻转 \(i\) 时保持不变。

在植入制备中，给定当前自旋，额外键的邻居和被精确抵消：

\[
 u_i+\sum_j s_{ij}\sigma_j+(bg)_i
   =u_i+d_i\sigma_i+\zeta_i,\qquad
 \zeta\sim N(0,C),\quad C_{ii}=d_i,\quad C_{ij}=-s_{ij}\ (i\sim j).
                                                                         \tag{1}
\]

非邻居的 \(C_{ij}=0\)。因此逐点取条件平均后，持场与撤场翻转率之比恰为

\[
 A_d(u)=e^{-d/2}\cosh u\,\mathbb E\operatorname{sech}(u+\sqrt d\,Z),
 \qquad
 \partial_d A_d(u)=-e^{-d/2}\cosh u\,\mathbb E\operatorname{sech}^3(u+\sqrt d\,Z).
                                                                         \tag{2}
\]

这里 \(Z\) 为一维标准正态。第一式把 \(N(dx,d)\) 相对于 \(N(0,d)\) 的密度与 \(c_x\) 相乘后配方，第二式用一维热方程。因而每个方向的速率都乘同一变慢因子 \(1-d\operatorname{sech}^2u+O_\beta(d^2)\)。在纯态上用这些条件平均率形成的比较链保留原 \(\mu_\beta\)。冻结场的轨迹还保存超过当前自旋的信息，下面测量这项差异。普通 iid 站点场的比较链一般另有定向条件场。[站点场的定向修正](disorder-quench.md)

在真正的独立边场制备，式 (2) 对一整个点集的近似还有误差界。记 \(\rho\) 为 \(\pi\) 的自旋边际，\(\bar r_i(\sigma)\) 为给定全自旋的实际第一翻转强度，\(r_i^*(\sigma)=k_i c_{\sigma_i}(u_i) A_{d_i}(u_i)\)。对 \(\tau\le c_\beta\)，

\[
 \sum_{i:d_i>0}\frac{\mathbb E_\rho|\bar r_i-r_i^*|^2}{d_i}
 \le C_\beta\tau^2 .                                                    \tag{3}
\]

证明下节给出的场似然梯度界 \(\|\nabla\log L\|_{L^2(\gamma)}\le C_\beta\tau\)。对 \(\nu_\sigma=\pi(dg\mid\sigma)\)，其相对 \(N(U(\sigma),I)\) 的对数密度梯度为 \(-\nabla\log L\)。令 \(v_i=b_{i,\cdot}/\sqrt{d_i}\)。实际翻转是投影 \(v_i\cdot g\) 的 \(C_\beta\sqrt{d_i}\)-Lipschitz 函数。对该方向的平移一维高斯用 Stein 分部积分，单边速率差至多 \(C_\beta\sqrt{d_i}\,\mathbb E_{\nu_\sigma}|v_i\cdot\nabla\log L|\)。一维 Stein 解的一致界由 OU 半群积分导数、\(\int_0^\infty e^{-t}dt=1\) 得到。又 \(\sum_i v_i v_i^{\mathsf T}\preceq2I\)，因为在每个点对其邻键用加权 Cauchy–Schwarz，再按每键两端求和。以 \(\rho\) 平均即得 (3)。同方差 \(s\) 的宏观盒内，逐点均方根误差的平方平均为 \(O(s^3)\)。

## 从两次物理更新读出场的记忆

在 \(\nu=\pi\) 或 \(\pi_*\) 中给定同一份初态 \(\sigma\)。第一组让两份独立热浴使用同一份 \(g\mid\sigma\)，第二组各自独立抽取 \(g\mid\sigma\) 后再更新。对给定 \(t_1,t_2\) 两组的乘积读数之差是
\(\mathbb E_{\nu_\sigma^{\rm spin}}\operatorname{Cov}_{g\mid\sigma}(P_{t_1}^g F(\sigma),P_{t_2}^g H(\sigma))\)，其中 \(\nu_\sigma^{\rm spin}\) 表示自旋边际。每个读数也可减去同一初态撤去场和额外键后的 \(P_t^0 F(\sigma)\)，上述差不变。对两段时间在零分别作一次导数，得到

\[
 \mathcal M_\nu(F,H)=
 \mathbb E_{\nu_\sigma^{\rm spin}}\operatorname{Cov}_{g\mid\sigma}
                 (L_gF(\sigma),L_gH(\sigma)).
                                                                         \tag{4}
\]

固定 \(R\) 时这些初始导数只用有限支撑及邻居，各速率有界。另可将单条持场平稳轨迹与用条件平均率 \(\bar r_i\) 的比较链相比。后者对自旋边际可逆，因为对真实详细平衡等式积分即可。两条平稳相关的零时二阶导数之差同样是 (4)，由自伴性将二阶生成元移到两侧各一次得到。公共场与重新抽场的两份物理热浴已经实现同一个量。

下面取同一 \(s_e=s\) 在包含探针支撑及其一层邻居的宏观盒内所有键上，盒外取零，受场键数 \(\asymp R^3\)。因此支撑及需要的内点有 \(d_i=6s\)，\(\tau\asymp sR^{3/2}\)。令

\[
 Y=\sum_i a_i\sigma_i,\quad a_i=\varphi(i/R)/\sqrt{V_R},\quad
 S=\sum_i a_i^2,\quad G_a=\sum_{\{i,j\}:i\sim j}(a_i-a_j)^2,\quad
 a_*=\max_i a_i .
\]

取无限临界自由态 \(\mu_cY^2=1\)。光滑性给 \(G_a\le C_\varphi S/R^2\)，又 \(S\asymp1/\chi_R,\ a_*\le C(R^3\chi_R)^{-1/2}\)。对率一热浴，记 \(b_i^0=\operatorname{sech}^2u_i\)。对于 \(\tau\to0\)、\(R\to\infty\)，有

\[
 \mathcal M_\pi(Y,Y)=
 s S\,[\,3\mu_c[(b_0^0-b_{e_1}^0)^2]+o(1)\,] .
                                                                         \tag{5}
\]

方括号中的常数严格为正。相邻两点的邻域存在有限自旋赋值使两个邻居和的绝对值不同，有限能量使其概率有正下界。在植入律，\(L_gY\) 中随机部分为 \(\sum_i a_i \tanh(u_i+6s\sigma_i+\zeta_i)\)。第一阶 Gaussian 投影给 \(s\sum_{i\sim j}(a_i b_i^0-a_j b_j^0)^2\)，其中键计一次，误差为 \(O(s^2 S)\)。这里一阶投影的精确系数为相应的 \(\mathbb E_\zeta\tanh'\)，与 \(b_i^0\) 相差 \(O(s)\)，二阶起的方差 \(O(s^2S)\)。热平均后用立方对称性、平移不变性和 \(G_a/S=O(R^{-2})\) 得 (5)。换回白场的误差见下节。

对校准时钟 \(k_i=\cosh^2u_i\)，写 \(m_i^0=\tanh u_i\) 并令

\[
 c_\beta=72\mu_c[(m_0^0)^2]+12\mu_c[m_0^0m_{e_1}^0]>0,\qquad
 D_s(a)=sG_a+c_\beta s^2S .
                                                                         \tag{6}
\]

有限能量给第一项严格正，第二项由 FKG 非负。对任意两个固定实多项式 \(f,h\) 及 \(s\to0,\ \tau\le c_\beta'\)，有

\[
 \left|\frac{\mathcal M_\pi(f(Y),h(Y))}{D_s(a)}
              -\mu_c[f'(Y)h'(Y)]\right|
 \le C_{f,h,\varphi}
   \left[\tau+R^{-1}+s+\sqrt{\chi_R/R^3}+a_*/\sqrt s\right].           \tag{7}
\]

常数 \(c_\beta'>0\) 可依固定多项式取小。特别 \(s=1/\chi_R\) 且 \(\chi_R/R^{3/2}\to\infty\) 时，各误差均趋零。由全尺度红外对数改进，\(sG_a/(s^2S)\le C\chi_R/R^2\to0\)。式 (5) 与 (7) 给出两个真实局域时钟在同一制备的不同时间曲率阶数。[临界截断易感率的对数界](coulomb-rate.md)

## 计算非线性局部系数

先在植入律固定 \(\sigma\)，对 (1) 的 \(\zeta\) 作高斯正交分解。对 \(Y\) 的第一阶系数是 \(a_i k_i\mathbb E_\zeta\tanh'(u_i+6s\sigma_i+\zeta_i)=a_i[1+O(s)]\)。故一阶方差与 \(sG_a\) 的差至多 \(C(s^2\sqrt{G_a S}+s^3 S)\)。二阶投影的方差恰为

\[
 \tfrac12\sum_{i,j} a_i a_j C_{ij}^2
    [k_i\mathbb E_\zeta\tanh''(u_i+6s\sigma_i+\zeta_i)]
    [k_j\mathbb E_\zeta\tanh''(u_j+6s\sigma_j+\zeta_j)] .
\]

括号内为 \(-2m_i^0+O(s)\)。因此给定 \(\sigma\) 的方差等于

\[
 sG_a+2s^2
 \left[36\sum_i a_i^2(m_i^0)^2+
              \sum_i\sum_{j\sim i} a_i a_j m_i^0m_j^0\right]
        +O_\varphi((R^{-1}+s)s^2S).                                   \tag{8}
\]

最后一和是有序和。证余项时，每个单变量在减去零至二阶投影后 \(L^2\) 范数至多 \(Cs^{3/2}\)，这是将 \(\tanh\) 作二阶 Taylor 展开并用高斯六阶矩。非邻格点的 \(\zeta\) 独立，故这些余项的总方差至多 \(Cs^3 S\)。对 (8) 取期望，\(\sum_i\sum_{j\sim i}a_i a_j=6S-G_a\)，得到 (6)。

对 \(f(Y)\)，随机项的第 \(i\) 个系数变为 \(k_i[f(Y-a_i\sigma_i+a_i)-f(Y-a_i\sigma_i-a_i)]/2\)。它等于 \(k_i a_i[f'(Y)+O_f(a_*(1+|Y|^{\deg f}))]\)。在条件 \(L^2\) 中，这项误差的标准差至多 \(C_f a_*(1+|Y|^{\deg f})\sqrt{s S}\)：对每点用单变量高斯方差界，再用非邻格独立及有界度数。相对 \(\sqrt{D_s(a)}\) 的费用至多 \(C a_*/\sqrt s\)。若这个量超过一，可直接注意 \(a_*^2 S s/D_s(a)\le C a_*^2R^2\)（固定非零紧支撑光滑形状还有 \(G_a\asymp S/R^2\)），故二次误差也受右侧一次界控制。相同处理用于 \(h(Y)\)。

余下是 (8) 乘 \(f'(Y)h'(Y)\)。括号的两种带权局部平均除以 \(S\) 后，其方差均至多 \(C\chi_R/R^3\)。确实，两枚固定支撑的一致有界自旋函数的协方差绝对值，由两支撑之间的二点之和乘固定常数上盖。可给每个函数选取正线性包络，使包络加减该函数均逐点递增，对四种符号用 FKG 即得。加权平均的单个格点权至多 \(C R^{-3}\)，求和用 \(\chi_{C R}\le C_\varphi\chi_R\)。再用 \(\mu_c\) 下宏观磁化的一致高阶矩，得到 (7) 除 \(\tau\) 外的误差。[正源的矩界与空间方差比较](source-geometry.md)

## 在真正的未植入白场下保留相对精度

对每个固定 \(p\ge2\)，在 \(\tau\) 足够小时，似然有

\[
 \|L-1\|_{L^p(\gamma)}+\|\nabla L\|_{L^p(\gamma)}
       +\|L^{-1}-1\|_{L^p(L\gamma)}\le C_{p,\beta}\tau .
                                                                         \tag{9}
\]

记 \(L_{ks}\) 为将所有 \(s_e\) 乘同一正常数 \(k\) 后的似然。从 [FSS 的原有限支撑估计 (2)](dipole-noise.md)，\(\|L_{ks}-1\|_2=O_{k,\beta}(\tau)\)。高斯 Mehler 半群有 \(P_\rho L_{ks}=L_{\rho^2ks}\)。对 \(k=p-1,\rho=k^{-1/2}\) 用正向超收缩给第一项，更高阶后再作一次固定时间的 Mehler 平滑给梯度项。后一步对任一单位方向的方向导数在核中只乘标准高斯的一维线性量，Cauchy–Schwarz 后再取单位向量的上确界即可，对维数一致。为控制负矩，取 \(p_0=1/2,\ q<0\) 固定，再取足够大的固定 \(k\) 满足 \(k^{-1}\le(1-p_0)/(1-q)\)。反向 Gaussian 超收缩给 \(\|L_s\|_q\ge\|L_{ks}\|_{p_0}\)，右侧趋于一，故任意预先指定阶数的负矩一致有界。对 \(|L-1|^pL^{1-p}\) 作 Hölder 即得 (9) 第三项，也得到 (3) 使用的 \(\|\nabla\log L\|_{L^2(\gamma)}\le C_\beta\tau\)。[Gaussian 正反向超收缩的参数](https://arxiv.org/abs/1707.03163)

令 \(Z_f=L_gf(Y)-\mathbb E_{\pi_*}(L_g f(Y)\mid\sigma)\)。在植入律下，对任一固定有限 \(p\ge2\)，校准时钟有 \(\|Z_f\|_p\le C_{p,f}\sqrt{D_s(a)}\)。对 \(f(y)=y\)，从各格点的函数中减去一阶线性项 \(a_i\zeta_i\)，其和的方差为 \(sG_a\)。每点余下的中心项 \(L^p\) 范数至多 \(C_p s |a_i|\)。两种格点奇偶色各自内部的高斯坐标独立，对每色的中心和用独立变量矩不等式，合得 \(C_p s\sqrt S\)。一般 \(f\) 的离散差分余项如上，条件范数多出 \(C_{p,f}a_*\sqrt{s S}(1+|Y|^{\deg f})\)，与 \(\sqrt{D_s(a)}\) 的比由 \(C a_*R\) 一致上盖。最后以纯态高阶矩平均。普通单位时钟相同估计以 \(\sqrt{s S}\) 为单位。

式 (9) 和 Hölder 表明，把 \(\mathbb E Z_f Z_h\) 从 \(\pi_*\) 换成 \(\pi\) 的误差至多 \(C\tau D_s(a)\)，且白场下 \(\|Z_f\|_4\le C\sqrt{D_s(a)}\)。条件中心也可以更换。因为 \(\mathbb E_{\pi_*}(Z_f\mid\sigma)=0\)，对任意自旋函数 \(B\) 有 \(\mathbb E_\pi[BZ_f]=\mathbb E_\pi[B(1-L)Z_f]\)。由 \(L^2(\rho)\) 对偶性和 (9)，\(\|\mathbb E_\pi(Z_f\mid\sigma)\|_2\le C\tau\sqrt{D_s(a)}\)。因此条件中心的乘积只花 \(O(\tau^2D_s(a))\)。这证明实际白场下的 (7)，同样给出 (5)。单纯的整份快照总变差估计无法直接支付这么小的曲率单位。

## 四阶原磁化的有符号测量

在 (7) 中取 \(f(y)=y^2/2,\ h(y)=(y^4-6y^2+3)/4\)。由于 \(f'h'=y^4-3y^2\)，再用 (7) 对 \(f=h=y\) 的校准，在误差趋零时得到

\[
 \frac{\mathcal M_\pi(Y^2/2,(Y^4-6Y^2+3)/4)}
      {\mathcal M_\pi(Y,Y)}
 =-D_R+O_\varphi\!\left[
 sR^{3/2}+R^{-1}+s+\sqrt{\chi_R/R^3}+a_*/\sqrt{s}\right].            \tag{10}
\]

在 \(s=1/\chi_R,\ \chi_R/R^{3/2}\to\infty\) 的尺度，该动态比值具有固定负下界的幅度，便足以推出题目的非高斯子列。还可选完全不读四点的 \(s=R^{-39/20}\)。此时 \(\tau=O(R^{-9/20})\)，\(\chi_R\le C R^2\)、\(\chi_R\ge cR^{4/3}\) 支付其它项，(10) 的绝对误差为 \(O(R^{-9/20})\)。在原电流已有的一列 \(D_R\ge cR^{-2/5}[\log(2+R)]^{-7/5}\) 上，此比值等于 \(-(1+o(1))D_R\)，符号严格为负，且分母由二阶噪声主导。式 (7) 的正局部系数自身在高斯化时也存在，有符号比值仍缺与尺度无关的独立下界。[原探针所用的四点和二点尺度](spatial-field-screen.md)

## 非零时滞的转折

仍用校准时钟，把 (4) 的两段实验改为同一个正时滞 \(t\)，并在两端都读 \(Y\)。公共场与独立条件重抽场的乘积读数之差为

\[
 B_R(t)=\mathbb E_\rho\operatorname{Var}_{g\mid\sigma}(P_t^gY(\sigma)).
\]

和 (4) 一样，每条持场末时预测可先减去同刻恢复原温度、零场后的预测。若 \(s\to0,\ sR^{3/2}\to0,\ sR^2\to\infty\)，则对任意 \(0<t=t_R=o(s^{1/4})\)，有

\[
 \boxed{\quad
 B_R(t)=(1+o(1))\,S
      [\,c_\beta t^2s^2+c'_\beta t^4s\,],\qquad c'_\beta>0 .
 \quad}                                                               \tag{11}
\]

第一项支配 \(t\ll\sqrt s\)，第二项支配 \(\sqrt s\ll t\ll s^{1/4}\)，在 \(t/\sqrt s\to\lambda\in(0,\infty)\) 的实际更新时长上两项同时保留。例如 \(s=1/\chi_R\) 且 \(\chi_R/R^{3/2}\to\infty\) 时，可用到对数红外界所保证的 \(sR^2\to\infty\)。这是总尝试时钟取每点有界速率时的短时间分叉实验。

证明中先在植入律固定初始 \(\sigma\)，写 \(\zeta_i=\sqrt{s}\,\xi_i\)。同方差盒在支撑之外留够固定格距的余量。之后施加生成元时，\(g\) 保持固定，因此在一般被更新的构形 \(\eta\) 上，普通场的一阶随机项仍为 \(\sqrt s\,\xi_i\)，其余温移为 \(O(s)\)，只依赖固定邻域的 \(\sigma,\eta\)。记 \(L\) 为纯临界校准生成元，\(D_i f(\eta)=[f(\eta^{i,+})-f(\eta^{i,-})]/2\)。校准消去 \(\operatorname{sech}^2u_i\) 后，生成元对 \(\sqrt s\) 的一阶项为 \(B_\xi=\sum_i\xi_i D_i\)。特别 \(B_\xi Y=\sum_i a_i\xi_i\) 与 \(\eta\) 无关，故 \(L B_\xi Y=0\)。

对任意依赖 \(g,\sigma\) 的读数，以下 \([\,\cdot\,]_*\) 表示减去植入律给定 \(\sigma\) 的条件均值。对每个固定 \(p\ge2\)，有

\[
 \begin{split}
 [L_g^2Y]_* &=\sqrt s\,B_\xi LY+O_{L^p(\pi_*)}(s\sqrt S),\\
 \|[L_g^3Y]_*\|_p&\le C_p\sqrt{sS},\qquad
 \|L_g^4Y\|_p\le C_p\sqrt S .                                         \tag{12}
 \end{split}
\]

前两式可先对 \(\sigma_i\) 展开。它的固定阶生成元只读固定邻域，速率前三次场导数有界。\(L_g^2\sigma_i\) 的一阶项为 \(B_\xi L\sigma_i+ L B_\xi\sigma_i=B_\xi L\sigma_i\)，二阶余项在给定 \(\sigma\) 下的 \(L^p\) 范数为 \(O_p(s)\)。三次生成元只需零阶展开，随机余项为 \(O_p(\sqrt s)\)。给定 \(\sigma\) 后，这些中心余项在相距足够远的格点独立，对固定种颜色分别求和即付 \(\sqrt S\)。最后一式则给定 \(g\)，令 \(F_i=L_g^3\sigma_i\) 为一致有界的局部函数。\(L_g\sum_i a_iF_i\) 在更新点 \(j\) 的一项，在给定 \(j\) 外自旋后均值为零，绝对值至多 \(C\sum_{i:\,|i-j|\le C}a_i\)，支撑也在 \(j\) 的固定邻域。将 \(j\) 分为固定种相隔足够远的颜色，给定该色之外的自旋，每项只读自己一个未固定自旋，且这些自旋按近邻 Gibbs 条件律独立。这就给固定 \(g\) 的 \(L^p\) 界。由平稳收缩，半群在 \(t^3\) 项以后的积分余项为 \(O_{L^p(\pi_*)}(t^4\sqrt S)\)。

一阶噪声的空间系数可以直接求出。写 \(B_\xi LY=\sum_i\xi_i C_i(a)\)，则

\[
 C_i(a)=-a_i\cosh^2u_i+
 \tfrac12\sinh(2\beta_c)
    \sum_{j\sim i}a_j
     \exp\!\left[-2\beta_c\sigma_j
                   \sum_{k\sim j,\ k\ne i}\sigma_k\right].           \tag{13}
\]

这是对 \(LY=\sum_i a_i(\tfrac12\sinh(2u_i)-\sigma_i\cosh^2u_i)\) 取 \(D_i\) 的结果。设 \(C_i(\mathbf1)\) 为右式各系数取一所得局部函数。由邻点差和 \(G_a/S=O(R^{-2})\)，将 \(C_i(a)\) 替为 \(a_i C_i(\mathbf1)\) 的 \(\ell^2\) 误差至多 \(C\sqrt{G_a}\)，对每份自旋一致。故

\[
 \mathbb E_{\pi_*}(B_\xi LY)^2
   =\sum_{\{i,j\}:i\sim j}\mu_c[(C_i(a)-C_j(a))^2]
   =(4c'_\beta+o(1))S,\quad
 c'_\beta=\tfrac34\mu_c[(C_0(\mathbf1)-C_{e_1}(\mathbf1))^2]>0 .
\]

在 \(C_0(\mathbf1)\) 中格点 \(-2e_1\) 的自旋只出现在 \(j=-e_1\) 的指数项，翻转时它改变一个有固定正幅度的数。在 \(C_{e_1}(\mathbf1)\) 中该点在支撑外。有限能量保证平方差期望严格为正。

从 \(t[L_gY]_*\) 保留它在初始 \(\xi\) 中的二阶正交投影，其余项在 \(L^p\) 中为 \(O_p(t[\sqrt{sG_a}+s^{3/2}\sqrt S])=o(t s\sqrt S)\)。此处逐点减去二阶 Taylor 多项式、在奇偶色中求和，给同 (8) 的固定阶矩误差，\(sR^2\to\infty\) 支付平滑梯度。保留项的方差为 \((c_\beta+o(1))t^2s^2 S\)。由 (12)，从二次时间项保留 \(t^2\sqrt{s}\, B_\xi LY/2\)，其为一阶 Gaussian 投影，与前项在给定 \(\sigma\) 下正交。总余项在 \(L^p\) 中为

\[
 o(t s\sqrt S)+O_p\big((t^2s+t^3\sqrt s+t^4)\sqrt S\big)
       =o\big((ts+t^2\sqrt s)\sqrt S\big).
\]

最后使用 \(t^2/\sqrt s\to0\)。所得条件中心变量的四阶及八阶范数也受 \(C(ts+t^2\sqrt s)\sqrt S\) 控制。按 (9) 后的条件投影证明换回真正的独立边场，两项方差之和的相对误差再加 \(O(\tau)\)。这完成 (11)，其中转折后的线性噪声来自真实局域更新重新作用于磁化漂移。

## 同刻恢复纯临界键后的定向变差

回到物理上每点速率一的两种热浴 \(k_i=1\)。从同一份真实独立场及初始自旋制备，一种持场保留额外键，另一种同时撤去二者。对仪器读数选固定的有界正权 \(w_i(\sigma_{-i})\)，在观测时间 \((0,T]\) 内逐次实际翻转记录
\(\Phi_T(f,h)=\sum_{\rm flips\ at\ }i w_i\,\Delta_i f(Y)\,\Delta_i h(Y)\)。
定义 \(J_T(f,h)=[\mathbb E_{\rm 撤}\Phi_T-\mathbb E_{\rm 持}\Phi_T]/T\)。以下两个具体取法都是读数对实际跳跃的加权，生成元保持单位时钟不变。

隐去数据后的初始分布有比联合总变差更小的误差。对 \(\tau\le c_\beta'\) 有

\[
 \boxed{\qquad
 \left\|d\rho/d\mu_c-1\right\|_{L^2(\mu_c)}\le C_\beta\tau^2 .
 \qquad}                                                               \tag{14}
\]

确实，两份自旋边际都全局反演对称，可将任意 \(F\in L^2(\mu_c)\) 换成其中心偶部，范数不增。置 \(D_F(g)=\mu_c[F e^{g\cdot U-|U|^2/2}]\)，则 \(\mathbb E_\gamma D_F=0\)。对两份独立纯态自旋写 \(Z=U(\sigma)\cdot U(\sigma')\)，两份的反演和中心化给

\[
 \|D_F\|_{L^2(\gamma)}^2
 =\mu_c^{\otimes2}[F(\sigma)F(\sigma')(\cosh Z-1)]
 \le C_\beta\tau^2\|F\|_{L^2(\mu_c)}^2 .
\]

最后一步用 [梯度重叠的指数界](dipole-noise.md)，它使 \(Z\) 是尺度 \(C_\beta\tau\) 的中心次高斯变量，故 \(\|\cosh Z-1\|_2\le C_\beta\tau^2\)。又 (9) 的证明给 \(\|1/L-1\|_{L^2(\gamma)}\le C_\beta\tau\)。于是 \(|\rho F|=|\mathbb E_\gamma[D_F(1/L-1)]|\le C_\beta\tau^2\|F\|_2\)，由对偶性即得。纯临界半群在 \(L^2(\mu_c)\) 收缩，使 (14) 对撤场后每个时刻也成立。

取 \(w_i=1\)。给定初态的瞬时跳跃补偿子以及 (2)、(3) 给

\[
 \frac{J_{0+}(f,h)}{sS}
   =12\mu_c[\operatorname{sech}^4u_0]\,\mu_c[f'(Y)h'(Y)]
      +O_{f,h,\varphi}(\sqrt s+\tau^2+a_*+\sqrt{\chi_R/R^3}).         \tag{15}
\]

所用线性项为 \(4\sum_i a_i^2 d_i\,\mathbb E_\rho[c_{\sigma_i}(u_i)\operatorname{sech}^2u_i f'(Y)h'(Y)]\)，\(d_i=6s\)。离散差分及 (2) 的 Taylor 余项分别花 \(O(a_*sS)\)、\(O(s^2S)\)。把实际第一翻转率与 \(r_i^*\) 比较时，(3) 的误差至多 \(C\tau(\sum_i d_i a_i^4)^{1/2}\)，这里的多项式矩由 (14) 及纯态高阶矩支付。因固定光滑权有 \(\sum a_i^4\le C R^{-3} S^2\)，该项至多 \(Cs^{3/2}S\)。在主项用 (14) 换回 \(\mu_c\)，再以 (8) 的局域平均方差证明去掉与 \(Y\) 的相关。条件于 \(i\) 外自旋，\(\mu_c[c_{\sigma_i}(u_i)\mid\sigma_{-i}]=\operatorname{sech}^2u_i/2\)，得到 (15)。

若选 \(w_i=\cosh^4u_i\)，局部系数可在真实的每一条翻转边上消掉。此时先保持 \(B_i^f=[f(Y-a_i\sigma_i+a_i)-f(Y-a_i\sigma_i-a_i)]/2\) 与 \(B_i^h\)，二者均不含 \(\sigma_i\)。在纯态中有精确的条件平均
\(\mu_c[w_i c_{\sigma_i}(u_i)\operatorname{sech}^2u_i\mid\sigma_{-i}]=1/2\)。
之后再把 \(B_i^fB_i^h\) 换成 \(a_i^2 f'(Y)h'(Y)\)。因此 (15) 的主系数变为 \(12\)，且去掉 \(\sqrt{\chi_R/R^3}\) 误差。

对任意 \(T>0\)，持场期望的单位时间通量因给定 \(g\) 的平稳性而等于初始通量。撤场的通量被积函数为 \(\rho P_t^0 B_0\)，其中 \(B_0=\sum_i w_i c_{\sigma_i}(u_i)\Delta_i f\,\Delta_i h\)。有 \(\|B_0\|_{L^2(\mu_c)}\le C_{f,h}S\)。由 (14)，其与 \(\rho B_0\) 的差一直至多 \(C\tau^2S\)。故用这枚可见权重，在所有 \(T>0\) 一致有

\[
 \frac{J_T(f,h)}{sS}
    =12\mu_c[f'(Y)h'(Y)]
       +O_{f,h,\varphi}(\sqrt s+\tau^2+a_*+\tau^2/s).                 \tag{16}
\]

取事先指定的 \(s=R^{-5}\)，则 \(\tau^2/s=O(R^{-2})\)、\(a_*\le CR^{-13/6}\)。令 \(F=Y^2/2,\ H_4=(Y^4-6Y^2+3)/4\)，以下以 \(J_T(F,H_4)\) 简记该对多项式的通量。纯态硬自旋给 \(D_R\ge c\chi_R/R^3\ge cR^{-5/3}\)，因而

\[
 \boxed{\qquad
   \frac{J_T(F,H_4)}{J_T(Y,Y)}
       =-D_R+O(R^{-2})=-D_R[1+O(R^{-1/3})],
      \qquad T>0 .
 \qquad}                                                               \tag{17}
\]

这里是两协议的期望累计交叉变差之差。分母仅为 \(12sS[1+o(1)]\)，(17) 没有给一条样本路径识别该微弱差值的误差率。它在所有充分大尺度的物理单位时钟上读回原四阶量，(11) 则在强得多的 \(s\gg R^{-2}\) 制备中分辨不同的时滞机制。[硬自旋场强下界](thermal-window.md)

# 原格点 Langevin 恢复力在磁化时钟上的条件噪声

2026-11-30，作者推导。取零场三维最近邻临界 Ising 的局域 Langevin 提升，固定提升参数 \(s>1\)。若 \(\chi_L/L^2\to0\)，磁化在自身的热力学时钟上趋于静止，直接施加在它上面的布朗噪声仍有方差 \(2t\)。在实际扩散中扣除恢复力对同时磁化的最佳线性回归后，余力的时间积分趋于同一枚布朗噪声减去初磁化乘时长。其自协方差极限为 \(2\delta_0+1\)，与正时差磁化的协方差趋于 \(-1\)。这给出条件于真实初态的噪声读数，也给出不同空间读数之间的有符号检验。[原格点连续扩散、平衡提升及能量比较](lattice-langevin.md) · [所用二点红外小量及更强估计的前提](coulomb-rate.md)

## 用原热浴估计连续读数的损失

在平稳连续边际记 \(H_z=-\mathcal L_z\)，单位格点率热浴记 \(H_\sigma\)。取任意非零实有限支撑格点系数 \(a\)，\(F=a\cdot\sigma\)，\(C=c_a\cdot z\)，其中 \(c_a\) 在格点行等于 \(a/s\)，键行等于零。给定自旋，有 \(C=F+c_a\cdot\xi\)，\(\xi\) 是独立标准高斯。写

$$
 \tau=|c_a|^2,\qquad v=\operatorname{Var}C=\operatorname{Var}F+\tau,\qquad
 T=v/\tau,\qquad Y=C/\sqrt v .
$$

对题面形状的标准化磁化，\(T\asymp\chi_R\)。以下也适用于系数变号、支撑形状随 \(R\) 变化且 \(T=T_R\to\infty\) 的读数。在原自由态，对所有 \(u\ge1\) 有

$$
 \Delta(u):=\langle Y,(1-e^{-uH_z})Y\rangle
 \ \le\ C_s\min\!\left\{1,\frac{1+\chi_{\lceil\sqrt u\rceil}}{T}\right\}.
 \tag{1}
$$

令 \(Jg=\mathbb E[g(\sigma)\mid z]\)。对每枚自旋圆柱函数 \(g\)，条件 Jensen 和真实能量比较给 \(\|C-Jg\|^2\le\tau+\|F-g\|^2\)，\(\mathcal E_z(Jg)\le b\,\mathcal E_\sigma(g)\)，\(b=s^2+12\beta_c\)。使用 \(\inf_h(\|C-h\|^2+u\mathcal E_z(h))=\langle C,uH_z(1+uH_z)^{-1}C\rangle\)，且 \(1-e^{-x}\le2x/(1+x)\)，得

$$
 v\Delta(u)\le 2\tau+2\langle F,buH_\sigma(1+buH_\sigma)^{-1}F\rangle .
$$

热浴响应核 \(k_t(x)=\langle H_\sigma\sigma_0,e^{-tH_\sigma}\sigma_x\rangle\) 逐项非负。故 \(\langle F,H_\sigma e^{-tH_\sigma}F\rangle\le\|a\|_{\ell^2}^2\sum_x k_t(x)\)，变号系数亦成立。乘 \(e^{-t/(bu)}\) 积分，零动量响应的预解式上界给上式最后一项至多 \(C_s\|a\|_{\ell^2}^2\chi_{\lceil\sqrt u\rceil}\)。这证明 (1)。[热浴正核与零动量预解式 (6)–(8)](memory-response.md)

也可按本单元的有限自由盒约定使用 (1)。先在有限盒中以任意固定的圆柱 \(g\) 作变分测试，再穷竭自由盒。联合提升的局部平方误差和热浴能量收敛到无限自由态，在无限态圆柱型核上取下确界即得相同上界。每个固定观察时间的连续局部过程也由自由盒逼近。各漂移只依赖有限距离的坐标且一致 Lipschitz，截去距离 \(n\) 步以外的数据对固定体窗的均方根影响至多为 \(C_t(Ct)^n/n!\) 乘多项式边界计数，这由逐层积分差方程得到。平衡初态各坐标的二阶矩一致有界。先固定 \(R,u\) 再穷竭即可。

## 条件于实际初态的布朗读数

将扩散加速 \(T\) 倍，记 \(Y_t=Y(z_{Tt})\)，\(B_t=(c_a/|c_a|)\cdot W_{Tt}/\sqrt T\)。这是实际驱动噪声上的标准布朗运动，独立于整个初态 \(z_0\)。定义同时正交的恢复力

$$
 U_t=[(TH_z-I)Y](z_{Tt}),\qquad \mathbb E[U_tY_t]=0 .
$$

正交性来自 \(\mathcal E_z(Y)=T^{-1}\)。由原 SDE 逐路径有

$$
 \int_0^t U_j\,dj
     =\sqrt 2\,B_t-(Y_t-Y_0)-\int_0^tY_j\,dj .
 \tag{2}
$$

若 \(\chi_L=o(L^2)\)，则对每个固定 \(K\)，沿任意 \(T\to\infty\) 有

$$
 \mathbb E\sup_{0\le t\le K}|Y_t-Y_0|^2\to0,\qquad
 \mathbb E\sup_{0\le t\le K}
   \left|\int_0^t U_j\,dj-\sqrt2 B_t+tY_0\right|^2\to0 .
 \tag{3}
$$

实际上 (1) 使固定时刻的增量平方均值 \(2\Delta(Tt)\) 趋零。对路径模量，在 \([0,K]\) 上将平稳扩散反转。正向和反向的 Itô 分解具有相同漂移、恒定二次变差 \(2\,dt\) 的鞅。正向增量与取负的反向增量取半和后漂移抵消，故 \(Y\) 的模量可由这两个布朗鞅的模量之和控制。两者允许相关。有限网格上用 (1)，再缩网格，布朗模量的二阶界及上确界的统一四阶矩给 (3)。后一式由 (2) 得到。

因此条件于 \(z_0\)，实际积分余力的条件路径律与初值为零、漂移为 \(-Y_0\)、扩散系数为 \(\sqrt2\) 的布朗路径律，其上确界距离的条件二次 Wasserstein 距离平方在初态上平均趋零。耦合正是 (2) 中同一个投影噪声。特别地，条件于 \(z_0\) 的积分余力方差在平均意义下趋于 \(2t\)，条件均值与 \(-tY_0\) 的均方差趋零。这些结论允许初态磁化具有任意子极限分布。

取 (3) 与光滑紧支撑的时间测试配对，对积分分部，得到平稳余力的时差协方差在分布意义下趋于 \(2\delta_0+1\)。两项分别来自布朗创新和独立的 \(Y_0\)。还可逐个读取非零时差。记 \(A=TH_z\)，\(\nu\) 是 \(Y\) 的概率谱。由 (1)，\(\int(1-e^{-\lambda})\,d\nu\to0\)。每个固定 \(t>0\) 下，\(\lambda^2e^{-t\lambda}\le C_t(1-e^{-\lambda})\)，因而 \(Ae^{-tA/2}Y\to0\)、\(e^{-tA/2}Y-Y\to0\) 于均方。两次分别配对得

$$
 \mathbb E[U_tU_0]\longrightarrow1,\qquad
 \mathbb E[U_tY_0]\longrightarrow-1 \qquad (t>0).
 \tag{4}
$$

这枚恢复力的瞬时值为 \(TH_zY=(T/\sqrt v)(C-a\cdot\tanh(Q^\mathsf Tz))\)。扣去 \(Y\) 后仍能在延迟时刻辨认初磁化，因此只用同时读数的线性回归替代动态漂移会漏掉 (2) 中与驱动同阶的随机项。

## 扣掉给定当前读数后的全部条件均值

对题面正探针，假设 \(d=D_R\to0\)，在 \(Y\) 的支撑之外取一枚严格局域的标准 OU 坐标 \(G\)。具体可用一条边行和两端格点行组成的单位向量 \(e\)，满足 \(Q^\mathsf Te=0\)、\(e\cdot c_a=0\)，置 \(G=e\cdot z\)。它的布朗驱动独立于正交补，平衡时它与自旋及 \(Y\) 独立。令 \(\delta=d^{1/4}\log(e/d)\)，观测 \(Z=Y+\delta G\)，并对同一个微观力做完整条件回归，

$$
 M(Z)=\mathbb E[TH_zY\mid Z],\qquad V=TH_zY-M(Z).
$$

原扩散分部积分给 \(M(y)=-(\log p)'(y)\)，\(p\) 为 \(Z\) 的密度。记 \(b_\delta=1+\delta^2\)，\(d_z=3-\mathbb EY^4\)，\(h_{3,b}(y)=y^3-3by\)。在整个真实 \(Z\) 律下有

$$
 \left\| M(Z)-\frac{Z}{b_\delta}
     -\frac{d_z}{6b_\delta^4}h_{3,b_\delta}(Z)\right\|_2
       \le C d^{3/2},\qquad \|M(Z)-Y\|_2\le C(\delta+d).
 \tag{4a}
$$

记 \(\gamma\) 为 \(N(0,b_\delta)\) 的密度。在[条件恢复力的密度展开 (1)–(2)](conditional-force.md)中保留更多项。在 \(|t|\le c d^{-1/4}\)，对数特征函数的 \(2n\) 阶系数至多 \(C^{2n}d^{n/2}\)，\(n\ge2\)。取小的 \(c\) 后，高于二次的级数有界。将它截在 \(n<20\)，再展开指数至九次，余项与 \((1+|t|)e^{-b_\delta t^2/2}\) 的积分至多为 \(Cd^{10}\)。这是因为被舍去的对数尾由 \(Cd^{10}|t|^{40}\) 控制，指数展开余项有同阶多项式上界。区间外的真实特征函数由 \(e^{-\delta^2t^2/2}\) 控制，带任意固定幂权的积分仍是 \(O(d^{10})\)。傅里叶反演给

$$
 p=\gamma-\frac{d_z}{24}\gamma^{(4)}+\gamma P+r,\qquad
 \|r\|_{C^1}\le C d^{10},
$$

其中 \(P\) 是固定次数的多项式，系数为 \(O(d^{3/2})\)。在 \(|y|\le L=\sqrt{12b_\delta\log(1/d)}\) 上，\(\gamma(y)\ge cd^6\)，且 \(p/\gamma=1+o(1)\) 一致成立。对数求导时，扣除 (4a) 的两项后误差由 \(Cd^{3/2}(1+|y|)^k\) 控制，\(k\) 固定。其在真实测度下的二范数由统一多项式矩支付。题面正磁化的高斯矩母函数上界以及两份独立高斯噪声给 \(\mathbb P(|Z|>L)\le2d^6\)。加独立高斯另给 \(M(Z)=\delta^{-1}\mathbb E[G\mid Z]\)，所以尾区上的二范数至多 \(\delta^{-1}\|G\|_8(2d^6)^{3/8}\le Cd^2\)。同一区域上三次多项式可用其统一八阶矩估计。最后 \(\|Z/b_\delta-Y\|_2\le C\delta\)，这证明 (4a)。

将 \(V(z_{Tt})\) 代替 \(U_t\)，式 (3) 和其中给定整个初态的路径耦合仍成立。事实上两种积分在固定窗口的上确界之差的均方根至多为 \(KC(\delta+d)\)。每个固定 \(t>0\) 还有

$$
 \mathbb E[V(z_{Tt})\mid Z(z_{Tt})]=0,\qquad
 \mathbb E[V(z_{Tt})Z(z_0)]\longrightarrow-1,\qquad
 \mathbb E[V(z_{Tt})V(z_0)]\longrightarrow1 .                      \tag{4b}
$$

在正时差处将半群各分一半，\(\|e^{-tTH_z/2}U\|_2\le C_t\)，再以 (4a) 替换两端即可。零时差的全部条件回归正交性是逐尺度精确等式。观测噪声的标准差趋零，其大小在 (4a) 中明确。极细的原始磁化值仍可能携带这个观测精度以下的信息。

## 空间分开时的负交叉记忆

对固定个数的中心连续磁化读数 \(X_i=c_{a_i}\cdot z\) 取共同时间 \(T_R\to\infty\)。设 \(\Sigma_R=\mathbb E[XX^\mathsf T]\to\Sigma>0\)，\(Q_R=T_R(c_{a_i}\cdot c_{a_j})_{ij}\to Q_\infty\)。这里 \(Q_R\) 是这些读数的 Dirichlet 矩阵。定义 \(K_R=Q_R\Sigma_R^{-1}\)，\(U_R=T_RH_zX-K_RX\)，故余力与每个同时的 \(X_j\) 均正交。(1) 的未归一化形式给每个分量相同的冻结结论。令 \(\mathcal W_R(t)=(\sqrt2\,c_{a_i}\cdot W_{T_Rt})_i\)，则对每个固定 \(K\) 有

$$
 \mathbb E\sup_{0\le t\le K}\left|
 \int_0^t U_R(z_{T_Rj})\,dj-\mathcal W_R(t)+tK_RX(z_0)\right|^2\to0 .
$$

\(\mathcal W_R\) 独立于初态，协方差为 \(2(t\wedge t')Q_R\)。式 (4) 的谱估计逐行应用给每个 \(t>0\) 的交叉读数，式 (3) 给集中在同时刻的部分，

$$
 \begin{aligned}
 \mathbb E[U_R(z_{T_Rt})X(z_0)^\mathsf T]&\longrightarrow-Q_\infty,\\
 \mathbb E[U_R(z_{T_Rt})U_R(z_0)^\mathsf T]&\longrightarrow Q_\infty\Sigma^{-1}Q_\infty,\\
 \operatorname{Cov}_{\rm lag}(U_R)&\longrightarrow
                  2Q_\infty\delta_0+Q_\infty\Sigma^{-1}Q_\infty
                      \quad\text{于时间分布}.
 \end{aligned} \tag{5}
$$

例如在真实轴向记录上取两枚空间支撑不交的小块正源，使用磁化方差归一化及 \(T_R=\chi_R\)。可选得 \(\Sigma_{12}>0\)、\(\det\Sigma>0\)，方法是在记录内部选固定正分离的小球，二点下界保住交叉协方差，再缩小半径使其相对两个自方差严格小。此时 \(Q_\infty=\operatorname{diag}(q_1,q_2)\) 有正对角元。两处的布朗驱动独立，而任何固定正时差处的两份余力具有严格负的极限协方差 \(-q_1q_2\Sigma_{12}/\det\Sigma\)。两处余力都须扣除同一个二元最佳线性预测。[轴向记录中的二点包络](interior-response.md) · [分开小块的非退化方差比较](conditional-force.md)

若这些固定正源所在的记录另有 \(d=D_R\to0\)，亦可扣除两份读数上的全部同时条件回归。取彼此独立、与两枚磁化正交的局域 OU 坐标，读 \(Z=X+\delta'G\)，其中 \(\delta'=1/\log(e/d)\)。分部积分给 \(\mathbb E[T_RH_zX\mid Z]=-Q_R\nabla\log p(Z)\)。有限个固定源的同一密度展开在 \(\delta'\ge d^{1/4}\log(e/d)\) 时仍成立，可将多出的独立高斯方差卷入原展开。取 \(L=\sqrt{\omega\log(1/d)}\)，\(\omega>0\) 足够小，使相应高斯密度在半径 \(L\) 上至少为 \(c\sqrt d\)，这使用 \(\Sigma>0\)。球内的对数导数误差趋零。球外，分量次高斯尾给概率 \(O(e^{-cL^2})\)，分数 \(-\nabla\log p=(\delta')^{-1}\mathbb E[G\mid Z]\) 的尾区二范数至多 \(C(\delta')^{-1}e^{-c'L^2}=o(1)\)。所以 \(\|\mathbb E[T_RH_zX\mid Z]-K_RX\|_2\to0\)。以上负交叉极限和布朗路径耦合，在同时对整个 \(Z\) 向量作非线性回归后保留。

## 第三 Hermite 读数保留原缺口的时间窗

返回单一题面正探针，令 \(h_3(y)=y^3-3y\)，\(D^z=3-\mathbb EY^4=D_R(\operatorname{Var}F/v)^2\)，因此 \(D^z/D_R=(1-1/T)^2\)。对实际微观时差 \(u\ge1\)，写 \(\eta=\min\{1,C_s(1+\chi_{\lceil\sqrt u\rceil})/T\}\)。则

$$
 \left|\langle (TH_z-I)e^{-uH_z}Y,h_3(Y)\rangle-D^z\right|
 \ \le\ C(1+T/u)\eta\log(e/\eta).
 \tag{6}
$$

证明时写 \(D_u(g)=\langle g,(1-e^{-uH_z})g\rangle\)。题面正磁化有统一次高斯尾，独立的辅助高斯保持这一界。对时间两端的 \(|Y|\) 截在 \(L=\sqrt{C\log(e/\eta)}\)，利用 \(2D_u(g)=\mathbb E[(g(z_u)-g(z_0))^2]\) 及 (1)，得 \(D_u(h_3(Y))\le C\eta\log^2(e/\eta)\)。截去的部分用两端的尾界、Cauchy–Schwarz 和统一十二阶矩控制。最后 \(0\le uH_ze^{-uH_z}\le1-e^{-uH_z}\) 与正型 Cauchy–Schwarz 控制时间导数和协方差损失，且 \(-\mathbb E[Yh_3(Y)]=D^z\)。同时刻亦有 \(\mathbb E[U_0h_3(Y_0)]=D^z\)，因为原扩散分部积分给 \(\mathbb E[(TH_zY)h_3(Y)]=\mathbb E h_3'(Y)=0\)。

在已有的同尺度轴向记录上，若 \(4/3\le p=p_*\le3/2\)，任意固定 \(0<c<C<\infty\) 都有

$$
 \sup_{cT\le u\le CT}
 \left|\frac{\langle (TH_z-I)e^{-uH_z}Y,h_3(Y)\rangle}{D_R}-1\right|
 \ \longrightarrow 0 .
 \tag{7}
$$

具体地，对每个可事先选小的 \(\epsilon>0\)，原电流记录支付 \(D_R\gtrsim R^{-\alpha(p)-\epsilon}\)、\(T\gtrsim R^{3-p-\epsilon}\)，\(\alpha(p)=\min\{p-1,p(3-2p)/(3-p)\}\)。轴向指数和 MMS 给全尺度 \(\chi_r\le C_\epsilon r^{3-p+\epsilon}\)。故 (6) 的误差至多为 \(R^{-(3-p)(p-1)/2+O(\epsilon)}\)。在上述闭区间，\((3-p)(p-1)/2>\alpha(p)\)。例如在 \(p=4/3\) 两边为 \(5/18\)、\(4/15\)，用第二个候选指数比较后，差的符号由递增多项式 \(p^3-3p^2+9p-9\) 决定。[同尺度电流下界与记录范围 (1)](interior-response.md)

同一记录还可把 (7) 的时间窗右端延至 \(R^{2-2\alpha(p)/(3-p)-\xi}\)，其中 \(\xi>0\) 充分小且固定。在记录的小尺度包络中取 \(p'>p\) 充分接近 \(p\)，端点可取 \(p'=3/2\)，便有 \(\eta\le C[(1+\sqrt u)/R]^{3-p'}\)。对 \(u\ge cT\)，(6) 的前因子有界，所选右端留出的幂次支付对数和记录中的 \(\epsilon\)。特别在 \(p=3/2\)，每个固定的 \(R^{2-\xi}\) 长时窗上端，只要高于 \(cT\)，都保留原阶的有符号读数。

在 (7) 的同一时间窗上，若 \(d=D_R\to0\)，扣掉全部条件均值后的 \(V\) 却满足

$$
 \sup_u|\langle e^{-uH_z}V,h_3(Y)\rangle|=o(d).
 \tag{8}
$$

为见这一点，整条 \(G\) 的轨迹独立于整条 \(Y\) 的轨迹。原 SDE 在 \(\ker Q^\mathsf T\) 的这一方向是独立 OU，正交补的漂移仅读取正交补坐标。因此 (4a) 与初始 \(h_3(Y)\) 在时差 \(u\) 配对时，两项中的 \(Z\) 和 \(h_{3,b_\delta}(Z)\) 可分别换成 \(Y\) 和 \(h_3(Y)\)。写 \(H=h_3(Y)\)，已有估计给 \(\langle e^{-uH_z}Y,H\rangle=-d_z+O(\eta\log(e/\eta))\)，另有 \(\langle e^{-uH_z}H,H\rangle=6+O(d+\eta\log^2(e/\eta))\)，因为 \(\mathbb EH^2=6-9d_z+\kappa_6(Y)\) 且 \(\kappa_6(Y)=O(d^{3/2})\)。所以 \(\langle e^{-uH_z}M(Z),H\rangle\) 的首项合成 \(d_z(b_\delta^{-4}-b_\delta^{-1})=O(d\delta^2)\)。原未经回归的 \(TH_zY\) 与 \(H\) 的时滞配对由 \((T/u)C\eta\log(e/\eta)\) 上盖。合并即得 (8)。这说明在这些时差，(7) 的 Binder 阶信号由可测的同时非线性漂移 \(M(Z)-Y\) 承担，给定当前读数后的余力仍保有 (4b) 的二点记忆。此辨别使用原电流输入的缺口幅度，尺度一致的正 Binder 下界仍待证明。

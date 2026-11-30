# 真实热流在磁化平方尺度上的权重

记三维最近邻零场无限自由态为 $\mu_\beta$，临界值加下标 $c$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。定义

$$
 d_{\beta,R}=\left(\sum_{x,y\in Q_R}G_\beta(x-y)^2\right)^{1/2}
 \asymp \sqrt{|Q_R| B_{\beta,R}},\qquad
 B_{\beta,R}=\sum_{z\in Q_R}G_\beta(z)^2.
$$

比较常数对 $\beta\le\beta_c$ 一致。下界只用 $|z|_\infty\le R$ 的位移，上界用 $B_{\beta,2R}\le C B_{\beta,R}$ 的 MMS 立方壳比较。下文的 $b_R$ 一直是用精确临界态确定的[原磁化规范](../input/problem.md)。

若 $0\le \beta_c-\beta_R\le T/d_{c,R}$，$T$ 任意固定，则可以耦合**齐次全空间**的两份磁化场，使任意有限组固定实光滑紧支撑 $f_i$ 满足

$$
 \sum_i E\big|\Psi_R^c(f_i)-\Psi_R^{\beta_R}(f_i)\big|^2\longrightarrow0. \tag{1}
$$

同一耦合还适用于逐尺度改变、逐格点受同一固定正包络上盖的权重。由分离的两枚欧氏磁化源制备的偶态，在固定放缩能窗的连续滤波和紧实时间区间上也有趋零的热响应。这些结论适用于三维原模型的全部大整数半径，所用热输入是[固定根两份真实电流的接通及其冷侧求和式 (9)](current-ergodic-intersection.md)。在 $q(R)=G_c(Re_1)=R^{-1}\ell(R)$、$\ell$ 正慢变的 Coulomb 分支，$d_{c,R}\asymp R^3q(R)$，所以整个 (1) 的温度窗均保留同一无质量磁化极限。证明先用原键的非线性倾斜控制局部加热，再处理均匀温度和边界。

## 有符号的局部键扰动

取任意 $\beta=\beta_R\le\beta_c$ 趋于 $\beta_c$，也可恒取临界值。在 $Q_R$ 内的无向最近邻键上任取实系数 $|k_{uv}|\le1$，置

$$
 X_R=\frac{1}{d_{\beta,R}}\sum_{\{u,v\}}k_{uv}
                  [\sigma_u\sigma_v-\mu_\beta(\sigma_u\sigma_v)],\qquad
 \psi_R(s)=\log\mu_\beta(e^{sX_R}).
$$

对任意有限 $T$、$1\le p<\infty$，有

$$
 \sup_{|s|\le T}|\psi_R(s)|\longrightarrow0,\qquad
 \sup_{|s|\le T}\|e^{sX_R-\psi_R(s)}-1\|_{L^p(\mu_\beta)}
       \longrightarrow0. \tag{2}
$$

似然是只在上述键上把无量纲耦合真正改为 $\beta+s k_{uv}/d_{\beta,R}$ 的无限自旋测度相对原测度的密度。固定 $R$ 时它是有限支撑、有界且严格正的密度，自由有限盒逐步耗尽给同一对象。在 (2) 的紧参数集上，格上耦合对充分大的 $R$ 全部非负。轴线和发散时，[局部偶观测协方差定理 (1)](thermal-overlap-scale.md)在上述温度、半径的联合极限给 $\mu_\beta(X_R^2)=o(1)$，一致于全部这些系数。轴线和有限时单调性给 $nq(n)\to0$，此时[两份临界有源电流的有限接通见证及冷侧推论 (9)](current-ergodic-intersection.md)给同一个求和小量。该推论用到冷侧有源电流在固定见证盒上的联合一致收敛。[Panis，式 (3.5)–(3.8)](https://arxiv.org/html/2406.15243v2#S3.SS1)

具体地，展开方差，对每个起始键按第二条键的三个方向分别求协方差绝对值之和，每项均为 $o(B_{\beta,2R})$，共 $O(R^3)$ 个起始键。因此三维的全部尺度都满足 (2) 所需的初始二阶小量。由此推出两侧任意有限强度的 (2)，还须控制受扰模型中的稀有配置。

写 $d=d_{\beta,R}$，设 $C_s=(\mu_s(\sigma_x\sigma_y))_{x,y\in Q_R}$、$h_s=\|C_s\|_{\rm HS}/d$，其中 $\mu_s=e^{sX_R-\psi_R(s)}\mu_\beta$。以 $K$ 表示零对角、两方向均取 $|k_{uv}|$ 的对称矩阵，令 $A$ 是其绝对行和的统一上界，这里可取 $6$。GKS 与 Lebowitz 给每一项和二次型方差以

$$
 |\partial_s C_s(x,y)|\le d^{-1}(C_s K C_s)_{xy},\qquad
 |h_s'|\le A h_s^2,\qquad
 0\le\psi_R''(s)\le \tfrac12 A^2 h_s^2. \tag{3}
$$

第一式把每条键的两种 Wick 配对都计入。对其取 Hilbert–Schmidt 范数，并用 $\|C_s\|_{\rm op}\le\|C_s\|_{\rm HS}$ 即得第二式。方差上盖为 $\operatorname{Tr}(K C_s K C_s)/(2d^2)$，至多为 $\|K C_s\|_{\rm HS}^2/(2d^2)$。这些不等式也可先在自由有限盒使用后耗尽。[原 Ising 四点换源与不等式](https://arxiv.org/html/1912.07973v4#S3)

若某个起点 $s_0$ 满足 $h_{s_0}=1+o(1)$、$\mu_{s_0}(X_R^2)=o(1)$，则 (3) 在 $|s-s_0|\le8\delta$ 上给 $h_s\le4$，其中 $\delta=1/[100(1+A)]$。对 $\psi_R''$ 积分，得到 $\mu_{s_0}e^{\pm 8\delta(X_R-\mu_{s_0}X_R)}\le C$。因此在 $|u|\le\delta$ 内，$e^{uX_R}\to1$ 于 $L^2(\mu_{s_0})$，且 $\mu_{s_0+u}(X_R^2)\to0$，两者都一致。前者由依概率收敛和指数尾界得到，后者对 $X_R^2e^{uX_R}$ 作同样的一致可积截断。

为使下一步保有同一长度，在 $\mu_{s_0}$ 下取两份独立自旋，置 $O=\sum_{x\in Q_R}\sigma_x^1\sigma_x^2$。则

$$
 E(O^2/d^2)=h_{s_0}^2,\qquad
 E(O^4/d^4)\le9h_{s_0}^4. \tag{4}
$$

第二式将原四点的平方上盖为三种 Wick 配对各自平方之和的三倍，再求和四端。双副本的增量似然是两个独立单份似然的积，在 $L^2$ 中趋一。由 (4) 得 $h_{s_0+u}^2-h_{s_0}^2=o(1)$，故新起点再次满足所需的两个条件。从 $s_0=0$、$h_0=1$ 开始，固定有限步覆盖每个紧实区间，沿步相乘配分比就有 $\psi_R(s)\to0$。在更大的紧区间用 $\mu_\beta e^{psX_R}=\exp(\psi_R(ps))$ 和 $X_R\to0$ 依概率，得到 (2) 的任意有限 $p$。证明对每列可变的 $k_{uv}$ 一致。相同指数尾还给 $\mu_\beta e^{zX_R}\to1$ 在每个有界复参数集上一致，因此这类有限热扰动的配分比在任何固定放缩复温窗内最终无零点。

这段证明也适用于 $Q_R$ 中任意双自旋作用，只要初始中心化方差为 $o(1)$、无向系数矩阵的绝对行和有统一上界且所用路径保持铁磁。对新增的非负耦合只需 $s\ge0$。此时在每步使用正向指数尾即可，$u\ge0$ 时负半轴的 $X_R^2e^{uX_R}$ 由起点的 $X_R^2$ 支付。

因此三维全部分支还允许相互作用的范围极慢地增大。具体取正核块平均 $m_r$、权重 $a^2$ 如式 (8)，暂时将那里的分母改为 $d_{\beta,R}$。每个先固定 $r$ 时，平方属于固定窗口的偶函数，上段的协方差求和给归一方差 $o_r(1)$。给定任意 $H_R\to\infty$ 及任一 $\beta_R\to\beta_c$ 的冷侧序列，可逐个整数 $j$ 选起始半径，使 $r\le j$ 的所有这些方差都小于 $1/j$，同时 $H_R\ge j$。由此取得 $r_R\to\infty$、$r_R\le H_R$ 的一列实际作用范围，使所有 $1\le r\le r_R$、固定有界 $t\ge0$ 的正向倾斜均满足 (2)。在 $p_*<3/2$ 的严格 SQ 记录上，$d_{c,R}\asymp R^3 h_R\asymp\chi_R$，所以同一结论有原双磁化的尺度。此处的 $r_R$ 未给增长速率。[严格记录的平方核预算](intact-thermal-bound.md)

## 齐次近临界场的耦合

先固定光滑非负包络 $b$ 和足够大的 $M$。从均匀 $\beta_R$ 出发，仅在 $Q_{MR}$ 的内键上把耦合提高到 $\beta_c$，记新测度为 $\nu$。因 $d_{\beta_R,MR}\le d_{c,MR}\le C_M d_{c,R}$，这次局部加热的 (2) 参数有界。$\Psi_R(b)^2$ 在原冷态有共同 $L^2$ 上界，由 GKS、四点 Wick 上界和临界规范可得。于是

$$
 \nu[\Psi_R(b)^2]-\mu_{\beta_R}[\Psi_R(b)^2]=o_M(1).
$$

加热后，GKS 从下给出精确临界自由盒 $Q_{MR}$ 的同一方差，从上给出无限临界值。自由盒到无限态的[六面镜像估计 (1)–(2)](free-cylinder-variance.md)使其差至多 $C_b/M$，这里常数已包括 $b_R^2\operatorname{Var}_c M_R(b)=O_b(1)$。先放大 $R$ 再令 $M\to\infty$，即得

$$
 0\le V_R^c(b)-V_R^{\beta_R}(b)\longrightarrow0,\qquad
 V_R^\gamma(b)=\mu_\gamma[\Psi_R(b)^2]. \tag{5}
$$

在任意同一有限自由盒用 FK 单调耦合抽两份键图，$\beta_R$ 的细簇组成 $\beta_c$ 的粗簇。先给细簇独立公平符号。对每个粗簇 $C$，令其孩子 $i$ 的确定性包络质量为 $m_i=b_R\sum_{x\in i}b(x/R)$、$m=\sum_i m_i$。按 $m_i/m$ 抽一个孩子，让粗簇继承该孩子符号。零质量粗簇另取公平符号。不同粗簇使用不交的孩子，所以粗簇符号也独立公平，双方边际都是所需的 Edwards–Sokal 自旋律。对包络，给定两幅图后这一个粗簇对磁化差方差的贡献恰为 $m^2-\sum_i m_i^2$。对任意 $|f|\le b$，给定选中孩子 $i_*$ 后，贡献至多

$$
 \left(\sum_{i\ne i_*}m_i\right)^2+\sum_{i\ne i_*}m_i^2 .
$$

在 $i_*$ 上平均又是 $m^2-\sum_i m_i^2$。求和粗簇、平均两幅键图得到 $E|\Psi_R^c(f)-\Psi_R^{\beta_R}(f)|^2\le V_R^c(b)-V_R^{\beta_R}(b)$，对 $f=b$ 恰取等。固定 $R$ 耗尽外盒，在探针的有限支撑上提取耦合即可保留这条界。由 (5) 得 (1)。有限阶混合矩也趋近，因各边际在固定包络下的任一固定偶矩都由临界 Wick 上界控制。

当 $q(R)=R^{-1}\ell(R)$、$\ell$ 正慢变，在 $q(R)$ 规范下两点的每个穿孔极限都径向，轴上的正则变化将其确定为 $|x|_2^{-1}$。MMS 与 Potter 给局部包络 $C_\nu |x|_\infty^{-1-\nu}$，取 $0<\nu<1/2$ 即连平方都局部可积。因此 $B_{c,R}\asymp R^3q(R)^2$，而 Coulomb 刚性识别出固定磁化的 GFF 极限。这里允许 $\sum q(n)$ 收敛，(1) 将同一 GFF 传到随 $R$ 移动的冷态。[原协方差的径向表示](positive-shell-jump.md) · [Coulomb 协方差的刚性](coulomb-scale-selection.md) · [穿孔收敛与离散梯度](nonconstant-coulomb-response.md)

对真实转移有一个偶谱读数。使 $f,g$ 的时间支撑依次落在两个分离正区间中，且最早时间大于 $2\eta>0$。在两种温度各自的原时间转移中，用 $f$ 在格时 $n$、$g$ 在格时 $m>n$ 制备

$$
 v_R=(1-P_\Omega)b_R^2\sum_{n,m,x,y}
 f(n/R,x/R)g(m/R,y/R)
 e^{-nH} Z_x e^{-(m-n)H} Z_y\Omega .
$$

先固定 $R$ 取自由空间热力学极限，亦可直接以无限自由态在反射半空间作欧氏重建。$\langle v_R,e^{-kH}v_R\rangle$ 等于四枚体磁化的欧氏矩减去两组内二点的积，最外两组源经反射及平移 $k$。固定 $t\ge0$ 取 $k=\lfloor tR\rfloor$，两温度间的差由 (1) 和混合矩结论趋零，所用格点平移也受同一包络上盖。写 $v_R=e^{-\lfloor\eta R\rfloor H}w_R$，$w_R$ 由平移后的两枚正时间源制备，其范数由同一类四矩一致控制。因此 $v_R$ 在 $RH>E$ 处的谱质量至多 $C e^{-\eta E}$。用此尾界撤去格时取整，再在有限能量区间以 $e^{-E}$ 的多项式逼近，得到对任意固定有界连续 $F$，

$$
 \langle v_R,F(RH)v_R\rangle_{\beta_R}
 -
 \langle v_R,F(RH)v_R\rangle_{c}\longrightarrow0. \tag{6}
$$

特别可取真实时间 $F(E)=e^{isE}$，指数尾给其关于 $s$ 的共同 Lipschitz 界，所以 (6) 在紧实时间区间一致。两枚自旋制备的向量属于偶扇区，式 (6) 保留了各温度自己的生成元和全部奇中间态。

## 单点 Schwinger–Dyson 源

在 $Q_R$ 内选黑子格的一组中心 $I$，各中心的全部近邻均为白点。令 $S_x=\sum_{y\sim x}\sigma_y$、$K_x=\sum_{y\sim x}k_{xy}\sigma_y$。给定 $I$ 外全部自旋，黑点独立，真实热作用分为

$$
 \sum_{x\in I}\sigma_x K_x
  =\sum_{x\in I}K_x\tanh(\beta S_x)
  +\sum_{x\in I}K_x[\sigma_x-\tanh(\beta S_x)]. \tag{7}
$$

单点条件求和给 $\langle(\sigma_x-\tanh(\beta S_x))F\rangle
 =\langle\operatorname{sech}^2(\beta S_x)\,\partial_xF\rangle$，其中 $\partial_xF=(F|_{\sigma_x=1}-F|_{\sigma_x=-1})/2$。第二项的条件均值为零，其方差恰为 $\sum_{x\in I}\mu_\beta[K_x^2\operatorname{sech}^2(\beta S_x)]\le36|I|$。当 $k_{xy}=1$ 时它也至少是 $c|I|$，因六个邻自旋全正的概率有与体积无关的有限能量下界。对任何避开该中心的观测，每个单点残差的矩精确为零。在正欧氏半空间中制备它，若反射支撑已经避开中心，反射 Hilbert 空间范数也精确为零。归一到 $d_{\beta,R}$ 后整项的普通 $L^2$ 范数至多 $C/\sqrt{B_{\beta,R}}\to0$。式 (7) 其余部分是固定邻域的偶函数，已有的偶观测定理使其中心化和在同一规范下也趋零。这区分了严格正的广延单点热得分与低能磁化平方系数。

## 增加有限范围的双自旋作用

在上述正慢变的 Coulomb 分支，写 $D=R^3q(R)$。固定非零非负光滑紧支撑 $a$，取非负对称紧支撑光滑单位质量核 $\rho$，支撑在单位球且在原点为正。令 $p_r(u)=\rho(u/r)/\sum_v\rho(v/r)$、$m_r(x)=\sum_u p_r(u)\sigma_{x+u}$。在实际自旋配分函数中加入

$$
 tU_{R,r}=\frac{t}{D}\sum_x a(x/R)^2[m_r(x)^2-E_c m_r(x)^2],\qquad t\ge0. \tag{8}
$$

展开平方后，对角为常数，其余是非负双自旋耦合，未除 $D$ 的系数绝对行和至多 $2\|a\|_\infty^2$。所有端点在一个固定倍数的盒中，只要 $r\le R$。上面的极慢对角选取已给一列隐形作用范围。若 $\Lambda_r=1+\sum_{j\le r}q(j)\to\infty$，还能指定所有满足 $r=o(R)$、$\Lambda_r/\Lambda_R\to0$ 的范围。事实上将平方展开，两个端点相距至多 $2r$，[体功率的式 (4)](volume-band-power.md)一致控制这些平移对。那里成对的 $a$ 权与此处的中心 $a^2$ 只差 $O(r/R)$，对误差以 Lebowitz 二腿平方和给归一化中心和共同的 $L^2$ 界即可。因此 $E_c U_{R,r}^2\to0$。因 $D\asymp d_{c,CR}$ 对每个固定 $C>0$ 成立，(2) 的正向版本给出 $E_c e^{tU_{R,r}}\to1$，倾斜后全自旋律与原律的全变差趋零。

另一方面，设 $T_a$ 在 $L^2(\mathbb R^3)$ 中的核是 $a(x)a(y)/|x-y|$，令 $\lambda_1=\|T_a\|_{\rm op}>0$。对每个固定 $t>1/(2\lambda_1)$，存在 $r_R\to\infty$、$r_R/R\to0$，使

$$
 E_c e^{tU_{R,r_R}}\to\infty,\qquad
 \|\mu_{t,r_R}-\mu_c\|_{\rm TV}\to1,\qquad
 \mu_{t,r_R}[\Psi_R(b)^2]\to\infty \tag{9}
$$

对一枚固定光滑正包络 $b$ 成立，其中 $\mu_{t,r}$ 是 (8) 的归一化倾斜律。先固定 $\epsilon>0$、$r=\lfloor\epsilon R\rfloor$。原磁化的 GFF 极限给 $U_{R,r}\Rightarrow U_\epsilon=\int a^2[(\rho_\epsilon*\Phi)^2-E(\rho_\epsilon*\Phi)^2]$。可先对有限多个中心使用磁化混合矩收敛，再在 $x/R$ 上作 Riemann 和，固定 $\epsilon$ 时平滑平移族在每个固定 $L^p$ 里一致 Lipschitz。该二次高斯变量的最大特征值来自核 $a(x)a(y)(\rho_\epsilon*\rho_\epsilon*|\cdot|^{-1})(x-y)$。它随 $\epsilon\downarrow0$ 在 Hilbert–Schmidt 范数趋于 $T_a$，因平滑核由 $C/|x-y|$ 一致上盖，且奇性平方在三维局部可积。故对每个充分小的固定 $\epsilon$ 都有 $E e^{tU_\epsilon}=\infty$，由一个独立标准正态坐标的平方即见。截断指数后取极限，得这些 $\epsilon$ 各自的原配分比都趋无穷。

原律下 $U_{R,r}$ 紧，而倾斜律下 $U_{R,r}\to+\infty$ 依概率，因为 $\mu_{t,r}(U_{R,r}\le A)\le e^{tA}/E_c e^{tU_{R,r}}$。负部的一阶矩至多 $1/(e t E_c e^{tU_{R,r}})$，故其倾斜均值也趋无穷。取固定 $b\ge1$ 在所有所涉支撑上。因双自旋系数逐对至多 $C/r^3$ 且倾斜态两点非负，$\mu_{t,r}(U_{R,r})\le C_\epsilon\mu_{t,r}[\Psi_R(b)^2]$，这里 $b_R$ 与 $(R^3\sqrt{q(R)})^{-1}$ 比值有正极限。最后令 $\epsilon$ 逐级缓慢趋零，要求每级的实际配分比、磁化方差均超过该级编号，并让 $U_{R,r}$ 的律逼近 $U_\epsilon$。后者在 $\epsilon\downarrow0$ 时二矩一致有界。于是原律的紧性在对角列保留，似然在原律依概率趋零，全变差趋一，得到 (9)。

式 (1) 和 (6) 适用于原最近邻模型的均匀逆温改变。式 (9) 的作用范围随 $R$ 增大，提供了在同一耦合量级上能显著改变固定磁化方差的真实双自旋扰动。要借此排除 Coulomb 分支，仍需把这样一份响应传回固定范围热作用，或给出原最近邻模型在 (1) 窗内必有磁化或偶谱变化的独立下界。

# 同一亚临界温度的四阶体积项及尺度抵消

取原三维最近邻零场 Ising 模型的无限体积自由态。温度参数为 $0\le\beta<\beta_c$。记 $G=G_\beta$、$X=\sum_x G(x)$，$L=L(\beta)\ge1$ 为 Duminil-Copin–Panis 锐长度，在 $\beta=0$ 取 $L=1$。固定单元的非负非零光滑紧支窗 $\psi$，写
\[
 M_A=\sum_x\psi(x/A)\sigma_x,\quad V_A(\beta)=\mathbb E_\beta M_A^2,\quad
 V_A^c=V_A(\beta_c),\quad v_A=V_A(\beta)/V_A^c,\quad I_j=\int_{\mathbb R^3}\psi^j.
\]
实数 $R\ge C_\psi L$，$k=2,3$。同一 $\beta$ 在两尺度下的实际四阶标准化缺口 $d_A=-\kappa_{4,\beta}(M_A)/V_A(\beta)^2$ 满足
\[
 \left|d_{kR}-k^{-3}d_R\right|\le C_{k,\psi}(L/R)^5,
 \qquad 0\le d_R\le C_\psi(L/R)^3.                                      \tag{1}
\]
这一比较对随 $R$ 改变的 $\beta$ 同样成立。完整标准化第四矩是 $3-d_A$。以下同时给出保留临界归一化的形式，并算出第一项空间修正的符号。

## 累积量的直径矩

令 $T(s)=\sum_{|x|_\infty\ge s}G(x)$。锐长度定义给出有限集 $0\in S$，其直径至多 $2\lceil L\rceil+2$，边界权重 $\varphi_\beta(S)=\sum_{u\in S,v\notin S,u\sim v}\beta G_{S,\beta}(0,u)<1/2$。对 $h=2\lceil L\rceil+4$、$j\ge1$，在 $|x|_\infty\ge jh$ 上应用 Simon–Lieb 不等式。每个外端 $v$ 距原点小于 $h$，故 $T(jh)\le \varphi_\beta(S)T((j-1)h)$。于是
\[
 T(s)\le C X e^{-c s/L},\qquad \sum_x |x|_\infty^p G(x)\le C_p X L^p\quad(p>0).
\]
此处尾部相对总磁化率 $X$。锐长度的原定义及 Simon–Lieb 迭代见 [Duminil-Copin–Panis，定义 1.1 及式 (1.11) 脚注](https://arxiv.org/html/2404.05700v2#S1.D1)。

令 $z_0=0$，$r=\max_{1\le i\le3}|z_i|_\infty$，$\rho(\mathbf z)=-U_{4,\beta}(0,z_1,z_2,z_3)$。电流切换给出对每种配对 $(ij)(lm)$ 均有 $0\le\rho\le2 G(z_i-z_j)G(z_l-z_m)$。重复标号也成立，例如 $-U_4(x,x,y,z)=2G(x-y)G(x-z)$，且 GKS 给出 $G(y-z)\ge G(x-y)G(x-z)$。在 $b\le r<2b$ 上，将原点与最远标号配对，其余两点在边长 $4b+1$ 的盒内。最远点对 $G$ 的和至多 $T(b)$，余下二点对 $G$ 的和至多 $C b^3 X$。取三种标号并对 $b=1,2,4,\dots$ 求和，加上全重合项，得对 $p\ge0$
\[
 \sum_{\mathbf z} (1+r)^p\rho(\mathbf z)\le C_p X^2 L^{3+p}.                \tag{2}
\]
特别地，体积四阶系数 $X_4(\beta)=\sum_{\mathbf z}\rho(\mathbf z)$ 绝对收敛，且 $0<X_4\le CX^2L^3$。配对界见 [Aizenman–Duminil-Copin，式 (3.11)、(3.14)](https://arxiv.org/html/1912.07973v4#S3.E14)。

## 光滑窗的体积展开

定义四阶体积密度 $Q_A=-\kappa_{4,\beta}(M_A)/A^3$。对 $h_0=0$ 写 $W(\mathbf h)=\int\prod_{i=0}^3\psi(u+h_i)\,du$。平移不变性将 $Q_A$ 写成 $\rho(\mathbf z)$ 对相应格点窗重合和的积分。把归一化格点和换成 $W(\mathbf z/A)$，每组位移的误差至多 $C_{m,\psi}A^{-m}$，对任意 $m$ 成立。这由 Poisson 求和得出，乘积的各阶导数有统一 $L^1$ 界，因为第一个窗因子及其导数固定紧支。对 $W(t\mathbf z)$ 在 $t=0$ 做 Taylor 展开，$s$ 阶导数绝对值至多 $C_{s,\psi}r^s$。由 $\rho(-\mathbf z)=\rho(\mathbf z)$，所有奇次项在求和后严格消失。结合 (2)，对任意固定 $J\ge1$ 得
\[
 \begin{split}
 Q_A&=\sum_{j=0}^{J-1} q_{2j}(\beta)A^{-2j}
       +O_{J,\psi}\big(X^2L^3(L/A)^{2J}\big),\\
 q_{2j}&=\sum_{\mathbf z}\frac{\rho(\mathbf z)}{(2j)!}
             \frac{d^{2j}}{dt^{2j}}W(t\mathbf z)\bigg|_{t=0},\qquad
 |q_{2j}|\le C_{j,\psi}X^2 L^{3+2j}.                                      \tag{3}
 \end{split}
\]
这里 $q_0=I_4 X_4$。一次分部积分给出下一项的符号和系数
\[
 q_2=-\frac12\sum_{\mathbf z}\rho(\mathbf z)\sum_{0\le i<j\le3}
              \int \psi(u)^2\big((z_i-z_j)\cdot\nabla\psi(u)\big)^2\,du\le0.  \tag{4}
\]
事实上二阶的对角项为 $\frac12\int\psi^3(z_i\cdot\nabla)^2\psi=-\frac32\int\psi^2(z_i\cdot\nabla\psi)^2$，其余是交叉项。由此 $Q_{kR}-Q_R=(1-k^{-2})(-q_2)/R^2+O_{k,\psi}(X^2L^7/R^4)$。对每个 $A$ 另有准确单侧界 $Q_A\le X_4 A^{-3}\sum_x\psi(x/A)^4$，对每组整数位移使用 Hölder 即得。

二点用相同的格点求和和对称性得到 $V_A(\beta)/A^3=X[I_2+O_\psi((L/A)^2)]$。从 $J=1$ 的 (3) 及 $X_4/X^2\le C L^3$，
\[
 d_A=\frac{I_4}{I_2^2}\frac{X_4(\beta)}{X(\beta)^2 A^3}
                +O_\psi((L/A)^5).
\]
两尺度使用同一 $X_4/X^2$，相减得到 (1)。

## 原临界归一化下的减项

写 $D_A^c(\beta)=-\kappa_{4,\beta}(M_A)/(V_A^c)^2=v_A^2 d_A$。式 (3) 给出同一热路径上可计算的减项
\[
 P_A^{(J)}(\beta)=\frac{A^3}{(V_A^c)^2}\sum_{j=0}^{J-1}q_{2j}(\beta)A^{-2j},
 \qquad |D_A^c(\beta)-P_A^{(J)}(\beta)|
      \le C_{J,\psi}v_A^2 (L/A)^{3+2J}.                                     \tag{5}
\]
在 $R,kR$ 间取带权差，无需知道 $X_4$ 即有
\[
 \left|D_{kR}^c(\beta)- k^3\left(\frac{V_R^c}{V_{kR}^c}\right)^2D_R^c(\beta)\right|
 \le C_{k,\psi}v_{kR}^2(L/R)^5 .                                            \tag{6}
\]
对通常的不带权格距漂移，$D_{kR}^c(\beta)-D_R^c(\beta)$ 与 $P_{kR}^{(J)}(\beta)-P_R^{(J)}(\beta)$ 的差为 $O_{J,k,\psi}((L/R)^{3+2J})$，因为 GKS 给 $v_A\le1$。因此若 $L(\beta)\le\epsilon R$，实际共同区间 $[0,\beta]$ 的两尺度累计缺口增量之差，由同一减项在两端的差给出，误差至多 $C_{J,k,\psi}(\epsilon^{3+2J}+R^{-3-2J})$。这里零耦合端也可以精确使用 $-\kappa_{4,0}(M_A)=2\sum_x\psi(x/A)^4$。对完整第四矩使用恒等式 $\mathbb E_\beta (M_A/\sqrt{V_A^c})^4=3v_A^2-D_A^c(\beta)$，高斯方差项 $3v_A^2$ 在两尺度分别保留。

这一减项也能用于累计尺度比较。对 $R_i=k^i R_0$ 及每一步自己的共同温度 $\beta_i$，若 $L(\beta_i)\le\epsilon_i R_i$ 且 $\sum_i\epsilon_i^{3+2J}<\infty$，则将上述各个亚临界区间的实际有符号增量换成式 (5) 的减项增量，其尾部总误差趋零。该事实对 $L(\beta)\asymp R$ 的有限尺度过渡区间无估计；仍需比较该区间到临界点的两尺度响应，以及保留下来的减项与方差项的总和。

## 固定阶连通函数与特征函数

记 $U_{2n}$ 为原模型有标号的联合累积量。对 $n\ge2$、$p\ge0$，有
\[
 \sum_{z_1,\ldots,z_{2n-1}} (1+r)^p|U_{2n}(0,z_1,\ldots,z_{2n-1})|
 \le C_{n,p} X^n L^{3(n-1)+p},\qquad r=\max_i |z_i|_\infty .               \tag{7}
\]
证明需要对每种空间二分均提取一条长边。对任意不交的标号组 $I,J$，记 $S_I=\mathbb E\prod_{i\in I}\sigma_{z_i}$。总标号数为偶数时，切换引理给出
\[
 0\le S_{I\cup J}-S_I S_J\le\sum_{a\in I,b\in J}G(z_a-z_b)
                                   S_{(I\cup J)\setminus\{a,b\}} .            \tag{8}
\]
在总源与空源的双电流上，左边对应至少一个连通分量含奇数个 $J$ 标记。每个分量含偶数个总标记，故该分量含一对跨组的连通标记。取并集上界后，对指定标记对切换一次得到右边。两组均为奇数时，独立乘积为零，必有这样的分量。重合位置按标号计奇偶，共点的两标记使对应的切换成为恒等式。切换兼容事件见[式 (3.7)](https://arxiv.org/html/1912.07973v4#S3.E7)。

对任一非平凡二分 $I|J$，构造两边取独立原场副本的联合律。其全组连通函数严格为零。在原律与该独立律的矩–累积量分划公式中逐项相减。每个块矩的差用 (8)，其余因子及剩余标号用 Wick 配对上界。奇数块在两种律下都为零。由此 $|U_{2n}|$ 至多为 $C_n$ 乘所有含跨组边的完美匹配的 $\prod_{ij}G(z_i-z_j)$ 之和。对 $r>0$，以距离小于 $r/(2n)$ 的标号对连边。原点所在分量不含最远点，因为简单路径至多有 $2n-1$ 条边。用这个分量及其补集二分，任一跨组边长度至少 $r/(2n)$。在 $b\le r<2b$ 的壳上，指定匹配及长边，含原点的配对已固定一端，其他 $n-1$ 对各在半径 $2b$ 的盒内选择一端。对所有另一端求和，长边受 $T(b/(2n))$ 控制，其余额为 $X$。壳的质量至多 $C_n b^{3(n-1)}X^n e^{-c_n b/L}$。再取 dyadic 和即证 (7)。同时可在有限自由盒证明 (8) 再逐点取极限。

将 (7) 代入 (3) 的 Taylor 证明，得到各固定阶对应的有符号体积展开。特别地，对自身方差归一化的同一非零实光滑源 $g$，写 $c_{2n,A}=\kappa_{2n,\beta}(M_A(g))/V_A(\beta;g)^n$。则
\[
 |c_{2n,A}|\le C_{n,g}(L/A)^{3(n-1)},\qquad
 |c_{2n,kR}-k^{-3(n-1)}c_{2n,R}|\le C_{n,k,g}(L/R)^{3(n-1)+2}.           \tag{9}
\]
首项是 $(\int g^{2n})(\int g^2)^{-n}A^{-3(n-1)}X^{-n}\sum_{\mathbf z}U_{2n}(0,\mathbf z)$。有符号 $g$ 的自身方差同样为 $A^3X[\int g^2+O_g((L/A)^2)]$。

令 $\phi_A(t)=\mathbb E_\beta\exp(itM_A(\psi)/\sqrt{V_A(\beta)})$。在任意固定 $|t|\le T$ 上，若 $R\ge C_{T,\psi}L$，则
\[
 \big|\phi_{kR}(t)-\phi_R(t/k^{3/2})^{k^3}\big|\le C_{T,k,\psi}(L/R)^5.    \tag{10}
\]
这里的幂对应 $k^3$ 个独立的实际 $R$ 窗副本。证明中只用六阶控制无限余项。归一化非负源的 Lee–Yang 乘积以 $b_i$ 表示正逆零点平方，并允许极限中留下高斯因子。因 $\sum b_i^2=-\kappa_4/12$、$\sum b_i^3=\kappa_6/240$，(7) 给 $\max b_i\le C(L/R)^{3/2}$，$\sum b_i^3\le C(L/R)^6$。故在上述区间 $t^2\max b_i\le1/2$，逐个对 $\log(1-b_i t^2)$ 展开，得到 $\log\phi_A(t)=-t^2/2-d_A t^4/24+O_{T,\psi}((L/A)^6)$。再用 (1) 即得 (10)。有限格点源在自由盒穷尽下矩和特征函数收敛，可直接传递相应系数不等式或乘积极限。参见[原窗的 Lee–Yang 系数与极限](stationary-fourth.md)。

该特征函数估计也适用于原临界归一化下的任意有限个有符号平滑探针。令 $g$ 是其任一实线性组合，系数在固定紧集内，取同一非负光滑包络 $h\ge |g|$。以 $Y_A(g)=M_A(g)/\sqrt{V_A^c}$、$w_A(g)=\mathbb E_\beta Y_A(g)^2$、$\Phi_A(g)=\mathbb E_\beta e^{iY_A(g)}$ 表示原归一化探针，并令 $a=(V_R^c/V_{kR}^c)^{1/2}\le1$。对充分小的 $L/R$ 有
\[
 \left|\log\Phi_{kR}(g)-k^3\log\Phi_R(ag)
       +\tfrac12\big[w_{kR}(g)-k^3 a^2 w_R(g)\big]\right|
                      \le C_{k,h,g}(L/R)^5 .                                 \tag{11}
\]
常数可在上述系数紧集上一致选取。证明中对非负源 $h+s g$，$-1\le s\le1$，使用同一个 $\sqrt{V_A^c}$。由 $V_A^c\ge V_A(\beta;\psi)\ge c_\psi A^3X$，以上四、六阶上界统一适用。对 $m\ge3$，Lee–Yang 给 $|\kappa_{2m}(Y_A(h+s g))|/(2m)!\le C(L/A)^6[C(L/A)^{3/2}]^{m-3}$。它来自 $\sum b_i^m\le (\max b_i)^{m-3}\sum b_i^3$。左边绝对值内的累积量是 $s$ 的次数至多 $2m$ 的多项式，最高次系数正是 $\kappa_{2m}(Y_A(g))$。由 Chebyshev 首项系数界，去掉 $h$ 至多再付 $2^{2m-1}$。当 $L/A$ 充分小时，所有 $m\ge3$ 的对数特征函数项绝对和为 $O((L/A)^6)$，且所用实对数沿参数从零延拓。的确累积量级数在包含参数 $1$ 的圆盘内绝对收敛，其指数由原点邻域的矩恒等式及解析延拓等于特征函数。保留方差及四阶项后，(3) 对 $g$ 的四阶有符号窗给出 $\kappa_4(Y_{kR}(g))-k^3a^4\kappa_4(Y_R(g))=O((L/R)^5)$，即证 (11)。

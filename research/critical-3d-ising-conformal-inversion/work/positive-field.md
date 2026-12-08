# 正外场下反演比较的二点形式

固定同一条方差归一子列，写 $X_a(f)=b(a)\sum_x f(ax)\sigma_x$。下文只要求该子列的联合矩收敛、固定源的一致指数矩，以及极限协方差 $Q(dx,dy)=A|x-y|^{-2\Delta}dxdy$，其中 $A>0$、$0<\Delta<3/2$。一致指数矩可取任意固定强度：对非负源由 GHS 积分得 $\mathbb E e^{sX_a(f)}\le e^{s^2Q_a(f,f)/2}$，对有限个有符号源可由零场自旋关联非负、绝对值包络和 Hölder 得到。这里 $Q_a(f,g)=\mathbb E X_a(f)X_a(g)$。全场相似对称性在从反演升级到完整共形时按入口所引原稿使用。此推导不预设固定纯幂振幅。

## 有限格距的正外场

取 $f\ge0$ 光滑紧支，$h_x=b(a)f(ax)$。令 $\langle\cdot\rangle_{th}$ 为把**同一个**零场格点测度乘以 $e^{t X_a(f)}/\mathbb E e^{t X_a(f)}$ 所得的测度，$t\ge0$。记 $G_0(x,y)=\langle\sigma_x\sigma_y\rangle_0$、$m_x(t)=\langle\sigma_x\rangle_{th}$、$T_t(x,y)=\operatorname{Cov}_{th}(\sigma_x,\sigma_y)$。取有限自由边界盒后向无限自由态取极限即可应用下列不等式，固定格距下外场只有有限支撑。设 $L_t=G_0-T_t$，则
\[
 0\le L_t(x,y)\le \min\{G_0(x,y),\,m_x(t)m_y(t)\},\qquad
 0\le m_x(t)\le t\sum_z G_0(x,z)h_z.                              \tag{1}
\]
逐项理由如下。FKG 给 $T_t\ge0$。GHS 给 $\partial_tT_t=\sum_z h_z\langle\sigma_x;\sigma_y;\sigma_z\rangle_{th}\le0$；积分 $m'_x=\sum_z h_zT_t(x,z)$ 即得第二个界。GKS 第二不等式给 $\partial_t\langle\sigma_x\sigma_y\rangle_{th}\ge0$，从而 $G_0-T_t\le m_xm_y$。这些论证包含 $x=y$，该处 $L_t(x,x)=m_x(t)^2$。参见 [Lebowitz, GHS and other inequalities, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) 及 [Camia–Garban–Newman, 定理 3.6](https://arxiv.org/abs/1205.6610) 的非均匀非负外场版本。

定义可以直接用正外场二点函数计算的量
\[
 D_a(f)=\int_0^1(1-t)\sum_{x,y}h_xh_y L_t(x,y)\,dt.
\]
对 $W_a(t)=\log\mathbb E e^{tX_a(f)}$ 积分两次，利用 $W_a(0)=W'_a(0)=0$，得到
\[
 W_a(1)=\tfrac12 Q_a(f,f)-D_a(f),\qquad
 0\le D_a(f)\le \tfrac1{12}Q_a(f,f)^2.                              \tag{2}
\]
后一个估计用 $L_t(x,y)\le t^2(G_0h)_x(G_0h)_y$ 和 $\int_0^1(1-t)t^2dt=1/12$。特别地，两点项的反演协变一旦接入，剩余比较从四次外场阶起步。仅有式 (2) 的分别上界尚未比较这两个四次及更高阶的贡献。

## 连续核与近对角误差

固定 $t$，把 $L_t$ 乘上 $b(a)^2$ 并放在点 $(ax,ay)$ 上，得到正测度 $\mathcal L_{a,t}$。记 $u_f(x)=A\int |x-z|^{-2\Delta}f(z)dz$。有沿原子列的模糊收敛及测度序界
\[
 \mathcal L_{a,t}\longrightarrow l_{t,f}(x,y)dxdy,\qquad
 0\le l_{t,f}(x,y)\le
 \min\bigl\{A|x-y|^{-2\Delta},\,t^2u_f(x)u_f(y)\bigr\}
 \quad\text{a.e.}                                                     \tag{3}
\]
证明时无需逐点格距控制。对任意紧支光滑乘积测试 $g(x)k(y)$，积分等于 $Q_a(g,k)-\operatorname{Cov}_{th}(X_a(g),X_a(k))$。联合收敛与一致指数矩使倾斜协方差也收敛：对指数乘以至多二次的场观测量先截尾，再以稍高指数矩一致去尾；分母趋于严格正数。另一方面，正单点测度 $b(a)\sum_x(G_0h)_x\delta_{ax}$ 对 $g$ 的配对为 $Q_a(g,f)$，故模糊收敛到 $u_f dx$。式 (1) 用其乘积测度的 $t^2$ 倍控制 $\mathcal L_{a,t}$。利用局部质量有界及乘积测试在紧集上的稠密性，即得全序列沿选定子列的唯一极限及此乘积上界。由 $\mathcal L_{a,t}\le b(a)^2\sum G_0(x,y)\delta_{(ax,ay)}$ 又得 Riesz 上界。

$u_f$ 在紧集有界，因为 $2\Delta<3$。因此正外场**截断**二点具有和零场相同的 Riesz 奇性，差核局部有界。具体到 (2)，对任意固定紧支 $f$，从双积分中删去 $|x-y|\le\delta$ 的损失至多 $C(f,Q)\delta^3$（先取 $a\to0$，再令 $\delta\downarrow0$）。由 (3) 对乘积测度上的闭管取上极限，并积分 $t^2(1-t)$，可取 $C(f,Q)=|B_1|\|f u_f\|_\infty\int f u_f/12$。整段 $0\le t\le t_0$ 的误差至多 $t_0^3Q_a(f,f)^2/3$。这些界同时适用于避开反演极点的变换源。

## 单向比较判据

置 $I x=x/|x|^2$，$Kf(x)=|x|^{-2(3-\Delta)}f(Ix)$。先取 $f\in C_c^\infty(\mathbb R^3\setminus\{0\})$、$f\ge0$，此时 $K^2 f=f$ 且 Riesz 距离公式和 Jacobian 给 $Q(Kf,Kf)=Q(f,f)$。从原模型推出
\[
 \limsup_{a\to0}\,[D_a(f)-D_a(Kf)]\le0\quad\text{对每个上述 }f            \tag{4}
\]
即足够。对 $Kf$ 也应用 (4)，两向合并为等式，由 (2) 得极限场在所有这些正源上的 Laplace 泛函相同。对任意非负测试 $f_1,\ldots,f_n$，在开正正交域取 $f=\sum_i s_i f_i$ 即得到向量的联合 Laplace 泛函；指数矩使其唯一确定该向量的分布。一般有符号紧支光滑测试可写成两个同域非负光滑测试的差（用支撑平台窗），故识别全部混合律。极点处若需要扩张测试域，可用近极点光滑截去与 $Q$ 均方连续性；$K$ 作为 Riesz 等距给出右端的同一极限。在 $\mathbb R^3$ 紧化及其它 Möbius 变换上的相容性沿入口的相似协变和球面原稿传递。

(1)–(3) 来自原态的铁磁不等式，给 (4) 留下有界的离对角二点差核，允许外场区域与格距分别取极限。尚缺在反演成对的两组非负外场下对该差核作有符号比较。零场 Riesz 性质与局部有界余项各自都没有给出 (4) 的方向。

## 一族可直接估计的有限源

写 $k=3-\Delta$。对 $r>0,p\in\mathbb R^3$ 取
\[
 B_{r,p}(x)=\left(\frac r{r^2+|x-p|^2}\right)^k
           =r^{-k}B_{1,0}((x-p)/r).
\]
测试函数上的相似变换使用的因子正是 $r^{-k}$，故在**全场相似协变**的附加假设下，每个 $X(B_{r,p})$ 有同一边际律。代入 $K$ 可得
\[
 K B_{r,p}= B_{r/d,p/d},\qquad d=r^2+|p|^2.
\]
这些正源具有有限 Riesz 范数。例如 $B_{r,p}$ 有界且可积，远离对角的核有界，近对角的核可积。取单调紧支光滑截断并在极点附近截去，由 Riesz 支配收敛得到 $L^2$ 场观测极限；对 Kelvin 像截断由 $Q$ 等距同样收敛。非负源的 GHS 指数界和 Hölder 保证任意固定有限线性组合的指数可在上述截断中一致去尾。于是相似协变、正外场不等式和 $W(f)=\log\mathbb E e^{X(f)}$ 都延拓到这些源。

对非负 $f,g$，在参数矩形 $sf+tg$、$0\le s,t\le1$ 上积分混合二阶导数，给出
\[
 0\le W(f+g)-W(f)-W(g)
 =\int_0^1\!\int_0^1\operatorname{Cov}_{sf+tg}(X(f),X(g))\,ds\,dt
 \le Q(f,g).
\]
这里可先在格点对紧支源积分，用 FKG、GHS 夹住每个被积量，再取格距和截断极限。归纳应用此式，$f=\sum_{i=1}^n c_iB_i$、$c_i\ge0$、$B_i=B_{r_i,p_i}$ 时，$W(f)-\sum_i W(c_iB_i)$ 与对应的 Kelvin 差均在同一个区间 $[0,\sum_{i<j}c_ic_j Q(B_i,B_j)]$ 内。因各个边际已经相等，
\[
 |W(f)-W(Kf)|\le\sum_{i<j}c_i c_j Q(B_i,B_j).                       \tag{5}
\]
若所有 $r_i^2+|p_i|^2$ 恰好相同，$K$ 对这些源同时就是同一次相似变换，此时联合律精确协变。一般情形下右端度量不同源间仍未支付的相互作用。

进一步可显式控制窄源的交叉项。令 $M=\int (1+|z|^2)^{-k}dz$。Riesz 势为
\[
 u_{B_{r,p}}(x)=AM\left(\frac r{r^2+|x-p|^2}\right)^\Delta .
\]
在 $r=1,p=0$ 时可由球面常数源的势为常数得到：球面体积因子为 $\omega^3$，弦长因子为 $\sqrt{\omega(x)\omega(y)}$，$\omega(x)=2/(1+|x|^2)$，故回到 Euclidean 图卡即正比于 $(1+|x|^2)^{-\Delta}$。在 $x=0$ 处对积分作反演换元，所得常数为 $AM$。平移与缩放给出一般公式。也有 $\int B_{r,p}=M r^\Delta$，而 $Q(B_{r,p},B_{r,p})$ 与 $r,p$ 无关。

设 $d_{ij}=|p_i-p_j|>0$ 且 $r_i,r_j\le d_{ij}/4$。在 $|x-p_j|\ge d_{ij}/2$ 上用势的显式式子和 $B_i$ 的总质量；在 $|x-p_j|<d_{ij}/2$ 上用 $B_i\le C r_i^k d_{ij}^{-2k}$ 和 $u_{B_j}\le AM r_j^\Delta |x-p_j|^{-2\Delta}$。第二块积分至多 $C r_i^k r_j^\Delta d_{ij}^{-3}$，因 $k-\Delta>0$，合并给
\[
 Q(B_i,B_j)\le C_{A,\Delta}(r_i r_j/d_{ij}^2)^\Delta.
\]
故对固定有限个互异中心和趋零半径，(5) 给出趋零的反演误差，观测的方差保持固定正值。在相同条件下，上述矩形积分还给出正联合 Laplace 泛函趋于各固定边际之积；紧性、指数矩一致可积和正正交域的唯一性，给出独立乘积律及同一极限下的全部混合矩。对彼此重叠、方差为一的宏观源，(5) 中的交叉协方差仍可为常数量级，尚须在 (4) 中比较真实的倾斜响应。

当若干源高度重叠并趋向同一个源，另有二次误差界。设 $C=\sum_i c_i>0$、$\lambda_i=c_i/C$，任选同族参照源 $B_0$。在从 $CB_0$ 到 $CB_i$ 的非负外场线段上，方向 $v=C(B_i-B_0)$ 可以变号，然而 $0\le W''(v,v)\le Q(|v|,|v|)$：下界是方差，上界由倾斜二点核逐项属于 $[0,G_0]$ 得到。沿线段积分，$W(CB_i)$ 在 $CB_0$ 处的一阶 Taylor 余项落在 $[0,Q(|v|,|v|)/2]$。对各点取加权平均，再减去平均源的 Taylor 余项，线性项抵消。于是凸性差
\[
 0\le \sum_i\lambda_iW(CB_i)-W(f)\le
 H:=\tfrac{C^2}{2}\sum_i\lambda_i Q(|B_i-B_0|,|B_i-B_0|).
\]
对 $Kf$ 作同样计算，以 $KB_0$ 为参照。正权变换与绝对值可交换，$Q$ 等距，所以上界仍为 $H$；各单源项也逐一相同。故 $|W(f)-W(Kf)|\le H$。与 (5) 可取较小者。更具体地，令 $d_i$ 为上半空间度量 $(|dp|^2+dr^2)/r^2$ 下 $(p_i,r_i)$ 到 $(p_0,r_0)$ 的距离。对固定 $x$ 直接求导得 $r^2|\nabla_{p,r}\log B_{r,p}(x)|^2=k^2$，因此 $|B_i-B_0|\le(e^{k d_i}-1) B_0$。保持 $C$ 有界而最大 $d_i$ 趋零时，$H=O(\sum_i\lambda_i d_i^2)$。尺度相近、参数分离度固定且交叉协方差显著的一般源族仍留下有限反演差。

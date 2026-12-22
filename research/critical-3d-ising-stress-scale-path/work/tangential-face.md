# 原临界态中的切向整面读数与行平移动量

在周期横截面 $\Pi$ 的无限柱中，以第三轴为法向、$e=e_1$ 为切向。下、上相邻格面自旋记作 $A,B$。把上半柱沿 $e$ 平移一格是坐标置换；只有跨面键改变。以下直接使用原 Ising 传递态。原端点中心差和一族局部面项可在同一组行平移模上同时计算，因而可以定位二者的带符号差额。先在整张切向面比较平移模，再把移面公式局部化到有棱的面片。

## 正端点和原模型的局部奇部

在面自旋空间取 $Z_x$ 为自旋乘法，$X_x$ 为单点翻转；用 $Z_x$ 的构形基。原对称传递矩阵为 $K=G V G$，其中 $G$ 是每个面内键取一半对数权重的对角矩阵，$V(A,B)=\exp(\beta_c\sum_x A_xB_x)$。相差正标量有
$$
 V\propto\exp(h\sum_x X_x),\qquad e^{-2h}=\tanh\beta_c .
$$
$S$ 取一格横移，约定在下文占据坐标上 $S|x\rangle=|x+e\rangle$。$S$ 与 $G,V$ 均交换。选择上半平移的符号使两个端点的跨面矩阵为 $KS,KS^{-1}$。与未动原核比较，两条取样律是上半柱的真实重标记，归一化不变。Perron 态也横移不变。若两半的磁读数各为 $F_-,F_+$，将二者准备到跨面两端的原壁向量记作 $l,r$，按 Perron 根 $\lambda$ 归一。定义
$$
 \psi=V^{1/2}G l/\sqrt\lambda,\qquad \phi=V^{1/2}G r/\sqrt\lambda.
$$
则真实端点的每步中心差，在 Ward 的 $R$ 放大前是
$\langle\psi,(S-S^{-1})\phi/2\rangle$。源穿过平面时按格点属于哪一半拆分每一条线性磁腿，再展开有限积。切向移动不改变这些半空间掩码。

取有界微观模板的原整面和
$$
 W(A,B)=\frac12\sum_{x\in\Pi}(A_x B_{x+e}-A_{x+e}B_x).
$$
这是两种平移端点对数密度之差除以 $2\beta_c$ 的一个取向；其符号以下由 $S$ 的约定固定。面反射使其真空均值为零。实际插入是将 $K(A,B)$ 乘 $W(A,B)$。移到同一组 $\psi,\phi$ 后，中间算符为
$$
 L=\tfrac12\sum_x V^{-1/2}(Z_xVZ_{x+e}-Z_{x+e}VZ_x)V^{-1/2}.
$$
在 $X$ 本征基以 $|0\rangle=|+\rangle_X,|1\rangle=|-\rangle_X$，$b^\dagger=|1\rangle\langle0|, b=(b^\dagger)^*$。有 $Z=b^\dagger+b,\ iY=b^\dagger-b$。由 $e^{-hX/2} Z e^{hX/2}=\cosh(h)Z+i\sinh(h)Y$ 逐项得
$$
 L=2\cosh(h)\sinh(h)\sum_x(b^\dagger_x b_{x+e}-b^\dagger_{x+e}b_x).
 \tag{1}
$$
因此一个确定的原模型候选为 $-W/[4\cosh(h)\sinh(h)]$。这个校准将在一个明确的谱子空间精确实现端点平移。

## 行占据模中的精确比较

$S,L$ 都保持每一条平行于 $e$ 的行的总占据数。固定一行长度 $D$、粒子数 $n$，把 $0\le j_1<\cdots<j_n<D$ 的硬核位置基等距对应至 $e_{j_1}\wedge\cdots\wedge e_{j_n}$。取单粒子位移 $U e_j=e_{j+1}$，回绕时 $Ue_{D-1}=(-1)^{n-1}e_0$（真空行直接取恒等）。越过周期边界的费米换序号被此扭转抵消，所以行自旋的整体平移恰为 $\wedge^n U$；行内 $\sum_x b^\dagger_{x+e}b_x$ 恰为 $d\Gamma(U)$，即对每个占据坐标分别作用一次 $U$ 后求和。跳到已占位置的项为零。此步仅改写面读数，不更改临界模型的传递矩阵。

以 $e^{ik}$ 记 $U$ 的本征值，$e^{ikD}=(-1)^{n-1}$。在各行的有限维外积 Fourier 基中，记 $\mathbf k$ 为所有行的占据动量，$p=\operatorname{Arg}\prod_{k\in\mathbf k} e^{ik}$。于是两个中间算符的符号分别为
$$
 (S-S^{-1})/2\ :\ i\sin p,\qquad
 -L/[4\cosh(h)\sinh(h)]\ :\ i\sum_{k\in\mathbf k}\sin k .
 \tag{2}
$$
真空读数为零也可由交换两个面的反射验证。所有成对的 $k,-k$ 可逐对消去，不要求它们来自同一行。只剩至多一个动量时，(2) 在**每个基向量**上完全相等，粒子总数可以任意大。相反，低总动量自身并不保证相等。例如取行长为三的倍数，在三个不同的单粒子行各取 $k=2\pi/3$，总平移本征值是一，而三个速度之和为 $3\sqrt3/2$。这个例子只区分算符，不断言原磁态在其上有特定权重。

任意原磁态的未付部分是同一原律的精确矩阵元
$$
 iR\sum_{\mathbf k}\overline{\psi(\mathbf k)}\,\phi(\mathbf k)
       \left(\sin p-\sum_{k\in\mathbf k}\sin k\right).
 \tag{3}
$$
多行占据数等基标签隐含于此和。这里没有插值缺陷面的 Gibbs 权重。$\overline\psi\phi$ 可为复数且各扇区可以抵消；(3) 不是各种占据数的正概率平均。

## 仍在原态的较长面模板

若 $h_d(k)=\sum_{j=1}^d a_j\sin(jk)$，实系数，则中间算符
$$
 A_d=\sum_{\mathrm{行}}\sum_{j=1}^d\tfrac{a_j}{2}\,
          d\Gamma(U^j-U^{-j})
$$
有符号 $i\sum_{k\in\mathbf k} h_d(k)$。对 $1\le j<D/2$，$d\Gamma(U^j)$ 的一个跳跃项对应自旋基下的
$b^\dagger_{x+je}(\prod_{s=1}^{j-1}X_{x+se}) b_x$；中间每个占据点贡献一次换序负号，越过周期边的扭转仍如上抵消。任一此类算符项 $A_J$ 只作用在行段 $J$。它在两侧**原 Ising 自旋**上的乘法读数就是
$$
 w_J(A,B)=\frac{(V_J^{1/2} A_J V_J^{1/2})(A|_J,B|_J)}
                         {V_J(A|_J,B|_J)} ,
 \qquad V_J=\bigotimes_{x\in J} V_x .
 \tag{4}
$$
分母严格正，$K(A,B)w_J(A,B)$ 给出所需中间插入。行段外的 $V$ 因子逐个相消。实反对称的 $A_d$ 给实反对称的总读数，真空均值零。有限长度时逐项有 $C_\beta^{|J|}\|A_J\|$ 的 sup 范数界。此式没有提供 $R$ 倍的连续插入紧性。

例如固定 $0<\kappa<\pi/2$，令
$$
 h_d(k)=\sum_{j=0}^{s}
 \frac{\binom{2j}j}{4^j(2j+1)}\sin^{2j+1} k,\qquad d=2s+1 .
$$
这是 $\arcsin(\sin k)$ 的截断，仅含奇正弦谐波。在 $|k|\le\kappa$ 上误差 $|h_d(k)-k|\le C_\kappa e^{-c_\kappa d}$。固定 $M$。先消去所有相反动量对及零模；在所余动量均属于 $[-\kappa,\kappa]$、数目不超过 $R^M$、其实数和处于 $(-\pi,\pi)$ 的子空间，$\sum h_d(k)$ 与主值 $p$ 的差至多 $C R^M e^{-c_\kappa d}$。选 $d=C_{M,\kappa}\log(2+R)$ 使 Ward 放大后的误差仍趋零，且每项物理直径为 $O(\log R/R)$。这些谱条件用于描述模板已经控制的部分，并非对原磁态的假设。

在原光滑磁壁态上，还可直接支付把 $\sin p$ 换为 $p$ 的误差。$|p-\sin p|\le C|e^{ip}-1|^3$ 对主值 $p\in[-\pi,\pi]$ 成立。平移等变性把 $(S-I)^3\phi$ 移到准备该态的磁测试上。乘积差分法则及固定磁矩界给 $\|(S-I)^3\phi\|\le C R^{-3}$：各项共含三次切向测试差分，每次可提 $R^{-1}$；壁态范数用反射内积再以普通磁 $L^2$ 上界。阶梯式的半空间掩码沿 $e$ 不变。在无穷自由态适用的原磁矩界下，或在同步取得这些界的有限柱序列上，Ward 比较所付为 $O(R^{-2})$。对每个固定 $R$，临界唯一性允许横截面先取足够大以逼近任何给定有限族紧支磁测试（及上述差分）的原矩；该结论未对任意给定形状的同期横截面预设原磁矩上界。

因此在这族原态模板上，返回问题缩成式 (3) 把 $\sum\sin k$ 换为 $\sum h_d(k)$ 后、投影到上述已控制扇区的补空间的带符号磁矩阵元。未成对的大单粒子动量、过多未配对模及总动量跨 $2\pi$ 分支均可能在这里贡献。实际临界传递矩阵可混合行占据数；总平移的低动量估计无法单独排除这些贡献。有限柱上的式 (1)–(4) 是精确的。整面候选的横向热力学极限、开面归属、全部张量分量和任意测试的紧性仍须另证。

## 原律切面移一步只留下四次项

还有一种不经过谱投影的检验。记另一个横轴为 $v=e_2$，$E_w=\sum_x Z_xZ_{x+w}$，$G^2=\exp[\beta_c(E_e+E_v)]$。设 $c_h=\cosh h,s_h=\sinh h$。上面的中间流为 $L=c_hs_h J$，
$$
 J=\sum_x iY_x(Z_{x+e}-Z_{x-e}).
$$
$J$ 保持总 $X$ 占据数，故 $[J,V]=0$。另有 $[J,E_e]=0$，因为每个 $x$ 对易后出现 $(Z_{x+e}-Z_{x-e})(Z_{x+e}+Z_{x-e})=0$。唯一的行间源为
$$
 [J,E_v]=-2\sum_x X_x (Z_{x+e}-Z_{x-e})(Z_{x+v}+Z_{x-v}).
$$
特别地，在保持法向及 $e$ 向耦合、关闭 $v$ 向耦合的比较模型中，这个整面候选严格守恒。对实际各向同性原态可以把移面差完整写回普通自旋。

记 $A,z,B$ 为相邻三个切片；$W_-=W(A,z)$，$W_+=W(z,B)$，$K_W$ 为 $K$ 逐元素乘 $W$ 的矩阵。将同一原插入在相邻两切面相减，
$$
 K_WK-KK_W=G V[L,G^2]V G .
$$
在 $Z$ 构形基中，$J$ 只读翻转一个自旋后的构形 $z^x$，其矩阵元为 $J_{z,z^x}=z_x d_x$，其中 $d_x=z_{x+e}-z_{x-e}$。给 $d_x\ne0$，$e$ 向两邻居之和为零，所以 $G^2(z^x)/G^2(z)=\exp(-2\beta_c z_x s_x)$，$s_x=z_{x+v}+z_{x-v}$。最后一个垂直因子给 $V(z^x,B)/V(z,B)=\exp(-2\beta_c z_x B_x)$。因此在原 $z$ 的条件权重 $K(A,z)K(z,B)$ 下，上式右端等于对局部函数
$$
 c_hs_h\sum_x z_x d_x\,[e^{-2\beta_c z_x s_x}-1]e^{-2\beta_c z_x B_x}
$$
求条件均值。将其在格点自旋上精确展开，置 $C=\cosh(2\beta_c),\ D_\beta=\sinh(2\beta_c)$，$p_x=z_{x+v}z_{x-v}$。中括号乘 $z_x$ 为 $D_\beta^2 z_x(1+p_x)-C D_\beta s_x$。在整个周期面上 $\sum_x d_xz_x=\sum_x d_xs_x=0$，后者可由平移重标求和或由反对称、对称的可交换位移算符验证。其余二次项为 $2c_hs_h D_\beta^3 W_+=D_\beta^2 W_+$，其中 $2c_hs_h=1/D_\beta$。故纯四次面场
$$
 Q(z,B)=c_hs_h\sum_x d_x
 \big[C D_\beta^2 z_xp_x-D_\beta^3 B_xp_x
               +D_\beta^2 C z_x B_xs_x\big]
$$
满足
$$
 E_\mu[W_- - C^2 W_+\mid A,B]=E_\mu[Q(z,B)\mid A,B].
$$
法向反射交换 $A,B$ 并反转 $W$ 的符号。将反射式与上式相加得
$$
 (1+C^2)E_\mu[W_--W_+\mid A,B]
       = E_\mu[Q(z,B)+Q(z,A)\mid A,B].                         \tag{5}
$$
(5) 成立于有限格的原模型。任一不读中层 $z$ 的磁积，含依赖 $A,B$ 的磁积，可与两侧同乘后取原期望，因为给定 $A,B$ 后中层与其余格点条件独立。沿无源法向间隔逐层求和，右侧给这个候选从一个切面移到另一个切面的全部带符号变化，乘 Ward 倍率和必要的校准因子即可对照分离磁源。四次指普通自旋多项式次数，未假设它的连通部分或任何收缩已小。一般有边面片另有切向求和的棱项。即使某个候选在极限中可移面，仍须用一次非零接触校准它与真实平移发生元的矩阵元。

式 (5) 的二点收缩也可以逐项结清。用同一有限柱的原零场律作四次累积量 Wick 排序，把 $Q$ 的三个普通四次乘积换为相应的四次 Wick 积，记为 $Q^\circ$；对 $s_x,d_x$ 按槽线性展开。每个其余槽都在通过 $x$ 的 $e$-反射平面上，所以 $d_x$ 与任一其余槽的协方差、以及四槽的纯局部常数均为零。$d_xz_xp_x$ 的收缩由 $\sum d_xz_x=\sum d_xs_x=0$ 全部消失。$d_x B_x p_x$ 只留下 $G(2v)\sum d_x B_x$，$d_x z_xB_xs_x$ 只留下 $2G(v)\sum d_x B_x$。这里 $G$ 是此柱中实际的两点函数。用 $\sum d_xB_x=-2W_+$ 及 $\sum d_x A_x=2W_-$ 得
$$
 Q(z,B)=Q^\circ(z,B)+\gamma W_+,\qquad
 Q(z,A)=Q^\circ(z,A)-\gamma W_-,\qquad
 \gamma=D_\beta^2 G(2v)-2D_\beta C G(v).
$$
于是原磁态中的移面差精确为
$$
 (1+C^2+\gamma)E_\mu[W_--W_+\mid A,B]
 =E_\mu[Q^\circ(z,B)+Q^\circ(z,A)\mid A,B].                     \tag{6}
$$
由原铁磁 GKS 不等式，$G(2v)=\langle(z_xz_{x+v})(z_xz_{x-v})\rangle\ge G(v)^2$，所以 $1+C^2+\gamma\ge1+(C-D_\beta G(v))^2>0$。因此 (6) 把此项失败检验完整交到无纯局部收缩的四次 Wick 响应；它包括外磁腿与多个局部槽同时相连的贡献。

## 局部面片的棱项

切面移动也可以对任一实的切向键权 $h_x$ 逐格计算。置
$W(A,B;h)=\frac12\sum_x h_x(A_xB_{x+e}-A_{x+e}B_x)$，
$H_x=(h_x+h_{x-e})/2$，$k_x=(h_x-h_{x-e})/2$，
$r_x=z_{x+e}+z_{x-e}$。在本节把 $D_\beta$ 简写为 $S_\beta$。
中间算符除以 $c_hs_h$ 后为
$J_h=\sum_x iY_x(H_xd_x+k_x r_x)$，各条有向跳跃仍保持粒子数，所以 $[J_h,V]=0$。

为给出完整的棱，记
$$
 \begin{split}
 a_1&=c_hs_h C S_\beta^2[1+G(2v)+2G(n+v)],\\
 a_2&=c_hs_h[-C^2S_\beta+C S_\beta^2 G(v)
                      - S_\beta^3G(n+v)+ C S_\beta^2G(n)],\\
 a_3&=-(S_\beta^2+\gamma)/2 ,
 \end{split}
$$
$n$ 在此表示法向单位向量。确切地说，无权的单点翻转项在 (5) 前展开、再作 (6) 的局部收缩后，等于 $q_x^\circ(z,B)+d_x(a_1z_x+a_2s_x+a_3 B_x)$，$q_x^\circ$ 是 $Q^\circ$ 的第 $x$ 项。乘 $H_x$ 后，二次项用三条格点恒等式处理：
$$
 \begin{split}
 D_z(H):=\sum H_x d_xz_x
  &=\sum_x(H_x-H_{x+e})z_xz_{x+e},\\
 D_s(H):=\sum H_x d_xs_x
  &=\sum_{x,r=\pm v}(H_x-H_{x+e+r})z_{x+e}z_{x+r},\\
 \sum H_x d_x B_x
  &=-2W(z,B;h)-\sum_x k_x r_x B_x .
 \end{split}
$$
另外，$k_x r_x$ 的翻转可以有非零的 $e$ 向局部场，需保留完整权重。对任一邻面 $b'$（取 $A$ 或 $B$），定义
$$
 \begin{split}
 E_h(z,b')={}&a_1D_z(H)+a_2D_s(H)-a_3\sum_x k_x r_x b'_x\\
 &+c_hs_h\sum_x k_x z_x r_x
     [e^{-2\beta_c z_x(r_x+s_x)}-1]e^{-2\beta_c z_x b'_x}.
 \end{split}
$$
将前向恒等式与其法向反射相加，得到原态面片的精确移面公式
$$
 \begin{split}
 (1+C^2+\gamma)E_\mu[W(A,z;h)-W(z,B;h)\mid A,B]
    =E_\mu\Big[&\sum_x H_x
              (q_x^\circ(z,B)+q_x^\circ(z,A))\\
            &+E_h(z,B)+E_h(z,A)\,\Big|\,A,B\Big].                 \tag{7}
 \end{split}
$$
每笔 $E_h$ 都含 $h$ 的格点差分，系数是在原配置上有界的有限程函数。取 $h$ 为面片指标，$E_h$ 只读其格点棱的固定格宽邻域，且 $\|E_h\|_\infty\le C$ 乘以棱的格边数。共同棱在权重相加时按线性精确抵消。内部同一个纯四次余项的响应、单片带权棱的 Ward 放大及与整面平移的归一化尚未支付。这里的加法适用于已经给定的局部面模板，其与每种闭区域真实复制密度的响应是否吻合仍取决于这些原态估计。

## 与已校准法向面运动的同一面流

在平行单元的[原法向面运动式 (3)][normal]中，取其原文的法向面权 $k_y$、相邻行 $s,t$、$C=\cosh(2\beta_c)$、$S_\beta=\sinh(2\beta_c)$。将无向横边各按正坐标向 $d$ 计一次，令 $h_y^{(d)}=k_y-k_{y+d}$。法向移动分子的整个二次侧流就是
$$
 -C^3 S_\beta \sum_{\{y,z\}}(k_y-k_z)(s_z t_y-s_y t_z)
 =2C^3 S_\beta \sum_{d=e,v} W_d(s,t;h^{(d)}).                       \tag{8}
$$
这里 $W_d$ 正是式 (7) 的面模板（第二方向由换轴得到）。法向面的时间差商仍须乘 $(4a^2)^{-1}$，$a=1/R$。因此它的二次侧流从 $(A,z)$ 移到 $(z,B)$ 的条件差可将式 (7) 的右侧按 $d$ 相加，再乘 $2C^3 S_\beta/(1+C^2+\gamma_d)$，各方向用自身的 $\gamma_d$。这给已按原自旋接触校准的法向面一个直接的局部接口。法向面本身的三、五自旋余项再乘另一层的一根自旋，仍由该式 (3) 单独承担；原法向接触的系数不能据此转作无余项的切向平移校准。

[normal]: https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-reconstruction/work/local-face-motion.md

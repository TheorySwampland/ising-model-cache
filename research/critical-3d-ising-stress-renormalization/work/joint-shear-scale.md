# 在同一无接触磁切线上保留微观剪切

取原临界自由态，[微观剪切分离二点](critical-shear-state.md)的九个真镜面范数和为 $L(R)$，其场强为 $Z_R=L(R)^{-1/2}$。格点磁化率为 $\chi_R=\sum_{|z|_\infty\le R}G(z)$。分别选择强剪切尺度和无接触磁尺度未必给出同一子列。下面直接在这两项实际测量的乘积上选择，得到一个共同的无接触磁场、非零剪切反射态及其所有有限尺度倍数。另有上增长指数为二时的共同 Coulomb 子列。

## 同一批尺度的两个估计

写 $\rho=\limsup\log\chi_R/\log R\in[3/2,2]$。沿二进尺度的上极限相同。所用的是临界泡图发散、MMS 和滑动红外界，见[磁切线原稿 (8)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/euclidean-tangent-field.md)。[各距离的剪切下界](shear-record-scale.md)给每个 $P>52/3$ 及充分大的整数 $R$ 有 $c_P R^{-P}\le L(R)\le C R^{-2}$；仅用这两界及缓冲后的单调性。任取 $1<\alpha<\rho$，并取 $\theta>0$ 使 $\alpha+P\theta<\rho$。在二进尺度取
$$
       \chi_R L(R)^\theta R^{-\alpha}
$$
的过去最大记录。磁化率上增长指数保证记录值无界。每个记录与所有固定起点以上的二进 $s\le R$ 都满足
$$
   \frac{\chi_s}{\chi_R}\left(\frac{L(s)}{L(R)}\right)^\theta
             \le (s/R)^\alpha .
$$
因 $L$ 不增，且滑动红外界给 $\chi_R/\chi_s\le C(R/s)^2$，遂有
$$
 \frac{\chi_s}{\chi_R}\le C(s/R)^\alpha,\qquad
 \frac{L(s)}{L(R)}\le C_\theta (R/s)^{(2-\alpha)/\theta}.             \tag{1}
$$
取整与非二进尺度用单调性处理。对 $s\ge R$，剪切预算直接用 $L(s)\le L(R)$。

先用盒磁归一化 $Y_R(f)=(R^3\chi_R)^{-1/2}\sum_z f(z/R)\sigma_z$。由[紧性与全矩](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md)，所选记录内可取实际磁矩收敛子列。极限协方差 $K$ 的盒质量 $M(t)=K([-t,t]^3)$ 满足 $M(1)=1$、$M(t)\le C t^\alpha$（$0<t\le1$），据[盒归一化的比值公式 (3)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)。所以该磁切线没有对白噪声分量供给质量的原点原子；其非零径向 Yukawa 混合密度处处严格为正、严格递减，球质量比较给 $K(x)\le C |x|^{\alpha-3}$ 于 $0<|x|\le1$。特别地有两个分离固定磁窗及只平移其中一窗的紧支位移，磁二点的 Ward 目标严格非零：核在径向上严格递减，可将两个正磁窗各自置于小球并取沿中心连线的位移。

用 (1) 的第二界在同一序列应用[剪切稿的镜面 Schwarz、转移差分与格点插值](critical-shear-state.md)，得原模板 $R^{-3}Z_R\sum_x O_{ij}(x)f(x/R)$ 的全部分离二点光滑子列极限，及真镜面以正缓冲隔开剪切和其余磁窗时、任意固定磁阶的联合配对。镜面 Gram 正且九法向的指定范数和等于一。这里得到的远距界是 $O(1)$；先前单独优化剪切的近距次数九和远距 $r^{-2}$ 不能从 (1) 搬至这条共同子列。若剪切 Gram 中存在零转移能量的部分，它对磁多项式的配对为零：沿任一固定真镜面，磁 OS 半群的零能投影只含真空，因磁多项式聚类可在稠密多项式上取远平移极限，再用谱定理；磁子空间由自伴半群约化，原剪切均值为零。因此常数的纯剪切极限也不能代付上述非零平移接触。

## 每个实尺度倍数的同一极限

将 $L(s)$ 于非整数取 $L(\lfloor s\rfloor)$。在所取子列写 $J_{AB}(w)$ 为剪切分离二点核，$\ell(t)$ 为把上述九法向范数和测于原距离的 $t$ 倍所得值，则
$$
       L(tR)/L(R)\longrightarrow \ell(t)>0,\qquad \ell(1)=1 .        \tag{2}
$$
收敛在正紧区间上一致，由分离核的局部一致收敛（各整数取整误差由一阶差分界控制）。严格正性需要证明。$L(m)$ 在固定缓冲后是 $[0,1]$ 上正测度的矩之和，可同写为 $\int u^{m-k}\,d\eta(u)$，故对数凸。$0<t\le1$ 直接由单调性，$t>1$ 时，(1) 给 $L(R/2)\le C_1 L(R)$，对数凸的割线得到 $L(tR)/L(R)\ge C_1^{-2(t-1)-O(1/R)}$。取极限即可。

题面新入口的窗归一化 $X_{1/R}=V(1/R)^{-1/2}\sum f(z/R)\sigma_z$ 与盒归一化在同一子列的精确换算因子为 $c_\psi=\operatorname{Var}Y(\psi)^{-1/2}>0$，这是共同矩极限的两个协方差积分之比，$X=c_\psi Y$。磁矩含 $j$ 槽时换算 $c_\psi^j$。在此规范记 $v(t)=\operatorname{Var}_X X(\psi_t)$，$f_t(x)=f(x/t)$。对任何实 $t_R\to t>0$，沿原选尺度 $R$，$t_RR$ 的磁态与剪切分离数据分别为
$$
 X^{(t)}(f)=v(t)^{-1/2}X(f_t),\qquad
 T^{(t)}(f)=t^{-3}\ell(t)^{-1/2}T(f_t).                            \tag{3}
$$
第二式仅用于已构成的带缓冲 Gram 和混合泛函。第一式是[原窗尺度流 (19)–(20)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/normalization-flow.md)的精确方差比；剪切式来自同一格点和换测试与格体积。统一分布界允许测试随 $t_R$ 变化。一致正的 (2) 确保所有固定倍数都保有非零真空剪切；沿轨道下一次测量的剪切比恰为 $\ell(ts)/\ell(t)$。两式只传递现有数据，不假定这条联合轨道是固定点。

[三个分离正窗](separated-window-state.md)的两磁投影估计同样只用过去剪切比、分镜正性和有限距幂下界，因此适用。取 $u_R^2=\chi_R/R^3$；若 $Z_Ru_R^2$ 在这条记录中沿子列有界，则存在真实非零磁投影，且在每个 $t_RR$ 上仍然存在：$Z_{t_RR}u_{t_RR}^2/(Z_Ru_R^2)\to \ell(t)^{-1/2}t^{-3}M(t)\in(0,\infty)$。窗方差换算只乘前述明确的常数。原模型的逆幂下界只控制该量不会比任意幂都大。

## 上增长指数二时的共同 Coulomb 序列

上节的非零磁 Ward 目标还能在上增长指数 $\rho=2$ 的分支直接取成已知的 Coulomb 目标。选 $N_j\to\infty$ 使 $\log_2\chi_{2^{N_j}}=2N_j-o(N_j)$。由[正质量谱及端点刚性](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gaussian-endpoint-scale-flow.md)，$d_n=\log_2(\chi_{2^{n+1}}/\chi_{2^n})\le2+o(1)$，且沿任一 $d_n\to2$ 的序列，整个盒归一化磁场趋于 Coulomb 高斯场。若固定 $\varepsilon>0$，$d_n<2-\varepsilon$ 的时刻在 $[1,N_j]$ 中所占比例趋零：和式的平均趋二，而超二的正部平均趋零。

剪切降量 $l_n=\log_2[L(2^{n-1})/L(2^n)]\ge0$ 在缓冲后满足 $\sum_{n\le N_j}l_n\le PN_j+O(1)$。每个固定 $D> P$，在这段时刻中，至少有比例 $1-P/D-o(1)$ 的 $n$ 满足 $\sum_{i=m+1}^n l_i\le D(n-m)$ 对所有缓冲后的 $m<n$ 成立。证明是在时间段内对 $S_n=\sum_{k\le n}(l_k-D)$ 取过去最小记录（可保留平台）：负的总净变化至少 $(D-P)N_j-O(1)$，而一次创造新低值最多下降 $D$。这些记录有 $L(2^m)/L(2^n)\le 2^{D(n-m)}$。与上述密度一的磁时刻相交并逐段令 $\varepsilon\downarrow0$，便得同一实际格距序列，磁场趋于 Coulomb，固定原剪切仍有非零带缓冲 Gram 及 (2)–(3) 的整条有限尺度轨道。对 $P$ 可取任意大于 $52/3$ 的数。同理，一个用 dyadic 时刻采样的磁态邻域若在所考察前缀中有一致正下密度，也能取足够大的 $D$ 与这样的剪切时刻相交；稀薄指定子列没有这个推论。

在这一真实 Coulomb 子列，按窗规格磁核为 $C_\psi/|x|$，$C_\psi$ 由 $\operatorname{Var}X(\psi)=1$ 唯一固定。原模型的[高斯谱局部插入](spectral-contact.md)遂能在上述同一子列实现全部固定磁阶的完整平移 Ward。可按各固定分裂阶段对磁矩取极限，再选缓慢收缩的同列格距，保留已经取到的剪切 Gram。此处得到的是一个同时容纳原微观剪切和已校准 Coulomb 应力的序列；前者与后者的混合 Gram 或通量系数仍需各自的实际标定。$\rho=2$ 仍是关于原临界态的附加条件。

## 剪切与磁对实际重叠的转移能量区间

还有一种在每个有限格距上检验共同场强的办法。用[三个普通分离窗](separated-window-state.md)的同一个实验室坐标乘积，选一面严格分开剪切窗与两磁窗的坐标镜面。将一侧反射入正半空间。在 OS 空间把完整原剪切窗的向量记为 $S_R$，其中已有 $R^{-3}Z_R$；把两磁窗之积减去其实际均值所给的向量记为 $M_R$。令 $\eta_R=|\langle S_R,M_R\rangle|$，原剪切均值为零。此处可用盒或单窗磁规范，两者的常数按上文换算。两个范数都有固定上界。设 $U$ 为一格法向的正转移，$E_R=-R\log U$ 为以当前物理尺度计的能量算符。存在与 $R$ 无关的正常数，使以下区间承载两个向量的真实混合测量：
$$
  I_R=[c\eta_R, C\log(C'/\eta_R)],\qquad
  |\langle {\bf1}_{I_R}(E_R)S_R,M_R\rangle|\ge\eta_R/2,
  \qquad \|{\bf1}_{I_R}(E_R)S_R\|^2\ge c'\eta_R^2.               \tag{4}
$$

的确，向后平移磁对 $m\ge R$ 格后的范数平方是一个扣除内部配对的四点 Gram。Lebowitz 的两个跨侧配对上界中，每条长腿满足 $G(z)\le C(\chi_R/R^3)(R/m)$，这里用 MMS 及从 $R$ 开始的滑动红外界；窗系数的总和按各自体积计。原磁归一化后 $\|U^m M_R\|\le CR/m$。因此取 $m=\lfloor R/\delta\rfloor$，对 $0<\delta\le1/2$ 得 $\|{\bf1}_{[0,\delta]}(E_R)M_R\|\le C\delta$。另一端有固定的宏观镜面缓冲，把剪切窗朝镜面移 $m_0=\lfloor c_0R\rfloor$ 格仍在正侧且隔开，范数由 (1) 控制。故 $S_R=U^{m_0}S'_R$，其中 $\|S'_R\|\le C$，从而 $\|{\bf1}_{(K,\infty]}(E_R)S_R\|\le Ce^{-c_1K}$。在实际混合数的谱分解中，低端用磁向量范数，高端用剪切向量范数，分别付 $\eta_R/4$ 即得 (4)。

若这些原窗在二点场强下的响应沿子列有正下界，则一个固定的有限正能区间就容纳非零的磁混合权，极限剪切中可由磁窗看到的部分实际传播。若响应趋零，(4) 仍给每个有限尺度的指定能区及权重；窗口本身所给的逆幂下界容许区间左端趋零。这一原格谱比较没有使用共形或齐次性。

同一混合谱还可以同时避开两个零横动量平面。两横向的一格平移与 $U$ 对易，动量取 $p_i\in[-\pi,\pi)$。在每一横轴有
$$
 |\langle M_R,\tau_{ke_i} M_R\rangle|
       \le C(1+|k|/R)^{-2},\qquad i=1,2.
$$
小位移使用两磁窗及其镜像的法向缓冲，大位移在原扣均值四点中用双跨腿和横向距离。绝对求和至多 $CR$，从而 $M_R$ 在每个 $p_i$ 上的谱边际相对于一维环面 Haar 测度有密度至多 $CR$。$R|p_i|\le\zeta$ 的磁向量范数至多 $C\sqrt\zeta$。另一方面，$(\tau_{e_i}-1)^k M_R$ 将两个磁窗共同平移作 $k$ 阶差。光滑紧支窗的联合系数绝对值至多 $C_kR^{-k}$ 乘同一类固定包络；原缓冲四点界给差向量范数 $\le C_kR^{-k}$。谱定理及 $|e^{ip_i}-1|\gtrsim |p_i|$ 使 $R|p_i|>B$ 的范数至多 $C_k B^{-k}$。因此在 (4) 内收紧各常数，还可以要求
$$
       c\eta_R^2\le R|p_i|\le C_k\eta_R^{-1/k},\qquad i=1,2
$$
并保持两条下界。这里每个低动量、每个高动量投影的损失和两端能量投影一起计入 $\eta_R/2$。三个平移的联合谱投影均来自原格 OS 空间。固定可见响应若有正极限，其剪切与磁窗的混合测量于是也有一部分在两个横向都携带非零物理动量。

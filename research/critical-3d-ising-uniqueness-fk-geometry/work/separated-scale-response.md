# 分离格点对尺度响应的贡献

令 $R=1/a$，$h_R(x)=\psi(x/R)$，$V_R=\sum_{xy}h_R(x)h_R(y)G(x,y)$。用 $S_I$ 表示标号集合 $I$ 的完整格点自旋矩，$G_{ij}=G(x_i,x_j)$，$U_I$ 为联合累积量。下文使用自由无限体积原律，重复格点标签允许出现。

## 两个尺度的同一带权期望

令 $D_R=3-\mathbb E X_{1/R}(\psi)^4$。在尺度 $S$，独立取两对端点，各对按
$\nu_S(x,y)=h_S(x)h_S(y)G(x,y)/V_S$ 分布。给定端点，可使用原四点 switching 恒等式
$$
 A(x_1,\ldots,x_4)=\frac{-U_{1234}}{2G_{12}G_{34}}\in[0,1].
$$
在互异端点上它就是两个相应对源电流的并中两对源接通的概率；定义式也覆盖重合点。于是 $D_S=2\mathbb E_S A$。根据[删簇递推](palm-deletion.md)，这正是平方质量选簇后的带符号平均 $\mathbb E_{\rm pair}(3\Delta-u^2)$。对 $R\le S$，置
$$
 W=\prod_{i=1}^4\frac{h_R(x_i)}{h_S(x_i)},\qquad
 D_R-D_S=\frac{2\operatorname{Cov}_S(A,W)}{\mathbb E_S W},\qquad
 \mathbb E_S W=(V_R/V_S)^2 .
 \tag{1}
$$
支持外零权点的比值任意。径向单调性使 $0\le W\le1$；在固定尺度比区间内分母一致远离零。等式由端点概率的密度比直接得到，同一端点的条件电流律与观察尺度无关。更一般地，在 $2n$ 个端点上均匀选择一个完美匹配，再独立取匹配的 $n$ 对端点。此混合的点权与 Wick 和 $P_{2n}=\sum_{\pi}\prod_{ij\in\pi}G_{ij}$ 成正比。用有界标记 $S_{[2n]}/P_{2n}\in[0,1]$ 并乘 $(2n-1)!!$ 就得到方差归一化的 $2n$ 阶矩；两尺度比较沿用 $2n$ 个权比和 $(V_R/V_S)^n$。这一步本身不控制协方差 (1) 的符号或大小。

## 每个连通阶的近碰撞误差

对每个固定 $N=2n\ge4$，每个指定标签对 $i,j$，有逐点界
$$
 |U_{[N]}(x)|\le C_N\sum_{\pi:\ ij\notin\pi}\prod_{k\ell\in\pi}G_{k\ell}.
 \tag{2}
$$
这里的限制表示 $i,j$ 没有在该完美匹配中彼此相配。常数只依赖阶数。四阶可直接用 $0\le -U_4\le2\min_{\pi}\prod_{k\ell\in\pi}G_{k\ell}$。

证明 (2)。使用[原格点矩的递归夹逼 (5)–(6)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md)。对任一含 $i,j$ 的偶数块 $B$，
$$
 0\le S_B-G_{ij}S_{B\setminus\{i,j\}}\le
 \sum_{\pi\text{ 匹配 }B,\ ij\notin\pi}\prod_{k\ell\in\pi}G_{k\ell}.
$$
下界是 GKS；上界先按 $i$ 的伙伴展开，再对剩余偶矩用 Wick 支配。原稿已证明重合标签版本。累积量展开为按集合分划求和的 $c_m\prod_B S_B$，其中 $m$ 是块数、$c_m=(-1)^{m-1}(m-1)!$。零场使奇块只给零。若 $i,j$ 在不同块，逐块 Wick 支配只产生 (2) 右边的匹配。若二者在同一块，将本块换成上述主项和误差；误差仍同样受控。对于其余标签的每个偶块分划（有 $k\ge1$ 块），含 $G_{ij}$ 的主项可来自把 $\{i,j\}$ 单列，或将这对加入已有的 $k$ 块之一。其系数和 $c_{k+1}+k c_k=0$。剩余有限项取绝对值给出 (2)。

取非负有界的紧支包络 $H(x/R)$，包住待检验的各个紧支源（也可包住各个一阶尺度导数）。归一化仍为 $b_R=V_R^{-1/2}$。任一匹配中的单个加权两点因子作为测度的总质量为 $O_H(1)$，每个端点的边缘质量逐格点至多
$$
 b_R^2 H(x/R)\sum_y H(y/R)G(x,y)\le C_H R^{-3}.
$$
这使用 $V_R\asymp R^3\chi_R$ 及固定 $L$ 的 $\chi_{LR}\le C_L\chi_R$。在 (2) 的每一项中，$i,j$ 是不同加权两点因子的端点。固定任意位移 $x_j-x_i=z$，将一个端点按其边缘总质量求和，另一个使用逐点界，得到该位移上的加权绝对累积量至多 $C_{N,H}R^{-3}$。因此尺度极限中的此位移边缘测度具有一致有界的 Lebesgue 密度，包含原点邻域。对距离至多 $\varepsilon R$ 的位移求和，所得上界为 $C_H(\varepsilon+R^{-1})^3$。对有限标签对求和得到
$$
 b_R^N\!\sum_{\min_{i<j}|x_i-x_j|_\infty\le\varepsilon R}
    |U_{[N]}(x)|\prod_i H(x_i/R)
 \le C_{N,H}(\varepsilon+R^{-1})^3 .
 \tag{3}
$$
常数独立于所有实 $R\ge2$。此界控制绝对质量，可以乘上任意一致有界的构型掩码。旧的接触收缩定理给每一切线的精确碰撞分解。这里的立方误差在取子列之前成立。

## 整段对数尺度的带符号变化

令 $L_R(F)=\sum_x F(x_1,\ldots,x_N)U_{[N]}(x)$，其中求和遍历全部标号位置，$d_R(x)=-(x/R)\cdot\nabla\psi(x/R)$。对共同源的归一化累积量 $B_N(R)=V_R^{-N/2}L_R(h_R^{\otimes N})$，直接按 $\log R$ 微分给出
$$
 \partial_{\log R}B_N
 =N V_R^{-N/2}\left[
 L_R(d_R\otimes h_R^{\otimes(N-1)})
 -\frac{\sum_{xy}d_R(x)h_R(y)G(x,y)}{V_R}\,
       L_R(h_R^{\otimes N})\right].
 \tag{4}
$$
$B_4=-D_R$。相对方差导数系数一致有界。把 (4) 右边每个 $N$ 点和限制为分离度超过 $\varepsilon_R R$ 的构型，在任意 $T\ge R_0$ 上积分，则相对于真实 $B_N(T)-B_N(R_0)$ 的误差至多
$$
 C_{N,\psi}\int_{R_0}^{T}(\varepsilon_R+R^{-1})^3\,\frac{dR}{R}.
 \tag{5}
$$
此处先微分完整响应，再分割构型，毋须对移动截断求导。取 $\varepsilon_R=(1+\log R)^{-p}$，$p>1/3$，则从 $R_0$ 到任意后来尺度，由全部近碰撞构型引出的尺度变化误差随 $R_0\to\infty$ 一致趋零。对不同紧支光滑探针的混合累积量逐因子求导并选共同包络，结论相同。二阶仍须保留全部协方差。故要证明全实格距收敛，可控制二阶以及 (4) 在分离构型上的带符号积分尾部，再调用原紧性、矩与稠密源接口。式 (3)–(5) 移除了所有高阶中的近碰撞误差，分离构型的响应仍可能在长程对数尺度上漂移。

## 点权单调不足以确定四阶响应的符号

在同一个原临界立方 Ising 态中，取单位格边 $e$，记 $\rho=G(0,e)>0$，取 $Y_t=\sigma_0+t(\sigma_z+\sigma_{z+e})$，$0\le t\le1$，$|z|$ 大。每个点权逐点不减且不超过核心点权。设 $v=2(1+\rho)$，$a=4(1+\rho)(1+3\rho)$，则
$$
 3-\frac{\mathbb E Y_t^4}{(\mathbb E Y_t^2)^2}
 =\frac{2+a t^4}{(1+v t^2)^2}+O((1+|z|)^{-1})
 \quad\text{于 } C^1[0,1].
$$
事实上令 $Z=\sigma_z+\sigma_{z+e}$，有 $Z^3=4Z$，$\mathbb EZ^2=v$，$\mathbb EZ^4=4v$，$3v^2-4v=a$。跨块系数 $\mathbb E[\sigma_0Z]=G(0,z)+G(0,z+e)$ 由红外界控制，且方差分母至少一。主项导数为 $4t(a t^2-2v)/(1+v t^2)^3$，在 $(1+3\rho)^{-1/2}\in(0,1)$ 两侧严格变号。因此选定两侧的内点后，有限且充分大的 $|z|$ 已在真正原模型上实现两种符号。这个变权实验表明由点权的序和铁磁性不足以推出归一化四阶单调；单元指定的径向窗还具有特定的膨胀几何，须在 (1) 或 (4) 的真实带符号项中检验。

相关输入见[四阶随机电流判据与分离点极限](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)与[既有紧性及共同归一化](../input/foundation.md)。

## 以真实缺口归一化后的四点位置

四点负累积量的非负性和一个相反方向的原模型估计允许将 (3) 转成概率。对任意四个格点（允许重合），有
$$
 -U_{1234}\ge 2\max_i\prod_{j\ne i}G_{ij}.
 \tag{6}
$$
先在有限自由图上，固定 $x,y,z,w$ 互异。对源 $xy$ 加一份独立空源的双电流，记包含 $x$ 的并簇为 $T$。在记录 $z\notin T$ 时，将第二颜色的空源换成 $zw$，若 $w\in T$ 则此记录权变为零，否则其概率乘以 $G_{D\setminus T}(z,w)/G_D(z,w)\le1$。这是割边关闭后的原配分函数分解，见[电流删域公式](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/thermal-response-route.md)。所以 $P^{xy,zw}(x\leftrightarrow z)\ge P^{xy,\varnothing}(x\leftrightarrow z)=G_{xz}G_{zy}/G_{xy}$，最后一步为 switching。左边乘 $2G_{xy}G_{zw}$ 即为 $-U_{xyzw}$，于是得到以 $z$ 为中心的一项，其余由对称性获得。若有重复标签，例如 $x_1=x_2=u$，则 $-U_4=2G_{u3}G_{u4}$，直接用 $G_{ij}\le1$ 和 GKS 路径下界 $G_{uv}\ge G_{ua}G_{av}$ 可核 (6)。随后用自由穷尽。

记 $F_R(x)=\sum_y h_R(y)G(x,y)$，$M_R=\sum_x h_R(x)$。对 (6) 的单个中心求和并作 Jensen，得
$$
 D_R\ge \frac{2\sum_x h_R(x)F_R(x)^3}{V_R^2}
       \ge \frac{2V_R}{M_R^2}\gtrsim \frac{\chi_R}{R^3}.
 \tag{7}
$$
结合[既有严格增长](one-arm.md) $\chi_R/R^{4/3}\to\infty$，有 $R^{5/3}D_R\to\infty$。按真实缺口定义格点四元组概率
$$
 \mathcal L_R(x_1,\ldots,x_4)
  =\frac{-U_{1234}\prod_{i=1}^4 h_R(x_i)}{V_R^2D_R}.
$$
任意 $r_R\ge0$ 下，(3) 给出
$$
 \mathcal L_R\{\min_{i<j}|x_i-x_j|_\infty\le r_R\}
 \le C\frac{(1+r_R)^3}{R^3D_R}
 \le C'\frac{(1+r_R)^3}{\chi_R}.
 \tag{8}
$$
因此只要 $1+r_R=o(RD_R^{1/3})$，四个点的全部六个间距就以趋于一的概率同时超过 $r_R$。特别地，$r_R=O(R^{4/9})$ 在全部实尺度满足这一结论；若使用实测的 $\chi_R$，还可取任意 $r_R=o(\chi_R^{1/3})$。这里分离距离按晶格单位计，未得到固定正宏观间距下的概率一结论。

另有带位置的下界。沿一条具有非零规则二点核的场收敛子列，在 $\psi>0$ 的区域内取四个互不相交的小开盒 $B_i$，使第一盒到其余三盒的极限二点核有正下界。这样的盒可选：非零规则径向核在正距离为正（见[切线协方差的谱表示](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md)），且可把闭盒取在窗的正内部。由分离点的局部一致收敛，$x_i/R\in B_i$ 时三条指定格点两点函数均至少 $cV_R/R^6$。用 (6) 并对四个盒的格点求和，得到
$$
 \frac1{V_R^2}\!\sum_{x_i/R\in B_i}(-U_{1234})\prod_i h_R(x_i)
 \ge c_B\,\frac{V_R}{R^6}
$$
沿该子列最终成立。右边是端点下界的实际尺度；若真实 $D_R$ 大得多，这个固定宏观盒组占 $D_R$ 的比例仍可很小。

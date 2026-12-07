# 从一个正钉和两份有源电流比较分离四端

固定原三维临界自由态，$G_{ij}=\langle\sigma_i\sigma_j\rangle$，$C(i,j,k,l)=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)/2$，$D_{ij|kl}=G_{ij}G_{kl}$。四点换源给 $p_{ij|kl}=C/D_{ij|kl}$，即从指定两对出发的两份独立有源电流在并图中四端相连的概率。以下估计保留这份实际电流律。三个匹配可给出很不同的概率。

## 四端只有一对较近时的对数精度

先在有限自由图考虑单个格点 $i$ 处的有限正磁场 $h$，$t=\tanh h$。带场密度相对零场恰为 $1+t\sigma_i$。由翻转对称性及三阶累积量公式，
$$
 -\tfrac12\kappa_{3,h\sigma_i}(\sigma_j,\sigma_k,\sigma_l)
 =t\,[C(i,j,k,l)-t^2 G_{ij}G_{ik}G_{il}].                          \tag{1}
$$
在 $t=1$ 取极限相当于将 $i$ 钉正，GHS 给左侧非负。故 $C\ge G_{ij}G_{ik}G_{il}$，各个端点都可作根。式 (1) 并不要求 $j,k,l$ 取同一测试。它也给出对单个固定磁强的精确检测：对 $0<t<1$，式 (1) 的两侧值在 $[t(1-t^2)C,tC]$ 中，在所有格距和几何上统一。取两个不同的固定正磁强，把左侧除以 $t$ 后对 $t^2$ 作一次线性插值，其在零处的截距即为 $C$。对位置分别用任意正窗积分仍成立。[GHS 与正外场](https://arxiv.org/html/2107.09243v3) · [单方向和及四点换源](connected-endpoint-record.md)

记 $m=\max_{a<b}G_{ab}$，$D_*=\min D_{ab|cd}$，最小值遍历三个匹配。全部格点上有
$$
 mD_*\le C\le D_*,\qquad
 m\,D_*/D_{ab|cd}\le p_{ab|cd}\le D_*/D_{ab|cd}.                   \tag{2}
$$
上界是三次换源。下界设 $m=G_{ij}$，分别取 $i,j$ 作根，两下界的较大者至少是其几何均值
$m\sqrt{D_{ik|jl}D_{il|jk}}\ge mD_*$。实际选择 $ij$ 为任意固定的近对还给
$$
 G_{ij}\le
 \frac{C(i,j,k,l)}{G_{ik}G_{il}}\le G_{ij}^{-1}.                   \tag{3}
$$
第一式取 $i$ 作根。第二式用 $C\le G_{ik}G_{jl}$ 和 GKS 的接链不等式 $G_{il}\ge G_{ij}G_{jl}$。因此对同一固定位移的近对，其它两端可分别移动到任意位置、任意实观察半径，连通质量之比等于两条实际磁腿乘积之比乘上一个在 $[G_{ij}^2,G_{ij}^{-2}]$ 内的因子。若选择匹配 $ik|jl$ 或 $il|jk$，相连概率还分别至少为 $G_{ij}^2$，由 (3) 下界及同一接链式（或交换 $i,j$）即得。上述结论在有限自由图成立，可直接耗尽。

在 $\mathbb Z^3$，临界点态下盖 $G(z)\ge c(1+|z|)^{-2}$ 已够使用。这由 Duminil-Copin–Panis 定理 1.3 结合红外上盖 $G(z)\le C/(1+|z|)$ 控制轴公式分母、再用 MMS 内外球比较得到。[临界下盖](https://arxiv.org/html/2404.05700v2) 若 $R$ 为四端直径、最近端距为 $r$，(2) 使
$$
 0\le\log (D_*/C)\le 2\log(1+r)+O(1).                              \tag{4}
$$
故当 $1+r=R^{o(1)}$，仅由六条实测二点就得到 $\log C=\log D_*+o(\log R)$，三个真实配对概率的对数分别等于 $\log(D_*/D_{ab|cd})+o(\log R)$。无需规定其余五个距离的长短次序，也无需点态磁临界指数存在。比较两个实际构形时将 (4) 的两个误差相加即可。四个格点可以始终互不相同且所有距离都趋于无穷。

## 三端在一枚胞内时的确定振幅

固定互异的三个格点 $a,b,c$，使第四端 $y$ 沿任意方向、任意距离列趋于无穷。记 $\lambda_{abc}=\lim_{|y|\to\infty}\langle\sigma_a\sigma_b\sigma_c\sigma_y\rangle/G(y)$，并置
$$
 K_{abc}=\tfrac12(G_{ab}+G_{ac}+G_{bc}-\lambda_{abc}).
$$
原电流的单端混合给上述极限及各固定 $z$ 的 $G(y-z)/G(y)\to1$。具体地，在胞内选边链 $P$ 使 $\partial P=\{a,b,c\}\triangle\{0\}$，对 $0$ 到无穷的单支电流取 $\prod_{e\in P}(\tanh\beta_c)^{1-2(n_e\bmod2)}$ 的期望即是 $\lambda_{abc}$。[固定胞投影及原电流来源](cell-response-direction.md) · [Panis 定理 2.5、3.1](https://arxiv.org/html/2406.15243v2)

于是
$$
 C(a,b,c,y)/G(y)\ \longrightarrow\ K_{abc},\qquad
 p_{ab|cy}\ \longrightarrow\ K_{abc}/G_{ab}.                        \tag{5}
$$
另外两种匹配换分母即可。逐根下盖和三次换源还给
$$
 \max(G_{ab}G_{ac},G_{ab}G_{bc},G_{ac}G_{bc})
     \le K_{abc}\le\min(G_{ab},G_{ac},G_{bc}) .
$$
故 (5) 沿任何两列远端都选中相同的严格正振幅。允许三端增长的无速率版本也成立。对边长 $n$ 的胞内有限多个三端图样，先取远端门槛 $L_n$，使 (5) 中每种正量的相对误差小于 $1/n$，再令 $n=n(|y|)\to\infty$ 且 $|y|\ge L_n$；可要求 $n(|y|)=|y|^{o(1)}$。这不赋予任何预设幂次增长的胞同样的结论。

## 两枚相距很远的格键

考虑不共点的格键 $e=\{0,u\}, f=\{w,w+v\}$，$u,v$ 是单位格向量。先取匹配 $0w|u(w+v)$，记接通概率为 $p_\times$。原格上任一短键只要出现在任一份有源电流中，就已经将两对长源连通。因而可以从真实的两份电流中逐边计算一个未接通上界。对源 $a,b$ 都分别在 $e,f$ 端点上的一份电流，$a',b'$ 为相应键的另端。写 $h=\cosh\beta_c,\ s=\sinh\beta_c$，则
$$
 \mathbb P^{ab}(n_e=n_f=0)
 =h^2-hs\,\frac{G_{a'b}+G_{ab'}}{G_{ab}}
      +s^2\,\frac{G_{a'b'}}{G_{ab}} .                                \tag{6}
$$
确实，删去两边的源配分函数除以完整源配分函数就是左侧。在自旋展开中删边等价于插入
$(h-s\sigma_a\sigma_{a'})(h-s\sigma_b\sigma_{b'})$，乘以 $\sigma_a\sigma_b$ 后重复自旋消去，即得 (6)。这不是把两边在同一份电流内作独立处理。另一份电流有对应式；**两份**电流确实独立，故 $1-p_\times$ 至多为两个 (6) 的乘积。这是所有键间距的有限尺度上界，只用四条跨键二点。固定平移下的二点比趋一，故
$$
 \liminf_{|w|\to\infty}p_\times\ge1-e^{-4\beta_c},\qquad
 \limsup_{|w|\to\infty}
 \frac{\operatorname{Cov}(\sigma_0\sigma_u,\sigma_w\sigma_{w+v})}
      {2G(w)^2}\le e^{-4\beta_c}.                                   \tag{7}
$$
另一种交叉匹配亦成立。第二式用原四点恒等式
$\operatorname{Cov}(\sigma_0\sigma_u,\sigma_w\sigma_{w+v})=D_{0w|u(w+v)}+D_{0(w+v)|uw}-2C$。
特别地，在原短键配对 $0u|w(w+v)$ 下，接通概率除以 $G(w)^2/[G(u)G(v)]$ 后，其全方向下极限至少 $1-e^{-4\beta_c}$，上极限至多一。相距很远的两枚格键其平方磁腿得到严格的振幅约束，即使协方差尚未全尺度选定。

还可在两端看完整的固定邻域。用两份独立极限单支电流，分别从 $0,u$ 出发，令 $s_L(u)$ 为两出发点未在其并图的 $Q_L$ 内连通的概率，$s_\infty(u)=\lim_L s_L(u)$。对 $f$ 以 $w$ 为局部原点作同样定义。每个固定 $L$，两份长源的两端窗在 $|w|\to\infty$ 时按原电流两窗混合趋于独立，且各端的局部律分别趋于上述单支电流的乘积律。所以
$$
 \limsup_{|w|\to\infty}(1-p_\times)
       \le s_L(u)s_L(v),\qquad
 \limsup_{|w|\to\infty}\frac{\operatorname{Cov}(\sigma_0\sigma_u,
                 \sigma_w\sigma_{w+v})}{2G(w)^2}
       \le s_\infty(u)s_\infty(v).                                    \tag{8}
$$
只有局部事件用到了混合；先固定窗再令窗扩大。对单位格键，两支在该键都为零的概率是 $e^{-2\beta_c}$，已由 (6) 的单边版本得到，故 (8) 包含 (7)。$s_\infty(u)=0$ 将使相应的能量关联为 $o(G(w)^2)$，相邻单元的[有源电流移根论证 (1)–(2)](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)已在其一端分支 $rG(re_1)\to0$ 证得 $s_\infty(u)=0$，更在两分支合并后给出全部临界固定近根和远端的 $p_\times\to1$，因而临界能量关联已有 $o(G(w)^2)$ 的仓内结论。式 (6) 的有限距离显式系数和 (2) 对任意近对距离的控制无需这些研究输入；对固定格键，(7) 只给较粗的自足上界。[完整磁源下的偶响应](even-cell-source-loss.md)进一步将固定近根的合流接入非线性外场。以上也没有控制六个距离全部与直径同阶时，四端接通权在两个任意半径间的差。


# 自由柱的磁响应与固定振幅

原态取三维最近邻、单位耦合、零场、精确临界的无限自由态。用一个横截面有限、纵向无限的 Ising 模型替换原态，横向去边和所有保留键的减弱量都可以估价。选择带两个磁端的轴向和，使这两项费用可与**同一个未归一响应**相比较。以下除最后的角向恢复与明确标注的端点排除外，只用公开的原模型不等式。

## 有限矩阵与要取的极限

记 $q(n)=G(ne_1)$，$D_W=\mathbb Z\times[-W,W]^2$，横向自由边界。$q_{W,b}(n)$ 是柱中轴线上两个点在逆温 $b$ 的二点。对实数 $R\ge2$ 写 $z=e^{-1/R}$，取
$$
 S(R)=\sum_{n\ge0}(n+1)z^n q(n),\qquad
 S_{W,b}(R)=\sum_{n\ge0}(n+1)z^n q_{W,b}(n).
 \tag{1}
$$
截面自旋构型记为 $s$，其横键和记为 $U(s)$。转移矩阵的元为
$$
 K(s,s')=\exp\{b[U(s)/2+s\cdot s'+U(s')/2]\}.
$$
置 $T=K/\lambda_{\max}(K)$，$\Omega$ 为归一化正 Perron 向量，$v(s)=s_0\Omega(s)$ 用截面中心磁点。$K$ 的中间因子是正定二阶单点矩阵的张量积（$b>0$），两侧为正对角阵。因此 $0\le T\le I$，$q_{W,b}(n)=\langle v,T^n v\rangle$，$\|v\|=1$，而
$$
 S_{W,b}(R)=\|(I-zT)^{-1}v\|^2.                             \tag{2}
$$
外加的 $z$ 是观测中的纵向权，$b$ 是模型的真实耦合，两者独立。

对 $W\ge R$、$0\le u<\beta_c$，有原格比较
$$
 0\le 1-\frac{S_{W,\beta_c-u}(R)}{S(R)}
 \le C\left(\frac R W+uRW\right).                         \tag{3}
$$
常数与 $R,W,u$ 无关。特别取 $W=\lceil R(1+\log R)^2\rceil$，$u=R^{-2}(1+\log R)^{-4}$（只取充分大的 $R$），右侧为 $O((1+\log R)^{-2})$。它对每个倍率区间成立，按二幂层取上确界可求和。模型参数以原 $\beta_c$ 指定，此处没有计算 $\beta_c$ 的新误差界。

## 横向去边的价格

对截面中心的两枚磁端，所有整数 $n\ge0$ 均有
$$
 0\le q(n)-q_{W,\beta_c}(n)\le 4q(2W).                     \tag{4}
$$
左侧是 GKS。把两端置于横半宽 $W$、轴向长度趋无穷的自由长方体。自由边界的骨架反射比较将二点损失上盖于各面镜像二点之和。这个比较逐面进行，在首触面处反射余段，证明对长方体照用。四个横面镜像的横向位移为 $2W$，由 MMS 各至多 $q(2W)$。两个端面送至无穷，其像点项由红外界消失。这里使用的是 Camia–Jiang–Newman 证明中代入高维衰减假设之前的有限域不等式。[原证明，式 (38)–(58)](https://arxiv.org/pdf/2011.02814) · [仓内自由柱的体窗比较](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

写 $\chi_r=\sum_{|x|_\infty\le r}G(x)$。下文半径取整仅改变常数。MMS 壳求和以及滑动红外界分别给
$$
 \chi_R\le C\sum_{k\le R}(1+k)^2q(k)\le CR S(R),\qquad
 q(l)\le C\chi_l/l^3\le C\chi_R/(R^2l)
       \le C S(R)/(Rl)\quad(l\ge R).                       \tag{5}
$$
第一条中的指数权在 $[0,R]$ 有正常数下界。$q(l)\le C\chi_l/l^3$ 用内接 $\ell^1$ 球上的 MMS 下界。取 $R=2$ 也给 $q(l)\le C/(1+l)$，从而 $S(R)\le CR$。在 (4) 乘 (1) 的权重求和，其总重 $(1-z)^{-2}\le C R^2$，得到 (3) 的第一项。这一步允许 $q(R)$ 在个别尺度远小于 $\chi_R/R^3$。[Aizenman–Duminil-Copin，第 5.1 节、定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3)

## 改变真实耦合的价格

设 $B^{\rm cyl}(W)=\sum_{x\in D_W}G(x)^2$，其中 $G$ 始终取全格临界态。有限自由时间截断上对 $b$ 微分，每条键 $ij$ 贡献磁对与 $\sigma_i\sigma_j$ 的协方差。GKS 与 Lebowitz 四点界将它夹在零与 $G(a-i)G(d-j)+G(a-j)G(d-i)$ 之间，这里 $a,d$ 是两枚轴心磁端。已用 GKS 将所有二点上盖于原临界二点。对键求和用 Cauchy–Schwarz、有限配位数及柱的纵向平移不变性。先在有限时间盒积分，再送盒长至无穷，得
$$
 0\le q_{W,\beta_c}(n)-q_{W,\beta_c-u}(n)\le C u B^{\rm cyl}(W).
 \tag{6}
$$
$B^{\rm cyl}(W)$ 有限，尽管临界全空间的平方泡发散。[Lebowitz 四点不等式](https://doi.org/10.1103/PhysRevB.5.2538)

在半径 $R$ 以内用 $G(x)\le q(|x|_\infty)$ 及 $(1+k)q(k)\le C$，平方和至多 $C S(R)$。半径 $R<k\le W$ 的壳由 (5) 每层至多付 $C S(R)^2/R^2$。$k>W$ 的柱壳至多有 $C W^2$ 个格点，两条轴向尾加在一起仍至多 $C W S(R)^2/R^2$。因此
$$
 B^{\rm cyl}(W)\le C\left[S(R)+\frac{W}{R^2}S(R)^2\right]
              \le C(W/R) S(R).                              \tag{7}
$$
(6) 乘权求和给出的相对费用为 $CuR^2 B^{\rm cyl}(W)/S(R)$，由 (7) 得到 (3) 的第二项。此估计也容许柱内各键分别减弱 $[0,u]$ 的量，式 (2) 则对纵向平移不变的齐次选择使用。

## 从一个响应恢复全部整数半径及振幅

只要 $W/R\to\infty$ 且 $u R W\to0$，记 $S_{\rm adj}(R)=S_{W,\beta_c-u}(R)$。对任一 $0<p<2$ 与 $0<C_0<\infty$，
$$
 R^{p-2}S_{\rm adj}(R)\longrightarrow C_0
 \quad\Longleftrightarrow\quad
 n^p q(n)\longrightarrow \frac{C_0}{\Gamma(2-p)} .            \tag{8}
$$
收敛取全体大 $R$。只验证二幂点的一个极限不能代入本式。由 (3) 可直接换回 $S$。若右式成立，(1) 的黎曼和给出左式。反向，写 $J(r)=\sum_{n\le r}(n+1)q(n)$，其正测度的 Laplace 变换就是 $S(R)$。Karamata 定理给 $J(r)\sim C_0r^{2-p}/\Gamma(3-p)$。在 $[r,\lambda r]$ 与 $[r/\lambda,r]$ 分别将 $q(n)$ 与 $q(\lfloor r\rfloor)$ 比较，再除以相应的 $\sum(n+1)$。令 $\lambda\downarrow1$，由 $q$ 的轴向单调性得到常数 $(2-p)C_0/\Gamma(3-p)$。此处用的是 $q$ 的单调性，无需 $(n+1)q(n)$ 单调。[Karamata 定理](https://doi.org/10.1017/CBO9780511721434)

接用仓内原格 Yukawa 展开时，各方向的同一个 $A$ 随即由 (8) 给出。具体地，$G(x)=L(|x|)/(4\pi|x|)+O(|x|^{-2})$，$L$ 递减。在相邻两整数之间夹住 $L$，而 $p<2$ 使绝对余项为 $o(|x|^{-p})$。这一角向步骤沿用该稿所列复解析及支撑输入。(3)、(6) 和轴向的 (8) 不依赖它。[原格径向比较](../../critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

若已取得任意固定振幅纯幂，红外界与 Duminil-Copin–Panis 定理 1.3 给 $1\le p\le3/2$。若同时采用邻单元的折叠壳结论 $B_R/\log R\to\infty$，则 $p=3/2$ 也被排除，因为此幂律由 MMS 给 $B_R=O(\log R)$。所以在该稿的证明状态下，达到主目标即能给出严格阶段界。[折叠壳估计 (7)](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

## 通过亚临界改键检验严格指数

有一个适用于实际有限矩阵的单边试验。固定充分大的 $M$，令 $W=\lceil MR\rceil$。若对某个 $0<\eta<1$、$\delta>0$ 和无穷多个 $R$，
$$
 S_{W,\beta_c}(R)-S_{W,\beta_c-R^{-3/2-\eta}}(R)
       \ \ge\ \delta\, S_{W,\beta_c}(R),                       \tag{9}
$$
则 $p_*\le 3/2-\eta/2$。试验比较同一截面、同一磁点的两个矩阵，只改真实耦合。

证明中先取 $r=\lfloor R\rfloor$。Duminil-Copin–Panis 的下界及 MMS 给 $q(r)\ge c/[r J(r)]$。分母里的 $\chi_{4r}\le CrJ(4r)$、$J(4r)\le C J(r)$ 均由壳求和和 $q$ 单调得到。又有 $J(r)\ge cr^2 q(r)$，所以 $S(R)\ge cJ(r)\ge c'\sqrt R$。取 $M$ 使 (3) 的临界柱至少保留一半，$S_{W,\beta_c}(R)\ge c''\sqrt R$。将 (9) 代入 (6) 的加权和，得 $B^{\rm cyl}(W)\ge c_\delta R^\eta$。[原模型下界，定理 1.3 式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3)

若 $p_*>3/2-\eta/2$，可取 $3/2-\eta/2<p'<\min(p_*,3/2)$（若最小值等于 $3/2$ 仍取严格小于它）。MMS 给 $G(x)\le C(1+|x|_\infty)^{-p'}$。半径 $W$ 内用三维壳，之外用 $O(W^2)$ 的柱壳，由 $1<p'<3/2$ 得 $B^{\rm cyl}(W)\le C_{p'}W^{3-2p'}=o(R^\eta)$，矛盾。这给出了具体的幂次余量。尚无对该临界柱的跨温度响应下界 (9)。在 $p_*=3/2$ 分支，同一计算反而给相对损失至多 $R^{-\eta+o(1)}$。

(3) 解决了这条轨迹的返回费用，(8) 仍须一个实际矩阵的极限。横截面有 $(2W+1)^2$ 个格点，转移空间维数随其指数增长。下一步要控制随 $W$ 扩大的奇磁谱在 $1/R$ 附近的权重。一个能直接用于 (2) 的纵向多项式和对单层试探的定量限制见[磁点的变分试探](magnetic-trial.md)。

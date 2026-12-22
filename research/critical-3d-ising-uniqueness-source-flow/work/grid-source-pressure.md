# 格胞内消元对原磁源压力的误差

固定题面的无限临界零场自由态及共同归一化 $b_R=b(1/R)$，记

$$
 X_R(f)=b_R\sum_x f(x/R)\sigma_x,\qquad K_R(f)=\log E e^{X_R(f)},\qquad R\ge2.
$$

磁强吸收到非负实源 $f$ 中。取整数 $1\le\ell\le R$，令 $\mathcal G_\ell$ 由至少一个坐标属于 $\ell\mathbb Z$ 的全部网面自旋生成。给定网面，内部开格胞依真实的有限胞 Gibbs 规格相互独立。胞内源分别记为 $X_i$，网面源单独保留。定义

$$
 Y_R^\ell(f)=E[X_R(f)\mid\mathcal G_\ell],\qquad
 K_R^\ell(f)=\log E e^{Y_R^\ell(f)},\qquad
 c(R,\ell;f)=E\operatorname{Var}(X_R(f)\mid\mathcal G_\ell).
$$

网面条件化沿用[已有 Gibbs 格胞分解][cell]。以下在有限实格距上估计完整带源压力；常数仅依固定源，对固定有限族源及有界非负磁强一致。

## 格胞压力

令 $u=\ell/R,\ H(u)=u^{3/2}\sqrt{\log(2/u)}$。任意非负 Schwartz 源满足

$$
 \left|K_R(f)-K_R^\ell(f)-\tfrac12c(R,\ell;f)\right|\le C_f H(u). \tag{1}
$$

先取紧支源。置 $m_i=E[X_i\mid\mathcal G_\ell]$、$\sigma_i^2=E X_i^2$、$\theta=\sup_i\sigma_i^2$。零场 GKS、[原窗方差比较][base]及固定倍率磁化率界给

$$
 \sum_i\sigma_i^2\le E X_R(f)^2\le C_f,\qquad
 \theta\le C b_R^2\|f\|_\infty^2\ell^3\chi_{2\ell}\le C_f u^3.
$$

给定任一实际网面 $\eta$，再在第 $i$ 胞按 $sX_i$ 倾斜。[Ding–Song–Sun 推论 1.3][dss]逐对上界其连通协方差，右侧为同一有限胞在零外场和自由边界下的协方差，后者由 GKS 上界为无限原态的对应协方差。因此 $\operatorname{Var}_{\eta,s}X_i\le\sigma_i^2$ 对所有实 $s$ 成立。在任一这样的倾斜律下再积分方差界，中心变量均以 $\sigma_i^2$ 为次高斯方差参数。其绝对三阶中心矩至多 $C\sigma_i^3$。将胞对数配分函数从 $s=0$ 展开至 $s=1$，利用条件独立性，

$$
 \log E[e^{X_R(f)}\mid\mathcal G_\ell]
 =Y_R^\ell(f)+\tfrac12 V_\eta+\mathcal E_\eta,\qquad
 V_\eta=\sum_i\operatorname{Var}(X_i\mid\mathcal G_\ell),\qquad
 0\le V_\eta\le C_f,\qquad
 |\mathcal E_\eta|\le C\sum_i\sigma_i^3\le C_f\sqrt{\theta}. \tag{2}
$$

磁场重加权仍可能改变 $V_\eta$。令 $Q_{ij}=E X_iX_j$，由格点 Lebowitz 四点界（含重合点，见 [Gibbs 格胞稿式 (6)][cell]）有

$$
 \operatorname{Var}\Big(\sum_iX_i^2\Big)\le2\sum_{ij}Q_{ij}^2
 \le2\theta\sum_{ij}Q_{ij}\le C_f\theta.
$$

各 $m_i$ 是边界自旋的递增函数，因此成对关联，总协方差为
$\operatorname{Var}(\sum_i m_i)\le\operatorname{Var}(\sum_i X_i)\le C_f$。
取 $F_i(x)=\min(x^2,T^2\sigma_i^2)$。两个关联变量的 Lipschitz 函数的协方差绝对值至多为两 Lipschitz 常数乘原协方差：联合上尾减去边缘上尾乘积非负，其在两个阈值上的积分等于协方差，再分别以导数加权即可。由此

$$
 \operatorname{Var}\Big(\sum_iF_i(m_i)\Big)
 \le4T^2\theta\sum_{ij}\operatorname{Cov}(m_i,m_j)\le C_fT^2\theta.
$$

零场 [Ising 配对界][pair] 与条件 Jensen 给
$Ee^{s m_i}\le Ee^{sX_i}\le e^{s^2\sigma_i^2/2}$。积分尾概率，再用 $L^2$ 三角不等式，

$$
 \left\|\sum_i(m_i^2-F_i(m_i))\right\|_2
 \le C(1+T^2)e^{-cT^2}\sum_i\sigma_i^2 .
$$

取 $T=C_0\sqrt{\log(2/u)}$，其中 $C_0$ 充分大。由
$V_\eta=E[\sum_iX_i^2\mid\mathcal G_\ell]-\sum_i m_i^2$ 和条件 $L^2$ 压缩，得到

$$
 \|V_\eta-c(R,\ell;f)\|_2\le C_f H(u). \tag{3}
$$

最后 $Ee^{2Y_R^\ell(f)}\le Ee^{2X_R(f)}\le C_f$，且相应的一阶指数期望均至少为一。对 (2) 先取指数再取原期望，利用 $V_\eta$ 的确定上盖、(3) 和 Cauchy–Schwarz 代替随机二次项，再取对数即得 (1)。此论证允许 $c(R,\ell;f)$ 为常数量级。

任意非负 Schwartz 源可用逐渐增大的非负紧支截断逼近。上述常数经 $\sum_i\sigma_i^2\le E X_R(f)^2$ 及固定 $\|f\|_\infty$ 控制，由[共同的 Schwartz 窗估计][base]对所有截断一致。固定 $R$ 时格点系数绝对可和，因而 $X_R$、其预测、条件方差及指数期望均可取截断极限。此即 (1) 在原非紧支源上的陈述。

## 两个观察尺度上的磁源交互

对固定有限族 $f_a\ge0$，定义

$$
 I_R=K_R(\textstyle\sum_a f_a)-\sum_a K_R(f_a),\qquad
 I_R^\ell=K_R^\ell(\textstyle\sum_a f_a)-\sum_a K_R^\ell(f_a).
$$

只要每个开格胞至多碰到一枚源，条件独立性给
$c(R,\ell;\sum_a f_a)=\sum_a c(R,\ell;f_a)$。网面上的源已被条件化。宏观支撑间距为 $\delta>0$ 时，$\sqrt3\ell/R<\delta$ 即可。因此

$$
 |I_R-I_R^\ell|\le C H(\ell/R),\qquad
 |(I_R-I_S)-(I_R^\ell-I_S^\ell)|
 \le C[H(\ell/R)+H(\ell/S)]. \tag{4}
$$

第二式要求两端都满足分离条件，$R,S$ 的比值任意。两端可用同一张真实格网，也可分别取 $\ell_R/R,\ell_S/S\le\epsilon$，保留同阶的宏观分辨率。式 (4) 消去了胞内自旋给两个尺度的分离交互所带来的误差；剩余是零场网面预测的长程交互差。

在固定 $R$ 上，取宽度 $1,2,4,\ldots$ 的递减网面。宽度一时全部格点均在网面。用 (4) 在每步的两端分别比较同一个 $I_R$，再对几何级数求和，

$$
 \sum_{j\ge1:\ 2^j\le\epsilon R}
 |I_R^{2^j}-I_R^{2^{j-1}}|
 \le C\,\epsilon^{3/2}\sqrt{\log(2/\epsilon)}
 \quad(0<\sqrt3\epsilon<\delta). \tag{5}
$$

这是对实际网面消元的绝对预算。几何观察尺度 $R$ 的演化仍须控制。

## 重叠及原判据的范围

[分离弱磁源判据][separated]采用中心分离、支撑非紧的高斯窗，读数是相对零场的完整压力。式 (1) 直接适用；在比较 $R,S$ 的完整压力时须保留两端 $c(R,\ell;f)/2$ 的差。对重叠源的交互比较，还须加上明确的条件二次交叉项

$$
 I_R-I_R^\ell=
 \sum_{a<b}E\operatorname{Cov}(X_R(f_a),X_R(f_b)\mid\mathcal G_\ell)
 +O(H(\ell/R)). \tag{6}
$$

对非负源，右侧每个条件协方差非负。若高斯窗中心最小距离为 $D$，也可在每个中心外半径 $D/3$ 截断。截断窗在 $\sqrt3\ell/R<D/3$ 时满足 (4)。每个高斯尾由 $Ce^{-cD^2}$ 乘同中心的一个较宽高斯支配，因此实际及网面预测的对数压力截断误差均至多 $Ce^{-cD^2}$。这里比较指数时可用 Cauchy–Schwarz，所需尾的 $L^2$ 界与共同指数矩来自配对界和条件 Jensen；中心数、磁强和窗宽固定。拆出所有尾并应用条件协方差的 Cauchy–Schwarz，也得 (6) 的交叉项至多 $Ce^{-cD^2}$。固定高斯几何作精确比较时仍保留该项。式 (4)–(5) 单独不能给出未减单窗的完整压力在所有晚尺度上的收敛。

## 从同一参考窗校准全部高斯源

实际判据的源在任意有限距离都重叠。对它的完整压力，可以只观测网面预测，把 (1) 的二次项统一归入一枚参考窗。具体地，定义
$$
 \lambda_{R,\ell}=
 \frac{1-\operatorname{Var}Y_R^\ell(\psi)}{\int\psi^2}\ge0,\qquad
 \widetilde K_R^\ell(f)=K_R^\ell(f)+\tfrac12\lambda_{R,\ell}\int f^2.
$$
分子使用题面 $\operatorname{Var}X_R(\psi)=1$ 及条件方差分解。因此 $\widetilde K$ 恰是网面预测场加独立强度 $\lambda_{R,\ell}$ 的高斯白噪声后的压力。对每枚固定的非负 Schwartz 源，
$$
 |K_R(f)-\widetilde K_R^\ell(f)|\le C_f H(\ell/R).                         \tag{7}
$$
此处不需知道极限场的接触强度，$\lambda_{R,\ell}$ 随两个原尺度而变。

为证，令 $D_\ell(x,y)=E\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal G_\ell)$。它非负、对称、在同时平移 $\ell\mathbb Z^3$ 下不变，只在同一开胞内可以非零；DSS 给逐行和 $s_x=\sum_yD_\ell(x,y)\le C\chi_\ell$。记 $\bar s=\ell^{-3}\sum_{x\bmod\ell}s_x$，$\lambda^*=b_R^2R^3\bar s\le C$。对固定实 Schwartz $f,g$，以 $c(f,g)$ 简记其同一 $R,\ell$ 的平均条件协方差。对称化给出恒等式
$$
 c(f,g)= b_R^2\sum_x s_x f(x/R)g(x/R)
 -\tfrac12 b_R^2\sum_{x,y}D_\ell(x,y)
 [f(x/R)-f(y/R)][g(x/R)-g(y/R)] .
$$
第二项的绝对值至多 $C_{f,g}u^2$，因为 $|x-y|\le\sqrt3\,\ell$，用插值段上的梯度和一个可和快降包络求和，$b_R^2R^3\chi_\ell\le C$。对第一项按 $x\bmod\ell$ 拆开。移相格上 $u^3\sum_{k\in\mathbb Z^3}(fg)(uk+z)=\int fg+O_{f,g}(u^2)$，对相位 $z$ 一致，由 Poisson 求和及 Schwartz 衰减即得。于是
$$
 |c(f,g)-\lambda^*\langle f,g\rangle_{L^2}|\le C_{f,g}u^2.                 \tag{8}
$$
取 $f=g=\psi$ 即有 $|\lambda^*-\lambda_{R,\ell}|\le C u^2$。再将 (8) 用于一般 $f=g$ 的二次型，与 (1) 合并得 (7)。高斯窗的重叠在 $\int f^2$ 中按其真实值保留。对任何整数选取 $\ell(R)$ 满足 $1\le\ell(R)\le R,\ \ell(R)/R\to0$，原分离高斯窗判据中的每个完整压力都可以精确换成 $\widetilde K_R^{\ell(R)}$ 的 Cauchy 性。例如取 $\ell(R)=\lfloor R/\log(2+R)\rfloor$（至少取一），此时实际保留的格点密度至多 $3/\ell(R)$。完整的判据包括 $n=1$ 的单源压力。[(7) 所接的全场判据][separated]

## 两个晚尺度间的响应积分

在此节固定一张真实网 $\mathcal G_\ell$。对判据的任一正高斯平移有限和 $f$（含固定磁强）及 $R_0\ge\max(2,\ell)$，有
$$
 \int_{\log R_0}^{\infty}
 \left|\frac{d}{dt}\left[K_{e^t}(f)-\widetilde K_{e^t}^{\ell}(f)\right]\right|\,dt
 \ \le C_f(\ell/R_0)^{3/4}\log^{1/4}(2R_0/\ell).                         \tag{9}
$$
它控制原源尺度从 $R_0$ 走到任意大的 $S$ 时，积分中来自格胞内的部分，常数与网宽无关。允许先取任意大的 $R_0$ 再固定 $\ell\le R_0$。

写 $A f=-x\cdot\nabla f$，$k(t)=E[X_R(\psi)X_R(A\psi)]$，$g_f=Af-k(t)f$，则 $\partial_t X_R(f)=X_R(g_f)$ 且 $|k(t)|\le C$。网面保持固定，条件期望也按同式求导。先在 (1) 的准确二次项下记误差 $E_t(f)=K_R(f)-K_R^\ell(f)-c(f,f)/2$。$\partial_t E_t(f)$ 是固定 $R$ 的 $E_t(f+v g_f)$ 在 $v=0$ 的一阶方向导数。平移高斯满足 $Ag_y/g_y=|x|^2-x\cdot y\ge-|y|^2/4$，故对 $0\le v\le v_0(f)$ 扰动源仍非负，并有共同的 Schwartz 包络。(1) 对它们一致给 $|E_t(f+v g_f)|\le C_f H(u)$。关于 $v$ 的二阶导数也一致有界。两压力的二阶导数是倾斜方差，其指数分母至少为一，分子用 Cauchy–Schwarz、共同四矩及指数矩和条件 Jensen 上界；$c$ 本身是二次式。在 $v=0$ 用步长 $\min(v_0,\sqrt{H(u)})$ 的前向差分，得 $|\partial_t E_t(f)|\le C_f\sqrt{H(u)}$。原格求导可先对有限格和进行，再按快降包络取极限。

换成 $\lambda_{R,\ell}\|f\|_2^2$ 的导数只再付 $O_f(u^2)$。事实上 $\partial_t c(f,f)=2c(f,g_f)$，$\partial_t c(\psi,\psi)=2c(\psi,g_\psi)$。在 (8) 中两种测试均有一致的导数半范数；$\langle f,g_f\rangle=(3/2-k(t))\int f^2$，对 $\psi$ 也成立，故 $\lambda^*$ 的主项相消。最后沿 $u=\ell e^{-t}$ 积分 $\sqrt{H(u)}$ 得 (9)。尚缺的是同一张实际网的预测压力及上述参考窗校准量，合在一起从 $R_0$ 到 $S$ 的净变化是否趋零。单独比较两个都已收敛的切线内的预测，不能回答这个跨尺度问题。

[base]: ../input/foundation.md
[cell]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md
[pair]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/compactness-route.md
[dss]: https://arxiv.org/abs/2107.09243
[separated]: separated-source-pressure.md

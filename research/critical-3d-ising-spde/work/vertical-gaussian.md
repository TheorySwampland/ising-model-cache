# 竖键趋近临界耦合时的共同磁化与整层刷新

2026-11-30，作者推导。取[竖键研究](vertical-response.md)中的原临界自由态，$Y=a\cdot\sigma$，$a_i\ge0$，$\mu Y^2=1$，$d=3-\mu Y^4$。设 $F_i=(Ga)_i$，在有限支撑 $I=\{a_i>0\}$ 上取 $w_i=a_i/F_i$，$W=\operatorname{diag}w_i$。给两层最近邻自旋添加同位竖键 $\gamma w_i$，$0\le\gamma<1$，记 $r=1-\gamma$。在 $p_*<3/2$ 分支的严格二点记录上，若 $d\to0$ 且 $r/\sqrt d\to\infty$，真实配分函数与同协方差高斯两层的配分函数之比趋一。两枚磁化在其共同涨落尺度上有联合高斯逼近。进一步，在每条预定的 $\gamma_R\uparrow1$、$r_R/\sqrt{d_R}\to\infty$ 记录上，实际交替刷新整层的磁化过程都有平稳 Ornstein–Uhlenbeck 极限。

取该记录提供的固定 $p'<3/2$，写

$$
 E_R(\gamma)=d^{(3-p')/(3+p')}+r^{-1}d^{1-p'/3}+r^{-2}d. \tag{1}
$$

由于 $1-p'/3>1/2$，上述整个窗口中 $E_R(\gamma)\to0$。以下常数可依赖固定探针与严格记录的常数。

## 给两个普通磁源作 Wick 比较

记 $O=\sum_iw_i\sigma_i^1\sigma_i^2$，$Z_{\rm s}(h)=E_{\mu^{\otimes2}}\exp(\gamma O+h_1Y_1+h_2Y_2)$，其中 $h=(h_1,h_2)$。将相互独立的两份零场自旋替成两份 $N(0,G)$ 向量，定义 $Z_{\rm G}(h)$。在高斯参考中加入相同的双线性权与磁源后，每一层的协方差为

$$
 G_\gamma=W^{-1/2}T(I-\gamma^2T^2)^{-1}W^{-1/2},\qquad T=W^{1/2}GW^{1/2} .
$$

$u_i=\sqrt{a_iF_i}$ 是 $T$ 的单位 Perron 向量，$Tu=u$、$0\preceq T\preceq I$。两层的均值分别为 $F_iH_k$，$H_k=(h_k+\gamma h_{3-k})/(1-\gamma^2)$。特别地，

$$
 Z_{\rm G}(0)=\det(I-\gamma^2T^2)^{-1/2},\qquad
 \frac{Z_{\rm G}(h)}{Z_{\rm G}(0)}=
 \exp\!\left[\frac{h_1^2+2\gamma h_1h_2+h_2^2}{2(1-\gamma^2)}\right]. \tag{2}
$$

写 $q(i,j,k,l)=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0$。Aizenman 的 switching 不等式对任一偶数个带标号的自旋给出，Gaussian Wick 矩减自旋矩介于零与 $\tfrac32\sum_{B:\,|B|=4}q(i_B)\operatorname{Wick}_G(i_{B^c})$ 之间。原式用剩余自旋矩，普通 Wick 上盖给此版本。相同格点可重复标记；也可先把各次出现分别连接到原自旋的一枚铁磁叶子，在互异叶子上应用不等式，再令叶键耦合趋于无穷。奇数矩均为零。[Aizenman–Duminil-Copin，§6.3 式 (6.44)](https://arxiv.org/pdf/1912.07973)

在 $h_1,h_2\ge0$ 时逐项展开竖键及两个源。每层内全是普通自旋矩，故 $Z_{\rm G}-Z_{\rm s}$ 的各磁源幂级数系数均非负。把两层矩乘积的缺口上盖于每次只在一层给出四个缺口标记、另一层全取 Wick 的两项和。给每个已标记位置 $i$，它可以来自该层的普通源 $h_k a_i$ 或来自竖键 $\gamma w_i$；后者在另一层留下一个坐标 $x_i^{3-k}$。余下的全部竖键与磁源精确求和。因此以 $E_{\rm G;\gamma,h}$ 表示 (2) 所用耦合、倾斜后的高斯期望，有

$$
 0\le 1-\frac{Z_{\rm s}(h)}{Z_{\rm G}(h)}
 \le\frac{3}{2\,4!}\sum_{k=1,2}\sum_{i_1,\ldots,i_4} q(i_1,\ldots,i_4)
 E_{\rm G;\gamma,h}\prod_{j=1}^4
       (h_k a_{i_j}+\gamma w_{i_j}x_{i_j}^{3-k}). \tag{3}
$$

系数 $1/4!$ 把排序后的四个标记恢复为原展开中任选的四个位置；同点、竖键重复及源和竖键混合均在指数组合因子中。所有正系数级数可先逐阶再求和，高斯配分函数在 $\gamma<1$ 有限。零外场时 (3) 即 $3\gamma^4/(4!)$ 乘 $\sum q(i_1,\ldots,i_4)\prod w_{i_j}\operatorname{Wick}_{G_\gamma}(i_1,\ldots,i_4)$。固定 $R$ 时竖键与磁源支撑有限，上述矩不等式由有限自由盒通过原无限态的有限维联合分布传递。

## 严格二点记录支付四个标记

令 $h_R=\chi_R/R^3$。在探针支撑的差集，记录给 $G(i,j)\ge ch_R$、$G(i,j)\le C h_R[R/(1+|i-j|_\infty)]^{p'}$ 以及 $\sum_{|x|_\infty\le C_0R}G(x)^2\le CR^3h_R^2$。因此 $F_i\asymp\sqrt{h_R}$、$a_i\le C/(R^3\sqrt{h_R})$、$w_i\le C/\chi_R$，且 $\|Te_i\|_2^2=w_i\sum_jw_jG(i,j)^2\le C u_i^2$。用 $\|T\|\le1$，每个 $n\ge2$ 的 $(T^n)_{ij}$ 都介于零与 $Cu_i u_j$。展开 $G_\gamma$ 遂得

$$
 0\le G_\gamma(i,j)-G(i,j)\le C F_iF_j/(1-\gamma^2). \tag{4}
$$

记 $dQ=q(i,j,k,l)a_i a_j a_k a_l$ 为这四个标记的非归一化计数测度，$\int dQ=d$。置 $J_{ij}=G(i,j)/(F_iF_j)$。对 $0<\delta\le1$，若 $1+|i-j|_\infty>\delta R$ 则 $J_{ij}\le C\delta^{-p'}$，而近区有 $\sum_{ij:\,1+|i-j|_\infty\le\delta R}a_i a_jG(i,j)\le C\delta^{3-p'}$，因为二点上包络的格点壳和至多 $Ch_R R^3\delta^{3-p'}$。当 $\delta R<1$ 近区为空。

四点换源给交叉上界 $q(i,j,k,l)\le2G(i,k)G(j,l)$，各标记重复也成立。在 $\int J_{ij}\,dQ$ 的近区先求和 $k,l$，代价至多上述近区磁化方差的两倍。在 $\int J_{ij}J_{kl}\,dQ$ 中，若 $i,j$ 接近，使用同一交叉上界后得到至多 $2\sum_{ij:\,\mathrm{near}} T_{ij}(T^3)_{ji}\le C\sum_{ij:\,\mathrm{near}}a_i a_jG(i,j)$。$k,l$ 接近时对称处理，两个指定对都远时只用总质量 $d$。这样分别优化 $\delta=d^{1/3}$ 与 $\delta=d^{1/(3+p')}$ 即有

$$
 \int J_{ij}\,dQ\le C d^{1-p'/3},\qquad
 \int J_{ij}J_{kl}\,dQ\le C d^{(3-p')/(3+p')}. \tag{5}
$$

在每个固定大尺度可取 $d\le1$，较大的缺口由扩大常数覆盖。[严格记录的平方泡与四点换源](response-intersection.md) · [竖键的 Perron 归一化](vertical-response.md)

对 (3) 作 Gaussian Wick 展开。每个标记的均值是 $h_k a_i+\gamma w_iF_iH_{3-k}=a_iH_k$；每个中心化配对的协方差是 $\gamma^2 a_i a_j G_\gamma(i,j)/(F_iF_j)$。由 (4)–(5) 可将 $G_\gamma/(F_iF_j)$ 上盖于 $J+C/r$。若 $0\le h_k\le L\sqrt{1-\gamma^2}$，则 $H_k^2\le C_L/r$。四个均值贡献至多 $C_Ld/r^2$，一个配对贡献至多 $C_L(d^{1-p'/3}/r+d/r^2)$，两个配对的贡献至多 $C E_R(\gamma)$。故

$$
 0\le1-Z_{\rm s}(0)/Z_{\rm G}(0)\le CE_R(\gamma),\qquad
 0\le1-Z_{\rm s}(h)/Z_{\rm G}(h)\le C_L E_R(\gamma). \tag{6}
$$

## 归一化磁化及差模方差

记 $s=\sqrt{1-\gamma^2}$，$\langle\cdot\rangle_\gamma$ 为实际的两层平衡态。当 $E_R$ 足够小时，任取固定 $L$，对全部复 $|z_1|,|z_2|\le L$ 有

$$
 \left|\left\langle e^{s z_1Y_1+s z_2Y_2}\right\rangle_\gamma
 -\exp[(z_1^2+2\gamma z_1z_2+z_2^2)/2]\right|
 \le C_L E_R(\gamma). \tag{7}
$$

事实上 $|Z_{\rm G}(sz)-Z_{\rm s}(sz)|$ 至多等于在 $s|z|$ 的实非负差，(2) 处 $Z_{\rm G}(s|z|)/Z_{\rm G}(0)\le e^{2L^2}$，再由 (6) 处理分母。Cauchy 估计将 (7) 传给任意固定联合矩。对 $\gamma_R\to\gamma_0\in[0,1]$，$(sY_1,sY_2)$ 因而趋于单位方差、相关系数 $\gamma_0$ 的高斯对。共同磁化 $\sqrt{(1-\gamma)/2}(Y_1+Y_2)$ 沿整个窗口趋于标准正态，所有固定矩同时收敛。

未重标的差模方差可以获得绝对误差。令 $V=\langle Y_1^2\rangle_\gamma$，$\tau$ 表示另一层在探针支撑上的自旋，$m(\tau)=\langle Y_1\mid\tau\rangle_\gamma$，$v(\tau)=\operatorname{Var}_\gamma(Y_1\mid\tau)$，$g(\tau)=\gamma Y(\tau)-m(\tau)$。给定 $\tau$ 的第一层是原单层施外场 $\gamma w_i\tau_i$。任一背景实场下的自旋二点截断相关介于零和 $G$ 之间，故 $v(\tau)\le1$，$m$ 随每个自旋递增，且翻转第 $i$ 点的增量至多 $2\gamma w_i F_i=2\gamma a_i$。因此 $g$ 也递增。两函数皆为奇函数，且在 FKG 平稳边际上 $\langle mg\rangle\ge0$。写 $e=1-(1-\gamma^2)V$，则

$$
 0\le 2\langle mg\rangle+\langle g^2\rangle
 =\gamma^2V-\langle m^2\rangle
 =\langle v\rangle-(1-\gamma^2)V\le e\le C E_R(\gamma). \tag{8}
$$

最后上界来自 (7) 的二阶导数。特别地 $\langle 1-v\rangle\le e$、$\gamma\langle Yg\rangle=\langle mg\rangle+\langle g^2\rangle\le e$。因 $\langle Y_1Y_2\rangle=\gamma V-\langle Yg\rangle$，对 $\gamma\ge1/2$ 有

$$
 0\le\gamma-\mathrm{Corr}_\gamma(Y_1,Y_2)\le C(1-\gamma)E_R(\gamma),\qquad
 \left|\tfrac12\langle(Y_1-Y_2)^2\rangle_\gamma-\frac1{1+\gamma}\right|
 \le C E_R(\gamma). \tag{9}
$$

此处第二项等于比较 $(1-\gamma)V+\langle Yg\rangle$ 与 $(1+\gamma)^{-1}$。$0\le\gamma\le1/2$ 时 (7) 的二阶导数给相同量级，相关系数的上界方向仍由 $\langle Yg\rangle\ge0$ 给出。在 $r\to0$ 时，(9) 分辨了 $1-\mathrm{Corr}$ 的首项 $r$ 以及两层之差不发散的实际方差。[任意实场下的二点比较，Ding–Song–Sun 推论 1.3](https://arxiv.org/abs/2107.09243) · [竖键条件均值的坐标差分](vertical-screen.md)

## 在整个窗口上交替刷新两层

每一步冻结上一次的整层自旋，在由它给定的真实竖场中重抽下一整层。相邻两步服从上述两层平衡态。测量只需探针支撑 $I$ 上的构形，其条件核 $P$ 是有限状态、严格正、平稳可逆的 Markov 核。事实上在 $I$ 上，以单层边际为基准，平稳联合密度正比于 $e^{\gamma\sum_{i\in I} w_i\tau_i\sigma_i}$，左右互换对称。单层 FKG 与场的单调性使 $P$ 保持递增函数，平稳边际同样 FKG。以下内积取这个边际，$PY=m$，所以 $g=(\gamma-P)Y$。

即使更新步数增长，条件均值残差的累积仍可控制。由 $g,Y$ 均奇且递增，$\langle g,P^k g\rangle,\langle g,P^kY\rangle\ge0$。对每个 $n\ge0$，

$$
 0\le\sum_{k=0}^{n}\langle g,P^kg\rangle
 =\gamma\langle g,Y\rangle-\langle g,P^{n+1}Y\rangle
    -(1-\gamma)\sum_{k=1}^n\langle g,P^kY\rangle\le e. \tag{10}
$$

于是中心化子空间上的 $f=(I-P)^{-1}g$ 满足 $\langle f,(I-P)f\rangle\le e$。可逆性还给平稳链 $\tau_j$ 的最大不等式

$$
 E\max_{k\le n}\left|\sum_{j=0}^{k-1}g(\tau_j)\right|^2\le C n e . \tag{11}
$$

具体地，在每条相邻边上正走取鞅差 $f(\tau_{j+1})-Pf(\tau_j)$，逆走取 $f(\tau_j)-Pf(\tau_{j+1})$。两者之和是 $g(\tau_j)+g(\tau_{j+1})$。逆走的任一前缀可作整条逆走鞅减其逆向前缀。两边 Doob 不等式付 $Cn\langle f,(I-P^2)f\rangle\le 2Cn e$，两个端点的最大平方至多 $C(n+1)\langle g^2\rangle$，即得 (11)。

现在沿任一预定的 $\gamma_R\uparrow1$ 且 $r_R/\sqrt{d_R}\to\infty$ 序列，从两层平衡态开始，令 $Y_j=Y(\tau_j)$。在每个固定有界时间区间的 Skorokhod 空间，

$$
       s_R Y_{\lfloor t/r_R\rfloor}\ \Longrightarrow\ Z_t,
       \qquad dZ_t=-Z_t\,dt+\sqrt2\,dB_t,\qquad Z_0\sim N(0,1). \tag{12}
$$

证明中以 $\eta_{j+1}=Y_{j+1}-PY(\tau_j)$ 为真实鞅差，其条件方差是 $v(\tau_j)$。给定任一上一层，普通实场再加任意倍的 $a$ 后，$Y$ 方差仍至多一，故 $\eta_{j+1}$ 条件次高斯，鞅阵列满足 Lindeberg 条件。由 (8) 与平稳性，至时间 $L/r$ 累积的可预报方差经 $s^2$ 缩放后与 $s^2\lfloor t/r\rfloor$ 的一致误差期望至多 $C_L e$。而 $s^2/r=1+\gamma\to2$。鞅泛函中心极限定理使缩放的创新部分收敛到 $\sqrt2 B$，连同 (7) 的高斯初值联合收敛。独立性也可由极限鞅刻画得到，用含起点的有界过去函数测试鞅与平方鞅，条件次高斯保证矩传递，故极限 Brown 运动相对于带初值的滤过仍为 Brown 运动。[Rebolledo，局部鞅的泛函中心极限定理](https://doi.org/10.1007/BF00587353)

递推的剩余两项是 $-r sY_j$ 与 $-s g(\tau_j)$。由 (11)，后者累积至 $L/r$ 的最大平方期望至多 $C_L e=o(1)$。因而递推是由上述鞅驱动的线性 Euler 方程加一个一致趋零的累积输入；离散分部求和或 Grönwall 使其极限满足 (12)。时钟计数的是完整条件刷新次数。在固定 $R$，这些刷新可用有限自由盒内足够多的逐点热浴更新逼近；(12) 未给出在临界竖场中的统一逐点刷新时间。[固定耦合的刷新过程及显微实现](layer-refresh.md)

这个刷新核的**整份谱隙**也能确定首项。在任意有限探针支撑 $I$ 上给构形赋予加权距离 $d_a(\tau,\tau')=\sum_{i\in I}a_i|\tau_i-\tau_i'|$。对只差一枚自旋的有序输入，真实条件 Gibbs 分布由场的单调性容许有序耦合。在这个耦合中，两个输出距离的期望恰为 $m(\tau')-m(\tau)\le\gamma d_a(\tau,\tau')$。沿坐标路径求和，任一函数 $f$ 都有 $\operatorname{Lip}_a(Pf)\le\gamma\operatorname{Lip}_a(f)$。因此全部非常数特征值的模至多 $\gamma$，这一上界对任何有限 $R$ 和 $0\le\gamma<1$ 成立。核又是正半定的，因为相对于两份单层边际的平稳联合密度正比于 $\exp[\gamma\langle W^{1/2}\tau,W^{1/2}\sigma\rangle]$，每个幂次都是张量内积核。记 $\rho=\langle Y,PY\rangle/V$，变分下界及 (9) 得

$$
        r\le \operatorname{gap}(P)\le 1-\rho\le r[1+C E_R(\gamma)] . \tag{13}
$$

归一化磁化谱测度支撑在 $[0,\gamma]$，其一次矩是 $\rho$。对 $n\ge1$ 用 Jensen 得 $\rho^n\le\langle Y,P^nY\rangle/V\le\gamma^n$。故 $r\sum_{n\ge0}\langle Y,P^nY\rangle/V$ 介于 $r/(1-\rho)$ 和一之间；它在同一窗口趋一，包含任意长的时间尾。

所有结论以单层 Binder 缺口趋零为假设，(6)–(12) 给出这个假设对可在两层原系统实施的静态和动力实验的必要预测。$1-\gamma\asymp\sqrt d$ 时 (1) 中最后一项为常数，已有的临界幅度界仍适用，但这里的 Gaussian 误差尚未消失。要证明原非高斯子列，仍需独立的双层估计与这些预测矛盾，或直接在单层建立缺口正下界。

# 自由圆柱低能态的局部热读数与相对熵

取三维最近邻零场临界 Ising 的有限自由横截面 $\Gamma$，$T=e^{-H}$ 为最大本征值归一到一的对称转移，$\Omega>0$ 为单位真空，$P_\Gamma(n)=\operatorname{Tr} T^n$。下列估计对横截面的形状及能带的重数一致。有限自由管中，可以用给定一端自旋后的条件读数，替换三份独立原模型各自的一枚热读数。三个替换误差同时出现的项，在任何归一低能态上至多为 $O(R^{-3})$。另在 $p_*=3/2$ 分支，任意 $R^{3/2-\epsilon}$ 枚真实自旋对低能态标签的总可见信息趋于零。

## 一份真正路径记录的单端条件期望

原真空切片的平稳律为 $\pi(s)=\Omega(s)^2$，一步 Markov 核为 $p(s,t)=T(s,t)\Omega(t)/\Omega(s)$。令 $b(S_0,\ldots,S_m)$ 为有界实记录，关于这 $m$ 个时间步的反射对称。写
$$
 K_b(s,t)=T^m(s,t)\,E[b\mid S_0=s,S_m=t],\qquad
 D_b(s,s)=E[b\mid S_0=s],\qquad Q_b=D_b-K_b .
$$
例如 $m=1$ 可取普通原时间键满足的事件 $b=(1+S_{0,x}S_{1,x})/2$。$D_b$ 是原真空路径实际条件分布的平均，可以用同一起始整层续抽一条普通路径读出。对任意复向量 $\psi$，写 $f(s)=\psi(s)/\Omega(s)$。反射平稳路径给
$$
 \langle\psi,Q_b\psi\rangle
     =\tfrac12 E\!\left[b\,|f(S_0)-f(S_m)|^2\right],\qquad
 -\|b\|_\infty(I-T^m)\ \le Q_b\le \|b\|_\infty(I-T^m).             \tag{1}
$$
确实平方中两个端点项各等于 $\langle\psi,D_b\psi\rangle$，交项是实对称插入 $K_b$ 的二次型。$b\ge0$ 时 $Q_b\ge0$。此外 $Q_b\Omega=0$，由起端条件期望直接得到。

取 $j$ 份真正独立的圆柱，$H_{\rm tot}=\sum_i H_i$，$\Pi_A=\mathbf1_{[0,A/R]}(H_{\rm tot})$。允许测量前的密度矩阵在这些低能自由度之间纠缠。对相同的时间宽 $m$，
$$
 \left\|\Pi_A\Big(\bigotimes_{i=1}^j Q_{b_i}\Big)\Pi_A\right\|
 \le \left[1-e^{-mA/(jR)}\right]^j\prod_i\|b_i\|_\infty .          \tag{2}
$$
由 (1) 在 $I-T^m$ 的支撑中写 $Q_b=(I-T^m)^{1/2}C_b(I-T^m)^{1/2}$，$\|C_b\|\le\|b\|_\infty$。各份张量积后，端部的能量因子与 $\Pi_A$ 对易；在 $\sum E_i\le A/R$ 上，$\prod_i(1-e^{-mE_i})$ 的最大值在均分时取得。这证明 (2)。若 $b_i$ 均非负，整个八项交错差 $\bigotimes_{i=1}^3(D_{b_i}-K_{b_i})$ 也半正定。任何一份为真空时此差恰为零。

若一个候选首阶单位是 $d_R=R^{-p+o(1)}$、$p<3$，固定 $m,A$ 后，(2) 的三份项为 $o(d_R)$。两份项在 $p<2$ 时即为 $o(d_R)$。这里可取能带内任一归一向量或密度矩阵，也可用于两归一向量的矩阵元。以其它制备向量测试时应乘回两者的范数。原三份制备的投影态在严格记录下可有发散的平方范数，且该制备中的两条软磁腿没有被 (2) 替换。原碰撞下界所需的是三份整分量的联合几何事件。[三份原模型的热制备及其谱质量 (8)](two-site-thermal-collision.md#两枚未拼合热响应共同占据的原转移能窗) · [三条磁腿候选的硬带抵消](relay-chain-hard-pair.md#原正负硬谱必各自积累无界预算)

## 普通周期热态与小自由截面

设 $q(r)=\langle\sigma_0\sigma_{re_1}\rangle_{\beta_c}\le C_s(1+r)^{-s}$，$1<s<3/2$。则对 $n\ge3$ 有
$$
 \log P_\Gamma(n)\le C_s|\Gamma|\, n^{1-2s},\qquad
 \operatorname{gap}(H_\Gamma)\ge c_s|\Gamma|^{-1/(2s-1)} .          \tag{3}
$$
对于 $s<p_*=\liminf[-\log q(r)]/\log r$ 可直接使用此包络。(3) 推广了原绕圈估计在正则变化两点下的压强界。说明删去正则性的一步。亚临界磁化率记 $\chi$，bubble 为 $B_\beta$。分 $\{|z|\le l\}$ 及其余点，在后者用 MMS 及临界包络支付一腿，得 $B_\beta\le C_s(l^{3-2s}+l^{-s}\chi)$。对二进 $l$ 在 $\chi\in[l^{3-s},(2l)^{3-s}]$ 的段，Aizenman–Fernández 微分界 $d\beta/d\chi\le C(1+B_\beta)/\chi^2$ 给整段宽度 $C_s l^{-s}$。近临界的冷却参数 $u$ 由 $\tanh\beta(u)=e^{-u}\tanh\beta_c$ 定义，$du$ 与 $|d\beta|$ 可比。用 $q_\beta(r)\le C_s\min(r^{-s},\chi/r^3)$，各段对积分的总费用至多
$$
 C_s r^{-3}\!\sum_{l\le r} l^{3-2s}
        + C_s r^{-s}\!\sum_{l>r}l^{-s}\le C_s' r^{-2s}.
$$
远冷侧的固定亚临界指数界及大 $u$ 高温路径和照原证明。把此积分用于二重覆盖所有反足像 $|2k+1|n$ 的原式，即得 (3) 首式。取 $n_0=\lceil C_s'|\Gamma|^{1/(2s-1)}\rceil$ 使 $P_\Gamma(n_0)-1<1/2$，使用 $e^{-n_0\operatorname{gap}}\le P_\Gamma(n_0)-1$，并对余项再演化 $n-n_0$ 步，得到次式以及 $P_\Gamma(n)-1\le C_s\exp[-c_s n/|\Gamma|^{1/(2s-1)}]$ 对 $n\ge n_0$ 成立。因此边长 $W=o(R^{s-1/2})$ 的自由方管在任何固定 $RH\le A$ 窗中最终只剩真空。$p_*=3/2$ 时包括一切 $W=O(R^{1-\epsilon})$。[真实冷却积分与二重覆盖 (4)、(7)、(8)](film-pressure-bound.md) · [原磁化率的微分估计及三维包络 (3)](critical-field-alternative.md#从零场空间包络得到外场上界)

普通周期热态 $\rho_n=T^n/P_\Gamma(n)$ 包含全部本征态。由 (1)，
$$
 |\operatorname{Tr}\rho_n Q_b|
 \le\|b\|_\infty\frac{P_\Gamma(n)-P_\Gamma(n+m)}{P_\Gamma(n)}
 \le C_s\|b\|_\infty m|\Gamma|n^{-2s}.                              \tag{4}
$$
确实 $1-e^{-mH}\le mH$，而 $\log P_\Gamma$ 的凸性给 $\operatorname{Tr}\rho_n H\le (2/n)\log P_\Gamma(n/2)$；(3) 用最近的较小整数即可。原周期读数的归一可直接写出。置 $r_n=P_\Gamma(n+m)/P_\Gamma(n)$，则 $\operatorname{Tr}\rho_n K_b=r_n E_{n+m} b$，而 $\operatorname{Tr}\rho_n D_b=E_n[E_\Omega(b\mid S_0)]$，其中下标为真实周期。故两份各归一到一的普通实验均值差也至多 $2\|b\|_\infty(1-r_n)$。在 $j$ 份普通独立热态上的混合差是各均值差的乘积，对这两种周期归一都可用。若 $n\asymp R$、$|\Gamma|\le C R^2$、$p_*=3/2$，固定 $m$ 的三份差为 $O_\eta(R^{-3+\eta})$，任意 $\eta>0$ 均可。这一估计已经包括所有未作能带筛选的热态。更一般在达到 $p_*>6/5$ 的记录上，对任一数列 $d_R=R^{-p_*+o(1)}$，三份差为 $o(d_R)$；只须选 $s<p_*$ 使 $6(s-1)>p_*$。

## 一张原格报告可以读到多少内部态信息

固定 $A$。令 $\rho$ 为任意满足 $\rho=\mathbf1_{[0,A/R]}(H)\rho\mathbf1_{[0,A/R]}(H)$ 的密度矩阵。在同一真实空间切片依次读取 $k$ 枚自旋，下一站可以取决于此前的报告；抽签可在两边共用。记 $\mu_\rho,\mu_\Omega$ 为这份完整报告在 $\rho$ 和真空中的律。令 $m^+(r)$ 为普通全格加号边界半径 $r$ 的中心磁化。对每个 $\ell\ge4$，二阶 Rényi 相对熵满足
$$
 D_2(\mu_\rho\Vert\mu_\Omega)
   \le 4A\ell/R+C_{\beta_c} k\,m^+(\lfloor\ell/2\rfloor)^2 .       \tag{5}
$$
站点可以相距任意远，常数与横截面、态秩和选点法无关。只要求选点法在不同未知态标签上相同。

证明中置 $Z=\operatorname{Tr}(\rho T^{-2\ell})\le e^{2A\ell/R}$、$\tau=T^{-\ell}\rho T^{-\ell}/Z$。对任一报告事件 $E$，取 $b=\mathbf1_E$ 作用在 $2\ell$ 步路径的中央层。则 $K_b=T^\ell\mathbf1_E T^\ell$。由 (1) 的正号，
$$
            \mu_\rho(E)=Z\operatorname{Tr}(\tau K_b)
                   \le Z\operatorname{Tr}(\tau D_b)=Z\nu(E).       \tag{6}
$$
$\nu$ 是正的原 Gibbs 路径律，以归一密度 $\tau(S_0,S_0)/\pi(S_0)$ 在起端取权。若报告带独立抽签，先固定抽签再共同平均。

对给定已揭历史，若下一站还未揭，围绕它取半径 $\lfloor\ell/2\rfloor$ 的盒，保留 $\Gamma$ 外缘的自由条件。在 $\nu$ 及真空两种律中，揭该盒外数据后，盒内都是原铁磁 Gibbs 律；已钉的共同报告可删去该站，并在邻居上留下确定的同一外场。给任意其它边界配置，FKG 将下一枚条件磁化夹在该盒最正、最负边界之间。Ding–Song–Sun 允许为上盖两极之差而移去全部已钉外场。再把空洞和横侧缺去的铁磁键补回，用 GKS 将零场的正边界中心磁化上盖于全盒 $m^+(\lfloor\ell/2\rfloor)$，调整一格的边界约定只改常数或半径一格。两种外部的条件混合仍在同一区间内。因此相同历史下，下一枚为正的两种概率 $u,v$ 之差至多 $C m^+(\lfloor\ell/2\rfloor)$。有限能量还给 $v(1-v)\ge c_\beta>0$；重复查询可直接略去。[Ding–Song–Sun，定理 1.1](https://arxiv.org/html/2107.09243v3#S1)

单枚条件似然比在真空下的二次矩为 $1+(u-v)^2/[v(1-v)]$。逐枚迭代，得 $\sum\nu^2/\mu_\Omega\le\exp(C_\beta k\,m^+(\lfloor\ell/2\rfloor)^2)$。(6) 对每个原子成立，以 $Z^2$ 支付两次便是 (5)。对没有能窗筛选的普通 $n$ 周热态，其切片测量正是周期 Gibbs 路径，直接在半径 $\lfloor n/4\rfloor$ 的局部盒逐枚应用同一证明，即有 $D_2(\mu_{\rho_n}\Vert\mu_\Omega)\le C_\beta k\,m^+(\lfloor n/4\rfloor)^2$（$n\ge8$）。

临界正边界磁化趋零，故任何固定 $k$ 在 $\ell\to\infty,\ell=o(R)$ 时给出趋零的报告相对熵。若 $p_*=3/2$，已有 $m^+(r)=r^{-3/4+o(1)}$；取 $\ell=\lfloor R^{1-\delta}\rfloor$、$0<3\delta/2<\epsilon$，即使 $k\le R^{3/2-\epsilon}$，(5) 也趋零。这对任意大小的低能态族及任何先验都给标签与报告之间 $o(1)$ 的互信息，因为该互信息至多是各条件报告相对同一真空的通常相对熵的先验平均。固定个数的真实近邻空间热键报告可先读出其各自两端。对于时间键，(1)–(4) 直接使用相邻两时间层的原插入。[临界加号态的零磁化](https://arxiv.org/abs/1311.1937) · [端点分支的正边界磁化 (1)](critical-field-alternative.md)

固定宏观宽比 $|\Gamma|\asymp R^2$ 时，(3) 只给 $\log\operatorname{rank}\mathbf1_{[0,A/R]}(H)\le A+\log P_\Gamma(R)\le A+C_s R^{3-2s}$。即使在 $p_*=3/2$ 能取任意小的正幂，这个上界仍容许热态数发散。(5) 约束实际自旋查询能分辨的态标签，(2) 与 (4) 约束三份条件化的混合差。单份和两份的条件读数、对整层软磁和的联合读出以及原三组记录的相遇仍可承载四点首阶。上述结论尚未给出同尺度 Binder 正下界。

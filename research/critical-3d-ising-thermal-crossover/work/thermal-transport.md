# 相邻有源电流的接通使有限盒热导数趋小

记 $t=\beta_c-\beta$、$u_k=\sum_{Q_k}G_c(0,x)$、$Q_k=[-k,k]^3\cap\mathbb Z^3$。设 $p_*=3/2$。在边长与 $k$ 成固定比例的自由盒 $\Lambda$，令 $S_\Lambda=\sum_{x\in\Lambda}\sigma_x$。沿任意 $k\to\infty$、$\gamma\uparrow\beta_c$（允许 $\gamma=\beta_c$），
$$
 \frac{\partial_\gamma \operatorname{Var}_{\Lambda,\gamma} S_\Lambda}
      {k^3u_k^2}\ \longrightarrow\ 0 .                                \tag{1}
$$
仅需 $t u_k=O(1)$，临界和热侧原无限格自旋场在 $k$ 尺度的全部定阶混合矩之差就趋零，归一化均取 $(k^3u_k)^{-1/2}$。此前矩相同的充分条件为 $t u_k=o(1)$。此结论包括临界场的二点形状，无需预设极限为高斯。[有限外盒和着色耦合](thermal-box.md)

## 有限盒内的电流柱事件

记 $C_\gamma^\Lambda(S)=\langle\sigma_S\rangle_{\Lambda,\gamma}$，$Z_{\Lambda,\gamma}^S$ 是源为 $S$ 的电流权重和。对固定有限键集 $E\subset\Lambda$，规定其各边重数为 $m=(m_e)$。将这些边从配分函数中抽出，恰有
$$
 C^\Lambda_\gamma(S)\,P_{\Lambda,\gamma}^S(n|_E=m)
  = \prod_{e\in E}\frac{\gamma^{m_e}}{m_e!}\;
    a_{\Lambda,\gamma}(E)\,
    C^{\Lambda\setminus E}_\gamma(S\triangle\partial m),
 \qquad
 a_{\Lambda,\gamma}(E)=\frac{Z_{\Lambda\setminus E,\gamma}^\emptyset}
                              {Z_{\Lambda,\gamma}^\emptyset}.            \tag{2}
$$
$\partial m$ 为奇度顶点集。用 $\gamma\le\beta_c$ 及删边图的 GKS，(2) 不超过无限临界图的同一左端乘 $a_{\Lambda,\gamma}(E)/a_{\infty,c}(E)$。无限式可在更大自由盒先证再耗尽。对固定形状的 $E$，当它到边界的距离及 $k$ 趋于无穷、$\gamma\to\beta_c$ 时，这个因子趋于一，与指定的重数和源集无关。事实上 $a_{\Lambda,\gamma}(E)=\langle e^{-\gamma\sum_{ij\in E}\sigma_i\sigma_j}\rangle_{\Lambda,\gamma}$，是有限多个局部偶自旋矩的连续线性组合。各个矩夹在充分大固定自由内盒、固定较低温度参数的值与无限临界值之间，先提高温度参数再耗尽内盒即可。分母为固定正数。故乘两份独立的 (2)，逐配置相加，可以比较两股电流在 $E$ 中的任意事件，包括不接通事件。

取相邻根 $i,j$。精确临界的两份有源电流在远端趋于无穷的局部极限中，$i,j$ 几乎必然在实际并图中相接。这里 $p_*=3/2>1$ 满足该局部见证定理的轴衰减条件。因此任给 $\eta>0$，可先固定一个含 $i,j$ 的键盒 $E$，使两端 $b,d$ 都离根充分远时，临界电流律 $P_c^{ib,jd}$ 在 $E$ 内未见接通的概率至多 $\eta$。盒的形状、远端阈值只依赖 $\eta$ 和有限种键方向。[临界相邻根的有限接通见证](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)

在自由图的实际换源公式中，
$\operatorname{Cov}(\sigma_b\sigma_d,\sigma_i\sigma_j)$
等于两种配对 $ib,jd$ 与 $id,jb$ 的两点乘积各乘其根分离概率再相加。这来自四点 Ursell 函数在每种配对下均为负二倍两点乘积乘接通概率。全图分离必在局部 $E$ 也未接通。由 (2) 对未归一化两股电流直接比较，若 $i$ 到外盒边界的距离趋于无穷、$b,d$ 到该键的距离也趋于无穷，上式至多为
$$
 o(1)\,[G_c(b-i)G_c(d-j)+G_c(d-i)G_c(b-j)].                          \tag{3}
$$
确切地，先选 $E$ 再令各距离增大，所得上极限因子至多为 $\eta$，最后令 $\eta\downarrow0$。这一步无需有限盒两点与全格两点的比值下盖。其余标签（含重合）均可用 Lebowitz 的同一上盖、系数取一。

将 (3) 对 $b,d$ 与物理边 $ij$ 求和就得到 (1)。具体地，设 $l=\lfloor\sqrt k\rfloor$ 作边界层厚度，单个 $i$ 的临界两腿行和乘积至多 $C_M u_k^2$，故边界层总费用除以 $k^3u_k^2$ 为 $O_M(k^{-1/2})$。对端点贴键的项，选任意 $l_k\uparrow\infty$ 使 $u_{l_k+2}=o(u_k)$；这可由 $u_k\to\infty$ 缓慢选取。一个端点到键小于 $l_k$ 时，总费用比至多 $C_M u_{l_k+2}/u_k=o(1)$。其余全部项均有 (3) 的一致消失系数。这里仅用固定倍数 MMS 比较 $u_{Mk}\le C_M u_k$。热导数是这些非负热协方差之和。

还可把 (1) 加强成包括盒边界根在内的一致行和界，
$$
 \max_{b\in\Lambda}\partial_\gamma\sum_{d\in\Lambda}
             G^\Lambda_\gamma(b,d)=o_M(u_k^2).                         \tag{1a}
$$
取整数 $l\uparrow\infty$ 足够慢，使 $u_{10l^2}=o(u_k)$。对任意固定的 $b$，距某个盒面至多 $l$ 的 $i$ 在半径 $l^2$ 以内只需支付 $u_{10l^2}$。其外半径 $R$ 至 $2R$ 的二幂环内，这层至多有 $C R^2l$ 个点，各自的二点至多 $C u_{CMk}/R^3$，由 MMS 轴比较得出。对 $R\ge l^2$ 的这些环求和，至多支付 $C_M u_k/l$。因此所有边界键的一条 $b$ 腿之和为 $o_M(u_k)$，另一条 $d$ 腿的行和至多 $C_M u_k$。在其它键上，$b$ 或 $d$ 贴键至多 $l$ 的费用各至多 $C_M u_{l+2}u_k$，两端都远时应用 (3) 即得 (1a)。

## 恢复全格以及允许的温差

把尺度 $k$ 的固定支撑正测试放入自由外盒 $Q_{Mk}$。其有限温度的方差导数，由 GKS 至多为测试上确界平方乘 (1) 的整盒导数。在 $[\beta_c-t,\beta_c]$ 取上确界时，(1) 的联合极限仍成立。因此 $t u_k=O(1)$ 时，固定 $M$ 的自由盒方差损失为 $o_M(k^3u_k)$。临界无限格比自由外盒多出的方差，由六面镜像估计至多为 $C k^6 q_c(\lfloor Mk/2\rfloor)$（$M$ 充分大，$C$ 依赖测试支撑）。高温时恢复外盒的键只增加二点。由 [滑动红外上界与自由盒方差截取 (1)](../../critical-3d-ising-lorentzian/work/free-cylinder-variance.md)，$u_{Mk}\le C M^2 u_k$、$q_c(R)\le C u_R/R^3$，所以临界边界费用除以 $k^3u_k$ 至多为 $C/M$。在正则对数分支 $q_c(n)\asymp n^{-3/2}(1+\log n)^a$、$a\ge0$，其上极限至多为 $CM^{-3/2}$。先取热极限，再令 $M\to\infty$，全格方差差为 $o(k^3u_k)$。两个温度的单调 FK 着色耦合使非负测试和之差的均方等于方差差。用方差归一单位下的高斯矩上盖和极化，给出任一固定族有界紧支撑 Riemann 可积测试的全部混合矩之差趋零。对一般有符号测试，先分解为非负测试的差。

同样的比较还给出点态结果。在正则对数分支，$k\le|b-d|_\infty\le2k$ 的两点可放在边界距二者至少 $Mk/2$ 的自由盒中，$M\ge8$。对 $i$ 落在距 $b,d$ 其中之一 $k^{1/2}$ 内的和，用另一腿 $C u_k/k^3$ 的上盖，费用为 $o(u_k^2/k^3)$。边界层中的两腿均至多 $C u_k/k^3$。其余边用 (3)，两根完整腿在固定外盒上的卷积至多 $C_M u_k^2/k^3$，因为至少一条腿长于 $k/3$。时间积分和镜像比较遂给
$$
 \sup_{k\le|x|_\infty\le 2k}\big|1-G_{\beta_c-t}(0,x)/G_c(0,x)\big|
 \longrightarrow0\qquad (t u_k=O(1)).                               \tag{4}
$$
这里用到环中 $G_c(0,x)\gtrsim u_k/k^3$。因此还存在一个只依赖模型的 $L(k)\to\infty$，使 (4) 在 $0\le t u_k\le L(k)$ 上一致成立：对 $t u_k\le m$ 选其误差小于 $1/m$ 的尾起点，再令 $m$ 阶梯式增长。同样选择可覆盖每个整边长内盒的归一化方差差（以全部点对单调求和），从而兼顾上述全部固定测试的混合矩。此处不给 $L(k)$ 预设增长率。

## 全温区的实际首次转折

在正则对数分支上，写 $a_0(t)=t^{3/2}(1+\log(1/t))^a$，以 $f_c(b(t))=1/(72t)$ 定义 $b(t)$，$f_\gamma(h)=m_\gamma(h)/h$。对每个 $\varepsilon>0$ 和全部充分小的 $t$，
$$
 H_1(\beta_c-t)\le C_\varepsilon b(t)
           \big(1+b(t)/a_0(t)\big)^\varepsilon.                        \tag{5}
$$
特别地 $H_1/b(t)\le (1+\log(1/t))^{o(1)}$，这里的记法表示任意固定正幂最终都是上盖。相较于用两次临界读数的[逐温差界](bond-field.md)，(5) 中的低端尺度只用 $t$ 和临界二点对数幂。

固定一个可任意大的常数 $D_0$，取最小 $k$ 使 $u_k\ge D_0/t$。有 $u_k\asymp D_0/t$，可比常数不依赖 $D_0$。先固定 $D_0$ 再令 $t\downarrow0$，前述全格方差传递使 $\operatorname{Var}_\beta S_{Q_k}\asymp k^3u_k$，比较常数仍独立于 $D_0$，趋近阈值可依赖它。取 $v=(k^3u_k)^{-1/2}$。在实际盒自旋和上以 $e^{vS}$ 倾斜，$\langle S\sinh(vS)\rangle\ge v\operatorname{Var}S$，且 GHS 给 $\langle\cosh(vS)\rangle\le e^{v^2\operatorname{Var}S/2}$。恢复盒外场给
$$
 f_\beta(v)\ge c u_k\ge cD_0/t,\qquad
            v\asymp D_0^{-3/2}a_0(t).
$$
第二式使用 $\log k\asymp\log(1/t)$，对各固定 $D_0$ 的尾部可比常数统一。另一方面 $f_\beta(b(t))\le1/(72t)$，故 $v<b(t)$。取 $N=\lceil\log_2(b(t)/v)\rceil$，从 $2^{-N}b(t)$ 到 $b(t)$ 的差分总预算为至少 $(cD_0-1/72)/t$。某一项至少为此数除以 $N$。越过 $b(t)$ 的所有后继差分之和至多为 $1/(72t)$，所以在其后 $J=1+\lfloor 2N/(72cD_0-1)\rfloor$ 项内已有一项低至前述大差分的一半。两者间有一对相邻差分的下降至少 $c_{D_0}/(tN^2)$，见证场 $w$ 介于 $v/2$ 与 $2^J b(t)$，真实首次下降 $H_1\le w$。先取 $D_0$ 充分大使 $2/(72cD_0-1)<\varepsilon$，再用 $b(t)/v\lesssim_{D_0} b(t)/a_0(t)$ 即得 (5)。最后 $b(t)/a_0(t)\lesssim(1+\log(1/t))^{2a+3/2}$ 来自[临界实场的全尺度上盖](critical-zero-density.md)。对于这一实际 $w$，三场差分下降余量至少为 $c_\varepsilon/[t(1+\log_+(b(t)/a_0(t)))^2]$。将 $b(t)$ 与匹配场 $h_0$ 作常数倍率比较仍需新的振幅控制。

## 在零场混合矩中插入一份物理键能

回到未改键的无限格，$\gamma\uparrow\beta_c$ 或 $\gamma=\beta_c$，仍只设 $p_*=3/2$。置 $U=u_k$、$V=k^3u_k$，取有界实数组 $f_i(x),a_{ij}$，站点和无向最近邻边均在固定倍数的 $k$ 盒内，振幅有统一上盖。记
$$
 X_i=V^{-1/2}\sum_x f_i(x)\sigma_x,\qquad
 E=U^{-1}\sum_{ij}a_{ij}
          (\sigma_i\sigma_j-\langle\sigma_i\sigma_j\rangle_\gamma).
$$
沿所有这样的联合极限，任意固定次数多项式 $P$ 满足
$$
                            \langle E P(X_1,\ldots,X_m)\rangle_\gamma=o(1).
                                                                            \tag{6}
$$
键能的分母始终为临界盒行和 $u_k$。式 (6) 也适用于只插入一层键能、尚无其二阶矩一致上界的情形。

由极化和线性，先取 $0\le a_e,f\le1$、$S=\sum_x f(x)\sigma_x$。只把这一有限组耦合改为 $\gamma+s a_e$，$-1/U\le s\le0$。无限格中的期望是对原态作有限组局部自旋的指数倾斜，在 $s=0$ 的导数存在。也可先自由耗尽处理以下恒等式。所有耦合介于 $\gamma-1/U$ 和 $\beta_c$ 之间，故 (2) 的逐配置 GKS 比较依然适用，固定键集的局部真空因子仍由均匀下盖与临界上盖夹至同一极限。沿路径，对有限组插入键用 (3)，不贴根的两端都有消失系数，贴键端贡献至多 $C u_{l+2}u_k k^3$，可选缓慢增长的 $l$。因此
$$
 \sup_{-1/U\le s\le0}\partial_s\langle S^2\rangle_s=o(UV).
$$
真实大、小耦合图的单调着色耦合于是给：当 $0<\delta\le1$ 固定时，从 $s=-\delta/U$ 到 $s=0$，各 $2n$ 阶累积量之差均为 $o(V^n)$。这里归一化高斯矩上盖一致适用。

把逐点同号的累积量写为 $F_{2n}=(-1)^{n-1}\kappa_{2n}$，亦用同符号表示其多线性形式，撇号为 $s$ 导数。每条物理键的热导数恒等式对 $F_{2n}(S,\ldots,S)$ 给出 $F'_{2n}=A_{2n}-B_{2n}$，其中 $B_{2n}=\sum_{ij} a_{ij}F_{2n+2}(\sigma_i,\sigma_j,S,\ldots,S)$，$A_{2n}$ 是把 $2n$ 个原标号分为两个奇数组、分别接到 $i,j$ 所得两份同号累积量的乘积，再对划分及加权物理键求和。由 [Ursell 逐键单调性及其勘误](https://arxiv.org/abs/2611.09151)，$F'_{2n}\ge0$、$B'_{2n}\ge0$，故 $F''_{2n}\le A'_{2n}$。这些关系保留所有重合标号。

估计 $A'_{2n}$ 只需两个空间行和。带一个指定站点的 $2p$ 阶累积量满足
$$
 F_{2p}(\sigma_i,S,\ldots,S)\le C_p U V^{p-1}.
$$
带两个指定站点 $i,l$ 时上盖为
$C_p[G_c(i-l)V^{p-1}+U^2V^{p-2}]$，$p=1$ 只留首项。确实，写成有限个矩乘积，用零场 Ising 的 Wick 配对矩上界。两个指定标号互配时支付 $G_c(i-l)$，分别连到测试时各支付 $C_M U$，余下测试的每一对至多支付 $C_M V$。再对带一个指定站点的 $F_{2p}$ 作热微分，舍去负的高阶项。原指定标号落入某侧，该侧现在有两个指定站点，另一侧有一个。对新键的 $l$ 求和，用 $\sum_{l\in Q_{Ck}}G_c(i-l)\le C_M U$、$k^3U=V$，得该单标号导数至多为 $C_p U^2 V^{p-1}$。因此在 $A_{2n}$ 的至多 $O_M(k^3)$ 条键、每条有限种划分上，对任一侧求导，均得
$$
                        F''_{2n}\le A'_{2n}\le C_{M,n} U^2 V^n .
$$
对 $F'_{2n}(0)$ 从 $s=-\delta/U$ 向右作单侧差商，推出
$$
 0\le \frac{F'_{2n}(0)}{UV^n}
 \le \frac{F_{2n}(0)-F_{2n}(-\delta/U)}{\delta V^n}
             + C_{M,n}\delta .
$$
先令 $k\to\infty$、$\gamma\to\beta_c$，再令 $\delta\downarrow0$，可知各阶累积量导数除以 $UV^n$ 都趋零。对矩与累积量的多项式关系求导，即得原始 $2n$ 阶矩也有同一结论。奇次矩因零场翻转为零。有符号测试及多个标号用极化恢复，有符号能量权重分正负两部分后线性相减，得到 (6)。

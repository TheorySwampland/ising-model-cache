# 锐长度内的磁质量及单温度四根传递

取三维最近邻、零场 Ising 无限自由态，$\beta<\beta_c$ 趋临界。记 $v=\chi(\beta)$，$P(x)=G_\beta(x)/v$，$X\sim P$，$l^2=\mathbb E|X|_2^2$，$\xi$ 为轴向指数长度，$B=\sum_xG_\beta(x)^2$。在**每个**充分近临界的温度有
$$
                   \xi\le C B^{1/4}l .                               \tag{1}
$$
这个界使用真实同温泡图。在实际磁腿有两段相隔很远的质量时，下面的局部量可给出更小的费用。文末另给同一温度上抽四根、随后传到固定光滑临界探针的办法。

## 给相关长度量级的壳下盖磁质量

令 $m$ 为使 $P(Q_m)\ge1/2$ 的最小整数，$Q_m=[-m,m]^3\cap\mathbb Z^3$。写 $q(j)=G_\beta(je_1)$，
$$
 H= v/m^{3/2},\qquad Y=m^{-1/2}\sum_{j\le m}(j+2)q(j),\qquad
 B_m=\sum_{Q_m}G_\beta(x)^2 .
$$
$m\to\infty$，$m\lesssim l\lesssim1+\xi$，其中第一侧用中位数定义，第二侧用真实转移的一段指数衰减。[无对数的端点矩界 (1)](near-critical-length-amplitude.md) 对近临界温度可用 $\xi$ 代替 $1+\xi$。

Duminil-Copin–Panis 定理 1.3 给 $q(r)\gtrsim [v+r\sum_{j\le4r}(j+2)q(j)]^{-1}$，只要 $r$ 位于锐长度以内。其式 (1.11) 保证 $\xi\le C_0L(\beta)$。取 $r=\lfloor\xi/(2C_0+2)\rfloor$。MMS 给 $\sum_j(1+j)^2 q(j)\lesssim v$，所以整个一次矩行和 $A=\sum_j(j+2)q(j)$ 满足
$$
             A\le C\big[\sqrt m\,Y+v/m\big].
$$
在 $|x|_1\le r$ 中可保留体积至少 $c r^3$、$|x|_\infty$ 在两固定正倍数 $\xi$ 之间的一片壳，且 $G_\beta(x)\ge q(r)$。因此存在固定 $0<a<b<\infty$ 使
$$
 \theta_\beta=P(a\xi\le |X|_\infty\le b\xi)
 \ge c\,\frac{\xi^3}{v(v+\xi A)}
 \ge c\,\frac{(\xi/m)^2}{H(H+Y)} .                               \tag{2}
$$
最后一步用 $m\lesssim\xi$。中位半径定义、逐壳 MMS 比较和 Cauchy–Schwarz 给 $H+Y\lesssim\sqrt{B_m}$：前者只需 $v/2\le\sum_{Q_m}G_\beta$，后者用 $\sum_{j\le m}(j+1)^2q(j)^2\lesssim B_m$。$B\asymp B_m$ 也成立，因外尾至多 $q(m)v\lesssim v^2/m^3\lesssim B_m$。[DCP 定理 1.3、式 (1.11)](https://arxiv.org/html/2404.05700v2#S1.SS1)

对任意固定 $p>0$，以 $l_p^p=\mathbb E|X|_2^p$ 记同温位移矩。式 (2) 及不少于一半的磁质量在 $Q_{m-1}$ 以外，给
$$
 \left(\frac{l_p}{\xi}\right)^p
 \ge c_p\max\left\{
      (m/\xi)^p,\frac{(\xi/m)^2}{H(H+Y)}\right\}
 \ge c_p[1+H(H+Y)]^{-p/(p+2)}.                                     \tag{3}
$$
取 $p=2$ 得 (1)，并有实测的较细上界 $\xi/l\le C[1+H(H+Y)]^{1/4}$。式 (2) 还说明，若 $\xi/m$ 已达到 $\sqrt{H(H+Y)}$ 的固定正比例，则 $\xi$ 尺度有一份固定正的实际端点质量；很轻的远尾不能单独实现长度上盖的等号量级。

在临界轴向 $q_c(s)=s^{-3/2}\ell(s)$ 正则变化的分支，可以把同温 $H,Y$ 换成临界匹配半径 $s$ 的量。取 $s$ 使 $u_s=\chi_s(\beta_c)\sim v$，写 $H_s^c=u_s/s^{3/2}$。由 $u_{cs}/u_s\to c^{3/2}$ 及中位数定义有 $m\gtrsim s$。把 $A$ 的和在 $s$ 而非 $m$ 切开，得 $A\lesssim \sqrt s\,(1+H_s^c)$。回到 (2) 的第一下界，得到
$$
 (l/\xi)^2\ge c\max\{(s/\xi)^2,(\xi/s)^2/(1+H_s^c)^2\}
                 \ge c'/(1+H_s^c).                                  \tag{4}
$$
这里 $\xi\gtrsim s$。这将仅用 $\xi\lesssim s(1+H_s^c)$ 和 $l\gtrsim s$ 所付的平方损失减为一次。若 $\xi/s\gtrsim 1+H_s^c$，则实际磁腿有固定正比例落在 (2) 的宏观壳里。

## 真实冷侧电流在移动频率上的后果

[移动原频率的温度平均 (18)–(19)](near-critical-length-amplitude.md)给出：若 $p_*>1$，沿一列真实温度 $\beta\uparrow\beta_c$，在轴向频率 $k\asymp 1/(K\xi)$，两枚相邻源根的两份真实有源电流的相遇事件 $C_e$ 满足
$$
 \operatorname{Cov}(\cos(k Z_1),\mathbf1_{C_e})
   \ \ge\ c\,\Pr(S_e)(l/\xi)^2\ge c'/B^{3/2},                    \tag{5}
$$
其中 $S_e=C_e^{\rm c}$，$Z$ 是两外端之差，外端由各自根按 $P$ 独立抽取。第二步用 (1) 及同温热微分 $\Pr(S_e)=v'/(6v^2)\gtrsim1/B$。固定 $K$ 取决于 $p_*$。该推论不要求正则变化。在上述正则边际支，$B\lesssim B_s^c=\sum_{Q_s}G_c^2$，(4) 还给 (5) 的下界 $c/[B_s^c(1+H_s^c)]$。它比先前使用临界匹配半径的 $c/[B_s^c(1+(H_s^c)^2)]$ 提高了一个局部振幅。相邻的两根在连续尺度上融合，(5) 尚未支付宽源的四个槽。

## 一次温度上可分开的四根

下面的传递不通过温度导数或原模型的指数长度。仍取实际亚临界态，记 $T_\beta(i,j,k,l)=-\kappa_{4,\beta}(i,j,k,l)$。以一份任选的 **次概率** $\rho_R(z)$ 抽第二根相对第一根的位移，要求
$$
      \operatorname{supp}\rho_R\subset Q_{CR},\qquad
      \|\rho_R\|_\infty\le A/R^3 .
$$
未抽中的质量直接记失败。给定 $z$，第一根在 $0$、第二根在 $z$，独立以 $P$ 抽外端 $a$、$b-z$，并分别抽两条对应的有源电流。记 $C_z$ 为两对源在完整并图中相遇，置
$$
 \mathcal M_R=\sum_z\rho_R(z)\Pr(C_z)
        =\frac1{2v^2}\sum_{z,a,b}\rho_R(z)T_\beta(0,a,z,b).          \tag{6}
$$
可直接用任一 $|F_z|\le1$ 的带号端点测试；$|\sum_z\rho_R(z)\operatorname{Cov}(F_z,\mathbf1_{C_z})|\le2\mathcal M_R$，协方差在固定 $z$ 后取。

对固定 $L>C+1$、$0<\epsilon<1$，(6) 仅保留两根外腿位移在 $Q_{LR}$、四点两两距离均大于 $\epsilon R$ 的质量，至少为
$$
  \mathcal M_R-2P(|X|_\infty>LR)-C'A(\epsilon+R^{-1})^3.            \tag{7}
$$
第一项损失只用外端边缘概率。对指定的近对，由 $0\le T\le2\min_{\pi}G_{\pi_1}G_{\pi_2}$，选一个将该对拆到不同磁腿的配对。去掉 $\rho$ 并用其最大值以后，两个磁腿位移可各自自由求和，所选近对位移只有 $|Q_{\lfloor\epsilon R\rfloor}|$ 种。三个位移是对 $a,z,b$ 的可逆整数变量替换，因两条配对边与那枚近对边构成一棵树；第一根固定于零。再对六个近对求和即得 (7)。该误差不需要对角附近的幂假设。[换源与极小配对上盖](https://arxiv.org/html/1912.07973v4#S3)

设沿一条 $R\to\infty$ 的温度列有 $v/u_R\ge c_0>0$，且 (7) 对某个固定 $L,\epsilon$ 有固定正下界。则原**临界**态存在四个支撑两两分离的固定非负光滑磁化探针，其按临界方差归一的负四阶累积量在进一步子列上有正下界。确实，按 $\rho_R\le A/R^3$ 撤去抽根权，余下的锚定 $T_\beta$ 之和至少 $c R^3 v^2$。用第四 Ursell 的铁磁增耦合单调性逐项提到 $\beta_c$，并把第一根平移到半宽 $\epsilon R/100$ 的一小盒内。所得 $c_\epsilon R^6v^2$ 的总质量落在固定工作盒且各对保持分离。用有限个足够小、固定形状的非负光滑函数覆盖这个盒，选一组固定互相分离的四个形状及子列保留一份固定比例。除以临界方差的平方 $\asymp R^6 u_R^2$ 即得结论。第四 Ursell 比较可用单独的四态时钟证明，或采用原文及其勘误。[四阶的独立证明 (16)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md) · [Camia–Jiang–Newman](https://arxiv.org/abs/2207.12247) · [勘误](https://arxiv.org/abs/2611.09151)

例如 $l\le C R$ 时可按所需误差固定 $L$，只须证明 $\limsup\mathcal M_R>0$。另一个直接可抽的 $\rho_R$ 是第三枚自由磁腿位移在固定壳 $aR\le |z|_\infty\le bR$ 上的**未归一**限制 $G_\beta(z)/v$。MMS 及 $v\ge c_a R^3 q(\lfloor aR\rfloor)$ 给所需的 $O_a(R^{-3})$ 上盖，即使整条腿不是宏观尺度上的平滑密度。当 $R=\lceil\xi\rceil$ 且 (2) 给壳质量正常数时，第三根的这一步供给已由真两点提供；仍须下盖同一壳中**两有源电流的相遇概率**，并核实 $v/u_R$。若实际 $\xi$ 比临界匹配半径 $s$ 大得多，$v/u_\xi$ 可趋零，壳质量本身不足以支付临界归一。固定最近邻根 $z=e$ 的 (5) 也不满足 (6) 的密度要求，尚需将该信号展宽到真实的可分根上。

## 若输入是整个四点易感率

设 $T^{\rm sum}_\beta=\sum_{a,z,b}T_\beta(0,a,z,b)$。对任意 $R$，
$$
 \sum_{\operatorname{diam}_\infty\{0,a,z,b\}>R}T_\beta(0,a,z,b)
 \le C v^2\,\mathbb E_P\big[(1+|X|_\infty)^3
                               \mathbf1_{|X|_\infty>cR}\big].         \tag{8}
$$
将直径按二幂 $r\ge R$ 分层。选实际最长的一对为一条 Wick 边，另一条为剩下两点。固定第一根后，连接这两对的另一个中心位移有 $O(r^3)$ 种可能，其余两个和分别至多 $vP(|X|_\infty>c r)$ 与 $v$。因此对 $r$ 的费用可由右端的单一三阶截尾矩求和；最长对只有六种。这保留了已知实际位移尾。若已知某个 $R$ 上 $T^{\rm sum}_\beta/(v^2R^3)$ 有固定正下界、$|X/R|^3$ 一致可积、且 $v/u_R$ 有正下界，则先取足够大的固定工作窗，再用 (7) 的拆对求和和同一临界传递，就得到四个分离探针的正下界。只有两根来自一个已知宏观壳时，应使用 (7)，该式只需控制端点的概率尾。(8) 补全从全空间热力学量回到有限临界探针时的定位费用；单尺度原临界 Binder 的直接估计另见本单元的热根工作。

## 检查整个锐长度区间的一族正谱

式 (1) 的泡图幂已经是下述输入所允许的端点。构造一族在同一张三维立方格上、每个空间坐标反射正的 Gaussian 协方差。它保留真实格动量、三维位置核和一整个区间的 DCP 反射和下界。把独立的最近邻有质量 Gaussian 格场正叠加会增加未观测的自由度，因此这里只检查二点估计的强度。

置 $L(x)=\exp[(\log x)^{1/3}]$ 于 $x\ge e$，$s\to\infty$，$d_s=s\sqrt{L(s)}$。令 $g_m=(m^2-\Delta_{\rm lat})^{-1}$ 为连续时间简单格游走的最近邻 Green 核，动量分母为 $m^2+2\sum_i(1-\cos k_i)$。取
$$
 C_s(x)=\int_0^{e^{-1}}g_m(0,x)\,m^{-1/2}\left[
       \mathbf1_{m\ge1/s} L(1/m)
          +\mathbf1_{m\ge1/d_s}L(1/m)^{-3/4}\right]dm .             \tag{9}
$$
全部质量分量都是非负的，并随 $s$ 单调加入。各固定位置、各固定动量的协方差及反射正二次型均来自同一份格点混合。在区间 $[s,Cd_s]$ 上 $L(r)/L(s)\to1$ 一致，对每个固定 $C$ 成立。两部分都可去掉下截止得到临界型极限。

记 $v_s=\sum C_s$、$l_s^2=\sum |x|^2 C_s(x)/v_s$、$B_s^{\rm G}=\sum C_s^2$。对 (9) 的质量测度 $\mu_s$，
$$
 v_s=\int m^{-2}\mu_s(dm)\asymp s^{3/2}L(s),\qquad
 v_s l_s^2=6\int m^{-4}\mu_s(dm)\asymp s^{7/2}L(s).
$$
两式分别由零动量值、零动量 Hessian 得到。用正慢变积分估计，两支对 $v_s$ 的贡献量级依次为 $s^{3/2}L(s)$、$s^{3/2}$，两支对 $v_s l_s^2$ 的贡献却同阶。对单质量轴向 Fourier 先积分第一坐标，所得核是各横向动量的 $e^{-nE}/(2\sinh E)$ 正积分，其中 $2(\cosh E-1)=m^2+2\sum_{i=2,3}(1-\cos k_i)$。支撑底为 $2\operatorname{arsinh}(m/2)$，在混合中逼近 $m=1/d_s$ 的区间都有正质量。因此 $\xi_s\sim d_s$、$l_s\asymp s$。

在 $1/s\le |k|\le c$ 的频带，(9) 的 Fourier 密度与 $|k|^{-3/2}L(1/|k|)$ 一致可比。下界只留 $m\in[|k|,2|k|]$，上界撤去所有下截止、以 $m=|k|y$ 换元及 Potter 界。内球 $|k|<1/s$ 用 $v_s$ 上盖。Parseval 径向积分得
$$
 B_s^{\rm G}\asymp 1+\int_e^s L(r)^2\frac{dr}{r}
       \asymp L(s)^2(\log s)^{2/3},\qquad
        \frac{\log(\xi_s/l_s)}{\log B_s^{\rm G}}\longrightarrow\frac14.     \tag{10}
$$

还可直接核算未放松的反射和。对每个固定 $K>0$ 和所有充分大的整数 $N_0\le r\le K\xi_s$，有
$$
 \sum_{\substack{x,y\in Q_r\\x\sim y}}
 [C_s(x)-C_s(\vartheta_rx)]\,C_s(y-\vartheta_r y)\ge c_K>0,        \tag{11}
$$
其中 $\vartheta_r$ 关于 $x_1=r$ 反射。所有项非负，这由 $g_m$ 的游走热核逐坐标单调性给出。给出相邻键的实际下界。以 $p_t(j)=e^{-2t}I_{|j|}(2t)$ 表示一维连续时间格游走热核。对 $t\in[r^2,2r^2]$、$|n|\le C r$，局部中心极限定理给 $p_t(n)\ge c_C/r$。Bessel 递推又给
$$
 p_t(n)-p_t(n+2)=\frac{n+1}{t}p_t(n+1)\qquad (n\ge0).
$$
所以 $x_1=r-j\ge c r$、$1\le j\le(1-c)r$、$|x_2|,|x_3|\le r/4$ 时，沿第一轴望远镜求和再乘另两轴热核。若 $m\asymp_K 1/r$，则在 $t\in[r^2,2r^2]$ 积分 $e^{-tm^2}$ 给
$$
    g_m(x)-g_m(\vartheta_rx)\ge c_K j/r^2 .
$$
同一时间窗也给 $g_m(ue_1)\ge c_K/r$ 于 $|u|\lesssim r$。这些估计的固定常数只随选取的质量带而改变。[最近邻格 Green 的热核和缩放估计](https://arxiv.org/abs/2101.04717)

若 $r\le4s$，取 $r/3\le x_1\le r/2$，只选横向有向键 $y=x+e_2$。质量在 $[5/r,6/r]$ 的第一支已可用，固定 $N_0$ 足够大使上端在 $e^{-1}$ 内。这支的质量 $\gtrsim r^{-1/2}L(r)$。因此每个磁差及相应镜腿均 $\gtrsim r^{-3/2}L(r)$，$cr^3$ 条键共给 $cL(r)^2$。若 $4s<r\le K\xi_s$，则只留 $s/8\le j\le s/4$ 的镜面领圈及上述横向内窗。在第二支选 $[C_K/r,(1+C_K)/r]$，其中 $C_K$ 足够大使其超过 $1/d_s$。得到镜差 $\gtrsim_K j r^{-5/2}L(r)^{-3/4}$。长度 $2j$ 的另一条镜腿由第一支 $[1/s,2/s]$ 下盖于 $c s^{-3/2}L(s)$。每层有 $cr^2$ 枚键，$\sum_{s/8\le j\le s/4}j\gtrsim s^2$；合计至少
$$
 c_K(s/r)^{1/2} L(s)L(r)^{-3/4}
          \ge c'_K,
$$
最后使用 $r\le K\xi_s\asymp_K s\sqrt{L(s)}$。这验证了同一个模型在各个观测半径上的 (11)，没有为不同半径重新拟合质量。式 (11) 检查的是 DCP 在指数长度固定倍数内的两点结论；(9) 本身没有原 Ising 定义锐长度时用的有限集条件自旋律。

这族正谱中，二阶矩感受到低质量支，而它对零频磁化率只占 $1/L(s)$ 量级。它同时满足 (10) 和 (11)，故要把 (1) 的 $1/4$ 改成更小的固定幂，须进一步使用原单自旋模型中联系不同温度或多根事件的输入。在 (6) 的单温传递里，真实根间接通正是这样的额外输入。

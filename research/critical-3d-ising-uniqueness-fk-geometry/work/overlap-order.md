# 临界热路径上正窗连通响应的空间次序

沿原三维最近邻零场无限自由态的共同温度路径，取任意 $I=[\beta_1,\beta_2]\subset[0,\beta_c]$，写 $\Delta_I f=f(\beta_2)-f(\beta_1)$。$\psi$ 是单元固定的非负、径向非增、光滑紧支归一化窗，非零。设 $M_A=\sum_x\psi(x/A)\sigma_x$，$V_A^c=\mathbb E_c M_A^2$，$Y_A=M_A/\sqrt{V_A^c}$，$v_A(\beta)=\mathbb E_\beta Y_A^2$，$D_A^c(\beta)=-\kappa_{4,\beta}(Y_A)$。给定 $k>1$ （包括 $2,3$），记 $a=(V_R^c/V_{kR}^c)^{1/2}$，$\delta=\Delta_I D_R^c$。对所有充分大的实 $R$、所有上述温区及每个固定 $m$，
\[
 \boxed{\quad \Delta_I D_{kR}^c\ \ge\ k^3a^4
    [\delta+c_{\psi,k}(\delta-C_\psi R^{-3})_+^{5/3}]-C_{m,k,\psi}R^{-m}.\quad}       \tag{1}
\]
同一结论允许把 $\Delta_I(-U_4)$ 整体换为任一固定 $\beta\le\beta_c$ 的 $-U_{4,\beta}$，此时 $\delta=D_R^c(\beta)$。包含临界端点的估计无需有限相关长度。

对原窗的特征函数定义
\[
 F_A(t,\beta)=-\log\mathbb E_\beta e^{itY_A}-t^2v_A(\beta)/2.
\]
固定 $t_0<\sqrt{2}$，则在所有 $|t|\le t_0$ 上一致有
\[
 \boxed{\quad\Delta_I F_{kR}(t,\cdot)\ \ge\ k^3\Delta_I F_R(at,\cdot)
  +c_{\psi,k}t^4 a^4(\delta-C_\psi R^{-3})_+^{5/3}-C_{m,k,\psi,t_0}R^{-m}.\quad}       \tag{2}
\]
右端的 $k^3$ 在整数 $k$ 时对应 $k^3$ 个独立小窗。对 $F_A$ 加回准确高斯项即得到完整对数特征函数的有符号比较。$k^3 a^4$ 保留两尺度的原临界归一化，(1) 允许未加权缺口下降。

## 窗重合与温度增量

引入格点相位 $\theta\in[0,1]^3$，将 $M_A$ 的权重换为 $\psi((x+\theta)/A)$，归一化仍取 $\theta=0$ 时的 $V_A^c$。用横线表示对相位的 Lebesgue 平均。对任意偶数 $N$，$z_0=0$，有精确等式
\[
 A^{-3}\int_{[0,1]^3}\sum_x\prod_{i=0}^{N-1}\psi((x+z_i+\theta)/A)\,d\theta
 =W(\mathbf z/A),\qquad W(\mathbf h)=\int_{\mathbb R^3}\prod_i\psi(u+h_i)\,du.   \tag{3}
\]
对固定 $\mathbf h$，$W(s\mathbf h)$ 随 $s\ge0$ 单调不增。逐因子做层蛋糕分解，各水平集为原点球。给定半径组，置 $K(s)=\bigcap_i(B_{r_i}-s h_i)$。$K(-s)=-K(s)$，而 $K(\lambda s+(1-\lambda)t)\supset\lambda K(s)+(1-\lambda)K(t)$。当 $0\le s_1<s_2$ 且 $K(s_2)$ 有正体积时，将 $s_1$ 写成 $s_2,-s_2$ 的凸组合，用 Brunn–Minkowski 即得 $|K(s_1)|\ge|K(s_2)|$。$|K(s_2)|=0$ 时不等式直接成立。再对各水平积分得到所称单调性。

对标号核 $U_N$，$N=2n$，记 $H_N=(-1)^{n-1}U_N$。逐点有 $H_N\ge0$，$\Delta_IH_N\ge0$，包括重复位置；先对有限自由图用更正定理，再穷尽格点。由平移不变性、(3) 及其单调性可知
\[
 A^{-3}\,\Delta_I\,\overline{(-1)^{n-1}\kappa_{2n,\beta}(M_{A,\theta})}
   =\sum_{\mathbf z}\Delta_I H_N(0,\mathbf z) W(\mathbf z/A)                    \tag{4}
\]
随实半径 $A$ 单调不减。每个有限 $A$ 的和只有有限多项。固定温度、以 $H_N$ 直接代入也成立。[Camia–Jiang–Newman 更正证明，定理 1 与命题 1 证明中的 Claim 2](https://arxiv.org/html/2611.09151v1)。

相位平均可统一传回原窗。对每个固定位移导数阶 $j$，$\partial_\theta^j Y_{A,\theta}$ 的任一固定阶矩的相应范数至多 $C_j A^{-j}$，其中 $j=0$ 时是常数界。这由固定光滑紧支包络、临界二点窗比较和零场 Wick 支配得出，常数与温区无关。特别地 $v_{A,\theta}^{1/2}\le1+C/A$。方差、四阶累积量及 $F_{A,\theta}(t,\beta)$ 对 $\theta$ 的 $j$ 阶导数因此均为 $O_{j,t_0}(A^{-j})$。最后一个断言在实 $t$ 上用 $\mathbb E\cos(tY)\ge1-t^2\mathbb E Y^2/2$ 及复合微分，$t_0<\sqrt2$ 保证对数的分母一致远离零。所有这些量因格点平移不变性而对 $\theta$ 逐坐标一周期。对非零 Fourier 模式分部积分并求和，即知零相位值与相位平均差至多 $C_m A^{-m}$，任意固定 $m$ 皆可。

对正源，Lee–Yang 乘积的逆零点平方总和至多 $v_{A,\theta}/2$。故上述 $t$ 区间内 $F_{A,\theta}(t,\beta)$ 的偶次累积量展开由四阶起，按 $t^{2n}(-1)^{n-1}\kappa_{2n}(Y_{A,\theta})/(2n)!$ 求和，绝对一致收敛。有限体积证明后可逐阶取无限体积极限，统一的方差和零点界亦控制尾项。对两尺度相减并用 (4)，每个相位平均的响应差均非负，四阶起的全部余项也非负。因此 (1) 的严格改进直接传给 (2)，四阶权重为 $t^4/24$。把符号改为普通特征函数时需保留此处的负对数约定。

## 四点重合的严格增量

现在固定 $N=4$，写 $r(\mathbf h)=\max_i|h_i|$（欧氏范数），$h_0=0$。存在 $c_{\psi,k}>0$ 使对任意位移
\[
 W(\mathbf h/k)-W(\mathbf h)\ \ge\ c_{\psi,k}\,W(\mathbf h)\min(1,r(\mathbf h)^2).         \tag{5}
\]
当所有位移趋零时，$W(0)=\int\psi^4$，$W(-\mathbf h)=W(\mathbf h)$，其二阶项为 $-\tfrac12\sum_{i<j}\int\psi^2[((h_i-h_j)\cdot\nabla\psi)]^2$。各向同性使 $\int\psi^2\nabla\psi\,\nabla\psi^{\mathsf T}=c_\psi\,\mathrm{Id}$ 且 $c_\psi>0$。故二阶增量一致支配 $r^2$，四阶余项至多 $Cr^4$。

说明远离原点的严格性。设 $b$ 是 $\psi$ 支撑球半径，$s$ 是点 $\{-h_i\}$ 的最小包围球半径。在 $W(\mathbf h)>0$ 的地方 $s<b$。若 $\mathbf h\ne0$，选 $s<r_*<b$，使 $\psi$ 关于半径在 $r_*$ 附近严格下降；光滑性、正性及在 $b$ 处消失保证存在导数严格为负的这种点。取四个相等半径 $r_*$，$K(1)$ 有正体积且为 $B_{r_*}$ 的真重合部分，$|K(1)|<|K(0)|$。Brunn–Minkowski 用 $K(0),K(1)$ 给出 $|K(1/k)|>|K(1)|$，严格性对半径的小扰动保持，故在正测度水平集组上成立。于是 $W(\mathbf h/k)>W(\mathbf h)$。在 $\{W>0\}$ 的边界，$s\le b$ 使 $s/k<b$，从而 $W(\mathbf h/k)>0$。相对位移的支撑闭包为有界集，合并紧性与小位移展开即得 (5)。

最后在 (4) 对 $N=4$ 使用 (5)。在每个相位，四点直径至多 $C\epsilon R$ 的 $\Delta_I(-U_4)$ 加窗归一化质量至多 $C_\psi(\epsilon+R^{-1})^3$。事实上 $\Delta_I(-U_4)\le -U_{4,c}\le2G_c(x_1-x_3)G_c(x_2-x_4)$，第一个位置在窗内有 $O(R^3)$ 种，第二个在 $C\epsilon R$ 内有 $O((1+\epsilon R)^3)$ 种，其余两个点求和各至多 $C\chi_{CR}$。除以 $(V_R^c)^2\asymp R^6\chi_R^2$ 并用固定倍数磁化率比较即得。此界也控制相对于一个固定外端半径至多 $\epsilon R$ 的事件。若相位平均质量 $\bar\delta$ 大于足够大的 $C R^{-3}$，取 $\epsilon=c\bar\delta^{1/3}$ 使该部分的质量不超过 $\bar\delta/2$；剩余质量在 (5) 中至少获得 $c\bar\delta^{2/3}$ 的相对增量。其余情形直接用非负性。相位平均与实窗之间任意逆幂的误差传递到 $(\cdot-C R^{-3})_+^{5/3}$ 时一致可控，因为缺口有统一上界。这就得到 (1) 及 (2)。

在 $L(\beta)\ll R$ 的亚临界部分，[同温度体积展开 (6)、(11)](thermal-bulk.md)对上述两尺度的四阶和补偿特征函数之差另给出 $O((L/R)^5)$ 的上界。式 (1)–(2) 在 $L(\beta)\asymp R$ 及临界端仍控制同一差的方向。需要双侧尺度漂移控制时，这部分尚缺相应的上界。

特别地，选同一亚临界温度 $\beta_*$ 满足 $L(\beta_*)\le\epsilon R$，$\epsilon$ 足够小。由体积界 $D_R^c(\beta_*)\le C\epsilon^3$，取 $I=[\beta_*,\beta_c]$，式 (2) 的严格增量至少为 $c_{\psi,k}t^4a^4(D_R-C\epsilon^3-C R^{-3})_+^{5/3}-C_mR^{-m}$，其中 $D_R=D_R^c(\beta_c)$。因此原临界缺口有定值下界的尺度，在同一个通向临界点的热区间内必有定量的独立小窗比较差。

固定非零 $|t|<\sqrt2$。在临界端，把 (2) 的固定温度形式用于 $F_{kR}(t,\beta_c)-k^3F_R(at,\beta_c)$，且 $a$ 由固定倍数方差界一致远离零。若沿某个原格距序列该单参数、有符号比较差趋零，则沿同一序列 $D_R\to0$。反过来，$D_R\to0$ 使沿该序列的任意场切线为高斯，依紧性及固定 dilation 的连续性，$R,kR$ 两端的这两个 $F$ 同趋零。见[原场四阶检测及固定相位控制](stationary-fourth.md)。由此，在任一临界非高斯切线上，给定这个单一非零特征参数就能看到严格的补偿比较差。

对本单元的原临界模型，[热估计 (1)](thermal-bubble.md) 已给出 $R^{5/3}D_R\to\infty$。所以无需挑选子列，固定 $k>1$、$0<|t|<\sqrt{2}$ 时，
\[
 R^{25/9}\,[F_{kR}(t,\beta_c)-k^3 F_R(at,\beta_c)]\longrightarrow+\infty .
\]
此为原格点正窗的严格跨尺度不等式，仍允许方括号本身趋零。

式 (2) 在临界端的方差补偿可以由真正独立的高斯变量实现。令 $H_R=\chi_R$，则对每个固定 $k>1$ 及充分大的 $R$，
\[
              1-k^3a^2\ \ge\ c_{k,\psi}H_R/R^2>0 .                          \tag{6}
\]
对两个窗因子，(5) 的证明逐字适用，二阶型变为 $-\tfrac12\int(h_1\cdot\nabla\psi)^2$。对 $G_c(z)W(z/R)$ 的和有 $\asymp H_R$，且由临界红外上界 $G_c(z)\le C/(1+|z|)$，半径 $b$ 内质量至多 $C(1+b)^2$。取 $b=c\sqrt{H_R}$，至少固定比例的质量在 $|z|>b$，故体积方差密度在 $R$ 到 $kR$ 间的相对增加至少 $cH_R/R^2$。相位传回的误差比任意逆幂小；由固定倍数方差比较可等价地用较大尺度体积方差密度作分母，即得 (6)。因此对整数 $k$，若 $Z$ 为与 $k^3$ 个独立临界 $Y_R$ 副本独立的标准正态变量，比较变量为
\[
       a\sum_{j=1}^{k^3}Y_R^{(j)}+\sqrt{1-k^3a^2}\,Z .
\]
它与真实 $Y_{kR}$ 精确同方差，二者负对数特征函数的差正是前述有严格下界的 $F_{kR}(t,\beta_c)-k^3F_R(at,\beta_c)$。
